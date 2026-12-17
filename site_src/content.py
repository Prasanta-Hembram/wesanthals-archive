# -*- coding: utf-8 -*-
"""Page specification for the Wesanthals E-Group archive site.

Every paragraph is pulled verbatim from the source ODT (items.json), so the
original wording, spelling and punctuation are preserved exactly.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ITEMS = json.load(open(os.path.join(HERE, "items.json")))

# ---------------------------------------------------------------- i18n keys
# key: English text (used inline in the HTML and as the fallback language)
STR = {
    # navigation / page titles
    "nav.home": "Home",
    "nav.mission": "Our Mission",
    "nav.history": "History",
    "nav.society": "Religion & Society",
    "nav.books": "Books & Magazines",
    "nav.olchiki": "Ol Chiki Script",
    "nav.dictionary": "Dictionary & Grammar",
    "nav.fonts": "Fonts",
    "nav.disom": "Disom Khobor",
    "nav.culture": "Art & Culture",
    "nav.projects": "Projects",
    "nav.pasteboard": "Pasteboard",
    "nav.feedback": "Feedback",
    "nav.about": "About this archive",

    # portal eyebrow labels
    "eye.santals": "a portal for Santals",
    "eye.dictionary": "a portal for Santals Dictionary & Grammar",
    "eye.freedom": "a portal for Santals Freedom Struggle",
    "eye.religion": "a portal for Santals Religion & Social Systems",
    "eye.books": "a portal for Santals Books & Magazines",
    "eye.culture": "a portal for Santals Art & Culture",

    # home
    "home.welcome": "Welcome",
    "home.disom": "Disom Khobor   New !",
    "home.olchiki": "Learn about Ol Chiki !  New!",
    "home.sections": "Sections of this archive",
    "home.copyright.head": "Copyright website, reproduced with permission",
    "home.copyright.p": "All material remains the copyright of the Wesanthals E-Group and of the authors named on each page. It is hosted here with the permission of the authors, N. C. Murmu and R. C. Hansdah.",

    # mission
    "mission.title": "Our Mission",
    "mission.statement": "Mission Statement !",

    # history
    "history.title": "History",
    "history.tilka": "Baba Tilka Majhi",
    "history.hero": "Santal hero:",
    "history.hul": "Hul : Freedom struggle",
    "history.jharkhand": "The History of Jharkhand",
    "history.events": "Events",

    # society
    "soc.title": "Religion & Society",
    "soc.myth": "Santal Myth",
    "soc.myth2": "Santal Myth:",
    "soc.totem": "Totemism :",
    "soc.admin": "Santal Administration",
    "soc.village": "Village administration:",
    "soc.original": "Santal, the original habitants of India",
    "soc.society": "Santal Society",
    "soc.social": "Santal's Social Life",
    "soc.social2": "Santal's Social life:",
    "soc.marriage": "Santal Marriage:",
    "soc.raibar": "Raibar Bapla:",
    "soc.sanga": "Sanga bapla:",
    "soc.kudam": "Kudam Bapla:",
    "soc.kiring": "Kiring Jawae:",
    "soc.ghardi": "Ghardi jawae:",
    "soc.tunki": "Tunki Dipil Bapla:",
    "soc.itut": "Itut Bapla:",
    "soc.nirbolok": "Nirbolok Bapla:",
    "soc.divorce": "Divorce:",
    "soc.birth": "Birth and naming ceremony:",
    "soc.chacho": "Chacho Chatiar:",
    "soc.bitlaha": "Bitlaha:",
    "soc.jamjati": "Jam jati:",

    # books
    "books.title": "Books & Magazines",
    "books.english": "Books in English related to Santali:",
    "books.olchiki": "Santali Books in Ol Chiki Scripts:",
    "books.publishers": "Publishers of Santali Books in Ol Chiki Scripts:",
    "books.magazines": "List of Santali magazines and newspapers currenly being published",
    "books.recognition": "Recognition of Santali language and literature",
    "books.links": "Links:",
    "books.online": "Santali online Dictionary",

    # ol chiki
    "ol.title": "Ol Chiki Script",
    "ol.why": "Why do we need Ol Chiki script ?",
    "ol.indic": "The problems with Indic Scripts:",
    "ol.roman": "The problems with Roman Script:",
    "ol.brief": "A Brief Introduction to Ol Chiki Script",
    "ol.intro": "Introduction:",
    "ol.santali": "Santali language:",
    "ol.olchiki": "Ol Chiki:",
    "ol.letters": "Ol Chiki Letters",
    "ol.diacritics": "Diacritics:",
    "ol.vowels": "Vowels:",
    "ol.wordform": "Word Formation:",
    "ol.addcons": "Additonal consonants :",
    "ol.glottal": "Glottal stop:",
    "ol.mutudag": "Mu Tudag:",
    "ol.gahlatudag": "Gahla Tudag:",
    "ol.mugahla": "Mu-Gahla Tudag:",
    "ol.rela": "Rela:",
    "ol.ahad": "Ahad:",
    "ol.pharka": "Pharka:",
    "ol.punct": "Punctuation marks:",
    "ol.hand": "The hand writing of Ol Chiki letters:",
    "ol.digits": "Digits:",
    "ol.origin": "Origin of Ol Chiki letters:",

    # dictionary
    "dic.title": "Dictionary & Grammar",
    "dic.intro": "Introduction:",
    "dic.pdf": "The pdf files of \u201cA Concise English-Santali Dictionary\u201d",

    # fonts
    "font.title": "Install Ol Chiki fonts",
    "font.advanced": "Advanced feature or optional feature:",
    "font.ack": "Acknowledgement",
    "font.dl": "Down Load Ol Chiki Font:",
    "font.usara": "Down Load Ol Chiki Usara Font:",
    "font.latest": "Latest addition \u2014 Unicode Ol Chiki font",
    "font.latest.lead": "The authors have contributed a new Ol Chiki font in Unicode encoding. The fonts listed further down this page are legacy (ANSI) fonts: their Ol Chiki letters sit on the ASCII positions and need a matching keyboard mapping. The new Unicode font types the Ol Chiki letters at their standard Unicode code points (U+1C50 to U+1C7F), so the same text stays readable, searchable and copyable in any Unicode-aware program, phone or website, with no mapping file.",
    "font.latest.free": "Every font on this page, including the new Unicode font, is free. Anyone may download, install and use them, for personal or commercial work, without paying any royalty.",
    "font.latest.card": "Font file",
    "font.latest.status": "The font file will be placed here as soon as the authors' file is added to the download folder. Until then the card shows the details we hold.",
    "font.latest.name": "Font name",
    "font.latest.version": "Version",
    "font.latest.date": "Released",
    "font.latest.size": "File size",
    "font.latest.licence": "Licence",
    "font.latest.pending": "to be added",
    "font.latest.download": "Download the Unicode font",
    "font.latest.waiting": "file being added",
    "font.compare": "Legacy (ANSI) font and Unicode font",
    "cmp.head1": "Legacy (ANSI) font",
    "cmp.head2": "Unicode font (new)",
    "cmp.r1": "Where the letters live",
    "cmp.r1a": "On ASCII positions",
    "cmp.r1b": "Standard code points U+1C50\u2013U+1C7F",
    "cmp.r2": "Keyboard mapping",
    "cmp.r2a": "A separate mapping file is needed",
    "cmp.r2b": "None needed",
    "cmp.r3": "Search and copy",
    "cmp.r3a": "Text is not readable outside the font",
    "cmp.r3b": "Text stays as real Ol Chiki characters",
    "cmp.r4": "Works in",
    "cmp.r4a": "Word processors with the font installed",
    "cmp.r4b": "Any Unicode-aware device or program",

    # pasteboard
    "pb.title": "Pasteboard",
    "pb.programme": "PROGRAMME:",
    "pb.news": "News & Events",
    "pb.students": "Student's Corner",
    "pb.gallery": "Photo Gallery",
    "pb.links": "Useful Links",
    "pb.update": "News Update !",

    # culture
    "cul.title": "Art & Culture",
    "cul.instruments": "Santal Musical Instruments:",

    # about
    "about.title": "About this archive",
    "about.what": "What this site is",
    "about.what.p": "This is a static, archived edition of the Wesanthals E-Group website, a portal for Santals. The text, tables and lists were recovered from the pages of the original site as they survive in the Web Archive, and they are reproduced here word for word.",
    "about.copyright": "Copyright and permission",
    "about.copyright.p": "This is a copyright website. The material belongs to the Wesanthals E-Group and to the individual authors named on each page. It is hosted here with the permission of the authors, N. C. Murmu and R. C. Hansdah, who maintain the original site.",
    "about.copyright.p2": "The Ol Chiki script tutorial on this site is drawn from the proposal for encoding Ol Chiki in UCS prepared by the authors; that material carries its own notice, Copyrights\u00a92002, Authors, All rights reserved. Please keep the notices with any copy you make.",
    "about.credits": "Credits",
    "about.credits.p": "Original site maintained by N. C. Murmu and R. C. Hansdah. Text compiled by the authors with contributions from Subhas Soren, Salkhu Majhi, D. C. Soren, Indra Govinda Soren and others named on the individual pages.",
    "about.new": "What is new in this edition",
    "about.new.p": "The wording of the archive has not been changed. These are the additions: a language switcher for English, Santali, Bengali, Odia and Hindi; a Unicode font section in Fonts; framed spaces where the original photographs and charts will be placed; and this page with the copyright and permission statement.",
    "about.tech": "How the site is built",
    "about.tech.p": "Plain HTML, one file per section, with a single stylesheet and a single script. No server, no database and no external service is needed: the folder can be opened from a disk or uploaded to any static host.",
    "about.contact": "Contact",

    # ui
    "ui.language": "Language",
    "ui.menu": "Menu",
    "ui.close": "Close",
    "ui.translation.note": "Headings, navigation and short introductions are shown in the selected language. Full articles are kept in the original English.",
    "ui.image.space": "Image space",
    "ui.image.note": "Place the original file here",
    "ui.archived": "Archived page",
    "ui.capture": "Archive capture record",
    "ui.notcaptured": "Not captured",
    "ui.notcaptured.p": "This section of the original site was not preserved in the archive, so there is no text to reproduce here. It is kept in the menu so that the shape of the original site stays visible.",
    "ui.oldlink": "Original link (archive)",
    "ui.footer.rights": "Copyrights(C)2001-2010, Wesanthals E-group",
    "ui.footer.perm": "Copyright website \u00b7 reproduced with the permission of the authors, N. C. Murmu & R. C. Hansdah",
    "ui.footer.made": "Archived edition \u00b7 static site",
    "ui.top": "Back to top",
    "ui.sections": "Sections",
    "ui.updated": "Last updated",
    "ui.download": "Download",
    "ui.email": "E-mail",
}

# paragraphs marked ("pi18n", idx) are translated too
for _i in (11, 15, 19, 33, 44, 518, 565, 603, 736, 883):
    STR["pi.%d" % _i] = ITEMS[_i]["text"]

# ------------------------------------------------------------------ helpers
def pi(i):
    return ("p", ITEMS[i]["text"])

def h(level, key):
    return ("h%d" % level, key)

def img(name, caption, note=None):
    return ("img", name, caption, note)

def quote(i):
    return ("quote", ITEMS[i]["text"])

def quote_lines(idxs):
    return ("quotelines", [ITEMS[i]["text"] for i in idxs])

def ul(idxs):
    return ("ul", [ITEMS[i]["text"] for i in idxs])

def ol(idxs):
    return ("ol", [ITEMS[i]["text"] for i in idxs])

def pre(idxs):
    return ("pre", [ITEMS[i]["text"] for i in idxs])

def tbl(i):
    return ("table", i)

def stray(i):
    return ("stray", ITEMS[i]["text"])

def more(i):
    return ("more", ITEMS[i]["text"])

# -------------------------------------------------------------------- pages
PAGES = []

# ---- Home -------------------------------------------------------------
PAGES.append(dict(
    slug="index", nav="nav.home", title="nav.home", body_class="home",
    blocks=[
        ("hero", dict(
            kicker=ITEMS[0]["text"],
            name=ITEMS[2]["text"],
            meta=[ITEMS[3]["text"], ITEMS[4]["text"], ITEMS[5]["text"], ITEMS[6]["text"]],
        )),
        ("copyrightband", None),
        h(2, "home.welcome"),
        ("pi18n", 11),
        ("cards2", [
            dict(key="home.disom", idx=15, href="disom-khobor.html"),
            dict(key="home.olchiki", idx=19, href="olchiki.html"),
        ]),
        ("sectiongrid", None),
    ]))

# ---- Our Mission ------------------------------------------------------
PAGES.append(dict(
    slug="mission", nav="nav.mission", title="nav.mission",
    blocks=[
        ("eyebrow", "eye.santals"),
        h(1, "mission.title"),
        ("pi18n", 44),
        h(2, "mission.statement"),
        quote(48),
        pi(50),
    ]))

# ---- History ----------------------------------------------------------
PAGES.append(dict(
    slug="history", nav="nav.history", title="nav.history",
    blocks=[
        ("eyebrow", "eye.freedom"),
        h(1, "history.title"),
        quote(54),
        pi(56),
        h(2, "history.tilka"),
        h(3, "history.hero"),
        pi(60),
        img("tilka-majhi.jpg", "Baba Tilka Majhi"),
        h(2, "history.hul"),
        pi(64), pi(66), pi(68), pi(70), pi(72), pi(74), pi(76), pi(78),
        pi(80), pi(82), pi(84), pi(86), pi(88),
        h(2, "history.jharkhand"),
        pi(93),
        h(3, "history.events"),
        ul(range(96, 140)),
        pi(141), pi(143), pi(145), pi(147),
    ]))

# ---- Religion & Society ----------------------------------------------
PAGES.append(dict(
    slug="society", nav="nav.society", title="nav.society",
    blocks=[
        ("eyebrow", "eye.religion"),
        h(1, "soc.title"),
        pi(157),
        quote(159),
        h(2, "soc.myth"),
        h(3, "soc.myth2"),
        pi(165), pi(167),
        h(3, "soc.totem"),
        pi(170), pi(172), pi(174), pi(176), pi(178), pi(180),
        h(2, "soc.admin"),
        h(3, "soc.village"),
        pi(186),
        h(2, "soc.original"),
        pi(190),
        ol(range(192, 196)),
        ("pmore", 197, 198),
        ("h3raw", ITEMS[199]["text"]),
        ("pmore", 201, 202),
        ("pmore", 204, 205),
        ("pmore", 207, 208),
        ("pmore", 210, 211),
        h(2, "soc.society"),
        pi(216),
        ul(range(219, 226)),
        h(2, "soc.social"),
        h(3, "soc.social2"),
        pi(232),
        h(3, "soc.marriage"),
        pi(236), pi(238),
        h(4, "soc.raibar"), pi(241),
        h(4, "soc.sanga"), pi(244),
        h(4, "soc.kudam"), pi(247),
        h(4, "soc.kiring"), pi(250),
        h(4, "soc.ghardi"), pi(253),
        h(4, "soc.tunki"), pi(256),
        h(4, "soc.itut"), pi(259),
        h(4, "soc.nirbolok"), pi(262),
        h(3, "soc.divorce"), pi(266),
        h(3, "soc.birth"), pi(269),
        h(3, "soc.chacho"), pi(272),
        h(3, "soc.bitlaha"), pi(275), pi(277),
        h(3, "soc.jamjati"), pi(281),
    ]))

# ---- Books & Magazines ------------------------------------------------
BOOKS = [
    ("books.title", None),
    quote_lines([288, 289, 290]),
    pi(292),
    pi(296),
]
PROFILES = [(298, 300), (304, [306, 310, 314]), (318, 320), (324, 325),
            (329, 331), (335, 337), (341, 343), (347, 349), (353, 355)]
for name_i, body_i in PROFILES:
    BOOKS.append(("h3raw", ITEMS[name_i]["text"]))
    if isinstance(body_i, list):
        for b in body_i:
            BOOKS.append(pi(b))
    else:
        BOOKS.append(pi(body_i))
BOOKS += [
    pi(359),
    ("divider", None),
    h(3, "books.english"), pi(362),
    h(3, "books.olchiki"), pi(365),
    h(3, "books.publishers"), pi(368),
    ("h3raw", ITEMS[370]["text"][:34]),
    ("raw", ITEMS[370]["text"][34:]),
    ("raw", ITEMS[372]["text"]),
    ("divider", None),
    h(2, "books.magazines"),
    ("raw", ITEMS[380]["text"]),
    ("mags", [range(382, 403), range(404, 426), range(426, 454),
              range(455, 475), range(476, 497), range(498, 515)]),
    ("divider", None),
    h(2, "books.recognition"),
    ("pi18n", 518),
    ul(range(519, 529)),
    h(3, "books.links"),
    pi(531), pi(533),
    h(3, "books.online"),
    pi(537),
]
PAGES.append(dict(slug="books", nav="nav.books", title="nav.books",
                  blocks=[("eyebrow", "eye.books"), h(1, "books.title")] + BOOKS[1:]))

# ---- Ol Chiki Script --------------------------------------------------
OL = [
    ("eyebrow", "eye.santals"),
    h(1, "ol.title"),
    ("capture", [ITEMS[i]["text"] for i in list(range(542, 551)) + [554]]),
    img("olchiki.gif", "Ol Chiki letters"),
    ("pi18n", 565),
    img("raghumurmu1.jpg", "Pandit Raghunath Murmu"),
    ("h3raw", ITEMS[574]["text"]),
    ("raw", ITEMS[575]["text"]),
    pi(576),
    h(2, "ol.why"),
    pi(583), pi(587),
    h(3, "ol.indic"), pi(593),
    h(3, "ol.roman"), pi(599),
    h(2, "ol.brief"),
    ("pi18n", 603),
    ("raw", ITEMS[604]["text"]),
    h(3, "ol.intro"), pi(607), pi(609),
    h(3, "ol.santali"), pi(613),
    h(3, "ol.olchiki"), pi(615),
    h(3, "ol.letters"),
    img("ol_alphabets1.gif", "Ol Chiki letters, transliteration and IPA"),
    pi(621),
    h(3, "ol.diacritics"), pi(624),
    img("ol_diacritic.gif", "Ol Chiki diacritics"),
    h(3, "ol.vowels"), pi(629),
    img("ol_vowels1.gif", "Ol Chiki vowels"),
    pi(633),
    h(3, "ol.wordform"), pi(636), pi(637),
    img("wordformation2.gif", "Word formation examples"),
    h(3, "ol.addcons"), pi(642),
    h(3, "ol.glottal"), pi(645),
    img("glottal_stop2.gif", "Glottal stop examples"),
    h(3, "ol.mutudag"), pi(650),
    img("mu_tudag_ex1.gif", "Mu Tudag examples"),
    h(3, "ol.gahlatudag"), pi(654),
    h(3, "ol.mugahla"), pi(657),
    img("mu_gahla_tudag.gif", "Mu-Gahla Tudag"),
    h(3, "ol.rela"), pi(661),
    img("rela_ex.gif", "Rela examples"),
    h(3, "ol.ahad"), pi(665), pi(666), pi(667),
    h(3, "ol.pharka"), pi(670),
    h(3, "ol.punct"), pi(673),
    img("puntuations2.gif", "Punctuation marks"),
    h(3, "ol.hand"), pi(678),
    img("ol_usara.gif", "Hand writing letters (usara ol)"),
    h(3, "ol.digits"), pi(683),
    img("ol_digits.jpg", "Ol Chiki digits 0-9"),
    h(3, "ol.origin"), pi(688),
    pre(range(689, 725)),
    pi(726),
    ("source", ITEMS[728]["text"]),
]
PAGES.append(dict(slug="olchiki", nav="nav.olchiki", title="nav.olchiki", blocks=OL))

# ---- Dictionary & Grammar --------------------------------------------
PAGES.append(dict(
    slug="dictionary", nav="nav.dictionary", title="nav.dictionary",
    blocks=[
        ("eyebrow", "eye.dictionary"),
        h(1, "dic.title"),
        quote(24),
        h(3, "dic.intro"),
        pi(27),
        h(3, "dic.pdf"),
        ("pi18n", 33),
        pi(35),
        ("raw", ITEMS[36]["text"]),
    ]))

# ---- Fonts ------------------------------------------------------------
FONTS = [
    ("eyebrow", "eye.santals"),
    h(1, "font.title"),
    ("pi18n", 736),
    ("latest", None),
    ("divider", None),
    pi(740),
    ol([742, 743, 744]),
    pi(746),
    pi(748),
    ("more", ITEMS[749]["text"]),
    h(3, "font.advanced"),
    pi(753), pi(754),
    ol(range(756, 760)),
    pi(761), pi(762),
    ol(range(766, 773)),
    ("table", 775),
    h(3, "font.ack"),
    pi(779),
    h(3, "font.dl"),
    pi(783),
    ("more", ITEMS[785]["text"]),
    ("raw", ITEMS[786]["text"]),
    ("raw", ITEMS[787]["text"]),
    h(3, "font.usara"),
    pi(791),
    ("more", ITEMS[792]["text"]),
    ("raw", ITEMS[794]["text"]),
    ("table", 798),
    ("table", 802),
    img("keyboard-mapping.gif", "Ol Chiki keyboard mapping chart"),
]
PAGES.append(dict(slug="fonts", nav="nav.fonts", title="nav.fonts", blocks=FONTS))

# ---- Disom Khobor (not captured) -------------------------------------
PAGES.append(dict(
    slug="disom-khobor", nav="nav.disom", title="nav.disom",
    blocks=[
        ("eyebrow", "eye.santals"),
        h(1, "nav.disom"),
        ("notcaptured", None),
        ("pi18n", 15),
        img("disom-khobor-cover.jpg", "Disom Khobor issue"),
    ]))

# ---- Art & Culture ----------------------------------------------------
CULTURE = [
    ("eyebrow", "eye.culture"),
    h(1, "cul.title"),
    ("pi18n", 883),
    pi(885),
    img("chandu-lekhon.jpg", "Chandu Lekhon, the first Santali feature film"),
    h(2, "cul.instruments"),
    pi(889),
    img("tirio.jpg", "Tirio, the bamboo flute"),
    pi(891),
    ("links", [ITEMS[i]["text"] for i in range(893, 898)]),
    img("dhodro-banam.jpg", "Dhodro banam"),
    pi(901),
    img("phet-banam.jpg", "Phet banam"),
    pi(903),
    img("tumdak.jpg", "Tumdak (madol)"),
    pi(905),
    img("tamak.jpg", "Tamak"),
    pi(907),
    img("junko.jpg", "Junko, ankle bells"),
    pi(909),
    img("singa.jpg", "Singa"),
    ("stray", ITEMS[913]["text"]),
    ("pmore", 916, 917),
    ("pmore", 920, 921),
    ("pmore", 924, 925),
    ("pmore", 926, 927),
    ("pmore", 928, 929),
    ("pmore", 930, 931),
]
PAGES.append(dict(slug="culture", nav="nav.culture", title="nav.culture", blocks=CULTURE))

# ---- Projects (not captured) -----------------------------------------
PAGES.append(dict(
    slug="projects", nav="nav.projects", title="nav.projects",
    blocks=[
        ("eyebrow", "eye.santals"),
        h(1, "nav.projects"),
        ("notcaptured", None),
    ]))

# ---- Pasteboard -------------------------------------------------------
PASTE = [
    h(1, "pb.title"),
    ("stray", ITEMS[812]["text"]),
    ("pastehead", None),
    h(3, "pb.programme"),
    ("raw", ITEMS[819]["text"]),
    ("raw", ITEMS[820]["text"]),
    ("raw", ITEMS[821]["text"]),
    ("raw", ITEMS[822]["text"]),
    ("raw", ITEMS[823]["text"]),
    ("raw", ITEMS[824]["text"]),
    ("raw", ITEMS[825]["text"]),
    ("raw", ITEMS[826]["text"]),
    ("raw", ITEMS[827]["text"]),
    ("raw", ITEMS[828]["text"]),
    ("raw", ITEMS[829]["text"]),
    ("raw", ITEMS[830]["text"]),
    ("raw", ITEMS[831]["text"]),
    ("divider", None),
    ("letter", [ITEMS[i]["text"] for i in range(833, 842)]),
    ("divider", None),
    h(3, "pb.news"), pi(849),
    h(3, "pb.students"), pi(852),
    h(3, "pb.gallery"), pi(855),
    ("gallery", None),
    h(3, "pb.links"), pi(858),
    h(3, "pb.update"),
    pi(861), pi(863), pi(864),
    ("raw", ITEMS[865]["text"]),
    ("raw", ITEMS[866]["text"]),
    ("raw", ITEMS[867]["text"]),
    ("raw", ITEMS[868]["text"]),
    ("raw", ITEMS[869]["text"]),
    ("raw", ITEMS[870]["text"]),
    ("raw", ITEMS[871]["text"]),
    ("raw", ITEMS[872]["text"]),
]
PAGES.append(dict(slug="pasteboard", nav="nav.pasteboard", title="nav.pasteboard", blocks=PASTE))

# ---- Feedback ---------------------------------------------------------
PAGES.append(dict(
    slug="feedback", nav="nav.feedback", title="nav.feedback",
    blocks=[
        ("eyebrow", "eye.santals"),
        h(1, "nav.feedback"),
        ("feedback", None),
    ]))

# ---- About this archive ----------------------------------------------
PAGES.append(dict(
    slug="about", nav="nav.about", title="nav.about",
    blocks=[
        h(1, "about.title"),
        ("about", None),
    ]))
