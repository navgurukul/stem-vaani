"""The text step: maths and science notation inside Hindi, Hinglish or English text -> words a Hindi voice can say.

    from stemvaani import normalize
    normalize("3x² + 2x − 5 = 0")            # तीन एक्स स्क्वेयर प्लस दो एक्स माइनस पाँच, बराबर शून्य
    normalize("H2SO4 का सूत्र")                 # एच टू एस ओ फ़ोर का सूत्र
    normalize("चाल 20 km/h है", style="shuddh")

Rules only, no model, no dependencies: it runs on a phone before the voice does. Words that are already words are
left alone. style="classroom" says what a Hindi-medium teacher says (प्लस, स्क्वेयर, रूट); style="shuddh" uses the
textbook's Hindi terms (धन, का वर्ग, वर्गमूल).
"""
import functools
import re
import unicodedata

from . import lexicon as L
from . import numbers_hi as N

DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
SUP_CHARS = "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿˣʸ⁽⁾"
SUP = str.maketrans(SUP_CHARS, "0123456789+-nxy()")
SUB_CHARS = "₀₁₂₃₄₅₆₇₈₉₊₋ₙₓ"
SUB = str.maketrans(SUB_CHARS, "0123456789+-nx")
VULGAR = {"½": "1/2", "¼": "1/4", "¾": "3/4", "⅓": "1/3", "⅔": "2/3", "⅕": "1/5", "⅛": "1/8"}
SAME = {"✕": "×", "✖": "×", "⨯": "×", "∗": "×", "⋅": "·", "∕": "/", "⁄": "/", "‐": "-", "‑": "-", "﹣": "-", "－": "-",
        "⟶": "→", "➝": "→", "➔": "→", "⇄": "⇌", "⟹": "⇒", "∶": ":", "˚": "°", "º": "°", "∆": "Δ", "√": "√"}


def _script(ch):
    """A raised letter (ᵐ) as \\x02m, so the pass below can join it to the raised signs next to it."""
    if ch in SUP_CHARS or ch in SUB_CHARS or ch in VULGAR:
        return ch
    d = unicodedata.decomposition(ch)
    if d.startswith("<super>") and len(d.split()) == 2:
        return "\x02" + chr(int(d.split()[1], 16))
    return ch


def _split_elements(w):
    """'na2so4' -> 'Na2SO4' if the letters can be read as element symbols, else None."""
    if not w:
        return ""
    if not w[0].isalpha():
        rest = _split_elements(w[1:])
        return None if rest is None else w[0] + rest
    for n in (2, 1):
        sym = w[:n].capitalize()
        if len(w[:n]) == n and w[:n].isalpha() and sym in L.ELEMENTS:
            rest = _split_elements(w[n:])
            if rest is not None:
                return sym + rest
    return None


def _typed_reaction(s):
    """h2so4 + 2naoh -> na2so4 + 2h2o, typed with no capitals: a whole line of formulae gets its capitals back."""
    if not re.search(r"->|→|=>", s) or re.search(r"[A-Z\u0900-\u097f]", s):
        return s
    words = re.findall(r"[a-z0-9()]*[a-z][a-z0-9()]*", s)
    fixed = {}
    for w in words:
        m = re.fullmatch(r"(\d*)([a-z][a-z0-9()]*)", w)
        body = _split_elements(m.group(2)) if m else None
        if body is None:
            return s
        fixed[w] = m.group(1) + body
    if len(words) < 2:
        return s
    return re.sub(r"[a-z0-9()]*[a-z][a-z0-9()]*", lambda m: fixed.get(m.group(), m.group()), s)


def canon(s: str) -> str:
    """One spelling for every sign: superscripts become ^2, subscripts _2, Devanagari digits 0-9, odd dashes one dash."""
    s = unicodedata.normalize("NFC", s).translate(DEV_DIGITS)

    def sup(m):
        t = m.group().translate(SUP)
        return "^" + (t if re.fullmatch(r"-?\w+|\d*[+-]|[+-]\w+", t) else "(" + t + ")")
    s = "".join(_script(ch) for ch in s)
    s = re.sub("[" + SUP_CHARS + "]+", sup, s)
    s = re.sub("[" + SUB_CHARS + "]+", lambda m: "_" + m.group().translate(SUB), s)
    s = s.replace("\x02", "^")
    s = re.sub(r"\^([a-z0-9]+)\^\(?([+-][a-z0-9]+)\)?", r"^(\1\2)", s)      # aᵐ⁺ⁿ: one exponent, m + n
    s = re.sub(r"(\d)?([½¼¾⅓⅔⅕⅛])", lambda m: (m.group(1) + " " if m.group(1) else "") + VULGAR[m.group(2)], s)
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"[\u00a0\u2000-\u200a\u202f]", " ", s).replace("\u200b", "")
    for a, b in SAME.items():
        s = s.replace(a, b)
    s = _typed_reaction(s)
    return re.sub(r"(?<![A-Za-z0-9])[a-z0-9()]{2,12}(?![A-Za-z0-9])",
                  lambda m: L.TYPED_FORMULAE.get(m.group(), m.group()), s)


# ---------------------------------------------------------------------------------------------------------------
# Chemical formulae: found on the string before anything else, since "Ca(OH)2" has no spaces to split on.
# ---------------------------------------------------------------------------------------------------------------
_EL = r"[A-Z][a-z]?"
_CNT = r"(?:_?\d+)?"
_GROUP = rf"\((?:{_EL}{_CNT})+\){_CNT}|\[(?:{_EL}{_CNT})+\]{_CNT}"
CHEM = re.compile(
    rf"(?<![A-Za-z0-9_^.])(?P<coef>\d+)?(?P<body>(?:{_EL}{_CNT}|{_GROUP})+)"
    rf"(?P<charge>\^\(?\d*[+\-−]\)?|[+\-−](?![A-Za-z0-9(=])(?=\s|$|[,.;)।]))?"
    rf"(?P<state>\((?:s|l|g|aq)\))?(?![A-Za-z_])")
_PART = re.compile(r"([(\[])|([)\]])(?:_?(\d+))?|([A-Z][a-z]?)(?:_?(\d+))?")
WORDLIKE = {"He", "In", "As", "At", "Be", "No", "Am", "Es", "Os", "Ho", "Re", "Mo", "Co", "Na", "Pa", "Ra", "Ne", "Th"}


def _chem_parts(body):
    return [m.groups() for m in _PART.finditer(body)]


def _chem_ok(m, ctx, arrow):
    parts = _chem_parts(m.group("body"))
    els = [p[3] for p in parts if p[3]]
    if not els or any(e not in L.ELEMENTS for e in els):
        return False
    plain = m.group("body").replace("_", "")
    counted = any(p[2] or p[4] for p in parts)
    if any(p[0] for p in parts) or (m.group("charge") or "").startswith("^"):
        return True
    if len(els) >= 2:
        if counted:
            return True
        if not plain.isupper():
            return True
        return ctx and plain in L.CAPS_FORMULAE
    if counted:
        return plain in L.SIMPLE_MOLECULES or ctx
    if len(plain) == 2:
        s, a, b = m.string, m.start(), m.end()
        if plain in WORDLIKE and re.match(r" [a-z]{2,}", s[b:]) and not m.group("coef"):
            return False      # "He went ...", "In the ...": English
        hindi_side = lambda x: not x.strip() or "\u0900" <= x.strip()[-1 if x is s[:a] else 0] <= "\u097f" or not x.strip()[-1 if x is s[:a] else 0].isalpha()
        alone = hindi_side(s[:a]) and hindi_side(s[b:]) and bool(re.search(r"[\u0900-\u097f]", s))
        return ctx and (plain not in WORDLIKE or arrow or bool(m.group("coef")) or bool(m.group("charge")) or alone)
    return arrow and ctx


def _find_chem(s):
    """start index -> match, for every formula in s that is really chemistry."""
    arrow = bool(re.search(r"→|->|⇌", s))
    low = s.lower()
    cue = arrow or any(c in low for c in L.CHEM_CUES)
    found = [m for m in CHEM.finditer(s)]
    sure = [m for m in found if _chem_ok(m, False, False)]
    ctx = cue or bool(sure)
    return {m.start(): m for m in found if _chem_ok(m, ctx, arrow)}


def _say_chem(m, w):
    out = []
    if m.group("coef"):
        out.append(N.english(int(m.group("coef"))))
    charge = m.group("charge") or ""
    for op, cl, clc, el, elc in _chem_parts(m.group("body")):
        if op:
            out.append(",")
        elif cl:
            if clc:
                out.append(w("whole") + " " + N.english(int(clc)))
        else:
            out.append(" ".join(L.LETTERS[c.lower()] for c in el))
            if elc:
                out.append(" ".join(N.english(int(c)) for c in elc) if charge and len(elc) > 1 else N.english(int(elc)))
    if charge:
        d = re.sub(r"\D", "", charge)
        if d:
            out.append(N.english(int(d)))
        out.append(w("minus") if charge.rstrip(")")[-1] in "-−" else w("plus"))
    if m.group("state"):
        out.append(L.STATES[m.group("state").strip("()")])
    return " ".join(out).replace(" ,", ",")


# ---------------------------------------------------------------------------------------------------------------
# Tokens
# ---------------------------------------------------------------------------------------------------------------
TOKEN = re.compile(r"""
  (?P<num>\d{1,3}(?:,\d{2,3})*,\d{3}(?:\.\d+)?|\d+\.\d+|(?<![\w.])\.\d+|\d+)
 |(?P<dev>[\u0900-\u0963\u0966-\u097F\u200c\u200d]+)
 |(?P<lat>[A-Za-z]+)
 |(?P<grk>[\u0370-\u03FF])
 |(?P<op><=|>=|!=|->|=>|\.\.\.|::|\+-|==|\S)
""", re.X)


class Tok:
    __slots__ = ("k", "s", "sp", "nl", "m")

    def __init__(self, k, s, sp, nl, m=None):
        self.k, self.s, self.sp, self.nl, self.m = k, s, sp, nl, m

    def __repr__(self):
        return f"{self.k}:{self.s}"


def tokens(s):
    s = re.sub(r"(?<![A-Za-z0-9])[a-z]{3,4}(?![A-Za-z0-9])", lambda m: L.TYPED_SURE.get(m.group(), m.group()), s)
    if any(c in s.lower() for c in L.CHEM_CUES):
        s = re.sub(r"(?<![A-Za-z0-9])[a-z]{3,4}(?![A-Za-z0-9])", lambda m: L.TYPED_PLAIN.get(m.group(), m.group()), s)
    chem = _find_chem(s)
    out, i, sp, nl = [], 0, False, True
    while i < len(s):
        if s[i].isspace():
            sp, nl, i = True, nl or s[i] == "\n", i + 1
            continue
        if i in chem:
            m = chem[i]
            out.append(Tok("chem", m.group(), sp, nl, m))
            i = m.end()
        else:
            m = TOKEN.match(s, i)
            out.append(Tok(m.lastgroup, m.group(), sp, nl))
            i = m.end()
        sp = nl = False
    return out


MATHOPS = set("+−×÷=^<>≤≥≠≈·*√±") | {"<=", ">=", "!=", "==", "+-"}
END_CLAUSE = set(".?!।;\n")
OPENERS, CLOSERS = "([{", ")]}"
GLUE_LEFT = set(",.;:?!।)]}%'\"”’")
EN_ORD = {"st", "nd", "rd", "th"}
ORD_STEM = {1: "पहल", 2: "दूसर", 3: "तीसर", 4: "चौथ", 6: "छठ"}


@functools.lru_cache(maxsize=None)
def _cue_words(words):
    return frozenset(unicodedata.normalize("NFC", words).lower().split())


TYPED_GREEK = {"pi": "π", "theta": "θ", "alpha": "α", "beta": "β"}


class _Step:
    def __init__(self, text, style, around="", letters=""):
        self.col = 1 if style == "shuddh" else 0
        self.never_units = frozenset(letters)
        self.around, self.known, self.doubts = around, {}, []
        self.t = tokens(canon(text))
        self.n = len(self.t)
        self.out = []          # (text, space before?, made by a rule?)
        self.pairs, self.close_say = {}, {}
        stack = []
        for i, t in enumerate(self.t):
            if t.k == "op" and t.s in OPENERS:
                stack.append(i)
            elif t.k == "op" and t.s in CLOSERS and stack:
                self.pairs[stack.pop()] = i
        self.bars = 0
        self.elec = any(t.s.lower() in ("ohm", "ohms", "volt", "volts", "amp", "ampere", "ω", "ओम", "वोल्ट", "एम्पियर", "प्रतिरोध", "धारा")
                        for t in self.t)
        self.coord = 0
        self.factorial = False
        self.words = set(re.findall(r"[a-z]+|[\u0900-\u0963]+", unicodedata.normalize("NFC", text + " " + around).lower()))

    # -- small helpers
    def w(self, key):
        return L.WORDS[key][self.col]

    def at(self, i):
        return self.t[i] if 0 <= i < self.n else None

    def op(self, i, chars):
        t = self.at(i)
        return bool(t) and t.k == "op" and t.s in chars

    def say(self, text, glue=False):
        if text:
            self.out.append((text, not glue, True))

    def copy(self, t):
        prev_made = bool(self.out) and self.out[-1][2]
        glue = (t.k == "op" and t.s in GLUE_LEFT) or (not t.sp and not prev_made and bool(self.out))
        if t.k == "op" and t.s == "-" and not t.sp:
            glue = True
        if self.out and self.out[-1][0].endswith("-") and not t.sp:
            glue = True
        self.out.append((t.s, not glue, False))

    def is_var(self, t, strict=True):
        """A Latin token that stands for one or more variables in an expression."""
        return bool(t) and t.k == "lat" and (len(t.s) == 1 or (len(t.s) <= 3 and (t.s.islower() or t.s.isupper())
                                                              and t.s.lower() not in (L.STOPWORDS if strict else L.NEVER_VARS)))

    def ends_operand(self, t):
        return bool(t) and (t.k in ("num", "grk", "chem") or self.is_var(t) or (t.k == "op" and t.s in ")]}|!%°"))

    def starts_operand(self, t):
        return bool(t) and (t.k in ("num", "grk", "chem") or self.is_var(t) or (t.k == "op" and t.s in "([{√∛|-−"))

    def in_run(self, i):
        """Is token i in an unbroken run of notation that has =, +, × or ÷ in it? Then its dash is a minus, not "to"."""
        mathy = lambda x: x.k in ("num", "grk") or (x.k == "lat" and len(x.s) == 1) or (x.k == "op" and (x.s in MATHOPS or x.s in "-–()/"))
        lo = hi = i
        while lo > 0 and mathy(self.t[lo - 1]):
            lo -= 1
        while hi + 1 < self.n and mathy(self.t[hi + 1]):
            hi += 1
        return any(x.k == "op" and x.s in "=+×÷−≠<>" for x in self.t[lo:hi + 1])

    def in_equation(self, i):
        """Is token i in a clause that has =, +, × or ÷ in it? (for a slash between words: लाभ / मूल्य)"""
        j = i
        while j >= 0 and not (self.t[j].k == "op" and self.t[j].s in END_CLAUSE) and not (j < i and self.t[j + 1].nl):
            j -= 1
        j += 1
        while j < self.n and not (self.t[j].k == "op" and self.t[j].s in END_CLAUSE) and not (j > i and self.t[j].nl):
            t = self.t[j]
            if t.k == "op" and t.s in "=+×÷−≠<>":
                return True
            if t.k == "lat" and t.s in "xX" and self.is_times(j):
                return True
            j += 1
        return False

    def is_times(self, i):
        t, a, b = self.t[i], self.at(i - 1), self.at(i + 1)
        if not (a and b and t.s in ("x", "X")):
            return False
        left = a.k == "num" or (a.k == "op" and a.s == ")")
        right = b.k == "num" or (b.k == "op" and b.s == "(")
        if left and right and t.sp == b.sp:
            return True
        one = lambda x: x.k == "num" or (x.k == "lat" and len(x.s) == 1 and x.s not in "xX")
        return t.sp and b.sp and one(a) and one(b)      # l x b x h

    def near(self, i, words, span=3):
        for j in range(max(0, i - span), min(self.n, i + span + 1)):
            if self.t[j].s in words or self.t[j].s.lower() in words:
                return True
        return False

    def cue(self, words):
        """Is one of these words in the line?"""
        return not self.words.isdisjoint(_cue_words(words if isinstance(words, str) else " ".join(words)))

    def label(self, j):
        """Is the capital letter at j, after a number, a name and not a unit? कक्षा 4 A; 5 K followers."""
        t, num, before = self.t[j], self.at(j - 1), self.at(j - 2)
        if not (t.k == "lat" and len(t.s) == 1 and t.s.isupper() and num and num.k == "num"):
            return False
        if self.op(j - 2, ".:-"):
            before = self.at(j - 3)
        return bool(before and before.s.lower() in L.LABEL_CUES) or (t.s == "K" and self.cue(L.THOUSAND_CUES))

    def like_terms(self, j):
        """The letter at j is stuck to a number in a sum of terms with that same letter: 3m + 5m = 8m. "unit" when the line
        measures something, "var" when not, None when there is no such sum."""
        t = self.t[j]
        if t.k != "lat" or len(t.s) != 1 or t.sp or not self.at(j - 1) or self.t[j - 1].k != "num":
            return None
        term = lambda k: self.at(k) and self.at(k + 1) and self.t[k].k == "num" and self.t[k + 1].k == "lat" \
            and self.t[k + 1].s == t.s and not self.t[k + 1].sp
        lo = hi = j - 1
        joins = lambda k: self.op(k, "+-−=")
        while joins(lo - 1) and term(lo - 3):
            lo -= 3
        while joins(hi + 2) and term(hi + 3):
            hi += 3
        if lo == hi or not any(self.op(k, "+-−") for k in range(lo, hi)):
            return None
        if joins(lo - 1) and lo > 1 or joins(hi + 2):               # the sum goes on with something else: algebra
            return "var"
        return "unit" if self.cue(L.MEASURE_CUES.get(t.s, "")) else "var"

    def bare_number(self, k):
        """The number at k counts nothing: no unit, percent or thing behind it. The 4 of m = 4, not of m = 4 kg."""
        t, nx = self.at(k), self.at(k + 1)
        return bool(t) and t.k == "num" and not (nx and (nx.s in L.UNITS or nx.s in L.HINDI_UNITS or nx.s in ("%", "°", "Ω", "μ")))

    def raised(self, j):
        """(the power on the letter at j, the index after it): "2" for m², m^2 and m2, "1" for a bare m."""
        nx, two = self.at(j + 1), self.at(j + 2)
        if self.op(j + 1, "^") and two:
            return two.s, j + 3
        if nx and nx.k == "num" and not nx.sp and nx.s in ("2", "3") and not (two and not two.sp and two.k in ("num", "lat")):
            return nx.s, j + 2
        return "1", j + 1

    def used_as_number(self, s):
        """Does the line use the letter s as a number? m = 4, m का मान, m निकालो, m + 5, 3m + 5, 3m = 15, 3m² + 2m.
        A number that is part of a working says nothing: F = 10 × 3 = 30N."""
        times = lambda j: bool(self.at(j)) and self.t[j].k == "lat" and self.is_times(j)
        first = lambda j: self.bare_number(j) and not self.op(j - 1, "+-−×÷*/^_=") and not times(j - 1)
        last = lambda j: self.bare_number(j) and not self.op(j + 1, "+-−×÷*/^_") and not times(j + 1)
        for k, t in enumerate(self.t):
            if t.k != "lat" or t.s != s:
                continue
            a, b, c = self.at(k - 1), self.at(k + 1), self.at(k + 2)
            if a and a.k == "num":
                if t.sp:
                    continue                                            # 3 m
                if self.like_terms(k) == "var":
                    return True                                         # 3m + 5m
                if self.op(k + 1, "+-−=") and self.bare_number(k + 2) or self.op(k - 2, "+-−=") and first(k - 3):
                    return True
                power, after = self.raised(k)
                if self.op(after, "+-−"):
                    x, y = self.at(after + 1), self.at(after + 2)
                    if self.bare_number(after + 1):
                        return True                                     # 3m² + 5
                    if x and x.k == "num" and y and y.s == s and not y.sp and self.raised(after + 2)[0] != power:
                        return True                                     # 3m² + 2m
                continue
            if self.op(k + 1, "=") and last(k + 2) or self.op(k - 1, "=") and first(k - 2):
                return True
            if self.op(k + 1, "+-−") and self.bare_number(k + 2) or self.op(k - 1, "+-−") and first(k - 2):
                return True
            if b and b.s in L.FIND_CUES:
                return True
            if b and b.s in ("का", "की", "के") and c and c.s in ("मान", "value") \
                    and not (self.at(k + 3) and self.t[k + 3].k == "num" and not self.bare_number(k + 3)):
                return True                                             # but not "g का मान 9.8 m/s²"
        return False

    def clues(self, j):
        """(the line uses the letter at j as a number, the line measures what the unit at j measures)"""
        s = self.t[j].s
        if s not in self.known:
            number = self.used_as_number(s) or bool(self.around) and _Step(self.around, "").used_as_number(s)
            self.known[s] = number, self.cue(L.MEASURE_CUES.get(s, "")) or (self.elec and s in "VA")
        number, measure = self.known[s]
        if s == "m" and not measure and self.at(j - 1) and self.t[j - 1].k == "num":
            measure = self.cue(L.POWER_CUES.get(self.raised(j)[0], ""))
        return number, measure

    def not_a_unit(self, j):
        """The caller says it is a letter here. The line's own measuring word is stronger, unless the line also uses it as a number."""
        return self.t[j].s in self.never_units and self.clues(j) != (False, True)

    def quantity(self, j):
        """h = 5m: the letter that is given the number at j - 1 usually stands for what this unit measures."""
        q, nx = self.at(j - 3), self.at(j + 1)
        return self.op(j - 2, "=") and bool(q) and q.k == "lat" and q.s in tuple(L.QUANTITIES.get(self.t[j].s, "")) \
            and not (nx and (nx.s in MATHOPS or nx.k in ("num", "lat") and not nx.sp))

    def doubt(self, j):
        """Why the reading of the letter stuck to the number before j is a guess: "both", "neither", or None when it is not one."""
        t = self.at(j)
        if not t or t.k != "lat" or t.sp or t.s not in L.LONE_UNITS or self.label(j) or (self.op(j + 1, "/") and self.unit_atom(j + 2)):
            return None
        number, measure = self.clues(j)
        if number and (measure or self.quantity(j)):
            return "both"
        if number or measure or t.s in self.never_units or self.unit_line(j) or not self.unit(j, False):
            return None
        return "neither"

    # -- numbers
    def int_at(self, i):
        t = self.at(i)
        return int(t.s.replace(",", "")) if t and t.k == "num" and t.s.replace(",", "").isdigit() else None

    def number(self, i):
        t = self.t[i]
        a = self.int_at(i)
        t1, t2, t3, t4 = self.at(i + 1), self.at(i + 2), self.at(i + 3), self.at(i + 4)
        tight = lambda *ts: all(x and not x.sp for x in ts)
        # 12/05/2024 and 12-05-2024
        if a is not None and t4 and tight(t1, t2, t3, t4) and t1.k == "op" and t1.s in "/-" and t3.s == t1.s:
            d, mth, y = a, self.int_at(i + 2), self.int_at(i + 4)
            if mth and y is not None and 1 <= d <= 31 and 1 <= mth <= 12 and (len(t4.s) == 4 or (t1.s == "/" and len(t4.s) == 2)):
                self.say(f"{N.cardinal(d)} {N.MONTHS[mth - 1]} {N.cardinal(y if y > 99 else 2000 + y)}")
                return i + 5
        # 10:30 बजे
        if a is not None and t2 and tight(t1, t2) and t1.s == ":" and t2.k == "num" and len(t2.s) == 2 and a <= 24 \
                and int(t2.s) < 60 and self.near(i, L.TIME_CUES, 4):
            mins = int(t2.s)
            j = i + 3
            nxt = self.at(j)
            easy = N.part(a, mins // 15, 4) if mins in (15, 30) else N.part(a % 12 + 1, 3, 4, before=True) if mins == 45 else None
            if easy and nxt and nxt.k == "dev" and nxt.s == "बजे":
                self.say(easy)      # साढ़े दस बजे
                return j
            self.say(N.cardinal(a) + (f" बजकर {N.cardinal(mins)} मिनट" if mins else ""))
            if nxt and nxt.k == "dev" and nxt.s == "बजे" and mins:
                j += 1
            elif nxt and nxt.k == "lat" and nxt.s.lower() in ("am", "pm"):
                self.say(" ".join(L.LETTERS[c] for c in nxt.s.lower()))
                j += 1
            return j
        # सत्र 2025-26
        if a is not None and len(t.s) == 4 and 1900 <= a <= 2099 and t1 and t1.s in "-–" and t2 and t2.k == "num" and tight(t1, t2) \
                and len(t2.s) == 2 and int(t2.s) == (a + 1) % 100:
            self.say(N.year(a) + " " + N.cardinal(int(t2.s)))
            return i + 3
        # 3-2 से जीता: a score
        if a is not None and t1 and t1.s in "-–" and t2 and t2.k == "num" and tight(t1, t2) and t2.s.isdigit() and a < 100 and not self.in_run(i):
            w3, w4, before = self.at(i + 3), self.at(i + 4), self.at(i - 1)
            won = w3 and w3.s == "से" and w4 and w4.k == "dev" and w4.s.startswith(("जीत", "हार", "आगे", "पीछे", "बराबरी", "पराजित", "हरा"))
            if won or (before and before.s in ("स्कोर", "स्कोरलाइन")) or (w3 and w3.s in ("की", "से") and w4 and w4.s in ("बढ़त", "जीत", "हार")):
                self.say(N.cardinal(a) + " " + N.cardinal(int(t2.s)))
                return i + 3
        # स्कोर 187/4: runs for wickets
        if a is not None and self.op(i + 1, "/") and t2 and t2.k == "num" and tight(t1, t2) and t2.s.isdigit() and int(t2.s) <= 10 < a \
                and self.near(i, ("स्कोर", "रन", "विकेट", "ओवर", "पारी"), 6):
            self.say(N.cardinal(a) + " पर " + N.cardinal(int(t2.s)))
            return i + 3
        # रोल नंबर 230145: a label, not a quantity
        if a is not None and t.s.isdigit() and len(t.s) >= 5 and any(
                x and x.s.lower() in ("नंबर", "नम्बर", "क्रमांक", "कोड", "पिन", "पिनकोड", "ओटीपी", "otp", "मोबाइल", "फ़ोन", "फोन", "आधार", "pin")
                for x in (self.at(i - 1), self.at(i - 2))):
            self.say(N.digits(t.s))
            return i + 1
        # 98765 43210
        if a is not None and len(t.s) == 5 and t1 and t1.k == "num" and len(t1.s) == 5 and t1.sp and t1.s.isdigit():
            self.say(N.digits(t.s + t1.s))
            return i + 2
        # 2 1/2
        b, c = self.int_at(i + 1), self.int_at(i + 3)
        if a is not None and b is not None and c and t1.sp and self.op(i + 2, "/") and tight(t2, t3) and b < c \
                and not self.op(i + 4, "/"):
            nxt = self.at(i + 4)
            thing = nxt is not None and (nxt.k == "dev" or (nxt.k == "lat" and nxt.s in L.UNITS)) and not self.in_run(i)
            easy = N.part(a, b, c) if thing else None      # ढाई किलो, but 2 1/2 + 3 stays "दो सही एक बटा दो"
            self.say(easy or f"{N.cardinal(a)} सही {N.cardinal(b)} {self.w('over')} {N.cardinal(c)}")
            return self.after_number(i + 4, False)
        # 3/4
        if a is not None and self.op(i + 1, "/") and tight(t1, t2) and self.int_at(i + 2) is not None \
                and not (self.op(i + 3, "/") and not t3.sp):
            self.say(f"{N.cardinal(a)} {self.w('over')} {N.cardinal(self.int_at(i + 2))}")
            return self.after_number(i + 3, False)
        # 2-3 दिन, 10–15%
        b = self.int_at(i + 2)
        if a is not None and b is not None and a < b and t1.k == "op" and t1.s in "-–" and not self.in_run(i):
            after = self.at(i + 3)
            follows = after is None or after.k == "dev" or (after.k == "op" and after.s in "%°.,।)") \
                or (after.k == "lat" and (after.s in L.UNITS or len(after.s) > 1))
            before = self.at(i - 1)
            if (t1.s == "–" or (tight(t1, t2) and follows)) and not (before and before.k == "op" and before.s in "-−("):
                self.say(N.cardinal(a) + " से")
                return i + 2
        # 20-20 रुपये वाले: twenty each
        if a is not None and b == a and t1.k == "op" and t1.s == "-" and tight(t1, t2) and not self.in_run(i):
            self.say(N.cardinal(a) + "-" + N.cardinal(a))
            return i + 3
        # सन् 1995
        prev = self.at(i - 1)
        if a is not None and len(t.s) == 4 and 1100 <= a <= 1999 and ((prev and prev.s in L.YEAR_BEFORE)
                                                                     or (t1 and t1.k == "dev" and t1.s in ("ई", "ईस्वी"))):
            self.say(N.year(a))
            return i + 1
        # 5वीं, 2nd
        if a is not None and t1 and not t1.sp:
            if t1.k == "lat" and t1.s in EN_ORD:
                self.say(N.ordinal(a))
                return i + 2
            if t1.k == "dev" and a in ORD_STEM and t1.s[0] in "लरथठव":
                tail = t1.s[1:] if t1.s[0] != "व" else t1.s[1:]
                tail = {"ाँ": "ा", "ां": "ा", "ीं": "ी", "ें": "े"}.get(tail, tail)
                self.say(ORD_STEM[a] + tail)
                return i + 2
            if t1.k == "dev" and t1.s in ("वीं", "वाँ", "वां", "वें", "वी", "वा"):
                self.say(N.cardinal(a) + t1.s)
                return i + 2
        self.say(N.number(t.s))
        # a ratio goes on: 2:3
        if t2 and t1.s == ":" and t2.k == "num" and t1.sp == t2.sp:
            self.say("अनुपात")
            return i + 2
        return self.after_number(i + 1, t.s in ("1", "1.0"))

    def before_postposition(self, j):
        t = self.at(j)
        return bool(t) and t.k == "dev" and t.s in L.POSTPOSITIONS

    def unit_atom(self, j):
        """(said, said for many, next index) for the unit that starts at token j, or None."""
        t = self.at(j)
        if not t:
            return None
        if t.k == "grk" and t.s == "Ω":
            return "ओम", None, j + 1
        nx = self.at(j + 1)
        if t.k == "grk" and t.s == "μ" and nx and not nx.sp and nx.s in L.MICRO:
            return L.MICRO[nx.s], None, j + 2
        if t.k == "lat" and t.s in L.OHMS and nx and nx.s == "Ω" and not nx.sp:
            return L.OHMS[t.s], None, j + 2
        if t.k == "op" and t.s == "°":
            nx = self.at(j + 1)
            if nx and nx.k == "lat" and nx.s in ("C", "F", "c") and (not nx.sp or nx.s != "c"):
                return "डिग्री " + ("फ़ारेनहाइट" if nx.s == "F" else "सेल्सियस"), None, j + 2
            return "डिग्री", None, j + 1
        if t.k == "lat" and self.not_a_unit(j):
            return None
        if t.k == "lat" and t.s in L.UNITS:
            one, many, _ = L.UNITS[t.s]
            return one, many, j + 1
        prev = self.at(j - 1)
        if t.k == "lat" and t.s in ("v", "a", "w") and self.elec and prev and prev.k == "num" and not t.sp:
            return L.UNITS[t.s.upper()][0], None, j + 1      # 12v/2a = 6 ohm
        return None

    def unit_line(self, j):
        """Is another unit, surely a unit, written elsewhere in this line? Then "220 V" and "1 N" are units too."""
        for k, x in enumerate(self.t):
            if k != j and x.k == "lat" and len(x.s) > 1 and x.s in L.UNITS and self.at(k - 1) and self.t[k - 1].k == "num":
                return True
            if k != j and x.k == "lat" and x.s in "NJWVA" and len(x.s) == 1 and x.sp and self.at(k - 1) and self.t[k - 1].k == "num" \
                    and (self.at(k + 1) is None or self.t[k + 1].k != "lat") and not self.label(k):
                return True
        return False

    def unit_power(self, j, name):
        """m^2, m2 -> वर्ग मीटर."""
        if self.op(j, "^") and self.at(j + 1) and self.t[j + 1].s in ("2", "3"):
            return ("वर्ग " if self.t[j + 1].s == "2" else "घन ") + name, j + 2
        t = self.at(j)
        nx = self.at(j + 1)
        if t and t.k == "num" and not t.sp and t.s in ("2", "3") and not (nx and not nx.sp and nx.k in ("num", "lat")):
            return ("वर्ग " if t.s == "2" else "घन ") + name, j + 1
        return name, j

    def unit(self, j, one):
        """Words for the unit expression at j (km/h, m/s^2, °C) and the index after it; None if j is no unit."""
        t = self.at(j)
        got = self.unit_atom(j)
        if not got or self.label(j):
            return None
        like = self.like_terms(j)
        if like == "var":
            return None
        stuck = t.k == "lat" and t.s in L.LONE_UNITS and self.at(j - 1) and self.t[j - 1].k == "num" and not t.sp
        if stuck and not (self.op(j + 1, "/") and self.unit_atom(j + 2)):
            if self.clues(j) == (True, False):
                return None                    # m = 4, 3m
            if self.clues(j) == (False, True):
                like = "unit"                  # रस्सी 5m = 500 cm
        if like != "unit" and got[2] == j + 1 and t.k == "lat" and len(t.s) == 1 and (t.s in L.LONE_UNITS or t.s in "vaw") and not (self.elec and t.s in "VAvaw"):
            nx = self.at(j + 1)
            slash_unit = self.op(j + 1, "/") and self.unit_atom(j + 2)
            if not t.sp and not slash_unit and nx and ((nx.k == "op" and nx.s in "+-−=^×*") or nx.k in ("lat", "num", "grk")):
                return None
            if t.s.isupper() and nx and nx.k == "op" and nx.s in "=+−×" and not slash_unit \
                    and not (t.sp and t.s in "NJWVA" and self.unit_line(j)):
                return None
        name, many, j = got
        if many and (not one or self.before_postposition(j)):      # एक घंटा, but एक घंटे में
            name = many
        name, j = self.unit_power(j, name)
        words = [name]
        nxt, after = self.at(j), self.at(j + 1)
        if nxt and nxt.k == "lat" and nxt.sp and nxt.s in L.UNITS and after and not after.sp and after.k == "op" and after.s in "^/":
            nm, j = self.unit_power(j + 1, L.UNITS[nxt.s][0])      # N m²/kg², kg m/s²
            words.append(nm)
        while self.op(j, "/") or (self.at(j) and self.t[j].k == "lat" and self.t[j].s == "per"):
            nxt = self.unit_atom(j + 1)
            if not nxt:
                break
            nm, j = self.unit_power(nxt[2], nxt[0])
            words.append("प्रति " + nm)
        return " ".join(words), j

    def after_number(self, j, one):
        if self.op(j, "%"):
            self.say(self.w("percent"))
            return j + 1
        got = self.unit(j, one)
        why = self.doubt(j)
        if why:
            self.doubts.append((self.t[j - 1].s + self.t[j].s, why))
        if got:
            self.say(got[0])
            return got[1]
        return j

    def money(self, j, word="रुपये", one="रुपया", small="पैसे"):
        """The number at j as money; returns the index after it."""
        if self.op(j, "."):
            j += 1
        t = self.at(j)
        if not t or t.k != "num":
            return None
        s = t.s.replace(",", "")
        whole, _, frac = s.partition(".")
        single = whole == "1" and not frac.strip("0") and not self.before_postposition(j + 1)      # एक रुपया, but एक रुपये का
        said = N.cardinal(int(whole or 0)) + " " + (one if single else word)
        if frac.strip("0"):
            said += " " + N.cardinal(int((frac + "0")[:2])) + " " + small
        self.say(said)
        j += 1
        if self.op(j, "/") and self.unit_atom(j + 1):
            nm, j2 = self.unit_power(self.unit_atom(j + 1)[2], self.unit_atom(j + 1)[0])
            self.say("प्रति " + nm)
            return j2
        return j

    # -- Latin words
    def letters(self, s):
        return " ".join(L.LETTERS[c] for c in s.lower() if c in L.LETTERS)

    def plain_side(self, x):
        """Nothing, a word or a mark: no notation on this side."""
        return x is None or x.k == "dev" or (x.k == "op" and x.s in "(),.।:;/") or (x.k == "lat" and len(x.s) >= 4 and x.s not in L.UNITS)

    def math_side(self, i):
        t, a, b = self.t[i], self.at(i - 1), self.at(i + 1)
        if a and a.k == "num" and not t.sp:
            return True
        if b and b.k == "op" and b.s in "^_" and not b.sp:
            return True
        for x, far in ((a, self.at(i - 2)), (b, self.at(i + 2))):
            if not x or x.k != "op":
                continue
            if x.s in MATHOPS:
                return True
            if x.s in "-/" and far and (far.k == "num" or (far.k == "lat" and len(far.s) <= 3)):
                return True
        return False

    def latin(self, i):
        t, a, b = self.t[i], self.at(i - 1), self.at(i + 1)
        s = t.s
        if s in ("Rs", "RS", "rs", "INR") and b:
            j = self.money(i + 1)
            if j:
                return j
        if s in ("x", "X") and self.is_times(i):
            self.say(self.w("times"))
            return i + 1
        if s in ("sqrt", "cbrt") and b and (b.k == "num" or b.s == "("):
            self.say(self.w(s))
            if b.s == "(" and i + 1 in self.pairs:
                self.close_say[self.pairs[i + 1]] = ","
                return i + 2
            return i + 1
        if s.lower() in ("degree", "degrees", "deg") and a and a.k == "num":
            cel = b and b.k == "lat" and b.s.lower() in ("c", "f", "celsius", "centigrade", "fahrenheit")
            self.say("डिग्री" + ("" if not cel else " फ़ारेनहाइट" if b.s.lower().startswith("f") else " सेल्सियस"))
            return i + (2 if cel else 1)
        if s in TYPED_GREEK and (self.math_side(i) or (b and b.k == "lat" and len(b.s) == 1)):
            self.say(L.GREEK[TYPED_GREEK[s]][0])
            return i + 1
        if s in ("C", "F", "c") and a and a.k == "dev" and a.s == "डिग्री":
            self.say("फ़ारेनहाइट" if s == "F" else "सेल्सियस")
            return i + 1
        if s in L.FUNCTIONS and b and (b.k in ("num", "grk") or (b.k == "lat" and len(b.s) <= 2)
                                       or (b.k == "op" and b.s in "(^_√")):
            self.say(L.FUNCTIONS[s])
            return i + 1
        if s in L.ABBREVIATIONS:
            self.say(self.letters(s))
            return i + 1
        if b and b.s == "/" and not b.sp and self.at(i + 2) and not self.t[i + 2].sp and (s, self.t[i + 2].s) in L.BARE_PAIRS:
            got = self.unit(i, True)
            end = self.at(got[1]) if got else None
            if got and self.plain_side(a) and self.plain_side(end):
                self.say(got[0])
                return got[1]
        if s in L.OHMS and b and b.s == "Ω" and not b.sp:
            self.say(L.OHMS[s])
            return i + 2
        if s in L.FORMULA_WORDS or (s in L.FORMULA_CUES and self.cue(L.FORMULA_CUES[s]) and self.plain_side(a) and self.plain_side(b)
                                    and not (b and b.s == "में")):
            self.say(self.letters(s))
            return i + 1
        if s in L.BARE_UNITS or (s in L.UNITS and len(s) > 1 and self.op(i + 1, "/") and self.unit_atom(i + 2)):
            if self.plain_side(a) and self.plain_side(b):
                got = self.unit(i, True)
                if got:
                    self.say(got[0])
                    return got[1]
        if len(s) == 1:
            wordy = lambda x: bool(x) and x.k == "lat" and len(x.s) >= 2
            if s in ("a", "A", "I") and not self.math_side(i) and (wordy(b) if s != "I" else (wordy(a) or wordy(b))) \
                    and not (a and a.s.lower() in L.GEOMETRY_CUES + ["option", "section", "part", "set", "class"]):
                self.copy(t)
                return i + 1
            self.say(L.LETTERS[s.lower()])
            if b and not b.sp and b.s == "(" and i + 1 in self.pairs and s in "fghFGP":
                inner = self.t[i + 2:self.pairs[i + 1]]
                if 1 <= len(inner) <= 3 and all(x.k in ("num", "grk") or (x.k == "lat" and len(x.s) == 1) or x.s in ",-" for x in inner):
                    self.say("ऑफ़")
                    self.close_say[self.pairs[i + 1]] = ""
                    return i + 2
            return i + 1
        cue = a and (a.s in L.GEOMETRY_CUES or a.s.lower() in L.GEOMETRY_CUES or (a.k == "op" and a.s in "∠△Δ∥⊥≅~"))
        delta = a and a.k == "grk" and a.s == "Δ"
        stuck = (a and a.k == "num" and not t.sp) or (b and b.k == "op" and b.s == "^" and not b.sp) \
            or (a and a.k == "op" and a.s in MATHOPS) or (b and b.k == "op" and b.s in MATHOPS)
        if (self.is_var(t, strict=not stuck) and self.math_side(i)) or (s.isupper() and len(s) <= 4 and (cue or delta)):
            self.say(self.letters(s))
            return i + 1
        self.copy(t)
        return i + 1

    # -- signs
    def power(self, i):
        b, c = self.at(i + 1), self.at(i + 2)
        if b and b.k == "num" and b.s in ("2", "3"):
            self.say(self.w("square") if b.s == "2" else self.w("cube"))
            return i + 2
        self.say(self.w("power"))
        if b and b.k == "op" and b.s in "-−" and c and (c.k == "num" or c.k == "lat"):
            self.say(self.w("minus"))
            return i + 2
        if b and b.k == "op" and b.s == "(" and i + 1 in self.pairs:
            self.say(",", glue=True)
            self.close_say[self.pairs[i + 1]] = ","
            return i + 2
        return i + 1

    def open(self, i):
        close = self.pairs.get(i)
        a = self.at(i - 1)
        if a and a.k == "op" and a.s in CLOSERS and not self.t[i].sp and self.close_say.get(i - 1, "x") != "coord":
            self.say(self.w("times"))      # (a + b)(a − b)
        if close is None:
            self.say(",", glue=True)
            return i + 1
        inner = self.t[i + 1:close]
        after = self.at(close + 1)
        mathy = bool(inner) and all(
            x.k in ("num", "grk", "chem") or (x.k == "lat" and (self.is_var(x) or x.s in L.FUNCTIONS or x.s in L.UNITS))
            or (x.k == "op" and (x.s in MATHOPS or x.s in "-/,|!%°_()[]{}:")) for x in inner)
        has_op = any(x.k == "op" and (x.s in MATHOPS or x.s in "-/") for x in inner) \
            or any(x.k == "lat" and x.s in "xX" and self.is_times(i + 1 + k) for k, x in enumerate(inner))
        if a and a.k == "lat" and a.s in L.FUNCTIONS and mathy:
            self.close_say[close] = ","
        elif a and a.k == "op" and a.s in "√∛":
            self.say(self.w("inside"))
            self.close_say[close] = ","
        elif mathy and after and after.k == "op" and after.s == "^":
            self.say(",", glue=True)
            self.close_say[close] = ", " + self.w("whole")
        elif mathy and len(inner) <= 3 and not has_op and not any(x.s == "," for x in inner) \
                or (mathy and len(inner) == 2 and inner[0].s in "-−" and inner[1].k == "num"):
            # (a), (2), (-3): nothing to group
            if not (a and self.ends_operand(a)) and not (after and self.starts_operand(after)) and not (a and a.k == "op" and a.s in MATHOPS) \
                    and not (after and after.k == "op" and after.s in MATHOPS):
                self.say(",", glue=True)
                self.close_say[close] = ","
            else:
                self.close_say[close] = ""
        elif mathy and any(x.s == "," for x in inner) and not has_op_outside(inner):
            self.coord += 1
            self.close_say[close] = "coord"
        elif mathy and (has_op or (a and self.ends_operand(a)) or (after and self.starts_operand(after))):
            if a and has_op and not self.t[i].sp and (a.k == "num" or (a.k == "lat" and len(a.s) == 1 and a.s not in "fghFGP")):
                self.say(self.w("times"))      # 2(l + b): teachers say the "into"
            self.say(",", glue=True)
            self.say(self.w("open"))
            self.close_say[close] = self.w("close") + ","
        else:
            self.say(",", glue=True)
            self.close_say[close] = ","
        return i + 1

    def close(self, i):
        said = self.close_say.get(i)
        if said == "coord":
            self.coord -= 1
        elif said is None:
            self.say(",", glue=True)
        elif said.startswith(","):
            self.say(",", glue=True)
            self.say(said[1:].strip())
        elif said.endswith(","):
            self.say(said[:-1].strip())
            self.say(",", glue=True)
        else:
            self.say(said)
        return i + 1

    def dash(self, i):
        t, a, b = self.t[i], self.at(i - 1), self.at(i + 1)
        if t.s == "−":
            self.say(self.w("minus"))
            return i + 1
        left = self.ends_operand(a) and not (a.k == "lat" and not self.is_var(a))
        right = self.starts_operand(b) and not (b.k == "op" and b.s in "-−")
        if t.s == "-" and right and b.k != "op" or (t.s == "-" and right and b.s in "(√"):
            unary = a is None or t.nl or (a.k == "op" and (a.s in MATHOPS or a.s in "(,:[{/")) \
                or (a.k in ("dev", "lat") and not left) or (a.k == "dev")
            if unary and not b.sp:
                if t.nl and b.k != "num":
                    return i + 1      # a list bullet
                if b.k == "num" or (b.k == "lat" and len(b.s) == 1) or b.k == "grk" or b.k == "op":
                    self.say(self.w("minus"))
                    return i + 1
            if left and (a.k != "lat" or len(a.s) == 1 or self.math_side(i - 1)) \
                    and (b.k != "lat" or len(b.s) == 1 or self.is_var(b) and (t.sp or self.math_side(i + 1) or a.k == "num")):
                if not (a.k == "lat" and b.k == "lat" and not t.sp and not b.sp and len(a.s) + len(b.s) > 2):
                    self.say(self.w("minus"))
                    return i + 1
        if t.s in "–—" or (t.sp and b and b.sp):
            if t.nl:
                return i + 1
            self.say(",", glue=True)
            return i + 1
        self.copy(t)
        return i + 1

    def per(self, i):
        """A slash between two Hindi unit names of different kinds: 20 किलोमीटर/लीटर, चाल मीटर/सेकंड में."""
        a, b, before = self.at(i - 1), self.at(i + 1), self.at(i - 2)
        if not (a and b and a.k == b.k == "dev") or self.t[i].sp or b.sp:
            return False
        if b.s in ("वर्ग", "घन") and self.at(i + 2):
            b = self.t[i + 2]
        one, two = (L.HINDI_UNITS.get(unicodedata.normalize("NFC", x.s)) for x in (a, b))
        counted = bool(before) and before.k == "num"
        if one and b.s in L.PERIODS:
            return counted
        return bool(one and two and one != two and (counted or (one, two) in L.SURE_PER or self.cue(L.RATE_CUES)))

    def slash(self, i):
        t, a, b = self.t[i], self.at(i - 1), self.at(i + 1)
        if self.ends_operand(a) and self.starts_operand(b) and (a.k != "lat" or len(a.s) <= 3) and (b.k != "lat" or len(b.s) <= 3):
            spaced = t.sp and b.sp
            self.say(self.w("divide") if spaced else self.w("over"))
            return i + 1
        if self.per(i):
            self.say("प्रति")
        elif self.in_equation(i):
            self.say(self.w("divide") if t.sp and b and b.sp and a and a.k == "num" else self.w("over"))
        else:
            self.say("या")
        return i + 1

    def sign(self, i):
        t, a, b = self.t[i], self.at(i - 1), self.at(i + 1)
        s = t.s
        if s in OPENERS:
            return self.open(i)
        if s in CLOSERS:
            return self.close(i)
        if s in "-−–—":
            return self.dash(i)
        if s == "+":
            self.say(self.w("plus"))
        elif s in ("=", "=="):
            n_words = 0
            for text, _, made in reversed(self.out):
                if text[-1:] in ",.?!।;:" or text == self.w("equals"):
                    break
                n_words += len(text.split()) if made else 0
            if n_words >= 4:
                self.say(",", glue=True)
            self.say(self.w("equals"))
        elif s == "×" or (s in "*·" and self.ends_operand(a) and self.starts_operand(b)):
            water = s == "·" and a and b and a.k == b.k == "chem"
            self.say("डॉट" if water else self.w("times"))      # Na₂CO₃·10H₂O: water of crystallisation, not a product
        elif s == "÷":
            self.say(self.w("divide"))
        elif s == "/":
            return self.slash(i)
        elif s == "^":
            return self.power(i)
        elif s == "_":
            if b and not b.sp and b.k == "num":
                self.say(("बेस " if a and a.s == "log" else "") + N.english(int(b.s)) if b.s.isdigit() else N.number(b.s))
                return i + 2
            if b and not b.sp and b.k == "lat" and len(b.s) <= 2:
                self.say(self.letters(b.s))
                return i + 2
        elif s in "√∛":
            self.say(self.w("sqrt") if s == "√" else self.w("cbrt"))
        elif s == "|":
            later = any(x.k == "op" and x.s == "|" for x in self.t[i + 1:i + 12])
            if self.bars % 2 == 0 and later and self.starts_operand(b):
                self.say("मॉड")
                self.bars += 1
            elif self.bars % 2:
                self.say(",", glue=True)
                self.bars += 1
            else:
                self.copy(t)
        elif s == "!":
            mathy_next = b and b.k == "op" and (b.s in MATHOPS or b.s in "/)-")
            if a and not t.sp and (a.k == "num" or (a.k == "lat" and len(a.s) == 1)) and (mathy_next or self.factorial):
                self.say("फ़ैक्टोरियल")     # 5! = 120 and n!/r!, but not "7 × 6 = 42!"
                self.factorial = True
            else:
                self.copy(t)
        elif s == "%":
            self.say(self.w("percent"))
        elif s == "°":
            got = self.unit(i, False)
            self.say(got[0])
            return got[1]
        elif s == "₹" or s == "$":
            j = self.money(i + 1) if s == "₹" else self.money(i + 1, "डॉलर", "डॉलर", "सेंट")
            if j:
                return j
        elif s == "<" or s == ">":
            if self.ends_operand(a) and self.starts_operand(b):
                self.say(self.w("less") if s == "<" else self.w("greater"))
        elif s in ("→", "->"):
            chem = (a and a.k == "chem") or (b and b.k == "chem")
            limit = a and a.k in ("lat", "grk") and b and (b.k == "num" or b.s == "∞")
            self.say("देता है" if chem else "टेंड्स टू" if limit else "तो")
        elif s == "⇌":
            self.say("रिवर्सिबल")
        elif s == "↑" or s == "↓":
            pass
        elif s == ":":
            if a and b and self.is_var(a) and self.is_var(b) and len(a.s) == 1 and len(b.s) == 1 and t.sp == b.sp:
                self.say("अनुपात")
            else:
                self.copy(t)
        elif s == "::":
            self.say(self.w("equals"))
        elif s == "...":
            if a and a.s == ",":
                self.say("इत्यादि")       # 1, 2, 3, ...
            else:
                self.say(",", glue=True)
        elif s == "," and self.coord:
            self.say("कॉमा")
        elif s in L.SYMBOLS:
            self.say(L.SYMBOLS[s])
        else:
            self.copy(t)
        return i + 1

    def run(self):
        i = 0
        while i < self.n:
            t = self.t[i]
            if t.k == "num":
                i = self.number(i)
            elif t.k == "chem":
                self.say(_say_chem(t.m, self.w))
                i += 1
            elif t.k == "lat":
                i = self.latin(i)
            elif t.k == "grk":
                got = self.unit(i, False) if t.s == "Ω" and self.at(i - 1) and self.t[i - 1].k == "num" else None
                nx = self.at(i + 1)
                if t.s == "Ω" and not got and self.cue(L.OHM_CUES):
                    got = ("ओम",)
                if t.s == "μ" and nx and not nx.sp and self.plain_side(self.at(i - 1)) and nx.s in L.MICRO_ALONE and self.plain_side(self.at(i + 2)):
                    self.say(L.MICRO[nx.s])
                    i += 2
                    continue
                if t.s == "Δ" and nx and nx.k == "lat" and len(nx.s) == 3 and nx.s.isupper() and not nx.sp:
                    got = ("त्रिभुज",)
                self.say(got[0] if got else L.GREEK.get(t.s, (t.s,))[0])
                i += 1
            elif t.k == "dev":
                b = self.at(i + 1)
                if t.s in ("रु", "रू") and b:
                    j = self.money(i + 1)
                    if j:
                        i = j
                        continue
                    self.say("रुपये")
                    i += 2 if self.op(i + 1, ".") else 1
                    continue
                self.copy(t)
                i += 1
            else:
                i = self.sign(i)
        return self.text()

    def text(self):
        s = ""
        for text, space, _ in self.out:
            s += (" " if space and s else "") + text
        s = re.sub(r"\s+", " ", s)
        s = re.sub(r"\s+([,.;?!।])", r"\1", s)
        s = re.sub(r",(?:\s*,)+", ",", s)
        s = re.sub(r",\s*([.;?!।])", r"\1", s)
        s = re.sub(r"([.;?!।:])\s*,", r"\1", s)
        return s.strip(" ,")


def has_op_outside(inner):
    """Operators in a comma list that are not just signs of its numbers: (2, -3) is a point, (a + b, c) is not."""
    for k, x in enumerate(inner):
        if x.k == "op" and x.s in MATHOPS and x.s != "−":
            return True
        if x.k == "op" and x.s in "-−/" and k and inner[k - 1].s != ",":
            return True
    return False


def normalize(text: str, style: str = "classroom", around: str = "", letters: str = "") -> str:
    """Notation in text -> speakable Hindi. Line breaks are kept. around: the sentence, when text is only a piece cut out of it;
    its words help to tell a unit from a letter (प्रतिरोध Ω, कपड़ा 3m + 5m = 8m).
    letters: what a lone 3m is when nothing in the line says so: letters="m" reads three times m, without it 3m is metres. Pass it
    line by line. A line that measures something (रस्सी) keeps its unit all the same. Capitals count: "m" says nothing about M."""
    return "\n".join(_Step(line, style, around, letters).run() if line.strip() else line for line in text.split("\n"))


def doubtful(text: str, around: str = "", letters: str = ""):
    """The letters whose reading is a guess, for a person to decide before the line is recorded: [(as written, why), ...].
    "both": the line uses m as a number and also measures something. "neither": it does neither, and the caller did not say."""
    out = []
    for line in text.split("\n"):
        step = _Step(line, "classroom", around, letters)
        step.run()
        out += step.doubts
    return out


def pieces(text: str, style: str = "classroom", letters: str = ""):
    """What the step did, piece by piece: [(text, made_by_a_rule), ...]. Neighbouring pieces of one kind are joined."""
    out = []
    for line in text.split("\n"):
        step = _Step(line, style, letters=letters)
        step.run()
        for piece, _, made in step.out:
            if piece in ",":
                continue
            if out and out[-1][1] == made:
                out[-1] = (out[-1][0] + " " + piece, made)
            else:
                out.append((piece, made))
    return out
