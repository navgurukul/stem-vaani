"""The tables: letters, Greek, symbols, units, elements. Data only, shared by the text step (normalize.py)
and by the listener that scores what a recogniser heard (listen.py)."""

LETTERS = dict(a="ए", b="बी", c="सी", d="डी", e="ई", f="एफ़", g="जी", h="एच", i="आई", j="जे", k="के", l="एल", m="एम",
               n="एन", o="ओ", p="पी", q="क्यू", r="आर", s="एस", t="टी", u="यू", v="वी", w="डब्ल्यू", x="एक्स", y="वाई",
               z="ज़ेड")

# char -> (said, meaning token)
GREEK = {"π": ("पाई", "pi"), "θ": ("थीटा", "theta"), "α": ("अल्फ़ा", "alpha"), "β": ("बीटा", "beta"),
         "γ": ("गामा", "gamma"), "δ": ("डेल्टा", "delta"), "Δ": ("डेल्टा", "delta"), "λ": ("लैम्डा", "lambda"),
         "μ": ("म्यू", "mu"), "σ": ("सिग्मा", "sigma"), "Σ": ("सिग्मा", "sigma"), "ω": ("ओमेगा", "omega"),
         "Ω": ("ओमेगा", "omega"), "φ": ("फ़ाई", "phi"), "ϕ": ("फ़ाई", "phi"), "ρ": ("रो", "rho"),
         "ε": ("एप्सिलॉन", "epsilon"), "τ": ("टाऊ", "tau"), "η": ("ईटा", "eta"), "ν": ("न्यू", "nu")}

# style -> word.  classroom: what a Hindi-medium maths teacher says; shuddh: the textbook's Hindi terms.
WORDS = {
    "plus": ("प्लस", "धन"), "minus": ("माइनस", "ऋण"), "times": ("गुणा", "गुणा"), "divide": ("भाग", "भाग"),
    "equals": ("बराबर", "बराबर"), "square": ("स्क्वेयर", "का वर्ग"), "cube": ("क्यूब", "का घन"),
    "power": ("की घात", "की घात"), "sqrt": ("रूट", "वर्गमूल"), "cbrt": ("क्यूब रूट", "घनमूल"),
    "percent": ("प्रतिशत", "प्रतिशत"), "whole": ("होल", "पूरे"), "open": ("ब्रैकेट में", "कोष्ठक में"),
    "close": ("ब्रैकेट बंद", "कोष्ठक बंद"), "over": ("बटा", "बटा"), "less": ("लेस दैन", "लेस दैन"),
    "greater": ("ग्रेटर दैन", "ग्रेटर दैन"), "inside": ("के अंदर", "के अंदर"),
}

# symbol -> said (same in both styles)
SYMBOLS = {
    "≠": "बराबर नहीं", "≈": "लगभग बराबर", "≤": "लेस दैन या बराबर", "≥": "ग्रेटर दैन या बराबर", "<=": "लेस दैन या बराबर",
    ">=": "ग्रेटर दैन या बराबर", "!=": "बराबर नहीं", "∞": "अनंत", "∴": "इसलिए", "∵": "क्योंकि", "⇒": "इसलिए", "=>": "इसलिए",
    "∠": "कोण", "△": "त्रिभुज", "∆": "त्रिभुज", "∥": "समांतर", "⊥": "लंब", "≅": "सर्वांगसम", "∈": "बिलॉन्ग्स टू",
    "∪": "यूनियन", "∩": "इंटरसेक्शन", "⊂": "सबसेट", "∑": "समेशन", "∫": "इंटीग्रल", "∝": "समानुपाती", "∂": "डेल",
    "±": "प्लस माइनस", "+-": "प्लस माइनस", "⇌": "रिवर्सिबल", "&": "और", "@": "एट", "#": "नंबर",
}

# unit symbol (as written, case matters) -> (said, said when more than one, meaning token)
UNITS = {
    "km": ("किलोमीटर", None, "km"), "m": ("मीटर", None, "m"), "cm": ("सेंटीमीटर", None, "cm"),
    "mm": ("मिलीमीटर", None, "mm"), "nm": ("नैनोमीटर", None, "nm"), "kg": ("किलोग्राम", None, "kg"),
    "g": ("ग्राम", None, "g"), "gm": ("ग्राम", None, "g"), "mg": ("मिलीग्राम", None, "mg"),
    "l": ("लीटर", None, "l"), "L": ("लीटर", None, "l"), "ml": ("मिलीलीटर", None, "ml"),
    "mL": ("मिलीलीटर", None, "ml"), "kl": ("किलोलीटर", None, "kl"), "kL": ("किलोलीटर", None, "kl"),
    "s": ("सेकंड", None, "s"), "sec": ("सेकंड", None, "s"), "min": ("मिनट", None, "min"),
    "h": ("घंटा", "घंटे", "h"), "hr": ("घंटा", "घंटे", "h"), "hrs": ("घंटा", "घंटे", "h"),
    "N": ("न्यूटन", None, "newton"), "J": ("जूल", None, "joule"), "kJ": ("किलोजूल", None, "kj"),
    "W": ("वाट", None, "watt"), "kW": ("किलोवाट", None, "kw"), "MW": ("मेगावाट", None, "megawatt"),
    "Wh": ("वाट घंटा", None, "wh"), "kWh": ("किलोवाट घंटा", None, "kwh"), "V": ("वोल्ट", None, "volt"), "kV": ("किलोवोल्ट", None, "kv"),
    "A": ("एम्पियर", None, "ampere"), "mA": ("मिलीएम्पियर", None, "ma"), "Ω": ("ओम", None, "ohm"),
    "Hz": ("हर्ट्ज़", None, "hz"), "kHz": ("किलोहर्ट्ज़", None, "khz"), "Pa": ("पास्कल", None, "pascal"),
    "kPa": ("किलोपास्कल", None, "kpa"), "K": ("केल्विन", None, "kelvin"), "mol": ("मोल", None, "mol"),
    "cal": ("कैलोरी", None, "cal"), "kcal": ("किलोकैलोरी", None, "kcal"), "C": ("कूलॉम", None, "coulomb"),
    "M": ("मोलर", None, "molar"), "atm": ("एटमॉस्फ़ियर", None, "atm"), "eV": ("इलेक्ट्रॉन वोल्ट", None, "ev"),
    "rs": ("रुपया", "रुपये", "rs"), "Rs": ("रुपया", "रुपये", "rs"), "RS": ("रुपया", "रुपये", "rs"),
    "ohm": ("ओम", None, "ohm"), "ohms": ("ओम", None, "ohm"),
    "dB": ("डेसिबल", None, "db"), "ha": ("हेक्टेयर", None, "ha"), "ft": ("फ़ुट", None, "ft"),
    "inch": ("इंच", None, "inch"), "kmph": ("किलोमीटर प्रति घंटा", None, "km per h"),
    "GB": ("जी बी", None, "g b"), "MB": ("एम बी", None, "m b"), "KB": ("के बी", None, "k b"),
    "cc": ("सी सी", None, "c c"),
    "MHz": ("मेगाहर्ट्ज़", None, "mhz"), "GHz": ("गीगाहर्ट्ज़", None, "ghz"), "MPa": ("मेगापास्कल", None, "mpa"),
    "mV": ("मिलीवोल्ट", None, "mv"), "mW": ("मिलीवाट", None, "mw"), "GW": ("गीगावाट", None, "gw"), "mJ": ("मिलीजूल", None, "mj"),
    "MJ": ("मेगाजूल", None, "mjoule"), "kN": ("किलोन्यूटन", None, "kn"), "ms": ("मिलीसेकंड", None, "ms"),
    "ns": ("नैनोसेकंड", None, "ns"), "nF": ("नैनोफ़ैरड", None, "nf"), "pF": ("पिकोफ़ैरड", None, "pf"), "mF": ("मिलीफ़ैरड", None, "mf"),
    "nC": ("नैनोकूलॉम", None, "nc"), "mC": ("मिलीकूलॉम", None, "mc"), "nA": ("नैनोएम्पियर", None, "na"),
    "keV": ("किलो इलेक्ट्रॉन वोल्ट", None, "kev"), "MeV": ("मेगा इलेक्ट्रॉन वोल्ट", None, "mev"), "dm": ("डेसीमीटर", None, "dm"),
}
# μ and the unit stuck to it; after a number they are always micro-, with no number only those that are no product (μg is friction × g)
MICRO = {"m": "माइक्रोमीटर", "g": "माइक्रोग्राम", "s": "माइक्रोसेकंड", "L": "माइक्रोलीटर", "l": "माइक्रोलीटर", "A": "माइक्रोएम्पियर",
         "V": "माइक्रोवोल्ट", "W": "माइक्रोवाट", "F": "माइक्रोफ़ैरड", "C": "माइक्रोकूलॉम", "J": "माइक्रोजूल"}
MICRO_ALONE = set("mLAVF")
OHMS = {"k": "किलोओम", "M": "मेगाओम", "m": "मिलीओम"}
# a lone letter is a unit only when the number and the text around it say so (5 m is five metres, 5m + 3 is algebra)
LONE_UNITS = set("mgslLhNJWVAKCM")
# these may be read as units even with no number in front: "दूरी (km में)"
BARE_UNITS = {"km", "cm", "mm", "kg", "mg", "ml", "mL", "kmph", "kWh", "Hz", "kHz", "MHz", "GHz", "kPa", "MPa", "kW", "MW", "kJ",
              "mA", "mV", "nm", "eV", "mol"}
# units of one letter over another: read as units with no number in front ("चाल m/s में"); any other pair is a fraction
BARE_PAIRS = {("m", "s"), ("m", "h"), ("m", "min"), ("g", "L"), ("g", "l"), ("g", "mL"), ("g", "ml"), ("g", "cm"), ("g", "mol"),
              ("J", "kg"), ("J", "s"), ("J", "g"), ("J", "mol"), ("N", "m"), ("N", "C"), ("N", "kg"), ("N", "cm"), ("N", "mm"),
              ("V", "m"), ("C", "s"), ("W", "m"), ("L", "min"), ("l", "min"), ("L", "s"), ("L", "h")}

# Hindi unit names and what they measure: a slash between two kinds is "per" (किलोमीटर/लीटर), within one kind it is "or" (मीटर/सेंटीमीटर)
HINDI_UNITS = {w: kind for kind, words in {
    "length": "किलोमीटर किमी मीटर मी सेंटीमीटर सेमी मिलीमीटर मिमी मील फुट फ़ुट इंच",
    "mass": "किलोग्राम किलो किग्रा ग्राम मिलीग्राम क्विंटल टन", "volume": "लीटर मिलीलीटर मिली गैलन",
    "time": "घंटा घंटे सेकंड सेकेंड सेकण्ड मिनट", "money": "रुपये रुपए रुपया रु ₹ पैसे", "amount": "मोल", "force": "न्यूटन",
    "energy": "जूल कैलोरी", "charge": "कूलॉम", "voltage": "वोल्ट"}.items() for w in words.split()}
PERIODS = set("दिन सप्ताह हफ़्ता हफ्ता हफ़्ते हफ्ते महीना महीने माह साल वर्ष".split())
# these pairs are "per" even with no number in front; the rest ("ग्राम/लीटर") need one, or a word such as घनत्व
SURE_PER = {("length", "time"), ("length", "volume"), ("volume", "time"), ("money", "mass"), ("money", "volume"), ("money", "length"),
            ("money", "time"), ("energy", "mass"), ("energy", "time"), ("force", "charge"), ("charge", "time")}
RATE_CUES = set("घनत्व सांद्रता दर माइलेज चाल वेग गति density rate speed".split())

# products of letters that no word looks like; and those that need a word of their subject near them
FORMULA_WORDS = {"mgh", "nRT", "qvB", "lbh"}
FORMULA_CUES = {"ma": "बल force", "mg": "भार वज़न वजन बल weight force", "mv": "संवेग momentum", "IR": "विभव विभवांतर वोल्टेज voltage ओम",
                "VI": "शक्ति power", "PV": "गैस दाब आयतन gas", "bh": "क्षेत्रफल area", "lb": "क्षेत्रफल area", "vt": "दूरी distance",
                "ut": "दूरी विस्थापन distance"}
# words that change the word before them: एक रुपया, but एक रुपये का.
POSTPOSITIONS = frozenset("का की के को में से पर तक ने बाद वाला वाले वाली".split())
# a letter after a number is a label, not a unit, behind these: "कक्षा 4 A"
LABEL_CUES = set("""कक्षा क्लास सेक्शन प्रश्न सवाल विकल्प चित्र अध्याय अभ्यास नंबर नम्बर वार्ड ब्लॉक ब्लाक सेक्टर कमरा कमरे सीट फ्लैट फ़्लैट
प्लेटफ़ॉर्म प्लेटफॉर्म गेट सेट टेबल तालिका class section question option figure fig no number block sector room seat flat gate bus set
table grade ex exercise chapter part""".split())
THOUSAND_CUES = set("""followers follower subscribers subscriber views likes फ़ॉलोअर फॉलोअर फ़ॉलोअर्स फॉलोअर्स सब्सक्राइबर सब्सक्राइबर्स व्यूज़ व्यूज
लाइक लाइक्स रुपये रुपए सैलरी salary रन run""".split())
OHM_CUES = set("प्रतिरोध प्रतिरोधकता ओम मात्रक इकाई यूनिट resistance resistor ohm unit".split())
# what "8m" at the end of 3m + 5m = 8m is: metres when the line measures something, a term of an expression otherwise
MEASURE_CUES = {"m": "लंबाई लम्बाई लंबी लम्बी लंबा लम्बा दूरी दूर ऊँचाई ऊंचाई चौड़ाई गहराई रस्सी कपड़ा तार परिमाप length distance rope height",
                "g": "द्रव्यमान वज़न वजन भार भारी mass weight", "l": "पानी दूध तेल धारिता आयतन water milk volume",
                "s": "समय सेकंड अवधि time", "h": "समय घंटे घंटा अवधि time"}
MEASURE_CUES["L"] = MEASURE_CUES["l"]
MEASURE_CUES.update({
    "A": "धारा करंट current ammeter अमीटर", "V": "वोल्टेज विभव विभवांतर बैटरी सेल voltage battery", "N": "बल force",
    "W": "शक्ति बल्ब हीटर power bulb", "J": "ऊर्जा कार्य energy work", "K": "तापमान ताप temperature", "C": "आवेश charge",
    "M": "विलयन सांद्रता molarity solution"})
# what a number of m² or m³ measures: क्षेत्रफल 12m²
POWER_CUES = {"2": "क्षेत्रफल खेत ज़मीन जमीन प्लॉट फ़र्श फर्श area", "3": "आयतन धारिता टंकी volume"}
# the letters that usually stand for what a unit measures: h = 5m, t = 5s, V = 12V
QUANTITIES = {"m": "hdlsrbaHDLSRB", "g": "m", "s": "tT", "h": "tT", "l": "vV", "L": "vV", "A": "Ii", "V": "VE", "N": "FWNTRf",
              "W": "P", "J": "EWQKUH", "K": "T", "C": "Qq", "M": "CM"}
# "m निकालो", "m का मान": the letter is a number to be found
FIND_CUES = set("निकालो निकालें निकालिए निकालना निकालते ज्ञात बताओ बताइए पता find solve".split())

FUNCTIONS = {"sin": "साइन", "cos": "कॉस", "tan": "टैन", "cot": "कॉट", "sec": "सेक", "cosec": "कोसेक", "csc": "कोसेक",
             "log": "लॉग", "ln": "एल एन", "lim": "लिमिट"}

# read letter by letter wherever they stand
ABBREVIATIONS = {"HCF", "LCM", "SI", "CGS", "MKS", "DNA", "RNA", "ATP", "LED", "AC", "DC", "CP", "SP", "MP", "LHS",
                 "RHS", "GST", "EMI", "LPG", "CNG", "PVC", "UV", "pH", "CBSE", "NCERT", "MCQ", "GK", "BMI", "AB", "CD"}

ELEMENTS = set("""H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb
Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir
Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr""".split())
# all-capital formulae with no digit: read as chemistry only next to other chemistry
CAPS_FORMULAE = {"CO", "NO", "KOH", "HF", "HI", "HCN", "KI", "CN", "OH", "NH", "CH", "CS", "KF", "HS"}
# one element and a count, safe anywhere
SIMPLE_MOLECULES = {"H2", "O2", "N2", "F2", "I2", "O3", "P4", "S8", "Cl2", "Br2"}
# formulae pupils type in small letters: "h2so4 ka formula"
TYPED_FORMULAE = {f.lower(): f for f in """H2O CO2 H2SO4 HCl NaCl NaOH O2 H2 N2 CH4 NH3 CaCO3 HNO3 C6H12O6 H2O2 SO2
NO2 CaO MgO KOH Na2CO3 NaHCO3 CuSO4 ZnSO4 FeSO4 AgNO3 KMnO4 C2H5OH CH3COOH Fe2O3 Al2O3 H3PO4 CaCl2 MgCl2 KCl ZnO CuO
SO3 N2O O3 Cl2 C2H6 C2H4 C2H2 C3H8 CaSO4 BaSO4 PbO Ca(OH)2 Mg(OH)2""".split() if any(ch.isdigit() for ch in f)}
# small-letter formulae with no digit: only next to a chemistry word
TYPED_PLAIN = {f.lower(): f for f in "NaCl HCl NaOH MgO CaO KOH KCl ZnO CuO HBr AgCl FeS".split()}
# these are no word in any language we meet, so they are formulae anywhere
TYPED_SURE = {f.lower(): f for f in "NaCl NaOH KCl MgO ZnO CuO AgCl".split()}
# words that are never variables, even next to an = or a +
NEVER_VARS = set("kya hai ho to so or and the is if ya aur ka ki ke ko se na ans not are for".split())
CHEM_CUES = """गैस अम्ल क्षार लवण ऑक्साइड सूत्र अणु यौगिक तत्व अभिक्रिया रासायनिक परमाणु आयन धातु अधातु विलयन एसिड
gas acid base salt oxide formula molecule compound element reaction chemical atom ion metal solution carbon oxygen
hydrogen nitrogen sodium chlorine""".split()
STATES = {"s": "ठोस", "l": "द्रव", "g": "गैस", "aq": "जलीय"}

GEOMETRY_CUES = """त्रिभुज कोण रेखा रेखाखंड भुजा भुजाएँ बिंदु चतुर्भुज आयत समांतर किरण जीवा व्यास त्रिज्या वृत्त triangle angle line
side point segment ray chord rectangle square parallelogram""".split()
TIME_CUES = "बजे बजकर सुबह शाम रात दोपहर समय घड़ी am pm AM PM a.m. p.m. time".split()
YEAR_BEFORE = {"सन्", "सन", "वर्ष", "साल", "ईस्वी", "year"}
# short Latin words that are words, not products of variables
STOPWORDS = set("""is if of or in on at to by an as be do go he me my no so up us we the and for are but not you all
can was one two ka ki ke ko se hai aur ya ho par kya ye yeh wo jo na bhi tak ek das ab kab jab tab hi tha thi the kar
ke aap hum tum mai main isi usi yah vah has had its it let then when what find solve given put get add sum new now
how why who am pm sq ans eg ie vs etc no yes ok max say set see try use via""".split())
