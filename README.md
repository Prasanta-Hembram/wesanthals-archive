# We Santhals — archived Wesanthals E-Group website

A static, bilingual (five-language) archive of the **Wesanthals E-Group** website,
maintained originally by **N. C. Murmu** and **R. C. Hansdah**.

> **Copyright website.** All material belongs to the Wesanthals E-Group and to the
> authors named on each page. It is published here **with the permission of the
> authors, N. C. Murmu and R. C. Hansdah**, who maintain the original site.
> Original notice: `Copyrights(C)2001-2010, Wesanthals E-group`,
> `E-mail: webmaster@wesanthals.org`, `Last updated: February 22, 2010`.
> The Ol Chiki script tutorial carries its own notice:
> `Copyrights©2002, Authors. All rights reserved.`

---

## 1. What this is

* 14 HTML pages, one per section of the original site.
* Plain HTML + one stylesheet + two small scripts. **No build step, no server,
  no database, no external service, no cookies, no tracking.**
* Text recovered from the Web Archive copies of the original pages and reproduced
  **word for word** — original spellings, punctuation and typos are kept.
* Interface, navigation, headings and short introductions are translated into
  **Santali (Ol Chiki), Bengali, Odia and Hindi**; long articles stay in the
  original English.
* 16,084 words of page text, of which about 15,000 are the original archive.

## 2. Files

```
wesanthals-archive/
├── index.html            Home — welcome, Disom Khobor and Ol Chiki teasers
├── mission.html          Our Mission
├── history.html          History — Tilka Majhi, Hul, History of Jharkhand
├── society.html          Religion & Society — myth, totemism, village
│                         administration, marriage, birth, Bitlaha
├── books.html            Books & Magazines — writers, book lists, magazines,
│                         recognition of Santali, links
├── olchiki.html          Ol Chiki Script — full tutorial, letter origins
├── dictionary.html       Dictionary & Grammar
├── fonts.html            Fonts — install help + NEW Unicode font section
├── disom-khobor.html     Disom Khobor (not captured in the archive)
├── culture.html          Art & Culture — film, musical instruments
├── projects.html         Projects (not captured in the archive)
├── pasteboard.html       Pasteboard — SEA AGM notice, news, gallery, links
├── feedback.html         Feedback
├── about.html            About this archive, copyright and permission
├── README.md             This file
├── .nojekyll             Tells GitHub Pages to serve the files as they are
└── assets/
    ├── style.css         The only stylesheet
    ├── app.js            Language switcher + mobile menu
    ├── i18n.js           All five languages, one JSON object
    └── fonts/            Download slot for the fonts (see section 7)
```

## 3. Run it, or publish it

**On your own computer** — open `index.html` in any browser. Everything works
from the file system, including the language switcher.

**On a web server / GitHub Pages** — upload the whole folder. No configuration.
For GitHub Pages: push the folder to a repository, then *Settings → Pages →
Source: Deploy from a branch → main → / (root)*. The site appears at
`https://<user>.github.io/<repo>/`.

## 4. The five languages

The switcher sits in the top-right corner: **English · ᱥᱟᱱᱛᱟᱲᱤ · বাংলা · ଓଡ଼ିଆ · हिन्दी**.

| Code | Language | Script | What is translated |
|------|----------|--------|--------------------|
| `en` | English | Latin | everything (the original text) |
| `sat` | Santali | Ol Chiki | interface, nav, headings, short intros |
| `bn` | Bengali | Bengali | same |
| `or` | Odia | Odia | same |
| `hi` | Hindi | Devanagari | same |

**How it works.** Every translatable element carries a key:

```html
<h2 data-i18n="soc.myth">Santal Myth</h2>
```

`assets/app.js` reads `window.I18N[lang][key]` from `assets/i18n.js` and replaces
the text; if a key has no translation in that language it falls back to the
English already in the page. The choice is remembered in `localStorage`
(`wesanthals.lang`), so it survives page changes and visits.

**To fix or improve a translation**, edit `assets/i18n.js`:

```js
window.I18N = {
  "en":  { "soc.myth": "Santal Myth", ... },
  "sat": { "soc.myth": "ᱥᱟᱱᱛᱟᱲ ᱠᱟᱹᱦᱱᱤ", ... },
  ...
}
```

Only the value on the right of the key needs changing — never the key.

**Names left untranslated on purpose** (they are proper nouns or Santali terms
that the original uses as names): `Disom Khobor`, `Baba Tilka Majhi`,
`Raibar Bapla`, `Sanga bapla`, `Kudam Bapla`, `Kiring Jawae`, `Ghardi jawae`,
`Tunki Dipil Bapla`, `Itut Bapla`, `Nirbolok Bapla`, `Chacho Chatiar`,
`Bitlaha`, `Jam jati`, `Mu Tudag`, `Gahla Tudag`, `Mu-Gahla Tudag`, `Rela`,
`Ahad`, `Pharka`, and the names of writers and places.

**To add a sixth language**: add its code and label to `LANGS` in
`site_src/build.py` (or directly to the `.lang-btn` buttons in every page), add a
`<button class="lang-btn" data-lang="xx">…</button>` in the `.lang` group, and
add an `"xx"` object to `assets/i18n.js`.

## 5. Image spaces

The original photographs and charts were not inside the scraped document, so each
place where the site had an image now holds a **framed space** with its caption
and the expected file name. Drop the file into `assets/img/` with exactly that
name and replace the `<figure class="ph">…</figure>` block with:

```html
<figure>
  <img src="assets/img/ol_alphabets1.gif" alt="Ol Chiki letters, transliteration and IPA">
  <figcaption>Ol Chiki letters, transliteration and IPA</figcaption>
</figure>
```

| Page | Files expected |
|------|----------------|
| `olchiki.html` | `olchiki.gif`, `raghumurmu1.jpg`, `ol_alphabets1.gif`, `ol_diacritic.gif`, `ol_vowels1.gif`, `wordformation2.gif`, `glottal_stop2.gif`, `mu_tudag_ex1.gif`, `mu_gahla_tudag.gif`, `rela_ex.gif`, `puntuations2.gif`, `ol_usara.gif`, `ol_digits.jpg` |
| `history.html` | `tilka-majhi.jpg` |
| `culture.html` | `chandu-lekhon.jpg`, `tirio.jpg`, `dhodro-banam.jpg`, `phet-banam.jpg`, `tumdak.jpg`, `tamak.jpg`, `junko.jpg`, `singa.jpg` |
| `fonts.html` | `keyboard-mapping.gif` |
| `pasteboard.html` | `gallery-01.jpg`, `gallery-02.jpg`, `gallery-03.jpg` |
| `disom-khobor.html` | `disom-khobor-cover.jpg` |

## 6. What was kept, and what was added

**Kept exactly as written** — every paragraph, list, table, address block,
phone number, price, RNI number, e-mail address and date from the source
document, including its original misspellings (`Santals has wonderful…`,
`Additonal consonants`, `puntuations2.gif`, `Orisaa`, `Bhgalpur`).

Small stray fragments that exist in the source (`Dd` on the pasteboard page,
`Sadasd` on the art page, `Sub` before the art essays, and the Wayback Machine
capture record on the Ol Chiki page) are kept, shown in small grey type or inside
a collapsible *Archive capture record* box, so that nothing is lost and nothing
looks like a fault.

**Added in this edition** (nothing else changed):

1. The five-language switcher.
2. A **Latest addition — Unicode Ol Chiki font** section on `fonts.html`
   (section 7 below).
3. Framed image spaces wherever the original had a picture (section 5).
4. A copyright and permission band on the home page, a permission line in every
   footer, and the `about.html` page.
5. Navigation and section structure, so the archive can be browsed.

## 7. The new Unicode Ol Chiki font (the one thing still to fill in)

The Fonts page opens with a highlighted **Latest addition — Unicode Ol Chiki
font** card. The card is complete except for the font file and its details.

**Step 1 — put the file in place.** Copy the authors' font to:

```
assets/fonts/ol-chiki-unicode.ttf
```

The download button on the card already points at that path, so it starts working
the moment the file is there. (Keep the exact name, or change the `href` of
`<a class="btn btn-download" …>` on `fonts.html`.)

**Step 2 — fill the five details.** In `fonts.html`, find the block:

```html
<dl class="meta">
  <dt data-i18n="font.latest.name">Font name</dt><dd class="pending" data-i18n="font.latest.pending">to be added</dd>
  <dt data-i18n="font.latest.version">Version</dt><dd class="pending" data-i18n="font.latest.pending">to be added</dd>
  <dt data-i18n="font.latest.date">Released</dt><dd class="pending" data-i18n="font.latest.pending">to be added</dd>
  <dt data-i18n="font.latest.size">File size</dt><dd class="pending" data-i18n="font.latest.pending">to be added</dd>
  <dt data-i18n="font.latest.licence">Licence</dt><dd class="pending" data-i18n="font.latest.pending">to be added</dd>
</dl>
```

Replace each `<dd class="pending" data-i18n="font.latest.pending">to be added</dd>`
with the real value, and **remove both attributes** so the text is not
overwritten when the language changes:

```html
<dd>Ol Chiki Unicode</dd>
```

**Step 3 — the wording.** The card explains the difference between the legacy
(ANSI) fonts further down the page and the new Unicode font: legacy fonts place
Ol Chiki glyphs on ASCII positions and need a keyboard mapping, while a Unicode
font types the letters at U+1C50–U+1C7F, so text stays readable, searchable and
copyable everywhere. The same paragraph appears in all five languages in
`assets/i18n.js` under `font.latest.*`. If the authors' file differs from that
description, edit the English in `fonts.html` and the four translations in
`assets/i18n.js`.

**Free to install.** The page states, in all five languages, that every font
listed — including the new Unicode one — is free to download, install and use for
personal or commercial work, without any royalty, which is what the original
fonts page said.

## 8. Editing the text

Two ways, both fine:

* **Directly in the HTML.** Each page is self-contained and readable; text sits
  between ordinary `<p>`, `<h2>`, `<li>` tags.
* **Through the generator** (what produced the pages). Sources are in
  `site_src/`:
  * `content.py` — page-by-page structure, English strings, translation keys.
  * `tr.sat.json`, `tr.bn.json`, `tr.or.json`, `tr.hi.json` — translations.
  * `build.py` — writes the HTML, the CSS link, `assets/i18n.js`.
  * `items.json` — the source document, paragraph by paragraph.

  Rebuild with:

  ```bash
  cd site_src && python3 build.py     # writes ../site
  ```

  If you only ever edit the HTML directly, you can ignore `site_src/`
  altogether — it is not needed to run or publish the site.

## 9. Known gaps

* **Disom Khobor** and **Projects** had no recoverable text in the archive; their
  pages say so plainly instead of inventing content. They stay in the menu so the
  shape of the original site remains visible.
* **Feedback** — the original form was not captured; the page gives the
  webmaster e-mail address instead.
* One empty three-row spacer table from the source is not reproduced (it
  contained no text).
* The original `[More]`, `[Click here]` and `[Details]` links pointed at pages
  that were not captured; they are kept as plain text.
* Santali, Bengali, Odia and Hindi interface strings are machine-assisted
  translations and should be reviewed by a native speaker before the site is
  announced. Names of people, places and Santali terms were left untranslated.

## 10. Accessibility and browsers

Semantic headings, a skip link, `aria-current` on the active menu item,
`aria-pressed` on the language buttons, keyboard-visible focus rings, and
`prefers-reduced-motion` support. Tested in Chromium at 1280 px and 360 px wide.
Works in current Chrome, Edge, Firefox and Safari; JavaScript is only needed for
the language switch and the mobile menu — without it every page still reads in
English.

## 11. Rights

* **Content** — © Wesanthals E-Group and the authors named on each page.
  Reproduced with the permission of N. C. Murmu and R. C. Hansdah.
  The Ol Chiki tutorial: © 2002, the authors, all rights reserved.
  Keep these notices with any copy you make.
* **Fonts** — free for personal and commercial use, without royalty, as stated
  on the Fonts page.
* **This archive's own markup, stylesheet and scripts** — released for the
  Wesanthals E-Group to use, change and host as it wishes.

## 12. Permission to translate

The permission to **host** the original site does not, by itself, cover
**translation**. Under the Indian Copyright Act 1957 (s. 14(a)(v)) translation is
one of the exclusive rights of the copyright owner, and an unauthorised
translation is a derivative work. The interface translations on this site
therefore need their own written permission from the authors.

**What the site says until that arrives.** `about.html` carries a
*Permission to translate* box that states plainly that the translations were made
for this archive edition, that they appear beside the English and never replace
it, and that approval is awaited. The English text remains the authoritative
version on every page.

**When the authors reply**, update that box in `about.html` (or in
`site_src/build.py`, the `about` block, and rebuild):

```html
<p class="notice-small">Permission requested: <span class="fill">17 December 2026</span>
&middot; Permission granted: <span class="fill">4 January 2027, e-mail from N. C. Murmu</span>
&middot; Translations prepared by: <span class="fill">your name</span></p>
```

and replace the sentence beginning *"Status of that permission."* with the fact of
the grant, naming the date and the scope the authors agreed to. Keep the original
e-mail with the site's records.

**If permission is refused or never answered**, the honest options are:

1. Remove the language switcher and publish the English archive only — delete the
   `.lang` block from the page template and the `data-i18n` attributes stop
   mattering.
2. Keep the translations unpublished, or publish them privately for the authors
   to review before they go public.
3. Publish under a licence the authors choose, if they offer one.

Never present the translations as the authors' own work, and never let a
translation stand in place of the original text.

## 13. Contact

`webmaster@wesanthals.org` (address from the original site).
