"""Run: python3 -m unittest discover tests      (no packages needed)"""
import csv
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from stemvaani import normalize, doubtful, meaning, compare  # noqa: E402

READINGS = {
    "100 W × 5 h = 500 Wh": "एक सौ वाट गुणा पाँच घंटे, बराबर पाँच सौ वाट घंटा",
    "Na₂CO₃·10H₂O": "एन ए टू सी ओ थ्री डॉट टेन एच टू ओ",
    "x² − 5x + 6 = 0": "एक्स स्क्वेयर माइनस पाँच एक्स प्लस छह, बराबर शून्य",
    "H₂SO₄ + 2NaOH → Na₂SO₄ + 2H₂O": "एच टू एस ओ फ़ोर प्लस टू एन ए ओ एच देता है एन ए टू एस ओ फ़ोर प्लस टू एच टू ओ",
    "बस की चाल 72 km/h है, यानी 20 m/s।": "बस की चाल बहत्तर किलोमीटर प्रति घंटा है, यानी बीस मीटर प्रति सेकंड।",
    "2 1/2 किलो चीनी ₹45/kg पर": "ढाई किलो चीनी पैंतालीस रुपये प्रति किलोग्राम पर",
    "पानी 100°C पर उबलता है।": "पानी एक सौ डिग्री सेल्सियस पर उबलता है।",
    "कक्षा 10:30 बजे शुरू होगी।": "कक्षा साढ़े दस बजे शुरू होगी।",
    "1,25,000 में से 15% घटाओ": "एक लाख पच्चीस हज़ार में से पंद्रह प्रतिशत घटाओ",
    "3m + 5m = 8m हो जाएगा": "तीन एम प्लस पाँच एम, बराबर आठ एम हो जाएगा",
    "5m + 3m = 8m लंबी रस्सी": "पाँच मीटर प्लस तीन मीटर, बराबर आठ मीटर लंबी रस्सी",
    "20 किलोमीटर/लीटर": "बीस किलोमीटर प्रति लीटर",
    "लंबाई मीटर/सेंटीमीटर में": "लंबाई मीटर या सेंटीमीटर में",
    "98.3 MHz और 5 μA": "अट्ठानवे दशमलव तीन मेगाहर्ट्ज़ और पाँच माइक्रोएम्पियर",
    "चाल को m/s में लिखो": "चाल को मीटर प्रति सेकंड में लिखो",
    "प्रतिरोध को Ω में नापते हैं": "प्रतिरोध को ओम में नापते हैं",
    "स्थितिज ऊर्जा mgh होती है": "स्थितिज ऊर्जा एम जी एच होती है",
    "धारा 4 A है": "धारा चार एम्पियर है",
    "धारा बस 4 A है": "धारा बस चार एम्पियर है",
    "कक्षा 4 A में": "कक्षा चार ए में",
    # a sign or a letter with no formula around it
    "= का मतलब बराबर है": "बराबर का मतलब बराबर है",
    "यहाँ × मत लिखो": "यहाँ गुणा मत लिखो",
    "बिंदु A और B को मिलाओ": "बिंदु ए और बी को मिलाओ",
    "रेखा y-अक्ष को 2 पर काटती है": "रेखा वाई-अक्ष को दो पर काटती है",
    "योगफल −b/a और गुणनफल c/a": "योगफल माइनस बी बटा ए और गुणनफल सी बटा ए",
    "2S में से S घटाओ": "दो एस में से एस घटाओ",
    "f(a) निकालो": "एफ़ ऑफ़ ए निकालो",
    # one rupee, one hour: the form before का, में, से
    "₹1 डालो": "एक रुपया डालो",
    "सिर्फ़ ₹1 का फ़र्क": "सिर्फ़ एक रुपये का फ़र्क",
    "₹1 में मिलेगा": "एक रुपये में मिलेगा",
    "₹1.50 का": "एक रुपये पचास पैसे का",
    "Rs 1 से ज़्यादा": "एक रुपये से ज़्यादा",
    "1 h में पहुँचे": "एक घंटे में पहुँचे",
    "P(3, −2) और Q(−1, 4) के बीच की दूरी": "पी तीन कॉमा माइनस दो और क्यू माइनस एक कॉमा चार के बीच की दूरी",
}


class Readings(unittest.TestCase):
    def test_fixed_readings(self):
        for written, said in READINGS.items():
            self.assertEqual(normalize(written), said, written)

    def test_plain_hindi_is_left_alone(self):
        for line in ("आज हम भिन्न सीखेंगे।", "यह एक त्रिभुज है।", "This is a triangle."):
            self.assertEqual(normalize(line), line)

    def test_the_sentence_around_a_piece_helps(self):
        self.assertEqual(normalize("Ω"), "ओमेगा")
        self.assertEqual(normalize("Ω", around="प्रतिरोध को Ω में नापते हैं"), "ओम")

    def test_a_letter_that_is_no_unit_here(self):
        """3m can be metres or three times m. Nothing in the line says which, so whoever calls says it."""
        self.assertEqual(normalize("हम 3m लिखते हैं"), "हम तीन मीटर लिखते हैं")
        self.assertEqual(normalize("हम 3m लिखते हैं", letters="m"), "हम तीन एम लिखते हैं")
        self.assertEqual(normalize("अब 5m + 5 का मान 55 है, पर 10m का 100", letters="m"),
                         "अब पाँच एम प्लस पाँच का मान पचपन है, पर दस एम का एक सौ")
        self.assertEqual(normalize("3m और 5 cm", letters="m"), "तीन एम और पाँच सेंटीमीटर")
        self.assertEqual(normalize("2 m लो", letters="m"), "दो एम लो")
        self.assertEqual(normalize("m² का मान", letters="m"), "एम स्क्वेयर का मान")
        self.assertEqual(normalize("5 m/s", letters="m"), "पाँच एम बटा एस")
        self.assertEqual(normalize("5 mL पानी", letters="m"), "पाँच मिलीलीटर पानी")
        self.assertEqual(normalize("4g और 5s", letters="gs"), "चार जी और पाँच एस")
        self.assertEqual(normalize("5 M लो और 3m कपड़ा", letters="M"), normalize("5 M लो", letters="M") + " और तीन मीटर कपड़ा")

    def test_the_line_says_whether_3m_is_metres(self):
        """(written, letters=, said, doubtful). The line itself comes first, then the caller, and a guess is reported."""
        for written, letters, said, why in (
                ("रस्सी की लंबाई 3m है", "", "रस्सी की लंबाई तीन मीटर है", None),
                ("3m + 5 = 20", "", "तीन एम प्लस पाँच, बराबर बीस", None),
                ("3m + 5m = 8m", "", "तीन एम प्लस पाँच एम, बराबर आठ एम", None),
                ("कपड़ा 3m + 5m = 8m", "", "कपड़ा तीन मीटर प्लस पाँच मीटर, बराबर आठ मीटर", None),
                ("कपड़ा 3m + 5m = 8m", "m", "कपड़ा तीन मीटर प्लस पाँच मीटर, बराबर आठ मीटर", None),
                ("रस्सी 5m = 500 cm", "", "रस्सी पाँच मीटर बराबर पाँच सौ सेंटीमीटर", None),
                ("हम 3m लिखते हैं", "m", "हम तीन एम लिखते हैं", None),
                ("हम 3m लिखते हैं", "", "हम तीन मीटर लिखते हैं", "neither"),
                ("अगर m = 4, तो 3m का मान 12 है", "", "अगर एम बराबर चार, तो तीन एम का मान बारह है", None),
                ("m = 4 है, 3m निकालो", "", "एम बराबर चार है, तीन एम निकालो", None),
                ("m निकालो जब 3m दिया हो", "", "एम निकालो जब तीन एम दिया हो", None),
                ("3m + 5 = 20 में से 3m हटाओ", "", "तीन एम प्लस पाँच, बराबर बीस में से तीन एम हटाओ", None),
                ("3m लंबी रस्सी", "", "तीन मीटर लंबी रस्सी", None),
                ("3m लंबी रस्सी", "m", "तीन मीटर लंबी रस्सी", None),
                ("रस्सी 3m लंबी है और m = 4", "", "रस्सी तीन मीटर लंबी है और एम बराबर चार", "both"),
                ("रस्सी 3m लंबी है और m = 4", "m", "रस्सी तीन एम लंबी है और एम बराबर चार", "both"),
                # the other letters that are also units
                ("g का मान 2 है, 5g निकालो", "", "जी का मान दो है, पाँच जी निकालो", None),
                ("s = 5 पर 4s = 20", "", "एस बराबर पाँच पर चार एस बराबर बीस", None),
                ("l = 5, 2l", "", "एल बराबर पाँच, दो एल", None),
                ("h = 3, तो 2h कितना", "", "एच बराबर तीन, तो दो एच कितना", None),
                ("A = 6, 2A", "", "ए बराबर छह, दो ए", None),
                ("V = 6, 2V", "", "वी बराबर छह, दो वी", None),
                ("N = 3, 5N", "", "एन बराबर तीन, पाँच एन", None),
                ("W का मान 2 है, 3W", "", "डब्ल्यू का मान दो है, तीन डब्ल्यू", None),
                ("J = 2, 5J", "", "जे बराबर दो, पाँच जे", None),
                ("धारा 2A है", "A", "धारा दो एम्पियर है", None),
                ("2h बाद", "", "दो घंटे बाद", "neither"),
                ("5J", "", "पाँच जूल", "neither"),
                # physics: the letter is a quantity with a unit, or the sum is a working
                ("m = 5 kg और बल 10N", "", "एम बराबर पाँच किलोग्राम और बल दस न्यूटन", None),
                ("m = 5 kg और h = 10m", "", "एम बराबर पाँच किलोग्राम और एच बराबर दस मीटर", None),
                ("बल N = 10 × 3 = 30N", "", "बल एन बराबर दस गुणा तीन बराबर तीस न्यूटन", None),
                ("V = 2 × 6 = 12V", "", "वी बराबर दो गुणा छह बराबर बारह वोल्ट", "neither"),
                ("V = 2 x 6 = 12V", "", "वी बराबर दो गुणा छह बराबर बारह वोल्ट", "neither"),
                ("5 x 6 = 30N", "", "पाँच गुणा छह बराबर तीस न्यूटन", "neither"),
                ("m = 2, h = 5m", "", "एम बराबर दो, एच बराबर पाँच एम", "both"),
                ("m = 2, h = 5m", "m", "एम बराबर दो, एच बराबर पाँच एम", "both"),
                ("m = 2, y = 5m", "", "एम बराबर दो, वाई बराबर पाँच एम", None),
                ("m = 2, h = 5m + 3", "", "एम बराबर दो, एच बराबर पाँच एम प्लस तीन", None),
                # area and volume
                ("क्षेत्रफल 12m²", "", "क्षेत्रफल बारह वर्ग मीटर", None),
                ("क्षेत्रफल 12m²", "m", "क्षेत्रफल बारह वर्ग मीटर", None),
                ("क्षेत्रफल 12 m² है", "m", "क्षेत्रफल बारह वर्ग मीटर है", None),
                ("क्षेत्रफल 12m2 है", "", "क्षेत्रफल बारह वर्ग मीटर है", None),
                ("आयतन 8m³ है", "", "आयतन आठ घन मीटर है", None),
                ("क्षेत्रफल 3m² + 5m² = 8m²", "", "क्षेत्रफल तीन वर्ग मीटर प्लस पाँच वर्ग मीटर, बराबर आठ वर्ग मीटर", None),
                ("m² का मान", "", "एम स्क्वेयर का मान", None),
                ("क्षेत्रफल m² है", "", "क्षेत्रफल एम स्क्वेयर है", None),
                ("3m² + 5", "", "तीन एम स्क्वेयर प्लस पाँच", None),
                ("क्षेत्रफल 3m² + 2m है", "", "क्षेत्रफल तीन एम स्क्वेयर प्लस दो एम है", "both"),
                ("m = 2, क्षेत्रफल 3m²", "", "एम बराबर दो, क्षेत्रफल तीन एम स्क्वेयर", "both"),
                # surely units, or surely a name
                ("72km और 500m", "", "बहत्तर किलोमीटर और पाँच सौ मीटर", None),
                ("चाल 5m/s", "", "चाल पाँच मीटर प्रति सेकंड", None),
                ("100 m दौड़", "", "एक सौ मीटर दौड़", None),
                ("कक्षा 4A में", "", "कक्षा चार ए में", None),
                ("कक्षा 4 A में 3m", "", "कक्षा चार ए में तीन मीटर", "neither")):
            self.assertEqual(normalize(written, letters=letters), said, written)
            self.assertEqual([w for _, w in doubtful(written, letters=letters)], [why] if why else [], written)

    def test_the_sentence_around_a_piece_settles_the_letter(self):
        self.assertEqual(normalize("3m", around="अगर m = 4, तो 3m"), "तीन एम")
        self.assertEqual(doubtful("3m", around="अगर m = 4, तो 3m"), [])
        self.assertEqual(doubtful("3m"), [("3m", "neither")])

    def test_shuddh_style(self):
        self.assertEqual(normalize("x² − 5x + 6 = 0", style="shuddh"), "एक्स का वर्ग ऋण पाँच एक्स धन छह, बराबर शून्य")

    def test_listener_hears_digits_and_words_the_same(self):
        self.assertEqual(meaning("तीन बटा चार प्लस एक बटा आठ बराबर सात बटा आठ"), meaning("3/4 + 1/8 = 7/8"))

    def scores(self, name):
        rows = list(csv.DictReader(open(ROOT / "bench" / name), delimiter="\t", quoting=csv.QUOTE_NONE))
        ok = sum(compare(meaning(r["spoken"]), meaning(normalize(r["written"])))[0] == 0 for r in rows)
        return ok / len(rows)

    def test_benchmarks_do_not_get_worse(self):
        self.assertGreaterEqual(self.scores("items.tsv"), 0.995)
        self.assertGreaterEqual(self.scores("heldout.tsv"), 0.99)


if __name__ == "__main__":
    unittest.main()
