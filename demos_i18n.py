"""English and German versions of the /demos/ overview page, plus hreflang/language links for the Portuguese one.

Own module on purpose: the demo sites themselves (demos.py, /demos/<slug>/) are maintained separately.
The cards read names, niches and descriptions from build.DEMOS (en/de/pt)."""
from __future__ import annotations
from html import escape as _e

LABEL = {  # slug -> (language label, package)
    "barbearia": ("PT", "Vitrine"), "tasca": ("PT + EN", "Maison"), "natal": ("PT + EN", "Vitrine"),
    "sapateiro": ("PT", "Vitrine"), "cafe": ("EN", "Vitrine"), "handyman": ("EN", "Vitrine"),
}
PRICE = {"en": {"Vitrine": "from €390", "Maison": "from €1,190"}, "de": {"Vitrine": "ab 390 €", "Maison": "ab 1.190 €"}}

TXT = {
    "en": {
        "html": "en", "title": "Demo websites for small businesses — Desire Agency",
        "desc": "Six example websites for fictional businesses: a barbershop, a tasca, a Christmas campaign and a shoe repairer (Lisbon), a café (Dublin) and a handyman (Bristol). Built in Lisbon, in Portuguese, English or German.",
        "h1": "Demos: websites for small businesses",
        "lede": "Six examples, each with its own style, including a Christmas campaign. The businesses are fictional: names, addresses, contacts, prices, opening hours and reviews are invented. They show what your site can look like on your phone — the <strong>Vitrine</strong> package from €390, bilingual with <strong>Maison</strong> from €1,190.",
        "go": "Open demo", "cta": "Get a free written quote →",
        "note": "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal). Payment only after completion. Photos CC0 (StockSnap.io) and fonts under the SIL OFL – <a href=\"../credits.txt\">credits</a>.",
        "web": "../../websites/#contacto", "nav_label": "Language", "brand": "../../",
    },
    "de": {
        "html": "de", "title": "Demo-Websites für kleine Betriebe — Desire Agency",
        "desc": "Sechs Beispiel-Websites für fiktive Betriebe: Barbershop, Tasca, Weihnachtskampagne und Schuhmacher (Lissabon), Café (Dublin) und Handwerker (Bristol). Gebaut in Lissabon, auf Portugiesisch, Englisch oder Deutsch.",
        "h1": "Demos: Websites für kleine Betriebe",
        "lede": "Sechs Beispiele, jedes mit eigenem Stil, darunter eine Weihnachtskampagne. Die Betriebe sind fiktiv: Namen, Adressen, Kontakte, Preise, Öffnungszeiten und Bewertungen sind erfunden. Sie zeigen, wie deine Website auf dem Handy aussehen kann — Paket <strong>Vitrine</strong> ab 390 €, zweisprachig mit <strong>Maison</strong> ab 1.190 €.",
        "go": "Demo öffnen", "cta": "Kostenloses schriftliches Angebot anfragen →",
        "note": "Endpreise. Keine MwSt. – Steuerbefreiung nach Art. 53 CIVA (Portugal). Zahlung erst nach Fertigstellung. Fotos CC0 (StockSnap.io), Schriften unter der SIL OFL – <a href=\"../credits.txt\">Nachweise</a>.",
        "web": "../../de/websites/#contacto", "nav_label": "Sprache", "brand": "../../de/",
    },
}


def overview(lang: str, site: str, demos: list) -> str:
    t = TXT[lang]
    cards = "".join(f"""
    <a class="d" href="../{slug}/">
      <img src="../{slug}/img/hero-560.svg" width="560" height="372" alt="" loading="{'eager' if i < 2 else 'lazy'}" decoding="async">
      <div class="t"><span class="pill">{LABEL[slug][0]} · {LABEL[slug][1]} · {PRICE[lang][LABEL[slug][1]]}</span><h2>{_e(name)}</h2><p>{_e(niche[lang])}<br>{_e(desc[lang])}</p><span class="go">{t["go"]} →</span></div></a>"""
        for i, (slug, niche, name, desc) in enumerate(demos))
    return f"""<!DOCTYPE html>
<html lang="{t["html"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">
  <title>{_e(t["title"])}</title>
  <meta name="description" content="{_e(t["desc"])}">
  <link rel="canonical" href="{site}/demos/{lang}/">
  <link rel="alternate" hreflang="en" href="{site}/demos/en/">
  <link rel="alternate" hreflang="de" href="{site}/demos/de/">
  <link rel="alternate" hreflang="pt-PT" href="{site}/demos/">
  <link rel="alternate" hreflang="x-default" href="{site}/demos/en/">
  <meta property="og:title" content="{_e(t["title"])}">
  <meta property="og:description" content="{_e(t["desc"])}">
  <meta property="og:url" content="{site}/demos/{lang}/">
  <meta property="og:locale" content="{'en_US' if lang == 'en' else 'de_DE'}">
  <meta name="theme-color" content="#06060c">
  <link rel="icon" href="../../favicon.svg" type="image/svg+xml">
  <style>
  *{{box-sizing:border-box}}body{{margin:0;background:#06060c;color:#f4f4f7;font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}}
  img{{display:block;max-width:100%;height:auto}}h1,h2{{text-wrap:balance}}
  .w{{max-width:1140px;margin:0 auto;padding:2.5rem clamp(1.1rem,4vw,2rem)}}a{{color:#ff9cf0}}
  .top{{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;font-size:.95rem}}
  .top a{{min-height:44px;display:inline-flex;align-items:center}}
  .brand{{font-weight:700;letter-spacing:.16em;text-transform:uppercase;background:linear-gradient(90deg,#ff5ee6,#b45cff,#3fe6f2);-webkit-background-clip:text;background-clip:text;color:transparent;text-decoration:none}}
  h1{{font-size:clamp(2rem,5vw,3.2rem);line-height:1.1;margin:2rem 0 .6rem}}
  .lede{{color:#c4bfdc;max-width:64ch}}
  .g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1.2rem;margin-top:2rem}}
  .d{{display:flex;flex-direction:column;border:1px solid rgba(255,255,255,.12);border-radius:18px;overflow:hidden;text-decoration:none;color:inherit;background:#0e0e1c;transition:transform .2s,border-color .2s}}
  .d:hover,.d:focus-visible{{transform:translateY(-3px);border-color:#ff5ee6}}
  .d img{{width:100%;aspect-ratio:16/10;object-fit:cover}}
  .t{{padding:1rem 1.15rem 1.3rem}}.t h2{{margin:.55rem 0 .2rem;font-size:1.3rem}}.t p{{margin:0 0 .6rem;color:#c4bfdc;font-size:.95rem}}
  .pill{{font-size:.75rem;font-weight:700;color:#3fe6f2;border:1px solid rgba(63,230,242,.4);border-radius:999px;padding:.15rem .6rem}}
  .go{{color:#ff9cf0;font-weight:600}}.note{{color:#a29cbf;font-size:.88rem;margin-top:2rem}}
  .cta{{display:inline-flex;align-items:center;min-height:48px;margin-top:1.8rem;padding:0 1.4rem;border-radius:999px;background:linear-gradient(90deg,#ff5ee6,#b45cff,#3fe6f2);color:#14041a;font-weight:700;text-decoration:none}}
  @media (prefers-reduced-motion:reduce){{.d{{transition:none}}}}
  </style>
</head>
<body><main class="w">
  <div class="top"><a class="brand" href="{t["brand"]}">Desire Agency</a><span aria-label="{t["nav_label"]}"><a href="../" hreflang="pt-PT" lang="pt-PT">PT</a> · <a href="{'#' if lang == 'en' else '../en/'}" hreflang="en" lang="en"{' aria-current="true"' if lang == 'en' else ''}>EN</a> · <a href="{'#' if lang == 'de' else '../de/'}" hreflang="de" lang="de"{' aria-current="true"' if lang == 'de' else ''}>DE</a></span></div>
  <h1>{_e(t["h1"])}</h1>
  <p class="lede">{t["lede"]}</p>
  <div class="g">{cards}
  </div>
  <a class="cta" href="{t["web"]}">{_e(t["cta"])}</a>
  <p class="note">{t["note"]}</p>
</main></body>
</html>
"""


def patch_pt_overview(doc: str, site: str) -> str:
    """Add the hreflang cluster and a language switch that points to the demo overviews (not to /websites/).
    Only touches the generated /demos/ overview; if its markup changes, the patch silently does nothing."""
    canon = f'<link rel="canonical" href="{site}/demos/">'
    if canon in doc and 'hreflang="en"' not in doc:
        doc = doc.replace(canon, canon + (
            f'\n  <link rel="alternate" hreflang="en" href="{site}/demos/en/">'
            f'\n  <link rel="alternate" hreflang="de" href="{site}/demos/de/">'
            f'\n  <link rel="alternate" hreflang="pt-PT" href="{site}/demos/">'
            f'\n  <link rel="alternate" hreflang="x-default" href="{site}/demos/en/">'), 1)
    old = '<span><a href="../pt/websites/">PT</a> · <a href="../websites/">EN</a> · <a href="../de/websites/">DE</a></span>'
    new = ('<span aria-label="Idioma"><a href="#" hreflang="pt-PT" lang="pt-PT" aria-current="true">PT</a> · '
           '<a href="en/" hreflang="en" lang="en">EN</a> · <a href="de/" hreflang="de" lang="de">DE</a></span>')
    return doc.replace(old, new, 1)
