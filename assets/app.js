/* Language switcher and mobile menu for the We Santhals archive.
   Translations live in assets/i18n.js as window.I18N[lang][key]. */
(function () {
  "use strict";

  var LANGS = ["en", "sat", "bn", "or", "hi"];
  var STORE = "wesanthals.lang";
  var TITLES = {
    en: "", sat: "", bn: "", or: "", hi: ""
  };

  var html = document.documentElement;
  var buttons = Array.prototype.slice.call(document.querySelectorAll(".lang-btn"));

  function t(lang, key) {
    var pack = window.I18N && window.I18N[lang];
    if (pack && Object.prototype.hasOwnProperty.call(pack, key) && pack[key]) {
      return pack[key];
    }
    var en = window.I18N && window.I18N.en;
    return (en && en[key]) || null;
  }

  function apply(lang) {
    if (LANGS.indexOf(lang) === -1) lang = "en";
    html.setAttribute("data-lang", lang);
    html.setAttribute("lang", lang === "sat" ? "sat" : lang);

    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      var key = el.getAttribute("data-i18n");
      var text = t(lang, key);
      if (text) {
        if (!el.hasAttribute("data-en")) {
          el.setAttribute("data-en", el.textContent);
        }
        el.textContent = text;
      } else if (el.hasAttribute("data-en")) {
        el.textContent = el.getAttribute("data-en");
      }
    }

    for (var j = 0; j < buttons.length; j++) {
      var b = buttons[j];
      var on = b.getAttribute("data-lang") === lang;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    }

    // Page title: "<section> · We Santhals — Wesanthals E-Group"
    var key = html.getAttribute("data-page-title");
    if (key && key !== "nav.home") {
      var label = t(lang, key);
      if (label) {
        document.title = label + " \u00b7 We Santhals \u2014 Wesanthals E-Group";
      }
    }

    try { localStorage.setItem(STORE, lang); } catch (e) { /* private mode */ }
  }

  for (var k = 0; k < buttons.length; k++) {
    buttons[k].addEventListener("click", function () {
      apply(this.getAttribute("data-lang"));
    });
  }

  var saved = null;
  try { saved = localStorage.getItem(STORE); } catch (e) { saved = null; }
  apply(saved || "en");

  // Mobile menu
  var btn = document.getElementById("menuBtn");
  var nav = document.getElementById("sitenav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
})();
