"""Make the folder `kaggle kernels push` takes: run.py with the benchmark lines inside, and kernel-metadata.json.

    python3 kaggle/make_kit.py <kaggle username> --job a [--out <folder>] [--name stem-vaani-a]

The work is cut into jobs so several accounts can run side by side. Every job hears its clips with all four
recognisers. Download each job's output into results/<job>/ ; bench/score_audio.py reads them all together.
"""
import argparse, base64, csv, json, random, re, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from stemvaani import normalize  # noqa: E402
from stemvaani import numbers_hi as N  # noqa: E402


EARS = ["whisper_large_v3", "whisper_hindi_vasista", "mms_1b_hin", "indicwav2vec_hin"]
Q7, Q1, Q14 = "Qwen/Qwen2.5-7B-Instruct", "Qwen/Qwen2.5-1.5B-Instruct", "Qwen/Qwen2.5-14B-Instruct"
JOBS = {
    # the main table: the voice in our apps reads every way of preparing the text
    "a": dict(nemo=0, llms=[[Q7, 0, [["llm7b", "short"]]], [Q1, 0, [["llm1b", "short"]]]],
              voices={"pratham": ["raw", "numonly", "ours", "ours_first", "ref", "llm7b", "llm1b"]}),
    # the same test in two more voices, so the result is not one voice's habit
    "b": dict(nemo=0, llms=[], voices={"priyamvada": ["raw", "numonly", "ours", "ours_first", "ref"],
                                       "mms": ["raw", "numonly", "ours", "ours_first", "ref"]}),
    # stronger outside tools: NVIDIA NeMo's Hindi rules, and the 7B model shown 24 worked examples
    "c": dict(nemo=1, llms=[[Q7, 0, [["llm7bfs", "long"]]]], voices={"pratham": ["nemo", "llm7bfs"]}),
    # a model twice the size (4-bit), with 4 and with 24 worked examples
    "d": dict(nemo=0, llms=[[Q14, 1, [["llm14b", "short"], ["llm14bfs", "long"]]]], voices={"pratham": ["llm14b", "llm14bfs"]}),
    # the 14B model again with 24 examples (its first try ran out of GPU memory), and the voice test of its 4-example text
    "e": dict(nemo=0, llms=[[Q14, 1, [["llm14bfs", "long"]]]], voices={"pratham": ["llm14b", "llm14bfs"]}),
}


def numbers_only(text):
    """What teams do by hand today: digits become Hindi number words, every other sign stays."""
    text = re.sub(r"(?<=\d),(?=\d{2,3}(?!\d))", "", text)
    return re.sub(r"\d+(?:\.\d+)?", lambda m: N.number(m.group()), text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("account")
    ap.add_argument("--out", default=str(ROOT.parent / "stem-vaani-work/kit"))
    ap.add_argument("--job", default="a", choices=sorted(JOBS))
    ap.add_argument("--name", default="")
    a = ap.parse_args()
    a.name = a.name or "stem-vaani-" + a.job
    conf = dict(JOBS[a.job], job=a.job, listeners=EARS)
    items = []
    first = json.loads((ROOT / "bench/first_run_readings.json").read_text())      # what the tool said before a blind set was used
    for name in ("items.tsv", "heldout.tsv", "heldout2.tsv"):
        p = ROOT / "bench" / name
        if not p.exists():
            print("missing", p); continue
        for r in csv.DictReader(open(p), delimiter="\t", quoting=csv.QUOTE_NONE):
            items.append(dict(id=r["id"], set=name.split(".")[0], cat=r["cat"], kind_of_line=r["kind"], raw=r["written"],
                              numonly=numbers_only(r["written"]), ours=normalize(r["written"]), ref=r["spoken"]))
            if r["id"] in first:
                items[-1]["ours_first"] = first[r["id"]]
    if a.job == "e":              # text the 14B model already wrote in job d
        done = json.loads((ROOT / "results/d/llm14b.json").read_text())
        for it in items:
            it["llm14b"] = done.get(it["raw"], "")
    rnd = random.Random(7)
    pool = [it for it in items if it["raw"] != it["ours"] and it["kind_of_line"] != "noisy"]
    for it in rnd.sample(pool, min(60, len(pool))):
        it["listen"] = 1
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    data = base64.b64encode(zlib.compress(json.dumps(items, ensure_ascii=False).encode(), 9)).decode()
    code = (ROOT / "kaggle/run.py").read_text().replace('"@@DATA@@"', '"' + data + '"', 1)
    code = code.replace('"@@CONF@@"', json.dumps(json.dumps(conf)), 1)
    (out / "run.py").write_text(code)
    (out / "kernel-metadata.json").write_text(json.dumps({
        "id": f"{a.account}/{a.name}", "title": a.name, "code_file": "run.py", "language": "python", "kernel_type": "script",
        "is_private": "true", "enable_gpu": "true", "enable_internet": "true", "machine_shape": "NvidiaTeslaT4",
        "dataset_sources": [], "kernel_sources": [], "competition_sources": [], "model_sources": []}, indent=1))
    print(len(items), "items ->", out, f"({len(code) // 1024} kB)")


if __name__ == "__main__":
    main()
