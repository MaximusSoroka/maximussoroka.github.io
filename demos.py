"""Demo sites for small businesses (v2, 2026-12-03). Imported by build.py.

All businesses, names, addresses, phone numbers, prices and hours are invented (demo content).
No reviews, ratings or customer counts are invented: review sections are clearly marked placeholders.
Photos: CC0 (StockSnap.io), WebP wrapped in SVG (text-only repo pushes), see demos/credits.txt.
Maps: OpenStreetMap tiles (© OpenStreetMap contributors, ODbL), tinted, WebP in SVG.
Fonts: Google Fonts (SIL Open Font License), latin subset, base64-inlined from demos/assets/fonts/*.css.
No external requests, no frameworks. A small inline script adds "open now", demo form feedback and the menu.
"""
from __future__ import annotations
import json as _json
from html import escape as _e

# ------------------------------------------------------------------ assets
IMG = {  # (width, height) of hero images (WebP inside SVG wrapper)
    "barbearia": {"hero": (960, 637), "hero_s": (560, 372)},
    "tasca": {"hero": (960, 638), "hero_s": (560, 372)},
    "sapateiro": {"hero": (960, 638), "hero_s": (560, 372)},
    "handyman": {"hero": (960, 640), "hero_s": (560, 373)},
    "cafe": {"hero": (960, 720), "hero_s": (560, 420)},
    "natal": {"hero": (960, 607), "hero_s": (560, 354)},
}
FONTS = {
    "oswald": ("Oswald", "oswald-500.woff2", "500 600"),
    "fraunces": ("Fraunces", "fraunces-600.woff2", "600"),
    "dmserif": ("DM Serif Display", "dmserif-400.woff2", "400"),
    "barlow": ("Barlow Condensed", "barlow-700.woff2", "700"),
    "youngserif": ("Young Serif", "youngserif-400.woff2", "400"),
    "cormorant": ("Cormorant Garamond", "cormorant-600.woff2", "600"),
}
PKG = {  # name -> (anchor, price text per language). Prices identical to /websites/.
    "Vitrine": ("pkg-vitrine", {"pt": "a partir de 390 €", "en": "from €390", "de": "ab 390 €"}),
    "Atelier": ("pkg-atelier", {"pt": "a partir de 750 €", "en": "from €750", "de": "ab 750 €"}),
    "Maison": ("pkg-maison", {"pt": "a partir de 1190 €", "en": "from €1,190", "de": "ab 1.190 €"}),
}
VAT = {  # verbatim from build.py WEBSITES[...]["vat"]
    "pt": "Preços finais. IVA isento ao abrigo do artigo 53.º do CIVA.",
    "en": "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal).",
    "de": "Endpreise. Keine MwSt. – Steuerbefreiung nach Art. 53 CIVA (Portugal).",
}
LANGS = ("pt", "en", "de")
PRIMARY = {"barbearia": "pt", "tasca": "pt", "natal": "pt", "sapateiro": "pt", "cafe": "en", "handyman": "en"}
HTML_LANG = {"pt": "pt-PT", "en": "en-GB", "de": "de-DE"}


def rel(slug: str, lang: str) -> str:
    """Path of a demo page below /demos/ (primary language at the root, others in a sub-folder)."""
    return f"{slug}/" if PRIMARY[slug] == lang else f"{slug}/{lang}/"


def money(v: float, cur: str, lang: str) -> str:
    s = (f"{v:.2f}" if v % 1 else f"{v:.0f}")
    if lang == "en":
        return f"{'£' if cur == 'GBP' else '€'}{s}"
    return s.replace(".", ",") + (" £" if cur == "GBP" else " €")

# ------------------------------------------------------------------ icons
def _ico(path: str, size: int = 18) -> str:
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor">{path}</svg>'

PHONE_SVG = _ico('<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>')
CHAT_SVG = _ico('<path d="M12 2a10 10 0 0 0-8.7 14.9L2 22l5.2-1.3A10 10 0 1 0 12 2zm0 18a8 8 0 0 1-4.1-1.1l-.3-.2-3.1.8.8-3-.2-.3A8 8 0 1 1 12 20z"/>')
PIN_PATH = '<path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/>'
PIN_SVG = _ico(PIN_PATH)
CAL_SVG = _ico('<path d="M7 2v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-2V2h-2v2H9V2H7zm-2 8h14v10H5V10zm2 2v2h2v-2H7zm4 0v2h2v-2h-2zm4 0v2h2v-2h-2z"/>')
CAM_SVG = _ico('<path d="M9 3 7.2 5H4a2 2 0 0 0-2 2v11a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-3.2L15 3H9zm3 5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z"/>')
CLOCK_SVG = _ico('<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 5v4.6l3.4 2-1 1.7L11 12.7V7h2z"/>')
CHECK_SVG = _ico('<path d="M9.5 16.2 5.3 12l-1.4 1.4 5.6 5.6L20.1 8.4 18.7 7z"/>')
MENU_SVG = _ico('<path d="M3 6h18v2H3zm0 5h18v2H3zm0 5h18v2H3z"/>', 22)
QUOTE_SVG = _ico('<path d="M7 7h4v4H8.5c0 2 1 3 2.5 3.5V17c-3-.5-5-2.7-5-6V7zm8 0h4v4h-2.5c0 2 1 3 2.5 3.5V17c-3-.5-5-2.7-5-6V7z"/>', 28)
STAR_SVG = _ico('<path d="M12 3 14.6 9l6.4.5-4.9 4.2 1.5 6.3L12 16.6 6.4 20l1.5-6.3L3 9.5 9.4 9z"/>', 16)


# ------------------------------------------------------------------ shared CSS (themed with custom properties)
BASE_CSS = """
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:5.5rem}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;overflow-x:clip;overflow-wrap:break-word;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
img{display:block;max-inline-size:100%;block-size:auto}
h1,h2,h3{text-wrap:balance;margin:0;font-family:var(--hf);font-weight:var(--hw);line-height:1.08;font-size-adjust:from-font}
p,li{text-wrap:pretty}
a{color:var(--link)}
.wrap{max-width:1180px;margin-inline:auto;padding-inline:clamp(1.15rem,4.5vw,2.4rem)}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:.75rem;top:-3rem;z-index:100;background:var(--ink);color:var(--bg);padding:.6rem 1rem;border-radius:8px;font-weight:700;text-decoration:none}
.skip:focus{top:.75rem}
/* demo marker: discreet, always present */
.dmark{font:500 12px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:#18181b;color:#e4e4e7;text-align:center;padding:.38rem .9rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dmark b{font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#fff;margin-right:.3rem}
.dmark a{color:#fff;text-underline-offset:2px}
/* sticky header */
.site{position:sticky;top:0;z-index:50;background:var(--hdr);backdrop-filter:saturate(1.4) blur(12px);-webkit-backdrop-filter:saturate(1.4) blur(12px);border-bottom:1px solid var(--line)}
.site .wrap{display:flex;align-items:center;justify-content:space-between;gap:1rem;min-block-size:4.25rem}
.logo{font-family:var(--hf);font-weight:var(--hw);font-size:1.3rem;line-height:1.05;color:var(--ink);text-decoration:none;font-size-adjust:from-font}
.logo{white-space:nowrap;min-inline-size:0;overflow:hidden}
.logo small{overflow:hidden;text-overflow:ellipsis}
.logo small{display:block;font:700 .66rem/1.5 system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);margin-top:.15rem}
.dnav{display:none}
.dnav ul{display:flex;gap:1.6rem;list-style:none;margin:0;padding:0}
.dnav a{color:var(--ink);text-decoration:none;font-size:.95rem;font-weight:500;padding-block:.4rem;background:linear-gradient(currentColor,currentColor) 0 100%/0 1.5px no-repeat;transition:background-size .25s}
.dnav a:hover{background-size:100% 1.5px}
.hr{display:flex;align-items:center;gap:.6rem;flex:none}
.mbtn{display:inline-flex;align-items:center;justify-content:center;inline-size:46px;block-size:46px;border-radius:12px;border:1px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer}
.mnav{margin:0;inset:4.6rem .75rem auto auto;inline-size:min(20rem,calc(100vw - 1.5rem));padding:.5rem;border:1px solid var(--line);border-radius:16px;background:var(--surface);color:var(--ink);box-shadow:0 24px 60px -20px rgba(0,0,0,.45)}
.mnav ul{list-style:none;margin:0;padding:0}
.mnav a{display:flex;align-items:center;min-block-size:48px;padding:0 1rem;border-radius:10px;color:var(--ink);text-decoration:none;font-weight:600}
.mnav a:hover{background:var(--soft)}
.mnav::backdrop{background:rgba(0,0,0,.25)}
.lang{display:inline-flex;border:1.5px solid var(--accent);border-radius:999px;overflow:hidden;font-weight:700;font-size:.82rem}
.lang a,.lang span{min-block-size:36px;min-inline-size:42px;display:inline-flex;align-items:center;justify-content:center;padding:0 .65rem;text-decoration:none;color:var(--accent)}
.lang span{background:var(--accent);color:var(--on-accent)}
/* buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.55rem;min-block-size:50px;padding:0 1.45rem;border-radius:var(--br);background:var(--accent);color:var(--on-accent);font-weight:700;font-size:1rem;text-decoration:none;border:0;cursor:pointer;font-family:inherit;transition:transform .18s,box-shadow .18s,background-color .18s;box-shadow:0 10px 24px -14px var(--accent)}
.btn:hover{transform:translateY(-1px);box-shadow:0 16px 30px -14px var(--accent)}
.btn.o{background:transparent;color:var(--ink);border:1.5px solid var(--line2);box-shadow:none}
.btn.sm{min-block-size:42px;padding:0 1.05rem;font-size:.92rem}
.site .btn.sm{display:none}
.row{display:flex;flex-wrap:wrap;gap:.7rem}
/* sections */
.s{padding-block:clamp(3.6rem,8vw,6.4rem)}
.alt{background:var(--soft)}
.dark{background:var(--dark);color:var(--on-dark)}
.eyebrow{display:inline-flex;align-items:center;gap:.5rem;font:700 .76rem/1.3 system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--accent2);margin:0 0 .8rem}
.eyebrow::before{content:"";inline-size:1.6rem;block-size:1.5px;background:currentColor}
.sh{max-width:46rem;margin-bottom:clamp(1.8rem,4vw,2.8rem)}
.sh h2{font-size:clamp(2rem,5.2vw,3.3rem);letter-spacing:-.01em}
.sh p{color:var(--muted);margin:.8rem 0 0;font-size:1.06rem;max-width:56ch}
.sh .eyebrow{color:var(--accent2);margin:0 0 .8rem;font-size:.76rem}
.dark .sh p{color:var(--on-dark-muted)}
.note{font-size:.84rem;color:var(--muted);margin-top:1.4rem}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--rc);padding:clamp(1.25rem,3vw,1.8rem)}
.grid2,.grid3,.grid4{display:grid;gap:1rem}
/* hero */
.hero{padding-block:clamp(2rem,6vw,4.6rem) clamp(3rem,7vw,5.2rem)}
.hero h1{font-size:clamp(2.7rem,8.6vw,5.4rem);letter-spacing:-.02em;margin:.2rem 0 1.1rem}
.hero .lede{font-size:clamp(1.06rem,2.2vw,1.22rem);color:var(--muted);max-width:40ch;margin:0 0 1.8rem}
.hero-img{inline-size:100%;block-size:100%;object-fit:cover}
.status{display:inline-flex;align-items:center;gap:.5rem;font-size:.88rem;font-weight:600;padding:.3rem .75rem;border-radius:999px;background:var(--soft);color:var(--ink);border:1px solid var(--line)}
.status::before{content:"";inline-size:.55rem;block-size:.55rem;border-radius:50%;background:var(--muted)}
.status.on::before{background:#1f9d55;box-shadow:0 0 0 4px rgba(31,157,85,.2)}
.status.off::before{background:#c2410c}
.facts{display:flex;flex-wrap:wrap;gap:.6rem 1.6rem;margin:2rem 0 0;padding:0;list-style:none;color:var(--muted);font-size:.92rem}
.facts li{display:flex;align-items:center;gap:.45rem}
.facts svg{color:var(--accent2)}
/* gallery */
.gal{display:grid;grid-template-columns:repeat(2,1fr);gap:.7rem}
.gal figure{margin:0;overflow:hidden;border-radius:var(--ri)}
.gal img{inline-size:100%;aspect-ratio:4/3;object-fit:cover;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.gal figure:hover img{transform:scale(1.04)}
@media(min-width:760px){.gal{grid-template-columns:2fr 1fr 1fr;grid-template-rows:auto auto}.gal figure:first-child{grid-row:span 2}.gal figure:first-child img{aspect-ratio:auto;block-size:100%}.gal figure:last-child{grid-column:span 2}.gal figure:last-child img{aspect-ratio:21/9}}
/* review placeholders: no invented reviews */
.ph{display:grid;gap:1rem}
.phc{border:1.5px dashed var(--line2);border-radius:var(--rc);padding:1.4rem;background:transparent}
.phc .q{color:var(--accent2);opacity:.8}
.phc .ln{display:block;block-size:.7rem;border-radius:99px;background:var(--line);margin:.55rem 0}
.phc .ln.w2{inline-size:82%}.phc .ln.w3{inline-size:58%}
.phc p{margin:.9rem 0 0;font-size:.88rem;color:var(--muted)}
.phnote{display:flex;gap:.9rem;align-items:flex-start;margin-top:1.2rem;padding:1rem 1.2rem;border-radius:var(--rc);background:var(--soft);color:var(--ink);font-size:.95rem}
.phnote svg{flex:none;color:var(--accent2);margin-top:.15rem}
/* forms */
.form{display:grid;gap:1rem}
.f2{display:grid;gap:1rem}
.fl{display:grid;gap:.35rem}
.fl>span,.fs legend{font-size:.88rem;font-weight:700;color:var(--ink)}
.fl input,.fl select,.fl textarea{font:inherit;font-size:1rem;color:var(--ink);background:var(--field);border:1.5px solid var(--line2);border-radius:12px;min-block-size:50px;padding:.6rem .85rem;inline-size:100%}
.fl textarea{min-block-size:6.5rem;resize:vertical}
.fl input:focus-visible,.fl select:focus-visible,.fl textarea:focus-visible{outline:3px solid var(--focus);outline-offset:1px;border-color:var(--accent)}
.fl input:user-invalid,.fl select:user-invalid{border-color:#c2410c}
.fl small{color:var(--muted);font-size:.8rem}
.fs{border:0;margin:0;padding:0;display:grid;gap:.45rem}
.chips{display:flex;flex-wrap:wrap;gap:.5rem}
.chips label{position:relative}
.chips input{position:absolute;opacity:0;inset:0;cursor:pointer}
.chips span{display:inline-flex;align-items:center;min-block-size:44px;padding:0 1rem;border-radius:999px;border:1.5px solid var(--line2);background:var(--field);font-weight:600;font-size:.94rem;cursor:pointer}
.chips input:checked+span{background:var(--accent);border-color:var(--accent);color:var(--on-accent)}
.chips input:focus-visible+span{outline:3px solid var(--focus);outline-offset:2px}
.fnote{font-size:.8rem;color:var(--muted);margin:0}
.ok{margin:0;padding:1rem 1.1rem;border-radius:12px;background:var(--soft);border:1px solid var(--line2);font-weight:600}
.ok:focus{outline:3px solid var(--focus)}
/* hours + map */
.hours{inline-size:100%;border-collapse:collapse;font-size:.98rem}
.hours th,.hours td{padding:.7rem 0;border-bottom:1px solid var(--line);text-align:left;font-weight:500}
.hours td{text-align:right;font-variant-numeric:tabular-nums}
.hours tr.today th,.hours tr.today td{color:var(--accent2);font-weight:800}
.hours tr.fest th,.hours tr.fest td{color:var(--accent2)}
.map{position:relative;margin:0;border-radius:var(--rc);overflow:hidden;border:1px solid var(--line);background:var(--soft)}
.map img{inline-size:100%;aspect-ratio:19/12;object-fit:cover}
.map .pin{position:absolute;left:50%;top:50%;translate:-50% -100%;color:var(--pin);filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))}
.map .pin::after{content:"";position:absolute;left:50%;bottom:-6px;translate:-50% 0;inline-size:16px;block-size:6px;border-radius:50%;background:rgba(0,0,0,.25)}
.map figcaption{position:absolute;inset:auto .5rem .5rem auto;font-size:.7rem;padding:.15rem .45rem;border-radius:6px;background:rgba(255,255,255,.88);color:#222}
.map figcaption a{color:#222}
.maplink{display:inline-flex;align-items:center;gap:.4rem;min-block-size:44px;font-weight:700;margin-top:.5rem}
.contact p{margin:0 0 1rem}
.contact b{display:block;font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:.1rem}
.contact small{color:var(--muted)}
/* faq */
.faq{display:grid;gap:.6rem;max-width:52rem}
.faq details{border:1px solid var(--line);border-radius:14px;background:var(--surface)}
.faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:1rem 1.2rem;font-weight:700;min-block-size:54px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-size:1.4rem;line-height:1;color:var(--accent2);transition:rotate .2s}
.faq details[open] summary::after{rotate:45deg}
.faq details p{margin:0;padding:0 1.2rem 1.1rem;color:var(--muted)}
/* footer */
.foot{background:var(--dark);color:var(--on-dark);padding-block:3.4rem 2.2rem;font-size:.95rem}
.foot .cols{display:grid;gap:2rem}
.foot h2{font-size:1.5rem;margin-bottom:.4rem;color:var(--on-dark)}
.foot h3{font:800 .74rem/1.4 system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--on-dark-muted);margin-bottom:.6rem}
.foot p{margin:.15rem 0;color:var(--on-dark-muted)}
.foot a{color:var(--on-dark)}
.foot .legal{margin-top:2.4rem;padding-top:1.2rem;border-top:1px solid rgba(255,255,255,.14);font-size:.82rem;color:var(--on-dark-muted)}
/* mobile action bar */
.mcta{position:fixed;inset-inline:0;bottom:0;z-index:45;display:flex;gap:.55rem;padding:.6rem max(.75rem,env(safe-area-inset-right,0px)) max(.6rem,env(safe-area-inset-bottom,0px)) max(.75rem,env(safe-area-inset-left,0px));background:var(--hdr);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-top:1px solid var(--line)}
.mcta a{flex:1;min-block-size:50px;display:flex;align-items:center;justify-content:center;gap:.45rem;font-weight:700;font-size:1rem;text-decoration:none;border-radius:var(--br);background:var(--accent);color:var(--on-accent)}
.mcta a.o{background:var(--surface);color:var(--ink);border:1.5px solid var(--line2)}
@media(max-width:899px){html{scroll-padding-bottom:calc(5rem + env(safe-area-inset-bottom,0px))}body{padding-bottom:calc(4.6rem + env(safe-area-inset-bottom,0px))}}
/* agency block */
.agency{background:#0b0b10;color:#e4e4e7;font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;padding:3.4rem 0 3.8rem}
.agency .wrap{max-width:780px;text-align:center}
.agency .atag{display:inline-block;font-size:.74rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#a1a1aa;border:1px solid #3f3f46;border-radius:999px;padding:.25rem .7rem}
.agency h2{font:700 clamp(1.4rem,3.5vw,1.9rem)/1.2 system-ui,sans-serif;color:#fff;margin:.9rem 0 .6rem}
.agency p{margin:.35rem auto;color:#d4d4d8;max-width:62ch}
.agency .btns{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin-top:1.3rem}
.agency .btns a{min-block-size:48px;display:inline-flex;align-items:center;padding:0 1.3rem;border-radius:999px;font-weight:700;text-decoration:none}
.agency .b1{background:linear-gradient(90deg,#ff5ee6,#b45cff,#3fe6f2);color:#14041a}.agency .b2{border:1px solid #71717a;color:#fff}
.agency small{display:block;margin-top:1.4rem;color:#a1a1aa;font-size:.82rem;line-height:1.7}
.agency small a{color:#e4e4e7}
@media(max-width:480px){.logo{font-size:1.05rem}.logo small{font-size:.6rem;letter-spacing:.14em}.lang a,.lang span{min-inline-size:34px;padding:0 .45rem}.site .wrap{gap:.5rem}}
/* layout breakpoints */
@media(min-width:640px){.f2{grid-template-columns:1fr 1fr}.ph{grid-template-columns:repeat(3,1fr)}.grid2{grid-template-columns:1fr 1fr}.grid4{grid-template-columns:1fr 1fr}}
@media(min-width:900px){
 .dnav{display:block}.mbtn{display:none}.site .btn.sm{display:inline-flex}
 .grid3{grid-template-columns:repeat(3,1fr)}.grid4{grid-template-columns:repeat(4,1fr)}
 .foot .cols{grid-template-columns:1.4fr 1fr 1fr}
 .mcta{display:none}
}
/* scroll reveal (progressive enhancement, off for reduced motion) */
@media (prefers-reduced-motion:no-preference){
 @supports (animation-timeline:view()){
  .rv{animation:rv-in linear both;animation-timeline:view();animation-range:entry 0% entry 35%}
  @keyframes rv-in{from{opacity:0;translate:0 28px}to{opacity:1;translate:0 0}}
 }
 .hero .anim{animation:hero-in .8s cubic-bezier(.2,.7,.2,1) both}
 .hero .anim2{animation:hero-in .8s .12s cubic-bezier(.2,.7,.2,1) both}
 @keyframes hero-in{from{opacity:0;translate:0 14px}}
}
"""

JS = """(()=>{const d=document;
const s=d.querySelector('[data-hours]');
if(s){try{const H=JSON.parse(s.dataset.hours),L=s.dataset.l.split('|');
const p=new Intl.DateTimeFormat('en-GB',{timeZone:s.dataset.tz,weekday:'short',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date());
const g=t=>p.find(x=>x.type==t).value,w={Sun:0,Mon:1,Tue:2,Wed:3,Thu:4,Fri:5,Sat:6}[g('weekday')],m=+g('hour')*60+ +g('minute');
const o=(H[w]||[]).some(r=>m>=r[0]&&m<r[1]);s.textContent=o?L[0]:L[1];s.classList.add(o?'on':'off');s.hidden=false;
d.querySelectorAll('[data-days~="'+w+'"]').forEach(r=>r.classList.add('today'));}catch(e){}}
const c=d.querySelector('[data-count]');
if(c){const n=Math.ceil((new Date(c.dataset.count+'T00:00:00')-new Date())/864e5);if(n>0){c.textContent=c.dataset.l.replace('#',n);c.hidden=false;}}
d.querySelectorAll('form[data-demo]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const o=f.querySelector('.ok');o.textContent=f.dataset.demo;o.hidden=false;o.focus();}));
d.querySelectorAll('[popover] a').forEach(a=>a.addEventListener('click',()=>a.closest('[popover]').hidePopover()));
})();"""


def font_face(key: str, root: str = "") -> str:
    """Inline the base64 @font-face (demos/assets/fonts/<key>.css) so pages need no extra request."""
    import pathlib
    css = (pathlib.Path(__file__).parent / "demos" / "assets" / "fonts" / f"{key}.css").read_text(encoding="utf-8")
    return "".join(l for l in css.splitlines() if l.startswith("@font-face"))


def theme_css(t: dict) -> str:
    return ":root{" + ";".join(f"--{k}:{v}" for k, v in t.items()) + "}"


# ------------------------------------------------------------------ helpers
L10N = {
    "pt": dict(sections="Secções", menu="Menu", skip="Saltar para o conteúdo", lang="Idioma", quick="Ações rápidas",
               open="Aberto agora", closed="Fechado agora", maps="Abrir no Google Maps", approx="Localização aproximada (demo)",
               osm="Mapa", rev_h="Espaço para as suas avaliações", rev_k="Avaliações",
               rev_p="Aqui aparecem as avaliações reais do seu perfil Google, com ligação direta. Numa demo não inventamos opiniões nem estrelas.",
               rev_card="Avaliação real do Google", rev_note="No seu site: as avaliações mais recentes, a média e o botão “Deixar avaliação”, ligados ao seu perfil Google.",
               faq_k="Dúvidas", faq="Perguntas frequentes", demo_sent="Demo: nada foi enviado. No seu site, este pedido chega-lhe de imediato por e-mail ou WhatsApp.",
               form_note="Demo: o formulário não envia dados.", name="Nome", phone="Telemóvel", email="E-mail", notes="Notas (opcional)",
               hours="Horário", where="Onde estamos", contact="Contacto", fict="(fictício)", address="Morada",
               closed_d="Fechado", label="demo – negócio fictício", foot_legal="negócio fictício, criado para demonstração. Nomes, contactos, preços e horários são inventados."),
    "en": dict(sections="Sections", menu="Menu", skip="Skip to content", lang="Language", quick="Quick actions",
               open="Open now", closed="Closed now", maps="Open in Google Maps", approx="Approximate location (demo)",
               osm="Map", rev_h="Space for your customer reviews", rev_k="Reviews",
               rev_p="Your real Google reviews appear here, linked to your profile. We never make up reviews or star ratings for a demo.",
               rev_card="Real Google review", rev_note="On your site: your latest reviews, your average rating and a “Leave a review” button, linked to your Google profile.",
               faq_k="Good to know", faq="Frequently asked questions", demo_sent="Demo: nothing was sent. On your real site this request reaches you instantly by email or WhatsApp.",
               form_note="Demo: this form does not send any data.", name="Name", phone="Phone", email="Email", notes="Notes (optional)",
               hours="Opening hours", where="Find us", contact="Contact", fict="(fictional)", address="Address",
               closed_d="Closed", label="demo – fictional business", foot_legal="fictional business, created as a demo. Names, contacts, prices and opening hours are invented."),
    "de": dict(sections="Bereiche", menu="Menü", skip="Zum Inhalt springen", lang="Sprache", quick="Schnellaktionen",
               open="Jetzt geöffnet", closed="Jetzt geschlossen", maps="In Google Maps öffnen", approx="Ungefähre Lage (Demo)",
               osm="Karte", rev_h="Platz für Ihre Kundenstimmen", rev_k="Bewertungen",
               rev_p="Hier erscheinen Ihre echten Google-Bewertungen, direkt mit Ihrem Profil verknüpft. Für eine Demo erfinden wir keine Bewertungen und keine Sterne.",
               rev_card="Echte Google-Bewertung", rev_note="Auf Ihrer Website: die neuesten Bewertungen, der Durchschnitt und ein Button „Bewertung schreiben“, verknüpft mit Ihrem Google-Profil.",
               faq_k="Gut zu wissen", faq="Häufige Fragen", demo_sent="Demo: Es wurde nichts gesendet. Auf Ihrer echten Website kommt diese Anfrage sofort per E-Mail oder WhatsApp bei Ihnen an.",
               form_note="Demo: Dieses Formular sendet keine Daten.", name="Name", phone="Telefon", email="E-Mail", notes="Anmerkungen (optional)",
               hours="Öffnungszeiten", where="So finden Sie uns", contact="Kontakt", fict="(fiktiv)", address="Adresse",
               closed_d="Geschlossen", label="Demo – fiktiver Betrieb", foot_legal="fiktiver Betrieb, als Demo erstellt. Namen, Kontakte, Preise und Öffnungszeiten sind erfunden."),
}


def hero_img(alt: str, sizes: str, prefix: str = "", slug: str = "") -> str:
    w, h = IMG[slug]["hero"]
    return (f'<img class="hero-img" src="{prefix}img/hero-960.svg" srcset="{prefix}img/hero-560.svg 560w, {prefix}img/hero-960.svg 960w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{_e(alt)}" fetchpriority="high" decoding="async">')


def img(src: str, alt: str, w: int, h: int, cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" width="{w}" height="{h}" alt="{_e(alt)}" loading="lazy" decoding="async">'


def gallery(alts: list[str], prefix: str = "") -> str:
    return '<div class="gal rv">' + "".join(
        f'<figure>{img(f"{prefix}img/g{i}.svg", a, 600, 450)}</figure>' for i, a in enumerate(alts, 1)) + "</div>"


def sh(eyebrow: str, h2: str, p: str = "", hid: str = "") -> str:
    i = f' id="{hid}"' if hid else ""
    return f'<div class="sh rv"><p class="eyebrow">{eyebrow}</p><h2{i}>{h2}</h2>{f"<p>{p}</p>" if p else ""}</div>'


def reviews(lang: str) -> str:
    t = L10N[lang]
    card = (f'<div class="phc" aria-hidden="true"><span class="q">{QUOTE_SVG}</span><span class="ln"></span><span class="ln w2"></span>'
            f'<span class="ln w3"></span><p>{t["rev_card"]}</p></div>')
    return (f'<div class="ph rv">{card * 3}</div>'
            f'<p class="phnote rv">{CHECK_SVG}<span>{t["rev_note"]}</span></p>')


def reviews_section(lang: str, sid: str = "avaliacoes", cls: str = "s wrap") -> str:
    t = L10N[lang]
    return f'<section class="{cls}" id="{sid}">{sh(t["rev_k"], t["rev_h"], t["rev_p"])}{reviews(lang)}</section>'


def field(label: str, name: str, kind: str = "text", ac: str = "", req: bool = True, extra: str = "", hint: str = "") -> str:
    a = f' autocomplete="{ac}"' if ac else ""
    r = " required" if req else ""
    h = f"<small>{hint}</small>" if hint else ""
    if kind == "textarea":
        ctl = f'<textarea name="{name}"{r}{extra}></textarea>'
    else:
        ctl = f'<input type="{kind}" name="{name}"{a}{r}{extra}>'
    return f'<label class="fl"><span>{label}</span>{ctl}{h}</label>'


def select(label: str, name: str, opts: list[str], req: bool = True) -> str:
    o = "".join(f"<option>{_e(x)}</option>" for x in opts)
    return f'<label class="fl"><span>{label}</span><select name="{name}"{" required" if req else ""}>{o}</select></label>'


def chips(legend: str, name: str, opts: list[str], checked: int = 0) -> str:
    c = "".join(f'<label><input type="radio" name="{name}" value="{_e(x)}"{" checked" if i == checked else ""}><span>{x}</span></label>'
                for i, x in enumerate(opts))
    return f'<fieldset class="fs"><legend>{legend}</legend><div class="chips">{c}</div></fieldset>'


def name_phone(lang: str, email: bool = False) -> str:
    t = L10N[lang]
    third = field(t["email"], "email", "email", "email") if email else ""
    return f'<div class="f2">{field(t["name"], "nome", "text", "name")}{field(t["phone"], "tel", "tel", "tel")}</div>{third}'


def form(lang: str, fid: str, inner: str, submit: str, note: str = "") -> str:
    t = L10N[lang]
    return (f'<form class="form card rv" id="{fid}" action="#{fid}" data-demo="{_e(t["demo_sent"])}">{inner}'
            f'<button class="btn" type="submit">{submit}</button><p class="fnote">{t["form_note"]} {note}</p>'
            f'<p class="ok" role="status" tabindex="-1" hidden></p></form>')


def hours_table(lang: str, rows: list, sched: dict, tz: str) -> str:
    """rows: (label, text, days 'n n', festive). sched: {weekday: [[start_min, end_min], ...]} (0=Sunday)."""
    t = L10N[lang]
    tr = ""
    for a, b, d, fest in rows:
        attrs = (f' data-days="{d}"' if d else "") + (' class="fest"' if fest else "")
        tr += f'<tr{attrs}><th scope="row">{a}</th><td>{b}</td></tr>'
    st = (f'<p style="margin:0 0 .6rem"><span class="status" data-hours="{_e(_json.dumps(sched, separators=(",", ":")))}" '
          f'data-tz="{tz}" data-l="{t["open"]}|{t["closed"]}" hidden></span></p>')
    return st + f'<table class="hours">{tr}</table>'


def map_block(lang: str, prefix: str, alt: str, q: str) -> str:
    t = L10N[lang]
    return (f'<figure class="map rv">{img(prefix + "img/map.svg", alt, 760, 480)}'
            f'<span class="pin">{_ico(PIN_PATH, 44)}</span>'
            f'<figcaption>{t["approx"]} · {t["osm"]} © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a></figcaption></figure>'
            f'<a class="maplink" href="https://www.google.com/maps/search/?api=1&amp;query={q}">{PIN_SVG} {t["maps"]}</a>')


def faq_section(lang: str, items: list, cls: str = "s wrap") -> str:
    t = L10N[lang]
    inner = '<div class="faq rv">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"
    return f'<section class="{cls}" id="faq">{sh(t["faq_k"], t["faq"])}{inner}</section>'


def lang_switch(slug: str, lang: str) -> str:
    t = L10N[lang]
    here = rel(slug, lang)
    up = "../" * here.count("/")
    out = ""
    for l in LANGS:
        if l == lang:
            out += f'<span aria-current="true">{l.upper()}</span>'
        else:
            out += f'<a href="{up}{rel(slug, l)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}">{l.upper()}</a>'
    return f'<div class="lang" role="group" aria-label="{t["lang"]}">{out}</div>'


def header(slug: str, lang: str, logo: str, links: list, cta: tuple) -> str:
    t = L10N[lang]
    lis = "".join(f'<li><a href="#{i}">{n}</a></li>' for i, n in links)
    return f"""<header class="site"><div class="wrap">
  {logo}
  <nav class="dnav" aria-label="{t["sections"]}"><ul>{lis}</ul></nav>
  <div class="hr">{lang_switch(slug, lang)}<a class="btn sm" href="#{cta[0]}">{cta[1]}</a>
    <button class="mbtn" type="button" popovertarget="mnav" aria-label="{t["menu"]}">{MENU_SVG}</button></div>
  <div class="mnav" id="mnav" popover><nav aria-label="{t["sections"]} ({t["menu"]})"><ul>{lis}</ul></nav></div>
</div></header>"""


def mcta(lang: str, a: tuple, b: tuple) -> str:
    return (f'<nav class="mcta" aria-label="{L10N[lang]["quick"]}"><a href="#{a[0]}">{a[1]}</a>'
            f'<a class="o" href="#{b[0]}">{b[1]}</a></nav>')


def footer(lang: str, name: str, tagline: str, cols: list) -> str:
    c = "".join(f'<div><h3>{h}</h3>{"".join(f"<p>{x}</p>" for x in ls)}</div>' for h, ls in cols)
    return f"""<footer class="foot"><div class="wrap">
  <div class="cols"><div><h2>{name}</h2><p>{tagline}</p></div>{c}</div>
  <p class="legal">© {name} – {L10N[lang]["foot_legal"]}</p>
</div></footer>"""


WEB = {"pt": "pt/websites/", "en": "websites/", "de": "de/websites/"}


def demo_mark(lang: str, pkg: str, root: str) -> str:
    a = f'<a href="{root}{WEB[lang]}#{PKG[pkg][0]}">{pkg}</a>'
    txt = {"pt": f"Negócio fictício · exemplo do pacote {a} da Desire Agency",
           "en": f"Fictional business · example of the {a} package by Desire Agency",
           "de": f"Fiktiver Betrieb · Beispiel für das Paket {a} der Desire Agency"}[lang]
    return f'<p class="dmark" role="note"><b>Demo</b>{txt}</p>'


AGENCY = {
    "pt": dict(tag="Exemplo / demo – negócio fictício", h="Quer um site assim para o seu negócio?", m="Esta demo corresponde ao pacote",
               pay="Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento.", see="Ver o pacote", q="Pedir orçamento",
               cred="Fotografias CC0 (StockSnap.io), mapas © OpenStreetMap, tipos de letra SIL OFL – <a href=\"{r}demos/credits.txt\">créditos</a> · <a href=\"{r}demos/\">Todas as demos</a>"),
    "en": dict(tag="Example / demo – fictional business", h="Want a site like this for your business?", m="This demo matches our",
               pay="Payment after you approve the site. Access and files are handed over once payment is received. No deposit.", see="See the package", q="Ask for a quote",
               cred="Photos CC0 (StockSnap.io), maps © OpenStreetMap, fonts SIL OFL – <a href=\"{r}demos/credits.txt\">credits</a> · <a href=\"{r}demos/en/\">All demos</a>"),
    "de": dict(tag="Beispiel / Demo – fiktiver Betrieb", h="Sie möchten so eine Website für Ihren Betrieb?", m="Diese Demo entspricht unserem Paket",
               pay="Zahlung erst nach Fertigstellung, keine Anzahlung.", see="Paket ansehen", q="Angebot anfragen",
               cred="Fotos CC0 (StockSnap.io), Karten © OpenStreetMap, Schriften SIL OFL – <a href=\"{r}demos/credits.txt\">Nachweise</a> · <a href=\"{r}demos/de/\">Alle Demos</a>"),
}


# Startangebot (until 31.12.2026, no conditions). Remove after 31 December 2026.
OFFER = {
    "pt": "Até 31 de dezembro de 2026, os primeiros clientes têm 25% de desconto sobre os preços públicos dos pacotes de websites.",
    "en": "Until 31 December 2026, the first clients get 25% off our public website packages.",
    "de": "Bis 31. Dezember 2026 erhalten die ersten Kunden 25 % auf die öffentlichen Preise der Website-Pakete.",
}

def agency(lang: str, pkg: str, root: str, what: str) -> str:
    anchor, price = PKG[pkg]
    a = AGENCY[lang]
    pk = f"<strong>{pkg}</strong>"
    m = f"{a['m']} {pk}, {price[lang]}." if lang != "en" else f"{a['m']} {pk} package, {price['en']}."
    return f"""
<section class="agency" aria-label="Desire Agency">
  <div class="wrap">
    <span class="atag">{a["tag"]}</span>
    <h2>{a["h"]}</h2>
    <p>{what} {m}</p>
    <p>{VAT[lang]} {a["pay"]} {OFFER[lang]}</p>
    <div class="btns"><a class="b1" href="{root}{WEB[lang]}#{anchor}">{a["see"]} {pkg} →</a><a class="b2" href="{root}{WEB[lang]}#contacto">{a["q"]}</a></div>
    <small>{a["cred"].format(r=root)}</small>
  </div>
</section>"""


def doc(*, slug: str, lang: str, title: str, desc: str, site: str, theme: dict, font: str, css: str,
        body: str, pkg: str, what: str, sizes: str) -> str:
    t = L10N[lang]
    here = rel(slug, lang)
    root = "../" * (here.count("/") + 1)
    pre = "" if PRIMARY[slug] == lang else "../"
    alts = "".join(f'\n  <link rel="alternate" hreflang="{HTML_LANG[l]}" href="{site}/demos/{rel(slug, l)}">' for l in LANGS)
    alts += f'\n  <link rel="alternate" hreflang="x-default" href="{site}/demos/{rel(slug, PRIMARY[slug])}">'
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="robots" content="noindex, follow">
  <title>{_e(title)} ({t["label"]})</title>
  <meta name="description" content="{_e(desc)}">
  <link rel="canonical" href="{site}/demos/{here}">{alts}
  <meta name="theme-color" content="{theme["dark"]}">
  <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
  <link rel="preload" as="image" href="{pre}img/hero-960.svg" imagesrcset="{pre}img/hero-560.svg 560w, {pre}img/hero-960.svg 960w" imagesizes="{sizes}" fetchpriority="high">
  <style>{font_face(font)}{theme_css(theme)}{BASE_CSS}{css}</style>
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
{demo_mark(lang, pkg, root)}
{body}
{agency(lang, pkg, root, what)}
<script>{JS}</script>
</body>
</html>
"""


def ctx(slug: str, lang: str) -> tuple:
    """(image prefix) for a demo page in a language."""
    return "" if PRIMARY[slug] == lang else "../"


# ================================================================== barbearia (PT, Vitrine)
BARBER_T = {"bg": "#121110", "surface": "#1a1815", "soft": "#1f1c18", "field": "#15130f", "ink": "#efe9df", "muted": "#b3a998",
            "line": "#2c2823", "line2": "#4a4338", "accent": "#d8b26a", "on-accent": "#16130f", "accent2": "#d8b26a",
            "link": "#e3c486", "focus": "#f0d49a", "hdr": "rgba(18,17,16,.86)", "dark": "#0c0b0a", "on-dark": "#efe9df",
            "on-dark-muted": "#b3a998", "pin": "#d8b26a", "hf": '"Oswald","Arial Narrow",system-ui,sans-serif', "hw": "600",
            "br": "3px", "rc": "6px", "ri": "4px"}
BARBER_CSS = """
h1,h2,.logo,.btn,.mcta a,.svc h3{text-transform:uppercase;letter-spacing:.02em}
.logo{letter-spacing:.14em;font-size:1.2rem}
.btn{letter-spacing:.08em;font-family:var(--hf);font-weight:600}
.hero{display:grid;gap:2.4rem;align-items:center}
.hero{padding-top:0}
.hero h1{font-size:clamp(3rem,10vw,5.1rem);line-height:.95}
.hero h1 em{font-style:normal;color:var(--accent);display:block}
.hmedia{position:relative;aspect-ratio:4/3.4;margin-inline:calc(-1*clamp(1.15rem,4.5vw,2.4rem));order:-1}
.hmedia::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,17,16,0) 50%,#121110)}
.hmedia .tag{position:absolute;z-index:2;left:clamp(1.15rem,4.5vw,2.4rem);bottom:1rem;display:flex;align-items:center;gap:.5rem;background:rgba(12,11,10,.85);border:1px solid var(--line2);padding:.55rem .9rem;border-radius:4px;font-size:.88rem;font-weight:600;backdrop-filter:blur(6px)}
.hmedia .tag svg{color:var(--accent)}
.svc{display:grid;gap:0 3.4rem}
.svc li{display:grid;grid-template-columns:auto 1fr auto;align-items:baseline;gap:.25rem .8rem;padding:1.15rem 0;border-bottom:1px solid var(--line)}
.svc li::after{content:"";grid-column:2;grid-row:1;border-bottom:1px dotted var(--line2);translate:0 -.35rem}
.svc h3{font-size:1.22rem;font-weight:500;grid-column:1}
.svc .p{grid-column:3;grid-row:1;font:600 1.3rem var(--hf);color:var(--accent)}
.svc small{grid-column:1/-1;color:var(--muted);font-size:.92rem}
.svc{list-style:none;margin:0;padding:0}
.book{display:grid;gap:1.6rem;align-items:stretch}
.book .side{position:relative;border-radius:6px;overflow:hidden;min-block-size:18rem}
.book .side img{position:absolute;inset:0;inline-size:100%;block-size:100%;object-fit:cover;filter:grayscale(1) contrast(1.05)}
.book .side::after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(12,11,10,.92) 8%,rgba(12,11,10,.15) 60%)}
.book .side div{position:absolute;z-index:1;inset:auto 1.4rem 1.4rem}
.book .side h3{font-size:1.7rem;text-transform:uppercase;margin-bottom:.4rem}
.book .side p{margin:0;color:var(--muted)}
.visit{display:grid;gap:1.6rem}
@media(min-width:900px){
 .hero{grid-template-columns:1.1fr .9fr;gap:3.6rem}
 .hero{padding-top:3.4rem}
 .hmedia{order:0;margin:0;aspect-ratio:4/4.3;max-block-size:76vh;border-radius:4px;overflow:hidden;outline:1px solid var(--line2);outline-offset:12px}
 .hmedia::after{background:linear-gradient(90deg,rgba(18,17,16,.35),rgba(18,17,16,0) 40%)}
 .hmedia .tag{left:1.2rem;bottom:1.2rem}
 .svc{grid-template-columns:1fr 1fr}
 .book{grid-template-columns:.9fr 1.1fr}
 .visit{grid-template-columns:1fr 1fr 1.3fr}
}
"""


BARBER_TXT = {
    "pt": dict(
        nav=[("servicos", "Serviços"), ("espaco", "O espaço"), ("marcar", "Marcação"), ("visitar", "Horário")], cta="Marcar",
        sub="Barbearia · Arroios", kicker="Barbearia em Arroios · desde 2012",
        h1="Corte clássico. <em>Barba à navalha.</em> Sem pressa.",
        lede="Três cadeiras, toalha quente e boa conversa. Marque online em 30 segundos – confirmamos no próprio dia.",
        b1="Marcar agora", b2="Ver serviços", facts=["Ter–Sáb, até às 20h", "3 min do metro Arroios", "Dinheiro, cartão, MB WAY"],
        alt="Cadeira de barbeiro clássica em couro vermelho junto à bancada com navalhas e pincéis", tag="Resposta no próprio dia",
        svc_k="Serviços &amp; preços", svc_h="Preço fixo, sem surpresas", svc_p="Todos os serviços incluem lavagem e acabamento. Pagamento em dinheiro, cartão ou MB WAY.",
        svc=[("Corte clássico", "Tesoura e máquina, lavagem incluída · 30 min", 14), ("Barba à navalha", "Toalha quente, óleo e bálsamo · 25 min", 12),
             ("Corte + barba", "O ritual completo · 50 min", 24), ("Fade / degradê", "Acabamento à navalha · 40 min", 16),
             ("Corte criança", "Até aos 12 anos · 25 min", 10), ("Pai &amp; filho", "Dois cortes, uma cadeira de cada vez", 22)],
        note="Preços de exemplo – negócio fictício.",
        gal_k="O espaço", gal_h="Ferramentas de sempre, tratadas com cuidado",
        gal=["Taça de barbear em metal com pincel e navalhas sobre a bancada", "Tesouras penduradas na parede de madeira", "Barbeiro a cortar o cabelo de um cliente na cadeira", "Barba a ser aparada à navalha"],
        bk_k="Marcação online", bk_h="Escolha o serviço, o dia e a hora", bk_p="Sem chamadas nem esperas. Recebe a confirmação por SMS ou WhatsApp.",
        bk_alt="Barbeiro a trabalhar numa barbearia tradicional, a preto e branco", walk_h="Sem marcação?", walk_p="Também atendemos ao balcão, se houver cadeira livre.",
        f_svc="Serviço", f_day="Dia", f_barber="Barbeiro", barbers=["Sem preferência", "Cadeira 1", "Cadeira 2", "Cadeira 3"], f_time="Hora preferida",
        f_send="Pedir marcação", f_note="No site real, a marcação chega por WhatsApp ou e-mail.",
        vis_k="Visite-nos", vis_h="Horário &amp; contacto", vis_p="A dois passos do metro de Arroios.",
        days=["Segunda", "Terça – Sexta", "Sábado", "Domingo"], addr="Rua Inventada, 00 – Arroios, Lisboa", tel_l="Telefone / WhatsApp",
        map_alt="Mapa de Arroios, Lisboa, com a zona da barbearia assinalada", call="Ligar",
        faq=[("Preciso de marcar?", "Recomendamos marcar, sobretudo ao sábado. Sem marcação atendemos se houver cadeira livre."),
             ("Quanto tempo demora um corte?", "Cerca de 30 minutos. Corte + barba ronda os 50 minutos."),
             ("Que formas de pagamento aceitam?", "Dinheiro, cartão e MB WAY."),
             ("Cortam cabelo a crianças?", "Sim, até aos 12 anos, com tempo e paciência – e há o serviço Pai &amp; filho.")],
        tagline="Barbearia clássica em Arroios, Lisboa.", fh=["Ter–Sex 10:00–20:00", "Sáb 09:00–18:00", "Dom e Seg fechado"],
        title="Barbearia Navalha d'Ouro", desc="Exemplo de site de uma página para uma barbearia em Lisboa (negócio fictício).",
        what="Uma página com preços, galeria, marcação online, horário com indicação “aberto agora”, mapa e botão de marcação fixo no telemóvel – em português, inglês e alemão.",
    ),
    "en": dict(
        nav=[("servicos", "Services"), ("espaco", "The shop"), ("marcar", "Booking"), ("visitar", "Hours")], cta="Book",
        sub="Barbershop · Arroios", kicker="Barbershop in Arroios, Lisbon · since 2012",
        h1="Classic cuts. <em>Straight-razor shaves.</em> No rush.",
        lede="Three chairs, hot towels and good conversation. Book online in 30 seconds – we confirm the same day.",
        b1="Book now", b2="See services", facts=["Tue–Sat, until 8 pm", "3 min from Arroios metro", "Cash, card, MB WAY"],
        alt="Classic red leather barber chair next to a counter with razors and brushes", tag="Same-day reply",
        svc_k="Services &amp; prices", svc_h="Fixed prices, no surprises", svc_p="Every service includes a wash and finish. Pay by cash, card or MB WAY.",
        svc=[("Classic cut", "Scissors and clippers, wash included · 30 min", 14), ("Razor shave", "Hot towel, oil and balm · 25 min", 12),
             ("Cut + beard", "The full ritual · 50 min", 24), ("Skin fade", "Finished with a razor · 40 min", 16),
             ("Kids' cut", "Up to age 12 · 25 min", 10), ("Father &amp; son", "Two cuts, one chair at a time", 22)],
        note="Example prices – fictional business.",
        gal_k="The shop", gal_h="Traditional tools, looked after properly",
        gal=["Metal shaving bowl with a brush and razors on the counter", "Scissors hanging on a wooden wall", "Barber cutting a client's hair in the chair", "Beard being trimmed with a razor"],
        bk_k="Online booking", bk_h="Pick your service, day and time", bk_p="No phone calls, no waiting. You get a confirmation by text or WhatsApp.",
        bk_alt="Barber at work in a traditional barbershop, black and white", walk_h="No appointment?", walk_p="Walk-ins are welcome whenever a chair is free.",
        f_svc="Service", f_day="Day", f_barber="Barber", barbers=["No preference", "Chair 1", "Chair 2", "Chair 3"], f_time="Preferred time",
        f_send="Request booking", f_note="On the real site, bookings arrive by WhatsApp or email.",
        vis_k="Visit us", vis_h="Hours &amp; contact", vis_p="A short walk from Arroios metro station.",
        days=["Monday", "Tuesday – Friday", "Saturday", "Sunday"], addr="Rua Inventada, 00 – Arroios, Lisbon", tel_l="Phone / WhatsApp",
        map_alt="Map of Arroios, Lisbon, with the barbershop's area marked", call="Call",
        faq=[("Do I need to book?", "We recommend it, especially on Saturdays. Walk-ins are welcome when a chair is free."),
             ("How long does a cut take?", "About 30 minutes. A cut and beard trim takes around 50 minutes."),
             ("How can I pay?", "Cash, card and MB WAY."),
             ("Do you cut children's hair?", "Yes, up to age 12, with plenty of patience – and there is a father &amp; son service.")],
        tagline="Classic barbershop in Arroios, Lisbon.", fh=["Tue–Fri 10:00–20:00", "Sat 09:00–18:00", "Sun & Mon closed"],
        title="Navalha d'Ouro Barbershop", desc="Example one-page website for a barbershop in Lisbon (fictional business).",
        what="One page with prices, gallery, online booking, opening hours with a live “open now” label, a map and a sticky booking button on mobile – in Portuguese, English and German.",
    ),
    "de": dict(
        nav=[("servicos", "Leistungen"), ("espaco", "Der Laden"), ("marcar", "Termin"), ("visitar", "Öffnungszeiten")], cta="Termin buchen",
        sub="Barbershop · Arroios", kicker="Barbershop in Arroios, Lissabon · seit 2012",
        h1="Klassischer Schnitt. <em>Rasur mit dem Messer.</em> Ohne Eile.",
        lede="Drei Stühle, heiße Tücher und gute Gespräche. Online in 30 Sekunden buchen – wir bestätigen noch am selben Tag.",
        b1="Jetzt Termin buchen", b2="Leistungen ansehen", facts=["Di–Sa bis 20 Uhr", "3 Min. von der Metro Arroios", "Bar, Karte, MB WAY"],
        alt="Klassischer roter Barbierstuhl aus Leder neben einer Theke mit Rasiermessern und Pinseln", tag="Antwort am selben Tag",
        svc_k="Leistungen &amp; Preise", svc_h="Festpreise, keine Überraschungen", svc_p="Alle Leistungen inklusive Waschen und Styling. Zahlung bar, mit Karte oder MB WAY.",
        svc=[("Klassischer Haarschnitt", "Schere und Maschine, inkl. Waschen · 30 Min.", 14), ("Rasur mit dem Messer", "Heißes Tuch, Öl und Balsam · 25 Min.", 12),
             ("Haarschnitt + Bart", "Das volle Ritual · 50 Min.", 24), ("Fade", "Mit dem Messer ausrasiert · 40 Min.", 16),
             ("Kinderhaarschnitt", "Bis 12 Jahre · 25 Min.", 10), ("Vater &amp; Sohn", "Zwei Schnitte, nacheinander", 22)],
        note="Beispielpreise – fiktiver Betrieb.",
        gal_k="Der Laden", gal_h="Traditionelles Werkzeug, mit Sorgfalt gepflegt",
        gal=["Rasierschale aus Metall mit Pinsel und Rasiermessern auf der Theke", "Scheren an einer Holzwand", "Barbier schneidet einem Kunden im Stuhl die Haare", "Bart wird mit dem Messer gestutzt"],
        bk_k="Online-Termin", bk_h="Leistung, Tag und Uhrzeit wählen", bk_p="Kein Anrufen, kein Warten. Die Bestätigung kommt per SMS oder WhatsApp.",
        bk_alt="Barbier bei der Arbeit in einem traditionellen Barbershop, schwarz-weiß", walk_h="Ohne Termin?", walk_p="Wenn ein Stuhl frei ist, bedienen wir Sie auch spontan.",
        f_svc="Leistung", f_day="Tag", f_barber="Barbier", barbers=["Egal", "Stuhl 1", "Stuhl 2", "Stuhl 3"], f_time="Wunschzeit",
        f_send="Termin anfragen", f_note="Auf der echten Website kommt die Buchung per WhatsApp oder E-Mail an.",
        vis_k="Besuchen Sie uns", vis_h="Öffnungszeiten &amp; Kontakt", vis_p="Nur ein paar Schritte von der Metro Arroios.",
        days=["Montag", "Dienstag – Freitag", "Samstag", "Sonntag"], addr="Rua Inventada, 00 – Arroios, Lissabon", tel_l="Telefon / WhatsApp",
        map_alt="Karte von Arroios, Lissabon, mit markiertem Bereich des Barbershops", call="Anrufen",
        faq=[("Muss ich einen Termin buchen?", "Wir empfehlen es, vor allem samstags. Ohne Termin bedienen wir Sie, sobald ein Stuhl frei ist."),
             ("Wie lange dauert ein Haarschnitt?", "Etwa 30 Minuten. Haarschnitt und Bart rund 50 Minuten."),
             ("Wie kann ich bezahlen?", "Bar, mit Karte und MB WAY."),
             ("Schneiden Sie auch Kindern die Haare?", "Ja, bis 12 Jahre, mit viel Geduld – und es gibt das Angebot Vater &amp; Sohn.")],
        tagline="Klassischer Barbershop in Arroios, Lissabon.", fh=["Di–Fr 10:00–20:00", "Sa 09:00–18:00", "So & Mo geschlossen"],
        title="Barbershop Navalha d'Ouro", desc="Beispiel-Website (One-Pager) für einen Barbershop in Lissabon (fiktiver Betrieb).",
        what="Eine Seite mit Preisen, Galerie, Online-Termin, Öffnungszeiten mit „Jetzt geöffnet“-Anzeige, Karte und fixiertem Buchungsbutton auf dem Handy – auf Portugiesisch, Englisch und Deutsch.",
    ),
}


def barbearia(site: str, lang: str = "pt") -> str:
    slug = "barbearia"
    t, L = BARBER_TXT[lang], L10N[lang]
    pre = ctx(slug, lang)
    items = "".join(f'<li><h3>{n}</h3><span class="p">{money(p, "EUR", lang)}</span><small>{d}</small></li>' for n, d, p in t["svc"])
    dd = t["days"]
    rows = [(dd[0], L["closed_d"], "1", False), (dd[1], "10:00 – 20:00", "2 3 4 5", False),
            (dd[2], "09:00 – 18:00", "6", False), (dd[3], L["closed_d"], "0", False)]
    sched = {d: [[600, 1200]] for d in (2, 3, 4, 5)} | {6: [[540, 1080]]}
    bform = (select(t["f_svc"], "servico", [n.replace("&amp;", "&") for n, _, _ in t["svc"]])
             + f'<div class="f2">{field(t["f_day"], "dia", "date")}{select(t["f_barber"], "barbeiro", t["barbers"], False)}</div>'
             + chips(t["f_time"], "hora", ["10:00", "11:30", "14:00", "15:30", "17:00", "18:30"]) + name_phone(lang))
    logo = f'<a class="logo" href="#main">Navalha d\'Ouro<small>{t["sub"]}</small></a>'
    f = t["facts"]
    body = f"""
{header(slug, lang, logo, t["nav"], ("marcar", t["cta"]))}
<main id="main">
<section class="wrap hero">
  <div class="anim">
    <p class="eyebrow">{t["kicker"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="row"><a class="btn" href="#marcar">{CAL_SVG} {t["b1"]}</a><a class="btn o" href="#servicos">{t["b2"]}</a></div>
    <ul class="facts"><li>{CLOCK_SVG} {f[0]}</li><li>{PIN_SVG} {f[1]}</li><li>{CHECK_SVG} {f[2]}</li></ul>
  </div>
  <div class="hmedia anim2">{hero_img(t["alt"], "(min-width:900px) 46vw, 100vw", pre, slug)}
    <p class="tag">{CHAT_SVG} {t["tag"]}</p></div>
</section>
<section class="s alt" id="servicos"><div class="wrap">
  {sh(t["svc_k"], t["svc_h"], t["svc_p"])}
  <ul class="svc rv">{items}</ul>
  <p class="note">{t["note"]}</p>
</div></section>
<section class="s wrap" id="espaco" aria-labelledby="gal-h">
  {sh(t["gal_k"], t["gal_h"], "", "gal-h")}
  {gallery(t["gal"], pre)}
</section>
<section class="s alt" id="marcar"><div class="wrap">
  {sh(t["bk_k"], t["bk_h"], t["bk_p"])}
  <div class="book">
    <div class="side rv">{img(pre + "img/book.svg", t["bk_alt"], 560, 700)}
      <div><h3>{t["walk_h"]}</h3><p>{t["walk_p"]}</p></div></div>
    {form(lang, "fmarcar", bform, f"{CAL_SVG} {t['f_send']}", t["f_note"])}
  </div>
</div></section>
{reviews_section(lang)}
<section class="s alt" id="visitar"><div class="wrap">
  {sh(t["vis_k"], t["vis_h"], t["vis_p"])}
  <div class="visit">
    <div class="card rv"><h3 style="margin-bottom:.8rem">{L["hours"]}</h3>{hours_table(lang, rows, sched, "Europe/Lisbon")}</div>
    <div class="card contact rv">
      <p><b>{L["address"]}</b>{t["addr"]}</p>
      <p><b>{t["tel_l"]}</b>+351 9XX XXX XXX <small>{L["fict"]}</small></p>
      <p><b>Instagram</b>@navalhadouro.demo <small>{L["fict"]}</small></p>
      <div class="row"><a class="btn sm" href="#marcar">{CHAT_SVG} WhatsApp</a><a class="btn o sm" href="#visitar">{PHONE_SVG} {t["call"]}</a></div></div>
    <div>{map_block(lang, pre, t["map_alt"], "Arroios%2C+Lisboa")}</div>
  </div>
</div></section>
{faq_section(lang, t["faq"])}
</main>
{footer(lang, "Navalha d'Ouro", t["tagline"], [(L["hours"], t["fh"]), (L["contact"], [t["addr"], "+351 9XX XXX XXX " + L["fict"], "@navalhadouro.demo " + L["fict"]])])}
{mcta(lang, ("marcar", f"{CAL_SVG} {t['cta'].split()[0]}"), ("visitar", f"{PHONE_SVG} {t['call']}"))}"""
    return doc(slug=slug, lang=lang, title=t["title"], desc=t["desc"], site=site, theme=BARBER_T, font="oswald", css=BARBER_CSS,
               body=body, pkg="Vitrine", what=t["what"], sizes="(min-width:900px) 46vw, 100vw")


# ================================================================== tasca (PT/EN/DE, Maison)
TASCA_T = {"bg": "#f6f0e4", "surface": "#fffaf1", "soft": "#efe6d4", "field": "#fffdf8", "ink": "#1b2638", "muted": "#4f5a6b",
           "line": "#e2d6bf", "line2": "#c9b996", "accent": "#1f4b8e", "on-accent": "#ffffff", "accent2": "#9e3f1c",
           "link": "#1f4b8e", "focus": "#1f4b8e", "hdr": "rgba(246,240,228,.9)", "dark": "#13284a", "on-dark": "#f6f0e4",
           "on-dark-muted": "#c9d3e6", "pin": "#9e3f1c", "hf": '"Fraunces",Georgia,"Times New Roman",serif', "hw": "600",
           "br": "999px", "rc": "20px", "ri": "14px"}
TASCA_CSS = """
.tiles{block-size:22px;background:radial-gradient(circle at 50% 100%,transparent 9px,#1f4b8e 9.5px,#1f4b8e 11px,transparent 11.5px) 0 0/22px 22px,linear-gradient(#1f4b8e,#1f4b8e) 0 0/100% 4px no-repeat;opacity:.9}
.hero{display:grid;gap:2.4rem;align-items:center}
.hero h1 i{color:var(--accent2);font-style:italic}
.arch{border-radius:999px 999px 24px 24px;overflow:hidden;aspect-ratio:4/4.4;border:8px solid #fffaf1;box-shadow:0 30px 60px -30px rgba(19,40,74,.55);max-inline-size:34rem;margin-inline:auto}
.dia{display:grid;gap:0;overflow:hidden;border-radius:24px;background:var(--dark);color:var(--on-dark);box-shadow:0 30px 60px -36px rgba(19,40,74,.7)}
.dia img{inline-size:100%;block-size:100%;object-fit:cover;aspect-ratio:4/3}
.dia .in{padding:clamp(1.4rem,4vw,2.4rem)}
.dia .eyebrow{color:#f3b38f}
.dia h2{font-size:clamp(1.9rem,4.5vw,2.8rem);margin:.2rem 0 .6rem}
.dia p{color:var(--on-dark-muted);margin:0}
.dia .price{display:inline-block;margin:1.1rem 0 .6rem;font:600 2rem var(--hf);color:#fff}
.dia small{display:block;color:var(--on-dark-muted);font-size:.85rem}
.menu{display:grid;gap:1.2rem}
.menu h3{font-size:1.45rem;color:var(--accent);margin-bottom:.4rem}
.menu ul{list-style:none;margin:0;padding:0}
.menu li{display:flex;align-items:baseline;gap:.6rem;padding:.65rem 0;border-bottom:1px dashed var(--line2)}
.menu li div{flex:0 1 auto}
.menu li em{display:block;font-style:normal;font-size:.88rem;color:var(--muted)}
.menu li span{flex:1;border-bottom:1px dotted var(--line2);translate:0 -.3rem;min-inline-size:1rem}
.menu li b{font-variant-numeric:tabular-nums;color:var(--accent2)}
.resv{display:grid;gap:1.6rem;align-items:start}
.info{display:grid;gap:1rem}
@media(min-width:760px){.menu{grid-template-columns:1fr 1fr;gap:1.2rem 2.4rem}.dia{grid-template-columns:1fr 1.1fr}.dia img{aspect-ratio:auto}}
@media(min-width:900px){.hero{grid-template-columns:1.1fr .9fr;gap:3.4rem}.resv{grid-template-columns:.85fr 1.15fr}.info{grid-template-columns:1fr 1fr 1.3fr}}
"""

TASCA_TXT = {
    "pt": dict(
        nav=[("ementa", "Ementa"), ("galeria", "Galeria"), ("reservar", "Reservas"), ("horario", "Horário")], cta="Reservar mesa",
        sub="Graça · Lisboa", kicker="Tasca de bairro · Graça, Lisboa", h1="Comida de casa, <i>como a avó fazia.</i>",
        lede="Prato do dia ao almoço, petiscos ao jantar e vinho da casa a copo. Doze mesas, uma cozinha pequena e muito sabor.",
        b1="Reservar mesa", b2="Ver ementa", facts=["Elétrico 28 à porta", "Ementa em PT · EN · DE", "Esplanada no pátio"],
        alt="Mesa de madeira posta com pratos brancos, copos e guardanapos numa tasca acolhedora",
        dia_k="Prato do dia · terça", dia="Bacalhau à Brás", dia_d="Com salada e pão · bebida e café incluídos", dia_alt="Prato de sopa e pão numa mesa rústica de madeira",
        dia_s="O dono muda este texto todas as manhãs no telemóvel, em 1 minuto.",
        menu_k="Ementa", menu_h="Cozinha portuguesa de sempre", menu_p="Com produtos do mercado da Graça. Pergunte pelos pratos sem glúten.",
        cats=[("Petiscos", [("Pica-pau do lombo", "", 8.5), ("Peixinhos da horta", "", 5), ("Polvo à galega", "", 9.5), ("Queijo de Azeitão com tostas", "", 7.5)]),
              ("Pratos", [("Bitoque com ovo", "Batata frita caseira", 10.5), ("Polvo à lagareiro", "Batata a murro", 17), ("Arroz de pato", "No forno", 12), ("Sardinhas assadas", "Junho a setembro", 12.5)]),
              ("Sobremesas", [("Arroz doce", "", 3.5), ("Baba de camelo", "", 3.5), ("Pastel de nata", "", 1.5)]),
              ("Bebidas", [("Vinho da casa (copo)", "Tinto ou branco", 2.5), ("Imperial", "", 1.8), ("Ginjinha", "", 1.5)])],
        note="Pratos e preços de exemplo – negócio fictício.",
        gal_k="À mesa", gal_h="Do mercado para a mesa, todos os dias",
        gal=["Polvo fresco numa travessa de inox", "Tábua de queijos e enchidos com copos de vinho", "Clientes ao balcão com pipas de vinho", "Telhados de Lisboa vistos do miradouro"],
        rs_k="Reservas", rs_h="Reserve a sua mesa", rs_p="Ao fim de semana convém reservar. Confirmamos por SMS em poucas horas.",
        rs_side="Grupos de 8 ou mais", rs_side_p="Para jantares de grupo e aniversários preparamos um menu fechado. Diga-nos nas notas.",
        f_date="Data", f_time="Hora", f_people="Pessoas", people=["2 pessoas", "1 pessoa", "3 pessoas", "4 pessoas", "5 pessoas", "6 pessoas", "7 pessoas", "8 ou mais"],
        f_send="Pedir reserva", f_note="No site real, o pedido chega por e-mail ou WhatsApp.",
        vis_k="Visite-nos", vis_h="Horário &amp; morada", vis_p="Na Graça, entre o miradouro e o elétrico 28.",
        rows=[("Terça – Quarta", "12:00 – 15:00"), ("Quinta – Sábado", "12:00 – 15:00 · 19:30 – 23:00"), ("Domingo – Segunda", None)],
        addr="Largo Inventado, 00 – Graça, Lisboa", tram="Elétrico 28, paragem a 2 min", tel_l="Reservas",
        map_alt="Mapa da Graça, Lisboa, com a zona da tasca assinalada", call="Ligar",
        faq=[("É preciso reservar?", "Ao almoço raramente. Ao jantar de quinta a sábado recomendamos reservar."),
             ("Têm opções vegetarianas?", "Sim: peixinhos da horta, queijos e um prato vegetariano do dia."),
             ("Aceitam cartão?", "Sim, cartão, MB WAY e dinheiro."),
             ("A ementa existe noutras línguas?", "Sim, em português, inglês e alemão – também aqui no site.")],
        tagline="Tasca de bairro na Graça, Lisboa.", fh=["Almoço: Ter–Sáb 12:00–15:00", "Jantar: Qui–Sáb 19:30–23:00", "Dom e Seg fechado"],
        title="Tasca do Pátio Azul", desc="Exemplo de site multilingue (PT/EN/DE) para uma tasca em Lisboa (negócio fictício).",
        what="Site em português, inglês e alemão para clientes locais e turistas, com prato do dia que o dono atualiza sozinho e pedido de reserva online.",
    ),
    "en": dict(
        nav=[("ementa", "Menu"), ("galeria", "Gallery"), ("reservar", "Bookings"), ("horario", "Hours")], cta="Book a table",
        sub="Graça · Lisbon", kicker="Neighbourhood tavern · Graça, Lisbon", h1="Home cooking, <i>just like grandma's.</i>",
        lede="Dish of the day at lunch, petiscos (Portuguese tapas) at dinner and house wine by the glass. Twelve tables, a tiny kitchen and lots of flavour.",
        b1="Book a table", b2="See the menu", facts=["Tram 28 at the door", "Menu in PT · EN · DE", "Patio seating"],
        alt="Wooden table set with white plates, glasses and napkins in a cosy tavern",
        dia_k="Dish of the day · Tuesday", dia="Bacalhau à Brás", dia_d="Salt cod, eggs and potato · with salad, bread, a drink and coffee", dia_alt="Bowl of soup and bread on a rustic wooden table",
        dia_s="The owner updates this text every morning from his phone in one minute.",
        menu_k="Menu", menu_h="Classic Portuguese cooking", menu_p="With produce from the Graça market. Ask us about gluten-free dishes.",
        cats=[("Petiscos", [("Pica-pau", "Pork strips in garlic sauce", 8.5), ("Peixinhos da horta", "Tempura green beans", 5), ("Galician-style octopus", "", 9.5), ("Azeitão cheese with toast", "", 7.5)]),
              ("Mains", [("Bitoque", "Steak, egg and home-made chips", 10.5), ("Octopus lagareiro", "Roasted, olive oil and potatoes", 17), ("Duck rice", "Oven-baked", 12), ("Grilled sardines", "June to September", 12.5)]),
              ("Desserts", [("Arroz doce", "Rice pudding", 3.5), ("Baba de camelo", "Caramel mousse", 3.5), ("Pastel de nata", "", 1.5)]),
              ("Drinks", [("House wine (glass)", "Red or white", 2.5), ("Draught beer", "", 1.8), ("Ginjinha", "Sour cherry liqueur", 1.5)])],
        note="Example dishes and prices – fictional business.",
        gal_k="At the table", gal_h="From the market to your plate, every day",
        gal=["Fresh octopus on a steel tray", "Cheese and charcuterie board with wine glasses", "Guests at the counter with wine barrels", "Lisbon rooftops seen from a viewpoint"],
        rs_k="Bookings", rs_h="Book your table", rs_p="Booking is recommended at weekends. We confirm by text within a few hours.",
        rs_side="Groups of 8 or more", rs_side_p="For group dinners and birthdays we prepare a set menu. Just tell us in the notes.",
        f_date="Date", f_time="Time", f_people="Guests", people=["2 guests", "1 guest", "3 guests", "4 guests", "5 guests", "6 guests", "7 guests", "8 or more"],
        f_send="Request booking", f_note="On the real site, requests arrive by email or WhatsApp.",
        vis_k="Visit us", vis_h="Hours &amp; address", vis_p="In Graça, between the viewpoint and tram 28.",
        rows=[("Tuesday – Wednesday", "12:00 – 15:00"), ("Thursday – Saturday", "12:00 – 15:00 · 19:30 – 23:00"), ("Sunday – Monday", None)],
        addr="Largo Inventado, 00 – Graça, Lisbon", tram="Tram 28, stop 2 min away", tel_l="Bookings",
        map_alt="Map of Graça, Lisbon, with the tavern's area marked", call="Call",
        faq=[("Do I need to book?", "Rarely at lunch. For dinner from Thursday to Saturday we recommend booking."),
             ("Do you have vegetarian options?", "Yes: tempura green beans, cheeses and a vegetarian dish of the day."),
             ("Do you take cards?", "Yes – card, MB WAY and cash."),
             ("Is the menu available in other languages?", "Yes, in Portuguese, English and German – here on the site too.")],
        tagline="Neighbourhood tavern in Graça, Lisbon.", fh=["Lunch: Tue–Sat 12:00–15:00", "Dinner: Thu–Sat 19:30–23:00", "Sun & Mon closed"],
        title="Tasca do Pátio Azul", desc="Example multilingual (PT/EN/DE) website for a Lisbon tavern (fictional business).",
        what="A site in Portuguese, English and German for locals and tourists, with a dish of the day the owner updates himself and online booking requests.",
    ),
    "de": dict(
        nav=[("ementa", "Speisekarte"), ("galeria", "Galerie"), ("reservar", "Reservieren"), ("horario", "Öffnungszeiten")], cta="Tisch reservieren",
        sub="Graça · Lissabon", kicker="Nachbarschafts-Tasca · Graça, Lissabon", h1="Hausmannskost, <i>wie bei Oma.</i>",
        lede="Mittags ein Tagesgericht, abends Petiscos (portugiesische Tapas) und Hauswein im Glas. Zwölf Tische, eine kleine Küche und viel Geschmack.",
        b1="Tisch reservieren", b2="Speisekarte ansehen", facts=["Tram 28 vor der Tür", "Karte auf PT · EN · DE", "Plätze im Innenhof"],
        alt="Gedeckter Holztisch mit weißen Tellern, Gläsern und Servietten in einer gemütlichen Tasca",
        dia_k="Tagesgericht · Dienstag", dia="Bacalhau à Brás", dia_d="Stockfisch mit Ei und Kartoffeln · mit Salat, Brot, Getränk und Kaffee", dia_alt="Suppenteller und Brot auf einem rustikalen Holztisch",
        dia_s="Der Inhaber ändert diesen Text jeden Morgen in einer Minute am Handy.",
        menu_k="Speisekarte", menu_h="Portugiesische Küche wie eh und je", menu_p="Mit Zutaten vom Markt in Graça. Fragen Sie nach glutenfreien Gerichten.",
        cats=[("Petiscos", [("Pica-pau", "Schweinefleischstreifen in Knoblauchsoße", 8.5), ("Peixinhos da horta", "Grüne Bohnen im Tempurateig", 5), ("Oktopus galicische Art", "", 9.5), ("Azeitão-Käse mit Toast", "", 7.5)]),
              ("Hauptgerichte", [("Bitoque", "Steak mit Spiegelei und hausgemachten Pommes", 10.5), ("Oktopus lagareiro", "Aus dem Ofen, mit Olivenöl und Kartoffeln", 17), ("Entenreis", "Aus dem Ofen", 12), ("Gegrillte Sardinen", "Juni bis September", 12.5)]),
              ("Desserts", [("Arroz doce", "Milchreis", 3.5), ("Baba de camelo", "Karamellmousse", 3.5), ("Pastel de nata", "", 1.5)]),
              ("Getränke", [("Hauswein (Glas)", "Rot oder weiß", 2.5), ("Bier vom Fass", "", 1.8), ("Ginjinha", "Sauerkirschlikör", 1.5)])],
        note="Beispielgerichte und -preise – fiktiver Betrieb.",
        gal_k="Zu Tisch", gal_h="Vom Markt auf den Teller, jeden Tag",
        gal=["Frischer Oktopus auf einem Edelstahltablett", "Käse- und Wurstbrett mit Weingläsern", "Gäste an der Theke mit Weinfässern", "Dächer von Lissabon vom Aussichtspunkt"],
        rs_k="Reservieren", rs_h="Reservieren Sie Ihren Tisch", rs_p="Am Wochenende empfehlen wir eine Reservierung. Wir bestätigen innerhalb weniger Stunden per SMS.",
        rs_side="Gruppen ab 8 Personen", rs_side_p="Für Gruppenessen und Geburtstage stellen wir ein festes Menü zusammen. Schreiben Sie es einfach in die Anmerkungen.",
        f_date="Datum", f_time="Uhrzeit", f_people="Personen", people=["2 Personen", "1 Person", "3 Personen", "4 Personen", "5 Personen", "6 Personen", "7 Personen", "8 oder mehr"],
        f_send="Reservierung anfragen", f_note="Auf der echten Website kommt die Anfrage per E-Mail oder WhatsApp an.",
        vis_k="Besuchen Sie uns", vis_h="Öffnungszeiten &amp; Adresse", vis_p="In Graça, zwischen Aussichtspunkt und Tram 28.",
        rows=[("Dienstag – Mittwoch", "12:00 – 15:00"), ("Donnerstag – Samstag", "12:00 – 15:00 · 19:30 – 23:00"), ("Sonntag – Montag", None)],
        addr="Largo Inventado, 00 – Graça, Lissabon", tram="Tram 28, Haltestelle 2 Min. entfernt", tel_l="Reservierungen",
        map_alt="Karte von Graça, Lissabon, mit markiertem Bereich der Tasca", call="Anrufen",
        faq=[("Muss ich reservieren?", "Mittags selten. Abends von Donnerstag bis Samstag empfehlen wir eine Reservierung."),
             ("Gibt es vegetarische Gerichte?", "Ja: Bohnen im Tempurateig, Käse und ein vegetarisches Tagesgericht."),
             ("Kann ich mit Karte zahlen?", "Ja – mit Karte, MB WAY oder bar."),
             ("Gibt es die Speisekarte auf Deutsch?", "Ja, auf Portugiesisch, Englisch und Deutsch – auch hier auf der Website.")],
        tagline="Nachbarschafts-Tasca in Graça, Lissabon.", fh=["Mittag: Di–Sa 12:00–15:00", "Abend: Do–Sa 19:30–23:00", "So & Mo geschlossen"],
        title="Tasca do Pátio Azul", desc="Beispiel-Website in drei Sprachen (PT/EN/DE) für eine Tasca in Lissabon (fiktiver Betrieb).",
        what="Eine Website auf Portugiesisch, Englisch und Deutsch für Einheimische und Touristen, mit Tagesgericht, das der Inhaber selbst ändert, und Online-Reservierungsanfrage.",
    ),
}


def tasca(site: str, lang: str = "pt") -> str:
    slug = "tasca"
    t, L = TASCA_TXT[lang], L10N[lang]
    pre = ctx(slug, lang)
    cats = "".join('<div class="rv"><h3>' + c + "</h3><ul>" + "".join(
        f'<li><div>{n}{f"<em>{d}</em>" if d else ""}</div><span></span><b>{money(p, "EUR", lang)}</b></li>' for n, d, p in items) + "</ul></div>" for c, items in t["cats"])
    r = t["rows"]
    rows = [(r[0][0], r[0][1], "2 3", False), (r[1][0], r[1][1], "4 5 6", False), (r[2][0], L["closed_d"], "0 1", False)]
    sched = {2: [[720, 900]], 3: [[720, 900]]} | {d: [[720, 900], [1170, 1380]] for d in (4, 5, 6)}
    rform = (f'<div class="f2">{field(t["f_date"], "data", "date")}{select(t["f_people"], "pessoas", t["people"])}</div>'
             + chips(t["f_time"], "hora", ["12:30", "13:00", "13:30", "19:30", "20:30", "21:30"]) + name_phone(lang)
             + field(L["notes"], "notas", "textarea", req=False))
    logo = f'<a class="logo" href="#main">Tasca do Pátio Azul<small>{t["sub"]}</small></a>'
    f = t["facts"]
    body = f"""
<div class="tiles" aria-hidden="true"></div>
{header(slug, lang, logo, t["nav"], ("reservar", t["cta"]))}
<main id="main">
<section class="wrap hero">
  <div class="anim">
    <p class="eyebrow">{t["kicker"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="row"><a class="btn" href="#reservar">{CAL_SVG} {t["b1"]}</a><a class="btn o" href="#ementa">{t["b2"]}</a></div>
    <ul class="facts"><li>{PIN_SVG} {f[0]}</li><li>{CHECK_SVG} {f[1]}</li><li>{CHECK_SVG} {f[2]}</li></ul>
  </div>
  <div class="arch anim2">{hero_img(t["alt"], "(min-width:900px) 40vw, 100vw", pre, slug)}</div>
</section>
<div class="wrap"><article class="dia rv" aria-labelledby="dia-h">{img(pre + "img/dia.svg", t["dia_alt"], 720, 540)}
  <div class="in"><p class="eyebrow">{t["dia_k"]}</p><h2 id="dia-h">{t["dia"]}</h2><p>{t["dia_d"]}</p><span class="price">{money(11.5, "EUR", lang)}</span><small>{t["dia_s"]}</small></div></article></div>
<section class="s wrap" id="ementa">
  {sh(t["menu_k"], t["menu_h"], t["menu_p"])}
  <div class="menu">{cats}</div><p class="note">{t["note"]}</p>
</section>
<div class="tiles" aria-hidden="true"></div>
<section class="s wrap" id="galeria" aria-labelledby="gal-h">{sh(t["gal_k"], t["gal_h"], "", "gal-h")}{gallery(t["gal"], pre)}</section>
<section class="s alt" id="reservar"><div class="wrap">
  {sh(t["rs_k"], t["rs_h"], t["rs_p"])}
  <div class="resv">
    <div class="card rv"><h3 style="font-size:1.5rem;margin-bottom:.5rem">{t["rs_side"]}</h3><p style="margin:0 0 1rem;color:var(--muted)">{t["rs_side_p"]}</p>
      <p class="contact" style="margin:0"><b>{t["tel_l"]}</b>+351 21X XXX XXX <small>{L["fict"]}</small></p></div>
    {form(lang, "freserva", rform, f"{CAL_SVG} {t['f_send']}", t["f_note"])}
  </div>
</div></section>
{reviews_section(lang)}
<section class="s alt" id="horario"><div class="wrap">
  {sh(t["vis_k"], t["vis_h"], t["vis_p"])}
  <div class="info">
    <div class="card rv"><h3 style="margin-bottom:.8rem">{L["hours"]}</h3>{hours_table(lang, rows, sched, "Europe/Lisbon")}</div>
    <div class="card contact rv"><p><b>{L["address"]}</b>{t["addr"]}</p><p><b>{L["where"]}</b>{t["tram"]}</p>
      <p><b>{t["tel_l"]}</b>+351 21X XXX XXX <small>{L["fict"]}</small></p>
      <div class="row"><a class="btn sm" href="#reservar">{CAL_SVG} {t["cta"]}</a><a class="btn o sm" href="#horario">{PHONE_SVG} {t["call"]}</a></div></div>
    <div>{map_block(lang, pre, t["map_alt"], "Gra%C3%A7a%2C+Lisboa")}</div>
  </div>
</div></section>
{faq_section(lang, t["faq"])}
</main>
<div class="tiles" aria-hidden="true"></div>
{footer(lang, "Tasca do Pátio Azul", t["tagline"], [(L["hours"], t["fh"]), (L["contact"], [t["addr"], "+351 21X XXX XXX " + L["fict"]])])}
{mcta(lang, ("reservar", f"{CAL_SVG} {t['nav'][2][1]}"), ("ementa", t["nav"][0][1]))}"""
    return doc(slug=slug, lang=lang, title=t["title"], desc=t["desc"], site=site, theme=TASCA_T, font="fraunces", css=TASCA_CSS,
               body=body, pkg="Maison", what=t["what"], sizes="(min-width:900px) 40vw, 100vw")


# ================================================================== natal (PT/EN/DE, Vitrine) — Christmas campaign
NATAL_T = {"bg": "#f7f1e3", "surface": "#fffaf0", "soft": "#efe6d2", "field": "#fffdf7", "ink": "#1c231e", "muted": "#545c55",
           "line": "#e0d5bd", "line2": "#c6b48c", "accent": "#1e3a2c", "on-accent": "#f7f1e3", "accent2": "#a3302a",
           "link": "#1e3a2c", "focus": "#a3302a", "hdr": "rgba(247,241,227,.9)", "dark": "#15291f", "on-dark": "#f7f1e3",
           "on-dark-muted": "#cbd6cc", "pin": "#a3302a", "hf": '"Cormorant Garamond",Georgia,"Times New Roman",serif', "hw": "600",
           "br": "999px", "rc": "22px", "ri": "16px"}
NATAL_CSS = """
.xhero{background:radial-gradient(ellipse at 80% 0%,#25523c 0,transparent 55%),linear-gradient(#15291f,#1b3427);color:#f7f1e3;position:relative;overflow:hidden}
.xhero::before{content:"";position:absolute;inset:0;background-image:radial-gradient(#e8c778 1px,transparent 1.5px);background-size:46px 46px;opacity:.18;pointer-events:none}
.xhero .hero{display:grid;gap:2.4rem;align-items:center;position:relative}
.xhero h1{color:#fff;font-size:clamp(3rem,9vw,5.8rem);line-height:.98}
.xhero h1 i{color:#e8c778}
.xhero .lede{color:#d5ddd5}
.xhero .eyebrow{color:#e8c778}
.xhero .btn{background:#e8c778;color:#15291f;box-shadow:none}
.xhero .btn.o{background:transparent;color:#fff;border-color:rgba(255,255,255,.45)}
.xhero .facts{color:#d5ddd5}.xhero .facts svg{color:#e8c778}
.count{display:inline-flex;align-items:center;gap:.5rem;margin:0 0 1rem;padding:.35rem .9rem;border-radius:999px;background:rgba(232,199,120,.14);border:1px solid rgba(232,199,120,.45);color:#f3dca2;font-weight:700;font-size:.9rem}
.frame{border-radius:200px 200px 24px 24px;overflow:hidden;aspect-ratio:4/4.6;border:1px solid rgba(232,199,120,.5);outline:1px solid rgba(232,199,120,.25);outline-offset:10px;max-inline-size:30rem;margin-inline:auto}
.offers{display:grid;gap:1rem}
.offer{display:grid;gap:.4rem;align-content:start;position:relative}
.offer .when{font:800 .74rem/1.3 system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--accent2);margin:0}
.offer h3{font-size:1.8rem;color:var(--accent)}
.offer .price{font:600 2.2rem/1 var(--hf);color:var(--ink);margin:.3rem 0}
.offer .price small{font:500 .85rem system-ui,sans-serif;color:var(--muted)}
.offer p{margin:0;color:var(--muted)}
.vals{display:grid;gap:1rem}
.vale{border-radius:22px;padding:1.6rem 1.4rem;text-align:center;background:linear-gradient(135deg,#1e3a2c,#15291f);color:#f7f1e3;position:relative;overflow:hidden}
.vale::after{content:"";position:absolute;inset:.55rem;border:1px dashed rgba(232,199,120,.55);border-radius:16px;pointer-events:none}
.vale b{display:block;font:600 3rem/1 var(--hf);color:#e8c778;margin-bottom:.4rem}
.vale p{margin:0;color:#cbd6cc}
.resv{display:grid;gap:1.6rem;align-items:start}
.resv .pic{border-radius:22px;overflow:hidden}
.resv .pic img{inline-size:100%;aspect-ratio:4/3;object-fit:cover}
.info{display:grid;gap:1rem}
@media(min-width:700px){.offers,.vals{grid-template-columns:repeat(3,1fr)}}
@media(min-width:900px){.xhero .hero{grid-template-columns:1.1fr .9fr;gap:3.4rem}.resv{grid-template-columns:.9fr 1.1fr}.info{grid-template-columns:1.15fr 1fr 1.2fr}}
"""

NATAL_TXT = {
    "pt": dict(
        nav=[("oferta", "Menus"), ("vales", "Vales"), ("reservar", "Reservas"), ("horario", "Horário")], cta="Reservar mesa",
        sub="Santos · Lisboa", kicker="Campanha de Natal 2026 · Santos, Lisboa", h1="A Consoada, <i>à mesa connosco.</i>",
        lede="Menus de festa, vales de oferta e horário especial de 1 de dezembro a 6 de janeiro. Reserve já a sua mesa.",
        count="Faltam # dias para a Consoada", b1="Reservar mesa", b2="Ver os menus", facts=["3 menus de festa", "Vales de oferta", "Horário especial"],
        alt="Sala de uma tasca ao anoitecer, com mesas de madeira, copos de vinho e luz de uma janela",
        off_k="Menus de festa", off_h="A oferta de Natal", off_p="Três menus, com preço de exemplo por pessoa. Recomendamos reservar.", per="por pessoa",
        offers=[("24 de dezembro", "Menu de Consoada", 32, "Sopa, bacalhau com todos, sobremesa e vinho da casa. Dois horários: 19:00 e 21:30."),
                ("25 de dezembro", "Almoço de Natal", 28, "Peru no forno ou polvo à lagareiro, com sopa e rabanadas. Serviço até às 16:00."),
                ("31 de dezembro", "Ceia de Ano Novo", 36, "Entradas, prato, bolo-rei e uma taça de espumante à meia-noite. Só com reserva, às 20:00.")],
        note="Menus, preços e horários de exemplo – negócio fictício.",
        val_k="Vales de oferta", val_h="Ofereça um jantar", val_p="Peça o vale no formulário abaixo ou ao balcão. Valores de exemplo.",
        vales=[(20, "Um almoço de semana"), (40, "Um jantar para duas pessoas"), (60, "Um dos menus de festa")],
        gal_k="A casa", gal_h="A mesa, o vinho e a rua",
        gal=["Prato servido numa mesa de restaurante", "Vinho branco a ser servido em copos", "Ponche de fruta com canela e maçã sobre uma mesa de madeira", "Rua de Lisboa ao anoitecer, com calçada molhada"],
        rs_k="Reservas &amp; vales", rs_h="Reserve a sua mesa de festa", rs_p="Escolha o menu e o número de pessoas. Confirmamos por SMS ou e-mail.",
        pic_alt="Mesa posta com garrafa de espumante e copos para uma celebração",
        f_type="O que deseja?", types=["Reservar mesa", "Pedir vale de oferta"], f_menu="Menu", f_people="Pessoas",
        people=["2 pessoas", "1 pessoa", "3 pessoas", "4 pessoas", "5 pessoas", "6 pessoas", "7 pessoas", "8 ou mais"],
        f_send="Enviar pedido", f_note="No site real, o pedido chega por e-mail.",
        vis_k="Visite-nos", vis_h="Horário de festas &amp; morada", vis_p="Horário especial de 24 de dezembro a 1 de janeiro.",
        rows=[("Terça a sábado", "12:00–15:00 · 19:00–23:00", "2 3 4 5 6", False), ("Domingo", "12:00–15:00", "0", False), ("Segunda", None, "1", False),
              ("24 de dezembro", "Almoço; jantar só com reserva", "", True), ("25 de dezembro", "Almoço até às 16:00", "", True),
              ("31 de dezembro", "Ceia às 20:00, só com reserva", "", True), ("1 de janeiro", None, "", True)],
        addr="Travessa Inventada, 00 – Santos, Lisboa", train="Estação de Santos, 6 min a pé", tel_l="Reservas",
        map_alt="Mapa de Santos, Lisboa, com a zona da tasca assinalada", call="Ligar",
        faq=[("Até quando posso reservar a Consoada?", "Enquanto houver mesas – recomendamos reservar cedo."),
             ("Há opção vegetariana nos menus?", "Sim, em todos os menus há uma alternativa vegetariana. Indique-a no pedido."),
             ("Os vales têm validade?", "Os vales são válidos durante 12 meses e podem ser usados em qualquer refeição."),
             ("Posso pagar um sinal online?", "Na versão real do site é possível ligar o pagamento por MB WAY ou cartão.")],
        tagline="Tasca de bairro em Santos, Lisboa.", fh=["Ter–Sáb 12:00–15:00 · 19:00–23:00", "Dom 12:00–15:00", "Seg fechado"],
        title="Tasca do Lume Calmo – Campanha de Natal", desc="Exemplo de página de campanha de Natal (PT/EN/DE) para uma tasca em Lisboa (negócio fictício).",
        what="Página de campanha de Natal em português, inglês e alemão: menus de festa, vales de oferta, contagem decrescente, horário de festas e pedido de reserva.",
    ),
    "en": dict(
        nav=[("oferta", "Menus"), ("vales", "Vouchers"), ("reservar", "Bookings"), ("horario", "Hours")], cta="Book a table",
        sub="Santos · Lisbon", kicker="Christmas campaign 2026 · Santos, Lisbon", h1="Christmas Eve, <i>at our table.</i>",
        lede="Festive menus, gift vouchers and special hours from 1 December to 6 January. Book your table now.",
        count="# days to Christmas Eve", b1="Book a table", b2="See the menus", facts=["3 festive menus", "Gift vouchers", "Holiday hours"],
        alt="A dimly lit tavern dining room with wooden tables, wine glasses and light from a window",
        off_k="Festive menus", off_h="The Christmas offer", off_p="Three menus, with an example price per person. Booking is recommended.", per="per person",
        offers=[("24 December", "Christmas Eve menu", 32, "Soup, salt cod with all the trimmings, dessert and house wine. Two sittings: 19:00 and 21:30."),
                ("25 December", "Christmas Day lunch", 28, "Roast turkey or octopus lagareiro, with soup and rabanadas. Service until 16:00."),
                ("31 December", "New Year's Eve dinner", 36, "Starters, a main, bolo-rei and a glass of sparkling wine at midnight. Booking only, at 20:00.")],
        note="Example menus, prices and hours – fictional business.",
        val_k="Gift vouchers", val_h="Give a dinner", val_p="Request a voucher with the form below or at the counter. Example values.",
        vales=[(20, "A weekday lunch"), (40, "Dinner for two"), (60, "One of the festive menus")],
        gal_k="The house", gal_h="The table, the wine and the street",
        gal=["A restaurant dish served at the table", "White wine being poured into glasses", "Fruit punch with cinnamon and an apple on a wooden table", "A Lisbon street at dusk, with wet cobblestones"],
        rs_k="Bookings &amp; vouchers", rs_h="Book your festive table", rs_p="Choose the menu and number of guests. We confirm by text or email.",
        pic_alt="Table set with a bottle of sparkling wine and glasses for a celebration",
        f_type="What would you like?", types=["Book a table", "Request a gift voucher"], f_menu="Menu", f_people="Guests",
        people=["2 guests", "1 guest", "3 guests", "4 guests", "5 guests", "6 guests", "7 guests", "8 or more"],
        f_send="Send request", f_note="On the real site, the request arrives by email.",
        vis_k="Visit us", vis_h="Holiday hours &amp; address", vis_p="Special hours from 24 December to 1 January.",
        rows=[("Tuesday to Saturday", "12:00–15:00 · 19:00–23:00", "2 3 4 5 6", False), ("Sunday", "12:00–15:00", "0", False), ("Monday", None, "1", False),
              ("24 December", "Lunch; dinner by booking only", "", True), ("25 December", "Lunch until 16:00", "", True),
              ("31 December", "Dinner at 20:00, booking only", "", True), ("1 January", None, "", True)],
        addr="Travessa Inventada, 00 – Santos, Lisbon", train="Santos station, 6 min walk", tel_l="Bookings",
        map_alt="Map of Santos, Lisbon, with the tavern's area marked", call="Call",
        faq=[("How long can I book Christmas Eve for?", "As long as tables are available – we recommend booking early."),
             ("Is there a vegetarian option?", "Yes, every festive menu has a vegetarian alternative. Just mention it in your request."),
             ("Do vouchers expire?", "Vouchers are valid for 12 months and can be used for any meal."),
             ("Can I pay a deposit online?", "On the real site, payment by MB WAY or card can be connected.")],
        tagline="Neighbourhood tavern in Santos, Lisbon.", fh=["Tue–Sat 12:00–15:00 · 19:00–23:00", "Sun 12:00–15:00", "Mon closed"],
        title="Tasca do Lume Calmo – Christmas campaign", desc="Example Christmas campaign page (PT/EN/DE) for a Lisbon tasca (fictional business).",
        what="A Christmas campaign page in Portuguese, English and German: festive menus, gift vouchers, a countdown, holiday hours and booking requests.",
    ),
    "de": dict(
        nav=[("oferta", "Menüs"), ("vales", "Gutscheine"), ("reservar", "Reservieren"), ("horario", "Öffnungszeiten")], cta="Tisch reservieren",
        sub="Santos · Lissabon", kicker="Weihnachtskampagne 2026 · Santos, Lissabon", h1="Heiligabend <i>an unserem Tisch.</i>",
        lede="Festmenüs, Geschenkgutscheine und besondere Öffnungszeiten vom 1. Dezember bis 6. Januar. Reservieren Sie jetzt Ihren Tisch.",
        count="Noch # Tage bis Heiligabend", b1="Tisch reservieren", b2="Menüs ansehen", facts=["3 Festmenüs", "Geschenkgutscheine", "Feiertagszeiten"],
        alt="Gedämpft beleuchteter Gastraum einer Tasca mit Holztischen, Weingläsern und Licht durch ein Fenster",
        off_k="Festmenüs", off_h="Das Weihnachtsangebot", off_p="Drei Menüs, mit Beispielpreis pro Person. Wir empfehlen eine Reservierung.", per="pro Person",
        offers=[("24. Dezember", "Menü an Heiligabend", 32, "Suppe, Stockfisch mit allem Drum und Dran, Dessert und Hauswein. Zwei Termine: 19:00 und 21:30 Uhr."),
                ("25. Dezember", "Weihnachtsessen am Mittag", 28, "Truthahn aus dem Ofen oder Oktopus lagareiro, mit Suppe und Rabanadas. Bis 16:00 Uhr."),
                ("31. Dezember", "Silvestermenü", 36, "Vorspeisen, Hauptgang, Bolo-Rei und ein Glas Sekt um Mitternacht. Nur mit Reservierung, um 20:00 Uhr.")],
        note="Beispielmenüs, -preise und -zeiten – fiktiver Betrieb.",
        val_k="Geschenkgutscheine", val_h="Ein Abendessen verschenken", val_p="Gutschein über das Formular unten oder an der Theke anfragen. Beispielwerte.",
        vales=[(20, "Ein Mittagessen unter der Woche"), (40, "Ein Abendessen für zwei"), (60, "Eines der Festmenüs")],
        gal_k="Das Haus", gal_h="Der Tisch, der Wein und die Gasse",
        gal=["Gericht auf einem Restauranttisch serviert", "Weißwein wird in Gläser eingeschenkt", "Früchtepunsch mit Zimt und Apfel auf einem Holztisch", "Eine Gasse in Lissabon in der Dämmerung, mit nassem Kopfsteinpflaster"],
        rs_k="Reservieren &amp; Gutscheine", rs_h="Reservieren Sie Ihren Festtagstisch", rs_p="Menü und Personenzahl wählen. Wir bestätigen per SMS oder E-Mail.",
        pic_alt="Gedeckter Tisch mit einer Flasche Sekt und Gläsern für eine Feier",
        f_type="Was möchten Sie?", types=["Tisch reservieren", "Gutschein anfragen"], f_menu="Menü", f_people="Personen",
        people=["2 Personen", "1 Person", "3 Personen", "4 Personen", "5 Personen", "6 Personen", "7 Personen", "8 oder mehr"],
        f_send="Anfrage senden", f_note="Auf der echten Website kommt die Anfrage per E-Mail an.",
        vis_k="Besuchen Sie uns", vis_h="Feiertagszeiten &amp; Adresse", vis_p="Besondere Öffnungszeiten vom 24. Dezember bis 1. Januar.",
        rows=[("Dienstag bis Samstag", "12:00–15:00 · 19:00–23:00", "2 3 4 5 6", False), ("Sonntag", "12:00–15:00", "0", False), ("Montag", None, "1", False),
              ("24. Dezember", "Mittags; abends nur mit Reservierung", "", True), ("25. Dezember", "Mittags bis 16:00", "", True),
              ("31. Dezember", "Menü um 20:00, nur mit Reservierung", "", True), ("1. Januar", None, "", True)],
        addr="Travessa Inventada, 00 – Santos, Lissabon", train="Bahnhof Santos, 6 Min. zu Fuß", tel_l="Reservierungen",
        map_alt="Karte von Santos, Lissabon, mit markiertem Bereich der Tasca", call="Anrufen",
        faq=[("Bis wann kann ich für Heiligabend reservieren?", "Solange Tische frei sind – wir empfehlen, früh zu reservieren."),
             ("Gibt es eine vegetarische Option?", "Ja, zu jedem Festmenü gibt es eine vegetarische Alternative. Bitte bei der Anfrage angeben."),
             ("Sind die Gutscheine befristet?", "Die Gutscheine gelten 12 Monate und können für jede Mahlzeit eingelöst werden."),
             ("Kann ich online eine Anzahlung leisten?", "Auf der echten Website lässt sich die Zahlung per MB WAY oder Karte anbinden.")],
        tagline="Nachbarschafts-Tasca in Santos, Lissabon.", fh=["Di–Sa 12:00–15:00 · 19:00–23:00", "So 12:00–15:00", "Mo geschlossen"],
        title="Tasca do Lume Calmo – Weihnachtskampagne", desc="Beispiel einer Weihnachtskampagnen-Seite (PT/EN/DE) für eine Tasca in Lissabon (fiktiver Betrieb).",
        what="Eine Weihnachtskampagnen-Seite auf Portugiesisch, Englisch und Deutsch: Festmenüs, Geschenkgutscheine, Countdown, Feiertagszeiten und Reservierungsanfrage.",
    ),
}


def natal(site: str, lang: str = "pt") -> str:
    slug = "natal"
    t, L = NATAL_TXT[lang], L10N[lang]
    pre = ctx(slug, lang)
    offers = "".join(f'<article class="offer card rv"><p class="when">{w}</p><h3>{n}</h3><p class="price">{money(p, "EUR", lang)} <small>{t["per"]}</small></p><p>{d}</p></article>'
                     for w, n, p, d in t["offers"])
    vales = "".join(f'<div class="vale rv"><b>{money(v, "EUR", lang)}</b><p>{d}</p></div>' for v, d in t["vales"])
    rows = [(a, b or L["closed_d"], d, fest) for a, b, d, fest in t["rows"]]
    sched = {d: [[720, 900], [1140, 1380]] for d in (2, 3, 4, 5, 6)} | {0: [[720, 900]]}
    rform = (chips(t["f_type"], "tipo", t["types"]) + f'<div class="f2">{select(t["f_menu"], "menu", [n for _, n, _, _ in t["offers"]])}{select(t["f_people"], "pessoas", t["people"])}</div>'
             + name_phone(lang, email=True) + field(L["notes"], "notas", "textarea", req=False))
    logo = f'<a class="logo" href="#main">Tasca do Lume Calmo<small>{t["sub"]}</small></a>'
    f = t["facts"]
    body = f"""
{header(slug, lang, logo, t["nav"], ("reservar", t["cta"]))}
<main id="main">
<div class="xhero"><section class="wrap hero">
  <div class="anim">
    <p class="count" data-count="2026-12-24" data-l="{t["count"]}" hidden></p>
    <p class="eyebrow">{t["kicker"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="row"><a class="btn" href="#reservar">{CAL_SVG} {t["b1"]}</a><a class="btn o" href="#oferta">{t["b2"]}</a></div>
    <ul class="facts"><li>{CHECK_SVG} {f[0]}</li><li>{CHECK_SVG} {f[1]}</li><li>{CLOCK_SVG} {f[2]}</li></ul>
  </div>
  <div class="frame anim2">{hero_img(t["alt"], "(min-width:900px) 40vw, 100vw", pre, slug)}</div>
</section></div>
<section class="s wrap" id="oferta">{sh(t["off_k"], t["off_h"], t["off_p"])}<div class="offers">{offers}</div><p class="note">{t["note"]}</p></section>
<section class="s alt" id="vales"><div class="wrap">{sh(t["val_k"], t["val_h"], t["val_p"])}<div class="vals">{vales}</div></div></section>
<section class="s wrap" id="galeria" aria-labelledby="gal-h">{sh(t["gal_k"], t["gal_h"], "", "gal-h")}{gallery(t["gal"], pre)}</section>
<section class="s alt" id="reservar"><div class="wrap">
  {sh(t["rs_k"], t["rs_h"], t["rs_p"])}
  <div class="resv"><div class="pic rv">{img(pre + "img/mesa.svg", t["pic_alt"], 720, 540)}</div>
    {form(lang, "freserva", rform, f"{CAL_SVG} {t['f_send']}", t["f_note"])}</div>
</div></section>
{reviews_section(lang)}
<section class="s alt" id="horario"><div class="wrap">
  {sh(t["vis_k"], t["vis_h"], t["vis_p"])}
  <div class="info">
    <div class="card rv"><h3 style="margin-bottom:.8rem">{L["hours"]}</h3>{hours_table(lang, rows, sched, "Europe/Lisbon")}</div>
    <div class="card contact rv"><p><b>{L["address"]}</b>{t["addr"]}</p><p><b>{L["where"]}</b>{t["train"]}</p>
      <p><b>{t["tel_l"]}</b>+351 21X XXX XXX <small>{L["fict"]}</small><br>reservas@lumecalmo.example <small>{L["fict"]}</small></p>
      <div class="row"><a class="btn sm" href="#reservar">{CAL_SVG} {t["cta"]}</a><a class="btn o sm" href="#horario">{PHONE_SVG} {t["call"]}</a></div></div>
    <div>{map_block(lang, pre, t["map_alt"], "Santos%2C+Lisboa")}</div>
  </div>
</div></section>
{faq_section(lang, t["faq"])}
</main>
{footer(lang, "Tasca do Lume Calmo", t["tagline"], [(L["hours"], t["fh"]), (L["contact"], [t["addr"], "+351 21X XXX XXX " + L["fict"]])])}
{mcta(lang, ("reservar", f"{CAL_SVG} {t['nav'][2][1]}"), ("oferta", t["nav"][0][1]))}"""
    return doc(slug=slug, lang=lang, title=t["title"], desc=t["desc"], site=site, theme=NATAL_T, font="cormorant", css=NATAL_CSS,
               body=body, pkg="Vitrine", what=t["what"], sizes="(min-width:900px) 40vw, 100vw")


# ================================================================== sapateiro (PT/EN/DE, Vitrine)
SAPA_T = {"bg": "#f4ece0", "surface": "#fbf6ee", "soft": "#ece1cf", "field": "#fffcf6", "ink": "#241a13", "muted": "#5e4d3e",
          "line": "#dccdb6", "line2": "#bfa98a", "accent": "#7a3f1f", "on-accent": "#fff8ef", "accent2": "#8b4a26",
          "link": "#7a3f1f", "focus": "#7a3f1f", "hdr": "rgba(244,236,224,.9)", "dark": "#241a13", "on-dark": "#f4ece0",
          "on-dark-muted": "#d6c6b1", "pin": "#7a3f1f", "hf": '"DM Serif Display",Georgia,"Times New Roman",serif', "hw": "400",
          "br": "999px", "rc": "18px", "ri": "10px"}
SAPA_CSS = """
.hero{display:grid;gap:2.6rem;align-items:center}
.hero h1 span{color:var(--accent2);font-style:italic}
.frame{position:relative;margin:0 1rem 1rem 0}
.frame::before{content:"";position:absolute;inset:1rem -1rem -1rem 1rem;background:var(--accent);border-radius:12px}
.frame .im{position:relative;border-radius:12px;overflow:hidden;aspect-ratio:4/3.3}
.stamp{position:absolute;z-index:2;right:-.4rem;top:-1.2rem;inline-size:6.6rem;block-size:6.6rem;border-radius:50%;background:#f4ece0;border:2px dashed var(--accent);display:grid;place-items:center;text-align:center;rotate:-10deg;font:700 .72rem/1.2 system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);box-shadow:0 10px 24px -12px rgba(36,26,19,.5)}
.stamp b{display:block;font:400 1.6rem/1 var(--hf);letter-spacing:0;text-transform:none}
.tags{display:grid;gap:1rem}
.tag{display:grid;gap:.35rem;align-content:start;position:relative;padding-top:1.6rem}
.tag::before{content:"";position:absolute;top:1rem;right:1.2rem;inline-size:.7rem;block-size:.7rem;border-radius:50%;border:2px solid var(--line2)}
.tag h3{font-size:1.45rem}
.tag p{margin:0;color:var(--muted)}
.tag .p{font:400 1.7rem/1 var(--hf);color:var(--accent2);margin-top:.5rem}
.tag .p small{font:600 .78rem system-ui,sans-serif;color:var(--muted);margin-right:.35rem;text-transform:uppercase;letter-spacing:.08em}
.steps{list-style:none;margin:0;padding:0;display:grid;gap:1rem;counter-reset:st}
.steps li{padding:1.6rem;border:1px solid rgba(244,236,224,.16);border-radius:18px;background:rgba(255,255,255,.03)}
.steps .num{font:400 2.6rem/1 var(--hf);color:#e0a77f}
.steps h3{font-size:1.5rem;margin:.5rem 0 .3rem;color:#fff}
.steps p{margin:0;color:var(--on-dark-muted)}
.dark .sh .eyebrow{color:#e0a77f}
.quote{display:grid;gap:1.6rem;align-items:stretch}
.quote .pic{border-radius:18px;overflow:hidden;min-block-size:16rem;position:relative}
.quote .pic img{position:absolute;inset:0;inline-size:100%;block-size:100%;object-fit:cover}
.visit{display:grid;gap:1.2rem}
@media(min-width:640px){.tags{grid-template-columns:1fr 1fr}}
@media(min-width:900px){.hero{grid-template-columns:1.05fr .95fr;gap:3.6rem}.tags{grid-template-columns:repeat(3,1fr)}.steps{grid-template-columns:repeat(3,1fr)}.quote{grid-template-columns:.8fr 1.2fr}.visit{grid-template-columns:1fr 1fr 1.3fr}}
"""

SAPA_TXT = {
    "pt": dict(
        nav=[("arranjos", "Arranjos"), ("como", "Como funciona"), ("orcamento", "Orçamento"), ("contacto", "Contacto")], cta="Pedir orçamento",
        sub="Sapateiro &amp; chaves · Campo de Ourique", kicker="Sapateiro de bairro · desde 1987", h1="Bons sapatos merecem <span>uma segunda vida.</span>",
        lede="Meias-solas, tacões, costuras e chaves – feito à mão, no próprio bairro. Mande uma foto e receba o preço no mesmo dia.",
        b1="Orçamento por foto", b2="Ver arranjos", facts=["Pronto em 48 h", "Chaves na hora", "Seg–Sáb"],
        alt="Artesão concentrado na bancada da oficina, com chaves e ferramentas penduradas na parede", stamp=("48 h", "prontos"),
        arr_k="Arranjos &amp; preços", arr_h="Preços claros, trabalho à mão", arr_p="O preço final confirma-se ao ver a peça – sem surpresas.", fr="desde",
        svc=[("Meias-solas", "Couro ou borracha, cosidas ou coladas", 18), ("Tacões", "Senhora e homem, na hora", 8),
             ("Duplicação de chaves", "Casa, cacifo, gorja e multiponto", 3), ("Fechos de botas", "Substituição completa", 15),
             ("Costuras e colagens", "Sapatos, malas, cintos", 6), ("Tingir e restaurar couro", "Recupera a cor original", 20)],
        note="Preços de exemplo – negócio fictício.",
        st_k="Como funciona", st_h="Três passos, sem filas", st_p="Do pedido à peça pronta, sem telefonemas.",
        steps=[("Envie uma foto", "Pelo formulário ou WhatsApp, com o que precisa de arranjar."), ("Receba o preço", "Respondemos no mesmo dia útil, sem compromisso."), ("Deixe e levante", "A maioria dos arranjos fica pronta em 48 horas.")],
        gal_k="Da oficina", gal_h="Couro bem tratado dura uma vida",
        gal=["Sapatos de couro castanho engraxados sobre madeira", "Cinto de couro com fivela metálica", "Mala de couro castanha restaurada", "Sapatos pretos de couro com acabamento brilhante"],
        q_k="Orçamento por foto", q_h="Mande uma foto, receba o preço", q_p="Sem compromisso. Respondemos no mesmo dia útil.",
        q_alt="Artesão de avental a trabalhar numa peça na oficina",
        f_what="O que precisa?", whats=["Meias-solas", "Tacões", "Chaves", "Fecho", "Costura / colagem", "Restauro de couro", "Outro"],
        f_photo="Fotografia", f_photo_h="JPG ou PNG, tirada com o telemóvel.", f_desc="Descreva o arranjo",
        f_send="Pedir orçamento", f_note="No site real, a foto chega por e-mail ou WhatsApp.",
        vis_k="Visite-nos", vis_h="Horário &amp; contacto", vis_p="Passe por cá ou mande uma foto primeiro.",
        rows=[("Segunda a sexta", "09:00 – 19:00"), ("Sábado", "09:30 – 13:00"), ("Domingo", None)],
        addr="Rua Imaginária, 00 – Campo de Ourique, Lisboa", map_alt="Mapa de Campo de Ourique, Lisboa, com a zona da sapataria assinalada", call="Ligar",
        faq=[("Quanto tempo demora um arranjo?", "A maioria fica pronta em 48 horas. Tacões e chaves fazemos na hora."),
             ("Arranjam ténis e sapatilhas?", "Sim, colagens e algumas solas. Mande uma foto e dizemos se vale a pena."),
             ("Fazem chaves de carro?", "Fazemos chaves de casa, cacifo e multiponto. Chaves de carro com chip não."),
             ("Como pago?", "Dinheiro, cartão ou MB WAY, quando levanta a peça.")],
        tagline="Sapateiro e chaves em Campo de Ourique, Lisboa.", fh=["Seg–Sex 09:00–19:00", "Sáb 09:30–13:00", "Dom fechado"],
        title="Sapataria Meia-Sola", desc="Exemplo de site de uma página para um sapateiro em Lisboa (negócio fictício).",
        what="Uma página com tabela de arranjos, processo em 3 passos, orçamento por foto, horário com “aberto agora”, mapa e botão de contacto fixo no telemóvel – em português, inglês e alemão.",
    ),
    "en": dict(
        nav=[("arranjos", "Repairs"), ("como", "How it works"), ("orcamento", "Quote"), ("contacto", "Contact")], cta="Get a quote",
        sub="Shoe repair &amp; keys · Campo de Ourique", kicker="Neighbourhood cobbler · since 1987", h1="Good shoes deserve <span>a second life.</span>",
        lede="Resoling, heels, stitching and keys – done by hand, right here in the neighbourhood. Send a photo and get a price the same day.",
        b1="Quote by photo", b2="See repairs", facts=["Ready in 48 h", "Keys while you wait", "Mon–Sat"],
        alt="Craftsman concentrating at his workbench, with keys and tools hanging on the wall", stamp=("48 h", "ready"),
        arr_k="Repairs &amp; prices", arr_h="Clear prices, handmade work", arr_p="The final price is confirmed when we see the item – no surprises.", fr="from",
        svc=[("Resoling", "Leather or rubber, stitched or glued", 18), ("Heels", "Women's and men's, while you wait", 8),
             ("Key cutting", "House, locker, mortice and multi-point", 3), ("Boot zips", "Full replacement", 15),
             ("Stitching &amp; gluing", "Shoes, bags, belts", 6), ("Leather dyeing &amp; restoring", "Brings back the original colour", 20)],
        note="Example prices – fictional business.",
        st_k="How it works", st_h="Three steps, no queues", st_p="From request to finished repair, no phone calls needed.",
        steps=[("Send a photo", "Through the form or WhatsApp, showing what needs fixing."), ("Get a price", "We reply the same working day, no obligation."), ("Drop off &amp; collect", "Most repairs are ready within 48 hours.")],
        gal_k="From the workshop", gal_h="Well-kept leather lasts a lifetime",
        gal=["Polished brown leather shoes on wood", "Leather belt with a metal buckle", "Restored brown leather bag", "Black leather shoes with a glossy finish"],
        q_k="Quote by photo", q_h="Send a photo, get a price", q_p="No obligation. We reply the same working day.",
        q_alt="Craftsman in an apron working on a piece in the workshop",
        f_what="What do you need?", whats=["Resoling", "Heels", "Keys", "Zip", "Stitching / gluing", "Leather restoring", "Other"],
        f_photo="Photo", f_photo_h="JPG or PNG, taken with your phone.", f_desc="Describe the repair",
        f_send="Request a quote", f_note="On the real site, the photo arrives by email or WhatsApp.",
        vis_k="Visit us", vis_h="Hours &amp; contact", vis_p="Drop by, or send us a photo first.",
        rows=[("Monday to Friday", "09:00 – 19:00"), ("Saturday", "09:30 – 13:00"), ("Sunday", None)],
        addr="Rua Imaginária, 00 – Campo de Ourique, Lisbon", map_alt="Map of Campo de Ourique, Lisbon, with the shop's area marked", call="Call",
        faq=[("How long does a repair take?", "Most repairs are ready within 48 hours. Heels and keys are done while you wait."),
             ("Do you repair trainers?", "Yes, gluing and some soles. Send a photo and we'll tell you whether it's worth it."),
             ("Do you cut car keys?", "We cut house, locker and multi-point keys, but not chipped car keys."),
             ("How do I pay?", "Cash, card or MB WAY when you collect.")],
        tagline="Shoe repair and keys in Campo de Ourique, Lisbon.", fh=["Mon–Fri 09:00–19:00", "Sat 09:30–13:00", "Sun closed"],
        title="Sapataria Meia-Sola – Shoe repair", desc="Example one-page website for a shoe repair shop in Lisbon (fictional business).",
        what="One page with a repair price list, a 3-step process, quotes by photo, opening hours with “open now”, a map and a sticky contact button on mobile – in Portuguese, English and German.",
    ),
    "de": dict(
        nav=[("arranjos", "Reparaturen"), ("como", "So geht's"), ("orcamento", "Angebot"), ("contacto", "Kontakt")], cta="Angebot anfragen",
        sub="Schuhmacher &amp; Schlüssel · Campo de Ourique", kicker="Schuhmacher im Viertel · seit 1987", h1="Gute Schuhe verdienen <span>ein zweites Leben.</span>",
        lede="Neue Sohlen, Absätze, Nähte und Schlüssel – von Hand gemacht, direkt im Viertel. Foto schicken und noch am selben Tag den Preis erhalten.",
        b1="Angebot per Foto", b2="Reparaturen ansehen", facts=["Fertig in 48 Std.", "Schlüssel sofort", "Mo–Sa"],
        alt="Handwerker konzentriert an der Werkbank, Schlüssel und Werkzeug hängen an der Wand", stamp=("48 Std.", "fertig"),
        arr_k="Reparaturen &amp; Preise", arr_h="Klare Preise, echte Handarbeit", arr_p="Den Endpreis bestätigen wir, sobald wir das Stück gesehen haben – ohne Überraschungen.", fr="ab",
        svc=[("Neue Sohlen", "Leder oder Gummi, genäht oder geklebt", 18), ("Absätze", "Damen und Herren, sofort", 8),
             ("Schlüssel nachmachen", "Haus, Spind, Buntbart und Mehrpunkt", 3), ("Stiefel-Reißverschlüsse", "Kompletter Austausch", 15),
             ("Nähen &amp; Kleben", "Schuhe, Taschen, Gürtel", 6), ("Leder färben &amp; aufarbeiten", "Bringt die Originalfarbe zurück", 20)],
        note="Beispielpreise – fiktiver Betrieb.",
        st_k="So geht's", st_h="Drei Schritte, ohne Warteschlange", st_p="Von der Anfrage bis zur fertigen Reparatur – ganz ohne Anruf.",
        steps=[("Foto schicken", "Über das Formular oder per WhatsApp, mit dem, was repariert werden soll."), ("Preis erhalten", "Wir antworten am selben Werktag, unverbindlich."), ("Bringen &amp; abholen", "Die meisten Reparaturen sind in 48 Stunden fertig.")],
        gal_k="Aus der Werkstatt", gal_h="Gepflegtes Leder hält ein Leben lang",
        gal=["Polierte braune Lederschuhe auf Holz", "Ledergürtel mit Metallschnalle", "Restaurierte braune Ledertasche", "Schwarze Lederschuhe mit glänzendem Finish"],
        q_k="Angebot per Foto", q_h="Foto schicken, Preis erhalten", q_p="Unverbindlich. Wir antworten am selben Werktag.",
        q_alt="Handwerker mit Schürze bei der Arbeit in der Werkstatt",
        f_what="Was brauchen Sie?", whats=["Neue Sohlen", "Absätze", "Schlüssel", "Reißverschluss", "Nähen / Kleben", "Leder aufarbeiten", "Sonstiges"],
        f_photo="Foto", f_photo_h="JPG oder PNG, mit dem Handy aufgenommen.", f_desc="Beschreiben Sie die Reparatur",
        f_send="Angebot anfragen", f_note="Auf der echten Website kommt das Foto per E-Mail oder WhatsApp an.",
        vis_k="Besuchen Sie uns", vis_h="Öffnungszeiten &amp; Kontakt", vis_p="Kommen Sie vorbei oder schicken Sie uns zuerst ein Foto.",
        rows=[("Montag bis Freitag", "09:00 – 19:00"), ("Samstag", "09:30 – 13:00"), ("Sonntag", None)],
        addr="Rua Imaginária, 00 – Campo de Ourique, Lissabon", map_alt="Karte von Campo de Ourique, Lissabon, mit markiertem Bereich der Werkstatt", call="Anrufen",
        faq=[("Wie lange dauert eine Reparatur?", "Die meisten Reparaturen sind in 48 Stunden fertig. Absätze und Schlüssel machen wir sofort."),
             ("Reparieren Sie auch Sneaker?", "Ja, Klebungen und manche Sohlen. Schicken Sie ein Foto, dann sagen wir, ob es sich lohnt."),
             ("Machen Sie Autoschlüssel?", "Haus-, Spind- und Mehrpunktschlüssel ja, Autoschlüssel mit Chip nein."),
             ("Wie bezahle ich?", "Bar, mit Karte oder MB WAY bei der Abholung.")],
        tagline="Schuhmacher und Schlüsseldienst in Campo de Ourique, Lissabon.", fh=["Mo–Fr 09:00–19:00", "Sa 09:30–13:00", "So geschlossen"],
        title="Sapataria Meia-Sola – Schuhmacher", desc="Beispiel-Website (One-Pager) für einen Schuhmacher in Lissabon (fiktiver Betrieb).",
        what="Eine Seite mit Preisliste, 3-Schritte-Ablauf, Angebot per Foto, Öffnungszeiten mit „Jetzt geöffnet“, Karte und fixiertem Kontaktbutton auf dem Handy – auf Portugiesisch, Englisch und Deutsch.",
    ),
}


def sapateiro(site: str, lang: str = "pt") -> str:
    slug = "sapateiro"
    t, L = SAPA_TXT[lang], L10N[lang]
    pre = ctx(slug, lang)
    tags = "".join(f'<div class="tag card rv"><h3>{n}</h3><p>{d}</p><span class="p"><small>{t["fr"]}</small>{money(p, "EUR", lang)}</span></div>' for n, d, p in t["svc"])
    st = "".join(f'<li class="rv"><span class="num">0{i}</span><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(t["steps"], 1))
    r = t["rows"]
    rows = [(r[0][0], r[0][1], "1 2 3 4 5", False), (r[1][0], r[1][1], "6", False), (r[2][0], L["closed_d"], "0", False)]
    sched = {d: [[540, 1140]] for d in (1, 2, 3, 4, 5)} | {6: [[570, 780]]}
    qform = (select(t["f_what"], "arranjo", t["whats"])
             + field(t["f_photo"], "foto", "file", req=False, extra=' accept="image/*"', hint=t["f_photo_h"])
             + field(t["f_desc"], "descricao", "textarea", req=False) + name_phone(lang))
    logo = f'<a class="logo" href="#main">Sapataria Meia-Sola<small>{t["sub"]}</small></a>'
    f = t["facts"]
    body = f"""
{header(slug, lang, logo, t["nav"], ("orcamento", t["cta"]))}
<main id="main">
<section class="wrap hero">
  <div class="anim">
    <p class="eyebrow">{t["kicker"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="row"><a class="btn" href="#orcamento">{CAM_SVG} {t["b1"]}</a><a class="btn o" href="#arranjos">{t["b2"]}</a></div>
    <ul class="facts"><li>{CLOCK_SVG} {f[0]}</li><li>{CHECK_SVG} {f[1]}</li><li>{CAL_SVG} {f[2]}</li></ul>
  </div>
  <div class="frame anim2"><div class="im">{hero_img(t["alt"], "(min-width:900px) 46vw, 100vw", pre, slug)}</div>
    <div class="stamp" aria-hidden="true"><span><b>{t["stamp"][0]}</b>{t["stamp"][1]}</span></div></div>
</section>
<section class="s alt" id="arranjos"><div class="wrap">
  {sh(t["arr_k"], t["arr_h"], t["arr_p"])}
  <div class="tags">{tags}</div><p class="note">{t["note"]}</p>
</div></section>
<section class="s dark" id="como"><div class="wrap">
  {sh(t["st_k"], t["st_h"], t["st_p"])}
  <ol class="steps">{st}</ol>
</div></section>
<section class="s wrap" id="galeria" aria-labelledby="gal-h">{sh(t["gal_k"], t["gal_h"], "", "gal-h")}{gallery(t["gal"], pre)}</section>
<section class="s alt" id="orcamento"><div class="wrap">
  {sh(t["q_k"], t["q_h"], t["q_p"])}
  <div class="quote"><div class="pic rv">{img(pre + "img/banca.svg", t["q_alt"], 600, 750)}</div>
    {form(lang, "forcamento", qform, f"{CAM_SVG} {t['f_send']}", t["f_note"])}</div>
</div></section>
{reviews_section(lang)}
<section class="s alt" id="contacto"><div class="wrap">
  {sh(t["vis_k"], t["vis_h"], t["vis_p"])}
  <div class="visit">
    <div class="card rv"><h3 style="margin-bottom:.8rem">{L["hours"]}</h3>{hours_table(lang, rows, sched, "Europe/Lisbon")}</div>
    <div class="card contact rv"><p><b>{L["address"]}</b>{t["addr"]}</p><p><b>WhatsApp</b>+351 9XX XXX XXX <small>{L["fict"]}</small></p>
      <div class="row"><a class="btn sm" href="#orcamento">{CHAT_SVG} WhatsApp</a><a class="btn o sm" href="#contacto">{PHONE_SVG} {t["call"]}</a></div></div>
    <div>{map_block(lang, pre, t["map_alt"], "Campo+de+Ourique%2C+Lisboa")}</div>
  </div>
</div></section>
{faq_section(lang, t["faq"])}
</main>
{footer(lang, "Sapataria Meia-Sola", t["tagline"], [(L["hours"], t["fh"]), (L["contact"], [t["addr"], "+351 9XX XXX XXX " + L["fict"]])])}
{mcta(lang, ("orcamento", f"{CAM_SVG} {t['nav'][2][1]}"), ("arranjos", t["nav"][0][1]))}"""
    return doc(slug=slug, lang=lang, title=t["title"], desc=t["desc"], site=site, theme=SAPA_T, font="dmserif", css=SAPA_CSS,
               body=body, pkg="Vitrine", what=t["what"], sizes="(min-width:900px) 46vw, 100vw")


# ================================================================== cafe (EN/PT/DE, Dublin, Vitrine)
CAFE_T = {"bg": "#f3eee5", "surface": "#fffdf8", "soft": "#e9e2d3", "field": "#fffefb", "ink": "#2b211c", "muted": "#5f5048",
          "line": "#e0d6c4", "line2": "#c4b59c", "accent": "#41604a", "on-accent": "#ffffff", "accent2": "#a85a2a",
          "link": "#41604a", "focus": "#41604a", "hdr": "rgba(243,238,229,.9)", "dark": "#2b211c", "on-dark": "#f3eee5",
          "on-dark-muted": "#d5c9b9", "pin": "#a85a2a", "hf": '"Young Serif",Georgia,"Times New Roman",serif', "hw": "400",
          "br": "14px", "rc": "22px", "ri": "16px"}
CAFE_CSS = """
.hero{text-align:center}
.hero .lede{margin-inline:auto}
.hero .row,.hero .facts{justify-content:center}
.hero h1 span{color:var(--accent);display:block}
.hero .status{margin-bottom:1.2rem}
.pic{margin:2.6rem auto 0;max-inline-size:960px;border-radius:28px;overflow:hidden;aspect-ratio:16/10;box-shadow:0 40px 80px -50px rgba(43,33,28,.7)}
.board{display:grid;gap:1rem;background:var(--dark);color:var(--on-dark);border-radius:26px;padding:clamp(1.4rem,4vw,2.6rem)}
.board h3{font-size:1.6rem;color:#f1c79b;margin-bottom:.5rem}
.board ul{list-style:none;margin:0;padding:0}
.board li{display:flex;justify-content:space-between;gap:1rem;padding:.7rem 0;border-bottom:1px dashed rgba(243,238,229,.2)}
.board em{display:block;font-style:normal;color:var(--on-dark-muted);font-size:.86rem}
.board .pr{font-variant-numeric:tabular-nums;font-weight:700;white-space:nowrap}
.bake{display:grid;gap:0;border-radius:26px;overflow:hidden;background:var(--surface);border:1px solid var(--line)}
.bake img{inline-size:100%;block-size:100%;object-fit:cover;aspect-ratio:4/3}
.bake .in{padding:clamp(1.4rem,4vw,2.6rem);align-self:center}
.bake h3{font-size:clamp(1.7rem,3.5vw,2.4rem);margin:.2rem 0 .7rem}
.bake p{color:var(--muted);margin:0 0 1.4rem}
.order{display:grid;gap:1.6rem;align-items:start}
.order .pic2{border-radius:22px;overflow:hidden}
.order .pic2 img{inline-size:100%;aspect-ratio:4/3;object-fit:cover}
.visit{display:grid;gap:1rem}
@media(min-width:760px){.board{grid-template-columns:repeat(3,1fr);gap:2rem}.bake{grid-template-columns:1fr 1fr}.bake img{aspect-ratio:auto}}
@media(min-width:900px){.order{grid-template-columns:1fr 1fr}.visit{grid-template-columns:1fr 1fr 1.3fr}}
"""

CAFE_TXT = {
    "en": dict(
        nav=[("menu", "Menu"), ("bake", "Today's bake"), ("order", "Cakes &amp; catering"), ("visit", "Visit")], cta="Find us",
        sub="Café · Stoneybatter, Dublin", h1="Good coffee, <span>slow mornings.</span>",
        lede="A neighbourhood café in Stoneybatter, Dublin. Specialty coffee, brunch until 2pm and bakes from our own oven every morning.",
        b1="See the menu", b2="Directions", facts=["Brunch until 2pm", "Oat milk at no extra cost", "Dogs welcome"],
        alt="Bright café interior with hanging lamps, wooden tables and a guest by the window",
        menu_k="Menu", menu_h="On the board today", menu_p="Oat milk at no extra charge. Ask us about gluten-free bakes.",
        menu=[("Coffee", [("Espresso", "", 2.6), ("Flat white", "Oat or dairy", 3.8), ("Filter of the week", "Irish roaster", 3.5), ("Hot chocolate", "", 3.9)]),
              ("Brunch", [("Sourdough toast", "Butter &amp; jam", 4.5), ("Smashed avocado", "Poached egg, chilli", 11.5), ("Full Irish (veggie too)", "Until 2pm", 14), ("Soup &amp; brown bread", "Daily", 8.5)]),
              ("Bakes", [("Cinnamon bun", "", 3.6), ("Scone, cream &amp; jam", "", 4.2), ("Banana bread", "", 3.8), ("Lemon drizzle", "", 4)])],
        note="Example menu and prices – fictional business.",
        bake_k="Today's bake", bake_h="Brown butter &amp; sea salt cookies", bake_alt="Freshly baked chocolate chip cookies piled on a tray",
        bake_p="Out of the oven at 10:00. The owner changes this box from her phone each morning – no developer needed.", bake_b="Come by",
        gal_k="Inside the café", gal_h="Window seats, good light, no rush",
        gal=["Flat white with latte art on a saucer with a spoon", "Barista pouring milk into a cappuccino", "Espresso machine pouring a shot into a white cup", "Latte with heart-shaped foam art on a wooden table"],
        or_k="Cakes &amp; catering", or_h="Order a cake or coffee for the office", or_p="Whole cakes, boxes of bakes and coffee for meetings – order two days ahead, collect in store.",
        or_alt="Brunch table with coffee, pastries and fresh fruit seen from above",
        f_what="What would you like?", whats=["Whole cake (serves 10)", "Box of 6 bakes", "Box of 12 bakes", "Coffee for a meeting (10 cups)"],
        f_date="Collection date", f_send="Send order request", f_note="On the real site, orders arrive by email.",
        vis_k="Visit", vis_h="Come say hello", vis_p="Walk-ins only. Dogs and laptops welcome (laptops not at weekends).",
        rows=[("Monday – Friday", "07:30 – 17:00"), ("Saturday", "09:00 – 17:00"), ("Sunday", "09:00 – 15:00")],
        addr="00 Imaginary Lane, Stoneybatter, Dublin 7", luas="Luas Red Line: Museum stop, 4 min walk", map_alt="Map of Stoneybatter, Dublin, with the café's area marked",
        faq=[("Can I book a table?", "We're walk-in only, but for groups of 6 or more just send us a message the day before."),
             ("Do you have gluten-free options?", "Yes, at least one gluten-free bake every day, and gluten-free bread for brunch."),
             ("Can I work from the café?", "On weekdays, yes – there's Wi-Fi and plugs by the window. At weekends we keep tables free for brunch."),
             ("Are dogs allowed?", "Of course. Water bowl by the door.")],
        tagline="Neighbourhood café in Stoneybatter, Dublin.", fh=["Mon–Fri 07:30–17:00", "Sat 09:00–17:00", "Sun 09:00–15:00"],
        title="Linden & Oat – Café in Dublin", desc="Example one-page website for a neighbourhood café in Dublin (fictional business).",
        what="One page with a menu board, a daily bake the owner edits, cake and catering orders, opening hours with “open now”, a map and a sticky directions button on mobile – in English, Portuguese and German.",
    ),
    "pt": dict(
        nav=[("menu", "Ementa"), ("bake", "Bolo do dia"), ("order", "Encomendas"), ("visit", "Visitar")], cta="Como chegar",
        sub="Café · Stoneybatter, Dublin", h1="Bom café, <span>manhãs sem pressa.</span>",
        lede="Um café de bairro em Stoneybatter, Dublin. Café de especialidade, brunch até às 14h e bolos do nosso forno todas as manhãs.",
        b1="Ver a ementa", b2="Como chegar", facts=["Brunch até às 14h", "Bebida vegetal sem custo extra", "Cães bem-vindos"],
        alt="Interior luminoso de um café com candeeiros suspensos, mesas de madeira e um cliente à janela",
        menu_k="Ementa", menu_h="No quadro de hoje", menu_p="Bebida de aveia sem custo extra. Pergunte-nos pelos bolos sem glúten.",
        menu=[("Café", [("Espresso", "", 2.6), ("Flat white", "Aveia ou leite", 3.8), ("Filtro da semana", "Torrefação irlandesa", 3.5), ("Chocolate quente", "", 3.9)]),
              ("Brunch", [("Tosta de massa-mãe", "Manteiga e compota", 4.5), ("Abacate esmagado", "Ovo escalfado, malagueta", 11.5), ("Full Irish (também vegetariano)", "Até às 14h", 14), ("Sopa e pão escuro", "Todos os dias", 8.5)]),
              ("Bolos", [("Rolo de canela", "", 3.6), ("Scone com natas e compota", "", 4.2), ("Bolo de banana", "", 3.8), ("Bolo de limão", "", 4)])],
        note="Ementa e preços de exemplo – negócio fictício.",
        bake_k="Bolo do dia", bake_h="Bolachas de manteiga tostada e flor de sal", bake_alt="Bolachas com pepitas de chocolate acabadas de sair do forno, empilhadas num tabuleiro",
        bake_p="Saem do forno às 10:00. A dona muda esta caixa todas as manhãs no telemóvel – sem precisar de programador.", bake_b="Passe por cá",
        gal_k="Dentro do café", gal_h="Lugares à janela, boa luz, sem pressa",
        gal=["Flat white com latte art num pires com colher", "Barista a deitar leite num cappuccino", "Máquina de espresso a tirar um café para uma chávena branca", "Latte com coração de espuma numa mesa de madeira"],
        or_k="Bolos &amp; catering", or_h="Encomende um bolo ou café para o escritório", or_p="Bolos inteiros, caixas de bolos e café para reuniões – encomende com dois dias de antecedência e levante na loja.",
        or_alt="Mesa de brunch com café, bolos e fruta fresca vista de cima",
        f_what="O que deseja?", whats=["Bolo inteiro (10 fatias)", "Caixa de 6 bolos", "Caixa de 12 bolos", "Café para reunião (10 chávenas)"],
        f_date="Data de levantamento", f_send="Enviar encomenda", f_note="No site real, a encomenda chega por e-mail.",
        vis_k="Visitar", vis_h="Venha dizer olá", vis_p="Sem reservas. Cães e portáteis bem-vindos (portáteis não ao fim de semana).",
        rows=[("Segunda – Sexta", "07:30 – 17:00"), ("Sábado", "09:00 – 17:00"), ("Domingo", "09:00 – 15:00")],
        addr="00 Imaginary Lane, Stoneybatter, Dublin 7", luas="Luas linha vermelha: paragem Museum, 4 min a pé", map_alt="Mapa de Stoneybatter, Dublin, com a zona do café assinalada",
        faq=[("Posso reservar mesa?", "Não fazemos reservas, mas para grupos de 6 ou mais mande-nos uma mensagem na véspera."),
             ("Têm opções sem glúten?", "Sim, pelo menos um bolo sem glúten por dia e pão sem glúten no brunch."),
             ("Posso trabalhar no café?", "Durante a semana, sim – há Wi-Fi e tomadas junto à janela. Ao fim de semana guardamos as mesas para o brunch."),
             ("Os cães podem entrar?", "Claro. Há uma tigela de água à porta.")],
        tagline="Café de bairro em Stoneybatter, Dublin.", fh=["Seg–Sex 07:30–17:00", "Sáb 09:00–17:00", "Dom 09:00–15:00"],
        title="Linden & Oat – Café em Dublin", desc="Exemplo de site de uma página para um café de bairro em Dublin (negócio fictício).",
        what="Uma página com quadro de ementa, bolo do dia editável pela dona, encomendas, horário com “aberto agora”, mapa e botão de direções fixo no telemóvel – em inglês, português e alemão.",
    ),
    "de": dict(
        nav=[("menu", "Karte"), ("bake", "Gebäck des Tages"), ("order", "Torten &amp; Catering"), ("visit", "Besuch")], cta="Anfahrt",
        sub="Café · Stoneybatter, Dublin", h1="Guter Kaffee, <span>entspannte Morgen.</span>",
        lede="Ein Nachbarschaftscafé in Stoneybatter, Dublin. Spezialitätenkaffee, Brunch bis 14 Uhr und jeden Morgen frisches Gebäck aus dem eigenen Ofen.",
        b1="Zur Karte", b2="Anfahrt", facts=["Brunch bis 14 Uhr", "Hafermilch ohne Aufpreis", "Hunde willkommen"],
        alt="Helles Café mit Hängelampen, Holztischen und einem Gast am Fenster",
        menu_k="Karte", menu_h="Heute auf der Tafel", menu_p="Hafermilch ohne Aufpreis. Fragen Sie nach glutenfreiem Gebäck.",
        menu=[("Kaffee", [("Espresso", "", 2.6), ("Flat White", "Hafer- oder Kuhmilch", 3.8), ("Filterkaffee der Woche", "Irische Rösterei", 3.5), ("Heiße Schokolade", "", 3.9)]),
              ("Brunch", [("Sauerteig-Toast", "Butter &amp; Marmelade", 4.5), ("Avocado-Brot", "Pochiertes Ei, Chili", 11.5), ("Full Irish (auch vegetarisch)", "Bis 14 Uhr", 14), ("Suppe &amp; Brown Bread", "Täglich", 8.5)]),
              ("Gebäck", [("Zimtschnecke", "", 3.6), ("Scone mit Sahne &amp; Marmelade", "", 4.2), ("Bananenbrot", "", 3.8), ("Zitronenkuchen", "", 4)])],
        note="Beispielkarte und -preise – fiktiver Betrieb.",
        bake_k="Gebäck des Tages", bake_h="Cookies mit brauner Butter &amp; Meersalz", bake_alt="Frisch gebackene Schoko-Cookies, auf einem Blech gestapelt",
        bake_p="Um 10:00 Uhr aus dem Ofen. Die Inhaberin ändert diesen Kasten jeden Morgen am Handy – ganz ohne Programmierer.", bake_b="Vorbeikommen",
        gal_k="Im Café", gal_h="Fensterplätze, gutes Licht, keine Eile",
        gal=["Flat White mit Latte Art auf Untertasse mit Löffel", "Barista gießt Milch in einen Cappuccino", "Espressomaschine lässt einen Espresso in eine weiße Tasse laufen", "Latte mit Milchschaum-Herz auf einem Holztisch"],
        or_k="Torten &amp; Catering", or_h="Torte oder Kaffee fürs Büro bestellen", or_p="Ganze Torten, Gebäckboxen und Kaffee für Meetings – zwei Tage vorher bestellen, im Café abholen.",
        or_alt="Brunch-Tisch mit Kaffee, Gebäck und frischem Obst von oben",
        f_what="Was möchten Sie?", whats=["Ganze Torte (10 Stück)", "Box mit 6 Gebäckstücken", "Box mit 12 Gebäckstücken", "Kaffee für ein Meeting (10 Tassen)"],
        f_date="Abholdatum", f_send="Bestellung anfragen", f_note="Auf der echten Website kommt die Bestellung per E-Mail an.",
        vis_k="Besuch", vis_h="Kommen Sie vorbei", vis_p="Keine Reservierung nötig. Hunde und Laptops willkommen (Laptops nicht am Wochenende).",
        rows=[("Montag – Freitag", "07:30 – 17:00"), ("Samstag", "09:00 – 17:00"), ("Sonntag", "09:00 – 15:00")],
        addr="00 Imaginary Lane, Stoneybatter, Dublin 7", luas="Luas Red Line: Haltestelle Museum, 4 Min. zu Fuß", map_alt="Karte von Stoneybatter, Dublin, mit markiertem Bereich des Cafés",
        faq=[("Kann ich einen Tisch reservieren?", "Wir arbeiten ohne Reservierung, aber für Gruppen ab 6 Personen schreiben Sie uns am Vortag einfach eine Nachricht."),
             ("Gibt es glutenfreie Optionen?", "Ja, jeden Tag mindestens ein glutenfreies Gebäck und glutenfreies Brot zum Brunch."),
             ("Kann ich im Café arbeiten?", "Unter der Woche ja – es gibt WLAN und Steckdosen am Fenster. Am Wochenende halten wir die Tische für den Brunch frei."),
             ("Sind Hunde erlaubt?", "Natürlich. Ein Wassernapf steht an der Tür.")],
        tagline="Nachbarschaftscafé in Stoneybatter, Dublin.", fh=["Mo–Fr 07:30–17:00", "Sa 09:00–17:00", "So 09:00–15:00"],
        title="Linden & Oat – Café in Dublin", desc="Beispiel-Website (One-Pager) für ein Nachbarschaftscafé in Dublin (fiktiver Betrieb).",
        what="Eine Seite mit Menütafel, Tagesgebäck zum Selbst-Ändern, Bestellanfragen, Öffnungszeiten mit „Jetzt geöffnet“, Karte und fixiertem Anfahrt-Button auf dem Handy – auf Englisch, Portugiesisch und Deutsch.",
    ),
}


def cafe(site: str, lang: str = "en") -> str:
    slug = "cafe"
    t, L = CAFE_TXT[lang], L10N[lang]
    pre = ctx(slug, lang)
    board = "".join('<div><h3>' + c + "</h3><ul>" + "".join(
        f'<li><div>{n}{f"<em>{d}</em>" if d else ""}</div><span class="pr">{money(p, "EUR", lang)}</span></li>' for n, d, p in items) + "</ul></div>" for c, items in t["menu"])
    r = t["rows"]
    rows = [(r[0][0], r[0][1], "1 2 3 4 5", False), (r[1][0], r[1][1], "6", False), (r[2][0], r[2][1], "0", False)]
    sched = {d: [[450, 1020]] for d in (1, 2, 3, 4, 5)} | {6: [[540, 1020]], 0: [[540, 900]]}
    oform = (select(t["f_what"], "pedido", t["whats"]) + field(t["f_date"], "data", "date")
             + name_phone(lang, email=True) + field(L["notes"], "notas", "textarea", req=False))
    logo = f'<a class="logo" href="#main">Linden &amp; Oat<small>{t["sub"]}</small></a>'
    f = t["facts"]
    hours_status = hours_table(lang, rows, sched, "Europe/Dublin")
    body = f"""
{header(slug, lang, logo, t["nav"], ("visit", t["cta"]))}
<main id="main">
<section class="wrap hero">
  <div class="anim">
    <h1>{t["h1"]}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="row"><a class="btn" href="#menu">{t["b1"]}</a><a class="btn o" href="#visit">{PIN_SVG} {t["b2"]}</a></div>
    <ul class="facts"><li>{CLOCK_SVG} {f[0]}</li><li>{CHECK_SVG} {f[1]}</li><li>{CHECK_SVG} {f[2]}</li></ul>
  </div>
  <div class="pic anim2">{hero_img(t["alt"], "(min-width:1000px) 960px, 100vw", pre, slug)}</div>
</section>
<section class="s wrap" id="menu">{sh(t["menu_k"], t["menu_h"], t["menu_p"])}<div class="board rv">{board}</div><p class="note">{t["note"]}</p></section>
<section class="s alt" id="bake"><div class="wrap"><article class="bake rv" aria-labelledby="bake-h">{img(pre + "img/bake.svg", t["bake_alt"], 600, 450)}
  <div class="in"><p class="eyebrow">{t["bake_k"]}</p><h3 id="bake-h">{t["bake_h"]}</h3><p>{t["bake_p"]}</p><a class="btn" href="#visit">{t["bake_b"]}</a></div></article></div></section>
<section class="s wrap" id="gallery" aria-labelledby="gal-h">{sh(t["gal_k"], t["gal_h"], "", "gal-h")}{gallery(t["gal"], pre)}</section>
<section class="s alt" id="order"><div class="wrap">
  {sh(t["or_k"], t["or_h"], t["or_p"])}
  <div class="order"><div class="pic2 rv">{img(pre + "img/brunch.svg", t["or_alt"], 720, 540)}</div>
    {form(lang, "forder", oform, t["f_send"], t["f_note"])}</div>
</div></section>
{reviews_section(lang, "reviews")}
<section class="s alt" id="visit"><div class="wrap">
  {sh(t["vis_k"], t["vis_h"], t["vis_p"])}
  <div class="visit">
    <div class="card rv"><h3 style="margin-bottom:.8rem">{L["hours"]}</h3>{hours_status}</div>
    <div class="card contact rv"><p><b>{L["address"]}</b>{t["addr"]}</p><p><b>Luas</b>{t["luas"]}</p>
      <p><b>{L["contact"]}</b>+353 1 XXX XXXX <small>{L["fict"]}</small><br>@lindenandoat.demo <small>{L["fict"]}</small></p></div>
    <div>{map_block(lang, pre, t["map_alt"], "Stoneybatter%2C+Dublin")}</div>
  </div>
</div></section>
{faq_section(lang, t["faq"])}
</main>
{footer(lang, "Linden &amp; Oat", t["tagline"], [(L["hours"], t["fh"]), (L["contact"], [t["addr"], "+353 1 XXX XXXX " + L["fict"]])])}
{mcta(lang, ("visit", f"{PIN_SVG} {t['cta']}"), ("menu", t["nav"][0][1]))}"""
    return doc(slug=slug, lang=lang, title=t["title"], desc=t["desc"], site=site, theme=CAFE_T, font="youngserif", css=CAFE_CSS,
               body=body, pkg="Vitrine", what=t["what"], sizes="(min-width:1000px) 960px, 100vw")


# ================================================================== handyman (EN/PT/DE, Bristol, Vitrine)
HANDY_T = {"bg": "#f5f7fb", "surface": "#ffffff", "soft": "#e9eef7", "field": "#ffffff", "ink": "#14213a", "muted": "#475672",
           "line": "#dbe2ee", "line2": "#b5c1d6", "accent": "#ffc83d", "on-accent": "#14213a", "accent2": "#b45309",
           "link": "#1d4ed8", "focus": "#1d4ed8", "hdr": "rgba(245,247,251,.9)", "dark": "#14213a", "on-dark": "#f5f7fb",
           "on-dark-muted": "#c3cde0", "pin": "#14213a", "hf": '"Barlow Condensed","Arial Narrow",system-ui,sans-serif', "hw": "700",
           "br": "10px", "rc": "16px", "ri": "12px"}
HANDY_CSS = """
h1,h2,.svc h3,.logo{text-transform:uppercase;letter-spacing:.01em}
.logo i{display:inline-grid;place-items:center;inline-size:2rem;block-size:2rem;border-radius:8px;background:var(--accent);color:var(--ink);font-style:normal;margin-right:.5rem;vertical-align:middle}
.top{background:var(--dark);color:var(--on-dark)}
.top .hero{display:grid;gap:2.4rem;align-items:center}
.top h1{font-size:clamp(3rem,10vw,6rem);line-height:.92;color:#fff}
.top h1 span{color:var(--accent);display:block}
.top .lede{color:var(--on-dark-muted)}
.top .eyebrow{color:var(--accent)}
.top .btn.o{color:#fff;border-color:rgba(255,255,255,.4)}
.top .facts{color:var(--on-dark-muted)}.top .facts svg{color:var(--accent)}
.shot{position:relative;border-radius:18px;overflow:hidden;aspect-ratio:4/3;box-shadow:0 30px 60px -30px rgba(0,0,0,.7)}
.shot .badge{position:absolute;left:1rem;bottom:1rem;background:var(--accent);color:var(--ink);border-radius:12px;padding:.7rem 1rem;font-weight:700;line-height:1.2}
.shot .badge b{display:block;font:700 1.5rem/1 var(--hf);text-transform:uppercase}
.trust{background:var(--accent);color:var(--ink)}
.trust ul{display:flex;flex-wrap:wrap;justify-content:center;gap:.4rem 2rem;list-style:none;margin:0;padding-block:1rem;font-weight:700}
.trust li{display:flex;align-items:center;gap:.4rem}
.svcs{display:grid;gap:1rem}
.svc{display:grid;gap:.5rem;align-content:start;border-top:4px solid var(--accent)}
.svc h3{font-size:1.6rem}
.svc p{margin:0;color:var(--muted)}
.svc .p{font:700 1.8rem/1 var(--hf);margin-top:.4rem}
.svc .p small{font:600 .8rem system-ui,sans-serif;color:var(--muted)}
.steps{list-style:none;margin:0;padding:0;display:grid;gap:1rem;counter-reset:s}
.steps li{counter-increment:s;padding:1.5rem;border-radius:16px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12)}
.steps li::before{content:counter(s);display:grid;place-items:center;inline-size:2.6rem;block-size:2.6rem;border-radius:50%;background:var(--accent);color:var(--ink);font:700 1.3rem var(--hf);margin-bottom:.8rem}
.steps h3{font-size:1.6rem;text-transform:uppercase;color:#fff}
.steps p{margin:.3rem 0 0;color:var(--on-dark-muted)}
.dark .sh .eyebrow{color:var(--accent)}
.lang{border-color:var(--ink)}.lang a{color:var(--ink)}.lang span{background:var(--ink);color:#fff}
.quote{display:grid;gap:1.6rem;align-items:start}
.areas{display:flex;flex-wrap:wrap;gap:.45rem;list-style:none;margin:1rem 0 0;padding:0}
.areas li{padding:.35rem .8rem;border-radius:999px;background:var(--soft);font-size:.9rem;font-weight:600}
.visit{display:grid;gap:1rem}
@media(min-width:640px){.svcs{grid-template-columns:1fr 1fr}}
@media(min-width:900px){.top .hero{grid-template-columns:1.1fr .9fr;gap:3.4rem}.svcs{grid-template-columns:repeat(3,1fr)}.steps{grid-template-columns:repeat(3,1fr)}.quote{grid-template-columns:.8fr 1.2fr}.visit{grid-template-columns:1fr 1.4fr}}
"""

HANDY_TXT = {
    "en": dict(
        nav=[("services", "Services"), ("how", "How it works"), ("quote", "Free quote"), ("contact", "Contact")], cta="Get a free quote",
        kicker="Handyman · North &amp; Central Bristol", h1="Your to-do list, <span>done properly.</span>",
        lede="Small repairs, flat-pack, painting and the jobs nobody else wants. Send a photo, get a fixed price the same day.",
        b1="Get a free quote", b2="See services", facts=["Fixed-price quotes", "No call-out fee", "Mon–Sat"],
        alt="Drill, spirit level, tape measure and screws on a workbench next to house plans", badge=("Same day", "fixed-price quotes"),
        trust=["Fixed prices", "No call-out fee", "Tidy &amp; on time", "Free quotes"],
        svc_k="Services", svc_h="Services &amp; starting prices", svc_p="Honest starting prices. You get a fixed quote before any work begins.", fr="from",
        svc=[("Odd jobs &amp; repairs", "Doors that stick, dripping taps, loose handles – the whole list in one visit.", 45, "/ first hour"),
             ("Flat-pack assembly", "Wardrobes, beds, desks. Packaging taken away.", 40, ""),
             ("TV &amp; shelf mounting", "Level, secure, cables hidden where possible.", 55, ""),
             ("Painting &amp; touch-ups", "Single rooms, ceilings, woodwork and doors.", 180, "/ room"),
             ("Tiling &amp; sealant", "Re-grout and re-seal baths, showers and splashbacks.", 70, ""),
             ("Fences &amp; gates", "Panels, posts, hinges and latches.", 90, "")],
        note="Example prices – fictional business.",
        how_k="How it works", how_h="Three steps, no waiting in all day", how_p="You always know the price and the arrival window in advance.",
        steps=[("Send a photo", "Text or upload a picture of the job and your postcode."), ("Get a fixed price", "A written quote the same working day. No call-out fee."), ("Job done", "We turn up on time, tidy up and send a receipt.")],
        gal_k="Recent work", gal_h="The right tools for every job",
        gal=["Hands measuring and marking a part on a workbench", "Wall of neatly organised hand tools in a workshop", "Hammer, gloves and bricks on a wooden floor", "Hand tools laid out on a dark wooden table"],
        q_k="Free quote", q_h="Tell us about the job", q_p="Add a photo if you can – it makes the quote faster and more accurate.",
        side_h="What happens next?", side=["We reply the same working day", "You get a fixed, written price", "You choose a 2-hour arrival window"],
        f_job="Type of job", jobs=["Odd jobs &amp; repairs", "Flat-pack assembly", "TV &amp; shelf mounting", "Painting", "Tiling &amp; sealant", "Fences &amp; gates", "Something else"],
        f_pc="Postcode", f_photo="Photo of the job", f_photo_h="Optional – JPG or PNG from your phone.", f_desc="Describe the job", f_when="When?", whens=["As soon as possible", "This week", "I'm flexible"],
        f_send="Send for a free quote", f_note="On the real site, requests arrive by email or WhatsApp.",
        vis_k="Contact", vis_h="Hours &amp; service area", vis_p="Covering North and Central Bristol.",
        rows=[("Monday – Friday", "08:00 – 18:00"), ("Saturday", "09:00 – 14:00"), ("Sunday", None)],
        areas_l="Areas covered", map_alt="Map of Bishopston, Bristol, showing the centre of the service area", call="Call",
        faq=[("Do you charge for quotes?", "No. Quotes are free and the price is fixed before we start."),
             ("Are you insured?", "On the real site, the business's insurance details go here."),
             ("Do you bring materials?", "We bring fixings and sealant. Larger materials are quoted separately or you can buy your own."),
             ("How do I pay?", "By bank transfer or card after the job is done.")],
        tagline="Home repairs and odd jobs in Bristol.", fh=["Mon–Fri 08:00–18:00", "Sat 09:00–14:00", "Sun closed"],
        phone="07XXX XXX XXX", email="hello@tidyjoist.example",
        title="Tidy Joist – Handyman in Bristol", desc="Example one-page website for a handyman in Bristol, UK (fictional business).",
        what="One long page with prices, a 3-step process, a quote form with photo upload, service area, opening hours with “open now” and a sticky quote button on mobile – in English, Portuguese and German.",
    ),
    "pt": dict(
        nav=[("services", "Serviços"), ("how", "Como funciona"), ("quote", "Orçamento"), ("contact", "Contacto")], cta="Orçamento grátis",
        kicker="Faz-tudo · Norte e centro de Bristol", h1="A sua lista de tarefas, <span>bem feita.</span>",
        lede="Pequenas reparações, montagem de móveis, pintura e os trabalhos que mais ninguém quer. Envie uma foto e receba um preço fixo no mesmo dia.",
        b1="Pedir orçamento grátis", b2="Ver serviços", facts=["Orçamentos a preço fixo", "Sem taxa de deslocação", "Seg–Sáb"],
        alt="Berbequim, nível, fita métrica e parafusos numa bancada ao lado de plantas de uma casa", badge=("No mesmo dia", "orçamento a preço fixo"),
        trust=["Preços fixos", "Sem taxa de deslocação", "Limpo e pontual", "Orçamentos grátis"],
        svc_k="Serviços", svc_h="Serviços &amp; preços base", svc_p="Preços base honestos. Recebe um orçamento fixo antes de começarmos.", fr="desde",
        svc=[("Pequenas reparações", "Portas que prendem, torneiras a pingar, puxadores soltos – a lista toda numa visita.", 45, "/ 1.ª hora"),
             ("Montagem de móveis", "Roupeiros, camas, secretárias. Levamos as embalagens.", 40, ""),
             ("Instalar TV e prateleiras", "Nivelado, seguro, cabos escondidos sempre que possível.", 55, ""),
             ("Pintura e retoques", "Divisões, tetos, rodapés e portas.", 180, "/ divisão"),
             ("Azulejos e silicone", "Refazer juntas e vedar banheiras, duches e salpicadores.", 70, ""),
             ("Vedações e portões", "Painéis, postes, dobradiças e trincos.", 90, "")],
        note="Preços de exemplo – negócio fictício.",
        how_k="Como funciona", how_h="Três passos, sem ficar o dia à espera", how_p="Sabe sempre o preço e a janela de chegada com antecedência.",
        steps=[("Envie uma foto", "Uma fotografia do trabalho e o seu código postal."), ("Receba um preço fixo", "Orçamento por escrito no mesmo dia útil. Sem taxa de deslocação."), ("Trabalho feito", "Chegamos a horas, limpamos tudo e enviamos o recibo.")],
        gal_k="Trabalhos recentes", gal_h="A ferramenta certa para cada trabalho",
        gal=["Mãos a medir e marcar uma peça numa bancada", "Parede com ferramentas manuais bem arrumadas numa oficina", "Martelo, luvas e tijolos num chão de madeira", "Ferramentas manuais dispostas numa mesa de madeira escura"],
        q_k="Orçamento grátis", q_h="Fale-nos do trabalho", q_p="Junte uma foto se puder – o orçamento fica mais rápido e mais preciso.",
        side_h="E depois?", side=["Respondemos no mesmo dia útil", "Recebe um preço fixo por escrito", "Escolhe uma janela de chegada de 2 horas"],
        f_job="Tipo de trabalho", jobs=["Pequenas reparações", "Montagem de móveis", "Instalar TV e prateleiras", "Pintura", "Azulejos e silicone", "Vedações e portões", "Outro"],
        f_pc="Código postal", f_photo="Foto do trabalho", f_photo_h="Opcional – JPG ou PNG do telemóvel.", f_desc="Descreva o trabalho", f_when="Quando?", whens=["O mais cedo possível", "Esta semana", "Sou flexível"],
        f_send="Pedir orçamento grátis", f_note="No site real, o pedido chega por e-mail ou WhatsApp.",
        vis_k="Contacto", vis_h="Horário &amp; zona de serviço", vis_p="Norte e centro de Bristol.",
        rows=[("Segunda – Sexta", "08:00 – 18:00"), ("Sábado", "09:00 – 14:00"), ("Domingo", None)],
        areas_l="Zonas abrangidas", map_alt="Mapa de Bishopston, Bristol, com o centro da zona de serviço", call="Ligar",
        faq=[("Os orçamentos são pagos?", "Não. O orçamento é grátis e o preço fica fixo antes de começarmos."),
             ("Têm seguro?", "No site real, aqui aparecem os dados do seguro da empresa."),
             ("Trazem os materiais?", "Trazemos fixações e silicone. Materiais maiores são orçamentados à parte, ou pode comprá-los."),
             ("Como pago?", "Por transferência ou cartão, depois do trabalho feito.")],
        tagline="Reparações e pequenos trabalhos em casa, em Bristol.", fh=["Seg–Sex 08:00–18:00", "Sáb 09:00–14:00", "Dom fechado"],
        phone="07XXX XXX XXX", email="hello@tidyjoist.example",
        title="Tidy Joist – Faz-tudo em Bristol", desc="Exemplo de site de uma página para um faz-tudo em Bristol, Reino Unido (negócio fictício).",
        what="Uma página longa com preços, processo em 3 passos, pedido de orçamento com foto, zona de serviço, horário com “aberto agora” e botão de orçamento fixo no telemóvel – em inglês, português e alemão.",
    ),
    "de": dict(
        nav=[("services", "Leistungen"), ("how", "So geht's"), ("quote", "Angebot"), ("contact", "Kontakt")], cta="Gratis-Angebot",
        kicker="Handwerker · Nord- und Zentral-Bristol", h1="Ihre To-do-Liste, <span>ordentlich erledigt.</span>",
        lede="Kleinreparaturen, Möbelmontage, Malerarbeiten und die Jobs, die sonst keiner macht. Foto schicken, am selben Tag einen Festpreis erhalten.",
        b1="Kostenloses Angebot", b2="Leistungen ansehen", facts=["Festpreis-Angebote", "Keine Anfahrtspauschale", "Mo–Sa"],
        alt="Bohrmaschine, Wasserwaage, Maßband und Schrauben auf einer Werkbank neben Bauplänen", badge=("Am selben Tag", "Festpreis-Angebot"),
        trust=["Festpreise", "Keine Anfahrtspauschale", "Sauber &amp; pünktlich", "Kostenlose Angebote"],
        svc_k="Leistungen", svc_h="Leistungen &amp; Ab-Preise", svc_p="Ehrliche Ab-Preise. Sie erhalten ein Festpreis-Angebot, bevor wir anfangen.", fr="ab",
        svc=[("Kleinreparaturen", "Klemmende Türen, tropfende Hähne, lose Griffe – die ganze Liste in einem Termin.", 45, "/ erste Stunde"),
             ("Möbelmontage", "Schränke, Betten, Schreibtische. Verpackung nehmen wir mit.", 40, ""),
             ("TV- &amp; Regalmontage", "Gerade, sicher, Kabel wo möglich versteckt.", 55, ""),
             ("Malerarbeiten", "Einzelne Räume, Decken, Holz und Türen.", 180, "/ Raum"),
             ("Fliesen &amp; Silikon", "Fugen erneuern, Wannen, Duschen und Spritzschutz neu abdichten.", 70, ""),
             ("Zäune &amp; Tore", "Elemente, Pfosten, Scharniere und Riegel.", 90, "")],
        note="Beispielpreise – fiktiver Betrieb.",
        how_k="So geht's", how_h="Drei Schritte, kein Warten den ganzen Tag", how_p="Preis und Ankunftszeitfenster kennen Sie immer im Voraus.",
        steps=[("Foto schicken", "Ein Foto der Arbeit und Ihre Postleitzahl."), ("Festpreis erhalten", "Schriftliches Angebot am selben Werktag. Keine Anfahrtspauschale."), ("Erledigt", "Wir kommen pünktlich, räumen auf und schicken die Rechnung.")],
        gal_k="Aktuelle Arbeiten", gal_h="Das richtige Werkzeug für jeden Job",
        gal=["Hände messen und markieren ein Werkstück auf der Werkbank", "Wand mit ordentlich sortiertem Handwerkzeug in einer Werkstatt", "Hammer, Handschuhe und Ziegel auf einem Holzboden", "Handwerkzeug auf einem dunklen Holztisch"],
        q_k="Kostenloses Angebot", q_h="Erzählen Sie uns von der Arbeit", q_p="Fügen Sie wenn möglich ein Foto hinzu – dann geht das Angebot schneller und wird genauer.",
        side_h="Wie geht es weiter?", side=["Antwort am selben Werktag", "Schriftlicher Festpreis", "Sie wählen ein 2-Stunden-Zeitfenster"],
        f_job="Art der Arbeit", jobs=["Kleinreparaturen", "Möbelmontage", "TV- &amp; Regalmontage", "Malerarbeiten", "Fliesen &amp; Silikon", "Zäune &amp; Tore", "Etwas anderes"],
        f_pc="Postleitzahl", f_photo="Foto der Arbeit", f_photo_h="Optional – JPG oder PNG vom Handy.", f_desc="Beschreiben Sie die Arbeit", f_when="Wann?", whens=["So bald wie möglich", "Diese Woche", "Flexibel"],
        f_send="Kostenloses Angebot anfragen", f_note="Auf der echten Website kommt die Anfrage per E-Mail oder WhatsApp an.",
        vis_k="Kontakt", vis_h="Arbeitszeiten &amp; Einsatzgebiet", vis_p="Wir arbeiten in Nord- und Zentral-Bristol.",
        rows=[("Montag – Freitag", "08:00 – 18:00"), ("Samstag", "09:00 – 14:00"), ("Sonntag", None)],
        areas_l="Einsatzgebiet", map_alt="Karte von Bishopston, Bristol, mit dem Zentrum des Einsatzgebiets", call="Anrufen",
        faq=[("Kosten Angebote etwas?", "Nein. Das Angebot ist kostenlos, und der Preis steht fest, bevor wir anfangen."),
             ("Sind Sie versichert?", "Auf der echten Website stehen hier die Versicherungsangaben des Betriebs."),
             ("Bringen Sie Material mit?", "Befestigungsmaterial und Silikon bringen wir mit. Größeres Material wird separat angeboten, oder Sie kaufen es selbst."),
             ("Wie bezahle ich?", "Per Überweisung oder Karte, nachdem die Arbeit erledigt ist.")],
        tagline="Reparaturen und Kleinarbeiten rund ums Haus in Bristol.", fh=["Mo–Fr 08:00–18:00", "Sa 09:00–14:00", "So geschlossen"],
        phone="07XXX XXX XXX", email="hello@tidyjoist.example",
        title="Tidy Joist – Handwerker in Bristol", desc="Beispiel-Website (One-Pager) für einen Handwerker in Bristol, UK (fiktiver Betrieb).",
        what="Eine lange Seite mit Preisen, 3-Schritte-Ablauf, Angebotsformular mit Foto-Upload, Einsatzgebiet, Öffnungszeiten mit „Jetzt geöffnet“ und fixiertem Angebots-Button auf dem Handy – auf Englisch, Portugiesisch und Deutsch.",
    ),
}


def handyman(site: str, lang: str = "en") -> str:
    slug = "handyman"
    t, L = HANDY_TXT[lang], L10N[lang]
    pre = ctx(slug, lang)
    cards = "".join(f'<div class="svc card rv"><h3>{n}</h3><p>{d}</p><span class="p"><small>{t["fr"]} </small>{money(p, "GBP", lang)}<small> {u}</small></span></div>' for n, d, p, u in t["svc"])
    st = "".join(f'<li class="rv"><h3>{h}</h3><p>{p}</p></li>' for h, p in t["steps"])
    r = t["rows"]
    rows = [(r[0][0], r[0][1], "1 2 3 4 5", False), (r[1][0], r[1][1], "6", False), (r[2][0], L["closed_d"], "0", False)]
    sched = {d: [[480, 1080]] for d in (1, 2, 3, 4, 5)} | {6: [[540, 840]]}
    areas = "".join(f"<li>{a}</li>" for a in ["Clifton", "Redland", "Cotham", "Bishopston", "Southville", "Bedminster", "Easton", "Henleaze"])
    qform = (f'<div class="f2">{select(t["f_job"], "job", [j.replace("&amp;", "&") for j in t["jobs"]])}{field(t["f_pc"], "postcode", "text", "postal-code")}</div>'
             + field(t["f_photo"], "foto", "file", req=False, extra=' accept="image/*"', hint=t["f_photo_h"])
             + field(t["f_desc"], "desc", "textarea", req=False) + chips(t["f_when"], "when", t["whens"]) + name_phone(lang, email=True))
    side = "".join(f"<li>{CHECK_SVG} {x}</li>" for x in t["side"])
    trust = "".join(f"<li>{CHECK_SVG} {x}</li>" for x in t["trust"])
    logo = '<a class="logo" href="#main"><i aria-hidden="true">T</i>Tidy Joist</a>'
    f = t["facts"]
    body = f"""
{header(slug, lang, logo, t["nav"], ("quote", t["cta"]))}
<main id="main">
<div class="top"><section class="wrap hero">
  <div class="anim">
    <p class="eyebrow">{t["kicker"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="lede">{t["lede"]}</p>
    <div class="row"><a class="btn" href="#quote">{CAM_SVG} {t["b1"]}</a><a class="btn o" href="#services">{t["b2"]}</a></div>
    <ul class="facts"><li>{CHECK_SVG} {f[0]}</li><li>{CHECK_SVG} {f[1]}</li><li>{CAL_SVG} {f[2]}</li></ul>
  </div>
  <div class="shot anim2">{hero_img(t["alt"], "(min-width:900px) 44vw, 100vw", pre, slug)}
    <p class="badge"><b>{t["badge"][0]}</b>{t["badge"][1]}</p></div>
</section></div>
<div class="trust"><ul class="wrap">{trust}</ul></div>
<section class="s wrap" id="services">{sh(t["svc_k"], t["svc_h"], t["svc_p"])}<div class="svcs">{cards}</div><p class="note">{t["note"]}</p></section>
<section class="s dark" id="how"><div class="wrap">{sh(t["how_k"], t["how_h"], t["how_p"])}<ol class="steps">{st}</ol></div></section>
<section class="s wrap" id="gallery" aria-labelledby="gal-h">{sh(t["gal_k"], t["gal_h"], "", "gal-h")}{gallery(t["gal"], pre)}</section>
<section class="s alt" id="quote"><div class="wrap">
  {sh(t["q_k"], t["q_h"], t["q_p"])}
  <div class="quote"><div class="card rv"><h3 style="font-size:1.7rem;text-transform:uppercase;margin-bottom:.8rem">{t["side_h"]}</h3><ul class="facts" style="flex-direction:column;margin:0;font-size:1rem;color:var(--ink)">{side}</ul>
      <p class="contact" style="margin:1.4rem 0 0"><b>{L["phone"]}</b>{t["phone"]} <small>{L["fict"]}</small></p></div>
    {form(lang, "fquote", qform, f"{CAM_SVG} {t['f_send']}", t["f_note"])}</div>
</div></section>
{reviews_section(lang, "reviews")}
<section class="s alt" id="contact"><div class="wrap">
  {sh(t["vis_k"], t["vis_h"], t["vis_p"])}
  <div class="visit">
    <div class="card rv"><h3 style="margin-bottom:.8rem">{L["hours"]}</h3>{hours_table(lang, rows, sched, "Europe/London")}
      <p class="contact" style="margin:1.2rem 0 0"><b>{L["phone"]}</b>{t["phone"]} <small>{L["fict"]}</small><br>{t["email"]}</p>
      <h3 style="margin-top:1.2rem;font-size:1.2rem">{t["areas_l"]}</h3><ul class="areas">{areas}</ul></div>
    <div>{map_block(lang, pre, t["map_alt"], "Bishopston%2C+Bristol")}</div>
  </div>
</div></section>
{faq_section(lang, t["faq"])}
</main>
{footer(lang, "Tidy Joist", t["tagline"], [(L["hours"], t["fh"]), (L["contact"], [t["phone"] + " " + L["fict"], t["email"]])])}
{mcta(lang, ("quote", t["cta"]), ("contact", f"{PHONE_SVG} {t['call']}"))}"""
    return doc(slug=slug, lang=lang, title=t["title"], desc=t["desc"], site=site, theme=HANDY_T, font="barlow", css=HANDY_CSS,
               body=body, pkg="Vitrine", what=t["what"], sizes="(min-width:900px) 44vw, 100vw")


# ---------------------------------------------------------------- overview pages (/demos/, /demos/en/, /demos/de/)
DEMO_LIST = [  # slug, name, package
    ("barbearia", "Barbearia Navalha d'Ouro", "Vitrine"),
    ("tasca", "Tasca do Pátio Azul", "Maison"),
    ("natal", "Tasca do Lume Calmo", "Vitrine"),
    ("sapateiro", "Sapataria Meia-Sola", "Vitrine"),
    ("cafe", "Linden & Oat", "Vitrine"),
    ("handyman", "Tidy Joist", "Vitrine"),
]
NICHE = {
    "barbearia": {"pt": "Barbearia · Lisboa", "en": "Barbershop · Lisbon", "de": "Barbershop · Lissabon"},
    "tasca": {"pt": "Tasca / restaurante · Lisboa", "en": "Tavern / restaurant · Lisbon", "de": "Tasca / Restaurant · Lissabon"},
    "natal": {"pt": "Campanha de Natal · Lisboa", "en": "Christmas campaign · Lisbon", "de": "Weihnachtskampagne · Lissabon"},
    "sapateiro": {"pt": "Sapateiro & chaves · Lisboa", "en": "Shoe repair & keys · Lisbon", "de": "Schuhmacher & Schlüssel · Lissabon"},
    "cafe": {"pt": "Café de bairro · Dublin", "en": "Neighbourhood café · Dublin", "de": "Café · Dublin"},
    "handyman": {"pt": "Faz-tudo / reparações · Bristol", "en": "Handyman / trades · Bristol", "de": "Handwerker · Bristol"},
}
FEAT = {
    "barbearia": {"pt": "Marcação online, serviços, galeria, horário com “aberto agora” e mapa.",
                  "en": "Online booking, services, gallery, live “open now” hours and a map.",
                  "de": "Online-Termin, Leistungen, Galerie, Öffnungszeiten mit „Jetzt geöffnet“ und Karte."},
    "tasca": {"pt": "Prato do dia, ementa completa, pedido de reserva, horário e mapa.",
              "en": "Dish of the day, full menu, table requests, opening hours and a map.",
              "de": "Tagesgericht, Speisekarte, Tischanfrage, Öffnungszeiten und Karte."},
    "natal": {"pt": "Página de campanha com contagem decrescente, menus de festa, vales de oferta e reservas.",
              "en": "Campaign page with countdown, festive menus, gift vouchers and bookings.",
              "de": "Kampagnenseite mit Countdown, Festmenüs, Gutscheinen und Reservierung."},
    "sapateiro": {"pt": "Tabela de arranjos, orçamento por foto em 3 passos, horário e mapa.",
                  "en": "Repair price list, quote by photo in 3 steps, opening hours and a map.",
                  "de": "Reparatur-Preisliste, Angebot per Foto in 3 Schritten, Öffnungszeiten und Karte."},
    "cafe": {"pt": "Quadro de ementa, bolo do dia, encomendas de bolos e catering, horário.",
             "en": "Menu board, today’s bake, cake and catering orders, opening hours.",
             "de": "Menütafel, Gebäck des Tages, Torten- und Catering-Bestellung, Öffnungszeiten."},
    "handyman": {"pt": "Serviços com preços base, orçamento por foto, zona de serviço e botão de chamada.",
                 "en": "Services with starting prices, quote by photo, service area and a call button.",
                 "de": "Leistungen mit Ab-Preisen, Angebot per Foto, Einsatzgebiet und Anruf-Button."},
}
OV = {
    "pt": dict(title="Demos de sites para pequenos negócios — Desire Agency",
               desc="Seis sites de exemplo para negócios fictícios em Lisboa, Dublin e Bristol – barbearia, tasca, campanha de Natal, sapateiro, café e faz-tudo. Cada um em português, inglês e alemão.",
               eyebrow="Demos · Desire Agency", h1="Sites que trazem clientes à porta.",
               lede="Seis exemplos para negócios de bairro, cada um com identidade própria – pensados primeiro para o telemóvel, com marcação, ementa, horário e mapa. Abra uma demo e experimente como se fosse cliente.",
               chips=["PT · EN · DE em todas as demos", "Rápidos e acessíveis", "Fotos reais com licença livre"],
               go="Abrir demo", langs="Idiomas", fict="Negócios fictícios – nomes, moradas e contactos são exemplos.",
               cta_h="Quer um site assim para o seu negócio?", cta_p="Recebe um orçamento escrito, sem compromisso. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento.",
               cta="Pedir orçamento", pk="Pacotes", nav="Idioma", home="../", web="../pt/websites/",
               note="Fotografias CC0 (StockSnap.io), mapas © OpenStreetMap, tipos de letra SIL OFL – <a href=\"{r}credits.txt\">créditos</a>.", og="pt_PT"),
    "en": dict(title="Demo websites for small businesses — Desire Agency",
               desc="Six example websites for fictional businesses in Lisbon, Dublin and Bristol – a barbershop, a tasca, a Christmas campaign, a shoe repairer, a café and a handyman. Each one in Portuguese, English and German.",
               eyebrow="Demos · Desire Agency", h1="Websites that bring customers through the door.",
               lede="Six examples for local businesses, each with its own identity – designed for the phone first, with booking, menus, opening hours and a map. Open a demo and try it the way a customer would.",
               chips=["PT · EN · DE on every demo", "Fast and accessible", "Real, free-licence photos"],
               go="Open demo", langs="Languages", fict="Fictional businesses – names, addresses and contacts are examples.",
               cta_h="Want a site like this for your business?", cta_p="Get a written quote with no obligation. Payment after you approve the site. Access and files are handed over once payment is received.",
               cta="Get a free quote", pk="Packages", nav="Language", home="../../", web="../../websites/",
               note="Photos CC0 (StockSnap.io), maps © OpenStreetMap, fonts under the SIL OFL – <a href=\"{r}credits.txt\">credits</a>.", og="en_GB"),
    "de": dict(title="Demo-Websites für kleine Betriebe — Desire Agency",
               desc="Sechs Beispiel-Websites für fiktive Betriebe in Lissabon, Dublin und Bristol – Barbershop, Tasca, Weihnachtskampagne, Schuhmacher, Café und Handwerker. Jede auf Portugiesisch, Englisch und Deutsch.",
               eyebrow="Demos · Desire Agency", h1="Websites, die Kundschaft in den Laden bringen.",
               lede="Sechs Beispiele für Betriebe aus der Nachbarschaft, jedes mit eigener Identität – zuerst fürs Handy gestaltet, mit Terminbuchung, Speisekarte, Öffnungszeiten und Karte. Öffne eine Demo und probiere sie aus wie deine Kundschaft.",
               chips=["PT · EN · DE in jeder Demo", "Schnell und barrierearm", "Echte Fotos mit freier Lizenz"],
               go="Demo öffnen", langs="Sprachen", fict="Fiktive Betriebe – Namen, Adressen und Kontakte sind Beispiele.",
               cta_h="Du willst so eine Website für deinen Betrieb?", cta_p="Du bekommst ein schriftliches Angebot, unverbindlich. Bezahlt wird erst, wenn die Website fertig ist.",
               cta="Kostenloses Angebot anfragen", pk="Pakete", nav="Sprache", home="../../de/", web="../../de/websites/",
               note="Fotos CC0 (StockSnap.io), Karten © OpenStreetMap, Schriften unter der SIL OFL – <a href=\"{r}credits.txt\">Nachweise</a>.", og="de_DE"),
}
OV_URL = {"pt": "", "en": "en/", "de": "de/"}

OV_CSS = """
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#07070d;color:#f3f2f8;font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
img{display:block;max-width:100%;height:auto}h1,h2,h3{text-wrap:balance;margin:0}p{text-wrap:pretty}
a{color:#ffa3f1}:focus-visible{outline:3px solid #3fe6f2;outline-offset:3px}
.w{max-width:1180px;margin:0 auto;padding:0 clamp(1.1rem,4vw,2rem)}
.top{position:sticky;top:0;z-index:5;background:rgba(7,7,13,.82);backdrop-filter:blur(10px);border-bottom:1px solid rgba(255,255,255,.08)}
.top .w{display:flex;justify-content:space-between;align-items:center;gap:1rem;min-height:64px}
.brand{font-weight:800;letter-spacing:.16em;text-transform:uppercase;font-size:.9rem;background:linear-gradient(90deg,#ff5ee6,#b45cff,#3fe6f2);-webkit-background-clip:text;background-clip:text;color:transparent;text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
.lsw{display:inline-flex;border:1px solid rgba(255,255,255,.2);border-radius:999px;overflow:hidden;font-weight:700;font-size:.82rem}
.lsw a,.lsw span{min-height:40px;min-width:44px;display:inline-flex;align-items:center;justify-content:center;color:#f3f2f8;text-decoration:none}
.lsw span{background:#f3f2f8;color:#0b0b14}
.hero{padding:clamp(3rem,8vw,6rem) 0 2.5rem;background:radial-gradient(60rem 30rem at 85% -10%,rgba(180,92,255,.28),transparent 60%),radial-gradient(40rem 24rem at -10% 10%,rgba(63,230,242,.14),transparent 60%)}
.eb{font-size:.78rem;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#7ff0f7}
h1{font-size:clamp(2.3rem,6vw,4.2rem);line-height:1.04;letter-spacing:-.02em;margin:.7rem 0 1rem;max-width:16ch}
.lede{color:#c9c5dd;font-size:clamp(1.05rem,1.6vw,1.2rem);max-width:60ch;margin:0}
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin:1.6rem 0 0;padding:0;list-style:none}
.chips li{border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:.35rem .85rem;font-size:.88rem;color:#e6e3f2;background:rgba(255,255,255,.04)}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:1.4rem;padding:1rem 0 3rem}
.d{position:relative;display:flex;flex-direction:column;border:1px solid rgba(255,255,255,.1);border-radius:20px;overflow:hidden;background:#10101c;transition:transform .25s,border-color .25s,box-shadow .25s}
.d:hover,.d:focus-within{transform:translateY(-4px);border-color:rgba(255,94,230,.7);box-shadow:0 18px 50px -20px rgba(255,94,230,.45)}
.d img{width:100%;aspect-ratio:8/5;object-fit:cover;background:#1a1a28}
.t{padding:1.1rem 1.25rem 1.3rem;display:flex;flex-direction:column;gap:.45rem;flex:1}
.k{font-size:.76rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#7ff0f7}
.t h2{font-size:1.35rem;line-height:1.2}
.t h2 a{color:inherit;text-decoration:none}.t h2 a::after{content:"";position:absolute;inset:0}
.t p{margin:0;color:#c9c5dd;font-size:.95rem}
.ft{margin-top:auto;padding-top:.6rem;display:flex;justify-content:space-between;align-items:center;gap:.6rem;flex-wrap:wrap}
.go{color:#ffa3f1;font-weight:700}
.ll{position:relative;z-index:1;display:inline-flex;gap:.25rem;font-size:.8rem;font-weight:700}
.ll a{min-width:40px;min-height:40px;display:inline-flex;align-items:center;justify-content:center;border:1px solid rgba(255,255,255,.18);border-radius:10px;color:#f3f2f8;text-decoration:none}
.ll a:hover{border-color:#3fe6f2}
.fict{color:#a9a4c2;font-size:.9rem;margin:0 0 1rem}
.cta{margin:0 0 3rem;padding:clamp(1.6rem,4vw,2.6rem);border-radius:24px;background:linear-gradient(120deg,rgba(255,94,230,.16),rgba(180,92,255,.14),rgba(63,230,242,.12));border:1px solid rgba(255,255,255,.12);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:1.2rem}
.cta h2{font-size:clamp(1.4rem,3vw,2rem)}.cta p{margin:.4rem 0 0;color:#d6d2e6;max-width:52ch}
.btn{display:inline-flex;align-items:center;min-height:50px;padding:0 1.5rem;border-radius:999px;background:linear-gradient(90deg,#ff5ee6,#b45cff,#3fe6f2);color:#14041a;font-weight:800;text-decoration:none}
.pk{color:#c9c5dd;font-size:.92rem;margin:.6rem 0 0}
footer{border-top:1px solid rgba(255,255,255,.08);padding:1.6rem 0 2.4rem;color:#a9a4c2;font-size:.88rem}
@supports (animation-timeline:view()){@media (prefers-reduced-motion:no-preference){
.d{animation:rise linear both;animation-timeline:view();animation-range:entry 0% entry 40%}
@keyframes rise{from{translate:0 28px;scale:.97}to{translate:0 0;scale:1}}}}
@media (prefers-reduced-motion:reduce){.d{transition:none}}
"""


def overview(lang: str, site: str) -> str:
    t = OV[lang]
    r = "" if lang == "pt" else "../"
    url = f"{site}/demos/{OV_URL[lang]}"
    sw = "".join(f'<span aria-current="true">{l.upper()}</span>' if l == lang else
                 f'<a href="{r}{OV_URL[l]}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}">{l.upper()}</a>' for l in LANGS)
    alts = "".join(f'\n  <link rel="alternate" hreflang="{HTML_LANG[l]}" href="{site}/demos/{OV_URL[l]}">' for l in LANGS)
    cards = ""
    for i, (slug, name, pkg) in enumerate(DEMO_LIST):
        main = f"{r}{rel(slug, lang)}"
        ll = "".join(f'<a href="{r}{rel(slug, l)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}" aria-label="{_e(name)} – {l.upper()}">{l.upper()}</a>' for l in LANGS)
        cards += f"""
    <article class="d">
      <img src="{r}assets/shots/{slug}.svg" width="1120" height="700" alt="" loading="{'eager' if i < 2 else 'lazy'}" decoding="async"{' fetchpriority="high"' if i == 0 else ''}>
      <div class="t"><span class="k">{NICHE[slug][lang]}</span><h2><a href="{main}">{_e(name)}</a></h2><p>{FEAT[slug][lang]}</p>
        <div class="ft"><span class="go" aria-hidden="true">{t["go"]} →</span><span class="ll" role="group" aria-label="{t["langs"]}">{ll}</span></div></div>
    </article>"""
    pk = " · ".join(f"{p} {PKG[p][1][lang]}" for p in ("Vitrine", "Atelier", "Maison"))
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="index, follow">
  <title>{_e(t["title"])}</title>
  <meta name="description" content="{_e(t["desc"])}">
  <link rel="canonical" href="{url}">{alts}
  <link rel="alternate" hreflang="x-default" href="{site}/demos/en/">
  <meta property="og:title" content="{_e(t["title"])}">
  <meta property="og:description" content="{_e(t["desc"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{t["og"]}">
  <meta property="og:image" content="{site}/demos/assets/shots/barbearia.svg">
  <meta name="theme-color" content="#07070d">
  <link rel="icon" href="{r}../favicon.svg" type="image/svg+xml">
  <link rel="preload" as="image" href="{r}assets/shots/barbearia.svg">
  <style>{OV_CSS}</style>
</head>
<body>
<header class="top"><div class="w"><a class="brand" href="{t["home"]}">Desire Agency</a><nav class="lsw" aria-label="{t["nav"]}">{sw}</nav></div></header>
<main>
  <section class="hero"><div class="w">
    <p class="eb">{t["eyebrow"]}</p>
    <h1>{_e(t["h1"])}</h1>
    <p class="lede">{t["lede"]}</p>
    <ul class="chips">{"".join(f"<li>{c}</li>" for c in t["chips"])}</ul>
  </div></section>
  <div class="w">
    <p class="fict">{t["fict"]}</p>
    <div class="g">{cards}
    </div>
    <section class="cta" aria-labelledby="cta-h"><div><h2 id="cta-h">{_e(t["cta_h"])}</h2><p>{t["cta_p"]}</p>
      <p class="pk">{t["pk"]}: {pk}. {VAT[lang]}</p></div>
      <a class="btn" href="{r}../{t["web"].replace("../", "")}#contacto">{_e(t["cta"])} →</a></section>
  </div>
</main>
<footer><div class="w">{t["note"].format(r=r)}</div></footer>
</body>
</html>
"""


def index(site: str) -> str:
    return overview("pt", site)


def pages(site: str) -> dict:
    out = {"demos/index.html": overview("pt", site)}
    builders = {"barbearia": barbearia, "tasca": tasca, "natal": natal, "sapateiro": sapateiro, "cafe": cafe, "handyman": handyman}
    for slug, fn in builders.items():
        for l in LANGS:
            out[f"demos/{rel(slug, l)}index.html"] = fn(site, l)
    return out
