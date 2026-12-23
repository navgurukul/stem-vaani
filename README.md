# stem-vaani

Reads written maths and science aloud in Hindi, the way a Hindi-medium teacher says it.

A text-to-speech voice is given `x² − 5x + 6 = 0` or `H₂SO₄` or `72 km/h` and has to say something. Stock voices
skip the signs, spell them wrong, or read them in English. stem-vaani is the small step that sits before the voice
and writes the line out in words first:

| Written | What stem-vaani hands to the voice |
|---|---|
| `x² − 5x + 6 = 0` | एक्स स्क्वेयर माइनस पाँच एक्स प्लस छह, बराबर शून्य |
| `H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O` | एच टू एस ओ फ़ोर प्लस टू एन ए ओ एच देता है एन ए टू एस ओ फ़ोर प्लस टू एच टू ओ |
| `बस की चाल 72 km/h है, यानी 20 m/s।` | बस की चाल बहत्तर किलोमीटर प्रति घंटा है, यानी बीस मीटर प्रति सेकंड। |
| `2 1/2 किलो चीनी ₹45/kg पर` | ढाई किलो चीनी पैंतालीस रुपये प्रति किलोग्राम पर |
| `कक्षा 10:30 बजे शुरू होगी।` | कक्षा साढ़े दस बजे शुरू होगी। |
| `F = ma, जहाँ m = 5 kg और a = 2 m/s²` | एफ़ बराबर एम ए, जहाँ एम बराबर पाँच किलोग्राम और ए बराबर दो मीटर प्रति वर्ग सेकंड |
| `P(3, −2) और Q(−1, 4) के बीच की दूरी` | पी तीन कॉमा माइनस दो और क्यू माइनस एक कॉमा चार के बीच की दूरी |

It is rules only: about 1,500 lines of plain Python, no packages, no model, no network. One line takes about
70 microseconds on a laptop, so it fits in front of an on-device voice on a low-cost phone.

It was built as an answer to three open problems posted by [bodhan.ai](https://bodhan.ai/research/problems)
(IIT Madras, AI for Education), on its [text-to-speech page](https://bodhan.ai/research/problems/vertical/tts):

- **O56, a robust STEM text frontend for TTS**: `stemvaani.normalize()`.
- **O59, a benchmark for code-mixed STEM pronunciation**: `bench/`, 944 lines with hand-written reference readings,
  and 778 real caption-and-reading pairs from NavGurukul's own lesson videos.
- **O78, scoring "STEM safety" by listening back**: `stemvaani.meaning()`, which turns any text or any recogniser's
  transcript into a list of maths tokens, so "did the maths survive the voice?" becomes a yes or no per line.

It covers Hindi only for now. The problem statement asks for many languages: see Limits.

## Use it

```python
from stemvaani import normalize, meaning, compare

normalize("3/4 + 1/8 = 7/8")                    # 'तीन बटा चार प्लस एक बटा आठ, बराबर सात बटा आठ'
normalize("x² − 5x + 6 = 0", style="shuddh")    # 'एक्स का वर्ग ऋण पाँच एक्स धन छह, बराबर शून्य'

meaning("तीन बटा चार प्लस एक बटा आठ बराबर सात बटा आठ")   # ['3', '/', '4', '+', '1', '/', '8', '=', '7', '/', '8']
compare(meaning("3/4 + 1/8 = 7/8"), meaning("तीन बटा चार प्लस एक बटा आठ"))   # (token errors, tokens in the first)
```

Two styles: `classroom` (प्लस, माइनस, स्क्वेयर, रूट: how most classrooms speak) and `shuddh` (धन, ऋण, का वर्ग,
वर्गमूल: textbook Hindi).

What it reads: whole numbers in the Indian system (लाख, करोड़), decimals, fractions and mixed fractions, percent,
ratios, powers, roots, brackets, algebra with Latin and Greek letters, trigonometry and logs, coordinates, angles,
units and compound units, money, dates, clock times, years, ordinals, ranges, phone numbers, chemical formulae,
ions and reaction arrows. It also has to decide what a sign means from what is around it: `x` as a letter or as
"times", a dash as minus or as "to", a slash as a fraction or as "or", `!` as a factorial or as an exclamation,
`He` as helium or as an English word.

## How it is tested

Three sets of lines, each with a reading written by hand, never by the tool.

| Set | Lines | What it is |
|---|---:|---|
| `bench/items.tsv` | 614 | Made from templates in `bench/make_bench.py`. **The rules were tuned on this set.** |
| `bench/heldout.tsv` | 180 | Written by a separate agent that never saw the rules. Scored once untouched, then used to fix faults. |
| `bench/heldout2.tsv` | 150 | Written the same way, by a fresh agent, after those fixes. Scored once untouched, then also used to fix faults. |
| `bench/wild/video_pairs.tsv` | 778 | Real lines from NavGurukul lesson-video scripts: the caption on screen and what a person wrote for the voice. |

A line passes when `meaning(our reading)` is the same token list as `meaning(the hand-written reading)`. So
"प्लस" against "धन", or "ढाई" against "दो सही एक बटा दो", count as the same; a dropped sign or a wrong number
does not.

RESULTS_GO_HERE

## Limits, said plainly

- **Hindi only.** The frontend and the listener share one set of Hindi tables. Another language needs its own
  number words, unit names and classroom words; the code that decides what a sign means would carry over.
- **The listener and the frontend share tables**, so the text-level score cannot catch a word that both get wrong
  in the same way. The audio-level test (a real voice, an outside recogniser) and people listening are the checks
  on that.
- **Words in Roman script are left as they are** ("area nikalo" stays Roman). Turning Roman Hindi into Devanagari
  is another problem (bodhan's O58 and O30).
- **Numbers inside English sentences** are read in Hindi ("in 2023" becomes "दो हज़ार तेईस"), where a speaker
  might say them in English.
- **Style is a choice.** Chemical formulae are read letter by letter with English digit names (एच टू ओ), and
  multiplication tables are not read the पहाड़ा way (सात अट्ठे छप्पन). Both are what most classrooms do, not all.
- **No layout.** It reads one line of text. Stacked fractions, matrices, long division and LaTeX are not handled.
- The recogniser in the audio test can itself mishear, or quietly tidy what it hears. That is why the same test is
  run with the hand-written reading (the ceiling), with three recognisers, and with people.

## Files

```
stemvaani/normalize.py    the text step: normalize(text, style) and pieces(text, style)
stemvaani/listen.py       the listener: meaning(text) and compare(want, heard)
stemvaani/numbers_hi.py   Hindi number words, years, ordinals, halves and quarters
stemvaani/lexicon.py      letters, units, functions, elements, formulae, cue words
bench/                    the test sets, score_text.py, score_audio.py
kaggle/                   make_kit.py and run.py: the one GPU session that speaks and listens to every line
results/                  what that session sent back
tests/                    python3 -m unittest discover tests
```

Run the checks:

```bash
python3 -m unittest discover tests
python3 bench/score_text.py --set heldout2
python3 bench/score_text.py --pairs
python3 bench/score_audio.py results
```
