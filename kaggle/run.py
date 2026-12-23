"""One Kaggle session (two T4s): speak every benchmark line through real voices, let a recogniser listen back.

Made by kaggle/make_kit.py, which puts the lines in place of the DATA marker. Nothing here scores anything: the
transcripts go home as results.jsonl and are scored on the Mac (bench/score_audio.py), so the scorer can change
without another GPU run.

Stages, each keeps what it made in /kaggle/working even if a later one fails:
  1 llm     two open LLMs rewrite each written line for a Hindi voice (the big-model baseline)
  2 speak   sherpa-onnx 1.13.8 with stock Piper Hindi voices (the engine in our apps), and MMS-TTS Hindi
  3 listen  Whisper large-v3 (Hindi), two GPUs
  4 more    two more recognisers on the first voice's clips (a Hindi-tuned Whisper, and MMS-1B, which has no language
            model), to see that the result is not one recogniser's habit; and Whisper again through another runtime
            if the first one could not use the GPU
Local smoke test: SMOKE=1 LIMIT=12 python kaggle/run.py  (CPU, no LLM, no MMS, small Whisper)
"""
import base64, hashlib, json, os, subprocess, sys, time, zlib
from pathlib import Path

DATA = "@@DATA@@"
SMOKE = os.environ.get("SMOKE") == "1"
LIMIT = int(os.environ.get("LIMIT", "0"))
W = Path(os.environ.get("OUT", "/kaggle/working"))
T = Path(os.environ.get("TMP", "/kaggle/temp/sv"))
W.mkdir(parents=True, exist_ok=True); T.mkdir(parents=True, exist_ok=True)
T0 = time.time()
TIMES = {}


def log(*a):
    print(f"== {time.time() - T0:7.0f}s", *a, flush=True)


def sh(cmd):
    log("$", cmd[:160])
    return subprocess.run(cmd, shell=True).returncode


def key(text):
    return hashlib.sha1(text.encode()).hexdigest()[:16]


items = json.loads(zlib.decompress(base64.b64decode(DATA)))
if LIMIT:
    items = items[:: max(1, len(items) // LIMIT)][:LIMIT]
log(len(items), "items")

# ---------------------------------------------------------------------------------------------------- 1 llm
SYSTEM = ("You prepare text for a Hindi text-to-speech voice used in Indian schools. Rewrite the line so that every "
          "number, sign, unit and formula is written out in Devanagari words exactly as a Hindi-medium maths or "
          "science teacher would SAY it aloud. Leave every ordinary word as it is. Output only the rewritten line.")
SHOTS = [("12 + 7 = 19", "बारह प्लस सात बराबर उन्नीस"),
         ("x² − 4x = 0", "एक्स स्क्वेयर माइनस चार एक्स बराबर शून्य"),
         ("CO₂ एक गैस है।", "सी ओ टू एक गैस है।"),
         ("बस की चाल 40 km/h है।", "बस की चाल चालीस किलोमीटर प्रति घंटा है।")]
LLMS = [] if SMOKE else [("llm7b", "Qwen/Qwen2.5-7B-Instruct"), ("llm1b", "Qwen/Qwen2.5-1.5B-Instruct")]


def run_llm(tag, name):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(name)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch.float16, device_map="auto")
    todo = sorted({it["raw"] for it in items})
    out, t0 = {}, time.time()
    B = 12
    for k in range(0, len(todo), B):
        batch = todo[k:k + B]
        prompts = []
        for text in batch:
            msgs = [{"role": "system", "content": SYSTEM}]
            for a, b in SHOTS:
                msgs += [{"role": "user", "content": a}, {"role": "assistant", "content": b}]
            msgs.append({"role": "user", "content": text})
            prompts.append(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True))
        enc = tok(prompts, return_tensors="pt", padding=True).to(model.device)
        with torch.no_grad():
            gen = model.generate(**enc, max_new_tokens=200, do_sample=False, repetition_penalty=1.05)
        for text, g in zip(batch, gen):
            out[text] = tok.decode(g[enc["input_ids"].shape[1]:], skip_special_tokens=True).strip().split("\n")[0]
        if k % (B * 10) == 0:
            log(tag, k, "/", len(todo), "|", batch[0], "->", out[batch[0]])
    TIMES[tag + "_seconds_per_line"] = (time.time() - t0) / max(1, len(todo))
    (W / f"{tag}.json").write_text(json.dumps(out, ensure_ascii=False, indent=0))
    del model
    import gc
    gc.collect(); torch.cuda.empty_cache()
    return out


if not SMOKE:
    sh("nvidia-smi -L")
    sh(f"{sys.executable} -m pip install -q sherpa-onnx==1.13.8 faster-whisper soundfile 2>&1 | tail -2")
for tag, name in LLMS:
    try:
        got = run_llm(tag, name)
        for it in items:
            it[tag] = got.get(it["raw"], "")
    except Exception as e:  # noqa: BLE001
        log("LLM FAILED", tag, repr(e)[:300])

# ---------------------------------------------------------------------------------------------------- 2 speak
VOICES = {  # voice -> the kinds of text it reads
    "pratham": ["raw", "numonly", "ours", "ours_first", "ref", "llm7b", "llm1b"],
    "priyamvada": ["raw", "ours", "ours_first", "ref"],
    "mms": ["raw", "numonly", "ours", "ours_first", "ref"],
}
if SMOKE:
    VOICES = {"pratham": ["raw", "numonly", "ours", "ref"]}
jobs = {}   # (voice, text key) -> text
for voice, kinds in VOICES.items():
    for it in items:
        for kind in kinds:
            if it.get(kind):
                jobs[(voice, key(it[kind]))] = it[kind]
log(len(jobs), "clips to speak")
CLIPS = T / "clips"


SPEAK = r'''
import json, sys
from pathlib import Path
import numpy as np, sherpa_onnx, soundfile as sf
d, chunk, out = Path(sys.argv[1]), json.load(open(sys.argv[2])), Path(sys.argv[3])
vits = sherpa_onnx.OfflineTtsVitsModelConfig(model=str(next(d.glob("*.onnx"))), lexicon="", tokens=str(d / "tokens.txt"),
                                             data_dir=str(d / "espeak-ng-data"))
cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=vits, num_threads=1, debug=False, provider="cpu"),
                                   max_num_sentences=1)
tts = sherpa_onnx.OfflineTts(cfg)
done = audio = 0
for k, text in chunk:
    try:
        got = tts.generate(text, sid=0, speed=1.0)
        x = np.asarray(got.samples, dtype=np.float32)
        if len(x):
            sf.write(out / f"{k}.wav", x, got.sample_rate, subtype="PCM_16")
            done += 1; audio += len(x) / got.sample_rate
    except Exception as e:
        print("speak failed", text[:60], repr(e)[:120], flush=True)
print(json.dumps({"done": done, "audio": audio}), flush=True)
'''
(T / "speak.py").write_text(SPEAK)


def speak_piper(voice):
    (CLIPS / voice).mkdir(parents=True, exist_ok=True)
    d = T / f"vits-piper-hi_IN-{voice}-medium"
    if not d.exists():
        url = f"https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-hi_IN-{voice}-medium.tar.bz2"
        if sh(f"cd {T} && curl -sSL -o v.tar.bz2 {url} && tar xjf v.tar.bz2 && rm v.tar.bz2") or not d.exists():
            raise RuntimeError("no voice " + voice)
    todo = [(k, t) for (v, k), t in jobs.items() if v == voice and not (CLIPS / voice / f"{k}.wav").exists()]
    n = 2 if SMOKE else 4
    t0 = time.time()
    procs = []
    for i in range(n):
        (T / f"chunk_{i}.json").write_text(json.dumps(todo[i::n], ensure_ascii=False))
        procs.append(subprocess.Popen([sys.executable, str(T / "speak.py"), str(d), str(T / f"chunk_{i}.json"), str(CLIPS / voice)],
                                      stdout=subprocess.PIPE, text=True))
    done = audio = 0
    for p in procs:
        last = (p.communicate()[0].strip().split("\n") or ["{}"])[-1]
        try:
            r = json.loads(last); done += r["done"]; audio += r["audio"]
        except Exception:  # noqa: BLE001
            log("speak worker said", last[:200])
    TIMES[f"{voice}_audio_s"] = audio
    TIMES[f"{voice}_work_s_x{n}procs"] = time.time() - t0
    log(voice, done, "clips,", round(audio / 3600, 2), "h of audio in", round(time.time() - t0), "s")


def speak_mms():
    import numpy as np, soundfile as sf, torch
    from transformers import AutoTokenizer, VitsModel
    (CLIPS / "mms").mkdir(parents=True, exist_ok=True)
    tok = AutoTokenizer.from_pretrained("facebook/mms-tts-hin")
    model = VitsModel.from_pretrained("facebook/mms-tts-hin").to("cuda").eval()
    todo = [(k, t) for (v, k), t in jobs.items() if v == "mms"]
    done = 0
    for k, text in todo:
        try:
            enc = tok(text, return_tensors="pt").to("cuda")
            if enc["input_ids"].shape[1] < 2:
                continue
            torch.manual_seed(0)
            with torch.no_grad():
                x = model(**enc).waveform[0].float().cpu().numpy()
            sf.write(CLIPS / "mms" / f"{k}.wav", x, model.config.sampling_rate, subtype="PCM_16")
            done += 1
        except Exception as e:  # noqa: BLE001
            print("mms failed", text[:60], repr(e)[:120], flush=True)
    log("mms", done, "clips")
    del model
    torch.cuda.empty_cache()


for voice in VOICES:
    try:
        speak_mms() if voice == "mms" else speak_piper(voice)
    except Exception as e:  # noqa: BLE001
        log("VOICE FAILED", voice, repr(e)[:300])

# ---------------------------------------------------------------------------------------------------- 3 listen
LISTEN = r'''
import json, sys, os
from pathlib import Path
from math import gcd
import soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
gpu, part, parts, clips, out, name = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4]), sys.argv[5], sys.argv[6]
dev = "cpu" if gpu < 0 else "cuda"
model = WhisperModel(name, device=dev, device_index=max(gpu, 0), compute_type="int8" if gpu < 0 else "float16")
files = sorted(clips.glob("*/*.wav"))[part::parts]
with open(out, "w") as f:
    for n, p in enumerate(files):
        try:
            x, sr = sf.read(str(p), dtype="float32")
            if x.ndim > 1:
                x = x.mean(axis=1)
            if sr != 16000:
                g = gcd(sr, 16000)
                x = resample_poly(x, 16000 // g, sr // g).astype("float32")
            segs, _ = model.transcribe(x, language="hi", beam_size=5, condition_on_previous_text=False, temperature=0.0)
            text = " ".join(s.text.strip() for s in segs)
        except Exception as e:
            text = "!ERROR " + repr(e)[:100]
        f.write(json.dumps({"voice": p.parent.name, "key": p.stem, "heard": text}, ensure_ascii=False) + "\n")
        if n % 500 == 0:
            f.flush(); print("listen", part, n, len(files), flush=True)
'''
(T / "listen.py").write_text(LISTEN)
name = os.environ.get("WHISPER", "large-v3")
gpus = [-1] if SMOKE else [0, 1]
t0 = time.time()
import glob
cuda_libs = glob.glob("/usr/local/lib/python3*/dist-packages/nvidia/*/lib")      # the GPU libraries that came with torch
env = dict(os.environ, LD_LIBRARY_PATH=":".join(cuda_libs + [os.environ.get("LD_LIBRARY_PATH", "")]))
procs = [subprocess.Popen([sys.executable, str(T / "listen.py"), str(g), str(n), str(len(gpus)), str(CLIPS), str(T / f"heard_{n}.jsonl"), name],
                          env=env)
         for n, g in enumerate(gpus)]
codes = [p.wait() for p in procs]
TIMES["listen_s"] = time.time() - t0
log("listen done", codes)
heard = {}
for n in range(len(gpus)):
    p = T / f"heard_{n}.jsonl"
    if p.exists():
        for line in open(p):
            r = json.loads(line)
            heard[(r["voice"], r["key"])] = r["heard"]


def write_results(tag, table):
    with open(W / f"results_{tag}.jsonl", "w") as f:
        for it in items:
            for voice, kinds in VOICES.items():
                for kind in kinds:
                    text = it.get(kind)
                    if text and (voice, key(text)) in table:
                        f.write(json.dumps({"id": it["id"], "voice": voice, "kind": kind, "text": text,
                                            "heard": table[(voice, key(text))]}, ensure_ascii=False) + "\n")


write_results("whisper_large_v3" if not SMOKE else "smoke", heard)
(W / "times.json").write_text(json.dumps(TIMES, indent=1))
(W / "items_with_llm.json").write_text(json.dumps(items, ensure_ascii=False))

# sample clips to listen to at home: raw, ours and ref of the chosen lines, in the first voice
import shutil
keep = W / "listen"
keep.mkdir(exist_ok=True)
for it in items:
    if it.get("listen"):
        for kind in ("raw", "ours", "ref"):
            src = CLIPS / "pratham" / f"{key(it[kind])}.wav"
            if src.exists():
                shutil.copy(src, keep / f"{it['id']}.{kind}.wav")
sh(f"cd {W} && tar cf listen.tar listen && rm -rf listen")

# ------------------------------------------------------------------------------------------- 4 more listeners
def load16(p):
    from math import gcd
    import soundfile as sf
    from scipy.signal import resample_poly
    x, sr = sf.read(str(p), dtype="float32")
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != 16000:
        g = gcd(sr, 16000)
        x = resample_poly(x, 16000 // g, sr // g).astype("float32")
    return x


def listen_hf(model_name, files, tag):
    """A Whisper-family model through transformers. Tries the ways of asking for Hindi that different versions take."""
    import torch
    from transformers import pipeline
    asr = pipeline("automatic-speech-recognition", model=model_name, torch_dtype=torch.float16, device=0)

    def run(paths, way):
        batch = [{"raw": load16(p), "sampling_rate": 16000} for p in paths]
        if way == "kwargs":
            return asr(batch, batch_size=16, generate_kwargs={"language": "hi", "task": "transcribe"})
        return asr(batch, batch_size=16)

    way = None
    for w in ("kwargs", "forced", "plain"):
        try:
            if w == "forced":
                asr.model.generation_config.forced_decoder_ids = asr.tokenizer.get_decoder_prompt_ids(language="hi", task="transcribe")
            if w == "plain":
                asr.model.generation_config.forced_decoder_ids = None
            got = run(files[:2], w)
            way = w
            log(tag, "asks for Hindi by:", w, "|", got[0]["text"][:80])
            break
        except Exception as e:  # noqa: BLE001
            log(tag, "way", w, "failed:", repr(e)[:200])
    if way is None:
        raise RuntimeError("no way to run " + model_name)
    table, t0 = {}, time.time()
    for k in range(0, len(files), 16):
        part = files[k:k + 16]
        try:
            outs = run(part, way)
        except Exception as e:  # noqa: BLE001
            log(tag, "batch failed", k, repr(e)[:160])
            continue
        for p, o in zip(part, outs):
            table[(p.parent.name, p.stem)] = o["text"].strip()
        if k % 800 == 0:
            log(tag, k, len(files))
    TIMES[tag + "_s"] = time.time() - t0
    del asr
    torch.cuda.empty_cache()
    return table


def listen_mms(files, tag):
    """MMS-1B with its Hindi adapter: a CTC model, no language model, so it has no habit of 'tidying' what it hears."""
    import torch
    from transformers import AutoProcessor, Wav2Vec2ForCTC
    proc = AutoProcessor.from_pretrained("facebook/mms-1b-all", target_lang="hin")
    model = Wav2Vec2ForCTC.from_pretrained("facebook/mms-1b-all", target_lang="hin", ignore_mismatched_sizes=True).to("cuda").eval()
    table, t0 = {}, time.time()
    for n, p in enumerate(files):
        try:
            enc = proc(load16(p), sampling_rate=16000, return_tensors="pt").to("cuda")
            with torch.no_grad():
                ids = model(**enc).logits.argmax(-1)[0]
            table[(p.parent.name, p.stem)] = proc.decode(ids).strip()
        except Exception as e:  # noqa: BLE001
            if n < 5:
                log(tag, "failed", repr(e)[:200])
        if n % 800 == 0:
            log(tag, n, len(files), "|", table.get((p.parent.name, p.stem), "")[:80])
    TIMES[tag + "_s"] = time.time() - t0
    del model
    torch.cuda.empty_cache()
    return table


if not SMOKE:
    every = sorted(CLIPS.glob("*/*.wav"))
    bad = sum(1 for v in heard.values() if v.startswith("!ERROR"))
    log("first listener:", len(heard), "of", len(every), "clips,", bad, "errors")
    if len(heard) - bad < 0.9 * len(every):      # faster-whisper could not use the GPU here: same model, other runtime
        try:
            table = listen_hf("openai/whisper-large-v3", every, "whisper_large_v3_hf")
            write_results("whisper_large_v3", table)
        except Exception as e:  # noqa: BLE001
            log("LISTEN FALLBACK FAILED", repr(e)[:400])
    first = sorted((CLIPS / "pratham").glob("*.wav"))
    try:
        write_results("whisper_hindi_vasista", listen_hf("vasista22/whisper-hindi-large-v2", first, "vasista"))
    except Exception as e:  # noqa: BLE001
        log("LISTEN2 FAILED", repr(e)[:400])
    (W / "times.json").write_text(json.dumps(TIMES, indent=1))
    try:
        write_results("mms_1b_hin", listen_mms(first, "mms_asr"))
    except Exception as e:  # noqa: BLE001
        log("LISTEN3 FAILED", repr(e)[:400])
(W / "times.json").write_text(json.dumps(TIMES, indent=1))
log("all done")
