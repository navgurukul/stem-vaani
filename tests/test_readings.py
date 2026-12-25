"""Run: python3 -m unittest discover tests      (no packages needed)"""
import csv
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from stemvaani import normalize, meaning, compare  # noqa: E402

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
