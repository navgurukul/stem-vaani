"""Text-level score: does the text step's output MEAN what the reference reading means?

    python3 bench/score_text.py [--style shuddh] [--show] [--pairs]

gold = meaning(reference reading); ours = meaning(normalize(written)). An item passes when the two token lists are equal.
--pairs scores caption -> spoken pairs from lesson-video scripts instead (bench/wild/video_pairs.tsv, columns repo, file,
caption, say). NavGurukul's own 778 pairs are not public, so that file is not in this repo.
"""
import argparse
import collections
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from stemvaani import normalize, meaning, compare  # noqa: E402
from stemvaani import numbers_hi as N  # noqa: E402
import re  # noqa: E402


def numbers_only(text):
    """The baseline: what teams do by hand today. Digits become Hindi number words, nothing else changes."""
    return re.sub(r"\d+(?:\.\d+)?", lambda m: N.number(m.group()), text.replace(",", "") if re.search(r"\d,\d", text) else text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--style", default="classroom")
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--pairs", action="store_true")
    ap.add_argument("--set", default="items", help="items (the set the rules were tuned on) or heldout (written blind)")
    a = ap.parse_args()
    if a.pairs:
        if not (HERE / "wild/video_pairs.tsv").exists():
            raise SystemExit("bench/wild/video_pairs.tsv is not in this repo: the lesson scripts are not public.")
        rows = [dict(id=f"pair-{k}", cat=r["repo"], kind="wild", written=r["caption"], spoken=r["say"])
                for k, r in enumerate(csv.DictReader(open(HERE / "wild/video_pairs.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE))]
    else:
        rows = list(csv.DictReader(open(HERE / f"{a.set}.tsv"), delimiter="\t", quoting=csv.QUOTE_NONE))
    if a.pairs:
        return pairs(rows, a)
    systems = {"stem-vaani": lambda t: normalize(t, a.style)}
    tally = {s: collections.defaultdict(lambda: [0, 0, 0, 0]) for s in systems}
    for r in rows:
        gold = meaning(r["spoken"])
        for name, fn in systems.items():
            said = fn(r["written"])
            got = meaning(said)
            err, n = compare(gold, got)
            for key in ("all", r["cat"], "kind:" + r["kind"]):
                t = tally[name][key]
                t[0] += 1; t[1] += err == 0; t[2] += err; t[3] += n
            if a.show and name == "stem-vaani" and err:
                print(f"{r['id']}  {r['written']}\n   said: {said}\n   ref : {r['spoken']}\n   got : {' '.join(got)}\n   gold: {' '.join(gold)}\n")
    keys = sorted(tally["stem-vaani"], key=lambda k: (k != "all", k.startswith("kind:"), k))
    print(f"{'':18}" + "".join(f"{s:>28}" for s in systems))
    print(f"{'group':14}{'n':>4}" + "".join(f"{'meaning kept':>16}{'token errors':>12}" for _ in systems))
    for k in keys:
        line = f"{k:14}{tally['stem-vaani'][k][0]:>4}"
        for s in systems:
            n, ok, err, tot = tally[s][k]
            line += f"{100 * ok / n:>15.1f}%{100 * err / max(tot, 1):>11.1f}%"
        print(line)


def inside(small, big):
    return any(big[k:k + len(small)] == small for k in range(len(big) - len(small) + 1))


def pairs(rows, a):
    """Each piece the step wrote must mean what the person who wrote the video script said at that place."""
    from stemvaani import pieces
    n_piece = ok_piece = n_line = ok_line = 0
    for r in rows:
        gold = meaning(r["spoken"])
        made = [p for p, m in pieces(r["written"], a.style) if m]
        bad = [p for p in made if meaning(p) and not inside(meaning(p), gold)]
        n_piece += len(made); ok_piece += len(made) - len(bad)
        n_line += 1; ok_line += not bad
        if a.show and bad:
            print(f"{r['written']}\n   ours : {' | '.join(bad)}\n   human: {r['spoken']}\n")
    print(f"lines {n_line}, every piece agrees with the human reading: {ok_line} ({100 * ok_line / n_line:.1f}%)")
    print(f"pieces {n_piece}, agree: {ok_piece} ({100 * ok_piece / n_piece:.1f}%)")


if __name__ == "__main__":
    main()
