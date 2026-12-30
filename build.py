#!/usr/bin/env python3
"""Build the static Desire Agency site from local source files.

Does not publish, push, or create a repository.
Run from this directory: python3 build.py
"""
from __future__ import annotations

import html
import json
import shutil
import verticals
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
TOOLS = json.loads((DATA / "tools.json").read_text())
TOOLS_EN = json.loads((DATA / "tools_en.json").read_text())
TOOLS_PT = json.loads((DATA / "tools_pt.json").read_text())
PRUEF = "18.11.2026"
PRUEF_EN = "18 November 2026"
PRUEF_PT = "18 de novembro de 2026"
N_TOOLS = int(TOOLS.get("n_eintraege") or len(TOOLS["tools"]))

def esc(s) -> str:
    return html.escape("" if s is None else str(s), quote=True)


def prefix(depth: int) -> str:
    return "" if depth == 0 else "../" * depth


def tool_view(src: dict, lang: str) -> dict:
    en = TOOLS_EN.get(src["id"], {})
    if lang == "pt":
        pt = TOOLS_PT.get(src["id"], {})
        return {
            **src,
            "kategorie": pt.get("kategorie") or src["kategorie"],
            "kurz": pt.get("kurz") or src["kurz"],
            "preis": pt.get("preis") or src["preis"],
            "preis_status": pt.get("preis_status") or src["preis_status"],
            "affiliate_detail": pt.get("affiliate_detail") or src["affiliate_detail"],
        }
    if lang == "en":
        return {
            **src,
            "kategorie": en.get("kategorie") or src["kategorie"],
            "kurz": en.get("kurz") or src["kurz"],
            "preis": en.get("preis") or src["preis"],
            "preis_status": en.get("preis_status") or src["preis_status"],
            "affiliate_detail": en.get("affiliate_detail") or src["affiliate_detail"],
        }
    return src


def group_of(t: dict) -> str:
    cat = (t.get("kategorie") or "").lower()
    if "ki-" in cat or cat.startswith("ai ") or "/ ai" in cat or "ai agents" in cat or "ai apps" in cat or "ai development" in cat or "ai workflow" in cat:
        return "ai"
    return "automation"


def status_class(status: str) -> str:
    s = (status or "").lower()
    if "unbekannt" in s or s in ("unknown", "desconhecido"):
        return "badge-unknown"
    if "teilweise" in s or "partial" in s or "parcial" in s or "vorbehalt" in s or "caveat" in s or "ressalva" in s:
        return "badge-partial"
    return ""


# ---------------------------------------------------------------------------
# Shared chrome
# ---------------------------------------------------------------------------

def T3(lang: str, en: str, de: str, pt: str) -> str:
    return {"en": en, "de": de, "pt": pt}[lang]


NAV = {
    "pt": [
        ("home", "Início"),
        ("websites", "Sites"),
        ("n8n", "Recomendação n8n"),
        ("templates", "Templates"),
        ("directory", "Diretório"),
        ("legal", "Aviso legal"),
    ],
    "en": [
        ("home", "Home"),
        ("websites", "Websites"),
        ("n8n", "Recommend n8n"),
        ("templates", "Templates"),
        ("directory", "Directory"),
        ("legal", "Legal notice"),
    ],
    "de": [
        ("home", "Start"),
        ("websites", "Websites"),
        ("n8n", "n8n-Empfehlung"),
        ("templates", "Templates"),
        ("directory", "Verzeichnis"),
        ("legal", "Impressum"),
    ],
}

SUBSCRIBE_URL = "https://desireagency.beehiiv.com/subscribe"
SUBSCRIBE_LABEL = {
    "en": "Get the build log",
    "de": "Build-Log abonnieren",
    "pt": "Receber o build log",
}

FOOT = {
    "en": (
        f"Prices and programme terms as of {PRUEF_EN}, from the vendors’ official pages."
    ),
    "de": (
        f"Stand der Preise und Programmbedingungen: {PRUEF}, offizielle Seiten der Anbieter."
    ),
    "pt": (
        f"Preços e condições dos programas a {PRUEF_PT}, a partir das páginas oficiais dos fornecedores."
    ),
}


PAGES = ("home", "websites", "n8n", "templates", "directory", "legal")
LANGS = (("en", "en"), ("de", "de"), ("pt", "pt-PT"))
CANONICAL = {}
for _l, _pre in (("en", ""), ("de", "/de"), ("pt", "/pt")):
    for _p in PAGES:
        CANONICAL[(_l, _p)] = _pre + "/" if _p == "home" else f"{_pre}/{_p}/"


DEMOS_OV = {"en": "/demos/en/", "de": "/demos/de/", "pt": "/demos/"}
SHOWCASE = {
    "en": {
        "nav": "Examples", "kicker": "Examples", "h2": "See our demo sites",
        "lede_home": "Six clickable demo sites for fictional neighbourhood businesses. Open one and try it the way a customer would.",
        "lede_web": "Six clickable demo sites, each with its own look. The businesses are fictional — this is how your site can look on a phone.",
        "all": "See all examples", "cta": "See examples", "open": "Open demo", "mark": "Demo",
    },
    "de": {
        "nav": "Beispiele", "kicker": "Beispiele", "h2": "Unsere Demo-Websites ansehen",
        "lede_home": "Sechs klickbare Demo-Websites für fiktive Betriebe aus der Nachbarschaft. Öffne eine und probiere sie aus wie deine Kundschaft.",
        "lede_web": "Sechs klickbare Demo-Websites, jede mit eigenem Stil. Die Betriebe sind fiktiv — so kann deine Seite auf dem Handy aussehen.",
        "all": "Alle Beispiele ansehen", "cta": "Beispiele ansehen", "open": "Demo öffnen", "mark": "Demo",
    },
    "pt": {
        "nav": "Exemplos", "kicker": "Exemplos", "h2": "Veja as nossas demos",
        "lede_home": "Seis sites de demonstração para negócios de bairro fictícios. Abra um e experimente como se fosse cliente.",
        "lede_web": "Seis sites de demonstração, cada um com o seu estilo. Os negócios são fictícios — assim pode ficar o seu site no telemóvel.",
        "all": "Ver todos os exemplos", "cta": "Ver exemplos", "open": "Ver demo", "mark": "Demo",
    },
}


def rel(frm: str, to: str) -> str:
    """Relative URL between two site paths (both directory-style, e.g. /de/n8n/ -> /n8n/ = ../../n8n/)."""
    f = [x for x in frm.split("/") if x]
    t = [x for x in to.split("/") if x]
    i = 0
    while i < len(f) and i < len(t) and f[i] == t[i]:
        i += 1
    out = "../" * (len(f) - i) + ("/".join(t[i:]) + "/" if t[i:] else "")
    return out or "./"


def page_paths(lang: str, depth: int = 0, page: str = "home") -> dict:
    """Relative links from (lang, page) to every other page plus shared assets. depth is kept for old callers."""
    cur = CANONICAL[(lang, page)]
    root = rel(cur, "/")
    d = {k: rel(cur, CANONICAL[(lang, k)]) for k in PAGES}
    d.update({
        "config": root + "config.js", "css": root + "css/site.css",
        "js_aff": root + "js/affiliate.js", "js_dir": root + "js/directory.js",
        "root": root,
        "demos": rel(cur, DEMOS_OV[lang]),
    })
    return d


def lang_switch_hrefs(lang: str, page: str, depth: int = 0) -> dict:
    """Relative EN / DE / PT hrefs from the current page to the same page in every language."""
    cur = CANONICAL[(lang, page)]
    return {c: ("#" if c == lang else rel(cur, CANONICAL[(c, page)])) for c, _ in LANGS}


def lang_href(lang: str, page: str, depth: int = 0) -> str:
    """URL of the same page in the other (German/English) language; kept for compatibility."""
    other = "de" if lang == "en" else "en"
    return rel(CANONICAL[(lang, page)], CANONICAL[(other, page)])


GUIDE_URL = "https://desireagencyai.gumroad.com/l/blhhwg"
JOURNAL_URL = "https://desireagencyai.gumroad.com/l/htrxgl"
X_URL = "https://x.com/desire__agency"
DEVTO_URL = "https://dev.to/desire_agency"
IH_URL = "https://www.indiehackers.com/desireagency"
GUIDE_EARLY_URL = GUIDE_URL + "/EARLYBIRD"

# The public site no longer publishes the cash ledger (revenue, sales, paper P&L).
# data/ledger.json and /workspace/website/tools/update_ledger.py are internal only.
# Do not wire those figures back into any generated page.

LOGO_SVG = (
    '<svg class="brand-mark" viewBox="0 0 120 120" aria-hidden="true" focusable="false">'
    '<defs><linearGradient id="ng" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5ee6"/><stop offset=".5" stop-color="#b45cff"/><stop offset="1" stop-color="#3fe6f2"/></linearGradient></defs><rect width="120" height="120" rx="28" fill="#07071a"/><g transform="translate(11.4 12.2) scale(.8)"><path d="M22 16H58C83 16 100 35 100 60C100 85 83 104 58 104H22ZM40 34V86H57C71 86 81 75 81 60C81 45 71 34 57 34ZM22 16L40 34M22 104L40 86" fill="none" stroke="url(#ng)" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/></g>'
    '</svg>'
)

ICON = {
    "x": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231 5.45-6.231Zm-1.161 17.52h1.833L7.084 4.126H5.117L17.083 19.77Z"/></svg>',
    "devto": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7.42 10.05c-.18-.16-.46-.23-.84-.23H6v4.36h.58c.37 0 .66-.08.84-.23.2-.16.29-.4.29-.73v-2.44c0-.33-.1-.57-.29-.73ZM0 4.94v14.12h24V4.94H0Zm8.56 8.6c0 .67-.2 1.18-.62 1.53-.4.36-.98.53-1.72.53H4.71V8.4h1.56c.72 0 1.28.18 1.68.54.4.35.61.86.61 1.52v3.08Zm3.86-3.88h-1.78v1.27h1.09v1.27h-1.09v1.27h1.78v1.27H10.3c-.4 0-.74-.32-.75-.73V9.14c0-.4.32-.74.73-.75h2.14v1.27Zm3.48 4.94c-.58 1.35-1.61 1.08-2.07 0l-1.68-6.2h1.43l1.3 4.89 1.3-4.89h1.43l-1.71 6.2Z"/></svg>',
    "ih": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="1" width="22" height="22" rx="5" fill="currentColor"/><path d="M7 7h2.2v10H7zM11.6 7h2.2v3.9h2.4V7h2.2v10h-2.2v-4h-2.4v4h-2.2z" fill="var(--surface)"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19.5V5a2 2 0 0 1 2-2h14v16H6.5A2.5 2.5 0 0 0 4 21.5v-2Z"/><path d="M8 7h8M8 11h6"/></svg>',
    "sheet": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18"/></svg>',
    "flow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="6" height="6" rx="1.5"/><rect x="15" y="15" width="6" height="6" rx="1.5"/><rect x="15" y="3" width="6" height="6" rx="1.5"/><path d="M9 6h6M18 9v6"/></svg>',
}

FOOTER_TEXT = {
    "en": {
        "about": "Desire Agency in Lisbon. Fast, mobile-first websites for small businesses, in Portuguese, English and German. Payment after you approve the site. Access and files are handed over once payment is received.",
        "site": "Site", "products": "Products", "follow": "Follow",
        "guide": "Agent Team Guide", "journal": "Free trading journal", "templates": "Free n8n templates",
        "newsletter": "Newsletter",
    },
    "de": {
        "about": "Desire Agency in Lissabon. Schnelle, mobilfreundliche Websites für kleine Betriebe, auf Portugiesisch, Englisch und Deutsch. Zahlung erst nach Fertigstellung.",
        "site": "Seite", "products": "Produkte", "follow": "Folgen",
        "guide": "Agent-Team-Guide (EN)", "journal": "Kostenloses Trading-Journal", "templates": "Kostenlose n8n-Vorlagen",
        "newsletter": "Newsletter",
    },
    "pt": {
        "about": "Desire Agency em Lisboa. Sites rápidos, pensados para o telemóvel, para pequenos negócios, em português, inglês e alemão. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento.",
        "site": "Site", "products": "Produtos", "follow": "Seguir",
        "guide": "Agent Team Guide (EN)", "journal": "Trading journal gratuito (EN)", "templates": "Templates n8n gratuitos (EN)",
        "newsletter": "Newsletter",
    },
}


def split_h1(doc: str) -> str:
    """Pre-split h1 words into spans at build time (no DOM mutation -> no layout shift)."""
    import re as _re
    def fix(m):
        attrs, inner = m.group(1), m.group(2)
        parts = _re.split(r"(<[^>]+>[^<]*</[^>]+>)", inner)
        out, i = [], 0
        for part in parts:
            if part.startswith("<"):
                out.append(part.replace("<span ", f'<span style="--gd:{i * 45 + 120}ms" ', 1) if part.startswith("<span ") else part)
                i += 2
                continue
            for tok in _re.split(r"(\s+)", part):
                if not tok:
                    continue
                if tok.isspace():
                    out.append(tok)
                else:
                    out.append(f'<span class="w" style="--i:{i}">{tok}</span>')
                    i += 1
        if 'class="' in attrs:
            attrs = attrs.replace('class="', 'class="wsplit ', 1)
        else:
            attrs += ' class="wsplit"'
        return f"<h1{attrs}>{''.join(out)}</h1>"
    return _re.sub(r"<h1([^>]*)>(.*?)</h1>", fix, doc, count=1, flags=_re.S)


# Google Search Console ownership verification (meta tag on the home page + HTML file in the root).
GSC_TOKEN = "7efVrNpaPgdMJ_xsJqjmeh-chbtEHijNOpQQIeTPqA0"
GSC_FILE = "google20671475e05eab02.html"


def shell(lang: str, page: str, depth: int, title: str, description: str, body: str, extra_js: str = "", extra_head: str = "") -> str:
    paths = page_paths(lang, depth, page)
    root = paths["root"]
    nav = []
    for key, label in NAV[lang]:
        if key in ("legal", "n8n", "templates", "directory"):
            continue  # legal + n8n/templates/directory live in the footer (pages stay indexed)
        href = paths[key]
        cur = ' aria-current="page"' if key == page else ""
        if key == "websites":
            if page == "home":
                nav.append(f'<a class="nav-hot" href="{href}"{cur}>{esc(label)}</a>')
            else:
                frm = T3(lang, "from €390", "ab 390 €", "desde 390 €")
                nav.append(f'<a class="nav-hot" href="{href}"{cur}>{esc(label)} <small>{frm}</small></a>')
            nav.append(f'<a href="{paths["demos"]}">{esc(SHOWCASE[lang]["nav"])}</a>')
            if lang == "en":
                nav.append('<a href="/en/">International</a>')
            continue
        nav.append(f'<a href="{href}"{cur}>{esc(label)}</a>')
    wrap = "wrap-narrow" if page in ("n8n", "legal", "templates") else "wrap"
    dir_js = f'\n<script src="{paths["js_dir"]}" defer></script>' if page == "directory" else ""
    progress = '\n  <div class="progress" aria-hidden="true"></div>' if page in ("n8n", "templates", "legal") else ""
    canon = site_url(CANONICAL[(lang, page)])
    alt = "".join(
        f'  <link rel="alternate" hreflang="{hl}" href="{site_url(CANONICAL[(c, page)])}">\n' for c, hl in LANGS
    ) + f'  <link rel="alternate" hreflang="x-default" href="{site_url(CANONICAL[("en", page)])}">\n'
    og_img = site_url("/img/og.png") if (ROOT / "img" / "og.png").exists() else site_url("/og.png")
    # Binary assets are added separately; only reference them once they exist in the repo.
    og_tags = tw_img = png_icons = ""
    if (ROOT / "img" / "og.png").exists() or (ROOT / "og.png").exists():
        og_tags = (f'  <meta property="og:image" content="{og_img}">\n'
                   '  <meta property="og:image:width" content="1200">\n'
                   '  <meta property="og:image:height" content="630">\n')
        tw_img = f'  <meta name="twitter:image" content="{og_img}">\n'
    if (ROOT / "favicon-32.png").exists():
        png_icons += f'  <link rel="icon" href="{root}favicon-32.png" sizes="32x32" type="image/png">\n'
    if (ROOT / "apple-touch-icon.png").exists():
        png_icons += f'  <link rel="apple-touch-icon" href="{root}apple-touch-icon.png">\n'
    f = FOOTER_TEXT[lang]
    foot_note = f"<p>{esc(FOOT[lang])}</p>\n        " if page in ("n8n", "templates", "directory") else ""
    sub_label = SUBSCRIBE_LABEL[lang]
    cur_attr = ' aria-current="true"'
    sw = lang_switch_hrefs(lang, page, depth)
    LANG_NAME = {"en": "English", "de": "Deutsch", "pt": "Português"}
    foot_langs = "".join(
        f'\n            <li><a href="{rel(CANONICAL[(lang, page)], CANONICAL[(c, page)])}" hreflang="{hl}" lang="{hl}">{LANG_NAME[c]}</a></li>'
        for c, hl in LANGS if c != lang)
    lang_links = "".join(
        f'\n          <a href="{sw[c]}"{cur_attr if c == lang else ""} hreflang="{hl}" lang="{hl}" title="{LANG_NAME[c]}">{c.upper()}</a>'
        for c, hl in (("en", "en"), ("de", "de"), ("pt", "pt-PT")))
    gsc = ('\n  <meta name="google-site-verification" content="' + GSC_TOKEN + '" />') if (page == "home" and lang == "en") else ""
    return f"""<!DOCTYPE html>
<html lang="{"pt-PT" if lang == "pt" else lang}" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">{gsc}
  <meta name="description" content="{esc(description)}">
  <title>{esc(title)}</title>
  <link rel="canonical" href="{canon}">
{alt}  <meta name="theme-color" content="#06060c">
  <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
  <link rel="manifest" href="{root}site.webmanifest">
{png_icons}  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Desire Agency">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{canon}">
{og_tags}  <meta property="og:locale" content="{T3(lang, "en_US", "de_DE", "pt_PT")}">
  <meta name="twitter:card" content="{"summary_large_image" if og_tags else "summary"}">
  <meta name="twitter:site" content="@desire__agency">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
{tw_img}  <script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
  <link rel="stylesheet" href="{root}fonts/inter.css" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="{root}fonts/inter.css"></noscript>
  <link rel="stylesheet" href="{paths['css']}">
{extra_head}</head>
<body>
  <a class="skip" href="#content">{T3(lang, "Skip to content", "Zum Inhalt", "Saltar para o conteúdo")}</a>
  <header class="site-header">
    <div class="header-inner wrap">
      <a class="brand" href="{paths['home']}">
        {LOGO_SVG}
        <span class="brand-text">
          <span class="brand-name">Desire<span class="wm-2"> Agency</span></span>
          <span class="brand-tag">{T3(lang, "Websites for small businesses, from Lisbon", "Websites für kleine Betriebe, aus Lissabon", "Sites para pequenos negócios em Lisboa")}</span>
        </span>
      </a>
      <nav aria-label="{T3(lang, "Main", "Hauptnavigation", "Navegação principal")}">
        {''.join(nav)}
        <a class="btn btn-primary btn-sm nav-cta" href="{paths['websites']}#contacto">{T3(lang, "Get a written quote", "Angebot anfragen", "Pedir orçamento")}</a>
        <span class="lang lang-3" aria-label="{T3(lang, "Language", "Sprache", "Idioma")}">{lang_links}
        </span>
      </nav>
      <button type="button" class="theme-toggle" aria-label="{T3(lang, "Toggle theme", "Design wechseln", "Mudar tema")}">{THEME_ICONS}</button>
    </div>
  </header>{progress}
  <main id="content">
    <div class="{wrap}">
{body}
    </div>
  </main>
  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-brand">
          <a class="brand" href="{paths['home']}">{LOGO_SVG}<span class="brand-text"><span class="brand-name">Desire<span class="wm-2"> Agency</span></span></span></a>
          <p>{esc(f["about"])}</p>
          <div class="socials">
            <a href="{X_URL}" rel="me noopener" aria-label="X (@desire__agency)">{ICON["x"]}</a>
            <a href="{DEVTO_URL}" rel="me noopener" aria-label="dev.to">{ICON["devto"]}</a>
            <a href="{IH_URL}" rel="me noopener" aria-label="Indie Hackers">{ICON["ih"]}</a>
            <a href="{esc(SUBSCRIBE_URL)}" rel="noopener" aria-label="{esc(f["newsletter"])}">{ICON["mail"]}</a>
          </div>
        </div>
        <div class="footer-col">
          <h3>{esc(f["site"])}</h3>
          <ul>
            <li><a href="{paths['home']}">{esc(NAV[lang][0][1])}</a></li>
            <li><a href="{paths['websites']}">{esc(NAV[lang][1][1])}</a></li>
            <li><a href="{paths['demos']}">{esc(SHOWCASE[lang]['nav'])}</a></li>
            <li><a href="{paths['n8n']}">{esc(NAV[lang][2][1])}</a></li>
            <li><a href="{paths['templates']}">{esc(NAV[lang][3][1])}</a></li>
            <li><a href="{paths['directory']}">{esc(NAV[lang][4][1])}</a></li>
            <li><a href="{paths['legal']}">{T3(lang, "Legal notice / Impressum", "Impressum / Kontakt", "Aviso legal / Impressum")}</a></li>{foot_langs}
            {"".join(f'<li><a href="{p}" lang="en">{t}</a></li>' for p, t in [("/en/", "International websites (EN)"), ("/en/uk/", "UK businesses (EN)"), ("/en/ireland/", "Ireland (EN)"), ("/en/restaurants-cafes/", "Restaurants & cafés worldwide (EN)"), ("/en/tradesmen/", "Tradespeople worldwide (EN)"), ("/en/salons/", "Salons worldwide (EN)")])}
            <li><a href="{root}{"pt/privacidade/" if lang == "pt" else "privacy/"}">{T3(lang, "Privacy policy", "Datenschutz", "Política de privacidade")}</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>{T3(lang, "Guides", "Ratgeber", "Guias")}</h3>
          <ul>{footer_guides(root, page)}
          </ul>{verticals.footer_industry(lang, root)}
        </div>
        <div class="footer-col">
          <h3>{esc(f["follow"])}</h3>
          <ul>
            <li><a href="{esc(SUBSCRIBE_URL)}" rel="noopener">{esc(f["newsletter"])}</a></li>
            <li><a href="{X_URL}" rel="me noopener">X · @desire__agency</a></li>
            <li><a href="{DEVTO_URL}" rel="me noopener">dev.to</a></li>
            <li><a href="{IH_URL}" rel="me noopener">Indie Hackers</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        {foot_note}<p>© 2026 Desire Agency · Lisboa · {T3(lang, "No cookies, no tracking.", "Keine Cookies, kein Tracking.", "Sem cookies, sem rastreio.")}</p>
      </div>
    </div>
  </footer>
  <script src="{paths['config']}"></script>
  <script src="{paths['js_aff']}"></script>{dir_js}
  <script src="{root}js/site.js" defer></script>{extra_js}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

HOME = {
    "en": {
        "title": "Websites for small businesses in Lisbon — Desire Agency",
        "description": "Fast, mobile-first websites for small businesses, built in Lisbon. Packages Vitrine, Atelier and Maison in Portuguese, English or German. Written quote first, payment after you approve the site, no deposit.",
        "eyebrow": "From Lisbon · PT, EN, DE",
        "h1_a": "Fast, honest websites for small businesses",
        "h1_b": "in Lisbon.",
        "lede": "A clean site that works on the phone, brings enquiries and belongs to you. Written quote first. Payment after you approve the site. Access and files are handed over once payment is received. No deposit.",
        "cta_news": "Get the build log",
        "cta_web": "Get a written quote",
        "cta_secondary": "See packages and demos",
        "cta_guide": "Guide: $9 early bird",
        "guide_note": "Early bird $9 instead of $19 for the first 50 (code EARLYBIRD).",
        "web_line": "We build fast, mobile-first websites for small businesses. Final prices, written quote first.",
        "link_tpl": "Free n8n templates",
        "link_journal": "Free trading journal",
        "link_n8n": "Why we recommend n8n",
        "hero_note": "Free written quote in 24 hours · Payment after you approve the site, no deposit",
        "offer_title": "At a glance",
        "offer_meta": "Lisbon",
        "offer_benefits": [
            "Ready in 5–7 working days after a complete briefing",
            "PT · EN · DE",
            "Payment after you approve the site.",
            "Free written quote within 24 hours",
        ],
        "offer_cta": "Free written quote",
        "bip_kicker": "The studio",
        "bip_title": "What we work with",
        "bip_text": "A small AI agent team in Lisbon, demo sites you can click through, and free starting points for your own automation.",
        "stats": [
            ("11", "AI agents", "10 specialist bots and one chief of staff, coordinated by one person."),
            ("6", "Demo sites", "Fictional example businesses, clearly labelled as demos."),
            ("3", "Free n8n templates", "Importable workflow.json files with placeholder credentials."),
            (str(N_TOOLS), "Tools sourced", f"Automation and AI-agent tools, prices from official pages ({PRUEF_EN})."),
        ],
        "shipped_title": "Shipped recently",
        "shipped": [
            ("20 Nov", "Three free n8n templates and the newsletter sign-up."),
            ("21 Nov", "The Agent Team Guide on Gumroad and newsletter issue #1."),
            ("21 Nov", "A free trading journal and risk sheet."),
            ("21 Nov", "Profiles on dev.to and Indie Hackers."),
        ],
        "rules_title": "How we work with you",
        "rules": [
            "Written quote first, payment after you approve the site.",
            "Sites in Portuguese, English or German, from Lisbon.",
            "Affiliate links, if any, are labelled #ad / Anzeige.",
            "This site sets no cookies and runs no tracking.",
        ],
        "prod_kicker": "Products",
        "prod_title": "Start here",
        "prod_text": "One paid guide, two free resources. All of them come out of what we actually run.",
        "products": [
            {
                "icon": "book", "pill": "Guide", "featured": True,
                "title": "How I Built a Self-Improving AI Agent Team",
                "text": "A field report: how one person works with ten AI agents, what each one does, and how the day-to-day workflow is set up.",
                "price": "$19", "price_sub": "$9 early bird for the first 50, code <code>EARLYBIRD</code>",
                "cta": "Get the guide", "url": GUIDE_EARLY_URL,
            },
            {
                "icon": "sheet", "pill": "Free", "featured": False,
                "title": "Trading Journal + Risk Sheet",
                "text": "Log every closed trade and check whether you follow your own rules. Sizes positions from your stop and risk per trade. Excel and Google Sheets.",
                "price": "$0", "price_sub": "Free download on Gumroad",
                "cta": "Get the journal", "url": JOURNAL_URL,
            },
            {
                "icon": "flow", "pill": "Free", "featured": False,
                "title": "Three n8n templates",
                "text": "A daily RSS digest, a form that writes to Google Sheets, and an uptime check that retries once after 60 seconds before alerting.",
                "price": "$0", "price_sub": "workflow.json, placeholder credentials",
                "cta": "Open the templates", "url": "@templates",
            },
        ],
        "n8n_kicker": "Tools we use",
        "n8n_title": "Why we recommend n8n",
        "n8n_text": "And when Make is still a fair fit. An honest, sourced guide to automation and agent workflows. Sources checked on 18 November 2026.",
        "cta1": "Read the recommendation",
        "cta2": f"Browse {N_TOOLS} tools",
        "cta_n8n": "See n8n",
        "facts_title": "What the official pages said on 18 November 2026",
        "facts": [
            ("Cloud pricing", "n8n Starter is €20/month, Pro €50/month, Business €667/month — each billed annually on the official pricing page. Monthly prices were not stated as figures."),
            ("Self-hosting and data", "The Community Edition for self-hosting is free on GitHub. For hosted cloud plans, n8n names Frankfurt (EU) as the storage location. 14-day trial, without a credit card according to the pricing page."),
            ("When Make may fit better", "Make’s free plan includes 1,000 credits per month. Paid-plan prices were not reliably readable, so they are not listed here. Whether the same workflow is cheaper on Make or n8n depends on the concrete flow — that is not proven in general."),
        ],
        "dir_title": "Tool directory",
        "dir_text": f"A sourced directory of {N_TOOLS} automation and AI-agent tools. Prices come only from official public pages dated {PRUEF_EN}. Where a figure was not readable, it is marked unknown. n8n is listed first on purpose.",
        "dir_cta": "Open the directory",
        "rev": "A sourced look at the automation tools we use, with prices taken from official pages.",
        "news_title": "The build log",
        "news_text": "A short, free newsletter from Desire Agency about the websites, templates and tools we are building in Lisbon.",
        "news_cta": "Get the build log",
        "follow_text": "Or follow along:",
    },
    "de": {
        "title": "Websites für kleine Betriebe in Lissabon — Desire Agency",
        "description": "Schnelle, mobilfreundliche Websites für kleine Betriebe, gebaut in Lissabon. Pakete Vitrine, Atelier und Maison auf Portugiesisch, Englisch oder Deutsch. Zuerst ein schriftliches Angebot, Zahlung erst nach Fertigstellung, keine Anzahlung.",
        "eyebrow": "Aus Lissabon · PT, EN, DE",
        "h1_a": "Schnelle, ehrliche Websites für kleine Betriebe",
        "h1_b": "aus Lissabon.",
        "lede": "Eine klare Seite, die auf dem Handy funktioniert, Anfragen bringt und dir gehört. Zuerst ein schriftliches Angebot. Zahlung erst nach Fertigstellung — keine Anzahlung.",
        "cta_news": "Build-Log abonnieren",
        "cta_web": "Schriftliches Angebot anfragen",
        "cta_secondary": "Pakete und Demos",
        "cta_guide": "Guide: 9 $ Early Bird",
        "guide_note": "Early Bird 9 $ statt 19 $ für die ersten 50 (Code EARLYBIRD). Guide auf Englisch.",
        "web_line": "Wir bauen schnelle, mobilfreundliche Websites für kleine Betriebe. Endpreise, erst ein schriftliches Angebot.",
        "link_tpl": "Kostenlose n8n-Vorlagen",
        "link_journal": "Kostenloses Trading-Journal",
        "link_n8n": "Warum wir n8n empfehlen",
        "hero_note": "Kostenloses schriftliches Angebot in 24 Stunden · Zahlung erst nach Fertigstellung, keine Anzahlung",
        "offer_title": "Auf einen Blick",
        "offer_meta": "Lissabon",
        "offer_benefits": [
            "Fertig in 5–7 Werktagen nach vollständigem Briefing",
            "PT · EN · DE",
            "Zahlung erst nach Fertigstellung",
            "Kostenloses schriftliches Angebot in 24 Stunden",
        ],
        "offer_cta": "Kostenloses schriftliches Angebot",
        "bip_kicker": "Das Studio",
        "bip_title": "Womit wir arbeiten",
        "bip_text": "Ein kleines KI-Agenten-Team in Lissabon, Demo-Seiten zum Durchklicken und kostenlose Einstiege für deine eigene Automatisierung.",
        "stats": [
            ("11", "KI-Agenten", "10 spezialisierte Bots und ein Chief of Staff, koordiniert von einer Person."),
            ("6", "Demo-Seiten", "Fiktive Beispielbetriebe, klar als Demos gekennzeichnet."),
            ("3", "Kostenlose n8n-Vorlagen", "Importierbare workflow.json-Dateien mit Platzhaltern für Zugangsdaten."),
            (str(N_TOOLS), "Tools mit Quellen", f"Automatisierungs- und KI-Agenten-Tools, Preise von offiziellen Seiten ({PRUEF})."),
        ],
        "shipped_title": "Zuletzt veröffentlicht",
        "shipped": [
            ("20.11.", "Drei kostenlose n8n-Vorlagen und die Newsletter-Anmeldung."),
            ("21.11.", "Der Agent-Team-Guide auf Gumroad und Newsletter-Ausgabe #1."),
            ("21.11.", "Ein kostenloses Trading-Journal mit Risiko-Rechner."),
            ("21.11.", "Profile auf dev.to und Indie Hackers."),
        ],
        "rules_title": "So arbeiten wir mit dir",
        "rules": [
            "Zuerst ein schriftliches Angebot, Zahlung erst nach Fertigstellung.",
            "Websites auf Portugiesisch, Englisch oder Deutsch, aus Lissabon.",
            "Affiliate-Links, falls es welche gibt, sind als #ad / Anzeige markiert.",
            "Diese Seite setzt keine Cookies und hat kein Tracking.",
        ],
        "prod_kicker": "Produkte",
        "prod_title": "Hier anfangen",
        "prod_text": "Ein bezahlter Guide, zwei kostenlose Ressourcen. Alles stammt aus dem, was wir selbst betreiben.",
        "products": [
            {
                "icon": "book", "pill": "Guide · EN", "featured": True,
                "title": "How I Built a Self-Improving AI Agent Team",
                "text": "Ein Praxisbericht: wie eine Person mit zehn KI-Agenten arbeitet, was jeder davon macht und wie der Arbeitsalltag aufgebaut ist. Auf Englisch.",
                "price": "19 $", "price_sub": "9 $ Early Bird für die ersten 50, Code <code>EARLYBIRD</code>",
                "cta": "Zum Guide", "url": GUIDE_EARLY_URL,
            },
            {
                "icon": "sheet", "pill": "Kostenlos", "featured": False,
                "title": "Trading-Journal + Risiko-Sheet",
                "text": "Jeden geschlossenen Trade festhalten und prüfen, ob du deine eigenen Regeln einhältst. Berechnet die Positionsgröße aus Stop und Risiko. Für Excel und Google Sheets.",
                "price": "0 $", "price_sub": "Kostenlos auf Gumroad",
                "cta": "Zum Journal", "url": JOURNAL_URL,
            },
            {
                "icon": "flow", "pill": "Kostenlos", "featured": False,
                "title": "Drei n8n-Vorlagen",
                "text": "Ein täglicher RSS-Digest, ein Formular in Google Sheets und eine Erreichbarkeitsprüfung, die nach 60 Sekunden einmal erneut prüft, bevor sie alarmiert. Seite auf Englisch.",
                "price": "0 $", "price_sub": "workflow.json, nur Platzhalter",
                "cta": "Zu den Vorlagen", "url": "@templates",
            },
        ],
        "n8n_kicker": "Tools, die wir nutzen",
        "n8n_title": "Warum wir n8n empfehlen",
        "n8n_text": "Und wann Make trotzdem passt. Ein ehrlicher, quellenbelegter Text zu Automatisierung und Agenten-Workflows. Quellenstand: 18.11.2026.",
        "cta1": "Empfehlung lesen",
        "cta2": f"{N_TOOLS} Tools ansehen",
        "cta_n8n": "n8n ansehen",
        "facts_title": "Was die offiziellen Seiten am 18.11.2026 sagten",
        "facts": [
            ("Cloud-Preise", "n8n Starter kostet 20 €/Monat, Pro 50 €/Monat, Business 667 €/Monat — jeweils laut offizieller Preisseite bei jährlicher Abrechnung. Monatliche Preise standen dort nicht als Zahl."),
            ("Selbst hosten und Datenort", "Die Community Edition zum Selbst-Hosten ist kostenlos auf GitHub. Für die gehosteten Cloud-Pläne nennt n8n Frankfurt (EU) als Speicherort. 14 Tage testen, laut Preisseite ohne Kreditkarte."),
            ("Wo Make besser passen kann", "Im Free-Plan nennt Make 1.000 Credits pro Monat. Preise der Bezahlpläne waren nicht zuverlässig ablesbar und stehen deshalb hier nicht. Ob derselbe Ablauf bei Make oder n8n günstiger ist, hängt vom konkreten Workflow ab — das ist nicht pauschal belegt."),
        ],
        "dir_title": "Tool-Verzeichnis",
        "dir_text": f"Ein quellenbelegtes Verzeichnis mit {N_TOOLS} Automatisierungs- und KI-Agenten-Tools. Preise nur aus öffentlichen offiziellen Seiten vom {PRUEF}. Wo ein Betrag nicht ablesbar war, steht unbekannt. n8n steht absichtlich zuerst.",
        "dir_cta": "Zum Verzeichnis",
        "rev": "Ein quellenbelegter Blick auf die Automatisierungs-Tools, die wir nutzen, mit Preisen von offiziellen Seiten.",
        "news_title": "Das Build-Log",
        "news_text": "Ein kurzer, kostenloser Newsletter von Desire Agency über die Websites, Vorlagen und Tools, die wir in Lissabon bauen.",
        "news_cta": "Build-Log abonnieren",
        "follow_text": "Oder folge uns:",
    },
}


THEME_ICONS = (
    '<svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>'
    '<svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
)

TEAM = {
    "en": {
        "kicker": "The team", "title": "Who does what",
        "text": "One human owner, one chief of staff, and ten specialist agents. Hover or tap an agent to see its job.",
        "trade": "Research & markets", "growth": "Growth & products", "lead_grp": "Coordination", "human_grp": "Owner",
        "hint": "Lines show who reports to the chief of staff.",
        "human": ("Desire", "Human owner", "Sets the goals and approves anything involving real money, purchases or deals."),
        "lead": ("Jojo", "Chief of staff", "Plans the day, hands out work, checks results and writes the morning and evening reports."),
        "trade_agents": [
            ("Chef", "Desk manager", "Runs the internal market-research desks and proposes rule changes."),
            ("Scout", "Candidate scout", "Looks for new candidates for the research desks."),
            ("News", "News watch", "Tracks news that could matter for the desks."),
            ("Charts", "Chart reader", "Reads price charts and market structure."),
            ("Skeptiker", "The skeptic", "Argues against ideas before they ship and looks for the weak spot."),
        ],
        "growth_agents": [
            ("Publisher", "Content & community", "Drafts posts and replies for X, Reddit and the newsletter."),
            ("Produkte", "Products", "Builds and maintains the Gumroad products and templates."),
            ("Analyst", "Social analyst", "Reads post performance and niche data, and suggests ideas. Posts nothing itself."),
            ("Radar", "Trends", "Scans for broad trends and new ideas."),
            ("Toolbox", "Tools", "Finds and tests new tools, and drops the ones that don’t help."),
        ],
    },
    "de": {
        "kicker": "Das Team", "title": "Wer macht was",
        "text": "Ein menschlicher Owner, ein Chief of Staff und zehn spezialisierte Agenten. Fahr über einen Agenten oder tippe ihn an, um seine Aufgabe zu sehen.",
        "trade": "Recherche & Märkte", "growth": "Wachstum & Produkte", "lead_grp": "Koordination", "human_grp": "Owner",
        "hint": "Die Linien zeigen, wer an den Chief of Staff berichtet.",
        "human": ("Desire", "Owner (Mensch)", "Setzt die Ziele und gibt alles frei, was echtes Geld, Käufe oder Deals betrifft."),
        "lead": ("Jojo", "Chief of Staff", "Plant den Tag, verteilt Aufgaben, prüft Ergebnisse und schreibt den Morgen- und Abendbericht."),
        "trade_agents": [
            ("Chef", "Desk-Manager", "Führt die internen Markt-Recherche-Desks und schlägt Regeländerungen vor."),
            ("Scout", "Kandidaten-Scout", "Sucht neue Kandidaten für die Recherche-Desks."),
            ("News", "Nachrichten", "Verfolgt Nachrichten, die für die Desks wichtig sein könnten."),
            ("Charts", "Chart-Leser", "Liest Kurscharts und Marktstruktur."),
            ("Skeptiker", "Der Skeptiker", "Hält dagegen, bevor etwas live geht, und sucht die Schwachstelle."),
        ],
        "growth_agents": [
            ("Publisher", "Content & Community", "Entwirft Posts und Antworten für X, Reddit und den Newsletter."),
            ("Produkte", "Gumroad & Vorlagen", "Baut und pflegt die Gumroad-Produkte und Vorlagen."),
            ("Analyst", "Social-Analyst", "Wertet Post-Performance und Nischendaten aus und liefert Ideen. Postet selbst nichts."),
            ("Radar", "Trends", "Sucht breite Trends und neue Ideen."),
            ("Toolbox", "Werkzeuge", "Findet und testet neue Tools und verwirft die, die nicht helfen."),
        ],
    },
}

FAQ = {
    "en": {
        "kicker": "FAQ", "title": "Questions",
        "items": [
            ("How does payment work?", "You get a written quote by email first. Payment after you approve the site. Access and files are handed over once payment is received. No deposit."),
            ("Which languages do you work in?", "Portuguese, English and German. The studio is based in Lisbon."),
            ("Can I see examples?", "Yes. The demo sites are fictional example businesses and are clearly labelled as demos. This website itself is a live example of the same approach."),
            ("Are the n8n templates really free?", "Yes. You download the workflow.json, import it into your own n8n and add your own credentials. The files only contain placeholders."),
            ("Does this site track me?", "No. There are no cookies, analytics or third-party requests. The theme toggle saves your choice in your own browser only."),
        ],
    },
    "de": {
        "kicker": "FAQ", "title": "Häufige Fragen",
        "items": [
            ("Wie funktioniert die Zahlung?", "Du bekommst zuerst ein schriftliches Angebot per E-Mail. Du zahlst erst nach Fertigstellung, ohne Anzahlung."),
            ("In welchen Sprachen arbeitet ihr?", "Auf Portugiesisch, Englisch und Deutsch. Das Studio sitzt in Lissabon."),
            ("Kann ich Beispiele sehen?", "Ja. Die Demo-Seiten sind fiktive Beispielbetriebe und klar als Demos gekennzeichnet. Diese Website selbst ist ein live laufendes Beispiel für denselben Ansatz."),
            ("Sind die n8n-Vorlagen wirklich kostenlos?", "Ja. Du lädst die workflow.json herunter, importierst sie in dein eigenes n8n und trägst deine eigenen Zugangsdaten ein. Die Dateien enthalten nur Platzhalter."),
            ("Trackt mich diese Seite?", "Nein. Es gibt keine Cookies, keine Analytics und keine Anfragen an Dritte. Der Design-Schalter speichert deine Wahl nur in deinem eigenen Browser."),
        ],
    },
}


def _agent_btn(name, role, desc, group, cls="", aid=None):
    return (
        f'<button type="button" class="agent {cls}" aria-pressed="false" data-id="{esc(aid or name)}" '
        f'data-name="{esc(name)} · {esc(role)}" data-role="{esc(desc)}" data-group="{esc(group)}">'
        f'<span class="av" aria-hidden="true">{esc(name[:2])}</span><span>{esc(name)}<small>{esc(role)}</small></span></button>'
    )


def team_section(lang: str) -> str:
    t = TEAM[lang]
    trade = "".join(_agent_btn(n, r, d, t["trade"], "grp-trade") for n, r, d in t["trade_agents"])
    growth = "".join(_agent_btn(n, r, d, t["growth"]) for n, r, d in t["growth_agents"])
    hn, hr, hd = t["human"]
    ln, lr, ld = t["lead"]
    return f"""
      <section class="section" id="team">
        <div class="section-head">
          <div>
            <p class="kicker">{esc(t["kicker"])}</p>
            <h2>{esc(t["title"])}</h2>
            <p>{esc(t["text"])}</p>
          </div>
        </div>
        <div class="team">
          <svg class="team-lines" aria-hidden="true"></svg>
          <div class="team-col"><h3>{esc(t["trade"])}</h3>{trade}</div>
          <div class="team-center">
            {_agent_btn(hn, hr, hd, t["human_grp"], "is-lead is-human", "desire")}
            {_agent_btn(ln, lr, ld, t["lead_grp"], "is-lead")}
            <div class="team-detail" aria-live="polite"><div class="grp">{esc(t["lead_grp"])}</div><div class="who">{esc(ln)} · {esc(lr)}</div><p>{esc(ld)}</p></div>
            <p class="team-hint">{esc(t["hint"])}</p>
          </div>
          <div class="team-col"><h3>{esc(t["growth"])}</h3>{growth}</div>
        </div>
      </section>
"""


def faq_section(lang: str) -> str:
    t = FAQ[lang]
    items = "".join(
        f'<details><summary>{esc(q)}</summary><div class="faq-a"><p>{esc(a)}</p></div></details>'
        for q, a in t["items"]
    )
    return f"""
      <section class="section" id="faq">
        <div class="section-head"><div><p class="kicker">{esc(t["kicker"])}</p><h2>{esc(t["title"])}</h2></div></div>
        <div class="faq">{items}</div>
      </section>
"""


PROCESS = {
    "en": {"kicker": "How we work", "title": "From brief to launch",
           "text": "Clear steps, a written quote first, and payment after you approve the site.",
           "steps": [
               ("01", "Brief", "You send texts, photos and your logo. We reply with a written quote by email."),
               ("02", "Build", "We design a fast, mobile-first site in Portuguese, English or German."),
               ("03", "Review", "You go through the revision rounds included in the package."),
               ("04", "Launch", "The site goes live. Payment after you approve the site. Access and files are handed over once payment is received. No deposit."),
           ]},
    "de": {"kicker": "So arbeiten wir", "title": "Vom Briefing zur fertigen Seite",
           "text": "Klare Schritte, zuerst ein schriftliches Angebot, Zahlung erst nach Fertigstellung.",
           "steps": [
               ("01", "Briefing", "Du schickst Texte, Fotos und dein Logo. Du bekommst ein schriftliches Angebot per E-Mail."),
               ("02", "Umsetzung", "Wir gestalten eine schnelle, mobilfreundliche Seite auf Portugiesisch, Englisch oder Deutsch."),
               ("03", "Korrektur", "Du gehst die Korrekturrunden durch, die im Paket enthalten sind."),
               ("04", "Launch", "Die Seite geht live. Du zahlst erst nach Fertigstellung, ohne Anzahlung."),
           ]},
}

STACK = {
    "en": {"kicker": "Built with", "title": "A small, lean stack", "text": "Static files, no trackers, no build server. These are the tools the system actually runs on."},
    "de": {"kicker": "Gebaut mit", "title": "Ein kleiner, solider Stack", "text": "Statische Dateien, keine Tracker, kein Build-Server. Das sind die Werkzeuge, auf denen das System wirklich läuft."},
    "items": [
        ("Python", "build.py, desks, reports", '<path d="M12 3c-4 0-4 1.7-4 1.7V7h4v1H6.3S3 7.6 3 12s2.9 4.2 2.9 4.2H8v-2.1s-.1-2.9 2.8-2.9h3.8s2.7 0 2.7-2.6V4.9S17.7 3 12 3Zm-2 1.4a.8.8 0 1 1 0 1.6.8.8 0 0 1 0-1.6Z"/><path d="M12 21c4 0 4-1.7 4-1.7V17h-4v-1h5.7s3.3.4 3.3-4-2.9-4.2-2.9-4.2H16v2.1s.1 2.9-2.8 2.9H9.4s-2.7 0-2.7 2.6v3.7S6.3 21 12 21Zm2-1.4a.8.8 0 1 1 0-1.6.8.8 0 0 1 0 1.6Z" opacity=".6"/>'),
        ("GitHub Pages", "Hosting, HTTPS", '<path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.4-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.6 2.4 1.1 3 .9.1-.7.4-1.1.6-1.4-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.7-.1-.3-.4-1.3.1-2.7 0 0 .8-.3 2.8 1a9.6 9.6 0 0 1 5 0c1.9-1.3 2.8-1 2.8-1 .5 1.4.2 2.4.1 2.7.6.7 1 1.6 1 2.7 0 3.9-2.3 4.7-4.6 4.9.4.3.7.9.7 1.9V21c0 .3.2.6.7.5A10 10 0 0 0 12 2Z"/>'),
        ("n8n", "Workflows, templates", '<circle cx="5" cy="12" r="2.6"/><circle cx="12" cy="7" r="2.6"/><circle cx="12" cy="17" r="2.6"/><circle cx="19" cy="12" r="2.6"/><path d="M7.3 11 9.8 8.3M7.3 13l2.5 2.7M14.2 8.3l2.5 2.7M14.2 15.7l2.5-2.7" stroke="currentColor" stroke-width="1.6" fill="none"/>'),
        ("Claude API", "Weekly analysis", '<path d="M12 2.5 13.9 9l6.6-1.2-5 4.4 3.6 5.7-6.1-2.7L12 21.5l-1-6.3-6.1 2.7 3.6-5.7-5-4.4L10.1 9 12 2.5Z"/>'),
        ("Gumroad", "Products", '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 9.5A4 4 0 1 0 16 13h-4"/>'),
        ("beehiiv", "Newsletter", '<rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="m4 7 8 6 8-6" fill="none" stroke="currentColor" stroke-width="2"/>'),
    ],
}

CASE = {
    "en": {"kicker": "Case study", "title": "This website, rebuilt in one evening",
           "text": "Our own site is the first project. New design system, motion, a team diagram and EN/DE, still static and tracker-free.",
           "before": "Before · 20 Nov 2026", "after": "After · 21 Nov 2026",
           "points": ["Self-hosted font, no third-party requests", "Light and dark theme, reduced-motion support", "Canonical, hreflang, Open Graph, sitemap and llms.txt", "Hosted on GitHub Pages, no hosting fee for the public site"],
           "alt_before": "Screenshot of the old Desire Agency home page: serif headings on a beige background", "alt_after": "Screenshot of the new Desire Agency home page: dark redesigned hero", "cta": "Want a site like this?"},
    "de": {"kicker": "Fallstudie", "title": "Diese Website, an einem Abend neu gebaut",
           "text": "Unsere eigene Seite ist das erste Projekt. Neues Design-System, Animationen, ein Team-Schaubild und EN/DE, weiterhin statisch und ohne Tracker.",
           "before": "Vorher · 20.11.2026", "after": "Nachher · 21.11.2026",
           "points": ["Schrift selbst gehostet, keine Anfragen an Dritte", "Helles und dunkles Design, Rücksicht auf reduzierte Bewegung", "Canonical, hreflang, Open Graph, Sitemap und llms.txt", "Gehostet auf GitHub Pages, ohne Hosting-Gebühr für die öffentliche Seite"],
           "alt_before": "Screenshot der alten Desire-Agency-Startseite: Serifen-Überschriften auf beigem Hintergrund", "alt_after": "Screenshot der neuen Desire-Agency-Startseite: dunkler, neu gestalteter Hero", "cta": "Auch so eine Website?"},
    "pt": {"kicker": "Caso real", "title": "Este site, refeito numa noite",
           "text": "O nosso próprio site é o primeiro projeto. Novo sistema de design, animações e EN/DE, continua estático e sem rastreio.",
           "before": "Antes · 20.11.2026", "after": "Depois · 21.11.2026",
           "points": ["Tipo de letra alojado no próprio site, sem pedidos a terceiros", "Tema claro e escuro, respeita a preferência por menos movimento", "Canonical, hreflang, Open Graph, sitemap e llms.txt", "Alojado no GitHub Pages, sem taxa de alojamento para o site público"],
           "alt_before": "Captura de ecrã da antiga página inicial da Desire Agency: títulos com serifa sobre fundo bege", "alt_after": "Captura de ecrã da nova página inicial da Desire Agency: topo escuro redesenhado", "cta": "Quer um site assim?"},
}
COMPARE = {
    "en": {"label": "Before and after comparison. Move the slider to show more of the old or the new site.", "hint": "Drag to compare", "vt": "{n}% old site visible"},
    "de": {"label": "Vorher-Nachher-Vergleich. Schieberegler bewegen, um mehr von der alten oder der neuen Seite zu sehen.", "hint": "Zum Vergleichen ziehen", "vt": "{n}% alte Seite sichtbar"},
    "pt": {"label": "Comparação antes e depois. Mova o controlo para ver mais do site antigo ou do novo.", "hint": "Arraste para comparar", "vt": "{n}% do site antigo visível"},
}
WEB_ROT = {
    "en": ("Built for", ["cafés", "barbershops", "restaurants", "shoe repair shops", "tradespeople"]),
    "de": ("Gemacht für", ["Cafés", "Barbershops", "Restaurants", "Schuhmacher", "Handwerker"]),
    "pt": ("Feito para", ["cafés", "barbearias", "restaurantes", "sapateiros", "faz-tudo"]),
}


def compare_widget(lang: str, root: str) -> str:
    """Before/after slider: native range input (implicit role=slider) over two stacked screenshots.
    Without JS it shows a static 50/50 split; site.js syncs --pos and aria-valuetext."""
    t, c = CASE[lang], COMPARE[lang]
    img = lambda src, alt: f'<img src="{root}img/{src}" width="960" height="600" loading="lazy" decoding="async" alt="{esc(alt)}">'
    return (f'<figure class="mock compare" style="--pos:50%"><div class="mock-bar" aria-hidden="true"><i></i><i></i><i></i><span>desire-agency.com</span></div>'
            f'<div class="compare-stage">{img("case-after.svg", t["alt_after"])}<div class="compare-before">{img("case-before.svg", t["alt_before"])}</div>'
            f'<span class="compare-tag is-b" aria-hidden="true">{esc(t["before"])}</span><span class="compare-tag is-a" aria-hidden="true">{esc(t["after"])}</span>'
            f'<span class="compare-handle" aria-hidden="true"><span></span></span>'
            f'<input class="compare-range" type="range" min="0" max="100" value="50" step="1" aria-label="{esc(c["label"])}" aria-valuetext="{esc(c["vt"].format(n=50))}" data-vt="{esc(c["vt"])}"></div>'
            f'<figcaption><span>{esc(t["before"])}</span><span class="compare-hint" aria-hidden="true">← {esc(c["hint"])} →</span><span class="is-after-cap">{esc(t["after"])}</span></figcaption></figure>')


def process_section(lang: str) -> str:
    t = PROCESS[lang]
    steps = "".join(
        f'<li class="step"><span class="step-n">{n}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></li>' for n, h, p in t["steps"]
    )
    return f"""
      <section class="section" id="process">
        <div class="section-head"><div><p class="kicker">{esc(t["kicker"])}</p><h2>{esc(t["title"])}</h2><p>{esc(t["text"])}</p></div></div>
        <ol class="steps">{steps}</ol>
      </section>
"""


def stack_section(lang: str) -> str:
    t = STACK[lang]
    descs = STACK_DESC[lang]
    items = "".join(
        f'<li class="stack-item"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{svg}</svg><span><b>{esc(n)}</b><small>{esc(descs[i])}</small></span></li>'
        for i, (n, d, svg) in enumerate(STACK["items"])
    )
    return f"""
      <section class="section" id="stack">
        <div class="section-head"><div><p class="kicker">{esc(t["kicker"])}</p><h2>{esc(t["title"])}</h2><p>{esc(t["text"])}</p></div></div>
        <ul class="stack">{items}</ul>
      </section>
"""


def case_section(lang: str, paths: dict, cta_href: str = "") -> str:
    t = CASE[lang]
    root = paths["css"][: -len("css/site.css")]
    cta_href = cta_href or paths["websites"]
    pts = "".join(f"<li>{esc(x)}</li>" for x in t["points"])
    def frame(src, cap, alt, cls=""):
        return (f'<figure class="mock {cls}"><div class="mock-bar" aria-hidden="true"><i></i><i></i><i></i><span>desire-agency.com</span></div>'
                f'<img src="{root}img/{src}" width="960" height="600" loading="lazy" decoding="async" alt="{esc(alt)}"><figcaption>{esc(cap)}</figcaption></figure>')
    return f"""
      <section class="section" id="case-study">
        <div class="section-head"><div><p class="kicker">{esc(t["kicker"])}</p><h2>{esc(t["title"])}</h2><p>{esc(t["text"])}</p></div></div>
        <div class="case">
          <div class="case-shots is-compare">
            {compare_widget(lang, root)}
          </div>
          <div><ul class="checks">{pts}</ul>
          <p style="margin:1.2rem 0 0"><a class="btn btn-ghost" href="{cta_href}">{esc(t["cta"])} <span class="arrow" aria-hidden="true">→</span></a></p></div>
        </div>
      </section>
"""


CONTACT_EMAIL = "desire.studio.agency@gmail.com"

WEBSITES = {
    "en": {
        "title": "Web design in Lisbon — Desire Agency",
        "description": "Web design in Lisbon: fast, mobile-first websites for small businesses. Written quote in 24 hours, payment after you approve the site. No builder subscription.",
        "kicker": "Websites", "h1": "Web design in Lisbon for small businesses",
        "lede": "Web design and websites for small businesses in Lisbon: a clean site that works on the phone, brings enquiries and belongs to you. No builder subscription and no tracking unless you want it. Built by the same team that runs this site.",
        "status": "Send the form or an email and you get a written quote by email first. Payment after you approve the site – no deposit.",
        "cta_quote": "Get a written quote",
        "cta_demos": "See demos →",
        "trust": "Free written quote in 24 hours · Payment after you approve the site, no deposit · Example demos, clearly labelled as fictional · Files and domain in your name",
        "vat": "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal).",
        "from": "from", "per_month": "/ month",
        "delivery": "Delivery", "revisions": "Revisions",
        "ask": "Ask about {name}", "subject": "Enquiry {name}",
        "common_title": "Included in every package",
        "common": ["Mobile-first, premium design in the style of this site", "One clear main action: WhatsApp, call or form", "Technical SEO: titles, descriptions, sitemap, robots.txt, preview image", "Basic legal pages; no tracking unless you ask for it", "Hosting on GitHub Pages with HTTPS in the first year; you own the files", "Domain set up in your name (registry fee paid by you or passed on at cost)", "Your Google profile checked at launch: name, address, hours and phone match your new site, and the Website, Call and Directions buttons work."],
        "packages": [
            ("Vitrine", "One-page site", "For a local business or a single offer.", ["One long page, one language (PT, EN or DE)", "WhatsApp button and/or contact form", "Basic SEO and preview image"], "390 €", False, "5–7 working days", "2 rounds"),
            ("Atelier", "Business site, 3–5 pages", "A good fit if you need more than one page.", ["Everything in Vitrine", "Up to 5 pages, one language", "Navigation, 404 page, shared footer", "Optional embedded map and links to your profiles"], "750 €", False, "10–14 working days", "2 rounds"),
            ("Maison", "Up to 8 pages, two languages", "For international or tourist audiences.", ["Everything in Atelier", "Up to 8 pages, two languages with switcher", "SEO per language with hreflang"], "1,190 €", False, "14–21 working days", "3 rounds"),
            ("Care", "Monthly care (optional)", "Keeps the site running after launch. Cancel with 30 days’ notice.", ["Hosting and HTTPS", "Uptime check and a heads-up if the site goes down", "Backups via Git history", "Small content changes, up to 30 minutes a month"], "29 €", True, "", ""),
        ],
        "time_note": "Delivery times count from the complete briefing (texts, photos, logo, access), not from the first message.",
        "not": "Not included: shops, booking systems, member areas, WordPress, logo design, photography, ad campaigns. Anything beyond the package is quoted before we start.",
        "example": "See our demo sites",
        "contact": "Questions first? Write to us",
        "offer_title": "Introductory offer, until 31 December 2026",
        "offer_body": "A one-page Vitrine site is ready in 5–7 working days after a complete briefing. Payment after you approve the site. Access and files are handed over once payment is received. No deposit. Until 31 December 2026, the first clients get 25% off our public website packages.",
        "offer_cta": "Get a written quote",
    },
    "de": {
        "title": "Websites für kleine Betriebe in Lissabon — Desire Agency",
        "description": "Schnelle, mobilfreundliche Websites für kleine Betriebe, gebaut von Desire Agency in Lissabon. Vitrine ab 390 €, Atelier ab 750 €, Maison ab 1.190 €, Care 29 €/Monat. Endpreise, keine MwSt. Kein Baukasten-Abo, kein Tracking, wenn du keines willst.",
        "kicker": "Websites", "h1": "Schnelle, ehrliche Websites für kleine Betriebe in Lissabon",
        "lede": "Eine klare Seite, die auf dem Handy funktioniert, Anfragen bringt und dir gehört. Kein Baukasten-Abo und kein Tracking, wenn du keines willst. Gebaut vom selben Team, das diese Seite betreibt.",
        "status": "Formular oder E-Mail genügt: Du bekommst zuerst ein schriftliches Angebot per E-Mail. Zahlung erst nach Fertigstellung – keine Anzahlung.",
        "cta_quote": "Schriftliches Angebot anfragen",
        "cta_demos": "Demos ansehen →",
        "trust": "Kostenloses schriftliches Angebot in 24 Stunden · Zahlung erst nach deiner Abnahme, keine Anzahlung · Beispiel-Demos, eindeutig als fiktiv gekennzeichnet · Dateien und Domain auf deinen Namen",
        "vat": "Endpreise. Keine MwSt. – befreit nach Art. 53 CIVA (Portugal).",
        "from": "ab", "per_month": "/ Monat",
        "delivery": "Lieferzeit", "revisions": "Korrekturen",
        "ask": "{name} anfragen", "subject": "Anfrage {name}",
        "common_title": "In jedem Paket enthalten",
        "common": ["Hochwertiges, mobilfreundliches Design im Stil dieser Seite", "Eine klare Hauptaktion: WhatsApp, Anruf oder Formular", "Technisches SEO: Titel, Beschreibungen, Sitemap, robots.txt, Vorschaubild", "Rechtstexte in Grundform; kein Tracking, außer du wünschst es", "Hosting auf GitHub Pages mit HTTPS im ersten Jahr; die Dateien gehören dir", "Domain auf deinen Namen eingerichtet (Registry-Gebühr zahlst du oder sie wird 1:1 weitergegeben)", "Dein Google-Profil beim Start geprüft: Name, Adresse, Öffnungszeiten und Telefon stimmen mit der neuen Website überein, und die Buttons Website, Anrufen und Route funktionieren."],
        "packages": [
            ("Vitrine", "Onepager", "Für einen lokalen Betrieb oder ein einzelnes Angebot.", ["Eine lange Seite, eine Sprache (PT, EN oder DE)", "WhatsApp-Button und/oder Kontaktformular", "Grundlegendes SEO und Vorschaubild"], "390 €", False, "5–7 Werktage", "2 Runden"),
            ("Atelier", "Firmenwebsite, 3–5 Seiten", "Passt, wenn eine Seite nicht reicht.", ["Alles aus Vitrine", "Bis zu 5 Seiten, eine Sprache", "Navigation, 404-Seite, einheitlicher Footer", "Optional eingebettete Karte und Links zu deinen Profilen"], "750 €", False, "10–14 Werktage", "2 Runden"),
            ("Maison", "Bis 8 Seiten, zwei Sprachen", "Für internationales oder touristisches Publikum.", ["Alles aus Atelier", "Bis zu 8 Seiten, zwei Sprachen mit Umschalter", "SEO je Sprache mit hreflang"], "1.190 €", False, "14–21 Werktage", "3 Runden"),
            ("Care", "Monatliche Betreuung (optional)", "Hält die Seite nach dem Start am Laufen. Kündbar mit 30 Tagen Vorlauf.", ["Hosting und HTTPS", "Erreichbarkeitsprüfung mit Hinweis, wenn die Seite ausfällt", "Sicherung über die Git-Historie", "Kleine Inhaltsänderungen, bis 30 Minuten pro Monat"], "29 €", True, "", ""),
        ],
        "time_note": "Lieferzeiten gelten ab vollständigem Briefing (Texte, Fotos, Logo, Zugänge), nicht ab der ersten Nachricht.",
        "not": "Nicht enthalten: Shops, Buchungssysteme, Mitgliederbereiche, WordPress, Logo-Design, Fotos, Werbekampagnen. Alles darüber hinaus bekommst du vorher als Angebot.",
        "example": "Unsere Demo-Websites ansehen",
        "contact": "Erst Fragen? Schreib uns",
        "offer_title": "Startangebot, bis 31. Dezember 2026",
        "offer_body": "Eine einseitige Vitrine-Website ist in 5–7 Werktagen nach vollständigem Briefing fertig. Zahlung erst nach deiner Abnahme, ohne Anzahlung. Zugänge und Dateien erhältst du nach Zahlungseingang. Bis 31. Dezember 2026 erhalten die ersten Kunden 25 % auf die öffentlichen Preise der Website-Pakete.",
        "offer_cta": "Schriftliches Angebot anfragen",
    },
    "pt": {
        "title": "Criação de sites em Lisboa — Desire Agency",
        "description": "Criação de sites e web design em Lisboa: sites rápidos, pensados para o telemóvel, para pequenos negócios. Orçamento por escrito em 24 h, pagamento após a aceitação do site pelo cliente.",
        "kicker": "Sites", "h1": "Criação de sites em Lisboa para pequenos negócios",
        "lede": "Criação de sites e web design em Lisboa para pequenos negócios: um site claro no telemóvel, que traz contactos e fica a ser seu. Sem mensalidade de construtor de sites e sem rastreio, a não ser que o queira. Feito pela mesma equipa que gere este site, a partir de Lisboa.",
        "status": "Basta o formulário ou um e-mail: recebe primeiro um orçamento por escrito, por e-mail. Pagamento após a aceitação do site pelo cliente – sem sinal.",
        "cta_quote": "Pedir orçamento",
        "cta_demos": "Ver demos →",
        "trust": "Orçamento gratuito por escrito em 24 horas · Pagamento após a aceitação do site pelo cliente, sem sinal · Demos de exemplo, claramente assinaladas como fictícias · Ficheiros e domínio em seu nome",
        "vat": "Preços finais. IVA isento ao abrigo do artigo 53.º do CIVA.",
        "from": "a partir de", "per_month": "/ mês",
        "delivery": "Prazo", "revisions": "Revisões",
        "ask": "Pedir o {name}", "subject": "Pedido {name}",
        "common_title": "Incluído em todos os pacotes",
        "common": ["Design cuidado, pensado primeiro para o telemóvel, no estilo deste site", "Uma ação principal clara: WhatsApp, chamada ou formulário", "SEO técnico: títulos, descrições, sitemap, robots.txt, imagem de pré-visualização", "Páginas legais básicas; sem rastreio, a não ser que o peça", "Alojamento no GitHub Pages com HTTPS no primeiro ano; os ficheiros são seus", "Domínio registado em seu nome (a taxa do registo é paga por si ou cobrada ao preço de custo)", "O seu perfil Google verificado no lançamento: nome, morada, horário e telefone iguais aos do site, e os botões Site, Ligar e Direções a funcionar."],
        "packages": [
            ("Vitrine", "Site de uma página", "Para um negócio local ou uma única oferta.", ["Uma página longa, num idioma (PT, EN ou DE)", "Botão de WhatsApp e/ou formulário de contacto", "SEO básico e imagem de pré-visualização"], "390 €", False, "5–7 dias úteis", "2 rondas"),
            ("Atelier", "Site de empresa, 3–5 páginas", "Indicado se precisa de mais do que uma página.", ["Tudo o que o Vitrine inclui", "Até 5 páginas, num idioma", "Navegação, página 404 e rodapé comum", "Mapa incorporado e ligações aos seus perfis (opcional)"], "750 €", False, "10–14 dias úteis", "2 rondas"),
            ("Maison", "Até 8 páginas, dois idiomas", "Para público internacional ou turístico.", ["Tudo o que o Atelier inclui", "Até 8 páginas, dois idiomas com seletor", "SEO por idioma com hreflang"], "1190 €", False, "14–21 dias úteis", "3 rondas"),
            ("Care", "Manutenção mensal (opcional)", "Mantém o site a funcionar depois do lançamento. Pode cancelar com 30 dias de aviso prévio.", ["Alojamento e HTTPS", "Monitorização e aviso se o site for abaixo", "Cópias de segurança através do histórico Git", "Pequenas alterações de conteúdo, até 30 minutos por mês"], "29 €", True, "", ""),
        ],
        "time_note": "Os prazos contam a partir do briefing completo (textos, fotografias, logótipo, acessos), não da primeira mensagem.",
        "not": "Não inclui: lojas online, sistemas de reservas, áreas de cliente, WordPress, design de logótipo, fotografia, campanhas de publicidade. Tudo o que vá além do pacote é orçamentado antes de começarmos.",
        "example": "Veja as nossas demos",
        "contact": "Tem dúvidas? Escreva-nos",
        "offer_title": "Oferta de arranque, até 31 de dezembro de 2026",
        "offer_body": "Um site Vitrine de uma página fica pronto em 5–7 dias úteis após um briefing completo. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal. Até 31 de dezembro de 2026, os primeiros clientes têm 25% de desconto sobre os preços públicos dos pacotes de websites.",
        "offer_cta": "Pedir um orçamento por escrito",
    },
}


def _mailto(subject: str) -> str:
    from urllib.parse import quote
    return f"mailto:{CONTACT_EMAIL}?subject={quote(subject)}"


DEMOS = [
    ("barbearia", {"en": "Barbershop · Lisbon (PT · EN · DE)", "de": "Barbershop · Lissabon (PT · EN · DE)", "pt": "Barbearia · Lisboa (PT · EN · DE)"}, "Barbearia Navalha d'Ouro",
     {"en": "Dark, classic look: online booking, services, gallery, live opening hours, map.", "de": "Dunkler, klassischer Look: Online-Termin, Leistungen, Galerie, Öffnungszeiten, Karte.", "pt": "Visual clássico e escuro: marcação online, serviços, galeria, horário, mapa."}),
    ("tasca", {"en": "Restaurant / tasca · Lisbon (PT · EN · DE)", "de": "Restaurant / Tasca · Lissabon (PT · EN · DE)", "pt": "Restaurante / tasca · Lisboa (PT · EN · DE)"}, "Tasca do Pátio Azul",
     {"en": "Multilingual (Maison): dish of the day, menu, table requests, gallery, hours, map.", "de": "Mehrsprachig (Maison): Tagesgericht, Speisekarte, Tischanfrage, Galerie, Öffnungszeiten, Karte.", "pt": "Multilingue (Maison): prato do dia, ementa, pedido de reserva, galeria, horário, mapa."}),
    ("natal", {"en": "Christmas campaign · Lisbon tasca (PT · EN · DE)", "de": "Weihnachtskampagne · Tasca Lissabon (PT · EN · DE)", "pt": "Campanha de Natal · tasca em Lisboa (PT · EN · DE)"}, "Tasca do Lume Calmo",
     {"en": "Holiday campaign page: countdown, festive menus, gift vouchers, festive hours and bookings.", "de": "Weihnachtskampagne: Countdown, Festmenüs, Geschenkgutscheine, Feiertagszeiten und Reservierung.", "pt": "Campanha de Natal: contagem decrescente, menus de festa, vales de oferta, horário de festas e reservas."}),
    ("sapateiro", {"en": "Shoe repair & keys · Lisbon (PT · EN · DE)", "de": "Schuhmacher & Schlüssel · Lissabon (PT · EN · DE)", "pt": "Sapateiro & chaves · Lisboa (PT · EN · DE)"}, "Sapataria Meia-Sola",
     {"en": "Repair price list, quote by photo in 3 steps, opening hours, map.", "de": "Preisliste für Reparaturen, Angebot per Foto in 3 Schritten, Öffnungszeiten, Karte.", "pt": "Tabela de arranjos, orçamento por foto em 3 passos, horário, mapa."}),
    ("cafe", {"en": "Café · Dublin (PT · EN · DE)", "de": "Café · Dublin (PT · EN · DE)", "pt": "Café · Dublin (PT · EN · DE)"}, "Linden & Oat",
     {"en": "Menu board, today’s bake, cake and catering orders, opening hours.", "de": "Menütafel, Gebäck des Tages, Torten- und Catering-Bestellung, Öffnungszeiten.", "pt": "Quadro de ementa, bolo do dia, encomendas de bolos e catering, horário."}),
    ("handyman", {"en": "Handyman / trades · Bristol (PT · EN · DE)", "de": "Handwerker · Bristol (PT · EN · DE)", "pt": "Faz-tudo / ofícios · Bristol (PT · EN · DE)"}, "Tidy Joist",
     {"en": "Services with starting prices, quote by photo, service area, sticky call button.", "de": "Leistungen mit Ab-Preisen, Angebot per Foto, Einsatzgebiet, fixierter Anruf-Button.", "pt": "Serviços com preços base, orçamento por foto, zona de serviço, botão de chamada fixo."}),
]

WEB_EXTRA = {
    "en": {
        "demos_h": "See our demo sites", "demos_p": "Six clickable demo sites, each with its own look. The businesses are fictional — this is how your site can look on a phone.",
        "demo_label": "Demo", "demo_open": "Open demo",
        "form_h": "Send an enquiry", "form_p": "Tell us a little about your business. We reply in writing, by email, with questions or a written quote – no obligation and no sales calls. Until 31 December 2026, the first clients get 25% off our public website packages.",
        "f_name": "Name", "f_email": "Email", "f_biz": "Business name or current website (optional)", "f_pkg": "Package",
        "f_pkg_opts": ["Not sure yet", "Vitrine", "Atelier", "Maison", "Care"], "f_msg": "Message", "f_send": "Send enquiry",
        "privacy": "Privacy: we use your details only to answer your enquiry. The form is delivered to our inbox by Cloudflare, which processes the submission to send the email. This site stores none of your details. Only where your visit came from stays in this browser tab until you close it and is sent with the form. No newsletter, no sharing.",
        "legal_link": "Privacy",
        "fallback": "Prefer email? Write to", "thanks": "Thank you – your message was sent. We will reply by email.",
        "subject": "New enquiry (EN) – Websites",
        "faq_h": "Questions owners ask first",
        "faq_items": [
            ("Do I pay anything upfront?", "No. You get a written quote first. Payment after you approve the site. Access and files are handed over once payment is received."),
            ("What do you need from me?", "Your texts, photos, logo and any access we need. Delivery time starts once we have them."),
            ("Do I own the site?", "Yes. You own the files, and the domain is set up in your name."),
            ("What if I want changes?", "Every package includes revision rounds: 2 for Vitrine and Atelier, 3 for Maison."),
            ("Is there a monthly fee?", "No builder subscription. Care at 29 €/month is optional and can be cancelled with 30 days’ notice."),
        ],
        "next_h": "What happens next",
        "next_steps": [
            ("01", "Enquiry", "You send the form."),
            ("02", "Written quote", "We reply by email with questions or a written quote."),
            ("03", "Completion", "You send your material and approve the site. Payment after you approve the site. Access and files are handed over once payment is received."),
        ],
    },
    "de": {
        "demos_h": "Unsere Demo-Websites ansehen", "demos_p": "Sechs klickbare Demo-Websites, jede mit eigenem Stil. Die Betriebe sind fiktiv — so kann deine Seite auf dem Handy aussehen.",
        "demo_label": "Demo", "demo_open": "Demo öffnen",
        "form_h": "Anfrage senden", "form_p": "Erzähl uns kurz von deinem Betrieb. Wir antworten schriftlich per E-Mail mit Rückfragen oder einem Angebot – unverbindlich und ohne Werbeanrufe. Bis 31. Dezember 2026 erhalten die ersten Kunden 25 % auf die öffentlichen Preise der Website-Pakete.",
        "f_name": "Name", "f_email": "E-Mail", "f_biz": "Name des Betriebs oder aktuelle Website (optional)", "f_pkg": "Paket",
        "f_pkg_opts": ["Noch unsicher", "Vitrine", "Atelier", "Maison", "Care"], "f_msg": "Nachricht", "f_send": "Anfrage senden",
        "privacy": "Datenschutz: Wir nutzen deine Angaben nur, um deine Anfrage zu beantworten. Das Formular wird über Cloudflare an unser Postfach zugestellt, das die Angaben zum Versand der E-Mail verarbeitet. Diese Seite speichert keine Daten von dir. Nur woher dein Besuch kam, bleibt in diesem Browser-Tab, bis du ihn schließt, und wird mit dem Formular gesendet. Kein Newsletter, keine Weitergabe.",
        "legal_link": "Datenschutz",
        "fallback": "Lieber per E-Mail? Schreib an", "thanks": "Danke – deine Nachricht wurde gesendet. Wir antworten per E-Mail.",
        "subject": "Neue Anfrage (DE) – Websites",
        "faq_h": "Fragen, die Inhaber zuerst stellen",
        "faq_items": [
            ("Zahle ich etwas im Voraus?", "Nein. Du bekommst zuerst ein schriftliches Angebot. Zahlung erst nach deiner Abnahme der Website, ohne Anzahlung. Zugänge und Dateien erhältst du nach Zahlungseingang."),
            ("Was braucht ihr von mir?", "Deine Texte, Fotos, Logo und die nötigen Zugänge. Die Lieferzeit beginnt, sobald wir sie haben."),
            ("Gehört mir die Website?", "Ja. Die Dateien gehören dir, und die Domain wird auf deinen Namen eingerichtet."),
            ("Was ist, wenn ich Änderungen will?", "Jedes Paket enthält Korrekturrunden: 2 bei Vitrine und Atelier, 3 bei Maison."),
            ("Gibt es eine monatliche Gebühr?", "Kein Baukasten-Abo. Care für 29 €/Monat ist optional und mit 30 Tagen Vorlauf kündbar."),
        ],
        "next_h": "So geht es weiter",
        "next_steps": [
            ("01", "Anfrage", "Du sendest das Formular."),
            ("02", "Schriftliches Angebot", "Wir antworten per E-Mail mit Rückfragen oder einem schriftlichen Angebot."),
            ("03", "Fertigstellung", "Du schickst dein Material und gibst die Website frei. Zahlung erst nach deiner Abnahme. Zugänge und Dateien erhältst du nach Zahlungseingang."),
        ],
    },
    "pt": {
        "demos_h": "Veja as nossas demos", "demos_p": "Seis sites de demonstração, cada um com o seu estilo. Os negócios são fictícios — assim pode ficar o seu site no telemóvel.",
        "demo_label": "Demo", "demo_open": "Ver demo",
        "form_h": "Pedir orçamento", "form_p": "Conte-nos um pouco sobre o seu negócio. Respondemos por escrito, por e-mail, com perguntas ou um orçamento – sem compromisso e sem telefonemas. Até 31 de dezembro de 2026, os primeiros clientes têm 25% de desconto sobre os preços públicos dos pacotes de websites.",
        "f_name": "Nome", "f_email": "E-mail", "f_biz": "Nome do negócio ou site atual (opcional)", "f_pkg": "Pacote",
        "f_pkg_opts": ["Ainda não sei", "Vitrine", "Atelier", "Maison", "Care"], "f_msg": "Mensagem", "f_send": "Enviar pedido",
        "privacy": "Privacidade: usamos os seus dados apenas para responder ao seu pedido. O formulário é entregue na nossa caixa de correio através da Cloudflare, que trata os dados para enviar o e-mail. Este site não guarda os seus dados. Só a indicação de onde veio a visita fica neste separador do navegador até o fechar e segue com o formulário. Sem newsletter, sem partilha com terceiros.",
        "legal_link": "Privacidade e dados",
        "fallback": "Prefere e-mail? Escreva para", "thanks": "Obrigado – a sua mensagem foi enviada. Respondemos por e-mail.",
        "subject": "Novo pedido (PT) – Sites",
        "faq_h": "Perguntas que os donos fazem primeiro",
        "faq_items": [
            ("Pago alguma coisa antes?", "Não. Recebe primeiro um orçamento por escrito. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento."),
            ("O que precisam de mim?", "Os seus textos, fotografias, logótipo e os acessos necessários. O prazo começa quando os tivermos."),
            ("O site fica meu?", "Sim. Os ficheiros são seus e o domínio fica registado em seu nome."),
            ("E se quiser alterações?", "Cada pacote inclui rondas de revisão: 2 no Vitrine e no Atelier, 3 no Maison."),
            ("Há mensalidade?", "Não há subscrição de construtor. O plano Care (29 €/mês) é opcional e cancela-se com 30 dias de aviso."),
        ],
        "next_h": "O que acontece a seguir",
        "next_steps": [
            ("01", "Pedido", "Envia o formulário."),
            ("02", "Orçamento por escrito", "Respondemos por e-mail com perguntas ou um orçamento por escrito."),
            ("03", "Conclusão", "Envia o material e aprova o site. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento."),
        ],
    },
}

FORM_ACTION = "https://desire-contact.desire-studio-agency.workers.dev/"


def demos_href(lang: str) -> str:
    """Relative path to the language-matched /demos/ overview from a /websites/ page."""
    return page_paths(lang, 0, "websites")["demos"]


def _demo_rel(slug: str, lang: str) -> str:
    import demos as _d
    return _d.rel(slug, lang)


def demo_card_list(lang: str, paths: dict) -> str:
    """Screenshot cards linking to each demo in the page language."""
    import demos as _d
    sc = SHOWCASE[lang]
    cards = []
    for slug, name, _pkg in _d.DEMO_LIST:
        href = paths["root"] + "demos/" + _d.rel(slug, lang)
        img = paths["root"] + f"img/demos/{slug}.svg"
        cards.append(f"""
          <a class="product demo-card" href="{href}">
            <img src="{img}" width="800" height="500" alt="" loading="lazy" decoding="async">
            <div class="demo-card-body">
              <span class="pill pill-demo">{esc(sc["mark"])}</span>
              <p class="demo-kicker">{esc(_d.NICHE[slug][lang])}</p>
              <h3>{esc(name)}</h3>
              <p>{esc(_d.FEAT[slug][lang])}</p>
              <span class="text-link">{esc(sc["open"])} →</span>
            </div>
          </a>""")
    return "".join(cards)


def examples_section(lang: str, paths: dict, where: str = "home") -> str:
    sc = SHOWCASE[lang]
    sid = "examples" if where == "home" else "demos"
    lede = sc["lede_home"] if where == "home" else sc["lede_web"]
    return f"""
      <section class="section examples-section" id="{sid}">
        <div class="section-head">
          <div>
            <p class="kicker">{esc(sc["kicker"])}</p>
            <h2>{esc(sc["h2"])}</h2>
            <p>{esc(lede)}</p>
          </div>
          <div class="actions" style="margin:0">
            <a class="btn btn-ghost" href="{paths["demos"]}">{esc(sc["all"])} <span class="arrow" aria-hidden="true">→</span></a>
          </div>
        </div>
        <div class="products demo-grid">{demo_card_list(lang, paths)}
        </div>
      </section>"""


def portfolio_section(lang: str) -> str:
    return examples_section(lang, page_paths(lang, 0, "websites"), "web")


def pre_enquiry_section(lang: str) -> str:
    x = WEB_EXTRA[lang]
    items = "".join(
        f'<details><summary>{esc(q)}</summary><div class="faq-a"><p>{esc(a)}</p></div></details>'
        for q, a in x["faq_items"]
    )
    steps = "".join(
        f'<li class="step"><span class="step-n">{esc(n)}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></li>'
        for n, h, p in x["next_steps"]
    )
    return f"""
      <section class="section" id="perguntas">
        <div class="section-head"><h2>{esc(x["faq_h"])}</h2></div>
        <div class="faq">{items}</div>
      </section>
      <section class="section" id="seguinte">
        <div class="section-head"><h2>{esc(x["next_h"])}</h2></div>
        <ol class="steps steps-3">{steps}</ol>
      </section>
"""


_LEGAL_HREF = {"en": "/legal/", "pt": "/pt/legal/", "de": "/de/legal/"}


def _legal_href(lang: str) -> str:
    return _LEGAL_HREF.get(lang, "/legal/")


def contact_form(lang: str, over: dict | None = None) -> str:
    """Quote form. over (industry pages): form_h, form_p, subject, next (absolute URL), ph, send."""
    x = dict(WEB_EXTRA[lang])
    o = over or {}
    nxt = o.get("next") or site_url(CANONICAL[(lang, "websites")]) + "?enviado=1#obrigado"
    x["form_h"] = o.get("form_h", x["form_h"]); x["form_p"] = o.get("form_p", x["form_p"])
    x["subject"] = o.get("subject", x["subject"]); x["f_send"] = o.get("send", x["f_send"])
    ph = o.get("ph", FORM_PH[lang])
    opts = "".join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in x["f_pkg_opts"])
    return f"""
      <section class="section" id="contacto">
        <div class="section-head"><h2>{esc(x["form_h"])}</h2><p>{esc(x["form_p"])}</p></div>
        <p class="notice notice-info form-thanks" id="obrigado" role="status">{esc(x["thanks"])}</p>
        <div class="contact-grid">
        <form class="panel contact-form" action="{FORM_ACTION}" method="POST" accept-charset="UTF-8">
          <input type="hidden" name="_subject" value="{esc(x["subject"])}">
          <input type="hidden" name="_captcha" value="true">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_next" value="{esc(nxt)}">
          <input type="hidden" name="origem" value="{lang}" id="origem">
          <input type="hidden" name="utm_source" value="">
          <input type="hidden" name="utm_medium" value="">
          <input type="hidden" name="utm_campaign" value="">
          <input type="hidden" name="utm_content" value="">
          <input type="hidden" name="utm_term" value="">
          <div class="hp" aria-hidden="true"><label><span class="visually-hidden">Leave empty</span><input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
          <div class="form-row">
            <label>{esc(x["f_name"])}<input type="text" name="name" required autocomplete="name" maxlength="120"></label>
            <label>{esc(x["f_email"])}<input type="email" name="email" required autocomplete="email" maxlength="160"></label>
          </div>
          <label>{esc(x["f_biz"])}<input type="text" name="negocio" maxlength="200"></label>
          <label>{esc(x["f_pkg"])}<select name="pacote">{opts}</select></label>
          <label>{esc(x["f_msg"])}<textarea name="message" rows="5" required maxlength="3000" placeholder="{esc(ph)}"></textarea></label>
          <p class="note form-privacy">{esc(x["privacy"])}</p>
          <div class="actions"><button class="btn btn-primary" type="submit">{esc(x["f_send"])} <span class="arrow" aria-hidden="true">→</span></button></div>
          <p class="note form-legal-link"><a href="{esc(_legal_href(lang))}">{esc(x["legal_link"])}</a></p>
          <p class="note">{esc(x["fallback"])} <a href="{esc(_mailto(WEBSITES[lang]["subject"].format(name="Website")))}">{CONTACT_EMAIL}</a>.</p>
        </form>
        {contact_aside(lang)}
        </div>
        <script>(function(){{try{{var f=document.querySelector("form.contact-form");if(!f)return;var q=new URLSearchParams(location.search),clean=function(v){{return String(v||"").replace(/[^a-zA-Z0-9_-]/g,"").slice(0,100);}},vals={{}};["utm_source","utm_medium","utm_campaign","utm_content","utm_term"].forEach(function(k){{var v=q.has(k)?clean(q.get(k)):"";if(v){{try{{sessionStorage.setItem(k,v);}}catch(e){{}}}}else{{try{{v=clean(sessionStorage.getItem(k));}}catch(e){{v="";}}}}vals[k]=v;var el=f.querySelector('input[type=hidden][name="'+k+'"]');if(el)el.value=v;}});var o=document.getElementById("origem"),u=["utm_source","utm_medium","utm_campaign","utm_content"].map(function(k){{return vals[k]?k+"="+vals[k]:"";}}).filter(Boolean).join("&");if(o&&u)o.value=o.value+" | "+u;var s=f.querySelector("select[name=pacote]");if(s&&q.get("pacote")){{for(var i=0;i<s.options.length;i++){{if(s.options[i].value===q.get("pacote"))s.selectedIndex=i;}}}}}}catch(e){{}}}})();</script>
      </section>"""


def calc_link(lang: str) -> str:
    """Link to the package calculator (calculator.py); EN and PT only, there is no DE calculator."""
    if lang == "en":
        return ' <a class="btn btn-primary" href="/calculator/">Try the package calculator <span class="arrow" aria-hidden="true">→</span></a>'
    if lang == "pt":
        return ' <a class="btn btn-primary" href="/pt/calculadora/">Experimentar a calculadora de pacotes <span class="arrow" aria-hidden="true">→</span></a>'
    return ""


def websites_body(lang: str) -> str:
    t = WEBSITES[lang]
    paths = page_paths(lang, 0, "websites")
    cards = []
    for i, (name, sub, who, feats, price, monthly, delivery, revs) in enumerate(t["packages"]):
        fl = "".join(f"<li>{esc(f)}</li>" for f in feats)
        meta = ""
        if delivery:
            meta = (f'<dl class="pkg-meta"><div><dt>{esc(t["delivery"])}</dt><dd>{esc(delivery)}</dd></div>'
                    f'<div><dt>{esc(t["revisions"])}</dt><dd>{esc(revs)}</dd></div></dl>')
        pre = "" if monthly else f'<span class="price-from">{esc(t["from"])}</span>'
        post = f'<span class="price-sub">{esc(t["per_month"])}</span>' if monthly else ""
        btn = "btn btn-primary" if i == 1 else "btn btn-ghost"
        cards.append(f"""
          <article class="product pkg{" is-featured" if i == 1 else ""}" id="pkg-{name.lower()}">
            <span class="pill">{esc(sub)}</span>
            <h3>{esc(name)}</h3>
            <p>{esc(who)}</p>
            <div class="price-line">{pre}<span class="price-big">{esc(price)}</span>{post}</div>
            <ul class="checks checks-sm">{fl}</ul>
            {meta}
            <div class="actions"><a class="{btn}" href="?pacote={esc(name)}#contacto">{esc(t["ask"].format(name=name))} <span class="arrow" aria-hidden="true">→</span></a></div>
          </article>""")
    common = "".join(f"<li>{esc(c)}</li>" for c in t["common"])
    rl, rw = WEB_ROT[lang]
    rot = "".join(f'<span class="rot-w{" is-on" if i == 0 else ""}">{esc(w)}</span>' for i, w in enumerate(rw))
    return f"""
      <header class="hero web-hero has-visual">
        <div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
        <div class="hero-copy">
        <p class="kicker">{esc(t["kicker"])}</p>
        <h1 class="page-title">{esc(t["h1"])}</h1>
        <p class="rotator"><span class="visually-hidden">{esc(rl)} {esc(", ".join(rw))}</span><span aria-hidden="true">{esc(rl)} <span class="rot">{rot}</span></span></p>
        <p class="lede">{esc(t["lede"])}</p>
        <div class="actions">
          <a class="btn btn-primary" href="#contacto">{esc(t["cta_quote"])} <span class="arrow" aria-hidden="true">→</span></a>
        </div>
        <p class="hero-links"><a href="#demos">{esc(t["cta_demos"])}</a></p>
        <p class="hero-trust" role="note">{esc(t["trust"])}</p>
        <p class="hero-offer"><a href="#startangebot">{esc(HERO_OFFER_WEB.get(lang, HERO_OFFER[lang]))}</a></p>
        </div>
        {hero_visual(lang, paths["root"])}
      </header>
      <h2 class="visually-hidden">{T3(lang, "Packages", "Pakete", "Pacotes")}</h2>
      <div class="products products-4">{''.join(cards)}
      </div>
      <p class="note">{esc(t["vat"])} {esc(t["time_note"])}</p>
      <aside class="intro-offer" id="startangebot">
        <h2>{esc(t["offer_title"])}</h2>
        <p>{esc(t["offer_body"])}</p>
        <p class="actions"><a class="btn btn-ghost" href="#contacto">{esc(t["offer_cta"])} <span class="arrow" aria-hidden="true">→</span></a>{calc_link(lang)}</p>
      </aside>{gbp_section(lang)}
      <section class="section">
        <div class="split">
          <div class="panel"><h3>{esc(t["common_title"])}</h3><ul class="checks">{common}</ul></div>
          <div class="panel"><p>{esc(t["not"])}</p><p><a href="#demos">{esc(t["example"])} →</a></p>
            <p><a class="btn btn-ghost" href="#contacto">{esc(t["contact"])} <span class="arrow" aria-hidden="true">→</span></a></p></div>
        </div>
      </section>{portfolio_section(lang)}{preview_section(lang, paths, "web")}{pre_enquiry_section(lang)}{contact_form(lang)}
"""



def gbp_section(lang: str) -> str:
    if lang not in ("pt", "en"):
        return ""
    if lang == "pt":
        sec_id = "perfil-google"
        kicker = "Já tem site?"
        h2 = "Já tem site? Corrigimos o seu Perfil de Empresa no Google."
        sub = "Para negócios locais em Lisboa que já têm site, mas perdem clientes por horários desatualizados, categorias em falta ou dados diferentes entre o site e o Google Maps."
        c1_pill = "Pagamento único"
        c1_title = "Perfil Google Plus"
        c1_price = "149 €"
        c1_sub = ""
        c1_items = [
            "Correção completa do Perfil de Empresa no Google (categorias, serviços, horários, links e descrição clara em PT/EN).",
            "Alinhamento dos dados públicos com o seu site, Apple Business Connect e Bing Places.",
            "Cartão QR pronto a imprimir para pedir avaliações reais na loja (sem incentivos) + 5 modelos de resposta a avaliações.",
            "<strong>Pagamento na confirmação:</strong> pagamento único de 149 € na confirmação por escrito, antes da execução. Entrega em 5 dias úteis após pagamento e acesso de gestor. Se o perfil ainda não estiver verificado, o prazo conta a partir da verificação.",
        ]
        c1_note = "Não acumulável com a oferta de lançamento de 25 %."
        c2_pill = "Opcional"
        c2_title = "Care Plus"
        c2_price = "49 €"
        c2_sub = "/mês"
        c2_items = [
            "Até 60 minutos/mês de atualizações por e-mail (resposta em até 2 dias úteis): horários de feriados, fotos, serviços e pequenos ajustes no site ou no perfil.",
            "Revisão trimestral do Perfil Google e horários especiais.",
            "Sem fidelização, cancelável com pré-aviso de 30 dias. Minutos não utilizados não acumulam.",
        ]
        tax = "Preços finais. IVA isento ao abrigo do artigo 53.º do CIVA. A fatura-recibo oficial é emitida no Portal das Finanças após o pagamento."
        cta = "Pedir verificação do Perfil Google por escrito"
    else:
        sec_id = "google-profile"
        kicker = "Already have a website?"
        h2 = "Already have a website? We fix your Google Business Profile."
        sub = "For local businesses in Lisbon that already have a site, but lose foot traffic to outdated hours, missing categories, or mismatched details between their website and Google Maps."
        c1_pill = "One-off"
        c1_title = "Google Profile Plus"
        c1_price = "€149"
        c1_sub = ""
        c1_items = [
            "Full cleanup of your Google Business Profile (categories, services, hours, links, and clear EN/PT description).",
            "Consistent business details across your website, Apple Business Connect, and Bing Places.",
            "Print-ready QR review card for genuine in-store reviews (no incentives) + 5 reply templates.",
            "<strong>Payment on confirmation:</strong> one-off €149 payment upon written confirmation, before implementation. Delivery within 5 working days after payment and manager access. If the profile isn't verified yet, the time starts once it is verified.",
        ]
        c1_note = "Excluded from the 25% launch offer."
        c2_pill = "Optional"
        c2_title = "Care Plus"
        c2_price = "€49"
        c2_sub = "/month"
        c2_items = [
            "Up to 60 minutes/month of email updates (2-business-day turnaround): holiday hours, photos, services, and small site or profile edits.",
            "Quarterly Google profile and holiday-hours check.",
            "No minimum term, cancel with 30 days&#39; notice. Unused minutes do not roll over.",
        ]
        tax = "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal). The official invoice-receipt (<em>fatura-recibo</em>) is issued via Portal das Finanças after payment."
        cta = "Request a written Google Profile check"
    li1 = "".join(f"<li>{x}</li>" for x in c1_items)
    li2 = "".join(f"<li>{x}</li>" for x in c2_items)
    sub2 = f'<span class="price-sub">{esc(c2_sub)}</span>' if c2_sub else ""
    return f"""
      <section class="section" id="{sec_id}">
        <p class="kicker">{esc(kicker)}</p>
        <h2>{esc(h2)}</h2>
        <p class="lede">{esc(sub)}</p>
        <div class="split">
          <article class="product pkg">
            <span class="pill">{esc(c1_pill)}</span>
            <h3>{esc(c1_title)}</h3>
            <div class="price-line"><span class="price-big">{esc(c1_price)}</span></div>
            <ul class="checks checks-sm">{li1}</ul>
            <p class="note"><em>{esc(c1_note)}</em></p>
          </article>
          <article class="product pkg">
            <span class="pill">{esc(c2_pill)}</span>
            <h3>{esc(c2_title)}</h3>
            <div class="price-line"><span class="price-big">{esc(c2_price)}</span>{sub2}</div>
            <ul class="checks checks-sm">{li2}</ul>
          </article>
        </div>
        <p class="note">{tax}</p>
        <p class="actions"><a class="btn btn-primary" href="#contacto">{esc(cta)} <span class="arrow" aria-hidden="true">→</span></a></p>
      </section>"""

def _old_home_body(lang: str, paths: dict) -> str:
    t = HOME[lang]
    benefits = "\n            ".join(f"<li>{esc(b)}</li>" for b in t["offer_benefits"])
    stats = "\n".join(
        f'<div class="stat"><div class="value" data-count>{esc(v)}</div><div class="label">{lab}</div><div class="sub">{sub}</div></div>'
        for v, lab, sub in t["stats"]
    )
    shipped = "\n".join(
        f'<div class="ledger-row" style="border-color:var(--line);color:var(--muted)"><span style="color:var(--ink-2)">{esc(txt)}</span><b style="color:var(--muted);font-size:.82rem">{esc(d)}</b></div>'
        for d, txt in t["shipped"]
    )
    rules = "\n".join(f"<li>{esc(r)}</li>" for r in t["rules"])
    cards = []
    for p in t["products"]:
        url = paths["templates"] if p["url"] == "@templates" else p["url"]
        ext = ' rel="noopener"' if url.startswith("http") else ""
        pill_cls = "pill" if p["featured"] else "pill pill-free"
        btn_cls = "btn btn-primary" if p["featured"] else "btn btn-ghost"
        cards.append(f"""
          <article class="product{" is-featured" if p["featured"] else ""}">
            <div class="product-icon">{ICON[p["icon"]]}</div>
            <span class="{pill_cls}">{esc(p["pill"])}</span>
            <h3>{esc(p["title"])}</h3>
            <p>{esc(p["text"])}</p>
            <div class="price-line"><span class="price-big">{esc(p["price"])}</span><span class="price-sub">{p["price_sub"]}</span></div>
            <div class="actions"><a class="{btn_cls}" href="{url}"{ext}>{esc(p["cta"])} <span class="arrow" aria-hidden="true">→</span></a></div>
          </article>""")
    facts = "\n".join(
        f'<article class="fact"><h3>{esc(h)}</h3><p>{esc(p)}</p></article>'
        for h, p in t["facts"]
    )
    return f"""
      <section class="home-hero">
        <div>
          <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{esc(t["eyebrow"])}</p>
          <h1>{esc(t["h1_a"])} <span class="grad">{esc(t["h1_b"])}</span></h1>
          <p class="lede">{esc(t["lede"])}</p>
          <div class="actions">
            <a class="btn btn-light" href="{paths["websites"]}#contacto">{esc(t["cta_web"])} <span class="arrow" aria-hidden="true">→</span></a>
          </div>
          <p class="hero-links"><a href="#examples">{esc(SHOWCASE[lang]["cta"])}</a></p>
          <p class="hero-note">{esc(t["hero_note"])}</p>
        </div>
        <aside class="ledger" aria-label="{esc(t["offer_title"])}">
          <div class="ledger-head"><strong>{esc(t["offer_title"])}</strong><span>{esc(t["offer_meta"])}</span></div>
          <ul class="ledger-benefits">
            {benefits}
          </ul>
          <div class="actions ledger-cta">
            <a class="btn btn-outline-light" href="{paths["websites"]}#contacto">{esc(t["offer_cta"])} <span class="arrow" aria-hidden="true">→</span></a>
          </div>
        </aside>
      </section>

{examples_section(lang, paths, "home")}
      <section class="section" id="build-in-public">
        <div class="section-head">
          <div>
            <p class="kicker">{esc(t["bip_kicker"])}</p>
            <h2>{esc(t["bip_title"])}</h2>
            <p>{esc(t["bip_text"])}</p>
          </div>
        </div>
        <div class="stats">
          {stats}
        </div>
        <div class="split" style="margin-top:1.1rem">
          <div class="panel">
            <h3>{esc(t["shipped_title"])}</h3>
            {shipped}
          </div>
          <div class="panel">
            <h3>{esc(t["rules_title"])}</h3>
            <ul style="margin:.4rem 0 0;padding-left:1.15rem;color:var(--ink-2);line-height:1.9">{rules}</ul>
          </div>
        </div>
      </section>

{process_section(lang)}
{team_section(lang)}
      <section class="section" id="products">
        <div class="section-head">
          <div>
            <p class="kicker">{esc(t["prod_kicker"])}</p>
            <h2>{esc(t["prod_title"])}</h2>
            <p>{esc(t["prod_text"])}</p>
          </div>
        </div>
        <div class="products">{''.join(cards)}
        </div>
      </section>

{case_section(lang, paths)}
      <section class="section" id="n8n">
        <div class="section-head">
          <div>
            <p class="kicker">{esc(t["n8n_kicker"])}</p>
            <h2>{esc(t["n8n_title"])}</h2>
            <p>{esc(t["n8n_text"])}</p>
          </div>
          <div class="actions" style="margin:0">
            <a class="btn btn-ghost" href="{paths["n8n"]}">{esc(t["cta1"])}</a>
            <a class="btn btn-ad" data-aff="n8n" href="https://n8n.io/">{esc(t["cta_n8n"])}</a>
          </div>
        </div>
        <p class="kicker" style="margin-top:.4rem">{esc(t["facts_title"])}</p>
        <div class="facts">{facts}</div>
        <p class="aff-state" data-aff-state="n8n"></p>
        <div class="panel" style="margin-top:1.1rem;display:flex;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap">
          <div style="max-width:44rem">
            <h3>{esc(t["dir_title"])}</h3>
            <p>{esc(t["dir_text"])}</p>
          </div>
          <a class="btn btn-ghost" href="{paths["directory"]}">{esc(t["cta2"])} <span class="arrow" aria-hidden="true">→</span></a>
        </div>
        <p class="note">{esc(t["rev"])}</p>
      </section>

{stack_section(lang)}
{faq_section(lang)}
      <section class="section">
        <div class="cta-band">
          <div>
            <h2>{esc(t["news_title"])}</h2>
            <p>{esc(t["news_text"])}</p>
          </div>
          <div class="actions">
            <a class="btn btn-light" href="{esc(SUBSCRIBE_URL)}" rel="noopener">{esc(t["news_cta"])} <span class="arrow" aria-hidden="true">→</span></a>
          </div>
        </div>
      </section>
"""


# ---------------------------------------------------------------------------
# Focused home page + shared conversion blocks (overhaul 11.12.2026)
# Only verified facts: public package prices, delivery times, revision rounds,
# Art. 53 CIVA, payment after completion, Startangebot until 31.12.2026 without
# conditions, six fictional demo sites. No invented clients, revenue or reviews.
# ---------------------------------------------------------------------------

HERO_OFFER = {
    "en": "Until 31 December 2026: 25% off Vitrine, Atelier and Maison for the first clients.",
    "de": "Bis 31. Dezember 2026: 25 % auf Vitrine, Atelier und Maison für die ersten Kunden.",
    "pt": "Até 31 de dezembro de 2026: 25% de desconto nos pacotes Vitrine, Atelier e Maison para os primeiros clientes.",
}

# Ads landing pages /websites/ + /pt/websites/: offer line states "no conditions" above the fold (Marketing 14.12.2026)
HERO_OFFER_WEB = {
    "en": HERO_OFFER["en"] + " No conditions attached.",
    "de": HERO_OFFER["de"] + " Ohne Bedingungen.",
    "pt": HERO_OFFER["pt"] + " Sem condições.",
}

FORM_PH = {
    "en": "E.g. I run a barbershop in Arroios and would like a site with services, opening hours and WhatsApp booking.",
    "de": "Z. B.: Ich habe einen Barbershop in Arroios und hätte gern eine Website mit Leistungen, Öffnungszeiten und Terminanfrage per WhatsApp.",
    "pt": "Ex.: Tenho uma barbearia em Arroios e gostava de um site com serviços, horário e marcação por WhatsApp.",
}

CONTACT_BOX = {
    "en": {"h": "How we work with you", "items": [
        ("In writing only", "Everything by email: questions, quote and review rounds. No sales calls."),
        ("Free written quote", "We reply within 24 hours with questions or a quote."),
        ("No deposit", "Payment after you approve the site. Access and files are handed over once payment is received."),
        ("Final prices", "No VAT charged – exempt under Art. 53 CIVA (Portugal)."),
        ("Introductory offer", "Until 31 December 2026, the first clients get 25% off our public website packages. No conditions attached."),
    ], "mail": "Prefer email? Write to"},
    "de": {"h": "So arbeiten wir mit dir", "items": [
        ("Nur schriftlich", "Alles per E-Mail: Rückfragen, Angebot und Korrekturrunden. Keine Werbeanrufe."),
        ("Kostenloses schriftliches Angebot", "Wir antworten innerhalb von 24 Stunden mit Rückfragen oder einem Angebot."),
        ("Keine Anzahlung", "Zahlung erst nach deiner Abnahme. Zugänge und Dateien erhältst du nach Zahlungseingang."),
        ("Endpreise", "Keine MwSt. – befreit nach Art. 53 CIVA (Portugal)."),
        ("Startangebot", "Bis 31. Dezember 2026 erhalten die ersten Kunden 25 % auf die öffentlichen Preise der Website-Pakete. Ohne Bedingungen."),
    ], "mail": "Lieber direkt per E-Mail? Schreib an"},
    "pt": {"h": "Como trabalhamos consigo", "items": [
        ("Só por escrito", "Tudo por e-mail: perguntas, orçamento e rondas de revisão. Sem telefonemas."),
        ("Orçamento gratuito por escrito", "Respondemos em 24 horas com perguntas ou um orçamento."),
        ("Sem sinal", "Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento."),
        ("Preços finais", "IVA isento ao abrigo do artigo 53.º do CIVA."),
        ("Oferta de arranque", "Até 31 de dezembro de 2026, os primeiros clientes têm 25% de desconto sobre os preços públicos dos pacotes de websites. Sem condições."),
    ], "mail": "Prefere e-mail? Escreva para"},
}


def contact_aside(lang: str) -> str:
    b = CONTACT_BOX[lang]
    items = "".join(f"<li><strong>{esc(h)}</strong><span>{esc(p)}</span></li>" for h, p in b["items"])
    return (f'<aside class="panel contact-aside" aria-label="{esc(b["h"])}"><h3>{esc(b["h"])}</h3><ul class="trust-list">{items}</ul>'
            '</aside>')


MOCK_ALT = {
    "tasca": {"en": "Desktop screenshot of the demo site Tasca do Pátio Azul (fictional tasca in Lisbon)",
              "de": "Desktop-Screenshot der Demo-Website Tasca do Pátio Azul (fiktive Tasca in Lissabon)",
              "pt": "Captura de ecrã em computador da demo Tasca do Pátio Azul (tasca fictícia em Lisboa)"},
    "barbearia": {"en": "Phone screenshot of the demo site Barbearia Navalha d'Ouro (fictional barbershop in Lisbon)",
                  "de": "Handy-Screenshot der Demo-Website Barbearia Navalha d'Ouro (fiktiver Barbershop in Lissabon)",
                  "pt": "Captura de ecrã no telemóvel da demo Barbearia Navalha d'Ouro (barbearia fictícia em Lisboa)"},
}
MOCK_CAP = {
    "en": "Real screenshots of our demo sites · fictional businesses",
    "de": "Echte Screenshots unserer Demo-Websites · fiktive Betriebe",
    "pt": "Capturas reais das nossas demos · negócios fictícios",
}


def hero_visual(lang: str, root: str) -> str:
    return (f'<figure class="device-duo">'
            f'<div class="device-desktop"><div class="dbar" aria-hidden="true"><i></i><i></i><i></i><span>Tasca do Pátio Azul · demo</span></div>'
            f'<img src="{root}img/mockups/tasca-desktop.svg" width="1200" height="750" alt="{esc(MOCK_ALT["tasca"][lang])}" decoding="async" fetchpriority="high"></div>'
            f'<div class="device-phone"><img src="{root}img/mockups/barbearia-mobile.svg" width="360" height="780" alt="{esc(MOCK_ALT["barbearia"][lang])}" decoding="async" fetchpriority="high"></div>'
            f'<figcaption>{esc(MOCK_CAP[lang])}</figcaption></figure>')


PREVIEW = {
    "en": {"kicker": "Demo previews", "h": "How a site from us looks on desktop and phone",
           "p": "Real screenshots of three of our live demo sites. The businesses are fictional and labelled as such on every page; the sites are real and you can click through them.",
           "open": "Open demo", "facts_h": "Facts you can check",
           "facts": ["Six live demo sites, each marked “Demo – fictional business”", "Public prices on this site: Vitrine from €390, Atelier from €750, Maison from €1,190, Care €29/month",
                     "Every package: mobile-first design, technical SEO, basic legal pages, no tracking unless you ask for it",
                     "Hosting on GitHub Pages with HTTPS in the first year; you own the files, and the domain is set up in your name",
                     "Your Google profile is checked at launch: name, address, hours and phone match your new site",
                     "This site sets no cookies and runs no tracking"]},
    "de": {"kicker": "Demo-Vorschau", "h": "So sieht eine Seite von uns auf Desktop und Handy aus",
           "p": "Echte Screenshots von drei unserer Live-Demo-Websites. Die Betriebe sind fiktiv und auf jeder Seite so gekennzeichnet; die Seiten sind echt und klickbar.",
           "open": "Demo öffnen", "facts_h": "Fakten, die du prüfen kannst",
           "facts": ["Sechs Live-Demo-Websites, jede als „Demo – fiktiver Betrieb“ gekennzeichnet", "Öffentliche Preise auf dieser Seite: Vitrine ab 390 €, Atelier ab 750 €, Maison ab 1.190 €, Care 29 €/Monat",
                     "Jedes Paket: mobilfreundliches Design, technisches SEO, rechtliche Grundseiten, kein Tracking, wenn du keines willst",
                     "Hosting auf GitHub Pages mit HTTPS im ersten Jahr; die Dateien gehören dir, die Domain läuft auf deinen Namen",
                     "Dein Google-Profil wird beim Launch geprüft: Name, Adresse, Zeiten und Telefon passen zur neuen Seite",
                     "Diese Seite setzt keine Cookies und hat kein Tracking"]},
    "pt": {"kicker": "Pré-visualização", "h": "Assim fica um site nosso no computador e no telemóvel",
           "p": "Capturas reais de três das nossas demos online. Os negócios são fictícios e estão assinalados como tal em cada página; os sites são reais e pode navegar neles.",
           "open": "Ver demo", "facts_h": "Factos que pode verificar",
           "facts": ["Seis demos online, cada uma assinalada como “Demo – negócio fictício”", "Preços públicos neste site: Vitrine desde 390 €, Atelier desde 750 €, Maison desde 1190 €, Care 29 €/mês",
                     "Em todos os pacotes: design pensado para o telemóvel, SEO técnico, páginas legais básicas, sem rastreio a não ser que o queira",
                     "Alojamento no GitHub Pages com HTTPS no primeiro ano; os ficheiros são seus e o domínio fica em seu nome",
                     "O seu perfil Google é verificado no lançamento: nome, morada, horário e telefone iguais aos do novo site",
                     "Este site não usa cookies nem rastreio"]},
}
PREVIEW_DEMOS = ("barbearia", "sapateiro", "cafe")


def preview_section(lang: str, paths: dict, where: str = "home") -> str:
    import demos as _d
    t = PREVIEW[lang]
    names = {slug: name for slug, name, _p in _d.DEMO_LIST}
    root = paths["root"]
    items = []
    for slug in PREVIEW_DEMOS:
        href = root + "demos/" + _d.rel(slug, lang)
        items.append(f"""
          <a class="preview-card" href="{href}">
            <span class="device-duo is-small">
              <span class="device-desktop"><span class="dbar" aria-hidden="true"><i></i><i></i><i></i></span><img src="{root}img/mockups/{slug}-desktop.svg" width="1200" height="750" loading="lazy" decoding="async" alt=""></span>
              <span class="device-phone"><img src="{root}img/mockups/{slug}-mobile.svg" width="360" height="780" loading="lazy" decoding="async" alt=""></span>
            </span>
            <span class="preview-body"><span class="pill pill-demo">Demo</span><b>{esc(names[slug])}</b><small>{esc(_d.NICHE[slug][lang])}</small><span class="text-link">{esc(t["open"])} →</span></span>
          </a>""")
    facts = "".join(f"<li>{esc(f)}</li>" for f in t["facts"])
    return f"""
      <section class="section" id="demo-previews">
        <div class="section-head"><div><p class="kicker">{esc(t["kicker"])}</p><h2>{esc(t["h"])}</h2><p>{esc(t["p"])}</p></div></div>
        <div class="preview-grid">{''.join(items)}
        </div>
        <div class="panel facts-panel"><h3>{esc(t["facts_h"])}</h3><ul class="checks">{facts}</ul></div>
      </section>"""


GUIDES = [
    ("pt", "/pt/guias/site-para-restaurante-em-lisboa/", "Site para restaurante em Lisboa: o que deve ter"),
    ("pt", "/pt/guias/site-para-barbearia-em-lisboa/", "Site para barbearia em Lisboa: o que deve ter"),
    ("pt", "/pt/guias/site-para-clinica-dentaria-em-lisboa/", "Site para clínica dentária em Lisboa: o que deve ter"),
    ("pt", "/pt/guias/site-para-oficina-automovel-em-lisboa/", "Site para oficina automóvel em Lisboa: o que deve ter"),
    ("pt", "/pt/guias/site-para-alojamento-local-em-lisboa/", "Site para alojamento local em Lisboa: o que deve ter"),
    ("pt", "/pt/guias/quanto-custa-um-site-em-portugal/", "Quanto custa um site em Portugal: preços em 2026"),
    ("pt", "/pt/guias/empresas-de-criacao-de-websites/", "Empresas de criação de websites: como comparar propostas"),
    ("pt", "/pt/guias/criacao-de-websites/", "Criação de websites: do briefing ao lançamento"),
    ("en", "/guides/small-business-website-lisbon/", "Small business website in Lisbon: what it actually needs"),
    ("en", "/guides/website-for-florist-lisbon/", "Website for a florist in Lisbon: what it actually needs"),
    ("en", "/guides/website-for-hair-salon-lisbon/", "Website for a hair salon in Lisbon: what it actually needs"),
    ("en", "/guides/website-for-restaurant-lisbon/", "Website for a restaurant in Lisbon: what it actually needs"),
    ("en", "/guides/choosing-a-web-design-agency-lisbon/", "How to choose a web design agency in Lisbon"),
    ("en", "/guides/website-design-portugal/", "Website design in Portugal: what a small business site should include"),
    ("pt", "/pt/guias/checklist-site-lisboa/", "Checklist: site e SEO local em Lisboa (31 pontos)"),
    ("en", "/guides/website-checklist-lisbon/", "Checklist: website & local SEO in Lisbon (31 points)"),
]


def footer_guides(root: str, page: str = "") -> str:
    return "".join(f'\n            <li><a href="{root}{p.lstrip("/")}" hreflang="{"pt-PT" if l == "pt" else "en"}">{esc(title.split(":")[0])} ({l.upper()})</a></li>'
                   for l, p, title in GUIDES
                   if not (page == "websites" and p == "/pt/guias/criacao-de-websites/"))


HOME2 = {
    "en": {
        "eyebrow": "Desire Agency · Lisbon · PT, EN, DE",
        "h1_a": "Fast, clean websites for small businesses", "h1_b": "in Lisbon.",
        "lede": "We build mobile-first websites for cafés, restaurants, barbershops and other local businesses in Lisbon, in Portuguese, English or German. Public prices, a written quote first, and you pay after you approve the site.",
        "cta": "Get a written quote", "cta2": "See demos →",
        "note": "Free written quote in 24 hours · Payment after you approve the site, no deposit · Demos clearly labelled as fictional",
        "price_kicker": "Prices", "price_h": "Transparent prices, final amounts",
        "price_p": "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal). Delivery times count from the complete briefing (texts, photos, logo, access).",
        "details": "Package details", "all_pkgs": "Compare all packages",
        "faq_kicker": "FAQ", "faq_h": "Questions owners ask first",
        "faq": [
            ("How much does a website cost?", "Vitrine (one page) from €390, Atelier (3–5 pages) from €750, Maison (up to 8 pages, two languages) from €1,190. Care is optional at €29/month. These are final prices: no VAT is charged, exempt under Art. 53 CIVA. Until 31 December 2026, the first clients get 25% off our public website packages."),
            ("How long does it take?", "Vitrine 5–7 working days, Atelier 10–14, Maison 14–21. Delivery counts from the complete briefing (texts, photos, logo, access), not from the first message."),
            ("Do I pay anything upfront?", "No. You get a written quote first. Payment after you approve the site. Access and files are handed over once payment is received. No deposit."),
            ("How many changes can I ask for?", "Every package includes revision rounds: 2 for Vitrine and Atelier, 3 for Maison."),
            ("Where is the site hosted, and who owns it?", "On GitHub Pages with HTTPS, included in the first year. You own the files, and the domain is set up in your name (registry fee paid by you or passed on at cost). After that, Care at €29/month is optional and can be cancelled with 30 days’ notice."),
            ("Do we need a call or a meeting?", "No. Everything happens in writing, by email: your enquiry, our questions, the quote and the review rounds. No sales calls."),
        ],
        "guides_kicker": "Guides", "guides_h": "Free guides and checklists",
        "guides_p": "Practical, plain-language guides for small businesses in Lisbon. No sign-up needed.",
        "band_h": "Tell us about your business", "band_p": "Send a short message. We reply in writing within 24 hours with questions or a free quote. No sales calls.",
        "band_cta": "Get a written quote",
    },
    "de": {
        "eyebrow": "Desire Agency · Lissabon · PT, EN, DE",
        "h1_a": "Schnelle, klare Websites für kleine Betriebe", "h1_b": "in Lissabon.",
        "lede": "Wir bauen mobilfreundliche Websites für Cafés, Restaurants, Barbershops und andere lokale Betriebe, auf Portugiesisch, Englisch oder Deutsch. Öffentliche Preise, zuerst ein schriftliches Angebot, und du zahlst erst, wenn die Seite fertig ist.",
        "cta": "Schriftliches Angebot anfragen", "cta2": "Demos ansehen →",
        "note": "Kostenloses schriftliches Angebot in 24 Stunden · Zahlung erst nach Fertigstellung, keine Anzahlung · Demos eindeutig als fiktiv gekennzeichnet",
        "price_kicker": "Preise", "price_h": "Transparente Preise, Endbeträge",
        "price_p": "Endpreise. Keine MwSt. – befreit nach Art. 53 CIVA (Portugal). Lieferzeiten ab vollständigem Briefing (Texte, Fotos, Logo, Zugänge).",
        "details": "Paket-Details", "all_pkgs": "Alle Pakete vergleichen",
        "faq_kicker": "FAQ", "faq_h": "Fragen, die Inhaber zuerst stellen",
        "faq": [
            ("Was kostet eine Website?", "Vitrine (eine Seite) ab 390 €, Atelier (3–5 Seiten) ab 750 €, Maison (bis 8 Seiten, zwei Sprachen) ab 1.190 €. Care ist optional für 29 €/Monat. Das sind Endpreise: keine MwSt., befreit nach Art. 53 CIVA. Bis 31. Dezember 2026 erhalten die ersten Kunden 25 % auf die öffentlichen Preise der Website-Pakete."),
            ("Wie lange dauert es?", "Vitrine 5–7 Werktage, Atelier 10–14, Maison 14–21. Die Lieferzeit zählt ab vollständigem Briefing (Texte, Fotos, Logo, Zugänge), nicht ab der ersten Nachricht."),
            ("Zahle ich etwas im Voraus?", "Nein. Du bekommst zuerst ein schriftliches Angebot und zahlst erst, wenn die Seite fertig ist. Keine Anzahlung."),
            ("Wie viele Änderungen sind drin?", "Jedes Paket enthält Korrekturrunden: 2 bei Vitrine und Atelier, 3 bei Maison."),
            ("Wo liegt die Seite, und wem gehört sie?", "Auf GitHub Pages mit HTTPS, im ersten Jahr inklusive. Die Dateien gehören dir, und die Domain wird auf deinen Namen eingerichtet (Registrierungsgebühr zahlst du direkt oder 1:1 weitergegeben). Danach ist Care für 29 €/Monat optional und mit 30 Tagen Vorlauf kündbar."),
            ("Brauchen wir ein Telefonat oder Treffen?", "Nein. Alles läuft schriftlich per E-Mail: deine Anfrage, unsere Rückfragen, das Angebot und die Korrekturrunden. Keine Werbeanrufe."),
        ],
        "guides_kicker": "Ratgeber", "guides_h": "Kostenlose Ratgeber und Checklisten",
        "guides_p": "Praktische Ratgeber für kleine Betriebe in Lissabon (auf Portugiesisch und Englisch). Ohne Anmeldung.",
        "band_h": "Erzähl uns von deinem Betrieb", "band_p": "Schick eine kurze Nachricht. Wir antworten schriftlich innerhalb von 24 Stunden mit Rückfragen oder einem kostenlosen Angebot. Keine Werbeanrufe.",
        "band_cta": "Schriftliches Angebot anfragen",
    },
    "pt": {
        "eyebrow": "Desire Agency · Lisboa · PT, EN, DE",
        "h1_a": "Sites rápidos e claros para pequenos negócios", "h1_b": "em Lisboa.",
        "lede": "Fazemos sites pensados para o telemóvel para cafés, restaurantes, barbearias e outros negócios locais em Lisboa, em português, inglês ou alemão. Preços públicos, orçamento por escrito primeiro, e só paga depois de aceitar o site.",
        "cta": "Pedir orçamento", "cta2": "Ver demos →",
        "note": "Orçamento gratuito por escrito em 24 horas · Pagamento após a aceitação do site pelo cliente, sem sinal · Demos claramente assinaladas como fictícias",
        "price_kicker": "Preços", "price_h": "Preços transparentes, valores finais",
        "price_p": "Preços finais. IVA isento ao abrigo do artigo 53.º do CIVA. Os prazos contam a partir do briefing completo (textos, fotografias, logótipo, acessos).",
        "details": "Detalhes do pacote", "all_pkgs": "Comparar todos os pacotes",
        "faq_kicker": "Perguntas", "faq_h": "Perguntas que os donos fazem primeiro",
        "faq": [
            ("Quanto custa um site?", "Vitrine (uma página) desde 390 €, Atelier (3–5 páginas) desde 750 €, Maison (até 8 páginas, dois idiomas) desde 1190 €. O plano Care é opcional, por 29 €/mês. São preços finais: IVA isento ao abrigo do artigo 53.º do CIVA. Até 31 de dezembro de 2026, os primeiros clientes têm 25% de desconto sobre os preços públicos dos pacotes de websites."),
            ("Quanto tempo demora?", "Vitrine 5–7 dias úteis, Atelier 10–14, Maison 14–21. O prazo conta a partir do briefing completo (textos, fotografias, logótipo, acessos), não da primeira mensagem."),
            ("Pago alguma coisa antes?", "Não. Recebe primeiro um orçamento por escrito. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal."),
            ("Quantas alterações posso pedir?", "Cada pacote inclui rondas de revisão: 2 no Vitrine e no Atelier, 3 no Maison."),
            ("Onde fica alojado o site e de quem é?", "No GitHub Pages com HTTPS, incluído no primeiro ano. Os ficheiros são seus e o domínio fica registado em seu nome (a taxa de registo é paga por si ou cobrada ao preço de custo). Depois, o plano Care (29 €/mês) é opcional e cancela-se com 30 dias de aviso."),
            ("É preciso uma chamada ou reunião?", "Não. Tudo é feito por escrito, por e-mail: o seu pedido, as nossas perguntas, o orçamento e as rondas de revisão. Sem telefonemas."),
        ],
        "guides_kicker": "Guias", "guides_h": "Guias e checklists gratuitos",
        "guides_p": "Guias práticos, em linguagem simples, para pequenos negócios em Lisboa. Sem registo.",
        "band_h": "Fale-nos do seu negócio", "band_p": "Envie uma mensagem curta. Respondemos por escrito em 24 horas com perguntas ou um orçamento gratuito. Sem telefonemas.",
        "band_cta": "Pedir orçamento",
    },
}


def home_body(lang: str, paths: dict) -> str:
    t = HOME2[lang]
    w = WEBSITES[lang]
    web = paths["websites"]
    cards = []
    for i, (name, sub, who, feats, price, monthly, delivery, revs) in enumerate(w["packages"]):
        pre = "" if monthly else f'<span class="price-from">{esc(w["from"])}</span>'
        post = f'<span class="price-sub">{esc(w["per_month"])}</span>' if monthly else ""
        meta = (f'<dl class="pkg-meta"><div><dt>{esc(w["delivery"])}</dt><dd>{esc(delivery)}</dd></div>'
                f'<div><dt>{esc(w["revisions"])}</dt><dd>{esc(revs)}</dd></div></dl>') if delivery else ""
        cards.append(f"""
          <article class="product pkg{" is-featured" if i == 1 else ""}">
            <span class="pill">{esc(sub)}</span>
            <h3>{esc(name)}</h3>
            <p>{esc(who)}</p>
            <div class="price-line">{pre}<span class="price-big">{esc(price)}</span>{post}</div>
            {meta}
            <div class="actions"><a class="btn btn-ghost" href="{web}#pkg-{name.lower()}">{esc(t["details"])} <span class="arrow" aria-hidden="true">→</span></a></div>
          </article>""")
    faq = "".join(f'<details><summary>{esc(q)}</summary><div class="faq-a"><p>{esc(a)}</p></div></details>' for q, a in t["faq"])
    gl = []
    for gl_lang, gpath, gtitle in GUIDES:
        hl = "pt-PT" if gl_lang == "pt" else "en"
        gl.append(f'<a class="guide-card" href="{paths["root"]}{gpath.lstrip("/")}" hreflang="{hl}" lang="{hl}"><span class="pill">{gl_lang.upper()}</span><b>{esc(gtitle)}</b><span class="text-link" aria-hidden="true">→</span></a>')
    return f"""
      <section class="home-hero has-visual">
        <div class="hero-copy">
          <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{esc(t["eyebrow"])}</p>
          <h1>{esc(t["h1_a"])} <span class="grad">{esc(t["h1_b"])}</span></h1>
          <p class="lede">{esc(t["lede"])}</p>
          <div class="actions">
            <a class="btn btn-light" href="{web}#contacto">{esc(t["cta"])} <span class="arrow" aria-hidden="true">→</span></a>
          </div>
          <p class="hero-links"><a href="#examples">{esc(t["cta2"])}</a></p>
          <p class="hero-note">{esc(t["note"])}</p>
          <p class="hero-offer"><a href="{web}#startangebot">{esc(HERO_OFFER[lang])}</a></p>
        </div>
        {hero_visual(lang, paths["root"])}
      </section>

      <section class="section" id="precos">
        <div class="section-head"><div><p class="kicker">{esc(t["price_kicker"])}</p><h2>{esc(t["price_h"])}</h2><p>{esc(t["price_p"])}</p></div>
          <div class="actions" style="margin:0"><a class="btn btn-ghost" href="{web}">{esc(t["all_pkgs"])} <span class="arrow" aria-hidden="true">→</span></a></div></div>
        <div class="products products-4">{''.join(cards)}
        </div>
        <aside class="intro-offer" id="startangebot">
          <h2>{esc(w["offer_title"])}</h2>
          <p>{esc(w["offer_body"])}</p>
          <p class="actions"><a class="btn btn-ghost" href="{web}#contacto">{esc(w["offer_cta"])} <span class="arrow" aria-hidden="true">→</span></a></p>
        </aside>
      </section>
{examples_section(lang, paths, "home")}
{preview_section(lang, paths, "home")}
{process_section(lang)}
      <section class="section" id="faq">
        <div class="section-head"><div><p class="kicker">{esc(t["faq_kicker"])}</p><h2>{esc(t["faq_h"])}</h2></div></div>
        <div class="faq">{faq}</div>
      </section>
      <section class="section" id="guias">
        <div class="section-head"><div><p class="kicker">{esc(t["guides_kicker"])}</p><h2>{esc(t["guides_h"])}</h2><p>{esc(t["guides_p"])}</p></div></div>
        <div class="guide-grid">{''.join(gl)}</div>
      </section>
      <section class="section">
        <div class="cta-band">
          <div>
            <h2>{esc(t["band_h"])}</h2>
            <p>{esc(t["band_p"])}</p>
          </div>
          <div class="actions">
            <a class="btn btn-light" href="{web}#contacto">{esc(t["band_cta"])} <span class="arrow" aria-hidden="true">→</span></a>
          </div>
        </div>
      </section>
"""


def home_faq_jsonld(lang: str) -> str:
    import json as _json
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME2[lang]["faq"]]}
    return '  <script type="application/ld+json">' + _json.dumps(ld, ensure_ascii=False) + "</script>\n"


ARTICLE = {
    "en": {
        "title": "Why we recommend n8n — honest, sourced",
        "description": "Why we recommend n8n for most self-hosting and execution-based workflows, and when Make can still be the more practical first step. Sources checked 18 November 2026.",
        "h1": "Why we recommend n8n — honestly, with sources",
        "intro": (
            "This article is an honest, sourced recommendation of n8n. There are no active affiliate links on this site at the moment; "
            "product buttons go to the official vendor pages. This page may contain affiliate links in the future; those will be labelled "
            "<strong>#ad / Anzeige</strong>. This is a sourced tool recommendation, not financial advice."
        ),
        "context": "It is about tools that connect recurring workflows between apps, or that build agent workflows.",
        "s1": "The recommendation in one sentence",
        "p1": (
            "<strong>For most cases that matter in this project — being able to self-host, choosing where data lives, "
            "and paying for complete workflow runs rather than every step — we recommend n8n.</strong> "
            "Make remains a serious alternative if you want to start without your own server and prefer a credits model with a free plan. "
            "A blanket claim that “n8n is always cheaper” is not substantiated."
        ),
        "s2": "Why n8n",
        "why": [
            (
                "<strong>Pricing model:</strong> In the cloud, n8n bills by monthly workflow executions, regardless of complexity. "
                "A run counts as one execution even if the workflow has many steps. According to the pricing page (billed annually): "
                "Starter €20/month, Pro €50/month, Business €667/month, Enterprise on request. All plans include, according to the vendor, "
                "unlimited users, workflows and integrations. Monthly billing exists according to the documentation and is more expensive; "
                "the monthly amounts were not stated as figures on the public pricing page, so they are not stated here either."
            ),
            (
                "<strong>Self-hosting:</strong> The Community Edition for self-hosting is free on GitHub. Paid Business/Enterprise options "
                "also exist with self-hosting. If you run the server yourself, you decide where the data lives."
            ),
            (
                "<strong>Cloud data location:</strong> For hosted cloud plans, n8n names Frankfurt (EU) as the storage location."
            ),
            (
                "<strong>Trial:</strong> 14 days, according to n8n, without a credit card on the pricing page."
            ),
        ],
        "why_end": "That fits the typical decision in this project better than a purely hosted credits model.",
        "s3": "Where Make can honestly be a better fit",
        "make": (
            "Make is a hosted, visual platform and bills in credits per action. Most actions use 1 credit, some AI features use more. "
            "Unused credits expire at the end of the period. If you run out of credits, scenarios stop until credits are available again."
        ),
        "make2": (
            "On the free plan, Make states 1,000 credits per month. Prices for paid plans were not reliably readable when the official "
            "pricing page was retrieved; they are therefore not listed here."
        ),
        "make3": (
            "<strong>If you want to start quickly without your own server</strong> and need a free entry allowance, Make can be the more practical first step. "
            "Whether Make or n8n is cheaper for the same flow depends on how many steps a flow has and how often it runs. "
            "That cannot be predicted in euros in general."
        ),
        "s4": "What this recommendation is not",
        "not_list": [
            "Not evidence that an affiliate link or a subscription will pay off for you.",
            "Not “always n8n, never Make”.",
            "Not a comparison of the user interface as a taste judgement without a source.",
        ],
        "s5": "Affiliate programmes — official terms, for context",
        "aff_intro": "Both vendors have an official partner programme. The rates below are the vendors’ published figures.",
        "th": ("", "n8n", "Make"),
        "rows": [
            ("Commission", "30% of net cloud revenue", "35% of subscription payments"),
            (
                "Duration",
                "12 months",
                "12 months (one FAQ on the same page says 24 months; that contradiction remains)",
            ),
            (
                "Payout",
                "PayPal, monthly, from €100",
                "Wise, from 3 paying users and $100, 2–3 weeks after a request",
            ),
            (
                "Particulars",
                "Cloud referrals only; net basis, because customers pay including tax",
                "No retroactive attribution without a link; the “Make” brand in ads only with written consent",
            ),
        ],
        "aff_note": (
            "If this article later appears with partner links, the links belong here and stay labelled <strong>#ad / Anzeige</strong>."
        ),
        "see_n8n": "See n8n",
        "see_make": "See Make",
        "passive": (
            "Make advertises its programme page with “passive income”. That is a marketing phrase, not evidence that money arrives without ongoing work. "
            "We describe the official terms; we do not treat them as a personal earnings forecast."
        ),
        "s6": "A practical start (no account is created for you here)",
        "steps": [
            "Write down your own flow in steps (trigger, how often, which apps, whether data should stay in the EU).",
            "Think through the same flow once as an n8n execution and once as a Make credit chain.",
            "Check the current official pricing pages; figures in this article apply to 18 November 2026 and can change.",
            "Only then create an account — that is your decision, not part of this article. If you follow our recommendation, start with n8n (cloud or Community Edition).",
        ],
        "s7": "Sources",
        "sources_note": "Full table and open points are documented in the internal source pack (programme table and sources file, 18 November 2026).",
    },
    "de": {
        "title": "Warum wir n8n empfehlen — ehrlich, mit Quellen",
        "description": "Warum wir n8n für die meisten Fälle mit Selbst-Hosting und Abrechnung nach Workflow-Läufen empfehlen, und wann Make der praktischere erste Schritt sein kann. Quellenstand 18.11.2026.",
        "h1": "Warum wir n8n empfehlen — ehrlich, mit Quellen",
        "intro": (
            "Dieser Text ist eine ehrliche, quellenbelegte Empfehlung für n8n. Auf dieser Seite sind derzeit keine Affiliate-Links aktiv; "
            "die Produkt-Buttons führen auf die offiziellen Anbieterseiten. Diese Seite kann in Zukunft Affiliate-Links enthalten; "
            "diese werden als <strong>#ad / Anzeige</strong> gekennzeichnet. Das ist eine quellenbelegte Tool-Empfehlung, keine Finanzberatung."
        ),
        "context": "Es geht um Werkzeuge, mit denen man wiederkehrende Abläufe zwischen Apps verbindet oder Agenten-Workflows baut.",
        "s1": "Empfehlung in einem Satz",
        "p1": (
            "<strong>Für die meisten Fälle, die in diesem Projekt zählen — selbst hosten können, Datenort festlegen, "
            "nach ganzen Workflow-Läufen statt nach jedem Schritt zahlen — empfehlen wir n8n.</strong> "
            "Make bleibt eine seriöse Alternative, wenn ihr ohne eigenen Server starten und ein Credits-Modell mit Free-Plan wollt. "
            "Eine pauschale Aussage „n8n ist immer günstiger“ ist nicht belegt."
        ),
        "s2": "Warum n8n",
        "why": [
            (
                "<strong>Preismodell:</strong> n8n berechnet in der Cloud nach monatlichen Workflow-Executions, unabhängig von der Komplexität. "
                "Ein Lauf zählt als eine Execution, auch wenn der Workflow viele Schritte hat. Laut Preisseite (jährlich abgerechnet): "
                "Starter 20 €/Monat, Pro 50 €/Monat, Business 667 €/Monat, Enterprise auf Anfrage. Alle Pläne enthalten laut Anbieter "
                "unbegrenzt Nutzer, Workflows und Integrationen. Monatliche Abrechnung gibt es laut Dokumentation und ist teurer; "
                "die monatlichen Beträge standen auf der öffentlichen Preisseite nicht als Zahl und stehen deshalb auch hier nicht."
            ),
            (
                "<strong>Self-Hosting:</strong> Die Community Edition zum Selbst-Hosten ist kostenlos auf GitHub. Bezahlte Business-/Enterprise-Optionen "
                "gibt es ebenfalls mit Self-Hosting. Wer den Server selbst betreibt, legt den Datenort selbst fest."
            ),
            (
                "<strong>Cloud-Datenort:</strong> Für die gehosteten Cloud-Pläne nennt n8n Frankfurt (EU) als Speicherort."
            ),
            (
                "<strong>Test:</strong> 14 Tage, laut n8n ohne Kreditkarte auf der Preisseite."
            ),
        ],
        "why_end": "Das trifft die typische Entscheidung in diesem Projekt besser als ein rein gehostetes Credits-Modell.",
        "s3": "Wo Make ehrlicherweise besser passen kann",
        "make": (
            "Make ist eine gehostete, visuelle Plattform und rechnet in Credits je Aktion. Die meisten Aktionen verbrauchen 1 Credit, einige KI-Funktionen mehr. "
            "Unbenutzte Credits verfallen zum Periodenende. Wer keine Credits mehr hat, dessen Szenarien laufen nicht weiter, bis wieder Credits da sind."
        ),
        "make2": (
            "Im Free-Plan nennt Make 1.000 Credits pro Monat. Die Preise der Bezahlpläne waren beim Abruf der offiziellen Preisseite nicht zuverlässig ablesbar; "
            "sie stehen deshalb hier nicht."
        ),
        "make3": (
            "<strong>Wenn ihr schnell ohne eigenen Server starten wollt</strong> und ein kostenloses Einstiegskontingent braucht, kann Make der praktischere erste Schritt sein. "
            "Ob Make oder n8n für denselben Ablauf günstiger ist, hängt davon ab, wie viele Schritte ein Ablauf hat und wie oft er läuft. "
            "Das lässt sich nicht allgemein in Euro vorhersagen."
        ),
        "s4": "Was diese Empfehlung nicht ist",
        "not_list": [
            "Kein Beleg, dass sich ein Affiliate-Link oder ein Abo für euch rechnet.",
            "Kein „immer n8n, nie Make“.",
            "Kein Vergleich der Benutzeroberfläche als Geschmacksurteil ohne Quelle.",
        ],
        "s5": "Affiliate-Programme — offizielle Konditionen, zur Einordnung",
        "aff_intro": "Beide Anbieter haben ein offizielles Partnerprogramm. Die Sätze unten sind die der Anbieter, kein eigener Umsatz.",
        "th": ("", "n8n", "Make"),
        "rows": [
            ("Provision", "30 % der Netto-Cloud-Einnahmen", "35 % der Abo-Zahlungen"),
            (
                "Dauer",
                "12 Monate",
                "12 Monate (eine FAQ auf derselben Seite nennt 24 Monate, das bleibt ein Widerspruch)",
            ),
            (
                "Auszahlung",
                "PayPal, monatlich, ab 100 €",
                "Wise, ab 3 zahlenden Nutzerinnen oder Nutzern und 100 $, 2–3 Wochen nach Anforderung",
            ),
            (
                "Besonderheit",
                "Nur Cloud-Empfehlungen; Nettobasis, weil Kundinnen und Kunden inklusive Steuern zahlen",
                "Keine nachträgliche Zuordnung ohne Link; Marke „Make“ in Anzeigen nur mit schriftlicher Zustimmung",
            ),
        ],
        "aff_note": (
            "Wenn dieser Text später mit Partnerschaftslinks erscheint, gehören die Links hierher und bleiben als <strong>#ad / Anzeige</strong> gekennzeichnet."
        ),
        "see_n8n": "n8n ansehen",
        "see_make": "Make ansehen",
        "passive": (
            "Make wirbt auf der Programmseite mit „passive income“. Das ist eine Werbeformel, kein Beleg dafür, dass ohne laufende Arbeit Geld fließt. "
            "Wir geben die offiziellen Konditionen wieder und machen daraus keine eigene Ertragsprognose."
        ),
        "s6": "Praktischer Einstieg (ohne Kontozwang in diesem Text)",
        "steps": [
            "Den eigenen Ablauf in Schritten aufschreiben (Auslöser, wie oft, welche Apps, ob Daten die EU nicht verlassen sollen).",
            "Denselben Ablauf einmal als n8n-Execution und einmal als Make-Credit-Kette denken.",
            "Die aktuellen offiziellen Preisseiten prüfen; Angaben in diesem Text gelten für den 18.11.2026 und können sich ändern.",
            "Erst danach ein Konto anlegen — das ist eure Entscheidung, nicht Teil dieses Textes. Wer unserer Empfehlung folgt, beginnt bei n8n (Cloud oder Community Edition).",
        ],
        "s7": "Quellen",
        "sources_note": "Ausführliche Tabelle und offene Punkte liegen im internen Quellenpaket (Programmtabelle und Quellendatei, 18.11.2026).",
    },
}

SOURCES = [
    ("https://n8n.io/affiliates/", "n8n.io/affiliates"),
    ("https://n8n.io/pricing/", "n8n.io/pricing"),
    ("https://docs.n8n.io/deploy/use-n8n-cloud/start-your-free-trial", "n8n Cloud trial docs"),
    ("https://www.make.com/affiliate/", "make.com/affiliate"),
    ("https://www.make.com/en/pricing", "make.com/en/pricing"),
]


def article_body(lang: str) -> str:
    t = ARTICLE[lang]
    why = "".join(f"<li>{item}</li>" for item in t["why"])
    nots = "".join(f"<li>{esc(item)}</li>" for item in t["not_list"])
    steps = "".join(f"<li>{esc(item)}</li>" for item in t["steps"])
    rows = "".join(
        f"<tr><th>{esc(a)}</th><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in t["rows"]
    )
    src = "".join(f'<li><a href="{esc(u)}" rel="noopener noreferrer">{esc(l)}</a></li>' for u, l in SOURCES)
    return f"""
      <article>
        <h1>{esc(t["h1"])}</h1>
        <p>{t["intro"]}</p>
        <p>{esc(t["context"])}</p>
        <h2>{esc(t["s1"])}</h2>
        <p>{t["p1"]}</p>
        <h2>{esc(t["s2"])}</h2>
        <ul>{why}</ul>
        <p>{esc(t["why_end"])}</p>
        <h2>{esc(t["s3"])}</h2>
        <p>{esc(t["make"])}</p>
        <p>{esc(t["make2"])}</p>
        <p>{t["make3"]}</p>
        <h2>{esc(t["s4"])}</h2>
        <ul>{nots}</ul>
        <h2>{esc(t["s5"])}</h2>
        <p>{esc(t["aff_intro"])}</p>
        <div class="table-wrap">
          <table>
            <thead><tr><th>{esc(t["th"][0]) or T3(lang, "Field", "Feld", "Campo")}</th><th>{esc(t["th"][1])}</th><th>{esc(t["th"][2])}</th></tr></thead>
            <tbody>{rows}</tbody>
          </table>
        </div>
        <p>{t["aff_note"]}</p>
        <div class="actions">
          <a class="btn btn-ad" data-aff="n8n" href="https://n8n.io/">{esc(t["see_n8n"])}</a>
          <a class="btn btn-ghost" data-aff="make" href="https://www.make.com/">{esc(t["see_make"])}</a>
        </div>
        <p class="aff-state" data-aff-state="n8n"></p>
        <p class="aff-state" data-aff-state="make"></p>
        <p>{esc(t["passive"])}</p>
        <h2>{esc(t["s6"])}</h2>
        <ol>{steps}</ol>
        <h2>{esc(t["s7"])}</h2>
        <ul>{src}</ul>
        <p class="note">{esc(t["sources_note"])}</p>
      </article>
"""


DIR = {
    "en": {
        "title": "Automation and AI-agent tools — sourced directory",
        "description": f"A sourced directory of {N_TOOLS} automation and AI-agent tools. Prices from official public pages dated {PRUEF_EN}.",
        "h1": "Directory of automation and AI-agent tools",
        "lede": (
            f"Sources checked on {PRUEF_EN}. {N_TOOLS} entries, n8n first. "
            "There are no active affiliate links at the moment. This page may contain affiliate links in the future; "
            "those will be labelled #ad / Anzeige. "
            "Where a figure was not reliably readable, it is marked unknown."
        ),
        "search": "Search tools",
        "all": "All",
        "automation": "Automation",
        "ai": "AI agents",
        "recommended": "Recommended",
        "price": "Price (official page)",
        "aff": "Affiliate",
        "yes": "Yes",
        "no": "Not substantiated",
        "official": "Official site",
        "pricing": "Pricing",
        "programme": "Programme page",
        "see": "See {name}",
        "empty": "No tools match this filter.",
        "note": "Prices can change. Check the official page before you buy.",
        "machine": "A machine-readable copy of this directory is at /tools.json. A short site map for language models is at /llms.txt.",
    },
    "de": {
        "title": "Automatisierungs- und KI-Agenten-Tools — quellenbelegtes Verzeichnis",
        "description": f"Quellenbelegtes Verzeichnis mit {N_TOOLS} Automatisierungs- und KI-Agenten-Tools. Preise aus offiziellen öffentlichen Seiten vom {PRUEF}.",
        "h1": "Verzeichnis für Automatisierungs- und KI-Agenten-Tools",
        "lede": (
            f"Quellenstand: {PRUEF}. {N_TOOLS} Einträge, n8n zuerst. "
            "Derzeit sind keine Affiliate-Links aktiv. Diese Seite kann in Zukunft Affiliate-Links enthalten; "
            "diese werden als #ad / Anzeige gekennzeichnet. "
            "Wo ein Betrag nicht zuverlässig ablesbar war, steht unbekannt."
        ),
        "search": "Tools durchsuchen",
        "all": "Alle",
        "automation": "Automatisierung",
        "ai": "KI-Agenten",
        "recommended": "Empfehlung",
        "price": "Preis (offizielle Seite)",
        "aff": "Affiliate",
        "yes": "Ja",
        "no": "Nicht belegt",
        "official": "Offizielle Seite",
        "pricing": "Preise",
        "programme": "Programmseite",
        "see": "{name} ansehen",
        "empty": "Kein Eintrag passt zu diesem Filter.",
        "note": "Preise können sich ändern. Vor einem Kauf die offizielle Seite prüfen.",
        "machine": "Eine maschinenlesbare Fassung dieses Verzeichnisses liegt unter /tools.json. Eine kurze Seitenübersicht für Sprachmodelle liegt unter /llms.txt.",
    },
}


def directory_body(lang: str) -> str:
    t = DIR[lang]
    cards = []
    for i, raw in enumerate(TOOLS["tools"], 1):
        item = tool_view(raw, lang)
        featured = item["id"] == "n8n"
        group = group_of(raw)
        search = " ".join(
            [
                item["name"],
                item["kategorie"],
                item["kurz"],
                item["preis"],
                item.get("affiliate_detail") or "",
            ]
        )
        st_cls = status_class(item.get("preis_status") or "")
        aff = item.get("affiliate") is True
        aff_label = t["yes"] if aff else t["no"]
        rec = (
            f'<span class="badge badge-rec">{esc(t["recommended"])}</span>'
            if featured
            else ""
        )
        links = [
            f'<a href="{esc(item["url"])}" rel="noopener noreferrer">{esc(t["official"])}</a>',
            f'<a href="{esc(item["preis_quelle"])}" rel="noopener noreferrer">{esc(t["pricing"])}</a>',
        ]
        if item.get("affiliate_quelle"):
            links.append(
                f'<a href="{esc(item["affiliate_quelle"])}" rel="noopener noreferrer">{esc(t["programme"])}</a>'
            )
        if item["id"] in ("n8n", "make"):
            label = t["see"].format(name=item["name"])
            links.insert(
                0,
                f'<a class="btn btn-ad" data-aff="{esc(item["id"])}" href="{esc(item["url"])}">{esc(label)}</a>',
            )
        state = (
            f'<p class="aff-state" data-aff-state="{esc(item["id"])}"></p>'
            if item["id"] in ("n8n", "make")
            else ""
        )
        cards.append(
            f"""
        <article class="card{" featured" if featured else ""}" id="{esc(item["id"])}" data-group="{esc(group)}" data-search="{esc(search)}">
          <div class="card-top">
            <div>
              <h2>{esc(item["name"])}</h2>
              <div class="cat">{esc(item["kategorie"])}</div>
            </div>
            <div>{rec}<span class="badge {st_cls}">{esc(item["preis_status"])}</span></div>
          </div>
          <p>{esc(item["kurz"])}</p>
          <p class="price"><strong>{esc(t["price"])}:</strong> {esc(item["preis"])}</p>
          <p class="aff-detail"><strong>{esc(t["aff"])}:</strong> {esc(aff_label)}. {esc(item.get("affiliate_detail") or "")}</p>
          {state}
          <p class="card-links">{" ".join(links)}</p>
        </article>"""
        )
    return f"""
      <header class="hero">
        <h1 class="page-title">{esc(t["h1"])}</h1>
        <p class="lede">{esc(t["lede"])}</p>
      </header>
      <div class="toolbar">
        <label class="visually-hidden" for="tool-search" style="position:absolute;left:-9999px">{esc(t["search"])}</label>
        <input class="search" id="tool-search" type="search" placeholder="{esc(t["search"])}" autocomplete="off">
        <div class="chips" role="group">
          <button type="button" class="chip" data-group="all" aria-pressed="true">{esc(t["all"])}</button>
          <button type="button" class="chip" data-group="automation" aria-pressed="false">{esc(t["automation"])}</button>
          <button type="button" class="chip" data-group="ai" aria-pressed="false">{esc(t["ai"])}</button>
        </div>
      </div>
      <div class="cards" id="tool-grid">
        {''.join(cards)}
      </div>
      <p class="empty" id="no-results">{esc(t["empty"])}</p>
      <p class="note">{esc(t["note"])}</p>
      <p class="note">{esc(t["machine"])}</p>
"""


LEGAL = {
    "en": {
        "title": "Legal notice / Impressum — Desire Agency",
        "description": "Legal notice and contact details for Desire Agency.",
        "h1": "Legal notice / Impressum",
        "lead": "Operator information for this website.",
        "fields": [
            ("Operator / responsible person", "Saveliy Soroka"),
            ("Address", "Av. Dom João II 36, 1998-017 Lisboa, Portugal"),
            ("Email / contact", "desire.studio.agency@gmail.com"),
            ("VAT ID, if required", "Not provided"),
        ],
        "status": (
            f"Product buttons on the n8n recommendation go to the official n8n site "
            f"(there are no active affiliate links). "
            f"Source date for prices: {PRUEF_EN}."
        ),
        "ad": (
            "Some links on this site may be affiliate links. Those are labelled #ad / Anzeige. "
            "There are currently no active affiliate links."
        ),
        "privacy": (
            "Privacy: this is a static website. We do not use cookies, tracking pixels or analytics, "
            "and we do not collect personal data through this site, except the optional contact form described below. The directory search runs only in your browser. "
            "Links to vendor sites lead directly to those providers. "
            "Exception: if you use the contact form on the Websites pages or the English landing pages under /en/, your name, email and message are delivered to our inbox by Cloudflare. "
            "We use them only to answer your enquiry."
        ),
    },
    "de": {
        "title": "Impressum / Kontakt — Desire Agency",
        "description": "Impressum und Kontaktdaten von Desire Agency.",
        "h1": "Impressum / Kontakt",
        "lead": "Anbieterinformationen für diese Website.",
        "fields": [
            ("Anbieter / verantwortliche Person", "Saveliy Soroka"),
            ("Anschrift", "Av. Dom João II 36, 1998-017 Lisboa, Portugal"),
            ("E-Mail / Kontakt", "desire.studio.agency@gmail.com"),
            ("USt-IdNr., falls erforderlich", "Nicht angegeben"),
        ],
        "status": (
            f"Die Produkt-Buttons auf der n8n-Empfehlung führen auf die offizielle n8n-Seite "
            f"(es sind keine Affiliate-Links aktiv). "
            f"Quellenstand der Preise: {PRUEF}."
        ),
        "ad": (
            "Einige Links auf dieser Website können Affiliate-Links sein. Diese werden als #ad / Anzeige gekennzeichnet. "
            "Derzeit sind keine Affiliate-Links aktiv."
        ),
        "privacy": (
            "Datenschutz: Dies ist eine statische Website. Wir verwenden keine Cookies, Tracking-Pixel oder Analysedienste "
            "und erheben über diese Seite keine personenbezogenen Daten, außer über das unten beschriebene freiwillige Kontaktformular. Die Suche im Verzeichnis läuft nur in Ihrem Browser. "
            "Links zu Anbieterseiten führen unmittelbar dorthin. "
            "Ausnahme: Wenn Sie das Kontaktformular auf den Websites-Seiten nutzen, werden Name, E-Mail und Nachricht über Cloudflare an unser Postfach zugestellt. "
            "Wir nutzen diese Angaben nur zur Beantwortung Ihrer Anfrage."
        ),
    },
}


CHATBOT_PRIVACY = {
    "en": (
        "Chatbot demo",
        "For the chatbot demo at /demo/chatbot/, the question text you enter is sent to Cloudflare, Inc. (Workers AI) to generate the answer. "
        "Cloudflare, Inc. acts as a processor for this question text. "
        "The chat is not stored; only an anonymised daily counter is kept.",
    ),
    "de": (
        "Chatbot-Demo",
        "Bei der Chatbot-Demo unter /demo/chatbot/ wird der eingegebene Fragetext an Cloudflare, Inc. (Workers AI) gesendet, um die Antwort zu erzeugen. "
        "Cloudflare, Inc. ist dabei Auftragsverarbeiter für diesen Fragetext. "
        "Der Chat wird nicht gespeichert, nur ein anonymisierter Tageszähler.",
    ),
    "pt": (
        "Demo do chatbot",
        "Na demo do chatbot em /demo/chatbot/, o texto da pergunta que introduz é enviado à Cloudflare, Inc. (Workers AI) para gerar a resposta. "
        "A Cloudflare, Inc. é subcontratante para esse texto da pergunta. "
        "A conversa não é guardada, apenas um contador diário anónimo.",
    ),
}


def _legal_chatbot(lang: str) -> str:
    h, p = CHATBOT_PRIVACY.get(lang, CHATBOT_PRIVACY["en"])
    return f"\n      <h3>{esc(h)}</h3>\n      <p>{esc(p)}</p>"


def _legal_field(k: str, v: str) -> str:
    if v.endswith("@gmail.com") or (v.count("@") == 1 and " " not in v):
        return f'<dt>{esc(k)}</dt><dd><a href="mailto:{esc(v)}">{esc(v)}</a></dd>'
    return f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>"


def legal_body(lang: str) -> str:
    t = LEGAL[lang]
    fields = "".join(_legal_field(k, v) for k, v in t["fields"])
    return f"""
      <div class="legal">
      <h1 class="page-title">{esc(t["h1"])}</h1>
      <p class="lede">{esc(t["lead"])}</p>
      <dl class="placeholder-box">{fields}</dl>
      <p>{esc(t["status"])}</p>
      <p>{esc(t["ad"])}</p>
      <h2>{T3(lang, "Privacy", "Datenschutz", "Privacidade")}</h2>
      <p>{esc(t["privacy"])}</p>{_legal_chatbot(lang)}
      </div>
"""


TEMPLATES_PAGE = {
    "title": "Free n8n templates — Desire Agency",
    "description": "Three free n8n workflow templates: a daily RSS digest email, a form that writes to Google Sheets, and a website uptime alert. Credentials in the files are placeholders.",
}

TEMPLATES = [
    {
        "id": "rss-daily-digest-email",
        "title": "RSS to daily digest email",
        "summary": "Once a day (default 07:00 in the n8n instance timezone, set here to Europe/Lisbon), the workflow reads an RSS feed, builds an HTML list of up to 20 items, and emails the digest.",
        "file": "rss-daily-digest-email/workflow.json",
        "steps": [
            "In n8n: … → Import from File (or Add workflow → Import) and choose workflow.json.",
            "Open Read RSS feed and replace https://example.com/feed.xml with your feed URL. Use the same URL in the Code node if you want it printed in the email (feedUrl).",
            "In n8n, create an SMTP credential (your mailbox provider). Open Send digest email, remove the placeholder credential, and attach yours.",
            "Set From and To. Change the schedule in Every day at 07:00 if needed (the time follows the workflow timezone under Settings).",
            "Click Test workflow, confirm the email, then Activate. Leave it inactive until the test works.",
        ],
        "notes": [
            "The Code node escapes titles and links before building HTML.",
            "An empty feed still sends a short “no items” email so a silent failure is easier to notice.",
            "Required n8n nodes are built-in: Schedule Trigger, RSS Read, Code, Send Email.",
        ],
        "credentials": "SMTP account (placeholder)",
    },
    {
        "id": "form-to-google-sheet-notification",
        "title": "Form to Google Sheet and notification",
        "summary": "An n8n form collects Name, Email and Message. Each submission is appended to a Google Sheet, then a notification email is sent.",
        "file": "form-to-google-sheet-notification/workflow.json",
        "steps": [
            "In Google Sheets, create a spreadsheet with a tab named Submissions.",
            "In row 1, add the headers exactly: submitted_at, name, email, message.",
            "Copy the spreadsheet ID from the URL (https://docs.google.com/spreadsheets/d/<ID>/edit).",
            "In n8n: … → Import from File and choose workflow.json.",
            "Open Append to Google Sheet, replace PLACEHOLDER_SPREADSHEET_ID with your ID, and attach a Google Sheets OAuth2 credential you created in n8n (the Google account must have access to the spreadsheet).",
            "Create an SMTP credential, attach it to Send notification email, and set From and To.",
            "Open Contact form, save the workflow, and copy the form URL n8n shows. Submit a test entry. Check the sheet and the inbox, then Activate.",
        ],
        "notes": [
            "Form field labels (Name, Email, Message) must match the expressions in the Sheet and email nodes. Rename them in both places if you change the form.",
            "The form path slug is contact-form (under the Form Trigger options). Change it if you already use that path.",
            "Required n8n nodes are built-in: Form Trigger, Google Sheets, Send Email.",
        ],
        "credentials": "Google Sheets account (placeholder) and SMTP account (placeholder)",
    },
    {
        "id": "website-uptime-check-alert",
        "title": "Website uptime check to alert",
        "summary": "Every 5 minutes the workflow requests a URL. If the HTTP status is not 200, or no status is returned (timeout or network error), it waits 60 seconds and requests the URL again. An alert email is sent only if the second check also fails. A successful 200 on either check does not send mail.",
        "file": "website-uptime-check-alert/workflow.json",
        "steps": [
            "In n8n: … → Import from File and choose workflow.json.",
            "Open Request website and Retry request website and replace https://example.com/ with the URL to check in both nodes. Also replace that URL in the subject and body of Send down alert.",
            "Create an SMTP credential in n8n, attach it to Send down alert (remove the placeholder), and set From and To.",
            "The default retry wait is 60 seconds. To change it, open the Wait 60 seconds node and edit Amount and Unit.",
            "Optionally change the interval in Every 5 minutes, the 10-second timeout, or the If conditions if you want to accept other 2xx codes.",
            "Run a test against a URL you control (or temporarily point it at a path that returns 404) to see the wait and the alert, then point it at the real URL and Activate.",
        ],
        "notes": [
            "After the first failed check, the workflow waits 60 seconds and requests the URL again. The alert is sent only if that second check also fails (status other than 200, or a missing status).",
            "The HTTP nodes use “full response”, “never error”, and onError: continueRegularOutput, so a 4xx/5xx or a failed request can be evaluated instead of stopping the workflow.",
            "This is a simple local check, not a hosted monitoring service. It will not run while n8n is stopped, and it does not measure uptime percentages.",
            "Required n8n nodes are built-in: Schedule Trigger, HTTP Request, If, Wait, Send Email.",
        ],
        "credentials": "SMTP account (placeholder)",
    },
]


import i18n_de_extra
import i18n_pt

_PT = i18n_pt.make(N_TOOLS, GUIDE_EARLY_URL, JOURNAL_URL)
for _name in ("HOME", "TEAM", "FAQ", "PROCESS", "ARTICLE", "DIR", "LEGAL"):
    globals()[_name]["pt"] = _PT[_name]
STACK["pt"] = _PT["STACK"]
STACK_DESC = {**i18n_de_extra.STACK_DESC, "pt": _PT["STACK"]["items"]}
TEMPLATES_PAGES = {"en": TEMPLATES_PAGE, "de": i18n_de_extra.TEMPLATES_PAGE, "pt": _PT["TEMPLATES_PAGE"]}
TEMPLATES_TR = {"de": i18n_de_extra.TEMPLATES, "pt": _PT["TEMPLATES"]}

TPL_UI = {
    "en": {
        "h1": "Three free n8n templates",
        "lede": "Small starting points you can import into your own n8n, test, and only then turn on. They are free. The JSON files contain no real passwords, keys or accounts — only placeholders you replace with your own.",
        "intro": "In n8n, use <strong>… → Import from File</strong> and choose the <code>workflow.json</code> for the template you want. Follow the setup steps below. Leave the workflow inactive until a test run works.",
        "download": "Download workflow.json", "copy": "Copy file link", "setup": "Setup", "good": "Good to know",
        "cred": "Credentials in this file are placeholders: {c}. Attach your own credentials in n8n before you activate the workflow.",
        "news_h": "Get the build log",
        "news_p": "We write about the websites, templates and tools we are building in Lisbon in the Desire Agency newsletter.",
    },
    "de": {
        "h1": "Drei kostenlose n8n-Vorlagen",
        "lede": "Kleine Startpunkte, die du in dein eigenes n8n importieren, testen und erst dann einschalten kannst. Sie sind kostenlos. Die JSON-Dateien enthalten keine echten Passwörter, Schlüssel oder Konten — nur Platzhalter, die du durch deine eigenen Angaben ersetzt.",
        "intro": "In n8n wählst du <strong>… → Import from File</strong> und die <code>workflow.json</code> der gewünschten Vorlage. Folge den Einrichtungsschritten unten. Lass den Workflow inaktiv, bis ein Testlauf funktioniert.",
        "download": "workflow.json herunterladen", "copy": "Dateilink kopieren", "setup": "Einrichtung", "good": "Gut zu wissen",
        "cred": "Die Zugangsdaten in dieser Datei sind Platzhalter: {c}. Weise in n8n deine eigenen Zugangsdaten zu, bevor du den Workflow aktivierst.",
        "news_h": "Build-Log abonnieren",
        "news_p": "Im Newsletter von Desire Agency schreiben wir über die Websites, Vorlagen und Tools, die wir in Lissabon bauen.",
    },
    "pt": {
        "h1": "Três templates n8n gratuitos",
        "lede": "Pequenos pontos de partida que pode importar para o seu próprio n8n, testar e só depois ligar. São gratuitos. Os ficheiros JSON não contêm palavras-passe, chaves nem contas reais — apenas marcadores que substitui pelos seus dados.",
        "intro": "No n8n, use <strong>… → Import from File</strong> e escolha o <code>workflow.json</code> do template que quer. Siga os passos de configuração abaixo. Mantenha o fluxo inativo até um teste funcionar.",
        "download": "Descarregar workflow.json", "copy": "Copiar ligação do ficheiro", "setup": "Configuração", "good": "Bom saber",
        "cred": "As credenciais deste ficheiro são marcadores: {c}. Associe as suas próprias credenciais no n8n antes de ativar o fluxo.",
        "news_h": "Receber o build log",
        "news_p": "Na newsletter da Desire Agency escrevemos sobre os sites, templates e ferramentas que estamos a construir em Lisboa.",
    },
}


def templates_body(lang: str = "en") -> str:
    u = TPL_UI[lang]
    paths = page_paths(lang, 0, "templates")
    parts = [f"""
      <article>
        <h1>{esc(u["h1"])}</h1>
        <p class="lede">{esc(u["lede"])}</p>
        <p>{u["intro"]}</p>
"""]
    for base in TEMPLATES:
        t = {**base, **TEMPLATES_TR.get(lang, {}).get(base["id"], {})}
        steps = "\n".join(f"          <li>{esc(x)}</li>" for x in t["steps"])
        notes = "\n".join(f"          <li>{esc(n)}</li>" for n in t["notes"])
        href = rel(CANONICAL[(lang, "templates")], CANONICAL[("en", "templates")]) + t["file"]  # workflow.json files live under /templates/ only
        parts.append(f"""
        <section class="section tpl-card" id="{esc(t['id'])}">
          <h2>{esc(t['title'])}</h2>
          <p>{esc(t['summary'])}</p>
          <div class="actions">
            <a class="btn btn-primary" href="{esc(href)}" download>{esc(u["download"])}</a>
            <button type="button" class="btn btn-ghost copy-btn" data-copy="{esc(href)}">{esc(u["copy"])}</button>
          </div>
          <h3>{esc(u["setup"])}</h3>
          <ol>
{steps}
          </ol>
          <p class="note">{esc(u["cred"].format(c=t['credentials']))}</p>
          <h3>{esc(u["good"])}</h3>
          <ul>
{notes}
          </ul>
        </section>
""")
    parts.append(f"""
        <section class="section">
          <h2>{esc(u["news_h"])}</h2>
          <p>{esc(u["news_p"])}</p>
          <div class="actions">
            <a class="btn btn-primary" href="{esc(SUBSCRIBE_URL)}">{esc(SUBSCRIBE_LABEL[lang])}</a>
          </div>
        </section>
      </article>
""")
    return "".join(parts)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    print(f"wrote {path.relative_to(ROOT)}")


def not_found() -> str:
    return """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>Page not found — Desire Agency</title>
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/css/site.css">
</head>
<body>
  <main class="wrap-narrow nf">
    <div class="code">404</div>
    <h1>Page not found</h1>
    <p class="lede" style="margin-left:auto;margin-right:auto">This URL is not part of the site. / Diese Adresse gehört nicht zur Seite. / Este endereço não faz parte do site.</p>
    <div class="actions" style="justify-content:center">
      <a class="btn btn-primary" href="/">Home (English)</a>
      <a class="btn btn-ghost" href="/de/">Start (Deutsch)</a>
      <a class="btn btn-ghost" href="/pt/">Início (Português)</a>
    </div>
  </main>
</body>
</html>
"""


SITE_URL = "https://desire-agency.com"


def site_url(path: str) -> str:
    return SITE_URL + (path if path.startswith("/") else "/" + path)


def websites_faq_jsonld(lang: str) -> str:
    """schema.org FAQPage from the pre-enquiry questions on /websites/."""
    x = WEB_EXTRA[lang]
    path = {"en": "/websites/", "de": "/de/websites/", "pt": "/pt/websites/"}[lang]
    payload = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in x["faq_items"]
        ],
        "url": site_url(path),
    }
    dumped = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'  <script type="application/ld+json">\n{dumped}\n  </script>\n'


def directory_jsonld(lang: str) -> str:
    """schema.org ItemList of SoftwareApplication for the directory page."""
    t = DIR[lang]
    elements = []
    for i, raw in enumerate(TOOLS["tools"], 1):
        item = tool_view(raw, lang)
        app = {
            "@type": "SoftwareApplication",
            "name": item["name"],
            "url": item["url"],
            "description": item["kurz"],
            "applicationCategory": item["kategorie"],
            "operatingSystem": "Web",
        }
        # Price text is sourced prose, not a single number — do not invent amount/currency.
        if item.get("preis"):
            offer = {
                "@type": "Offer",
                "description": item["preis"],
                "url": item.get("preis_quelle") or item["url"],
            }
            app["offers"] = offer
        elements.append({"@type": "ListItem", "position": i, "item": app})
    payload = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": t["h1"],
        "description": t["description"],
        "numberOfItems": N_TOOLS,
        "url": site_url(CANONICAL[(lang, "directory")]),
        "inLanguage": dict(LANGS)[lang],
        "datePublished": "2026-11-19",
        "dateModified": "2026-11-19",
        "itemListElement": elements,
    }
    dumped = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", "<\\/")
    alternate = site_url("/tools.json")
    return (
        f'  <link rel="alternate" type="application/json" href="{alternate}">\n'
        f'  <script type="application/ld+json">\n{dumped}\n  </script>\n'
    )


def public_tools_payload() -> dict:
    """Bilingual, public machine-readable directory. No affiliate links, no placeholder slots."""
    tools = []
    for raw in TOOLS["tools"]:
        en = tool_view(raw, "en")
        de = tool_view(raw, "de")
        pt = tool_view(raw, "pt")
        entry = {
            "id": raw["id"],
            "name": raw["name"],
            "official_url": raw["url"],
            "pricing_url": raw["preis_quelle"],
            "recommended": raw["id"] == "n8n",
            "affiliate_link_on_this_site": False,
            "affiliate_programme_substantiated": raw.get("affiliate") is True,
            "en": {
                "category": en["kategorie"],
                "summary": en["kurz"],
                "price": en["preis"],
                "price_status": en["preis_status"],
                "affiliate_detail": en.get("affiliate_detail") or "",
            },
            "de": {
                "category": de["kategorie"],
                "summary": de["kurz"],
                "price": de["preis"],
                "price_status": de["preis_status"],
                "affiliate_detail": de.get("affiliate_detail") or "",
            },
            "pt": {
                "category": pt["kategorie"],
                "summary": pt["kurz"],
                "price": pt["preis"],
                "price_status": pt["preis_status"],
                "affiliate_detail": pt.get("affiliate_detail") or "",
            },
        }
        if raw.get("affiliate_quelle"):
            entry["programme_url"] = raw["affiliate_quelle"]
        tools.append(entry)
    return {
        "name": "Desire Agency tool directory",
        "url": site_url("/directory/"),
        "url_de": site_url("/de/directory/"),
        "url_pt": site_url("/pt/directory/"),
        "checked_on": TOOLS["pruefdatum"],
        "timezone": TOOLS["timezone_pruefung"],
        "affiliate_links_active": False,
        "n_entries": N_TOOLS,
        "note": (
            "Prices come only from official public vendor pages on the checked date. "
            "Where a figure was not reliably readable, price_status is unknown or partial. "
            "There are no active affiliate links on this site. "
            "Prices can change; check the official page before you buy."
        ),
        "note_pt": (
            "Os preços vêm apenas de páginas oficiais públicas dos fornecedores na data de verificação. "
            "Quando um valor não era legível de forma fiável, price_status é desconhecido ou parcial. "
            "Não há ligações de afiliados ativas neste site. "
            "Os preços podem mudar; consulte a página oficial antes de comprar."
        ),
        "note_de": (
            "Preise nur aus offiziellen öffentlichen Anbieterseiten vom Prüfdatum. "
            "Wo ein Betrag nicht zuverlässig ablesbar war, ist price_status unbekannt oder teilweise. "
            "Auf dieser Seite sind keine Affiliate-Links aktiv. "
            "Preise können sich ändern; prüfe die offizielle Seite vor dem Kauf."
        ),
        "pages": {
            **{f"{pg}_{lg}": site_url(CANONICAL[(lg, pg)]) for pg in PAGES for lg in ("en", "de", "pt")},
            "demos_pt": site_url("/demos/"),
            "demos_en": site_url("/demos/en/"),
            "demos_de": site_url("/demos/de/"),
            "newsletter_subscribe": SUBSCRIBE_URL,
            "llms_txt": site_url("/llms.txt"),
            "tools_json": site_url("/tools.json"),
            "sitemap": site_url("/sitemap.xml"),
        },
        "n8n_templates": [
            {
                "id": t["id"],
                "title": t["title"],
                "summary": t["summary"],
                "page": site_url("/templates/") + "#" + t["id"],
                "page_de": site_url("/de/templates/") + "#" + t["id"],
                "page_pt": site_url("/pt/templates/") + "#" + t["id"],
                "download": site_url("/templates/" + t["file"]),
                "price": "free",
            }
            for t in TEMPLATES
        ],
        "tools": tools,
    }


def write_public_tools_json() -> None:
    payload = public_tools_payload()
    write(ROOT / "tools.json", json.dumps(payload, ensure_ascii=False, indent=2) + "\n")


def write_llms_txt() -> None:
    U = lambda lg, pg: site_url(CANONICAL[(lg, pg)])
    text_out = f"""# Desire Agency

> Fast, mobile-first websites for small businesses in Lisbon (and for clients who need English or German). Side resources: an honest, sourced recommendation of n8n and a directory of {N_TOOLS} automation and AI-agent tools. The whole site is available in English (/), German (/de/) and European Portuguese (/pt/).

Live site: {SITE_URL}/
Operator: Saveliy Soroka, Lisboa. Contact: desire.studio.agency@gmail.com (see the legal notice in each language).
Prices and programme terms for the tool directory: official public vendor pages, checked on {PRUEF_EN} ({TOOLS["timezone_pruefung"]}).
Products: Agent Team Guide ({GUIDE_URL}, $19), free Trading Journal + Risk Sheet ({JOURNAL_URL}).
Elsewhere: X {X_URL} · dev.to {DEVTO_URL} · Indie Hackers {IH_URL}.
There are no active affiliate links. Future affiliate links, if any, will be labelled #ad / Anzeige.
This is a static site with no cookies, tracking or analytics.

## Pages (EN / DE / PT)

- Home: [EN]({U("en", "home")}) · [DE]({U("de", "home")}) · [PT]({U("pt", "home")}). Desire Agency: fast, mobile-first websites for small businesses in Lisbon, in Portuguese, English or German. Prices Vitrine from €390 (5–7 working days), Atelier from €750 (10–14 working days), Maison from €1,190 (14–21 working days), Care €29/month; final prices, no VAT charged (Art. 53 CIVA, Portugal); free written quote within 24 hours; payment after you approve the site, no deposit; until 31 December 2026 the first clients get 25% off the public website packages. Six demo sites for fictional businesses, clearly labelled, a 4-step process, FAQ and links to the guides and checklists.
- Websites: [EN]({U("en", "websites")}) · [DE]({U("de", "websites")}) · [PT]({U("pt", "websites")}). Website service for small businesses in Lisbon: Vitrine (one page) from €390, Atelier (3–5 pages, a good fit if you need more than one page) from €750, Maison (up to 8 pages, two languages) from €1,190, Care €29/month. Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal). Delivery times count from the complete briefing. Enquiries by contact form (delivered via Cloudflare) or email; no online payment. Payment after you approve the site. Access and files are handed over once payment is received. No deposit. Every website package includes a Google profile check at launch so name, address, hours and phone match the site, and the Website, Call and Directions buttons work. The page answers common questions on payment, ownership, revisions and optional Care, and sets out the steps after an enquiry.
- n8n recommendation: [EN]({U("en", "n8n")}) · [DE]({U("de", "n8n")}) · [PT]({U("pt", "n8n")}). Sourced article on n8n, self-hosting, and a fair comparison with Make. Buttons go to the official n8n site.
- Tool directory: [EN]({U("en", "directory")}) · [DE]({U("de", "directory")}) · [PT]({U("pt", "directory")}). {N_TOOLS} sourced entries (n8n listed first). Each entry has a short description, official and pricing URLs, and a price field. Where a figure was not reliably readable, it is marked unknown. schema.org JSON-LD (ItemList of SoftwareApplication) is embedded in each page, in that page's language.
- Free n8n templates: [EN]({U("en", "templates")}) · [DE]({U("de", "templates")}) · [PT]({U("pt", "templates")}). Three free, importable n8n workflows (RSS digest email, form to Google Sheet, website uptime alert with a 60-second retry before the alert). Each section has setup steps and a download link to workflow.json. Credentials in the files are placeholders only. The workflow.json files are shared by all languages.
- Legal notice / Impressum: [EN]({U("en", "legal")}) · [DE]({U("de", "legal")}) · [PT]({U("pt", "legal")}). Operator, address, contact, advertising note, and privacy (static site, no cookies or tracking).
- Demos: [PT]({SITE_URL}/demos/) · [EN]({SITE_URL}/demos/en/) · [DE]({SITE_URL}/demos/de/). Six example sites for fictional small businesses (Lisbon barbearia, bilingual tasca, Christmas campaign tasca, sapateiro; Dublin café; Bristol handyman), clearly labelled as demos.
{verticals.llms_lines(SITE_URL)}
- International websites (EN): [Worldwide]({SITE_URL}/en/) · [UK]({SITE_URL}/en/uk/) · [Ireland]({SITE_URL}/en/ireland/) · [Restaurants & cafés]({SITE_URL}/en/restaurants-cafes/) · [Tradespeople]({SITE_URL}/en/tradesmen/) · [Salons]({SITE_URL}/en/salons/).
- [Desire Agency newsletter]({SUBSCRIBE_URL}): Sign-up page for the free “build log” newsletter.
- Guide (PT): [Site para restaurante em Lisboa: o que deve ter]({SITE_URL}/pt/guias/site-para-restaurante-em-lisboa/). European Portuguese guide for restaurants, tascas and cafés in Lisbon on what a restaurant website needs: opening hours, address and phone at the top, menu in text instead of a photo or PDF, a clear way to reserve or ask, real lightweight photos, map and directions, and what can wait. Prices and delivery time: Vitrine one-page site from €390, Atelier from €750, ready in 5–7 working days after a complete briefing, plus a short checklist before launch.
- Guide (EN): [Small business website in Lisbon: what it actually needs]({SITE_URL}/guides/small-business-website-lisbon/). English guide for small businesses in Lisbon on what a local website needs: it must work on a phone first, match the Google Business Profile (name, address, hours, phone), say clearly what you do and what it costs, use the right language(s), give one obvious next step, and stay simple and owned by you. Prices and delivery time: Vitrine one-page site from €390, ready in 5–7 working days after a complete briefing; Atelier from €750, 10–14 working days; final prices, payment after you approve the site, no deposit; plus a pre-launch checklist and links to fictional demo sites.
- Guide (PT): [Site para barbearia em Lisboa: o que deve ter]({SITE_URL}/pt/guias/site-para-barbearia-em-lisboa/). European Portuguese guide for barbershops in Lisbon on what a barbershop website needs: services and prices in text, easy booking by WhatsApp or phone, correct opening hours, address and map, real lightweight photos, a fast mobile page, and what can wait. Prices and delivery time: Vitrine one-page site from €390, Atelier from €750, ready in 5–7 working days (Vitrine) after a complete briefing, plus a short checklist and a link to the fictional demo Barbearia Navalha d'Ouro.
- Guide (PT): [Site para clínica dentária em Lisboa: o que deve ter]({SITE_URL}/pt/guias/site-para-clinica-dentaria-em-lisboa/). European Portuguese guide for dental clinics in Lisbon on what a clinic website needs: services and team in plain language, easy booking by phone, WhatsApp or a short request form, correct opening hours, address and access, insurance and price information, trust without exaggeration (advertising rules of the professional bodies), privacy for health-related contact forms, and what can wait. Prices and delivery time: Vitrine one-page site from €390, Atelier from €750, ready in 5–7 working days (Vitrine) after a complete briefing; fictional demo sites linked, no clinic demo yet.
- Guide (PT): [Site para oficina automóvel em Lisboa: o que deve ter]({SITE_URL}/pt/guias/site-para-oficina-automovel-em-lisboa/). European Portuguese guide for auto repair shops in Lisbon on what a workshop website needs: services in customer language, quote request by phone, WhatsApp or short form, clear price and timing information, correct hours, address, map and parking, trust without exaggeration, a fast mobile page, and what can wait. Prices and delivery time: Vitrine one-page site from €390, Atelier from €750, ready in 5–7 working days (Vitrine) after a complete briefing; fictional demo sites linked, no workshop demo yet.
- Guide (EN): [Website for a florist in Lisbon: what it actually needs]({SITE_URL}/guides/website-for-florist-lisbon/). English guide for flower shops in Lisbon on what a florist website needs: real light photos, categories with starting prices, simple order requests with delivery areas, fee and cut-off times, correct hours, weddings and events enquiries, language choice, and what can wait. Prices and delivery time: Vitrine one-page site from €390, Atelier from €750, ready in 5–7 working days (Vitrine) after a complete briefing; fictional demo sites linked, no florist demo yet.
- Guide (EN): [Website for a hair salon in Lisbon: what it actually needs]({SITE_URL}/guides/website-for-hair-salon-lisbon/). English guide for hair salons in Lisbon on what a salon website needs: services with starting prices, one clear way to book (call, WhatsApp or short request form), hours, address and map at the top matching the Google Business Profile, real light photos, a short line on each stylist, language choice, and what can wait. Prices and delivery time: Vitrine one-page site from €390, Atelier from €750, ready in 5–7 working days (Vitrine) after a complete briefing; fictional demo sites linked, no salon demo yet.
- Guide (PT): [Site para alojamento local em Lisboa: o que deve ter]({SITE_URL}/pt/guias/site-para-alojamento-local-em-lisboa/). European Portuguese guide for short-term rental (alojamento local) hosts in Lisbon on why a direct website helps alongside booking platforms, real light photos in a logical order, what is included, neighbourhood and transport, one clear way to request a booking, check-in and house rules, Portuguese and English, trust and legal information to confirm with the competent authority, what can wait, and prices and delivery time (Vitrine from €390, Atelier from €750, Maison from €1,190; final prices, no VAT charged under Art. 53 CIVA).
- Guide (PT): [Quanto custa um site em Portugal em 2026]({SITE_URL}/pt/guias/quanto-custa-um-site-em-portugal/). European Portuguese guide on what a website costs in Portugal and Lisbon in 2026: price ranges published by Portuguese freelancers and agencies (self-reported), what makes the price go up or down, costs after launch (domain, hosting, maintenance), buying versus renting a site, VAT, questions to ask before accepting a quote, and our own prices (Vitrine from €390, Atelier from €750, Maison from €1,190; final prices, no VAT charged under Art. 53 CIVA).
- Guide (PT): [Empresas de criação de websites em Portugal: como comparar propostas]({SITE_URL}/pt/guias/empresas-de-criacao-de-websites/). European Portuguese guide on how to compare web design agencies and freelancers in Portugal and Lisbon: portfolio mobile checks, domain and file ownership, fixed quotes and VAT, technical and local SEO basics, warning signs, and Desire Agency's public packages.
- Guide (PT): [Criação de websites em Portugal: do briefing ao lançamento]({SITE_URL}/pt/guias/criacao-de-websites/). European Portuguese guide for small businesses in Portugal on the stages of creating a website: preparing content, domain and access, reviewing, launching and maintaining the site.
- Guide (EN): [Website for a restaurant in Lisbon: what it actually needs]({SITE_URL}/guides/website-for-restaurant-lisbon/). English guide for restaurants, tascas and cafés in Lisbon on what a restaurant website needs: opening hours, address and phone at the top matching the Google Business Profile, the menu as text with prices, one clear way to book a table, real light photos, map and directions, an English version for international guests, and what can wait. Prices and delivery time: Vitrine one-page site from €390, Atelier from €750, Maison (two languages) from €1,190; final prices, no VAT charged under Art. 53 CIVA. Fictional demo sites linked.
- Guide (EN): [How to choose a web design agency in Lisbon]({SITE_URL}/guides/choosing-a-web-design-agency-lisbon/). English guide for small business owners in Lisbon on choosing a web design agency: checking live portfolios on a phone, who owns the domain, hosting and logins, fixed price vs hourly rate, languages, Google Business Profile, mobile speed, maintenance and payment terms, plus questions to ask and warning signs. Desire Agency prices: Vitrine from €390, Atelier from €750, Maison from €1,190; final prices, no VAT charged under Art. 53 CIVA; payment after you approve the site.
- Guide (EN): [Website design in Portugal: what a small business site should include]({SITE_URL}/guides/website-design-portugal/). English guide for small business owners in Portugal who search in English: what a local business website should include, phone-first layout, matching the Google Business Profile, languages, domain and file ownership, what can wait, and Desire Agency prices (Vitrine from €390, Atelier from €750, Maison from €1,190; final prices, no VAT charged under Art. 53 CIVA; payment after you approve the site). Fictional demo sites linked.
- Checklist (PT): [Checklist: site e SEO local para cafés, restaurantes e salões em Lisboa]({SITE_URL}/pt/guias/checklist-site-lisboa/). Free 31-point yes/no checklist in European Portuguese (mobile and speed, Google Business Profile and local SEO, menu/prices and opening hours, trust and two languages, contact and booking). Interactive tick boxes (nothing stored or sent), printable and savable as PDF.
- Checklist (EN): [Website & local SEO checklist for cafés, restaurants and salons in Lisbon]({SITE_URL}/guides/website-checklist-lisbon/). The same 31-point yes/no checklist in English, printable and savable as PDF.

## Machine-readable

- Calculator: [EN]({SITE_URL}/calculator/) · [PT]({SITE_URL}/pt/calculadora/). Interactive website package calculator: pick industry, languages and extras, get the matching package (Vitrine from €390, Atelier from €750, Maison from €1,190) with the 25% introductory offer until 31 December 2026 on the website packages only, and an example ROI estimate that is explicitly not a promise. Final prices, no VAT charged (Art. 53 CIVA).
- [tools.json]({SITE_URL}/tools.json): JSON copy of all {N_TOOLS} directory entries in English, German and Portuguese, including official URLs, pricing URLs, sourced price text, and price-status. No affiliate links.
- [sitemap.xml]({SITE_URL}/sitemap.xml): URL list for this site.
- [robots.txt]({SITE_URL}/robots.txt): Allows indexing and points to the sitemap.

## Optional

- Do not invent prices or programme terms. If a field is unknown or partial, say so and send readers to the vendor's official page.
- Product buttons currently go to official vendor sites (https://n8n.io/, https://www.make.com/), not to affiliate URLs.
"""
    write(ROOT / "llms.txt", text_out)



def add_landing_en_context_links() -> None:
    """Add idempotent links from existing English pages to the international pages."""
    additions = {
        "index.html": [("/en/", "Websites for businesses worldwide"), ("/en/uk/", "UK small businesses"), ("/en/ireland/", "Irish small businesses")],
        "websites/index.html": [("/en/", "Remote website design for businesses worldwide"), ("/en/tradesmen/", "Websites for tradespeople")],
        "restaurants/index.html": [("/en/restaurants-cafes/", "Restaurant and café websites outside Lisbon")],
        "barbershops/index.html": [("/en/salons/", "Salon and barbershop websites outside Lisbon")],
    }
    for filename, links in additions.items():
        p = ROOT / filename
        if not p.exists():
            continue
        doc = p.read_text(encoding="utf-8")
        if "<!-- landing-en-links -->" in doc:
            continue
        block = '<!-- landing-en-links --><nav class="wrap" aria-label="International websites" style="padding-block:1.5rem"><p>' + " · ".join(
            f'<a href="{href}">{label}</a>' for href, label in links
        ) + '</p></nav>\n'
        if "</main>" in doc:
            doc = doc.replace("</main>", block + "</main>", 1)
            write(p, doc)

def write_sitemap() -> None:
    prio = {"home": ("1.0", "weekly"), "websites": ("0.9", "weekly"), "n8n": ("0.8", "weekly"),
            "templates": ("0.7", "weekly"), "directory": ("0.8", "weekly"), "legal": ("0.5", "yearly")}
    lang_w = {"en": 0.0, "de": -0.1, "pt": 0.0}
    paths = []
    for pg in PAGES:
        for lg in ("en", "de", "pt"):
            pr, fr = prio[pg]
            paths.append((CANONICAL[(lg, pg)], f"{max(0.1, float(pr) + lang_w[lg]):.1f}", fr))
    paths += [("/demos/", "0.6", "weekly"), ("/demos/en/", "0.5", "weekly"), ("/demos/de/", "0.5", "weekly"),
              ("/llms.txt", "0.5", "weekly"), ("/tools.json", "0.6", "weekly"),
              ("/calculator/", "0.8", "weekly"), ("/pt/calculadora/", "0.8", "weekly")]  # pages generated by calculator.py
    paths += [("/privacy/", "0.3", "yearly"), ("/pt/privacidade/", "0.3", "yearly")]  # privacy policy pages (static files, 15.12.2026)
    lastmod_today = "2026-12-03"
    lm_privacy = {"/privacy/": "2026-12-15", "/pt/privacidade/": "2026-12-15"}  # privacy pages last changed 15.12.2026
    import seo
    lm = {p: d for p, _pr, _fr, d in seo.sitemap_entries()}
    lm.update({p: d for p, _pr, _fr, d in verticals.sitemap_entries()})
    paths += [(p, pr, fr) for p, pr, fr, _d in seo.sitemap_entries() + verticals.sitemap_entries()]
    for landing_path in ("/en/", "/en/uk/", "/en/ireland/", "/en/restaurants-cafes/", "/en/tradesmen/", "/en/salons/"):
        paths.append((landing_path, "0.8", "monthly"))
        lm[landing_path] = __import__("datetime").date.today().isoformat()
    urls = []
    for path, pr, freq in paths:
        urls.append(
            "  <url>\n"
            f"    <loc>{esc(site_url(path))}</loc>\n"
            f"    <lastmod>{lm_privacy.get(path, lm.get(path, lastmod_today))}</lastmod>\n"
            f"    <changefreq>{freq}</changefreq>\n"
            f"    <priority>{pr}</priority>\n"
            "  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    write(ROOT / "sitemap.xml", xml)


def write_robots() -> None:
    write(
        ROOT / "robots.txt",
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /demos/conchanata/\n"
        f"\nSitemap: {site_url('/sitemap.xml')}\n",
    )


def build() -> None:
    meta_of = {"home": HOME, "websites": WEBSITES, "n8n": ARTICLE, "directory": DIR, "legal": LEGAL}
    body_of = {
        "home": home_body,
        "websites": lambda lang, paths=None: websites_body(lang),
        "n8n": lambda lang, paths=None: article_body(lang),
        "templates": lambda lang, paths=None: templates_body(lang),
        "directory": lambda lang, paths=None: directory_body(lang),
        "legal": lambda lang, paths=None: legal_body(lang),
    }
    for lang, _hl in LANGS:
        for page in PAGES:
            url = CANONICAL[(lang, page)]
            path = ROOT / url.strip("/") / "index.html" if url != "/" else ROOT / "index.html"
            meta = TEMPLATES_PAGES[lang] if page == "templates" else meta_of[page][lang]
            paths = page_paths(lang, 0, page)
            body = body_of[page](lang, paths) if page == "home" else body_of[page](lang)
            if page == "directory":
                extra_head = directory_jsonld(lang)
            elif page == "websites":
                extra_head = websites_faq_jsonld(lang)
            elif page == "home":
                extra_head = home_faq_jsonld(lang)
            else:
                extra_head = ""
            html_out = split_h1(shell(lang, page, 0, meta["title"], meta["description"], body, extra_head=extra_head))
            write(path, html_out)
    import seo
    seo.build(globals())
    verticals.build(globals())
    write(ROOT / "404.html", not_found())
    import demos_i18n
    for lang in ("en", "de"):
        write(ROOT / "demos" / lang / "index.html", demos_i18n.overview(lang, SITE_URL, DEMOS))
    write(ROOT / GSC_FILE, f"google-site-verification: {GSC_FILE}")
    import demos as _demos
    for rel_path, html_doc in _demos.pages(SITE_URL).items():
        if rel_path == "demos/index.html":
            html_doc = demos_i18n.patch_pt_overview(html_doc, SITE_URL)
        write(ROOT / rel_path, html_doc)
    import preview as _preview  # noindex lead drafts; deliberately not in sitemap/llms/nav
    for rel_path, html_doc in _preview.pages(SITE_URL).items():
        write(ROOT / rel_path, html_doc)
    # LANDING_EN_INTEGRATION
    import subprocess, sys
    subprocess.run([sys.executable, str(ROOT / "landing_en.py"), "--repo", str(ROOT), "--publish"], check=True)
    add_landing_en_context_links()
    write_public_tools_json()
    write_llms_txt()
    write_sitemap()
    write_robots()
    import contact_forms
    contact_forms.apply()
    print(f"done. {N_TOOLS} tools, languages en+de+pt-PT, 6 pages each. Wrote llms.txt, tools.json, sitemap.xml, robots.txt.")


if __name__ == "__main__":
    build()
