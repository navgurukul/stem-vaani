"""The listener: any text (a reference reading, a recogniser's transcript, written notation) -> its maths meaning
as a list of tokens, so that two ways of saying one thing compare equal.

    meaning("तीन एक्स स्क्वेयर प्लस दो")   == meaning("3x² + 2")  == ['3', 'x', '^', '2', '+', '2']
    meaning("एच टू एस ओ फ़ोर")           == meaning("H2SO4")     == ['h', '2', 's', 'o', '4']

Only notation counts: numbers, letters used as symbols, operators, units. Ordinary words are skipped. It shares the
tables of the text step but none of its rules, and accepts every reading we know of a sign (प्लस, धन, जोड़).
"""
import re
import unicodedata

from . import lexicon as L
from . import numbers_hi as N
from .normalize import canon


def plain(text):
    """One spelling per sound: no nukta, anusvara for chandrabindu, lower case."""
    text = unicodedata.normalize("NFD", text).replace("\u093c", "").replace("\u0901", "\u0902")
    return unicodedata.normalize("NFC", text).lower()


LOOSE = str.maketrans({"ठ": "ट", "थ": "त", "ख": "क", "घ": "ग", "छ": "च", "झ": "ज", "ढ": "ड", "ध": "द", "फ": "प", "भ": "ब",
                       "ौ": "ो", "ै": "े", "ी": "ि", "ू": "ु", "ं": None, "्": None, "ॉ": "ा", "ण": "न", "ष": "श"})


def loose(word):
    """A word as it sounds, for the spellings a recogniser gives it: साथ for सात, नो for नौ, बारा for बारह."""
    word = plain(word).translate(LOOSE)
    return re.sub(r"(ह|ा|ः)$", "", word) if len(word) > 2 else word


VALUE = {plain(w): n for n, w in enumerate(N.ONES)}
VALUE.update({plain(k): v for k, v in {
    "जीरो": 0, "ज़ीरो": 0, "सिफर": 0, "छः": 6, "छे": 6, "पांच": 5, "पन्द्रह": 15, "अठाईस": 28, "इकत्तीस": 31, "चवालीस": 44,
    "अठावन": 58, "उन्यासी": 79, "अठासी": 88, "अठानवे": 98, "निन्यानबे": 99, "सत्तानबे": 97, "छियानबे": 96, "पंचानबे": 95,
    "चौरानबे": 94, "तिरानबे": 93, "बानबे": 92, "इक्यानबे": 91, "पंचानवे": 95, "पचानबे": 95, "उन्तीस": 29, "उनत्तीस": 29,
    "इक्कावन": 51, "तिरेपन": 53, "चौअन": 54, "पचपन": 55, "उनसठ": 59, "तिरेसठ": 63, "चौसठ": 64, "छियासठ": 66,
    "सरसठ": 67, "अरसठ": 68, "उन्हत्तर": 69, "इकत्तर": 71, "तिरासी": 83, "नवासी": 89, "नब्बे": 90, "नौवे": 90}.items()})
LOOSE_VALUE = {}
for _w, _n in VALUE.items():
    LOOSE_VALUE.setdefault(loose(_w), _n)
TIMES = {"सौ": 100, "सो": 100, "हजार": 1000, "लाख": 100000, "करोड": 10000000, "अरब": 10 ** 9,
         "हंड्रेड": 100, "थाउजेंड": 1000, "hundred": 100, "thousand": 1000}
EN_VALUE = {plain(w): n for n, w in enumerate(N.EN_ONES)}
EN_VALUE.update({plain(w): n for n, w in N.EN_TENS.items()})
EN_VALUE.update({plain(k): v for k, v in {
    "वन": 1, "टू": 2, "तू": 2, "थ्री": 3, "फोर": 4, "फॉर": 4, "फाइव": 5, "फाईव": 5, "सिक्स": 6, "सेवेन": 7, "एट": 8, "ऐट": 8,
    "नाइन": 9, "नाईन": 9, "टेन": 10, "ट्वेल्व": 12, "ट्वेंटी": 20, "थर्टी": 30, "फोर्टी": 40, "फिफ्टी": 50,
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "zero": 0}.items()})
ROMAN = dict(ek=1, do=2, teen=3, tin=3, char=4, chaar=4, paanch=5, panch=5, chhe=6, chhah=6, cheh=6, saat=7, sat=7,
             aath=8, aat=8, nau=9, das=10, bees=20, bis=20, tees=30, chalis=40, pachas=50, sau=100, hazaar=1000,
             hazar=1000, hajar=1000, lakh=100000, shunya=0)
POINT = {"दशमलव", "पॉइंट", "पोइंट", "पाइंट", "प्वाइंट", "point"}
HALVES = {"डेढ": 1.5, "ढाई": 2.5}
SHIFTS = {"साढे": 0.5, "सवा": 0.25, "पौने": -0.25}

# phrases first (longest first), then single words
PHRASES = [(plain(a), b) for a, b in [
    ("स्क्वेयर रूट", "sqrt"), ("स्क्वायर रूट", "sqrt"), ("अंडर रूट", "sqrt"), ("क्यूब रूट", "cbrt"), ("square root", "sqrt"),
    ("cube root", "cbrt"), ("इज़ इक्वल टू", "="), ("इक्वल टू", "="), ("इक्वल्स टू", "="), ("equal to", "="),
    ("के बराबर", "="), ("टू द पावर", "^"), ("रेज़ टू", "^"), ("की घात", "^"), ("की पावर", "^"), ("to the power", "^"),
    ("डिवाइडेड बाई", "/"), ("डिवाइड बाई", "/"), ("divided by", "/"), ("इज़ टू", ":"), ("is to", ":"),
    ("देता है", "->"), ("देते हैं", "->"), ("टेंड्स टू", "->"), ("बराबर नहीं", "!="), ("नॉट इक्वल", "!="),
    ("लेस दैन", "<"), ("ग्रेटर दैन", ">"), ("less than", "<"), ("greater than", ">"), ("से छोटा", "<"), ("से बड़ा", ">"),
    ("प्लस माइनस", "+-"), ("का वर्ग", "^ 2"), ("का घन", "^ 3"), ("वर्ग मूल", "sqrt"), ("घन मूल", "cbrt"),
    ("ब्रैकेट बंद", ""), ("कोष्ठक बंद", ""), ("के अंदर", ""), ("एल एन", "ln"),
    ("इलेक्ट्रॉन वोल्ट", "ev"), ("किलोवाट घंटा", "kwh"),
]]
PHRASES.sort(key=lambda p: -len(p[0]))

WORD = {}


def _add(token, *words):
    for w in words:
        WORD[plain(w)] = token


_add("+", "प्लस", "धन", "जोड़", "जमा", "plus", "+")
_add("-", "माइनस", "ऋण", "रिण", "रिन", "घटा", "घटाव", "minus", "-", "−", "–")
_add("*", "गुणा", "गुना", "गुणे", "गुने", "इंटू", "इनटू", "टाइम्स", "into", "times", "multiply", "×", "*", "·")
_add("/", "भाग", "भागा", "बटा", "बटे", "बट्टा", "अपॉन", "अपोन", "upon", "over", "÷", "/", "डिवाइड", "डिवाइडेड")
_add("by", "बाई", "by")      # "तीन बाई चार" is 3/4, but "बारह बाई दस फुट" is 12 × 10
_add("=", "बराबर", "इक्वल", "इक्वल्स", "ईक्वल", "equals", "equal", "=")
_add("^ 2", "स्क्वेयर", "स्क्वायर", "स्कवेयर", "स्क्वैर", "square", "squared", "²")
_add("^ 3", "क्यूब", "क्युब", "cube", "cubed", "³")
_add("pre2", "वर्ग")      # "वर्ग मीटर": the square belongs to the unit that FOLLOWS
_add("pre3", "घन")
_add("^", "घात", "पावर", "पॉवर", "power", "^")
_add("sqrt", "रूट", "वर्गमूल", "मूल", "root", "√")
_add("cbrt", "घनमूल", "∛")
_add("%", "प्रतिशत", "परसेंट", "पर्सेंट", "percent", "%")
_add("per", "प्रति", "per")
_add("whole", "होल", "पूरा", "पूरे", "whole")
_add(":", "अनुपात", "रेशियो", "ratio", ":")
_add("<", "लेस", "<")
_add(">", "ग्रेटर", ">")
_add("->", "गिव्स", "→", "एरो")
_add("!", "फ़ैक्टोरियल", "फैक्टोरियल", "factorial")
_add("mod", "मॉड", "mod")
_add("sahi", "सही")
_add("bajkar", "बजकर")
_add("inf", "अनंत", "इनफिनिटी", "∞")
_add("rs", "रुपये", "रुपया", "रुपए", "रूपये", "रूपए", "रुपय", "rupees", "rupee", "₹", "rs")
_add("paise", "पैसे", "पैसा")
_add("deg", "डिग्री", "°", "degree", "degrees")
_add("celsius", "सेल्सियस", "सेल्सियश", "celsius", "सेंटीग्रेड")
_add("angle", "कोण", "एंगल", "∠")
_add("triangle", "त्रिभुज", "ट्रायंगल", "△")
_add("", "ब्रैकेट", "कोष्ठक", "ऑफ़", "दैन", "इज़")
for _f, _said in L.FUNCTIONS.items():
    _add(_f if _f != "csc" else "cosec", _said, _f)
_add("cos", "कोस", "कॉस")
_add("log", "लॉग", "लोग")
for _ch, (_said, _tok) in L.GREEK.items():
    _add(_tok, _said, _ch, _tok)
_add("pi", "पाय", "पाइ")
for _sym, (_one, _many, _tok) in L.UNITS.items():
    _add(_tok, _one, *([_many] if _many else []))
    if len(_sym) > 1:
        WORD.setdefault(plain(_sym), _tok)
_add("h", "घंटा", "घंटे", "घंटों", "घण्टा", "घण्टे", "आवर", "hour", "hours")
_add("s", "सेकंड", "सेकेंड", "सेकण्ड", "second", "seconds")
_add("min", "मिनट", "मिनिट", "minute", "minutes")
_add("km", "किलोमीटर", "किमी", "kilometre", "kilometer")
_add("m", "मीटर", "metre", "meter")
_add("cm", "सेंटीमीटर", "सेमी", "सेन्टीमीटर")
_add("kg", "किलोग्राम", "किलो", "किग्रा")
_add("l", "लीटर", "लिटर", "litre", "liter")

LETTER = {plain(said): ch for ch, said in L.LETTERS.items()}
LETTER.update({plain(k): v for k, v in {"एफ": "f", "एच्": "h", "डबल्यू": "w", "डब्लू": "w", "ऐक्स": "x", "एक्ष": "x", "वाय": "y",
                                        "जेड": "z", "ज़ी": "z", "ज़ैड": "z", "क्यु": "q", "ex": "x", "why": "y"}.items()})
# letter names that are also everyday Hindi words: a letter only beside other notation
WEAK = {plain(w) for w in ("के", "ए", "ई", "ओ", "जी", "आई", "सी", "पी", "टी", "यू", "वी", "बी", "डी", "एम", "एन", "एल", "आर", "एस", "जे")}
NOT_K_BEFORE = {plain(w) for w in ("बराबर", "अंदर", "लिए", "साथ", "बाद", "पास", "ऊपर", "नीचे", "बीच", "बारे", "रूप", "कारण")}
UNIT_TOKENS = {v[2] for v in L.UNITS.values() if " " not in v[2]} | {"h", "s", "min", "km", "m", "cm", "kg", "l", "rs", "deg"}

SPLIT = re.compile(r"\x01|\d+(?:\.\d+)?|[\u0900-\u0963\u0966-\u097f]+|[A-Za-z]+|[^\s\w]|_")
_CHEMLIKE = re.compile(r"(?:[A-Z][a-z]?)+")


def _latin(word):
    """Tokens for a Latin word a recogniser wrote: a known word, a formula's letters, or nothing."""
    low = word.lower()
    if low in WORD:
        return WORD[low].split()
    if low in EN_VALUE:
        return ["#" + str(EN_VALUE[low])]
    if low in LETTER:
        return [LETTER[low]]
    if len(word) <= 2 and low not in L.STOPWORDS:
        return list(low)
    if len(word) <= 6 and _CHEMLIKE.fullmatch(word) and all(e in L.ELEMENTS for e in re.findall(r"[A-Z][a-z]?", word)) \
            and (len(word) <= 4 or not word.isupper()) and low not in L.STOPWORDS:
        return list(low)
    if word.isupper() and len(word) <= 4:
        return list(low)
    return []


def meaning(text):
    """The notation in a piece of text, as tokens."""
    text = canon(text)
    text = re.sub(r"(?<=\d),(?=\d{2,3}\b)", "", text)
    text = re.sub(r"(?<=[\u0900-\u097f])-|-(?=[\u0900-\u097f])", " ", text)      # x-अक्ष, धीरे-धीरे: a hyphen, not a minus
    text = re.sub(r"\.{2,}", " \x01 ", text)      # a written pause: "सात सौ... चौदह" is still 714
    flat = " " + " ".join(plain(x) for x in SPLIT.findall(text)) + " "
    for said, tok in PHRASES:
        flat = flat.replace(" " + " ".join(SPLIT.findall(said)) + " ", " \x00" + tok.replace(" ", "\x00") + " ")
    raw = flat.split()
    # pass 1: every word -> ("tok", t) | ("num", value, kind) | ("weak", letter) | ("skip",)
    items = []
    for k, w in enumerate(raw):
        if w == "\x01":
            items.append(("soft",))
        elif w.startswith("\x00"):
            items += [("tok", t) for t in w[1:].split("\x00") if t]
            if w == "\x00":
                items.append(("skip",))
        elif re.fullmatch(r"\d+(?:\.\d+)?", w):
            items.append(("num", w, "fig"))
        elif w in POINT:
            items.append(("point",))
        elif w in VALUE or w in TIMES or w in HALVES or w in SHIFTS:
            items.append(("hi", w))
        elif w in EN_VALUE:
            items.append(("en", EN_VALUE[w]))
        elif w in WEAK:
            items.append(("weak", LETTER[w], raw[k + 1] if k + 1 < len(raw) else ""))
        elif w in LETTER:
            items.append(("tok", LETTER[w]))
        elif w in WORD:
            items += [("tok", t) for t in WORD[w].split()] or [("skip",)]
        elif re.fullmatch(r"[a-z]+", w):
            orig = None
            items += [("tok", t) if not t.startswith("#") else ("en", int(t[1:])) for t in _latin(_original(text, w))] or [("skip",)]
        elif w in ("आधा", "आधे", "आधी", "हाफ"):
            items += [("num", "1", "w"), ("tok", "/"), ("num", "2", "w")]
        elif w in ("चौथाई",):
            items += [("tok", "/"), ("num", "4", "w")]
        elif w in ("तिहाई",):
            items += [("tok", "/"), ("num", "3", "w")]
        elif loose(w) in LOOSE_VALUE and len(w) > 2 and w not in ("साथ", "बारे", "दोनों", "तीनों", "चारों"):
            items.append(("hi", next(k2 for k2, v in VALUE.items() if v == LOOSE_VALUE[loose(w)])))
        elif w in (",", ".", "।", "?", "!", ";"):
            items.append(("stop",))
        else:
            items.append(("skip",))
    # pass 2: number words -> numbers
    out, i = [], 0
    while i < len(items):
        it = items[i]
        if it[0] in ("hi", "num", "en"):
            val, i = _number(items, i)
            out += val
        elif it[0] == "point":
            i += 1
        else:
            out.append(it)
            i += 1
    # pass 3: weak letters count only beside notation
    toks = []
    strong = lambda x: x is not None and x[0] in ("tok", "n")
    for k, it in enumerate(out):
        if it[0] == "weak":
            a = next((x for x in reversed(out[:k]) if x[0] != "stop"), None)
            b = next((x for x in out[k + 1:] if x[0] != "stop"), None)
            weak = lambda x: x is not None and x[0] == "weak"
            near = strong(a) or strong(b) or weak(a) or weak(b)
            if it[1] == "k":
                letter = lambda x: weak(x) or (x is not None and x[0] == "tok" and len(x[1]) == 1 and x[1].isalpha()) \
                    or (x is not None and x[0] == "n" and x[2:] == ("en",))
                opish = b is None or (b[0] == "tok" and b[1] in "+-*/=^")
                near = (letter(b) or ((letter(a) or (a is not None and a[0] == "n")) and opish)) and it[2] not in NOT_K_BEFORE
            if near:
                toks.append(it[1])
        elif it[0] == "tok":
            toks.append(it[1])
        elif it[0] == "n":
            toks.append(it[1])
    # pass 3b: "दो सही एक बटा दो" is 2.5 and "दस बजकर तीस मिनट" is 10.5, as ढाई and साढ़े दस are
    k, merged = 0, []
    num = lambda x: re.fullmatch(r"\d+(?:\.\d+)?", x or "") is not None
    while k < len(toks):
        if k + 4 < len(toks) and num(toks[k]) and toks[k + 1] == "sahi" and num(toks[k + 2]) and toks[k + 3] == "/" and num(toks[k + 4]) and float(toks[k + 4]):
            merged.append(_fmt(float(toks[k]) + float(toks[k + 2]) / float(toks[k + 4])))
            k += 5
        elif k + 3 < len(toks) and num(toks[k]) and toks[k + 1] == "bajkar" and num(toks[k + 2]) and toks[k + 3] == "min":
            merged.append(_fmt(float(toks[k]) + float(toks[k + 2]) / 60))
            k += 4
        elif toks[k] in ("sahi", "bajkar"):
            k += 1
        else:
            merged.append(toks[k])
            k += 1
    toks = merged
    LENGTHS = {"ft", "m", "cm", "mm", "km", "inch", "in", "yard"}
    toks = [("*" if k + 2 < len(toks) and toks[k + 2] in LENGTHS else "/") if t == "by" else t for k, t in enumerate(toks)]
    # pass 4: units: "वर्ग मीटर" and "मीटर स्क्वेयर" are m2; a slash between units is "per"
    res, k = [], 0
    pre = []
    for j, t in enumerate(toks):
        if t in ("pre2", "pre3") and j + 1 < len(toks) and toks[j + 1] in UNIT_TOKENS:
            pre.append("\x03" + t[-1])
        elif t in ("pre2", "pre3"):
            pre += ["^", t[-1]]
        elif pre and pre[-1].startswith("\x03"):
            pre[-1] = t + pre[-1][1]
        else:
            pre.append(t)
    toks = pre
    while k < len(toks):
        t = toks[k]
        if t == "^" and k + 2 < len(toks) and toks[k + 1] in ("2", "3") and toks[k + 2] in UNIT_TOKENS:
            res.append(toks[k + 2] + toks[k + 1])
            k += 3
        elif t in UNIT_TOKENS and k + 2 < len(toks) and toks[k + 1] == "^" and toks[k + 2] in ("2", "3"):
            res.append(t + toks[k + 2])
            k += 3
        elif t == "/" and res and re.sub(r"\d$", "", res[-1]) in UNIT_TOKENS and k + 1 < len(toks) and re.sub(r"\d$", "", toks[k + 1]) in UNIT_TOKENS | {"^"}:
            res.append("per")
            k += 1
        else:
            res.append(t)
            k += 1
    return res


def _original(text, low):
    m = re.search(r"(?<![A-Za-z])" + re.escape(low) + r"(?![A-Za-z])", text, re.I)
    return m.group() if m else low


def _fmt(n):
    return str(int(n)) if n == int(n) else repr(round(n, 6)).rstrip("0")


def _number(items, i):
    """Read one or more numbers starting at items[i]; returns ([("n", text), ...], next index)."""
    out = []
    total, cur, after, shift = 0, None, "", 0

    def flush():
        nonlocal total, cur, after, shift
        if total or cur is not None:
            out.append(("n", _fmt(total + (cur or 0))))
        total, cur, after, shift = 0, None, "", 0
    while i < len(items):
        it = items[i]
        if it[0] == "soft":
            nxt = items[i + 1] if i + 1 < len(items) else ("",)
            if after in ("hundred", "big") and nxt[0] == "hi" and nxt[1] not in SHIFTS and not (nxt[1] in VALUE and after == "hundred" and VALUE[nxt[1]] >= 100):
                i += 1
                continue
            break
        if it[0] == "point":
            # the digits after the point
            j, frac = i + 1, ""
            while j < len(items) and ((items[j][0] == "hi" and VALUE.get(items[j][1], 99) < 10) or (items[j][0] == "en" and items[j][1] < 10)
                                      or (items[j][0] == "num" and items[j][1].isdigit() and not frac)):
                frac += str(VALUE[items[j][1]]) if items[j][0] == "hi" else str(items[j][1])
                j += 1
            if not frac:
                break
            whole = total + (cur or 0)
            total, cur, after, shift = 0, None, "", 0
            if j < len(items) and items[j][0] == "hi" and TIMES.get(items[j][1], 0) >= 1000:      # एक दशमलव पाँच लाख
                out.append(("n", _fmt(float(f"{_fmt(whole)}.{frac}") * TIMES[items[j][1]])))
                j += 1
            else:
                out.append(("n", f"{_fmt(whole)}.{frac}"))
            i = j
            continue
        if it[0] == "num" and "." in it[1] and i + 1 < len(items) and items[i + 1][0] == "hi" and TIMES.get(items[i + 1][1], 0) >= 1000:
            flush()
            out.append(("n", _fmt(float(it[1]) * TIMES[items[i + 1][1]])))      # 1.5 लाख
            i += 2
            continue
        if it[0] == "num":
            flush()
            out.append(("n", it[1].lstrip("0") or "0") if "." not in it[1] and not (len(it[1]) > 1 and it[1][0] == "0") else ("n", it[1]))
            i += 1
            # "97 सौ": a figure, then a multiplier, are two numbers
            continue
        if it[0] == "en":
            v = it[1]
            if cur is not None and after == "en-tens" and v < 10:
                cur, after = cur + v, "done"
            else:
                flush()
                if v >= 20 and v % 10 == 0:
                    cur, after = v, "en-tens"
                else:
                    out.append(("n", str(v), "en"))
            i += 1
            continue
        if it[0] != "hi":
            break
        w = it[1]
        if w in SHIFTS:
            flush()
            shift = SHIFTS[w]
        elif w in TIMES:
            n = (cur if cur is not None else 1) + shift
            shift = 0
            if TIMES[w] == 100:
                cur, after = n * 100, "hundred"
            else:
                total, cur, after = total + n * TIMES[w], None, "big"
        else:
            v = VALUE[w] if w in VALUE else HALVES[w]
            if cur is None:
                cur, shift = v + shift, 0
                if after == "big":
                    after = "afterbig"
            elif after == "hundred" and v < 100:
                cur, after = cur + v, "done"
            else:
                flush()
                cur = v
            if cur == 0 and total == 0 and not (i + 1 < len(items) and items[i + 1][0] == "point"):
                flush()
        i += 1
    flush()
    return out, i


def compare(want, heard):
    """Edit distance between two token lists: (errors, len(want)). 0 errors means the notation came through whole."""
    a, b = want, heard
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] != b[j - 1]))
        prev = cur
    return prev[-1], len(a)
