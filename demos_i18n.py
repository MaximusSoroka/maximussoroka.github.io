"""English and German versions of the /demos/ overview page, plus hreflang/language links for the Portuguese one.

Own module on purpose: the demo sites themselves (demos.py, /demos/<slug>/) are maintained separately.
The cards read names, niches and descriptions from build.DEMOS (en/de/pt)."""
from __future__ import annotations
from html import escape as _e

LABEL = {  # slug -> (language label, package)
    "barbearia": ("PT · EN · DE", "Vitrine"), "tasca": ("PT · EN · DE", "Maison"), "natal": ("PT · EN · DE", "Vitrine"),
    "sapateiro": ("PT · EN · DE", "Vitrine"), "cafe": ("PT · EN · DE", "Vitrine"), "handyman": ("PT · EN · DE", "Vitrine"),
}
PRICE = {"en": {"Vitrine": "from €390", "Maison": "from €1,190"}, "de": {"Vitrine": "ab 390 €", "Maison": "ab 1.190 €"}}

TXT = {
    "en": {
        "html": "en", "title": "Demo websites for small businesses — Desire Agency",
        "desc": "Six example websites for fictional businesses: a barbershop, a tasca, a Christmas campaign and a shoe repairer (Lisbon), a café (Dublin) and a handyman (Bristol). Built in Lisbon, in Portuguese, English or German.",
        "h1": "Demos: websites for small businesses",
        "lede": "Six examples, each with its own style, including a Christmas campaign. The businesses are fictional: names, addresses, contacts, prices, opening hours and reviews are invented. They show what your site can look like on your phone — the <strong>Vitrine</strong> package from €390, bilingual with <strong>Maison</strong> from €1,190.",
        "go": "Open demo", "cta": "Get a free written quote →",
        "note": "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal). Payment after you approve the site. Access and files are handed over once payment is received. Photos CC0 (StockSnap.io) and fonts under the SIL OFL – <a href=\"../credits.txt\">credits</a>.",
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
    """Rendered by demos.py (same design as the Portuguese /demos/ page); `demos` kept for API compatibility."""
    import demos as _demos
    return _demos.overview(lang, site)


def patch_pt_overview(doc: str, site: str) -> str:
    """Add the hreflang cluster and a language switch that points to the demo overviews (not to /websites/).
    Only touches the generated /demos/ overview; if its markup changes, the patch silently does nothing."""
    # demos.py already writes a complete hreflang cluster (pt-PT / en-GB / de-DE).
    # Only add one if none exists; do not match on hreflang="en", because the
    # generator uses hreflang="en-GB" and a second cluster would be a duplicate.
    canon = f'<link rel="canonical" href="{site}/demos/">'
    if canon in doc and 'rel="alternate" hreflang=' not in doc:
        doc = doc.replace(canon, canon + (
            f'\n  <link rel="alternate" hreflang="pt-PT" href="{site}/demos/">'
            f'\n  <link rel="alternate" hreflang="en-GB" href="{site}/demos/en/">'
            f'\n  <link rel="alternate" hreflang="de-DE" href="{site}/demos/de/">'
            f'\n  <link rel="alternate" hreflang="x-default" href="{site}/demos/en/">'), 1)
    old = '<span><a href="../pt/websites/">PT</a> · <a href="../websites/">EN</a> · <a href="../de/websites/">DE</a></span>'
    new = ('<span aria-label="Idioma"><a href="#" hreflang="pt-PT" lang="pt-PT" aria-current="true">PT</a> · '
           '<a href="en/" hreflang="en" lang="en">EN</a> · <a href="de/" hreflang="de" lang="de">DE</a></span>')
    return doc.replace(old, new, 1)
