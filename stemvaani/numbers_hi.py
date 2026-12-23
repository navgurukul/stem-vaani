"""Hindi number words. No dependencies; every table here is also data for a port (see stemvaani/export.py)."""

ONES = """शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस
तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस
इकतालीस बयालीस तैंतालीस चौवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन
अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर
छिहत्तर सतहत्तर अठहत्तर उनासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे
तिरानवे चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे""".split()
assert len(ONES) == 100

BIG = ((10 ** 9, "अरब"), (10 ** 7, "करोड़"), (10 ** 5, "लाख"), (1000, "हज़ार"), (100, "सौ"))

# English number words as a Hindi-medium class says them (chemical formulae, indices): "एच टू ओ".
EN_ONES = """ज़ीरो वन टू थ्री फ़ोर फ़ाइव सिक्स सेवन एट नाइन टेन इलेवन ट्वेल्व थर्टीन फ़ोर्टीन फ़िफ़्टीन सिक्सटीन सेवनटीन एटीन
नाइनटीन""".split()
EN_TENS = {20: "ट्वेंटी", 30: "थर्टी", 40: "फ़ोर्टी", 50: "फ़िफ़्टी", 60: "सिक्सटी", 70: "सेवंटी", 80: "एटी", 90: "नाइंटी"}

ORDINALS = {1: "पहला", 2: "दूसरा", 3: "तीसरा", 4: "चौथा", 6: "छठा"}
MONTHS = "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर".split()


def cardinal(n: int) -> str:
    """325 -> तीन सौ पच्चीस; 100000 -> एक लाख (the Indian system)."""
    n = int(n)
    if n < 0:
        return "माइनस " + cardinal(-n)
    if n < 100:
        return ONES[n]
    parts = []
    for value, name in BIG:
        q, n = divmod(n, value)
        if q:
            parts.append(cardinal(q) + " " + name)
    if n:
        parts.append(ONES[n])
    return " ".join(parts)


def digits(s: str) -> str:
    """Digit by digit: phone numbers, the part after a decimal point, a number with a leading zero."""
    return " ".join(ONES[int(c)] for c in s if c.isdigit())


def number(s: str) -> str:
    """A written number as it is said: "1,00,000", "3.14", "0.5", ".5", "007", a 10-digit phone number."""
    grouped = "," in s
    s = s.replace(",", "")
    if "." in s:
        whole, frac = s.split(".", 1)
        head = cardinal(int(whole)) if whole else ""
        return (head + " दशमलव " + digits(frac)).strip()
    if (len(s) > 1 and s[0] == "0") or (len(s) >= 10 and not grouped):
        return digits(s)
    return cardinal(int(s))


def year(n: int) -> str:
    """1995 as a year: उन्नीस सौ पचानवे. Years from 2000 are read as plain numbers."""
    if 1100 <= n <= 1999 and n % 100:
        return ONES[n // 100] + " सौ " + ONES[n % 100]
    if 1100 <= n <= 1999:
        return ONES[n // 100] + " सौ"
    return cardinal(n)


def english(n: int) -> str:
    """12 -> ट्वेल्व, 42 -> फ़ोर्टी टू. Above 99 falls back to digit by digit."""
    n = int(n)
    if n < 20:
        return EN_ONES[n]
    if n < 100:
        t, o = n - n % 10, n % 10
        return EN_TENS[t] + (" " + EN_ONES[o] if o else "")
    return " ".join(EN_ONES[int(c)] for c in str(n))


def ordinal(n: int) -> str:
    return ORDINALS.get(n) or cardinal(n) + "वाँ"


def part(whole: int, num: int, den: int, before: bool = False):
    """Everyday words for a number and a half or a quarter: (2, 1, 2) -> ढाई, (7, 1, 2) -> साढ़े सात, (6, 1, 4) -> सवा छह,
    (6, 3, 4) -> पौने सात. before=True: `whole` is already the next number (a quarter TO seven). None if no such word."""
    if den == 4 and num == 2:
        num, den = 1, 2
    if den == 2 and num == 1:
        return {1: "डेढ़", 2: "ढाई"}.get(whole) or "साढ़े " + cardinal(whole)
    if den == 4 and num == 1:
        return "सवा " + cardinal(whole)
    if den == 4 and num == 3:
        return "पौने " + cardinal(whole if before else whole + 1)
    return None
