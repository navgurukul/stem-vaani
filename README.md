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
- **O59, a benchmark for code-mixed STEM pronunciation**: `bench/`, 944 lines with hand-written reference readings.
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

A letter or a slash that can mean two things is decided by the words of the line: `3m + 5m = 8m` is algebra unless the
line measures something (रस्सी, लंबाई), `4 A` is amperes but not in `कक्षा 4 A`, `Ω` is ओम beside प्रतिरोध or मात्रक, and
`किलोमीटर/लीटर` is "प्रति" while `मीटर/सेंटीमीटर` is "या". When you hand over only a piece cut out of a sentence, pass the
sentence too: `normalize("Ω", around=sentence)`.

`3m` can be three metres or three times m. This is how it is decided, and the same for `g s l h A V N W J`:

1. The line uses the letter as a number (`m = 4`, `m का मान`, `m निकालो`, `3m + 5`): it is the letter.
2. The line measures something with that unit (रस्सी, लंबाई, कपड़ा; क्षेत्रफल for `12m²`, आयतन for `8m³`): it is the unit,
   whatever the caller says.
3. Neither: the caller can say it. `normalize("हम 3m लिखते हैं", letters="m")` gives हम तीन एम लिखते हैं; without `letters` it is
   metres. Say it line by line, not for a whole lesson.
4. Both, or neither with nothing said by the caller: the reading is a guess. `doubtful(line)` lists these, for a person to
   decide before the line is recorded: `doubtful("हम 3m लिखते हैं")` gives `[('3m', 'neither')]`.

`m = 2, h = 5m` has clues for both too, since `h` is usually a height. A number written apart from its letter (`3 m`) is a unit
unless the caller says otherwise. `12m²` alone, with no such word, is read as the letter and is not listed.

## How it is tested

Three sets of lines, each with a reading written by hand, never by the tool.

| Set | Lines | What it is |
|---|---:|---|
| `bench/items.tsv` | 614 | Made from templates in `bench/make_bench.py`. **The rules were tuned on this set.** |
| `bench/heldout.tsv` | 180 | Written by a separate agent that never saw the rules. Scored once untouched, then used to fix faults. |
| `bench/heldout2.tsv` | 150 | Written the same way, by a fresh agent, after those fixes. Scored once untouched, then also used to fix faults. |
| Lesson-video pairs (**not in this repo**) | 778 | Real lines from NavGurukul lesson-video scripts: the caption on screen and what a person wrote for the voice. The scripts are not public, so this row cannot be re-run from here. |

A line passes when `meaning(our reading)` is the same token list as `meaning(the hand-written reading)`. So
"प्लस" against "धन", or "ढाई" against "दो सही एक बटा दो", count as the same; a dropped sign or a wrong number
does not.

## Results

### As text (no voice)

| Set | Lines | Meaning kept | Token errors |
|---|---:|---:|---:|
| Tuned set | 614 | 100.0% | 0.0% |
| Blind set 1, first run, untouched | 180 | **90.6%** | 4.2% |
| Blind set 2, first run, untouched | 150 | **88.7%** | 3.6% |
| Blind sets after their faults were fixed (no longer blind) | 330 | 100.0% | 0.0% |
| Real lesson-video scripts (not in this repo): every piece agrees with what a person wrote for the voice | 778 | 96.7% | |

The honest number for new, unseen lines is about 9 in 10. Each blind set found about 17 faults; all were fixed, and
the next blind set found a different 17. The saved first-run output is in `bench/heldout_first_run.txt` and
`bench/heldout2_first_run.txt`.

### Through a real voice and a recogniser

Every line was spoken by a stock Hindi voice and heard back by a speech recogniser. A line passes when the maths
in the transcript is the same token list as the maths in the hand-written reading. 17,900 clips, three voices,
three recognisers, on free Kaggle GPUs (`kaggle/`).

The voice our apps use (Piper `hi_IN-pratham` on sherpa-onnx 1.13.8), heard by Whisper large-v3, all 944 lines:

| Text given to the voice | Lines heard back whole | Token errors | Tuned set (614) | Blind set 1 (180) | Blind set 2 (150) |
|---|---:|---:|---:|---:|---:|
| The written line as it is (a stock voice today) | 12.3% | 42.8% | 14.8% | 10.0% | 4.7% |
| Digits written out as number words, signs left alone | 15.1% | 43.2% | 18.6% | 10.0% | 7.3% |
| NVIDIA NeMo text processing, Hindi rules | 26.5% | 41.2% | 30.9% | 18.9% | 17.3% |
| Qwen2.5 1.5B rewrite, 4 examples | 5.2% | 63.5% | 5.2% | 7.2% | 2.7% |
| Qwen2.5 7B rewrite, 4 examples | 13.2% | 46.6% | 13.5% | 13.9% | 11.3% |
| Qwen2.5 14B (4-bit) rewrite, 4 examples | 16.7% | 45.1% | 17.9% | 16.7% | 12.0% |
| Qwen2.5 7B rewrite, 24 examples | 22.4% | 35.9% | 23.1% | 20.6% | 21.3% |
| Qwen2.5 14B (4-bit) rewrite, 24 examples | 25.7% | 33.1% | 28.2% | 24.4% | 17.3% |
| **stem-vaani (rules)** | 62.9% | 10.7% | 65.1% | 55.6% | 62.7% |
| Hand-written reading (the ceiling) | 62.5% | 11.5% | 63.8% | 56.7% | 64.0% |

- **stem-vaani reaches the ceiling of this test**: 62.9% against 62.5% for readings written by hand. The gap to
  100% is the voice and the recogniser slipping, not the text: the hand-written reading loses the same lines.
- **On the 330 blind lines, with the readings the tool gave before it had seen them**: 186 lines heard back whole
  (56.4%), against 198 (60.0%) for the hand-written readings, 60 (18.2%) for NeMo, 69 (20.9%) for the 7B model and
  70 (21.2%) for the 14B model with 24 examples, and 25 (7.6%) for the line as written.
- **A stock voice gets about 1 line in 8 right**, and writing the digits out by hand barely helps (15.1%), because
  the signs, powers, units and formulae are still unread.
- **NVIDIA NeMo's Hindi rules**, the existing open tool for this job, leave notation unread on 562 of 879 lines
  (`4x² = 36` becomes `4x²= छत्तीस`), read `₹1,200` as "एक रुपए, दो सौ", and spell Roman-script Hindi words out
  letter by letter.
- **The open language models get the number words wrong.** `71 - 26 = 45` came back from the 7B model as
  "सत्ताहते माइनस छप्पन, बराबर चौरात्ते". More examples in the prompt help; a bigger model helped less.
  The best of them, 14B with 24 examples, still turned `1200 का 10 % कितना होगा?` into Chinese.

The same result in every voice and with every recogniser (lines heard back whole):

| Recogniser | Voice | As written | Digits only | stem-vaani | Hand-written reading |
|---|---|---:|---:|---:|---:|
| Whisper large-v3 | Piper pratham | 12.3% | 15.1% | 62.9% | 62.5% |
| Whisper large-v3 | Piper priyamvada | 14.5% | 16.0% | 61.3% | 58.2% |
| Whisper large-v3 | MMS-TTS Hindi | 0.3% | 3.0% | 22.7% | 23.3% |
| Whisper Hindi (vasista22, large-v2) | Piper pratham | 6.1% | 6.6% | 31.8% | 31.1% |
| Whisper Hindi (vasista22, large-v2) | Piper priyamvada | 4.6% | 5.5% | 24.2% | 23.0% |
| Whisper Hindi (vasista22, large-v2) | MMS-TTS Hindi | 0.3% | 2.6% | 18.9% | 19.3% |
| MMS-1B, Hindi (no language model) | Piper pratham | 3.1% | 3.0% | 21.2% | 20.8% |
| MMS-1B, Hindi (no language model) | Piper priyamvada | 3.3% | 3.8% | 22.8% | 21.8% |
| MMS-1B, Hindi (no language model) | MMS-TTS Hindi | 0.3% | 1.3% | 10.0% | 9.3% |

The absolute numbers fall with weaker voices and recognisers, but in all nine cells stem-vaani is level with the
hand-written reading and several times above the written line.

The language models as text, before any voice, and what they cost:

| Rewrite | Lines whose text means what the reference means | Seconds per line |
|---|---:|---:|
| Qwen2.5 1.5B, 4 examples | 10.2% | 0.44 on two T4 GPUs |
| Qwen2.5 7B, 4 examples | 17.7% | 0.90 on two T4 GPUs |
| Qwen2.5 14B (4-bit), 4 examples | 22.5% | 5.19 on two T4 GPUs |
| Qwen2.5 7B, 24 examples | 30.9% | 2.38 on two T4 GPUs |
| Qwen2.5 14B (4-bit), 24 examples | 36.2% | 11.62 on two T4 GPUs |
| stem-vaani (rules) | 100.0% | 0.00007 on a laptop CPU |

NeMo takes 0.014 seconds a line on a CPU. A model that needs a GPU server and seconds per line cannot run inside an
offline phone app; the rules can.

Full tables by set, by kind of content and by kind of line: `results/report.md`. Every transcript:
`results/<job>/results_<recogniser>.jsonl`.

### People listening

Machine scores are a floor, not a verdict. A blind listening page (8 lines, each read three ways: as written, by
stem-vaani, from the hand-written reading; 24 clips, shuffled, neutral names) is ready in `listening/kit`. The key
that says which clip is which stays out of the kit until every rating is in. **No one has rated it yet**, so
nothing here says how the readings sound to a person.

## Limits, said plainly

- **Hindi only. Marathi is not covered**, although it is written in the same script: a Marathi line would get Hindi number
  words and Hindi unit names. The frontend and the listener share one set of Hindi tables. Another language needs its own
  number words, unit names and classroom words; the code that decides what a sign means would carry over.
- **The listener and the frontend share tables**, so the text-level score cannot catch a word that both get wrong
  in the same way. The audio-level test (a real voice, an outside recogniser) and people listening are the checks
  on that.
- **Words in Roman script are left as they are** ("area nikalo" stays Roman). Turning Roman Hindi into Devanagari
  is another problem (bodhan's O58 and O30).
- **Some pairs stay a guess.** `ग्राम/लीटर` with no number and no word such as घनत्व is read "या", `ma` or `mv` is read as
  a product only beside its subject (बल, संवेग), and `5 K` is kelvin unless the line speaks of followers, views or rupees.
- **Numbers inside English sentences** are read in Hindi ("in 2023" becomes "दो हज़ार तेईस"), where a speaker
  might say them in English.
- **Style is a choice.** Chemical formulae are read letter by letter with English digit names (एच टू ओ), and
  multiplication tables are not read the पहाड़ा way (सात अट्ठे छप्पन). Both are what most classrooms do, not all.
- **No layout.** It reads one line of text. Stacked fractions, matrices, long division and LaTeX are not handled.
- The recogniser in the audio test can itself mishear, or quietly tidy what it hears. That is why the same test is
  run with the hand-written reading (the ceiling), with three recognisers, and with people. The best pairing
  hears only 62.5% of hand-written readings back whole, so this test can rank ways of preparing text; it cannot
  say that a reading is right.
- **The scorer was tuned on transcripts.** A recogniser writes बरावर for बराबर and "किलो ग्राम" for किलोग्राम. The
  spellings the scorer accepts (`HEARD` and `looser()` in `stemvaani/listen.py`) were collected from transcripts
  of the hand-written readings only, and apply to every row alike. Before that step the numbers were lower for
  every row and in the same order (`results/summary_before_tuning.json`: stem-vaani 48.2%, ceiling 47.4%, as
  written 11.7%).
- A recogniser writes "x" both for a spoken "एक्स" and a spoken "इंटू". The scorer keeps "x" as the letter.
- One of the four planned recognisers (IndicWav2Vec Hindi) is a gated model and was not run.

## Files

```
stemvaani/normalize.py    the text step: normalize(text, style), doubtful(text) and pieces(text, style)
stemvaani/listen.py       the listener: meaning(text) and compare(want, heard)
stemvaani/numbers_hi.py   Hindi number words, years, ordinals, halves and quarters
stemvaani/lexicon.py      letters, units, functions, elements, formulae, cue words
bench/                    the test sets, score_text.py, score_audio.py
kaggle/                   make_kit.py and run.py: the GPU jobs that speak and listen to every line
results/                  what those jobs sent back, and report.md
listening/                the blind listening kit (clips and key are not in git)
tests/                    python3 -m unittest discover tests
```

Run the checks:

```bash
python3 -m unittest discover tests
python3 bench/score_text.py --set heldout2
python3 bench/score_audio.py results
```

## Licence

[GNU Affero General Public License v3.0](LICENSE) (AGPL-3.0). If you change this code and offer it to
people, including over a network, you must share your changed source under the same licence.

The voices, recognisers and language models used in the tests are not part of this repo and keep their own licences.
