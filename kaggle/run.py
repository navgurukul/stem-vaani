"""One Kaggle session (two T4s): speak benchmark lines through real voices, let recognisers listen back.

Made by kaggle/make_kit.py, which puts the lines in place of the DATA marker and the job's settings in place of the
CONF marker. Nothing here scores anything: the transcripts go home as results_<recogniser>.jsonl and are scored on
the Mac (bench/score_audio.py), so the scorer can change without another GPU run.

The work is cut into jobs so that several accounts can run side by side (see JOBS in make_kit.py). Each job does:
  1 text    other ways of preparing the text: open LLMs asked to rewrite the line, NVIDIA NeMo's Hindi rules
  2 speak   sherpa-onnx 1.13.8 with stock Piper Hindi voices (the engine in our apps), and MMS-TTS Hindi
  3 listen  Whisper large-v3, a Hindi-tuned Whisper, MMS-1B and IndicWav2Vec (the last two have no language model,
            so no habit of tidying what they hear). Every recogniser hears every clip of the job.
Each stage keeps what it made in /kaggle/working even if a later one fails.
Local smoke test: SMOKE=1 LIMIT=12 python kaggle/run.py  (CPU, no LLM, small Whisper only)
"""
import base64, hashlib, json, os, shutil, subprocess, sys, time, zlib
from pathlib import Path

DATA = "@@DATA@@"
CONF_RAW = "@@CONF@@"
SMOKE = os.environ.get("SMOKE") == "1"
LIMIT = int(os.environ.get("LIMIT", "0"))
W = Path(os.environ.get("OUT", "/kaggle/working"))
T = Path(os.environ.get("TMP", "/kaggle/temp/sv"))
W.mkdir(parents=True, exist_ok=True); T.mkdir(parents=True, exist_ok=True)
if not SMOKE:
    os.environ["HF_HOME"] = str(T / "hf")          # the big disk, and a place a used model can be deleted from
T0 = time.time()
TIMES = {}
CONF = json.loads(CONF_RAW) if not CONF_RAW.startswith("@@") else {
    "job": "main", "nemo": 0,
    "llms": [["Qwen/Qwen2.5-7B-Instruct", 0, [["llm7b", "short"]]], ["Qwen/Qwen2.5-1.5B-Instruct", 0, [["llm1b", "short"]]]],
    "voices": {"pratham": ["raw", "numonly", "ours", "ours_first", "ref", "llm7b", "llm1b"],
               "priyamvada": ["raw", "ours", "ours_first", "ref"],
               "mms": ["raw", "numonly", "ours", "ours_first", "ref"]},
    "listeners": ["whisper_large_v3", "whisper_hindi_vasista", "mms_1b_hin", "indicwav2vec_hin"]}
if SMOKE:
    CONF.update(llms=[], nemo=0, voices={"pratham": ["raw", "numonly", "ours", "ref"]}, listeners=["smoke"])


def log(*a):
    print(f"== {time.time() - T0:7.0f}s", *a, flush=True)


def sh(cmd):
    log("$", cmd[:160])
    return subprocess.run(cmd, shell=True).returncode


def key(text):
    return hashlib.sha1(text.encode()).hexdigest()[:16]


def save_times():
    (W / "times.json").write_text(json.dumps(TIMES, indent=1))


items = json.loads(zlib.decompress(base64.b64decode(DATA)))
if LIMIT:
    items = items[:: max(1, len(items) // LIMIT)][:LIMIT]
log(len(items), "items, job", CONF["job"])

# ---------------------------------------------------------------------------------------------------- 1 text
SYSTEM = ("You prepare text for a Hindi text-to-speech voice used in Indian schools. Rewrite the line so that every "
          "number, sign, unit and formula is written out in Devanagari words exactly as a Hindi-medium maths or "
          "science teacher would SAY it aloud. Leave every ordinary word as it is. Output only the rewritten line.")
SHOTS = {"short": [("12 + 7 = 19", "बारह प्लस सात बराबर उन्नीस"),
                   ("x² − 4x = 0", "एक्स स्क्वेयर माइनस चार एक्स बराबर शून्य"),
                   ("CO₂ एक गैस है।", "सी ओ टू एक गैस है।"),
                   ("बस की चाल 40 km/h है।", "बस की चाल चालीस किलोमीटर प्रति घंटा है।")]}
SHOTS["long"] = SHOTS["short"] + [       # twenty more, one for each kind of notation, so the model is given every chance
    ("3/4 + 1/4 = 1", "तीन बटा चार प्लस एक बटा चार, बराबर एक"),
    ("√49 = 7", "रूट उनचास बराबर सात"),
    ("2³ × 5 = 40", "दो क्यूब गुणा पाँच, बराबर चालीस"),
    ("कमरे का क्षेत्रफल 25 m² है।", "कमरे का क्षेत्रफल पच्चीस वर्ग मीटर है।"),
    ("आज तापमान 37.5°C है।", "आज तापमान सैंतीस दशमलव पाँच डिग्री सेल्सियस है।"),
    ("200 का 15% = 30", "दो सौ का पंद्रह प्रतिशत, बराबर तीस"),
    ("कक्षा 6-8 के बच्चे आएँगे।", "कक्षा छह से आठ के बच्चे आएँगे।"),
    ("H₂SO₄ एक अम्ल है।", "एच टू एस ओ फ़ोर एक अम्ल है।"),
    ("2H₂ + O₂ → 2H₂O", "टू एच टू प्लस ओ टू देता है टू एच टू ओ"),
    ("sin 30° = 1/2", "साइन तीस डिग्री बराबर एक बटा दो"),
    ("₹1,250 में 5 kg चावल मिला।", "एक हज़ार दो सौ पचास रुपये में पाँच किलोग्राम चावल मिला।"),
    ("(a + b)² = a² + 2ab + b²", "ए प्लस बी, होल स्क्वेयर बराबर ए स्क्वेयर प्लस दो ए बी प्लस बी स्क्वेयर"),
    ("5 × (3 − 1) = 10", "पाँच गुणा, ब्रैकेट में तीन माइनस एक ब्रैकेट बंद, बराबर दस"),
    ("ट्रेन 10:30 बजे आएगी।", "ट्रेन साढ़े दस बजे आएगी।"),
    ("F = ma, जहाँ m = 2 kg", "एफ़ बराबर एम ए, जहाँ एम बराबर दो किलोग्राम"),
    ("x < 5 और y ≥ 3", "एक्स लेस दैन पाँच और वाई ग्रेटर दैन या बराबर तीन"),
    ("-7 + 12 = 5", "माइनस सात प्लस बारह, बराबर पाँच"),
    ("a:b = 2:3", "ए अनुपात बी बराबर दो अनुपात तीन"),
    ("1 km = 1000 m", "एक किलोमीटर बराबर एक हज़ार मीटर"),
    ("NaCl पानी में घुल जाता है।", "एन ए सी एल पानी में घुल जाता है।")]


def run_llm(name, four_bit, runs):
    """Load one model once; each run is (tag, which examples it is shown)."""
    import gc
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(name)
    tok.padding_side = "left"
    if four_bit:
        from transformers import BitsAndBytesConfig
        q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16)
        model = AutoModelForCausalLM.from_pretrained(name, quantization_config=q, device_map="auto")
    else:
        model = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch.float16, device_map="auto")
    todo = sorted({it["raw"] for it in items})
    try:
        _run_llm(tok, model, four_bit, runs, todo)
    finally:                      # whatever happened, give the GPU memory back to the recognisers
        del model
        gc.collect(); torch.cuda.empty_cache()
        shutil.rmtree(T / "hf" / "hub" / ("models--" + name.replace("/", "--")), ignore_errors=True)


def _run_llm(tok, model, four_bit, runs, todo):
    import torch
    for tag, shots in runs:
        out, t0 = {}, time.time()
        B = (2 if shots == "long" else 8) if four_bit else (8 if shots == "long" else 12)
        for k in range(0, len(todo), B):
            batch = todo[k:k + B]
            prompts = []
            for text in batch:
                msgs = [{"role": "system", "content": SYSTEM}]
                for a, b in SHOTS[shots]:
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
        for it in items:
            it[tag] = out.get(it["raw"], "")
        save_times()


NEMO = r'''
import json, sys, time
t0 = time.time()
from nemo_text_processing.text_normalization.normalize import Normalizer
n = Normalizer(input_case="cased", lang="hi")
print("nemo ready in", round(time.time() - t0), "s", flush=True)
lines = json.load(open(sys.argv[1])); out = {}; bad = 0; t0 = time.time()
for k, s in enumerate(lines):
    try:
        out[s] = n.normalize(s, verbose=False)
    except Exception as e:
        bad += 1; out[s] = s
        if bad <= 8:
            print("nemo could not read", s[:60], repr(e)[:160], flush=True)
    if k % 200 == 0:
        print("nemo", k, len(lines), "|", s[:50], "->", out[s][:80], flush=True)
json.dump({"out": out, "bad": bad, "seconds_per_line": (time.time() - t0) / max(1, len(lines))}, open(sys.argv[2], "w"),
          ensure_ascii=False)
'''


def run_nemo():
    """NVIDIA NeMo's hand-written Hindi rules for text-to-speech: the existing open tool for this job."""
    sh(f"{sys.executable} -m pip install -q nemo_text_processing 2>&1 | tail -2")
    (T / "nemo.py").write_text(NEMO)
    (T / "nemo_in.json").write_text(json.dumps(sorted({it["raw"] for it in items}), ensure_ascii=False))
    code = subprocess.run([sys.executable, str(T / "nemo.py"), str(T / "nemo_in.json"), str(T / "nemo_out.json")]).returncode
    got = json.loads((T / "nemo_out.json").read_text())
    log("nemo exit", code, "| lines it could not read:", got["bad"], "of", len(got["out"]))
    TIMES["nemo_seconds_per_line"] = got["seconds_per_line"]
    TIMES["nemo_lines_failed"] = got["bad"]
    (W / "nemo.json").write_text(json.dumps(got["out"], ensure_ascii=False, indent=0))
    for it in items:
        it["nemo"] = got["out"].get(it["raw"], "")


if not SMOKE:
    sh("nvidia-smi -L")
    sh(f"{sys.executable} -m pip install -q sherpa-onnx==1.13.8 faster-whisper soundfile 2>&1 | tail -2")
    if any(q for _, q, _ in CONF["llms"]):
        sh(f"{sys.executable} -m pip install -q -U bitsandbytes accelerate 2>&1 | tail -2")
if CONF["nemo"]:
    try:
        run_nemo()
    except Exception as e:  # noqa: BLE001
        log("NEMO FAILED", repr(e)[:300])
for name, four_bit, runs in CONF["llms"]:
    try:
        run_llm(name, four_bit, runs)
    except Exception as e:  # noqa: BLE001
        log("LLM FAILED", name, repr(e)[:300])
(W / "items_with_llm.json").write_text(json.dumps(items, ensure_ascii=False))
save_times()

# ---------------------------------------------------------------------------------------------------- 2 speak
VOICES = CONF["voices"]   # voice -> the kinds of text it reads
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
import glob
cuda_libs = glob.glob("/usr/local/lib/python3*/dist-packages/nvidia/*/lib")      # the GPU libraries that came with torch
ENV = dict(os.environ, LD_LIBRARY_PATH=":".join(cuda_libs + [os.environ.get("LD_LIBRARY_PATH", "")]))
GPUS = [-1] if SMOKE else [0, 1]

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
            f.flush(); print("listen", name[-24:], part, n, len(files), "|", text[:60], flush=True)
'''
(T / "listen.py").write_text(LISTEN)

# A recogniser with no language model on top (CTC, greedy): it writes what it hears, sound by sound.
CTC = r'''
import json, sys
from pathlib import Path
from math import gcd
import soundfile as sf, torch
from scipy.signal import resample_poly
from transformers import AutoProcessor, Wav2Vec2ForCTC, Wav2Vec2Processor
which, gpu, clips, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
dev = "cuda:%d" % gpu
if which == "mms_1b_hin":
    proc = AutoProcessor.from_pretrained("facebook/mms-1b-all", target_lang="hin")
    model = Wav2Vec2ForCTC.from_pretrained("facebook/mms-1b-all", target_lang="hin", ignore_mismatched_sizes=True)
else:
    proc = Wav2Vec2Processor.from_pretrained("ai4bharat/indicwav2vec-hindi")
    model = Wav2Vec2ForCTC.from_pretrained("ai4bharat/indicwav2vec-hindi")
model = model.to(dev).eval()
files = sorted(clips.glob("*/*.wav"))
bad = 0
with open(out, "w") as f:
    for n, p in enumerate(files):
        try:
            x, sr = sf.read(str(p), dtype="float32")
            if x.ndim > 1:
                x = x.mean(axis=1)
            if sr != 16000:
                g = gcd(sr, 16000)
                x = resample_poly(x, 16000 // g, sr // g).astype("float32")
            enc = proc(x, sampling_rate=16000, return_tensors="pt").to(dev)
            with torch.no_grad():
                ids = model(**enc).logits.argmax(-1)[0]
            text = proc.decode(ids).strip()
        except Exception as e:
            bad += 1
            text = "!ERROR " + repr(e)[:100]
            if bad <= 3:
                print(which, "failed", repr(e)[:200], flush=True)
        f.write(json.dumps({"voice": p.parent.name, "key": p.stem, "heard": text}, ensure_ascii=False) + "\n")
        if n % 500 == 0:
            f.flush(); print("listen", which, n, len(files), "|", text[:60], flush=True)
'''
(T / "ctc.py").write_text(CTC)


def read_heard(paths):
    table = {}
    for p in paths:
        if Path(p).exists():
            for line in open(p):
                try:
                    r = json.loads(line)
                except Exception:  # noqa: BLE001
                    continue
                table[(r["voice"], r["key"])] = r["heard"]
    return table


def write_results(tag, table):
    n = 0
    with open(W / f"results_{tag}.jsonl", "w") as f:
        for it in items:
            for voice, kinds in VOICES.items():
                for kind in kinds:
                    text = it.get(kind)
                    if text and (voice, key(text)) in table:
                        f.write(json.dumps({"id": it["id"], "voice": voice, "kind": kind, "text": text,
                                            "heard": table[(voice, key(text))]}, ensure_ascii=False) + "\n")
                        n += 1
    bad = sum(1 for v in table.values() if v.startswith("!ERROR"))
    log("results", tag, n, "rows,", len(table), "clips heard,", bad, "errors")
    save_times()
    return len(table) - bad


def listen_fw(tag, name):
    """Whisper through faster-whisper, one worker per GPU."""
    t0 = time.time()
    outs = [T / f"heard_{tag}_{n}.jsonl" for n in range(len(GPUS))]
    procs = [subprocess.Popen([sys.executable, str(T / "listen.py"), str(g), str(n), str(len(GPUS)), str(CLIPS), str(outs[n]), name],
                              env=ENV) for n, g in enumerate(GPUS)]
    codes = [p.wait() for p in procs]
    TIMES[tag + "_s"] = time.time() - t0
    log("listen", tag, "done", codes)
    return write_results(tag, read_heard(outs))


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


def listen_hf(model_name, files, tag, base="openai/whisper-large-v2"):
    """A Whisper-family model through transformers: the fallback. It gives up if it is too slow to finish."""
    import torch
    from transformers import GenerationConfig, pipeline
    asr = pipeline("automatic-speech-recognition", model=model_name, torch_dtype=torch.float16, device=0)
    try:                                  # fine-tuned copies often carry an old generation config that never stops
        asr.model.generation_config = GenerationConfig.from_pretrained(base)
    except Exception as e:  # noqa: BLE001
        log(tag, "kept its own generation config:", repr(e)[:120])
    kw = {"language": "hi", "task": "transcribe", "max_new_tokens": 225}
    table, t0 = {}, time.time()
    for k in range(0, len(files), 16):
        part = files[k:k + 16]
        try:
            outs = asr([{"raw": load16(p), "sampling_rate": 16000} for p in part], batch_size=16, generate_kwargs=kw)
        except Exception as e:  # noqa: BLE001
            log(tag, "batch failed", k, repr(e)[:160])
            if k == 0:
                raise
            continue
        for p, o in zip(part, outs):
            table[(p.parent.name, p.stem)] = o["text"].strip()
        if k % 320 == 0:
            log(tag, k, len(files), "|", outs[0]["text"][:60])
        if k == 64 and (time.time() - t0) / 80 * len(files) > 5400:
            raise RuntimeError(f"{tag} too slow: {time.time() - t0:.0f} s for 80 clips")
    TIMES[tag + "_s"] = time.time() - t0
    del asr
    torch.cuda.empty_cache()
    return table


def listen_vasista(tag):
    """The Hindi-tuned Whisper. First through the fast runtime (convert it once), else through transformers."""
    repo, d = "vasista22/whisper-hindi-large-v2", T / "vasista_ct2"
    try:
        conv = ("from ctranslate2.converters import TransformersConverter; "
                f"TransformersConverter('{repo}').convert('{d}', quantization='float16', force=True)")
        code = subprocess.run([sys.executable, "-c", conv]).returncode
        if code or not (d / "model.bin").exists():
            raise RuntimeError(f"convert exit {code}")
        from huggingface_hub import hf_hub_download
        for f in ("tokenizer.json", "preprocessor_config.json"):
            try:
                hf_hub_download(repo, f, local_dir=str(d))
            except Exception as e:  # noqa: BLE001
                log(tag, "no", f, "in the repo:", repr(e)[:80])
        log(tag, "converted:", sorted(x.name for x in d.iterdir()))
        good = listen_fw(tag, str(d))
        if good >= 0.9 * len(list(CLIPS.glob("*/*.wav"))):
            return
        log(tag, "fast runtime heard only", good, "clips; trying transformers")
    except Exception as e:  # noqa: BLE001
        log(tag, "fast runtime failed:", repr(e)[:300])
    write_results(tag, listen_hf(repo, sorted(CLIPS.glob("*/*.wav")), tag))


def keep_clips():
    """Sample clips to listen to at home: the chosen lines, in the first voice, under <id>.<kind>.wav."""
    keep = W / "listen"
    keep.mkdir(exist_ok=True)
    n = 0
    for voice, kinds in VOICES.items():
        if voice != "pratham":
            continue
        for it in items:
            if it.get("listen"):
                for kind in kinds:
                    src = CLIPS / voice / f"{key(it.get(kind) or '-')}.wav"
                    if kind != "ours_first" and src.exists():
                        shutil.copy(src, keep / f"{it['id']}.{kind}.wav"); n += 1
    if n:
        sh(f"cd {W} && tar cf listen.tar listen")
    shutil.rmtree(keep, ignore_errors=True)


try:
    keep_clips()
except Exception as e:  # noqa: BLE001
    log("KEEP FAILED", repr(e)[:200])

every = sorted(CLIPS.glob("*/*.wav"))
log(len(every), "clips to hear")
for tag in CONF["listeners"]:
    try:
        if tag == "smoke":
            listen_fw("smoke", os.environ.get("WHISPER", "tiny"))
        elif tag == "whisper_large_v3":
            good = listen_fw(tag, "large-v3")
            if good < 0.9 * len(every):       # faster-whisper could not use the GPU here: same model, other runtime
                write_results(tag, listen_hf("openai/whisper-large-v3", every, tag, base="openai/whisper-large-v3"))
        elif tag == "whisper_hindi_vasista":
            listen_vasista(tag)
    except Exception as e:  # noqa: BLE001
        log("LISTENER FAILED", tag, repr(e)[:400])
    save_times()

ctc = [t for t in CONF["listeners"] if t in ("mms_1b_hin", "indicwav2vec_hin")]
t0 = time.time()
procs = [(t, subprocess.Popen([sys.executable, str(T / "ctc.py"), t, str(n % 2), str(CLIPS), str(T / f"heard_{t}.jsonl")], env=ENV))
         for n, t in enumerate(ctc)]
for t, p in procs:
    code = p.wait()
    TIMES[t + "_s"] = time.time() - t0
    try:
        log("listen", t, "exit", code)
        write_results(t, read_heard([T / f"heard_{t}.jsonl"]))
    except Exception as e:  # noqa: BLE001
        log("LISTENER FAILED", t, repr(e)[:400])
save_times()
log("all done")
