"""Audio-level score: a voice SPEAKS each line, a recogniser LISTENS, and we ask whether the maths survived.

    python3 bench/score_audio.py [results folder] [--show ours] [--json out.json]

The results folder holds what kaggle/run.py made, one sub-folder per job (results/a, results/b ...): each has
results_<recogniser>.jsonl (id, voice, kind, text, heard) and items_with_llm.json. All jobs are read together.
Nothing here needs a GPU.

For every line: gold = meaning(the hand-written reference reading). A clip passes when meaning(what the recogniser
heard) is the same list of maths tokens. Kinds of text the voice was given:
  raw      the written line as it is: what a stock voice does today
  numonly  digits turned into Hindi number words, every sign left alone: what our teams do by hand today
  ours     stem-vaani's reading (rules only, runs on a phone)
  ours_first  what stem-vaani said on a blind set BEFORE that set was used to fix it (blind sets only)
  llm7b    an open 7B LLM asked to rewrite the line for a Hindi voice (needs a GPU server)
  llm1b    an open 1.5B LLM, the size that could just about run on a phone
  llm7bfs  the 7B LLM shown 24 worked examples instead of 4
  llm14b, llm14bfs  an open 14B LLM (4-bit), with 4 and with 24 worked examples
  nemo     NVIDIA NeMo text processing, Hindi rules: the existing open tool for this job
  ref      the hand-written reference reading itself: the CEILING of this test, since voice and recogniser both slip
"""
import argparse
import collections
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from stemvaani import meaning, compare  # noqa: E402

KINDS = ["raw", "numonly", "nemo", "llm1b", "llm7b", "llm7bfs", "llm14b", "llm14bfs", "ours_first", "ours", "ref"]
TEXT_KINDS = ["nemo", "llm1b", "llm7b", "llm7bfs", "llm14b", "llm14bfs", "ours_first", "ours"]
NAMES = {"raw": "written line as is", "numonly": "numbers written out by hand", "llm1b": "1.5B LLM rewrite",
         "llm7b": "7B LLM rewrite", "llm7bfs": "7B LLM, 24 examples", "llm14b": "14B LLM rewrite",
         "llm14bfs": "14B LLM, 24 examples", "nemo": "NVIDIA NeMo Hindi rules", "ours": "stem-vaani (rules)", "ours_first": "stem-vaani before it saw the set", "ref": "reference reading (ceiling)"}


def wilson(ok, n):
    """95% interval for a pass rate."""
    if not n:
        return 0.0, 0.0
    z, p = 1.96, ok / n
    mid = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * (mid - half), 100 * (mid + half)


def load(folder):
    items = {}
    for name in ("items", "heldout", "heldout2"):
        for r in csv.DictReader(open(HERE / f"{name}.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE):
            items[r["id"]] = dict(set=name, cat=r["cat"], line=r["kind"], written=r["written"], gold=meaning(r["spoken"]))
    runs, seen = {}, set()
    for p in sorted(Path(folder).rglob("results_*.jsonl")):
        tag = p.stem[len("results_"):]
        for line in open(p):
            r = json.loads(line)
            k = (tag, r["id"], r["voice"], r["kind"])
            if k not in seen:                  # the same clip from two jobs: keep the first
                seen.add(k); runs.setdefault(tag, []).append(r)
    return items, runs


def rewrites(folder):
    """Every job's items_with_llm.json, joined by line id."""
    out = {}
    for p in sorted(Path(folder).rglob("items_with_llm.json")):
        for it in json.load(open(p)):
            out.setdefault(it["id"], {}).update({k: v for k, v in it.items() if v not in (None, "")})
    return out


def score(items, rows):
    """-> {(voice, kind, group): [lines, passed, token errors, tokens]} and the failing rows."""
    tally = collections.defaultdict(lambda: [0, 0, 0, 0])
    fails = []
    for r in rows:
        it = items.get(r["id"])
        if it is None or r["heard"].startswith("!ERROR"):
            continue
        got = meaning(r["heard"])
        err, n = compare(it["gold"], got)
        for group in ("all", "set:" + it["set"], "cat:" + it["cat"], "line:" + it["line"], f"set:{it['set']}|line:{it['line']}"):
            t = tally[(r["voice"], r["kind"], group)]
            t[0] += 1; t[1] += err == 0; t[2] += err; t[3] += n
        if err:
            fails.append((r, it, got))
    return tally, fails


def text_level(items, folder):
    """Before any voice: does each rewrite, as TEXT, mean what the reference means?"""
    tally = collections.defaultdict(lambda: [0, 0, 0, 0])
    for it in rewrites(folder).values():
        base = items.get(it["id"])
        if base is None:
            continue
        for kind in TEXT_KINDS:
            if it.get(kind) is None:
                continue
            err, n = compare(base["gold"], meaning(it[kind]))
            for group in ("all", "set:" + base["set"]):
                t = tally[(kind, group)]
                t[0] += 1; t[1] += err == 0; t[2] += err; t[3] += n
    return tally


def table(tally, voice, groups, kinds):
    head = f"| text given to the voice | " + " | ".join(g.replace("set:items", "tuned set").replace("set:heldout2", "blind set 2").replace("set:heldout", "blind set 1") for g in groups) + " |"
    out = [head, "|---|" + "---:|" * len(groups)]
    for kind in kinds:
        cells = []
        for g in groups:
            n, ok, err, tot = tally.get((voice, kind, g), [0, 0, 0, 0])
            cells.append(f"{100 * ok / n:.1f}% ({100 * err / max(tot, 1):.1f}% tok, n={n})" if n else "–")
        if any(c != "–" for c in cells):
            out.append(f"| {NAMES[kind]} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default=str(HERE.parent / "results"))
    ap.add_argument("--show", default="", help="print failing lines of this kind (e.g. ours)")
    ap.add_argument("--voice", default="pratham")
    ap.add_argument("--run", default="")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    items, runs = load(a.folder)
    summary = {"runs": {}, "text": {}}
    for run, rows in runs.items():
        if a.run and a.run != run:
            continue
        tally, fails = score(items, rows)
        voices = sorted({v for v, _, _ in tally})
        print(f"\n## Recogniser: {run}  ({len(rows)} clips)\n")
        print("Each cell: lines whose maths the recogniser heard back whole (token error rate, number of lines).\n")
        for voice in voices:
            print(f"### Voice: {voice}\n")
            print(table(tally, voice, ["all", "set:items", "set:heldout", "set:heldout2"], KINDS), "\n")
        v = a.voice if a.voice in voices else voices[0]
        cats = sorted({g for _, _, g in tally if g.startswith("cat:")})
        print(f"### By kind of content, voice {v}, all lines\n")
        print(table(tally, v, cats, KINDS), "\n")
        print(f"### By kind of line, voice {v}\n")
        print(table(tally, v, ["line:clean", "line:noisy", "line:hard"], KINDS), "\n")
        summary["runs"][run] = {f"{vo}|{k}|{g}": dict(n=t[0], ok=t[1], err=t[2], tok=t[3], ci=wilson(t[1], t[0]))
                                for (vo, k, g), t in tally.items()}
        if a.show:
            for r, it, got in fails:
                if r["kind"] == a.show and r["voice"] == v:
                    print(f"{r['id']}  {it['written']}\n   given: {r['text']}\n   heard: {r['heard']}\n   got  : {' '.join(got)}\n   gold : {' '.join(it['gold'])}\n")
    tl = text_level(items, a.folder)
    if tl:
        print("\n## Before any voice: is the rewritten TEXT right?\n")
        print("| rewrite | all | tuned set | blind set 1 | blind set 2 |\n|---|---:|---:|---:|---:|")
        for kind in TEXT_KINDS:
            if not tl.get((kind, "all")):
                continue
            cells = []
            for g in ("all", "set:items", "set:heldout", "set:heldout2"):
                n, ok, err, tot = tl.get((kind, g), [0, 0, 0, 0])
                cells.append(f"{100 * ok / n:.1f}% ({100 * err / max(tot, 1):.1f}% tok)" if n else "–")
            print(f"| {NAMES[kind]} | " + " | ".join(cells) + " |")
            summary["text"].update({f"{kind}|{g}": dict(zip(("n", "ok", "err", "tok"), tl.get((kind, g), [0, 0, 0, 0])))
                                    for g in ("all", "set:items", "set:heldout", "set:heldout2")})
    summary["times"] = {}
    for t in sorted(Path(a.folder).rglob("times.json")):
        summary["times"].update({f"{t.parent.name}/{k}": v for k, v in json.load(open(t)).items()})
    if a.json:
        Path(a.json).write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
