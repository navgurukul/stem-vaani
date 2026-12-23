"""Make the folder `kaggle kernels push` takes: run.py with the benchmark lines inside, and kernel-metadata.json.

    python3 kaggle/make_kit.py <kaggle username> [--out <folder>] [--name stem-vaani-bench]
"""
import argparse, base64, csv, json, random, re, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from stemvaani import normalize  # noqa: E402
from stemvaani import numbers_hi as N  # noqa: E402


def numbers_only(text):
    """What teams do by hand today: digits become Hindi number words, every other sign stays."""
    text = re.sub(r"(?<=\d),(?=\d{2,3}(?!\d))", "", text)
    return re.sub(r"\d+(?:\.\d+)?", lambda m: N.number(m.group()), text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("account")
    ap.add_argument("--out", default=str(ROOT.parent / "stem-vaani-work/kit"))
    ap.add_argument("--name", default="stem-vaani-bench")
    a = ap.parse_args()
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
    rnd = random.Random(7)
    pool = [it for it in items if it["raw"] != it["ours"] and it["kind_of_line"] != "noisy"]
    for it in rnd.sample(pool, min(60, len(pool))):
        it["listen"] = 1
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    data = base64.b64encode(zlib.compress(json.dumps(items, ensure_ascii=False).encode(), 9)).decode()
    code = (ROOT / "kaggle/run.py").read_text().replace('"@@DATA@@"', '"' + data + '"')
    (out / "run.py").write_text(code)
    (out / "kernel-metadata.json").write_text(json.dumps({
        "id": f"{a.account}/{a.name}", "title": a.name, "code_file": "run.py", "language": "python", "kernel_type": "script",
        "is_private": "true", "enable_gpu": "true", "enable_internet": "true", "machine_shape": "NvidiaTeslaT4",
        "dataset_sources": [], "kernel_sources": [], "competition_sources": [], "model_sources": []}, indent=1))
    (out / "items.json").write_text(json.dumps(items, ensure_ascii=False, indent=0))
    print(len(items), "items ->", out, f"({len(code) // 1024} kB)")


if __name__ == "__main__":
    main()
