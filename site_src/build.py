# -*- coding: utf-8 -*-
"""Builds the static Wesanthals archive site into /scratch/work/site."""
import json, os, re, html, shutil, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "site")

import content
from content import PAGES, STR, ITEMS

LANGS = [("en", "English", "English"),
         ("sat", "Santali", "ᱥᱟᱱᱛᱟᱲᱤ"),
         ("bn", "Bengali", "বাংলা"),
         ("or", "Odia", "ଓଡ଼ିଆ"),
         ("hi", "Hindi", "हिन्दी")]

TR = {}
for code, _, _ in LANGS[1:]:
    p = os.path.join(HERE, "tr.%s.json" % code)
    TR[code] = json.load(open(p, encoding="utf-8"))

E = lambda s: html.escape(s, quote=False)
EA = lambda s: html.escape(s, quote=True)

URL_RE = re.compile(r'(https?://[^\s<>"]+?)(?=[.,;:)]*(\s|$))')

def linkify(text):
    out, last = [], 0
    for m in URL_RE.finditer(text):
        out.append(E(text[last:m.start(1)]))
        u = m.group(1)
        out.append('<a href="%s" target="_blank" rel="noopener">%s</a>' % (EA(u), E(u)))
        last = m.end(1)
    out.append(E(text[last:]))
    return "".join(out)

# ------------------------------------------------------------------ fragments
def figure(name, caption, note=None):
    note = note or STR["ui.image.note"]
    return (
        '<figure class="ph">'
        '<div class="ph-box" role="img" aria-label="%s">'
        '<span class="ph-icon" aria-hidden="true"></span>'
        '<span class="ph-label">%s</span>'
        '<code>%s</code>'
        '</div>'
        '<figcaption>%s<small>%s</small></figcaption>'
        '</figure>' % (EA(caption), E(STR["ui.image.space"]), E(name), E(caption), E(note)))

def table_html(idx):
    t = ITEMS[idx]
    rows = t["rows"]
    if not any(c.strip() for r in rows for c in r):
        return ""
    out = ['<div class="table-wrap"><table class="data">']
    for ri, r in enumerate(rows):
        cells = [c.strip() for c in r]
        if not any(cells):
            continue
        if ri == 0:
            out.append("<thead><tr>%s</tr></thead><tbody>" % "".join("<th>%s</th>" % E(c) for c in cells))
        else:
            out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % linkify(c).replace("\n", "<br>") for c in cells))
    out.append("</tbody></table></div>")
    return "".join(out)

def nav_html(active):
    items = []
    for p in PAGES:
        cls = ' class="is-active"' if p["slug"] == active else ""
        aria = ' aria-current="page"' if p["slug"] == active else ""
        items.append('<li><a href="%s.html"%s%s data-i18n="%s">%s</a></li>'
                     % (p["slug"], cls, aria, p["nav"], E(STR[p["nav"]])))
    return '<ul class="nav-list">%s</ul>' % "".join(items)

LATEST = """
<section class="latest" id="latest">
  <div class="latest-head">
    <span class="badge">New</span>
    <h2 data-i18n="font.latest">%(h)s</h2>
  </div>
  <p class="lead" data-i18n="font.latest.lead">%(lead)s</p>

  <div class="latest-grid">
    <div class="font-card">
      <div class="font-card-top">
        <span class="chip">Unicode</span>
        <span class="chip chip-soft">TTF</span>
      </div>
      <h3 data-i18n="font.latest.card">%(card)s</h3>
      <dl class="meta">
        <dt data-i18n="font.latest.name">%(name)s</dt><dd class="pending" data-i18n="font.latest.pending">%(pending)s</dd>
        <dt data-i18n="font.latest.version">%(version)s</dt><dd class="pending" data-i18n="font.latest.pending">%(pending)s</dd>
        <dt data-i18n="font.latest.date">%(date)s</dt><dd class="pending" data-i18n="font.latest.pending">%(pending)s</dd>
        <dt data-i18n="font.latest.size">%(size)s</dt><dd class="pending" data-i18n="font.latest.pending">%(pending)s</dd>
        <dt data-i18n="font.latest.licence">%(licence)s</dt><dd class="pending" data-i18n="font.latest.pending">%(pending)s</dd>
      </dl>
      <!-- Drop the authors' .ttf at assets/fonts/ol-chiki-unicode.ttf and this button starts working. -->
      <a class="btn btn-download" href="assets/fonts/ol-chiki-unicode.ttf" download>
        <span data-i18n="font.latest.download">%(download)s</span>
        <small data-i18n="font.latest.waiting">%(waiting)s</small>
      </a>
      <p class="hint" data-i18n="font.latest.status">%(status)s</p>
    </div>

    <div class="cmp">
      <table class="compare">
        <thead>
          <tr><th></th>
            <th data-i18n="cmp.head1">%(h1)s</th>
            <th data-i18n="cmp.head2">%(h2)s</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row" data-i18n="cmp.r1">%(r1)s</th>
              <td data-i18n="cmp.r1a">%(r1a)s</td><td data-i18n="cmp.r1b">%(r1b)s</td></tr>
          <tr><th scope="row" data-i18n="cmp.r2">%(r2)s</th>
              <td data-i18n="cmp.r2a">%(r2a)s</td><td data-i18n="cmp.r2b">%(r2b)s</td></tr>
          <tr><th scope="row" data-i18n="cmp.r3">%(r3)s</th>
              <td data-i18n="cmp.r3a">%(r3a)s</td><td data-i18n="cmp.r3b">%(r3b)s</td></tr>
          <tr><th scope="row" data-i18n="cmp.r4">%(r4)s</th>
              <td data-i18n="cmp.r4a">%(r4a)s</td><td data-i18n="cmp.r4b">%(r4b)s</td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <p class="free" data-i18n="font.latest.free">%(free)s</p>
</section>
""" % {
    "h": E(STR["font.latest"]), "lead": E(STR["font.latest.lead"]),
    "card": E(STR["font.latest.card"]), "name": E(STR["font.latest.name"]),
    "version": E(STR["font.latest.version"]), "date": E(STR["font.latest.date"]),
    "size": E(STR["font.latest.size"]), "licence": E(STR["font.latest.licence"]),
    "pending": E(STR["font.latest.pending"]), "download": E(STR["font.latest.download"]),
    "waiting": E(STR["font.latest.waiting"]), "status": E(STR["font.latest.status"]),
    "free": E(STR["font.latest.free"]),
    "h1": E(STR["cmp.head1"]), "h2": E(STR["cmp.head2"]),
    "r1": E(STR["cmp.r1"]), "r1a": E(STR["cmp.r1a"]), "r1b": E(STR["cmp.r1b"]),
    "r2": E(STR["cmp.r2"]), "r2a": E(STR["cmp.r2a"]), "r2b": E(STR["cmp.r2b"]),
    "r3": E(STR["cmp.r3"]), "r3a": E(STR["cmp.r3a"]), "r3b": E(STR["cmp.r3b"]),
    "r4": E(STR["cmp.r4"]), "r4a": E(STR["cmp.r4a"]), "r4b": E(STR["cmp.r4b"]),
}

def i18n_el(tag, key, cls=None, extra=""):
    c = ' class="%s"' % cls if cls else ""
    return '<%s%s data-i18n="%s"%s>%s</%s>' % (tag, c, key, extra, E(STR[key]), tag)

def render_blocks(blocks):
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "hero":
            h = b[1]
            meta = "".join("<span>%s</span>" % E(m) for m in h["meta"] if m.strip())
            out.append(
                '<header class="hero">'
                '<p class="kicker">%s</p>'
                '<h1 class="site-title">%s</h1>'
                '<p class="hero-meta">%s</p>'
                '<div class="hero-rule"></div>'
                '</header>' % (E(h["kicker"]), E(h["name"]), meta))
        elif kind == "copyrightband":
            out.append(
                '<div class="notice notice-copy">'
                '<strong data-i18n="home.copyright.head">%s</strong>'
                '<p data-i18n="home.copyright.p">%s</p>'
                '<p class="notice-small">%s · %s</p>'
                '</div>' % (E(STR["home.copyright.head"]), E(STR["home.copyright.p"]),
                            E(STR["ui.footer.rights"]), E(ITEMS[6]["text"])))
        elif kind == "eyebrow":
            out.append(i18n_el("p", b[1], "eyebrow"))
        elif kind in ("h1", "h2", "h3", "h4"):
            lvl = kind[1]
            cls = "page-title" if lvl == "1" else None
            out.append(i18n_el("h" + lvl, b[1], cls))
        elif kind == "h3raw":
            out.append("<h3>%s</h3>" % E(b[1]))
        elif kind == "p":
            out.append("<p>%s</p>" % linkify(b[1]))
        elif kind == "pi18n":
            out.append('<p data-i18n="pi.%d">%s</p>' % (b[1], linkify(STR["pi.%d" % b[1]])))
        elif kind == "raw":
            out.append('<p class="tight">%s</p>' % linkify(b[1]))
        elif kind == "stray":
            out.append('<p class="stray">%s</p>' % E(b[1]))
        elif kind == "more":
            out.append('<p class="more">%s</p>' % E(b[1]))
        elif kind == "quote":
            out.append('<blockquote><p>%s</p></blockquote>' % E(b[1]))
        elif kind == "quotelines":
            lines = [E(x) for x in b[1] if x.strip()]
            body = "".join("<span>%s</span>" % x for x in lines[:-1])
            cite = lines[-1] if len(lines) > 1 else ""
            out.append('<blockquote class="verse"><p>%s</p><cite>%s</cite></blockquote>' % (body, cite))
        elif kind == "ul":
            out.append('<ul class="list">%s</ul>' % "".join("<li>%s</li>" % linkify(x) for x in b[1]))
        elif kind == "ol":
            out.append('<ol class="list">%s</ol>' % "".join("<li>%s</li>" % linkify(x) for x in b[1]))
        elif kind == "pre":
            out.append('<pre class="chart">%s</pre>' % E("\n".join(b[1]).strip("\n")))
        elif kind == "table":
            out.append(table_html(b[1]))
        elif kind == "divider":
            out.append('<hr class="rule">')
        elif kind == "mags":
            cards = []
            for rng in b[1]:
                lines = [ITEMS[i]["text"] for i in rng]
                title = lines[0].strip()
                rest = "\n".join(lines[1:]).strip("\n")
                cards.append('<div class="mag"><h3>%s</h3><pre class="mag-body">%s</pre></div>'
                             % (E(title), E(rest)))
            out.append('<div class="mag-grid">%s</div>' % "".join(cards))
        elif kind == "capture":
            out.append('<details class="capture"><summary data-i18n="ui.capture">%s</summary>'
                       '<pre>%s</pre></details>'
                       % (E(STR["ui.capture"]), E("\n".join(x for x in b[1] if x.strip()))))
        elif kind == "img":
            out.append(figure(b[1], b[2], b[3] if len(b) > 3 else None))
        elif kind == "source":
            out.append('<p class="source">%s</p>' % E(b[1]))
        elif kind == "latest":
            out.append(LATEST)
        elif kind == "links":
            out.append('<ul class="linklist">%s</ul>' % "".join("<li>%s</li>" % linkify(x) for x in b[1]))
        elif kind == "pmore":
            out.append('<p>%s</p>' % linkify(ITEMS[b[1]]["text"]))
            out.append('<p class="more">%s</p>' % E(ITEMS[b[2]]["text"]))
        elif kind == "pastehead":
            out.append('<div class="pastehead"><p>%s</p><h2>%s</h2></div>'
                       % (E(ITEMS[815]["rows"][0][0]), E(ITEMS[815]["rows"][1][0])))
        elif kind == "letter":
            body = [E(x) for x in b[1] if x.strip()]
            out.append('<div class="letter">%s</div>' % "".join("<p>%s</p>" % x for x in body))
        elif kind == "gallery":
            out.append('<div class="gallery">%s%s%s</div>' % (
                figure("gallery-01.jpg", "Photo Gallery 1"),
                figure("gallery-02.jpg", "Photo Gallery 2"),
                figure("gallery-03.jpg", "Photo Gallery 3")))
        elif kind == "cards2":
            cards = []
            for c in b[1]:
                cards.append('<a class="teaser" href="%s"><h3 data-i18n="%s">%s</h3>'
                             '<p data-i18n="pi.%d">%s</p><span class="arrow" aria-hidden="true">→</span></a>'
                             % (c["href"], c["key"], E(STR[c["key"]]), c["idx"], E(STR["pi.%d" % c["idx"]])))
            out.append('<div class="teasers">%s</div>' % "".join(cards))
        elif kind == "sectiongrid":
            cards = []
            for p in PAGES:
                if p["slug"] in ("index", "about"):
                    continue
                cards.append('<li><a href="%s.html"><span data-i18n="%s">%s</span></a></li>'
                             % (p["slug"], p["nav"], E(STR[p["nav"]])))
            out.append('<section class="sectiongrid"><h2 data-i18n="home.sections">%s</h2>'
                       '<ul>%s</ul></section>' % (E(STR["home.sections"]), "".join(cards)))
        elif kind == "notcaptured":
            out.append('<div class="notice"><strong data-i18n="ui.notcaptured">%s</strong>'
                       '<p data-i18n="ui.notcaptured.p">%s</p></div>'
                       % (E(STR["ui.notcaptured"]), E(STR["ui.notcaptured.p"])))
        elif kind == "feedback":
            out.append("""
<div class="feedback">
  <p>%s</p>
  <p class="mail"><a href="mailto:webmaster@wesanthals.org">webmaster@wesanthals.org</a></p>
  <p class="muted">%s</p>
</div>""" % (E(STR["ui.notcaptured.p"]), E(STR["ui.footer.rights"])))
        elif kind == "about":
            out.append("""
<section class="about-body">
  <h2 data-i18n="about.what">%s</h2>
  <p data-i18n="about.what.p">%s</p>

  <h2 data-i18n="about.copyright">%s</h2>
  <div class="notice notice-copy">
    <p data-i18n="about.copyright.p">%s</p>
    <p data-i18n="about.copyright.p2">%s</p>
    <p class="notice-small">%s</p>
  </div>

  <h2 data-i18n="about.credits">%s</h2>
  <p data-i18n="about.credits.p">%s</p>

  <h2 data-i18n="about.new">%s</h2>
  <p data-i18n="about.new.p">%s</p>

  <h2 data-i18n="about.tech">%s</h2>
  <p data-i18n="about.tech.p">%s</p>

  <h2 data-i18n="about.contact">%s</h2>
  <p class="mail"><a href="mailto:webmaster@wesanthals.org">webmaster@wesanthals.org</a></p>
</section>""" % (E(STR["about.what"]), E(STR["about.what.p"]),
                 E(STR["about.copyright"]), E(STR["about.copyright.p"]),
                 E(STR["about.copyright.p2"]), E(STR["ui.footer.rights"]),
                 E(STR["about.credits"]), E(STR["about.credits.p"]),
                 E(STR["about.new"]), E(STR["about.new.p"]),
                 E(STR["about.tech"]), E(STR["about.tech.p"]),
                 E(STR["about.contact"])))
        else:
            raise SystemExit("unknown block %r" % (kind,))
    return "\n".join(x for x in out if x)

# --------------------------------------------------------------------- page
PAGE = """<!DOCTYPE html>
<html lang="en" data-lang="en" data-page-title="%(titlekey)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="author" content="N. C. Murmu &amp; R. C. Hansdah">
<meta name="copyright" content="Copyrights(C)2001-2010, Wesanthals E-group. Reproduced with the permission of the authors.">
<meta property="og:title" content="%(title)s">
<meta property="og:type" content="website">
<meta property="og:description" content="%(desc)s">
<link rel="stylesheet" href="assets/style.css?v=1">
<link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%%3E%%3Crect width='32' height='32' rx='6' fill='%%239a3b12'/%%3E%%3Ctext x='16' y='23' font-size='18' text-anchor='middle' fill='%%23fbf7f0' font-family='serif'%%3E%%E0%%B1%%9A%%3C/text%%3E%%3C/svg%%3E">
</head>
<body class="%(body_class)s">
<a class="skip" href="#main">Skip to content</a>

<div class="topbar">
  <div class="wrap topbar-in">
    <span class="topbar-label" data-i18n="ui.archived">%(archived)s</span>
    <div class="lang" role="group" aria-label="%(langlabel)s">
      <span class="lang-label" data-i18n="ui.language">%(langlabel)s</span>
      %(langbuttons)s
    </div>
  </div>
</div>

<div class="masthead">
  <div class="wrap masthead-in">
    <a class="brand" href="index.html">
      <span class="brand-name">We Santhals</span>
      <span class="brand-sub">Wesanthals E-Group</span>
    </a>
    <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="sitenav">
      <span class="menu-bars" aria-hidden="true"></span>
      <span data-i18n="ui.menu">%(menu)s</span>
    </button>
  </div>
</div>

<nav class="sitenav" id="sitenav" aria-label="%(navlabel)s">
  <div class="wrap">%(nav)s</div>
</nav>

<main id="main">
  <div class="wrap article">
%(content)s
  </div>
</main>

<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="foot-col">
      <p class="foot-title">Wesanthals E-Group</p>
      <p data-i18n="ui.footer.rights">%(rights)s</p>
      <p class="foot-perm" data-i18n="ui.footer.perm">%(perm)s</p>
    </div>
    <div class="foot-col">
      <p><a href="mailto:webmaster@wesanthals.org">webmaster@wesanthals.org</a></p>
      <p><a href="about.html" data-i18n="nav.about">%(about)s</a></p>
      <p class="muted" data-i18n="ui.footer.made">%(made)s</p>
    </div>
    <div class="foot-col">
      <p class="muted" data-i18n="ui.translation.note">%(tnote)s</p>
    </div>
  </div>
  <div class="wrap foot-bottom">
    <a class="totop" href="#main" data-i18n="ui.top">%(top)s</a>
  </div>
</footer>

<script src="assets/i18n.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
"""

def build():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(os.path.join(OUT, "assets", "fonts"), exist_ok=True)

    # translations bundle
    bundle = {"en": dict(STR)}
    for code in TR:
        bundle[code] = {k: v for k, v in TR[code].items() if v}
    with open(os.path.join(OUT, "assets", "i18n.js"), "w", encoding="utf-8") as f:
        f.write("/* UI strings, headings and short introductions for the five languages. */\n")
        f.write("window.I18N = ")
        json.dump(bundle, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    langbuttons = "".join(
        '<button type="button" class="lang-btn%s" data-lang="%s" lang="%s">%s</button>'
        % (" is-on" if code == "en" else "", code, code, label)
        for code, _, label in LANGS)

    for p in PAGES:
        body = render_blocks(p["blocks"])
        tkey = p["title"]
        title = "%s · We Santhals — Wesanthals E-Group" % STR[tkey] if p["slug"] != "index" \
            else "We Santhals — Wesanthals E-Group archive"
        desc = ("Archived website of N. C. Murmu and R. C. Hansdah: a portal for Santals, "
                "the Ol Chiki script, fonts, dictionaries and Santali literature. "
                "Copyright website, reproduced with the permission of the authors.")
        page = PAGE % dict(
            title=E(title), desc=E(desc), nav=nav_html(p["slug"]), titlekey=p["title"],
            content=body, body_class=p.get("body_class", ""),
            archived=E(STR["ui.archived"]), langlabel=E(STR["ui.language"]),
            menu=E(STR["ui.menu"]), navlabel=E(STR["ui.sections"]),
            rights=E(STR["ui.footer.rights"]), perm=E(STR["ui.footer.perm"]),
            about=E(STR["nav.about"]), made=E(STR["ui.footer.made"]),
            tnote=E(STR["ui.translation.note"]), top=E(STR["ui.top"]),
            langbuttons=langbuttons)
        with open(os.path.join(OUT, p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(page)

    for name in ("style.css", "app.js"):
        shutil.copy(os.path.join(HERE, "assets", name), os.path.join(OUT, "assets", name))

    with open(os.path.join(OUT, "assets", "fonts", "PUT-FONT-FILE-HERE.txt"), "w") as f:
        f.write("Put the authors' new Unicode Ol Chiki font here, named:\n"
                "  ol-chiki-unicode.ttf\n"
                "The download button on fonts.html already points at this file.\n")
    print("built %d pages into %s" % (len(PAGES), os.path.abspath(OUT)))

if __name__ == "__main__":
    build()
