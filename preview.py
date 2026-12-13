"""Personalised concept pages for individual leads (noindex). Imported by build.py.

Each page is a one-page homepage CONCEPT proposed by Desire Agency for a local business that has no
website of its own. Quality bar (owner, 10.12.2026; checklist: website_service/previews_qc/qualitaetscheck.md):
- Content = only what is public and verifiable (directory listing, Google profile, the business's own
  social posts): name, address, hours, phones, e-mail, services/menu. Nothing invented.
- Rule (Jojo, 10.12.2026): if public sources conflict on a field, leave that field out. Optional lead
  fields ("hours", "email") are simply omitted -> no empty section, no "a confirmar" wording; the
  contact/CTA layout adapts (hours facts item -> direct call action, hours table -> contact panel).
- No reviews, ratings, prices, testimonials or numbers. No photos of the business (no rights).
- Imagery: at most one free-licence photo (Pexels/Unsplash, hotlinked, sized, WebP) marked as
  illustrative and credited, or none (typographic hero on the theme gradient).
- Display font: Fraunces 600 (SIL OFL 1.1, preview/assets/LICENSE-Fraunces.txt), Latin subset,
  inlined as woff2 from preview/assets/fraunces-600.woff2.b64. Body: system sans. No other requests.
- Pages live at /preview/<slug>/index.html, carry noindex,nofollow and are NOT listed in the sitemap,
  llms.txt, robots.txt or any navigation/overview.
Languages: lead field "lang" = "pt" (pt-PT, default) | "en".
"""
from __future__ import annotations
from html import escape as _e
from pathlib import Path
import json

LOGO = "../assets/desire-neon-512.svg"  # /workspace/website/logo/neon-original/desire-neon-512.png (unchanged copy)
CREDIT_URL = {"pt": "https://desire-agency.com/pt/websites/", "en": "https://desire-agency.com/websites/"}
_FONT_B64 = Path(__file__).with_name("preview") / "assets" / "fraunces-600.woff2.b64"


def _font_face() -> str:
    try:
        b64 = _FONT_B64.read_text().strip()
    except OSError:
        return ""
    return ('@font-face{font-family:"Fraunces";font-style:normal;font-weight:600;font-display:swap;'
            f'src:url(data:font/woff2;base64,{b64}) format("woff2")}}')


ICONS = {
    "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.1 8.1 20 20M8.1 15.9 20 4"/>',
    "cup": '<path d="M4 8h13v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V8z"/><path d="M17 10h2a2.5 2.5 0 0 1 0 5h-2"/><path d="M8 3v2M12 3v2"/>',
    "fork": '<path d="M7 3v8a2 2 0 0 0 2 2v8M5 3v6M9 3v6"/><path d="M17 21V3c-2.5 1.5-3.5 5-3.5 8h3.5"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s7-6.2 7-11a7 7 0 0 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "card": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18"/>',
    "check": '<path d="m5 12 5 5 9-10"/>',
    "bag": '<path d="M6 8h12l1 12H5L6 8z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
    "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5 13a10 10 0 0 1 14 0M8.5 16.5a5 5 0 0 1 7 0"/><circle cx="12" cy="20" r=".8"/>',
    "snow": '<path d="M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9"/>',
    "access": '<circle cx="12" cy="4.5" r="1.8"/><path d="M12 8v6h5l2 6M12 11H8M9 14a5 5 0 1 0 6 6"/>',
    "parking": '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M9.5 17V8h3.2a2.7 2.7 0 0 1 0 5.4H9.5"/>',
    "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3z"/>',
    "chat": '<path d="M4 20l1.4-4A8 8 0 1 1 8.5 19z"/><path d="M9 10.5h6M9 13.5h4"/>',
    "flower": '<circle cx="12" cy="9" r="2.2"/><path d="M12 6.8c0-2.4 1-3.8 2.2-3.8S16 4.6 14.6 7M12 6.8C12 4.4 11 3 9.8 3S8 4.6 9.4 7M14.2 9c2.4 0 3.8 1 3.8 2.2S16.4 13 14 11.6M9.8 9C7.4 9 6 10 6 11.2S7.6 13 10 11.6M12 11.2V21M12 17c-2-2.5-4.5-2.5-5.5-2 1 2 3.5 2.7 5.5 2zm0 0c2-2.5 4.5-2.5 5.5-2-1 2-3.5 2.7-5.5 2z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def ico(name: str, size: int = 22) -> str:
    return (f'<svg class="ico" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


CSS = """
:root{--bg:#fbf8f3;--surface:#fff;--ink:#17130f;--ink2:#2c2721;--muted:#62584d;--line:#e8e0d4;--radius:14px;
--sans:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
--display:"Fraunces","Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:110px}
body{margin:0;font-family:var(--sans);color:var(--ink);background:var(--bg);line-height:1.6;font-size:17px}
a{color:var(--accent-d);text-underline-offset:3px}
.wrap{width:min(1120px,calc(100% - 2.5rem));margin:0 auto}
.banner{position:sticky;top:0;z-index:30;background:#fff3c4;color:#4a3a00;border-bottom:2px solid #e0b100;font-size:.88rem;font-weight:600;line-height:1.35}
.banner .wrap{display:flex;gap:.6rem;align-items:center;padding:.45rem 0}
.banner b{background:#4a3a00;color:#fff3c4;border-radius:6px;padding:.05rem .45rem;font-size:.74rem;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
.top{position:sticky;top:34px;z-index:25;background:rgba(251,248,243,.94);backdrop-filter:saturate(1.4) blur(8px);-webkit-backdrop-filter:saturate(1.4) blur(8px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:1.4rem;min-height:60px}
.brand{font-family:var(--display);font-weight:600;font-size:1.3rem;letter-spacing:-.01em;color:var(--ink);text-decoration:none;margin-right:auto;line-height:1.1}
.top nav{display:flex;gap:1.3rem}.top nav a{color:var(--ink2);text-decoration:none;font-size:.95rem;font-weight:550}.top nav a:hover{color:var(--accent-d)}
.btn{display:inline-flex;gap:.55rem;align-items:center;justify-content:center;min-height:48px;padding:.7rem 1.25rem;border-radius:999px;font-weight:650;font-size:1rem;text-decoration:none;border:1.5px solid transparent;line-height:1.2}
.btn-p{background:var(--accent);color:var(--accent-ink)}.btn-p:hover{filter:brightness(1.07)}
.btn-g{background:rgba(255,255,255,.1);color:#fff;border-color:rgba(255,255,255,.55)}.btn-g:hover{background:rgba(255,255,255,.2)}
.btn-o{background:transparent;color:var(--ink);border-color:var(--ink)}.btn-o:hover{background:var(--ink);color:#fff}
.top .btn{min-height:42px;padding:.5rem 1rem;font-size:.92rem}
.hero{position:relative;min-height:min(78vh,720px);display:flex;align-items:flex-end;color:#fff;background:var(--hero-art);overflow:hidden;isolation:isolate}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--focus,50% 50%);z-index:-2}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(10,8,6,.25) 0%,rgba(10,8,6,.35) 40%,rgba(10,8,6,.82) 100%)}
.hero.nophoto::after{background:none}
.hero .wrap{padding:6rem 0 3.4rem}
.kicker{display:inline-block;font-size:.8rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--kicker)}
h1,h2,h3{font-family:var(--display);font-weight:600;letter-spacing:-.015em}
h1{font-size:clamp(2.7rem,8vw,5.6rem);line-height:.98;margin:.6rem 0 1rem;max-width:14ch}
.lead{font-size:clamp(1.08rem,2vw,1.3rem);max-width:36rem;margin:0 0 1.8rem;color:rgba(255,255,255,.92)}
.btns{display:flex;flex-wrap:wrap;gap:.7rem}
.credit{position:absolute;right:.8rem;bottom:.6rem;font-size:.72rem;color:rgba(255,255,255,.85);background:rgba(0,0,0,.35);padding:.15rem .5rem;border-radius:6px}
.facts{background:var(--surface);border-bottom:1px solid var(--line)}
.facts .wrap{display:grid;grid-template-columns:repeat(3,1fr)}
.fact{display:flex;gap:.8rem;align-items:flex-start;padding:1.3rem 1.2rem 1.3rem 0}
.fact+.fact{border-left:1px solid var(--line);padding-left:1.4rem}
.fact .ico{color:var(--accent-d);flex:none;margin-top:.15rem}
.fact small{display:block;font-size:.76rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.fact span,.fact a{font-weight:600;color:var(--ink)}.fact a{text-decoration:none}.fact a:hover{text-decoration:underline}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:.4rem;background:#9aa0a6;vertical-align:middle}.open .dot{background:#1f9d63;box-shadow:0 0 0 4px rgba(31,157,99,.18)}.closed .dot{background:#c2410c}
section{padding:5rem 0 0}
.eyebrow{font-size:.78rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--accent-d);margin:0 0 .6rem}
h2{font-size:clamp(2rem,4.2vw,3rem);line-height:1.05;margin:0 0 1.2rem}
.about{display:grid;grid-template-columns:.9fr 1.1fr;gap:3rem;align-items:start}
.about p{margin:0 0 1rem;font-size:1.1rem;color:var(--ink2)}
.quote{font-family:var(--display);font-size:clamp(1.35rem,2.6vw,1.75rem);line-height:1.3;color:var(--ink);border-left:3px solid var(--accent);padding-left:1.2rem;margin:0}
.menu{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:0 3rem;border-top:1px solid var(--ink)}
.item{display:grid;grid-template-columns:auto 1fr;gap:.2rem 1rem;padding:1.35rem 0;border-bottom:1px solid var(--line)}
.item .ico{grid-row:span 2;color:var(--accent-d);margin-top:.3rem}
.item h3{font-size:1.35rem;margin:0;line-height:1.2}
.item p{margin:0;color:var(--muted);font-size:1rem}
.tags{display:flex;flex-wrap:wrap;gap:.5rem;margin:1.6rem 0 0;padding:0;list-style:none}
.tags li{display:inline-flex;gap:.45rem;align-items:center;background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:.4rem .85rem;font-size:.93rem;color:var(--ink2)}
.tags .ico{color:var(--accent-d)}
.visit{display:grid;grid-template-columns:1fr 1fr;gap:2.5rem;align-items:start}
table.hours{width:100%;border-collapse:collapse}
.hours th,.hours td{text-align:left;padding:.7rem 0;border-bottom:1px solid var(--line);font-size:1rem}
.hours th{font-weight:600}.hours td{text-align:right;font-variant-numeric:tabular-nums;color:var(--ink2)}
.hours tr.today th,.hours tr.today td{color:var(--accent-d);font-weight:700}
.facts.n2 .wrap{grid-template-columns:repeat(2,1fr)}
.facts.n1 .wrap{grid-template-columns:1fr}
.fact .btn{min-height:44px;padding:.5rem 1.1rem;font-size:.95rem;justify-self:start}
.fact .acts{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:.15rem}
.visit.nohours{grid-template-columns:1.05fr .95fr;gap:3rem;align-items:center}
.vcta .lead2{font-size:1.12rem;color:var(--ink2);max-width:32rem;margin:-.2rem 0 1.6rem}
.visit.nohours .panel{padding:2rem}
.visit.nohours .panel .btn{width:100%}
.main-end{padding-bottom:5rem}
@media(max-width:640px){.main-end{padding-bottom:3.6rem}}
.note{font-size:.88rem;color:var(--muted);margin:.8rem 0 0}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:1.6rem}
.panel dl{margin:0 0 1.4rem;display:grid;gap:1rem}.panel dt{font-size:.76rem;text-transform:uppercase;letter-spacing:.1em;color:var(--muted);font-weight:700}.panel dd{margin:.15rem 0 0;font-size:1.05rem}
.panel .btns .btn-o{min-height:46px}
.cta{margin-top:5rem;background:var(--hero-art);color:#fff;text-align:center;padding:4.2rem 0}
.cta h2{margin:0 auto .7rem;max-width:22ch}.cta p{margin:0 auto 1.6rem;max-width:36rem;color:rgba(255,255,255,.88)}
.cta .btns{justify-content:center}
footer{background:#0b0b10;color:#c9c5d6;padding:2.4rem 0 2.8rem;font-size:.9rem}
footer a{color:#ffb4f2}
footer .wrap{display:grid;grid-template-columns:auto 1fr;gap:1.2rem;align-items:start}
footer img{width:56px;height:56px;border-radius:12px;display:block}
footer p{margin:.25rem 0}
.bar{display:none}
@media(max-width:860px){.top nav{display:none}.about,.visit,.visit.nohours{grid-template-columns:1fr;gap:1.6rem}.facts .wrap,.facts.n2 .wrap{grid-template-columns:1fr}.fact,.fact+.fact{border-left:0;padding:1rem 0}.fact+.fact{border-top:1px solid var(--line)}}
@media(max-width:640px){body{font-size:16px;padding-bottom:76px}.banner .wrap{gap:.45rem;align-items:flex-start}.top{top:52px}.top .btn{display:none}
.hero{min-height:560px}.hero .wrap{padding:5rem 0 2.6rem}section{padding-top:3.6rem}.cta{margin-top:3.6rem;padding:3.2rem 0}
.bar{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:.5rem;position:fixed;left:0;right:0;bottom:0;z-index:40;padding:.6rem .75rem calc(.6rem + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);border-top:1px solid var(--line);box-shadow:0 -6px 20px rgba(0,0,0,.08)}
.bar .btn{min-height:50px;padding:.6rem .5rem;font-size:.95rem}.bar .btn-o{border-color:var(--line)}}
"""

JS = """
(function(){
var H=window.__HOURS__,L=window.__L__;if(!H)return;
var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Lisbon',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),g={};
p.forEach(function(x){g[x.type]=x.value});
var d=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(g.weekday),m=(+g.hour%24)*60+(+g.minute),o=false;
(H[d]||[]).forEach(function(r){var a=r[0].split(':'),b=r[1].split(':'),s=a[0]*60+ +a[1],e=b[0]*60+ +b[1];if(e<=s)e+=1440;if(m>=s&&m<e)o=true});
var rows=document.querySelectorAll('table.hours tr');if(rows[d])rows[d].className='today';
var c=document.getElementById('openchip');if(c&&L){c.className=o?'open':'closed';c.innerHTML='<i class="dot"></i>'+(o?L[0]:L[1]);}
})();
"""

# All visible UI strings per lead language. Banner/badge/footer wording is fixed (Jojo/Marketing 10.12.).
TEXTS = {
    "pt": {
        "html_lang": "pt-PT",
        "badge": "Conceito",
        "banner": "Conceito – esboço para {name}, não é um site oficial",
        "title": "Conceito – {name} (esboço de Desire Agency)",
        "description": "Conceito de homepage para {name}, esboço de Desire Agency. Não é um site oficial.",
        "footer": '<strong>Conceito</strong> – esboço de <a href="{credit}">Desire Agency</a>, Lisboa, para {name}. Não é um site oficial.',
        "source": "Informação recolhida de fontes públicas: {sources}, consultadas a {checked}. Sem avaliações, preços ou números inventados.",
        "unlisted": "Esta página não está listada em nenhum índice e não deve ser partilhada publicamente.",
        "checked": "10 de dezembro de 2026",
        "days": ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"],
        "closed": "Fechado", "today": "Hoje", "open_now": "Aberto agora", "closed_now": "Fechado agora",
        "hours": "Horário", "hours_h": "Horário e morada", "address": "Morada", "phone": "Telefone", "email": "E-mail",
        "call": "Ligar", "map": "Como chegar", "map_open": "Abrir no Google Maps", "whatsapp": "WhatsApp",
        "nav_about": "Sobre", "nav_visit": "Horário", "nav_place": "Morada", "nav_contact": "Contacto",
        "hours_note": "Horário publicado pelo próprio negócio.",
        "photo": "Foto ilustrativa", "photo_credit": "Fotografia ilustrativa (não é do local): {author} / {site}, licença livre.",
        "no_form": "Esta página não tem formulário nem recolhe dados.", "logo_alt": "Logótipo Desire Agency",
    },
    "en": {
        "html_lang": "en",
        "badge": "Concept",
        "banner": "Concept sketch, not an official site",
        "title": "Concept sketch – {name} (by Desire Agency)",
        "description": "Concept sketch of a homepage for {name}, by Desire Agency. Not an official site.",
        "footer": '<strong>Concept sketch</strong> by <a href="{credit}">Desire Agency</a>, Lisbon, for {name}. Not an official site.',
        "source": "Information taken from public sources: {sources}, checked on {checked}. No invented reviews, prices or numbers.",
        "unlisted": "This page is not listed in any index and should not be shared publicly.",
        "checked": "10 December 2026",
        "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "closed": "Closed", "today": "Today", "open_now": "Open now", "closed_now": "Closed now",
        "hours": "Opening hours", "hours_h": "Hours and address", "address": "Address", "phone": "Phone", "email": "Email",
        "call": "Call", "map": "Directions", "map_open": "Open in Google Maps", "whatsapp": "WhatsApp",
        "nav_about": "About", "nav_visit": "Hours", "nav_place": "Location", "nav_contact": "Contact",
        "hours_note": "Hours as published by the business.",
        "photo": "Illustrative photo", "photo_credit": "Illustrative photo (not of the venue): {author} / {site}, free licence.",
        "no_form": "This page has no form and collects no data.", "logo_alt": "Desire Agency logo",
    },
}


def _tel(n: str) -> str:
    return "+351" + "".join(c for c in n if c.isdigit())


def _wa(n: str) -> str:
    return "https://wa.me/351" + "".join(c for c in n if c.isdigit())


def _hours_rows(hours: list, t: dict) -> str:
    out = []
    for i, h in enumerate(hours):
        txt = t["closed"] if not h else " · ".join(f"{a}–{b}" for a, b in h)
        out.append(f'<tr><th scope="row">{t["days"][i]}</th><td>{_e(txt)}</td></tr>')
    return "\n".join(out)


def _hours_js(hours: list) -> str:
    return "[" + ",".join("[" + ",".join(f'["{a}","{b}"]' for a, b in (h or [])) + "]" for h in hours) + "]"


def _img(photo: dict, alt: str) -> str:
    """Hotlinked, sized WebP from images.pexels.com or images.unsplash.com (base URL without query)."""
    base = photo["src"]
    if "pexels.com" in base:
        q = lambda w: f"{base}?auto=compress&cs=tinysrgb&fm=webp&w={w}"
    else:  # Unsplash
        q = lambda w: f"{base}?auto=format&fit=crop&q=70&w={w}"
    srcset = ", ".join(f"{q(w)} {w}w" for w in (640, 960, 1440, 1920))
    return (f'<img src="{q(960)}" srcset="{srcset}" sizes="100vw" alt="{_e(alt, quote=True)}" '
            f'width="1920" height="1280" fetchpriority="high" decoding="async" crossorigin="anonymous">')


def render(b: dict, site: str) -> str:
    name = b["name"]
    url = f"{site}/preview/{b['slug']}/"
    lang = "en" if b.get("lang") == "en" else "pt"  # lead language; default PT
    t = TEXTS[lang]
    banner = t["banner"].format(name=name)
    maps = "https://www.google.com/maps/search/?api=1&query=" + _e((name + ", " + b["maps_q"]).replace(" ", "+"), quote=True)
    phones = b["phones"]
    wa = b.get("whatsapp")  # only a publicly listed mobile number
    photo = b.get("photo")
    hours = b.get("hours")            # None/absent = hours omitted (sources conflict or not verified)
    has_hours = bool(hours)
    live = has_hours and b.get("hours_live", True)
    hours_note = b.get("hours_note") or t["hours_note"]
    theme = b["theme"]
    style_vars = ";".join(f"--{k}:{v}" for k, v in theme.items())
    if photo and photo.get("focus"):
        style_vars += f";--focus:{photo['focus']}"

    primary = (f'<a class="btn btn-p" href="tel:{_tel(phones[0])}">{ico("phone", 18)} '
               f'{_e(b.get("cta_label") or t["call"])}</a>')
    if wa:
        secondary = f'<a class="btn btn-g" href="{_wa(wa)}" rel="noopener">{ico("chat", 18)} {t["whatsapp"]}</a>'
        secondary_light = f'<a class="btn btn-o" href="{_wa(wa)}" rel="noopener">{ico("chat", 18)} {t["whatsapp"]}</a>'
    else:
        secondary = f'<a class="btn btn-g" href="{maps}" rel="noopener">{ico("pin", 18)} {t["map"]}</a>'
        secondary_light = f'<a class="btn btn-o" href="{maps}" rel="noopener">{ico("pin", 18)} {t["map"]}</a>'

    items = "".join(f'<div class="item">{ico(i)}<h3>{_e(h)}</h3><p>{_e(p)}</p></div>' for i, h, p in b["menu"])
    tags = "".join(f'<li>{ico(i, 18)}<span>{_e(x)}</span></li>' for i, x in b.get("features", []))
    paras = "".join(f"<p>{_e(p)}</p>" for p in b["about"])
    quote = f'<p class="quote">{_e(b["quote"])}</p>' if b.get("quote") else ""
    phone_links = "<br>".join(f'<a href="tel:{_tel(p)}">{_e(p)}</a>' for p in phones)
    # very long addresses (> 36 chars) get a line-break opportunity after "@" so they never widen the mobile layout
    email_txt = _e(b["email"]).replace("@", "@<wbr>") if len(b.get("email") or "") > 36 else _e(b.get("email") or "")
    email = f'<div><dt>{t["email"]}</dt><dd><a href="mailto:{_e(b["email"])}">{email_txt}</a></dd></div>' if b.get("email") else ""
    chip = f'<span id="openchip">{_e(t["hours"])}</span>'
    if has_hours:
        facts_first = f'<div class="fact">{ico("clock")}<div><small>{t["hours"]}</small>{chip}</div></div>'
    facts = []
    if has_hours:
        facts.append(f'<div class="fact">{ico("clock")}<div><small>{t["hours"]}</small>{chip}</div></div>')
    facts.append(f'<div class="fact">{ico("pin")}<div><small>{t["address"]}</small><a href="{maps}" rel="noopener">{_e(b["address_short"])}</a></div></div>')
    facts.append(f'<div class="fact">{ico("phone")}<div><small>{t["phone"]}</small><a href="tel:{_tel(phones[0])}">{_e(phones[0])}</a></div></div>')
    if not has_hours:  # hours omitted -> e-mail (or WhatsApp) takes the strip position; call = sticky bar/header
        if b.get("email"):
            facts.append(f'<div class="fact">{ico("mail")}<div><small>{t["email"]}</small><a href="mailto:{_e(b["email"])}">{email_txt}</a></div></div>')
        elif wa:
            facts.append(f'<div class="fact">{ico("chat")}<div><small>{t["whatsapp"]}</small><a href="{_wa(wa)}" rel="noopener">{_e(wa)}</a></div></div>')
    facts_html = "\n".join(facts)
    facts_cls = f"facts n{len(facts)}"
    nav_visit = (f'<a href="#visita">{t["nav_visit"]}</a>' if has_hours else f'<a href="#contacto">{t["nav_place"]}</a>')
    final_cta = f"""<div class="cta"><div class="wrap">
<h2>{_e(b['cta_h'])}</h2><p>{_e(b['cta_p'])}</p>
<div class="btns">{primary}{secondary}</div>
</div></div>"""
    if has_hours:
        visit_left = (f'<div><p class="eyebrow">{t["hours"]}</p><h2>{t["hours_h"]}</h2>\n<table class="hours"><tbody>\n'
                      f'{_hours_rows(hours, t)}\n</tbody></table>\n<p class="note">{_e(hours_note)}</p></div>')
        contact_btns = f'<div class="btns"><a class="btn btn-o" href="{maps}" rel="noopener">{ico("pin", 18)} {t["map_open"]}</a></div>'
        visit_cls = "visit"
    else:
        visit_left = (f'<div class="vcta"><p class="eyebrow">{_e(b.get("contact_eyebrow") or t["nav_contact"])}</p>'
                      f'<h2>{_e(b.get("contact_h") or b["cta_h"])}</h2><p class="lead2">{_e(b.get("contact_p") or b["cta_p"])}</p>'
                      f'<div class="btns">{primary}{secondary_light}</div></div>')
        contact_btns = f'<div class="btns"><a class="btn btn-o" href="{maps}" rel="noopener">{ico("pin", 18)} {t["map_open"]}</a></div>'
        visit_cls = "visit nohours"
        final_cta = ""  # the contact section already carries the CTA; no duplicate band
    main_cls = "" if final_cta else ' class="main-end"'
    live_js = f"window.__L__={json.dumps([t['open_now'], t['closed_now']], ensure_ascii=False)};" if live else "window.__L__=null;"
    hours_script = f"<script>window.__HOURS__={_hours_js(hours)};{live_js}{JS}</script>" if has_hours else ""

    hero_img = _img(photo, photo["alt"]) if photo else ""
    hero_cls = "hero" if photo else "hero nophoto"
    credit_tag = f'<span class="credit">{t["photo"]}</span>' if photo else ""
    photo_credit = ""
    if photo:
        photo_credit = (f'<p>{_e(t["photo_credit"].format(author=photo["author"], site=photo["site"]))} '
                        f'<a href="{_e(photo["page"], quote=True)}" rel="noopener">{_e(photo["page"])}</a></p>')
    sources = ", ".join(f'<a href="{_e(u, quote=True)}" rel="noopener">{_e(l)}</a>' for l, u in b["sources"])
    bar_second = (f'<a class="btn btn-o" href="{_wa(wa)}" rel="noopener">{ico("chat", 18)} {t["whatsapp"]}</a>' if wa
                  else f'<a class="btn btn-o" href="{maps}" rel="noopener">{ico("pin", 18)} {t["map"]}</a>')
    preconnect = ""
    if photo:
        host = "https://images.pexels.com" if "pexels.com" in photo["src"] else "https://images.unsplash.com"
        preconnect = f'<link rel="preconnect" href="{host}" crossorigin>\n'
    return f"""<!DOCTYPE html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>{_e(t["title"].format(name=name))}</title>
<meta name="description" content="{_e(t["description"].format(name=name))}">
<link rel="canonical" href="{url}">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="{theme['hero']}">
{preconnect}<style>{_font_face()}{CSS}</style>
</head>
<body style="{style_vars}">
<div class="banner" role="note"><div class="wrap"><b>{t["badge"]}</b><span>{_e(banner)}</span></div></div>
<header class="top"><div class="wrap">
<a class="brand" href="#inicio">{_e(name)}</a>
<nav aria-label="{_e(name)}"><a href="#sobre">{t["nav_about"]}</a><a href="#{_e(b['menu_id'])}">{_e(b['menu_nav'])}</a>{nav_visit}<a href="#contacto">{t["nav_contact"]}</a></nav>
<a class="btn btn-p" href="tel:{_tel(phones[0])}">{ico("phone", 16)} {_e(phones[0])}</a>
</div></header>
<main{main_cls}>
<div class="{hero_cls}" id="inicio">{hero_img}
<div class="wrap">
<span class="kicker">{_e(b['industry'])} · {_e(b['area'])}</span>
<h1>{_e(name)}</h1>
<p class="lead">{_e(b['lead'])}</p>
<div class="btns">{primary}{secondary}</div>
</div>{credit_tag}</div>
<div class="{facts_cls}"><div class="wrap">
{facts_html}
</div></div>
<section id="sobre" class="wrap about">
<div><p class="eyebrow">{_e(b['about_eyebrow'])}</p><h2>{_e(b['about_h'])}</h2>{quote}</div>
<div>{paras}</div>
</section>
<section id="{_e(b['menu_id'])}" class="wrap">
<p class="eyebrow">{_e(b['menu_eyebrow'])}</p><h2>{_e(b['menu_h'])}</h2>
<div class="menu">{items}</div>
{f'<p class="note">{_e(b["menu_note"])}</p>' if b.get("menu_note") else ""}
{f'<ul class="tags">{tags}</ul>' if tags else ""}
</section>
<section id="visita" class="wrap {visit_cls}">
{visit_left}
<div class="panel" id="contacto"><dl>
<div><dt>{t["address"]}</dt><dd>{_e(b['address'])}</dd></div>
<div><dt>{t["phone"]}</dt><dd>{phone_links}</dd></div>
{email}
</dl>
{contact_btns}</div>
</section>
{final_cta}
</main>
<footer><div class="wrap">
<img src="{LOGO}" alt="{t["logo_alt"]}" width="56" height="56" loading="lazy" decoding="async">
<div>
<p>{t["footer"].format(name=_e(name), credit=CREDIT_URL[lang])}</p>
<p>{t['source'].format(sources=sources, checked=b.get('checked') or t['checked'])} {t["no_form"]}</p>
{photo_credit}
<p>{t["unlisted"]}</p>
</div></div></footer>
<nav class="bar" aria-label="{t['nav_contact']}"><a class="btn btn-p" href="tel:{_tel(phones[0])}">{ico("phone", 18)} {t["call"]}</a>{bar_second}</nav>
{hours_script}
</body>
</html>
"""


PAI = "https://www.pai.pt/paginas/"
LEADS = [
    {
        "slug": "mario-cabeleireiros",
        "name": "Mário Cabeleireiros",
        "industry": "Cabeleireiro",
        "area": "Campo de Ourique, Lisboa",
        "lead": "Cortes, colorações e styling para um look completo, na Rua 4 de Infantaria.",
        "about_eyebrow": "O salão",
        "about_h": "O seu cabeleireiro em Campo de Ourique",
        "quote": "Soluções personalizadas e as últimas tendências em cortes, colorações e styling.",
        "about": ["Bem-vindo ao Mário Cabeleireiros, salão de cabeleireiro na Rua 4 de Infantaria, em Campo de Ourique. Cortes de cabelo, colorações e styling, com a experiência de profissionais.",
                  "No salão encontra também produtos profissionais para o cuidado do cabelo, para alcançar o look certo também em casa."],
        "menu_id": "servicos", "menu_nav": "Serviços", "menu_eyebrow": "Serviços", "menu_h": "O que fazemos",
        "menu": [("scissors", "Cortes de cabelo", "Cortes à medida, com aconselhamento profissional."),
                 ("spark", "Colorações", "Cor de acordo com as últimas tendências."),
                 ("spark", "Styling", "Styling para um look total."),
                 ("bag", "Produtos profissionais", "Produtos profissionais para o cuidado do cabelo, disponíveis no salão.")],
        "menu_note": "Lista detalhada de serviços e preços a acrescentar com o salão.",
        "features": [("card", "Cartão de crédito, Visa, Multibanco e dinheiro")],
        "address": "Rua 4 de Infantaria 5B, Campo de Ourique, Lisboa",
        "address_short": "Rua 4 de Infantaria 5B",
        "maps_q": "Rua 4 de Infantaria 5B, Lisboa",
        "phones": ["213 976 305"],
        "email": "ma.cab@sapo.pt",
        "cta_label": "Ligar para marcar",
        "contact_h": "Marque a sua visita",
        "contact_p": "Ligue para o salão e combine o dia e a hora que lhe dão mais jeito.",
        "cta_h": "Marque a sua próxima visita",
        "cta_p": "Ligue para o salão e combine o dia e a hora que lhe dão mais jeito.",
        "photo": {"src": "https://images.pexels.com/photos/3993309/pexels-photo-3993309.jpeg", "focus": "50% 38%",
                  "alt": "Cadeiras de cabeleireiro em pele preta num salão (fotografia ilustrativa)",
                  "author": "cottonbro studio", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/black-leather-padded-stainless-steel-chairs-3993309/"},
        "sources": [("ficha Páginas Amarelas", PAI + "45909-mario-cabeleireiros"),
                    ("perfil Google", "https://www.google.com/maps/search/?api=1&query=M%C3%A1rio+Cabeleireiros+Rua+4+de+Infantaria+5B+Lisboa")],
        "theme": {"hero": "#1c1a1f", "hero-art": "linear-gradient(135deg,#231f26 0%,#3b2c27 100%)", "kicker": "#f0b892",
                  "accent": "#e8ad85", "accent-d": "#8a4520", "accent-ink": "#1c1208"},
    },
    {
        "slug": "tempero-e-paladar",
        "name": "Tempero e Paladar",
        "industry": "Restaurante",
        "area": "Avenida Infante Santo, Lisboa",
        "lead": "Comida típica portuguesa – e também hambúrgueres e tapas – ao almoço e ao jantar.",
        "about_eyebrow": "O restaurante",
        "about_h": "Cozinha portuguesa na Infante Santo",
        "quote": "Comida típica portuguesa, também com hambúrgueres e tapas.",
        "about": ["O Tempero e Paladar serve comida típica portuguesa na Avenida Infante Santo, em Lisboa – e também hambúrgueres e tapas, para quem prefere algo diferente.",
                  "Almoço e jantar numa sala com ar condicionado e Wi-Fi, com acesso para pessoas com mobilidade reduzida."],
        "menu_id": "ementa", "menu_nav": "Ementa", "menu_eyebrow": "Ementa", "menu_h": "Da entrada à sobremesa",
        "menu": [("fork", "Entradas e saladas", "Para começar a refeição."),
                 ("fork", "Pratos de carne", "Da cozinha típica portuguesa."),
                 ("fork", "Pratos de peixe", "Da cozinha típica portuguesa."),
                 ("spark", "Hambúrgueres e tapas", "Também disponíveis, ao almoço e ao jantar."),
                 ("spark", "Sobremesas", "Para terminar a refeição."),
                 ("cup", "Vinhos e bebidas", "Vinhos, sangria, digestivos e refrigerantes.")],
        "menu_note": "Categorias da ementa publicadas na ficha do restaurante. Pratos e preços a acrescentar com o restaurante.",
        "features": [("wifi", "Wi-Fi"), ("snow", "Ar condicionado"), ("access", "Acesso para pessoas com mobilidade reduzida"),
                     ("parking", "Estacionamento pago"), ("card", "Multibanco, MB WAY, Visa, cartão de crédito, PayPal e dinheiro")],
        "address": "Avenida Infante Santo 32C, 1350-179 Lisboa",
        "address_short": "Av. Infante Santo 32C",
        "maps_q": "Avenida Infante Santo 32C, 1350-179 Lisboa",
        "phones": ["213 900 947", "920 357 190"],
        "email": "temperoepalador@gmail.com",
        "cta_label": "Ligar para reservar",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para o restaurante para reservar ou saber mais sobre a ementa.",
        "photo": {"src": "https://images.pexels.com/photos/8507672/pexels-photo-8507672.jpeg", "focus": "50% 55%",
                  "alt": "Copo de vinho e prato servido numa mesa de restaurante (fotografia ilustrativa)",
                  "author": "Kampus Production", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/a-glass-of-wine-near-the-ceramic-plate-with-food-8507672/"},
        "sources": [("ficha Páginas Amarelas", PAI + "293338-tempero-e-paladar"),
                    ("perfil Google", "https://www.google.com/maps/search/?api=1&query=Tempero+e+Paladar+Avenida+Infante+Santo+32C+Lisboa")],
        "theme": {"hero": "#5a1b0e", "hero-art": "linear-gradient(140deg,#7a2614 0%,#3f130a 100%)", "kicker": "#ffd29a",
                  "accent": "#f4ad62", "accent-d": "#983a15", "accent-ink": "#1b0d04"},
    },
    {
        "slug": "cafe-da-gema",
        "name": "Café da Gema",
        "industry": "Café e pastelaria brasileira",
        "area": "Campo de Ourique, Lisboa",
        "lead": "Lanches e bebidas que fazem lembrar casa – um pedaço do Brasil em Lisboa, na Rua Coelho da Rocha.",
        "about_eyebrow": "O café",
        "about_h": "Um pedaço do Brasil em Campo de Ourique",
        "quote": "“Temos lanches e bebidas que te farão relembrar os tempos em casa.”",
        "about": ["O Café da Gema é uma pastelaria brasileira na Rua Coelho da Rocha, em Campo de Ourique. Na montra há salgados, bolos e pão de queijo; ao balcão, café e açaí.",
                  "O café também aceita encomendas – basta ligar ou combinar diretamente ao balcão."],
        "menu_id": "ementa", "menu_nav": "Na montra", "menu_eyebrow": "Na montra", "menu_h": "Sabores do Brasil",
        "menu": [("spark", "Coxinha", "O clássico salgado brasileiro, de frango, servido quentinho."),
                 ("spark", "Kibe", "Trigo para kibe, carne picada e especiarias."),
                 ("spark", "Pão de queijo", "O pão de queijo brasileiro, para acompanhar o café."),
                 ("cup", "Açaí", "Cremoso e fresco, com toppings à escolha: fruta, granola, leite condensado e mais."),
                 ("bag", "Bolos e doces", "Bolos e doces brasileiros na montra."),
                 ("cup", "Café", "Para tomar ao balcão, com um salgado ou um doce.")],
        "menu_note": "Produtos referidos pelo próprio café nas suas publicações públicas. Lista completa e preços a acrescentar com o café.",
        "features": [("bag", "Aceita encomendas"), ("card", "Multibanco e dinheiro")],
        "hours": [[("08:00", "18:00")]] * 5 + [[("09:00", "13:30")], None],
        "hours_live": True,
        "hours_note": "Horário publicado pelo café (a ficha Páginas Amarelas e o perfil Google coincidem).",
        "address": "Rua Coelho da Rocha 130, 1350-081 Lisboa",
        "address_short": "Rua Coelho da Rocha 130",
        "maps_q": "Rua Coelho da Rocha 130, 1350-081 Lisboa",
        "phones": ["214 046 272", "962 468 613"],
        "whatsapp": "962 468 613",
        "email": "petrone.gabriel@gmail.com",
        "cta_h": "Faça a sua encomenda",
        "cta_p": "Ligue ou envie mensagem para o café e combine a sua encomenda.",
        "photo": {"src": "https://images.pexels.com/photos/34472660/pexels-photo-34472660.jpeg", "focus": "65% 50%",
                  "alt": "Pão de queijo num prato, com café (fotografia ilustrativa)",
                  "author": "Cibele Bergamim", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/afternoon-coffee-and-brazilian-snacks-on-a-table-34472660/"},
        "sources": [("ficha Páginas Amarelas", PAI + "431207-cafe-da-gema"),
                    ("publicações do café no Facebook", "https://www.bakerias.com/PT/Lisbon/112583703794688/Caf%C3%A9-da-Gema")],
        "theme": {"hero": "#0d4f4a", "hero-art": "linear-gradient(135deg,#0d4f4a 0%,#082f2c 100%)", "kicker": "#ffd94d",
                  "accent": "#f7c531", "accent-d": "#0b6158", "accent-ink": "#1b1500"},
    },
    {
        "slug": "cafe-tentacao",
        "checked": "11 de dezembro de 2026",
        "name": "Café Tentação",
        "industry": "Café",
        "area": "Ajuda, Lisboa",
        "lead": "Bolos e refeições saborosas, com serviço de take away, na Rua João Dias.",
        "about_eyebrow": "O café",
        "about_h": "Bolos, refeições e take away na Ajuda",
        "quote": "Diversos tipos de bolos e de refeições saborosas. Temos também serviço de take away. Venha visitar-nos!",
        "about": ["No Café Tentação, na Rua João Dias, na Ajuda, pode desfrutar de diversos tipos de bolos e de refeições saborosas, do pequeno-almoço ao jantar.",
                  "O café tem serviço de take away e entregas ao domicílio, aceita encomendas e reservas, e recebe grupos, famílias e amigos."],
        "menu_id": "ementa", "menu_nav": "O que oferece", "menu_eyebrow": "O que oferece", "menu_h": "Do pequeno-almoço ao jantar",
        "menu": [("cup", "Pequeno-almoço", "Para começar o dia."),
                 ("spark", "Bolos", "Diversos tipos de bolos."),
                 ("fork", "Almoço e jantar", "Refeições saborosas."),
                 ("bag", "Take away e entregas", "Leve a refeição consigo ou receba-a em casa."),
                 ("check", "Encomendas e reservas", "Aceita encomendas e reservas.")],
        "menu_note": "Lista de bolos e pratos a acrescentar com o café.",
        "features": [("bag", "Take away"), ("check", "Aceita encomendas e reservas"), ("card", "MB WAY, dinheiro e contra-reembolso")],
        "address": "Rua João Dias 35A, Ajuda, Lisboa",
        "address_short": "Rua João Dias 35A",
        "maps_q": "Rua João Dias 35A, Lisboa",
        "phones": ["211 960 330", "931 699 497"],
        "whatsapp": "931 699 497",
        "email": "albertoveigaalves@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_h": "Encomende ou reserve",
        "contact_p": "Ligue para o café para encomendar, reservar mesa ou pedir take away.",
        "cta_h": "Encomende ou reserve",
        "cta_p": "Ligue para o café para encomendar, reservar mesa ou pedir take away.",
        "photo": {"src": "https://images.pexels.com/photos/28898336/pexels-photo-28898336.jpeg", "focus": "50% 22%",
                  "alt": "Cappuccino e uma fatia de bolo numa mesa de esplanada (fotografia ilustrativa)",
                  "author": "Lara", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/cappuccino-and-cake-on-sunlit-outdoor-table-28898336/"},
        "sources": [("ficha Páginas Amarelas", PAI + "432991-cafe-tentacao")],
        "theme": {"hero": "#3d2318", "hero-art": "linear-gradient(135deg,#4b2c1e 0%,#2a1710 100%)", "kicker": "#f3cfa5",
                  "accent": "#e9b47a", "accent-d": "#8a4a1f", "accent-ink": "#24140a"},
    },
    {
        "slug": "restaurante-o-aviao",
        "checked": "11 de dezembro de 2026",
        "name": "Restaurante O Avião",
        "industry": "Restaurante",
        "area": "Bairro Alto, Lisboa",
        "lead": "Cozinha portuguesa na Rua da Atalaia, no Bairro Alto – bacalhau, carne e peixe.",
        "about_eyebrow": "O restaurante",
        "about_h": "Cozinha portuguesa na Rua da Atalaia",
        "quote": "Venha visitar-nos!",
        "about": ["O Restaurante O Avião fica na Rua da Atalaia, no Bairro Alto, em Lisboa. Cozinha portuguesa com pratos de bacalhau, porco, vaca e peixe.",
                  "Para reservar mesa ou saber mais sobre os pratos, ligue para o restaurante."],
        "menu_id": "ementa", "menu_nav": "Ementa", "menu_eyebrow": "Ementa", "menu_h": "Pratos da casa",
        "menu": [("fork", "Bacalhau à Minhota", "Um clássico do bacalhau."),
                 ("fork", "Bife de Vaca à Casa", "Bife à moda da casa."),
                 ("fork", "Entrecôte Grelhado à Cortador", "Grelhado."),
                 ("fork", "Costeletas de Porco Grelhadas", "Grelhadas."),
                 ("fork", "Febras de Porco ao Piripiri", "Com piripiri."),
                 ("fork", "Lombinhos de Porco ao Champignon", "Com molho de cogumelos."),
                 ("fork", "Peixe", "Prato de peixe.")],
        "menu_note": "Pratos referidos na ficha do restaurante. Ementa completa a acrescentar com o restaurante.",
        "features": [("card", "Multibanco, MB WAY, Visa e dinheiro")],
        "address": "Rua da Atalaia 212, Bairro Alto, Lisboa",
        "address_short": "Rua da Atalaia 212",
        "maps_q": "Rua da Atalaia 212, Lisboa",
        "phones": ["213 461 609"],
        "email": "pauloarantes1974@hotmail.com",
        "cta_label": "Ligar para reservar",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue para o restaurante para reservar mesa ou saber mais sobre a ementa.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para o restaurante para reservar mesa ou saber mais sobre a ementa.",
        "sources": [("ficha Páginas Amarelas", PAI + "407086-restaurante-o-aviao")],
        "theme": {"hero": "#14263b", "hero-art": "linear-gradient(135deg,#1c3550 0%,#0e1b2b 100%)", "kicker": "#f2d49b",
                  "accent": "#e8bd6b", "accent-d": "#7d5410", "accent-ink": "#1a1204"},
    },
    {
        "slug": "solar-da-madalena",
        "checked": "11 de dezembro de 2026",
        "name": "Solar da Madalena",
        "industry": "Café e restaurante",
        "area": "Baixa, Lisboa",
        "lead": "Bifanas, pequeno-almoço e comida caseira na Rua da Madalena.",
        "about_eyebrow": "O café",
        "about_h": "Comida caseira na Rua da Madalena",
        "quote": "Café e restaurante em Lisboa com bifanas, pequeno-almoço e comida caseira.",
        "about": ["O Solar da Madalena é um café e restaurante na Rua da Madalena, em Lisboa, com bifanas, pequeno-almoço e comida caseira.",
                  "Tem esplanada, aceita encomendas e reservas, e recebe grupos, famílias e amigos."],
        "menu_id": "ementa", "menu_nav": "O que oferece", "menu_eyebrow": "O que oferece", "menu_h": "Da bifana ao pequeno-almoço",
        "menu": [("fork", "Bifanas", "A sandes de porco portuguesa."),
                 ("cup", "Pequeno-almoço", "Para começar o dia."),
                 ("fork", "Comida caseira", "Pratos caseiros."),
                 ("check", "Encomendas e reservas", "Aceita encomendas e reservas.")],
        "menu_note": "Lista completa a acrescentar com o café.",
        "features": [("spark", "Esplanada"), ("check", "Adequado para grupos e eventos"), ("card", "MB WAY, Multibanco, Visa e dinheiro")],
        "address": "Rua da Madalena 228, 1100-325 Lisboa",
        "address_short": "Rua da Madalena 228",
        "maps_q": "Rua da Madalena 228, 1100-325 Lisboa",
        "phones": ["961 654 862", "967 688 907"],
        "whatsapp": "961 654 862",
        "email": "cleitonlisboamt@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_h": "Encomende ou reserve",
        "contact_p": "Ligue para o café para encomendar ou reservar mesa.",
        "cta_h": "Encomende ou reserve",
        "cta_p": "Ligue para o café para encomendar ou reservar mesa.",
        "photo": {"src": "https://images.pexels.com/photos/18980770/pexels-photo-18980770.jpeg", "focus": "50% 50%",
                  "alt": "Chávena de café e pratos de pequeno-almoço numa mesa de café (fotografia ilustrativa)",
                  "author": "Jakub Zerdzicki", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/cup-of-coffee-and-plate-with-sandwiches-18980770/"},
        "sources": [("ficha Páginas Amarelas", PAI + "487300-solar-da-madalena")],
        "theme": {"hero": "#16382c", "hero-art": "linear-gradient(135deg,#1d4a39 0%,#0f261d 100%)", "kicker": "#f6d58f",
                  "accent": "#eec35e", "accent-d": "#8a5a0c", "accent-ink": "#1a1300"},
    },
    {
        "slug": "lorde-cabeleireiro-de-homens",
        "checked": "11 de dezembro de 2026",
        "name": "Lorde Cabeleireiro de Homens",
        "industry": "Cabeleireiro de homens",
        "area": "Centro de Lisboa",
        "lead": "Cabeleireiro de homens no coração de Lisboa, na Rua Joaquim António de Aguiar.",
        "about_eyebrow": "A casa",
        "about_h": "Um espaço conceituado no coração de Lisboa",
        "about": ["O Lorde é um cabeleireiro de homens na Rua Joaquim António de Aguiar, no coração de Lisboa – um espaço conceituado, aberto de segunda a sábado.",
                  "Para marcar o seu corte, ligue ou envie mensagem e combine o dia e a hora que lhe dão mais jeito."],
        "menu_id": "servicos", "menu_nav": "Serviços", "menu_eyebrow": "Serviços", "menu_h": "O que encontra",
        "menu": [("scissors", "Cortes de cabelo", "Cortes masculinos, num cabeleireiro só de homens."),
                 ("clock", "De segunda a sábado", "Durante a semana das 8h às 20h; ao sábado de manhã, das 8h às 13h."),
                 ("phone", "Marcações", "Por telefone, para o dia e a hora que lhe dão mais jeito.")],
        "menu_note": "Lista detalhada de serviços e preços a acrescentar com a casa.",
        "features": [("spark", "Aberto aos sábados"), ("card", "Cartão de crédito, Visa, Multibanco, MB WAY, transferência e dinheiro")],
        "hours": [[("08:00", "20:00")]] * 5 + [[("08:00", "13:00")], None],
        "hours_live": True,
        "hours_note": "Horário publicado pela casa (a ficha Páginas Amarelas e o perfil Google coincidem).",
        "address": "Rua Joaquim António de Aguiar 35 C, 1250-096 Lisboa",
        "address_short": "R. Joaquim António de Aguiar 35 C",
        "maps_q": "Rua Joaquim António de Aguiar 35 C, 1250-096 Lisboa",
        "phones": ["934 885 871"],
        "whatsapp": "934 885 871",
        "email": "franciscolorde19@gmail.com",
        "cta_label": "Ligar para marcar",
        "cta_h": "Marque o seu corte",
        "cta_p": "Ligue ou envie mensagem e combine o dia e a hora que lhe dão mais jeito.",
        "photo": {"src": "https://images.pexels.com/photos/37764947/pexels-photo-37764947.jpeg", "focus": "50% 62%",
                  "alt": "Barbearia clássica com cadeiras de barbeiro verdes e chão em xadrez (fotografia ilustrativa)",
                  "author": "wal_ 172619", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/vintage-barber-shop-interior-with-classic-chairs-37764947/"},
        "sources": [("ficha Páginas Amarelas", PAI + "553809-lorde-cabeleireiro-de-homens"),
                    ("perfil Google", "https://www.google.com/maps/search/?api=1&query=Lorde+Rua+Joaquim+Ant%C3%B3nio+de+Aguiar+35+C+Lisboa")],
        "theme": {"hero": "#13241d", "hero-art": "linear-gradient(135deg,#1a3127 0%,#0c1712 100%)", "kicker": "#e9cf94",
                  "accent": "#dcb76c", "accent-d": "#6f5216", "accent-ink": "#1a1406"},
    },
    {
        "slug": "maria-da-mouraria",
        "checked": "11 de dezembro de 2026",
        "name": "Maria da Mouraria",
        "industry": "Casa de Fados",
        "area": "Mouraria, Lisboa",
        "lead": "Fado ao vivo e petiscos portugueses no Largo da Severa, na Mouraria.",
        "about_eyebrow": "A casa",
        "about_h": "A única Casa de Fados da Mouraria",
        "quote": "“O fado é aquele que não se cria, nem se vê; não se procura, nem se idealiza; apenas acontece…”",
        "about": ["No Largo da Severa, na casa que teria sido de Maria Severa, a Maria da Mouraria é hoje um restaurante de degustação de petiscos portugueses e a única Casa de Fados do Bairro da Mouraria.",
                  "A casa foi reconstruída e adaptada pelo arquiteto José Adrião. À noite, ouve-se a guitarra portuguesa, a viola de fado e as vozes que por ali vão passando."],
        "menu_id": "ementa", "menu_nav": "A noite", "menu_eyebrow": "A noite", "menu_h": "Jantar com fado",
        "menu": [("fork", "Entradas", "Para começar a noite."),
                 ("fork", "Prato principal à escolha", "Cozinha portuguesa."),
                 ("cup", "Bebidas", "Incluídas na ementa do jantar."),
                 ("spark", "Sobremesa à escolha", "Para terminar o jantar."),
                 ("spark", "Fado ao vivo", "O espetáculo de fado faz parte do jantar."),
                 ("check", "Passagem de Ano 2026/2027", "Jantar com fado ao vivo na última noite do ano.")],
        "menu_note": "Ementa de jantar com fado publicada pela casa. Pratos e condições a acrescentar com a casa.",
        "features": [("snow", "Ar condicionado"), ("wifi", "Wi-Fi gratuito"), ("spark", "Eventos privados")],
        "address": "Largo da Severa 2, Mouraria, Lisboa",
        "address_short": "Largo da Severa 2",
        "maps_q": "Largo da Severa 2, Lisboa",
        "phones": ["934 450 130"],
        "whatsapp": "934 450 130",
        "email": "mariadamouraria@gmail.com",
        "cta_label": "Ligar para reservar",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue ou envie mensagem para reservar o seu jantar com fado.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue ou envie mensagem para reservar o seu jantar com fado.",
        "photo": {"src": "https://images.pexels.com/photos/32795634/pexels-photo-32795634.jpeg", "focus": "50% 55%",
                  "alt": "Mesa de restaurante posta, com velas e copos, à noite (fotografia ilustrativa)",
                  "author": "Alex Show", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/elegant-restaurant-table-setting-with-candlelight-32795634/"},
        "sources": [("página da casa (eatbu)", "https://mariadamouraria.eatbu.com/?lang=pt"),
                    ("Visit Lisboa", "https://www.visitlisboa.com/pt-pt/locais/maria-da-mouraria")],
        "theme": {"hero": "#2a0f16", "hero-art": "linear-gradient(135deg,#3a1420 0%,#1a0a0e 100%)", "kicker": "#f0c987",
                  "accent": "#e3b067", "accent-d": "#8a3b2a", "accent-ink": "#1e0f05"},
    },
    {
        "slug": "restaurante-o-coche",
        "checked": "11 de dezembro de 2026",
        "name": "Restaurante O Coche",
        "industry": "Restaurante e café",
        "area": "Belém, Lisboa",
        "lead": "Comida de alma portuguesa no coração de Belém, na Rua da Junqueira.",
        "about_eyebrow": "O restaurante",
        "about_h": "Comida de alma portuguesa em Belém",
        "about": ["O Restaurante O Coche fica na Rua da Junqueira, em Belém, e serve pequeno-almoço e almoço de comida portuguesa.",
                  "Tem esplanada e Wi-Fi, aceita reservas e encomendas, faz take away e recebe crianças, famílias e grupos."],
        "menu_id": "ementa", "menu_nav": "O que oferece", "menu_eyebrow": "O que oferece", "menu_h": "Do pequeno-almoço ao almoço",
        "menu": [("cup", "Pequeno-almoço", "Para começar o dia."),
                 ("fork", "Almoço", "Comida portuguesa."),
                 ("bag", "Take away", "Leve a refeição consigo."),
                 ("check", "Encomendas e reservas", "Aceita encomendas e reservas.")],
        "menu_note": "Pratos e ementa do dia a acrescentar com o restaurante.",
        "features": [("spark", "Esplanada"), ("wifi", "Wi-Fi"), ("access", "Acesso para pessoas com mobilidade reduzida"),
                     ("check", "Adequado para grupos"), ("card", "MB WAY, Multibanco e dinheiro")],
        "address": "Rua da Junqueira 312, 1300-340 Lisboa",
        "address_short": "Rua da Junqueira 312",
        "maps_q": "Rua da Junqueira 312, 1300-340 Lisboa",
        "phones": ["213 630 424"],
        "email": "ococherestaurante@gmail.com",
        "cta_label": "Ligar para reservar",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue para o restaurante para reservar, encomendar ou pedir take away.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para o restaurante para reservar, encomendar ou pedir take away.",
        "photo": {"src": "https://images.pexels.com/photos/12639332/pexels-photo-12639332.jpeg", "focus": "50% 45%",
                  "alt": "Dois pratos de carne com arroz e batata frita numa mesa (fotografia ilustrativa)",
                  "author": "Patty Fernandini León", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/two-plates-with-meat-rice-and-fries-12639332/"},
        "sources": [("ficha Páginas Amarelas", PAI + "290227-restaurante-o-coche"),
                    ("perfil Google", "https://www.google.com/maps/search/?api=1&query=O+Coche+Rua+da+Junqueira+312+Lisboa")],
        "theme": {"hero": "#2d3319", "hero-art": "linear-gradient(135deg,#3a4221 0%,#1f2410 100%)", "kicker": "#f1dc9c",
                  "accent": "#e2c46a", "accent-d": "#665510", "accent-ink": "#1a1503"},
    },
    {
        "slug": "formiga-gulosa",
        "checked": "11 de dezembro de 2026",
        "name": "Formiga Gulosa",
        "industry": "Restaurante português",
        "area": "Arroios, Lisboa",
        "lead": "Cozinha tradicional portuguesa e grelhados na Praça Paiva Couceiro, do pequeno-almoço ao jantar.",
        "about_eyebrow": "O restaurante",
        "about_h": "Cozinha tradicional portuguesa na Praça Paiva Couceiro",
        "quote": "Do frango piri-piri ao bacalhau com natas.",
        "about": ["O Formiga Gulosa, na Praça Paiva Couceiro, em Arroios, serve cozinha tradicional portuguesa – do frango piri-piri ao bacalhau com natas – com vinhos portugueses à mesa.",
                  "Abre para o pequeno-almoço, o almoço, o lanche e o jantar, faz take away e entregas ao domicílio, e aceita reservas e encomendas."],
        "menu_id": "ementa", "menu_nav": "Ementa", "menu_eyebrow": "Ementa", "menu_h": "Pratos da casa",
        "menu": [("fork", "Frango piri-piri", "Frango grelhado com piri-piri."),
                 ("fork", "Bacalhau com natas", "Da cozinha tradicional portuguesa."),
                 ("fork", "Sardinhas grelhadas", "Da cozinha tradicional portuguesa."),
                 ("fork", "Grelhados", "Picanha, espetadas, bitoque e grelhada mista."),
                 ("spark", "Pastéis de nata", "Para a sobremesa."),
                 ("cup", "Vinhos portugueses", "Vinho verde e tintos.")],
        "menu_note": "Pratos referidos pelo restaurante na sua ficha e na sua ementa de entregas. Ementa completa e preços a acrescentar com o restaurante.",
        "features": [("bag", "Take away e entregas ao domicílio"), ("check", "Aceita reservas e encomendas"), ("wifi", "Wi-Fi"),
                     ("snow", "Ar condicionado"), ("card", "Cartão de crédito, Visa, Multibanco, MB WAY, transferência e dinheiro")],
        "address": "Praça Paiva Couceiro 1A, Arroios, Lisboa",
        "address_short": "Praça Paiva Couceiro 1A",
        "maps_q": "Praça Paiva Couceiro 1A, Lisboa",
        "phones": ["920 596 640"],
        "whatsapp": "920 596 640",
        "email": "formigagulosalda@gmail.com",
        "cta_label": "Ligar para reservar",
        "contact_h": "Reserve ou encomende",
        "contact_p": "Ligue ou envie mensagem para reservar mesa, encomendar ou pedir take away.",
        "cta_h": "Reserve ou encomende",
        "cta_p": "Ligue ou envie mensagem para reservar mesa, encomendar ou pedir take away.",
        "photo": {"src": "https://images.pexels.com/photos/36969100/pexels-photo-36969100.jpeg", "focus": "50% 55%",
                  "alt": "Frango a grelhar no carvão (fotografia ilustrativa)",
                  "author": "Clarence Gaspar", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/juicy-chicken-grilled-on-outdoor-barbecue-36969100/"},
        "sources": [("ficha Páginas Amarelas", PAI + "602075-formiga-gulosa-restaurante-portuguese"),
                    ("oGuia", "https://www.guiadacidade.pt/pt/e/formiga-gulosa-restaurante-portuguese-1287766"),
                    ("ementa de entregas (Uber Eats)", "https://www.ubereats.com/pt-en/store/formiga-gulosa-grill-portuguese/o4uwmIsEXEOHhxykPo666A")],
        "theme": {"hero": "#1f1a17", "hero-art": "linear-gradient(135deg,#2b221d 0%,#14100e 100%)", "kicker": "#ffc38a",
                  "accent": "#f29b4b", "accent-d": "#9a4510", "accent-ink": "#1c0d03"},
    },
    {
        "slug": "tasquinha-do-lagarto",
        "checked": "11 de dezembro de 2026",
        "name": "Tasquinha do Lagarto",
        "industry": "Cozinha tradicional portuguesa",
        "area": "Campolide, Lisboa",
        "lead": "Cozinha tradicional portuguesa com um toque familiar, na Rua de Campolide – ao almoço e ao jantar.",
        "about_eyebrow": "A casa",
        "about_h": "O bom comer para bem viver",
        "quote": "Ao sabor da carne mais tenra e do peixe mais fresco.",
        "about": ["A Tasquinha do Lagarto, na Rua de Campolide, em Lisboa, serve cozinha tradicional portuguesa com um toque familiar muito especial – o bom comer para bem viver.",
                  "Abre ao almoço e ao jantar e também faz take away. Para reservar mesa ou encomendar, basta ligar para o restaurante."],
        "menu_id": "ementa", "menu_nav": "Cozinha", "menu_eyebrow": "A cozinha", "menu_h": "Tradicional e com toque familiar",
        "menu": [("fork", "Carne", "A carne mais tenra, à moda da cozinha tradicional."),
                 ("fork", "Peixe", "O peixe mais fresco."),
                 ("spark", "Cozinha portuguesa", "Tradicional, com um toque familiar."),
                 ("bag", "Take away", "Leve a refeição consigo.")],
        "menu_note": "Descrição da cozinha feita pela própria casa. Ementa, pratos do dia e preços a acrescentar com o restaurante.",
        "features": [("bag", "Take away"), ("snow", "Ar condicionado"), ("wifi", "Wi-Fi gratuito"),
                     ("access", "Acessibilidade"), ("card", "Dinheiro e cartão de débito")],
        "address": "Rua de Campolide 258 C, 1070-039 Lisboa",
        "address_short": "Rua de Campolide 258 C",
        "maps_q": "Rua de Campolide 258 C, 1070-039 Lisboa",
        "phones": ["213 883 202"],
        "cta_label": "Ligar para reservar",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue para o restaurante para reservar mesa ou encomendar take away.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para o restaurante para reservar mesa ou encomendar take away.",
        "photo": {"src": "https://images.pexels.com/photos/4344576/pexels-photo-4344576.jpeg", "focus": "50% 60%",
                  "alt": "Carne grelhada com batata, salada e um copo de vinho tinto (fotografia ilustrativa)",
                  "author": "ArtHouse Studio", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/glass-of-wine-and-cut-meat-steak-served-with-potatoes-and-vegetable-salad-4344576/"},
        "sources": [("ficha Páginas Amarelas", PAI + "70217-a-tasquinha-do-lagarto"),
                    ("página da casa (eatbu)", "https://tasquinhadolagarto.eatbu.com/?lang=pt"),
                    ("Visit Portugal", "https://www.visitportugal.com/en/NR/exeres/B3A90E51-1384-491D-96F0-551B266553A0")],
        "theme": {"hero": "#2a1c14", "hero-art": "linear-gradient(135deg,#3a261a 0%,#1a110b 100%)", "kicker": "#f3cf9e",
                  "accent": "#e0a35c", "accent-d": "#8a4a12", "accent-ink": "#1d0f03"},
    },
    {
        "slug": "cervejaria-barcabela",
        "checked": "11 de dezembro de 2026",
        "name": "Cervejaria Barcabela",
        "industry": "Cervejaria e marisco",
        "area": "Rua da Palma, Lisboa",
        "lead": "Marisco, pratos e petiscos na Rua da Palma, a dois passos da Baixa lisboeta.",
        "about_eyebrow": "A cervejaria",
        "about_h": "A aposta é no marisco",
        "quote": "Embarque na Barcabela.",
        "about": ["A Barcabela fica na Rua da Palma, n.º 285, a dois passos da Baixa lisboeta, e aposta no marisco.",
                  "Para acompanhar, tem uma vasta gama de vinhos selecionados das regiões demarcadas de Portugal, além de pratos e petiscos para o almoço e o jantar."],
        "menu_id": "ementa", "menu_nav": "Ementa", "menu_eyebrow": "Ementa", "menu_h": "Marisco, pratos e petiscos",
        "menu": [("fork", "Marisco", "A grande aposta da casa."),
                 ("fork", "Pratos", "Para o almoço e o jantar."),
                 ("spark", "Petiscos", "Para partilhar à mesa."),
                 ("cup", "Vinhos portugueses", "Selecionados de várias regiões demarcadas.")],
        "menu_note": "Descrição feita pela própria casa. Ementa completa e preços a acrescentar com a cervejaria.",
        "features": [("check", "Aceita reservas"), ("check", "Adequado para grupos"), ("spark", "Apropriado para crianças")],
        "address": "Rua da Palma 285, Lisboa",
        "address_short": "Rua da Palma 285",
        "maps_q": "Rua da Palma 285, Lisboa",
        "phones": ["218 863 567"],
        "email": "cervejariabarcabela@gmail.com",
        "cta_label": "Ligar para reservar",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue para a cervejaria para reservar mesa, também para grupos.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para a cervejaria para reservar mesa, também para grupos.",
        "photo": {"src": "https://images.pexels.com/photos/3276145/pexels-photo-3276145.jpeg", "focus": "50% 55%",
                  "alt": "Gambas grelhadas servidas num tabuleiro (fotografia ilustrativa)",
                  "author": "Anna Guerrero", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/photo-of-tray-of-shrimps-3276145/"},
        "sources": [("ficha Páginas Amarelas", PAI + "84107-restaurante-cervejaria-barcabela"),
                    ("página Facebook", "https://www.facebook.com/320437894729884"),
                    ("Yelp", "https://www.yelp.com/biz/barcabela-lisboa")],
        "theme": {"hero": "#0f2230", "hero-art": "linear-gradient(135deg,#143044 0%,#09161f 100%)", "kicker": "#ffd0a8",
                  "accent": "#f08a5d", "accent-d": "#a13f12", "accent-ink": "#200b02"},
    },
    {
        "slug": "florista-principe-real",
        "checked": "11 de dezembro de 2026",
        "name": "Florista Príncipe Real",
        "industry": "Florista",
        "area": "Príncipe Real, Lisboa",
        "lead": "Ramos, ramos de noiva, coroas e decoração em flores naturais e artificiais, na Calçada Engenheiro Miguel Pais.",
        "about_eyebrow": "A florista",
        "about_h": "Todos os trabalhos em flores",
        "quote": "Ramos, coroas, palmas e decoração de igrejas.",
        "about": ["A Florista Príncipe Real fica na Calçada Engenheiro Miguel Pais, no Príncipe Real, em Lisboa.",
                  "Faz todos os trabalhos em flores naturais e artificiais: ramos, ramos de noiva, coroas, palmas, arranjos técnicos e decoração de igrejas. Para encomendar, basta ligar ou enviar um e-mail."],
        "menu_id": "trabalhos", "menu_nav": "Trabalhos", "menu_eyebrow": "Trabalhos", "menu_h": "Flores naturais e artificiais",
        "menu": [("flower", "Ramos", "Em flores naturais e artificiais."),
                 ("flower", "Ramos de noiva", "Para o dia do casamento."),
                 ("spark", "Decoração de igrejas", "Flores para a cerimónia."),
                 ("flower", "Coroas e palmas", "Para homenagens."),
                 ("check", "Arranjos técnicos", "Em flores naturais e artificiais.")],
        "menu_note": "Trabalhos referidos pela própria florista na sua página. Catálogo, prazos e preços a acrescentar com a florista.",
        "address": "Calçada Engenheiro Miguel Pais 47-A, 1200-172 Lisboa",
        "address_short": "Calç. Eng. Miguel Pais 47-A",
        "maps_q": "Calçada Engenheiro Miguel Pais 47-A, 1200-172 Lisboa",
        "phones": ["213 977 533"],
        "email": "floristapr@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Encomende as suas flores",
        "contact_p": "Ligue ou envie um e-mail para encomendar ramos, coroas ou a decoração de uma cerimónia.",
        "cta_h": "Encomende as suas flores",
        "cta_p": "Ligue ou envie um e-mail para encomendar ramos, coroas ou a decoração de uma cerimónia.",
        "photo": {"src": "https://images.pexels.com/photos/25695943/pexels-photo-25695943.jpeg", "focus": "50% 55%",
                  "alt": "Rosas cor-de-rosa e brancas em baldes numa florista (fotografia ilustrativa)",
                  "author": "Natalia S", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/pink-and-white-roses-in-buckets-at-florist-25695943/"},
        "sources": [("ficha Páginas Amarelas", PAI + "343453-florista-principe-real"),
                    ("FloristasPT", "https://floristaspt.com/florista-principe-real/"),
                    ("página Facebook da florista", "https://www.facebook.com/157510364312953")],
        "theme": {"hero": "#2b1626", "hero-art": "linear-gradient(135deg,#3b1d34 0%,#1b0c17 100%)", "kicker": "#ffc9e2",
                  "accent": "#e98bb5", "accent-d": "#9b2f63", "accent-ink": "#24061a"},
    },
    {
        "slug": "ta-cabeleireiros",
        "checked": "11 de dezembro de 2026",
        "name": "TA Cabeleireiros & Estética",
        "industry": "Cabeleireiro e estética",
        "area": "Arroios, Lisboa",
        "lead": "Alisamentos, madeixas e estética, mesmo em frente ao Mercado de Arroios.",
        "about_eyebrow": "O salão",
        "about_h": "Um novo conceito de beleza e bem-estar",
        "quote": "Especialistas em alisamentos e madeixas.",
        "about": ["A TA Cabeleireiros & Estética fica na Rua Ângela Pinto, mesmo em frente ao Mercado de Arroios, e apresenta-se como um novo conceito de beleza e bem-estar.",
                  "A equipa é especialista em alisamentos e madeixas com qualidade brasileira e faz também serviços de estética. Marque por telefone ou por WhatsApp."],
        "menu_id": "servicos", "menu_nav": "Serviços", "menu_eyebrow": "Serviços", "menu_h": "Cabelo e estética",
        "menu": [("scissors", "Alisamentos", "A especialidade da casa."),
                 ("scissors", "Madeixas", "Com qualidade brasileira."),
                 ("spark", "Estética", "Beleza e bem-estar."),
                 ("spark", "Extensão de pestanas", "Para um olhar marcado."),
                 ("spark", "Maquilhagem para noivas", "Para o dia do casamento.")],
        "menu_note": "Serviços apresentados pelo próprio salão. Lista completa e preços a acrescentar com o salão.",
        "features": [("chat", "Marcações por telefone ou WhatsApp"), ("spark", "Aberto aos sábados")],
        "address": "Rua Ângela Pinto 38A, 1900-069 Lisboa",
        "address_short": "Rua Ângela Pinto 38A",
        "maps_q": "Rua Ângela Pinto 38A, 1900-069 Lisboa",
        "phones": ["965 715 414"],
        "whatsapp": "965 715 414",
        "email": "tacabeleireiros_estetica@hotmail.com",
        "cta_label": "Ligar para marcar",
        "contact_eyebrow": "Marcações",
        "contact_h": "Marque a sua visita",
        "contact_p": "Ligue ou envie mensagem por WhatsApp e combine o dia e a hora que lhe dão mais jeito.",
        "cta_h": "Marque a sua visita",
        "cta_p": "Ligue ou envie mensagem por WhatsApp e combine o dia e a hora que lhe dão mais jeito.",
        "photo": {"src": "https://images.pexels.com/photos/4783329/pexels-photo-4783329.jpeg", "focus": "40% 45%",
                  "alt": "Cabeleireira a secar o cabelo de uma cliente num salão (fotografia ilustrativa)",
                  "author": "Artem Podrez", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/a-hairdresser-working-on-a-client-4783329/"},
        "sources": [("ficha Páginas Amarelas", PAI + "410136-ta-cabeleireiros-estetica"),
                    ("página de contactos do salão (bio.site)", "https://bio.site/tacabeleireiroseestetica"),
                    ("Mygon", "https://www.mygon.com/pt/loja/33308/ta-cabeleireiros-e-estetica")],
        "theme": {"hero": "#112a2e", "hero-art": "linear-gradient(135deg,#163a40 0%,#0a1b1e 100%)", "kicker": "#f6d9a8",
                  "accent": "#e8b96a", "accent-d": "#7a5212", "accent-ink": "#1d1203"},
    },
    {
        "slug": "pizzeria-da-linha-cascais",
        "checked": "11 de dezembro de 2026",
        "name": "Pizzeria da Linha Cascais",
        "industry": "Pizzaria · forno a lenha",
        "area": "Cascais",
        "lead": "Pizzas em forno a lenha, de massa fina, na Rua de Sant'Ana, em Cascais – para comer cá ou levar.",
        "about_eyebrow": "A casa",
        "about_h": "Forno a lenha e massa fina",
        "quote": "Pizzas em forno a lenha, massa fina.",
        "about": ["A Pizzeria da Linha Cascais fica na Rua de Sant'Ana, n.º 1241, em Cascais – um espaço novo, com pizzas cozidas em forno a lenha e de massa fina.",
                  "Pode comer na pizzaria ou encomendar para levar. A Pizzeria da Linha está também em Barcarena e na Portela."],
        "menu_id": "ementa", "menu_nav": "Pizzas", "menu_eyebrow": "As pizzas", "menu_h": "Do forno a lenha para a mesa",
        "menu": [("fork", "Pizzas em forno a lenha", "Cozidas no forno a lenha da casa."),
                 ("spark", "Massa fina", "Pizzas de massa fina."),
                 ("bag", "Take away", "Encomende e leve para casa."),
                 ("card", "Dinheiro e cartão", "Pague em dinheiro ou com cartão.")],
        "menu_note": "Descrição feita pela própria casa. Ementa, sabores e preços a acrescentar com a pizzaria.",
        "features": [("bag", "Take away"), ("card", "Dinheiro e cartão")],
        "address": "Rua de Sant'Ana 1241, 2750-581 Cascais",
        "address_short": "Rua de Sant'Ana 1241",
        "maps_q": "Pizzeria da Linha, Rua de Sant'Ana 1241, 2750-581 Cascais",
        "phones": ["928 121 213"],
        "whatsapp": "928 121 213",
        "email": "pizzeriadalinha@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Encomende a sua pizza",
        "contact_p": "Ligue ou envie mensagem por WhatsApp para encomendar a sua pizza para levar.",
        "cta_h": "Encomende a sua pizza",
        "cta_p": "Ligue ou envie mensagem por WhatsApp para encomendar a sua pizza para levar.",
        "photo": {"src": "https://images.pexels.com/photos/29626981/pexels-photo-29626981.jpeg", "focus": "45% 60%",
                  "alt": "Pizza a cozer num forno a lenha (fotografia ilustrativa)",
                  "author": "Katie Barget", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/artisan-pizza-baking-in-wood-fired-oven-29626981/"},
        "sources": [("ficha Páginas Amarelas", PAI + "634924-pizzeria-da-linha-cascais"),
                    ("página da casa (eatbu)", "https://pizzeriadalinha.eatbu.com/?lang=pt"),
                    ("pizzeriadalinha.pt (em manutenção)", "https://pizzeriadalinha.pt/")],
        "theme": {"hero": "#2a1410", "hero-art": "linear-gradient(135deg,#3a1b14 0%,#190b08 100%)", "kicker": "#ffd2a6",
                  "accent": "#f2894e", "accent-d": "#a3431a", "accent-ink": "#220c03"},
    },
    {
        "slug": "florista-alcina",
        "checked": "11 de dezembro de 2026",
        "name": "Florista Alcina",
        "industry": "Florista",
        "area": "Amadora",
        "lead": "Arranjos de noiva e ornamentação de igrejas e casas particulares, na Praça da Igreja, na Amadora.",
        "about_eyebrow": "A florista",
        "about_h": "Todos os tipos de arranjos de noiva",
        "quote": "Todos os tipos de arranjos de noivas. Ornamentos em igrejas e casas particulares.",
        "about": ["A Florista Alcina fica na Praça da Igreja, n.º 15-A, na Amadora, e faz todos os trabalhos em flores naturais.",
                  "Faz todos os tipos de arranjos de noiva e a ornamentação de igrejas e de casas particulares. Para encomendar, basta ligar ou enviar um e-mail."],
        "menu_id": "trabalhos", "menu_nav": "Trabalhos", "menu_eyebrow": "Trabalhos", "menu_h": "Flores naturais para cada ocasião",
        "menu": [("flower", "Arranjos de noiva", "Todos os tipos, para o dia do casamento."),
                 ("spark", "Ornamentação de igrejas", "Flores para a cerimónia."),
                 ("check", "Casas particulares", "Ornamentos em flores para a sua casa."),
                 ("flower", "Flores naturais", "Todos os trabalhos em flores naturais.")],
        "menu_note": "Trabalhos referidos pela própria florista. Catálogo, prazos e preços a acrescentar com a florista.",
        "address": "Praça da Igreja 15-A, 2700-458 Amadora",
        "address_short": "Praça da Igreja 15-A",
        "maps_q": "Praça da Igreja 15-A, 2700-458 Amadora",
        "phones": ["214 947 211"],
        "email": "alcina.silva.bernardo@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Encomende as suas flores",
        "contact_p": "Ligue ou envie um e-mail para encomendar o arranjo de noiva ou a ornamentação de uma cerimónia.",
        "cta_h": "Encomende as suas flores",
        "cta_p": "Ligue ou envie um e-mail para encomendar o arranjo de noiva ou a ornamentação de uma cerimónia.",
        "photo": {"src": "https://images.pexels.com/photos/30190411/pexels-photo-30190411.jpeg", "focus": "60% 50%",
                  "alt": "Ramo de noiva com rosas e alstroemérias (fotografia ilustrativa)",
                  "author": "Bruno Mattos", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/elegant-bridal-bouquet-with-roses-and-alstroemeria-30190411/"},
        "sources": [("ficha Páginas Amarelas", PAI + "447053-alcina-p-silva-bernardo"),
                    ("FloristasPT", "https://floristaspt.com/florista-alcina/"),
                    ("DirectorioAmarelo", "https://www.directorioamarelo.pt/empresa/florista-alcina/")],
        "theme": {"hero": "#1d2920", "hero-art": "linear-gradient(135deg,#26382b 0%,#101812 100%)", "kicker": "#f7d6de",
                  "accent": "#e7a0b4", "accent-d": "#97385a", "accent-ink": "#25060f"},
    },
    {
        "slug": "a-gale-dos-manos",
        "checked": "11 de dezembro de 2026",
        "name": "A Galé dos Manos",
        "industry": "Restaurante tradicional",
        "area": "Benfica, Lisboa",
        "lead": "Cozinha tradicional portuguesa no Calhariz de Benfica, perto da estação de comboios de Benfica.",
        "about_eyebrow": "A casa",
        "about_h": "Cozinha tradicional portuguesa",
        "about": ["A Galé dos Manos é um restaurante tradicional na Estrada do Calhariz de Benfica, n.º 182, mesmo em frente ao largo do coreto do Calhariz Velho, perto da estação de comboios de Benfica.",
                  "Entre as especialidades da casa estão o bacalhau à lagareiro, a galinha de cabidela, o cozido à portuguesa e a caldeirada de peixe. Para saber os pratos do dia, basta ligar para o restaurante."],
        "menu_id": "ementa", "menu_nav": "Especialidades", "menu_eyebrow": "Especialidades", "menu_h": "Pratos da casa",
        "menu": [("fork", "Bacalhau à lagareiro", "Bacalhau assado com azeite e batata a murro."),
                 ("fork", "Galinha de cabidela", "Receita tradicional portuguesa."),
                 ("fork", "Cozido à portuguesa", "Carnes, enchidos e legumes cozidos."),
                 ("fork", "Caldeirada de peixe", "Peixe e batata em caldeirada."),
                 ("fork", "Arroz de pato", "Feito no forno."),
                 ("spark", "Carne mirandesa", "Sempre na ementa.")],
        "menu_note": "Especialidades referidas em guias públicos (All About Portugal, Time Out Lisboa). Ementa, pratos do dia e preços a acrescentar com o restaurante.",
        "address": "Estrada do Calhariz de Benfica 182, Lisboa",
        "address_short": "Estr. do Calhariz de Benfica 182",
        "maps_q": "A Galé dos Manos, Estrada do Calhariz de Benfica 182, Lisboa",
        "phones": ["217 742 817"],
        "email": "agaledosmanos@gmail.com",
        "cta_label": "Ligar para o restaurante",
        "contact_eyebrow": "Contacto",
        "contact_h": "Ligue para o restaurante",
        "contact_p": "Ligue para saber os pratos do dia ou combinar a sua visita.",
        "cta_h": "Ligue para o restaurante",
        "cta_p": "Ligue para saber os pratos do dia ou combinar a sua visita.",
        "photo": {"src": "https://images.pexels.com/photos/8507672/pexels-photo-8507672.jpeg", "focus": "60% 55%",
                  "alt": "Prato de comida e copo de vinho numa mesa de restaurante (fotografia ilustrativa)",
                  "author": "Kampus Production", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/a-glass-of-wine-near-the-ceramic-plate-with-food-8507672/"},
        "sources": [("All About Portugal", "https://www.allaboutportugal.pt/pt/lisboa/restaurantes/a-gale-dos-manos"),
                    ("Hoje Há Cozido", "https://hojehacozido.com/restaurantes/a-gale-dos-manos/"),
                    ("Time Out Lisboa", "https://www.timeout.pt/lisboa/pt/restaurantes/gale-dos-manos")],
        "theme": {"hero": "#2b1418", "hero-art": "linear-gradient(135deg,#3c1c22 0%,#1a0b0e 100%)", "kicker": "#f5d3a3",
                  "accent": "#e2a65a", "accent-d": "#8c4f14", "accent-ink": "#1f0f02"},
    },
    {
        "slug": "rolo-barbershop",
        "checked": "11 de dezembro de 2026",
        "name": "Rolo Barbershop",
        "industry": "Barbearia",
        "area": "Ramada, Odivelas",
        "lead": "Barbearia emblemática na Ramada – cabelo e unhas, na Rua Comandante Sacadura Cabral.",
        "about_eyebrow": "A barbearia",
        "about_h": "Uma barbearia emblemática na Ramada",
        "quote": "Ganhou uma nova vida e tornou-se um local de referência na freguesia.",
        "about": ["A Rolo Barbershop é uma barbearia emblemática na Ramada, que ganhou uma nova vida e se tornou um local de referência na freguesia.",
                  "Fica na Rua Comandante Sacadura Cabral, n.º 10, e trata de cabelo e unhas. Para marcar, basta ligar ou enviar mensagem por WhatsApp."],
        "menu_id": "servicos", "menu_nav": "Serviços", "menu_eyebrow": "Serviços", "menu_h": "O que encontra",
        "menu": [("scissors", "Cabelo", "Cortes masculinos, incluindo fades."),
                 ("spark", "Unhas", "Serviço de unhas na barbearia."),
                 ("chat", "Marcações", "Por telefone, WhatsApp, Instagram ou Facebook.")],
        "menu_note": "Serviços referidos pela própria barbearia. Lista detalhada e preços a acrescentar com a casa.",
        "address": "Rua Comandante Sacadura Cabral 10, Loja Dto, 2620-287 Ramada",
        "address_short": "R. Cmte. Sacadura Cabral 10",
        "maps_q": "Rua Comandante Sacadura Cabral 10, 2620-287 Ramada",
        "phones": ["911 770 791"],
        "whatsapp": "911 770 791",
        "email": "rolobarbers@gmail.com",
        "cta_label": "Ligar para marcar",
        "contact_eyebrow": "Marcações",
        "contact_h": "Marque o seu corte",
        "contact_p": "Ligue ou envie mensagem por WhatsApp e combine o dia e a hora que lhe dão mais jeito.",
        "cta_h": "Marque o seu corte",
        "cta_p": "Ligue ou envie mensagem por WhatsApp e combine o dia e a hora que lhe dão mais jeito.",
        "photo": {"src": "https://images.pexels.com/photos/10775080/pexels-photo-10775080.jpeg", "focus": "40% 40%",
                  "alt": "Barbeiro a cortar cabelo com máquina, em grande plano (fotografia ilustrativa)",
                  "author": "Vitaly Gorbachev", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/close-up-of-a-barber-work-10775080/"},
        "sources": [("ficha Páginas Amarelas", PAI + "431452-rolo-barbershop"),
                    ("Brownbook", "https://www.brownbook.net/business/50504272/rolo-barbershop"),
                    ("página LinkedIn da barbearia", "https://www.linkedin.com/company/rolobarbershop")],
        "theme": {"hero": "#16181c", "hero-art": "linear-gradient(135deg,#22252b 0%,#0c0d10 100%)", "kicker": "#f2c9a0",
                  "accent": "#e8705f", "accent-d": "#a3291c", "accent-ink": "#230603"},
    },
    {
        "slug": "a-ribeirinha-de-alcantara",
        "checked": "11 de dezembro de 2026",
        "name": "A Ribeirinha de Alcântara",
        "industry": "Restaurante · cozinha portuguesa",
        "area": "Alcântara, Lisboa",
        "lead": "Cozinha tradicional portuguesa, caseira, na Rua Gilberto Rola, em Alcântara – ao almoço, ao jantar ou para levar.",
        "about_eyebrow": "A casa",
        "about_h": "Cozinha caseira portuguesa",
        "about": ["A Ribeirinha de Alcântara é um restaurante de cozinha tradicional portuguesa na Rua Gilberto Rola, n.º 46, em Alcântara.",
                  "Serve almoço e jantar, prepara comida para levar e faz serviço de catering para festas privadas. Para reservar mesa ou encomendar, basta ligar para o restaurante."],
        "menu_id": "servicos", "menu_nav": "Serviços", "menu_eyebrow": "Na Ribeirinha", "menu_h": "O que encontra",
        "menu": [("fork", "Cozinha portuguesa", "Pratos tradicionais, de cozinha caseira."),
                 ("bag", "Take away", "Encomende e leve para casa."),
                 ("spark", "Catering", "Serviço para festas privadas."),
                 ("card", "Dinheiro e cartão", "Pague em dinheiro ou com cartão de débito.")],
        "menu_note": "Serviços indicados pelo próprio restaurante. Ementa, pratos do dia e preços a acrescentar com a casa.",
        "address": "Rua Gilberto Rola 46, 1350-156 Lisboa",
        "address_short": "Rua Gilberto Rola 46",
        "maps_q": "A Ribeirinha de Alcântara, Rua Gilberto Rola 46, 1350-156 Lisboa",
        "phones": ["213 974 893"],
        "email": "ribeirinhadealcantara@gmail.com",
        "cta_label": "Ligar para reservar",
        "contact_eyebrow": "Reservas",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue para reservar mesa, encomendar comida para levar ou pedir o serviço de catering.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para reservar mesa, encomendar comida para levar ou pedir o serviço de catering.",
        "photo": {"src": "https://images.pexels.com/photos/960840/pexels-photo-960840.jpeg", "focus": "40% 55%",
                  "alt": "Carnes grelhadas numa tábua de madeira, com acompanhamentos (fotografia ilustrativa)",
                  "author": "Kaysha", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/two-cooked-meats-960840/"},
        "sources": [("página do restaurante (eatbu)", "https://aribeirinhadealcantara.eatbu.com/?lang=pt"),
                    ("Cylex", "https://www.cylex.pt/lisboa/ribeirinha-de-alc%c3%a2ntara-178994.html"),
                    ("Mapich", "https://pt.mapich.com/lisboa/77436")],
        "theme": {"hero": "#13232b", "hero-art": "linear-gradient(135deg,#1b313b 0%,#0a1418 100%)", "kicker": "#f3d9a4",
                  "accent": "#e9b45c", "accent-d": "#875310", "accent-ink": "#1f1202"},
    },
    {
        "slug": "encontros-do-grao-coffee",
        "checked": "11 de dezembro de 2026",
        "name": "Encontros do Grão Coffee",
        "industry": "Café · pastelaria",
        "area": "Almada",
        "lead": "Café e pastelaria na Rua da Liberdade, em Almada – com bolos por encomenda para os seus dias especiais.",
        "about_eyebrow": "A casa",
        "about_h": "Café, pastelaria e bolos por encomenda",
        "about": ["O Encontros do Grão Coffee é um café e pastelaria na Rua da Liberdade, n.º 56-C/D, em Almada.",
                  "Além do café e da pastelaria, faz bolos por encomenda – como um bolo de mel e canela para um aniversário – e vai lançando novidades, como a bola de Berlim de alfarroba. Para encomendar, basta ligar ou enviar um e-mail."],
        "menu_id": "produtos", "menu_nav": "Produtos", "menu_eyebrow": "No balcão", "menu_h": "O que encontra",
        "menu": [("cup", "Café", "Para começar bem o dia."),
                 ("spark", "Pastelaria", "Bolos e pastelaria."),
                 ("check", "Bolos por encomenda", "Para aniversários e outras ocasiões."),
                 ("spark", "Novidades da casa", "Como a bola de Berlim de alfarroba.")],
        "menu_note": "Produtos referidos pela própria casa nas suas publicações. Lista completa e preços a acrescentar com o café.",
        "address": "Rua da Liberdade 56-C/D, Almada",
        "address_short": "Rua da Liberdade 56-C/D",
        "maps_q": "Encontros do Grão Coffee, Rua da Liberdade 56C, Almada",
        "phones": ["265 413 875"],
        "email": "encontrosdograo.coffee@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Encomende o seu bolo",
        "contact_p": "Ligue ou envie um e-mail para encomendar um bolo ou saber as novidades da casa.",
        "cta_h": "Encomende o seu bolo",
        "cta_p": "Ligue ou envie um e-mail para encomendar um bolo ou saber as novidades da casa.",
        "photo": {"src": "https://images.pexels.com/photos/34315407/pexels-photo-34315407.jpeg", "focus": "50% 50%",
                  "alt": "Café e pastel de nata sobre uma tábua de madeira (fotografia ilustrativa)",
                  "author": "Travel with Lenses", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/coffee-and-pastel-de-nata-on-wooden-board-34315407/"},
        "sources": [("ficha Páginas Amarelas", PAI + "327007-encontros-do-grao-coffee-unipessoal-lda"),
                    ("publicações da casa no Facebook (Foodyas)", "https://www.foodyas.com/PT/Almada/991338400908813/Encontros-do-gr%C3%A3o-coffee"),
                    ("Cylex", "https://www.cylex.pt/almada/encontros-do-gr%c3%a3o-coffee-96662.html")],
        "theme": {"hero": "#241913", "hero-art": "linear-gradient(135deg,#33241b 0%,#140d09 100%)", "kicker": "#f6dcb0",
                  "accent": "#e6ad62", "accent-d": "#8a5214", "accent-ink": "#201103"},
    },
    {
        "slug": "churrasqueira-carlos-dos-frangos",
        "checked": "11 de dezembro de 2026",
        "name": "Churrasqueira Carlos dos Frangos",
        "industry": "Churrasqueira · take away",
        "area": "Almada",
        "lead": "Frango no churrasco para levar, na Rua de Olivença, em Almada.",
        "about_eyebrow": "A churrasqueira",
        "about_h": "Frango no churrasco, para levar",
        "about": ["A Churrasqueira Carlos dos Frangos fica na Rua de Olivença, n.º 8-C, em Almada.",
                  "É uma churrasqueira de take away: ligue antes, encomende o seu frango e passe para o levantar."],
        "menu_id": "ementa", "menu_nav": "Ementa", "menu_eyebrow": "Na brasa", "menu_h": "O que encontra",
        "menu": [("fork", "Frango no churrasco", "A especialidade que dá nome à casa."),
                 ("bag", "Take away", "Encomende e leve para casa."),
                 ("phone", "Encomendas por telefone", "Ligue e combine a hora de levantamento.")],
        "menu_note": "Informação de guias públicos. Ementa completa, acompanhamentos e preços a acrescentar com a churrasqueira.",
        "address": "Rua de Olivença 8-C, 2800-183 Almada",
        "address_short": "Rua de Olivença 8-C",
        "maps_q": "Carlos dos Frangos, Rua de Olivença 8C, 2800-183 Almada",
        "phones": ["212 751 872"],
        "email": "churrasqueiracarlosdosfrangos@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Encomende o seu frango",
        "contact_p": "Ligue para encomendar e combinar a hora a que passa para levantar.",
        "cta_h": "Encomende o seu frango",
        "cta_p": "Ligue para encomendar e combinar a hora a que passa para levantar.",
        "photo": {"src": "https://images.pexels.com/photos/7900353/pexels-photo-7900353.jpeg", "focus": "50% 55%",
                  "alt": "Frango inteiro a assar na grelha (fotografia ilustrativa)",
                  "author": "Conny Querales", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/whole-chicken-on-grill-7900353/"},
        "sources": [("ficha Páginas Amarelas", PAI + "465588-churrasqueira-carlos-dos-frangos-lda"),
                    ("Cylex", "https://www.cylex.pt/almada/carlos-dos-frangos-104213.html"),
                    ("lojasehorarios.com.pt", "https://www.lojasehorarios.com.pt/churrasqueira-carlos-dos-frangos-lda/almada/c-58637ac332cff589d81a9609")],
        "theme": {"hero": "#2a1309", "hero-art": "linear-gradient(135deg,#3b1c0e 0%,#180a04 100%)", "kicker": "#ffd9a1",
                  "accent": "#f0a04a", "accent-d": "#9a4c0c", "accent-ink": "#231002"},
    },
    {
        "slug": "praceta-21",
        "checked": "11 de dezembro de 2026",
        "name": "Praceta 21",
        "industry": "Barbearia",
        "area": "Rio de Mouro, Sintra",
        "lead": "Barbearia na Praceta António Gedeão, em Rio de Mouro – corte de cabelo e barba, com marcação por telefone ou WhatsApp.",
        "about_eyebrow": "A barbearia",
        "about_h": "Corte e barba em Rio de Mouro",
        "about": ["A Praceta 21 é uma barbearia na Praceta António Gedeão, n.º 21-C, em Rio de Mouro.",
                  "Trata do corte de cabelo e da barba. Para marcar, basta ligar ou enviar mensagem por WhatsApp."],
        "menu_id": "servicos", "menu_nav": "Serviços", "menu_eyebrow": "Serviços", "menu_h": "O que encontra",
        "menu": [("scissors", "Corte de cabelo", "Cortes masculinos."),
                 ("spark", "Barba", "Aparar e cuidar da barba."),
                 ("chat", "Marcações", "Por telefone ou WhatsApp.")],
        "menu_note": "Serviços de barbearia indicados em diretórios públicos. Lista detalhada e preços a acrescentar com a casa.",
        "address": "Praceta António Gedeão 21-C, 2635-002 Rio de Mouro",
        "address_short": "Pct. António Gedeão 21-C",
        "maps_q": "Praceta21, Praceta António Gedeão 21C, 2635-002 Rio de Mouro",
        "phones": ["931 963 663"],
        "whatsapp": "931 963 663",
        "email": "praceta21@gmail.com",
        "cta_label": "Ligar para marcar",
        "contact_eyebrow": "Marcações",
        "contact_h": "Marque o seu corte",
        "contact_p": "Ligue ou envie mensagem por WhatsApp e combine o dia e a hora que lhe dão mais jeito.",
        "cta_h": "Marque o seu corte",
        "cta_p": "Ligue ou envie mensagem por WhatsApp e combine o dia e a hora que lhe dão mais jeito.",
        "photo": {"src": "https://images.pexels.com/photos/7518727/pexels-photo-7518727.jpeg", "focus": "55% 40%",
                  "alt": "Barbeiro a aparar a barba de um cliente (fotografia ilustrativa)",
                  "author": "Pavel Danilyuk", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/photo-of-a-barber-shaving-a-man-s-beard-7518727/"},
        "sources": [("ficha Páginas Amarelas", PAI + "325737-praceta-21"),
                    ("Fresha", "https://www.fresha.com/lvp/praceta21-praceta-antonio-gedeao-rio-de-mouro-oo5qkP"),
                    ("Guia Empresas", "https://guiaempresas.pt/barbearia/sintra/praceta21/")],
        "theme": {"hero": "#141a22", "hero-art": "linear-gradient(135deg,#1e2733 0%,#0a0d12 100%)", "kicker": "#cfe0f2",
                  "accent": "#6fb3e8", "accent-d": "#1d5c8f", "accent-ink": "#04121f"},
    },
    {
        "slug": "pastelaria-manaus",
        "checked": "12 de dezembro de 2026",
        "name": "Pastelaria e Confeitaria Manaus",
        "industry": "Pastelaria e confeitaria",
        "area": "Alcântara, Lisboa",
        "lead": "Pastelaria e confeitaria na Rua do Sacramento a Alcântara – café, pastelaria e take-away.",
        "about_eyebrow": "A casa",
        "about_h": "Café, pastelaria e confeitaria em Alcântara",
        "quote": "O ponto de encontro para um café ou uma pausa com a família e os amigos.",
        "about": ["A Pastelaria e Confeitaria Manaus fica na Rua do Sacramento a Alcântara, n.º 54, em Lisboa. É um café e pastelaria onde pode fazer uma refeição ligeira ou beber um café com calma.",
                  "Pode levar as especialidades da casa para fora e, com bom tempo, usufruir do espaço exterior. Para festas privadas e casamentos, a casa também faz serviço de catering."],
        "menu_id": "casa", "menu_nav": "A casa", "menu_eyebrow": "Na casa", "menu_h": "Café, pastelaria e mais",
        "menu": [("cup", "Café e refeições ligeiras", "Um café bem tirado e refeições ligeiras."),
                 ("bag", "Take-away", "Leve as especialidades da casa para fora."),
                 ("spark", "Espaço exterior", "Mesas no exterior, com bom tempo."),
                 ("check", "Catering e casamentos", "Serviço de catering para festas privadas e casamentos.")],
        "menu_note": "Serviços referidos na página da própria casa (eatbu). Produtos de pastelaria e confeitaria a acrescentar com a pastelaria.",
        "features": [("bag", "Take-away"), ("card", "Dinheiro e cartão de débito")],
        "address": "Rua do Sacramento a Alcântara 54, 1350-279 Lisboa",
        "address_short": "Rua do Sacramento a Alcântara 54",
        "maps_q": "Rua do Sacramento a Alcântara 54, 1350-279 Lisboa",
        "phones": ["213 960 075"],
        "cta_label": "Ligar para a pastelaria",
        "contact_eyebrow": "Contacto",
        "contact_h": "Fale com a pastelaria",
        "contact_p": "Ligue para a pastelaria para encomendas, catering ou para combinar a sua festa.",
        "cta_h": "Fale com a pastelaria",
        "cta_p": "Ligue para a pastelaria para encomendas, catering ou para combinar a sua festa.",
        "photo": {"src": "https://images.pexels.com/photos/5656745/pexels-photo-5656745.jpeg", "focus": "50% 50%",
                  "alt": "Pastelaria variada exposta num café (fotografia ilustrativa)",
                  "author": "Julia Volk", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/pastries-in-a-restaurant-5656745/"},
        "sources": [("ficha Páginas Amarelas", PAI + "291369-pastelaria-e-confeitaria-manaus-lda"),
                    ("página da casa (eatbu)", "https://manaus.eatbu.com/?lang=pt"),
                    ("Mygon", "https://www.mygon.com/pt/loja/7285/pastelaria-manaus")],
        "theme": {"hero": "#2b1a14", "hero-art": "linear-gradient(135deg,#3d2419 0%,#190e0a 100%)", "kicker": "#f8dcc4",
                  "accent": "#eba26b", "accent-d": "#8f4a1c", "accent-ink": "#220f04"},
    },
    {
        "slug": "segredos-de-goa",
        "checked": "12 de dezembro de 2026",
        "name": "Segredos de Goa",
        "industry": "Restaurante goês e indiano",
        "area": "Campo de Ourique, Lisboa",
        "lead": "Especialidades de Goa e da cozinha indiana, com opções vegetarianas e veganas, na Rua Tenente Ferreira Durão.",
        "about_eyebrow": "O restaurante",
        "about_h": "Especialidades de Goa em Campo de Ourique",
        "quote": "Venham deliciar-se com as melhores especialidades culinárias de Goa.",
        "about": ["O Segredos de Goa fica na Rua Tenente Ferreira Durão, n.º 62 C, em Campo de Ourique, e serve especialidades da cozinha indiana e de Goa para almoço e jantar.",
                  "A casa tem opções vegetarianas e veganas, e também opções sem lactose. Com bom tempo, pode ficar no espaço exterior. Para reservar mesa ou pedir catering, ligue para o restaurante."],
        "menu_id": "ementa", "menu_nav": "Ementa", "menu_eyebrow": "Na mesa", "menu_h": "Sabores de Goa",
        "menu": [("fork", "Entradas, peixe e marisco", "Entradas e pratos de peixe e marisco."),
                 ("fork", "Pratos de carne", "Pratos de carne da cozinha de Goa."),
                 ("spark", "Pratos vegan", "Opções vegetarianas e veganas."),
                 ("bag", "Take-away e catering", "Para levar, e serviço de catering.")],
        "menu_note": "Categorias da ementa indicadas na ficha do restaurante. Pratos, bebidas e preços a acrescentar com o restaurante.",
        "features": [("bag", "Take-away"), ("wifi", "Wi-Fi grátis"), ("spark", "Esplanada")],
        "address": "Rua Tenente Ferreira Durão 62 C, Campo de Ourique, Lisboa",
        "address_short": "Rua Tenente Ferreira Durão 62 C",
        "maps_q": "Segredos de Goa, Rua Tenente Ferreira Durão 62 C, Lisboa",
        "phones": ["914 174 534"],
        "whatsapp": "914 174 534",
        "email": "segredosdegoa@gmail.com",
        "cta_label": "Ligar para reservar",
        "contact_eyebrow": "Reservas",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue ou envie mensagem por WhatsApp para reservar a sua mesa ou pedir catering.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue ou envie mensagem por WhatsApp para reservar a sua mesa ou pedir catering.",
        "photo": {"src": "https://images.pexels.com/photos/10508207/pexels-photo-10508207.jpeg", "focus": "50% 50%",
                  "alt": "Taças com caril e outros pratos indianos numa mesa de madeira (fotografia ilustrativa)",
                  "author": "Alberta Studios", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/bowls-of-mouth-watering-indian-food-on-a-wooden-table-10508207/"},
        "sources": [("ficha Páginas Amarelas", PAI + "432817-restaurante-segredos-de-goa"),
                    ("página da casa (eatbu)", "https://segredosdegoacampodeourique.eatbu.com/?lang=pt")],
        "theme": {"hero": "#2a120f", "hero-art": "linear-gradient(135deg,#3f1a14 0%,#170805 100%)", "kicker": "#ffd9a0",
                  "accent": "#f0a533", "accent-d": "#9a5a05", "accent-ink": "#241403"},
    },
    {
        "slug": "pastelaria-saga",
        "checked": "13 de dezembro de 2026",
        "name": "Pastelaria Saga",
        "industry": "Pastelaria e café",
        "area": "Graça, Lisboa",
        "lead": "Café e pastelaria no Largo da Graça – pão fresco, pastéis variados, pequeno-almoço e almoço, também para levar.",
        "about_eyebrow": "A casa",
        "about_h": "Café e pastelaria no Largo da Graça",
        "quote": "O sítio certo para se encontrar com amigos ou com a família, ou simplesmente para ler um bom livro sem pressas.",
        "about": ["A Pastelaria Saga fica no Largo da Graça, n.º 134, em Lisboa. É um café e pastelaria acolhedor para um café, um pequeno-almoço ou um almoço sem pressas.",
                  "Não é preciso reservar mesa: basta aparecer. As especialidades da casa também podem ser levadas para fora e, para festas e eventos, a casa faz serviço de catering."],
        "menu_id": "casa", "menu_nav": "A casa", "menu_eyebrow": "Na casa", "menu_h": "Café, pastelaria e mais",
        "menu": [("cup", "Café e bebidas", "Café, um copo de vinho ou uma cerveja fresca."),
                 ("spark", "Pastéis e sobremesas", "Pastéis variados e sobremesas para uma pausa."),
                 ("fork", "Pequeno-almoço e almoço", "Pão fresco e iguarias portuguesas preparadas na hora."),
                 ("bag", "Take-away e catering", "Especialidades para levar e serviço de catering.")],
        "menu_note": "Oferta descrita na página da própria casa (eatbu). Produtos e preços a acrescentar com a pastelaria.",
        "features": [("wifi", "Wi-Fi grátis"), ("snow", "Ar condicionado"), ("card", "Dinheiro e cartão de débito")],
        "address": "Largo da Graça 134, Lisboa",
        "address_short": "Largo da Graça 134",
        "maps_q": "Largo da Graça 134, Lisboa",
        "phones": ["218 868 803"],
        "email": "saga.pastelaria@gmail.com",
        "cta_label": "Ligar para a pastelaria",
        "contact_eyebrow": "Contacto",
        "contact_h": "Fale com a pastelaria",
        "contact_p": "Ligue para a pastelaria para encomendas, pedidos para levar ou catering.",
        "cta_h": "Fale com a pastelaria",
        "cta_p": "Ligue para a pastelaria para encomendas, pedidos para levar ou catering.",
        "photo": {"src": "https://images.pexels.com/photos/37382225/pexels-photo-37382225.jpeg", "focus": "50% 50%",
                  "alt": "Pastéis de nata acabados de fazer, expostos num balcão (fotografia ilustrativa)",
                  "author": "basunga visual", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/delicious-portuguese-pasteis-de-nata-on-display-37382225/"},
        "sources": [("ficha Páginas Amarelas", PAI + "355415-pastelaria-saga"),
                    ("página da casa (eatbu)", "https://pastelariasaga.eatbu.com/?lang=pt"),
                    ("Apple Maps", "https://maps.apple.com/place?place-id=I59CE7EFA6806CED")],
        "theme": {"hero": "#2a1d12", "hero-art": "linear-gradient(135deg,#3e2a17 0%,#170f08 100%)", "kicker": "#ffe3b0",
                  "accent": "#e9b04f", "accent-d": "#8a5a0c", "accent-ink": "#231503"},
    },
    {
        "slug": "churrasqueira-o-reis",
        "checked": "13 de dezembro de 2026",
        "name": "Churrasqueira O Reis",
        "industry": "Churrasqueira e take-away",
        "area": "Linda-a-Velha, Oeiras",
        "lead": "Frango assado, picanha e lagareiros para levar, na Rua Vasco da Gama em Linda-a-Velha.",
        "about_eyebrow": "A casa",
        "about_h": "Uma churrasqueira só de take-away",
        "quote": "As nossas especialidades são frango assado, picanha, bacalhau à lagareiro e choco à lagareiro.",
        "about": ["A Churrasqueira O Reis de Linda-a-Velha fica na Rua Vasco da Gama, n.º 13. É uma churrasqueira só de take-away: não tem serviço de mesas e a comida é para levar.",
                  "Trabalha com grelhados, comidas prontas, acompanhamentos, saladas, pão, bebidas e sobremesas. Para encomendar, ligue para a churrasqueira e levante a encomenda à hora combinada."],
        "menu_id": "ementa", "menu_nav": "Ementa", "menu_eyebrow": "Especialidades", "menu_h": "Grelhados para levar",
        "menu": [("fork", "Frango assado", "Uma das especialidades da casa."),
                 ("fork", "Picanha", "Grelhada, outra especialidade da casa."),
                 ("fork", "Bacalhau e choco à lagareiro", "As especialidades de peixe da casa."),
                 ("bag", "Comidas prontas", "Acompanhamentos, saladas, pão, bebidas e sobremesas.")],
        "menu_note": "Especialidades e oferta descritas pela própria casa na ficha Páginas Amarelas. Pratos do dia e preços a acrescentar com a churrasqueira.",
        "features": [("bag", "Só take-away"), ("card", "MB WAY, Multibanco, Visa e dinheiro")],
        "hours": [None, [("11:00", "14:30"), ("18:00", "21:30")]] + [[("11:00", "14:30"), ("18:00", "21:00")]] * 4 + [[("11:00", "14:30")]],
        "hours_live": True,
        "hours_note": "Horário publicado pela casa (a ficha Páginas Amarelas e o perfil do local coincidem).",
        "address": "Rua Vasco da Gama 13, 2795-191 Linda-a-Velha",
        "address_short": "Rua Vasco da Gama 13",
        "maps_q": "Rua Vasco da Gama 13, 2795-191 Linda-a-Velha",
        "phones": ["214 192 808"],
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Encomende por telefone",
        "contact_p": "Ligue para a churrasqueira, faça a sua encomenda e levante-a à hora combinada.",
        "cta_h": "Encomende por telefone",
        "cta_p": "Ligue para a churrasqueira, faça a sua encomenda e levante-a à hora combinada.",
        "photo": {"src": "https://images.pexels.com/photos/13458086/pexels-photo-13458086.jpeg", "focus": "50% 50%",
                  "alt": "Frangos assados num grelhador (fotografia ilustrativa)",
                  "author": "SMAT MARKETING", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/roasted-chicken-13458086/"},
        "sources": [("ficha Páginas Amarelas", PAI + "580628-churrasqueira-o-reis-de-linda-a-velha"),
                    ("perfil do local (exa.ai)", "https://exa.ai/library/place/9lybwz89f7z")],
        "theme": {"hero": "#1d1410", "hero-art": "linear-gradient(135deg,#3a1e12 0%,#120a07 100%)", "kicker": "#ffd2a8",
                  "accent": "#f2843a", "accent-d": "#a3460c", "accent-ink": "#2a1003"},
    },
    {
        "slug": "cafetaria-perola-da-venda-nova",
        "checked": "13 de dezembro de 2026",
        "name": "Cafetaria Pérola da Venda Nova",
        "industry": "Café e cafetaria",
        "area": "Venda Nova, Amadora",
        "lead": "Café bem feito, bolos, tapas e sanduíches na Venda Nova – do pequeno-almoço ao jantar, também para levar.",
        "about_eyebrow": "O café",
        "about_h": "Um café de bairro na Venda Nova",
        "quote": "Damos-lhe as boas-vindas ao nosso café, onde terá à sua espera café bem feito e refeições ligeiras.",
        "about": ["A Cafetaria Pérola da Venda Nova fica na Rua Vice-Almirante Azevedo Coutinho, n.º 17-D, na Venda Nova, Amadora. Serve pequeno-almoço, almoço e jantar, com especialidades da cozinha portuguesa.",
                  "Com bom tempo, pode ficar no terraço; o espaço interior é climatizado e de fácil acesso. Os pratos da casa também podem ser levados para fora."],
        "menu_id": "casa", "menu_nav": "Na mesa", "menu_eyebrow": "Na mesa", "menu_h": "Do pequeno-almoço ao jantar",
        "menu": [("cup", "Café e bebidas", "Café bem feito, cerveja fresca e bebidas sem álcool."),
                 ("spark", "Bolos e gelados", "Bolos e gelados para uma pausa."),
                 ("fork", "Tapas e sanduíches", "Petiscos e sanduíches da cozinha portuguesa."),
                 ("bag", "Para levar", "Os pratos da casa também são para levar.")],
        "menu_note": "Oferta descrita na página da própria casa (eatbu). Pratos e preços a acrescentar com o café.",
        "features": [("spark", "Terraço"), ("access", "Acesso fácil"), ("snow", "Ar condicionado"), ("wifi", "Wi-Fi grátis"), ("card", "Pagamento em dinheiro")],
        "address": "Rua Vice-Almirante Azevedo Coutinho 17-D, Venda Nova, 2700-843 Amadora",
        "address_short": "Rua Vice-Alm. Azevedo Coutinho 17-D",
        "maps_q": "Rua Vice-Almirante Azevedo Coutinho 17-D, 2700-843 Amadora",
        "phones": ["214 991 490"],
        "email": "peroladvendanova@gmail.com",
        "cta_label": "Ligar para o café",
        "contact_eyebrow": "Contacto",
        "contact_h": "Fale com o café",
        "contact_p": "Ligue para o café para pedidos para levar ou para saber mais.",
        "cta_h": "Fale com o café",
        "cta_p": "Ligue para o café para pedidos para levar ou para saber mais.",
        "photo": {"src": "https://images.pexels.com/photos/31145166/pexels-photo-31145166.jpeg", "focus": "50% 50%",
                  "alt": "Cafés e tostas numa mesa de madeira (fotografia ilustrativa)",
                  "author": "Letícia Alvares", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/cozy-breakfast-setting-with-coffee-and-toast-31145166/"},
        "sources": [("ficha Páginas Amarelas", PAI + "133364-cafetaria-perola-da-venda-nova"),
                    ("página da casa (eatbu)", "https://peroladavendanova.eatbu.com/?lang=pt")],
        "theme": {"hero": "#14232a", "hero-art": "linear-gradient(135deg,#1f3a44 0%,#0b1519 100%)", "kicker": "#d6efe9",
                  "accent": "#7cc9b8", "accent-d": "#2b7466", "accent-ink": "#06201a"},
    },
    {
        "slug": "conceito-da-carne",
        "checked": "13 de dezembro de 2026",
        "name": "Conceito da Carne",
        "industry": "Talho e mercearia",
        "area": "Lisboa",
        "lead": "Talho, charcutaria, mercearia, peixaria de congelados e garrafeira na Avenida Sérgio Vieira de Mello – com entregas ao domicílio.",
        "about_eyebrow": "A loja",
        "about_h": "Talho, mercearia e garrafeira num só sítio",
        "about": ["O Conceito da Carne fica na Avenida Sérgio Vieira de Mello, n.º 19 A, em Lisboa. Junta talho, charcutaria, mercearia tradicional, peixaria de congelados e garrafeira na mesma loja.",
                  "A loja aceita encomendas e faz entregas ao domicílio. Para encomendar, ligue ou envie mensagem por WhatsApp."],
        "menu_id": "loja", "menu_nav": "A loja", "menu_eyebrow": "Na loja", "menu_h": "Carne de qualidade e mais",
        "menu": [("fork", "Talho", "Carne de vaca e de porco, incluindo carne maturada."),
                 ("check", "Charcutaria e queijaria", "Charcutaria e queijos para a sua mesa."),
                 ("bag", "Mercearia e garrafeira", "Mercearia tradicional e garrafeira."),
                 ("snow", "Peixaria (congelados)", "Peixe congelado, na mesma loja.")],
        "menu_note": "Secções e produtos indicados pela própria loja nas fichas Páginas Amarelas e Cylex. Produtos e preços a acrescentar com a loja.",
        "features": [("bag", "Entregas ao domicílio"), ("check", "Aceita encomendas"), ("card", "Cartão, MB WAY, Multibanco e dinheiro")],
        "hours": [[("08:00", "13:30"), ("15:00", "19:00")]] * 6 + [None],
        "hours_live": True,
        "hours_note": "Horário publicado pela loja (as fichas Páginas Amarelas, Cylex e opendi coincidem).",
        "address": "Avenida Sérgio Vieira de Mello 19 A, 1750-450 Lisboa",
        "address_short": "Av. Sérgio Vieira de Mello 19 A",
        "maps_q": "Avenida Sérgio Vieira de Mello 19 A, 1750-450 Lisboa",
        "phones": ["914 304 130", "219 336 414"],
        "whatsapp": "914 304 130",
        "email": "conceitodcarne@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Faça a sua encomenda",
        "contact_p": "Ligue ou envie mensagem por WhatsApp para encomendar e combinar a entrega ao domicílio.",
        "cta_h": "Faça a sua encomenda",
        "cta_p": "Ligue ou envie mensagem por WhatsApp para encomendar e combinar a entrega ao domicílio.",
        "photo": {"src": "https://images.pexels.com/photos/8444102/pexels-photo-8444102.jpeg", "focus": "50% 50%",
                  "alt": "Vários cortes de carne crua num expositor (fotografia ilustrativa)",
                  "author": "Rickie-Tom Schünemann", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/raw-meat-on-brown-wooden-tray-8444102/"},
        "sources": [("ficha Páginas Amarelas", PAI + "534257-conceito-da-carne"),
                    ("Cylex", "https://www.cylex.pt/lisboa/conceito-da-carne-103909.html"),
                    ("opendi", "https://www.opendi.pt/lisboa/90879.html")],
        "theme": {"hero": "#2a0f12", "hero-art": "linear-gradient(135deg,#45161b 0%,#16070a 100%)", "kicker": "#ffd6cf",
                  "accent": "#e5675a", "accent-d": "#9d2a20", "accent-ink": "#2a0705"},
    },
    {
        "slug": "feito-bife",
        "checked": "13 de dezembro de 2026",
        "name": "Feitó bife",
        "industry": "Restaurante de carnes",
        "area": "Linda-a-Velha, Oeiras",
        "lead": "Carnes à mesa, ao almoço e ao jantar, na Rua do Brasil em Linda-a-Velha – também para levar ou com entrega ao domicílio.",
        "about_eyebrow": "A casa",
        "about_h": "Um restaurante de carnes em Linda-a-Velha",
        "quote": "As melhores carnes em Linda-a-Velha.",
        "about": ["O Feitó bife é um restaurante de carnes na Rua do Brasil, n.º 27 B, em Linda-a-Velha (Oeiras). Serve almoços e jantares, com a carne no centro da mesa.",
                  "Recebe famílias, amigos e grupos, tem menus de grupo e aceita encomendas para take-away e entregas ao domicílio."],
        "menu_id": "casa", "menu_nav": "A casa", "menu_eyebrow": "Na mesa", "menu_h": "Carnes, almoços e jantares",
        "menu": [("fork", "Carnes", "A especialidade da casa."),
                 ("fork", "Almoço e jantar", "Refeições à mesa, ao almoço e ao jantar."),
                 ("check", "Menus de grupo", "Para famílias, amigos, grupos e refeições de negócios."),
                 ("bag", "Take-away e entregas", "Encomendas para levar e entregas ao domicílio.")],
        "menu_note": "Oferta descrita pela própria casa na ficha Páginas Amarelas. Pratos e preços a acrescentar com o restaurante.",
        "features": [("wifi", "Wi-Fi"), ("bag", "Take-away"), ("check", "Aceita encomendas")],
        "address": "Rua do Brasil 27 B, 2795-042 Linda-a-Velha",
        "address_short": "Rua do Brasil 27 B",
        "maps_q": "Rua do Brasil 27 B, 2795-042 Linda-a-Velha",
        "phones": ["915 368 797"],
        "whatsapp": "915 368 797",
        "cta_label": "Ligar para reservar",
        "contact_eyebrow": "Reservas",
        "contact_h": "Reserve ou encomende",
        "contact_p": "Ligue ou envie mensagem por WhatsApp para reservar mesa ou encomendar para levar.",
        "cta_h": "Reserve ou encomende",
        "cta_p": "Ligue ou envie mensagem por WhatsApp para reservar mesa ou encomendar para levar.",
        "photo": {"src": "https://images.pexels.com/photos/7712535/pexels-photo-7712535.jpeg", "focus": "50% 50%",
                  "alt": "Bife grelhado e fatiado numa tábua de madeira (fotografia ilustrativa)",
                  "author": "Emre Vonal", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/sliced-steak-on-a-wooden-chopping-board-7712535/"},
        "sources": [("ficha Páginas Amarelas", PAI + "419315-feito-bife"),
                    ("MyMenuWeb", "https://mymenuweb.com/por/restaurants/2100965/"),
                    ("opendi", "https://www.opendi.pt/linda-a-velha/89710.html")],
        "theme": {"hero": "#21120d", "hero-art": "linear-gradient(135deg,#3b1d12 0%,#140a06 100%)", "kicker": "#ffd9c2",
                  "accent": "#e0874f", "accent-d": "#9b4a17", "accent-ink": "#2b1004"},
    },
    {
        "slug": "grand-palace-hong-kong",
        "checked": "13 de dezembro de 2026",
        "name": "Grand Palace Hong-Kong",
        "industry": "Restaurante chinês",
        "area": "Praça do Chile, Lisboa",
        "lead": "Cozinha chinesa de inspiração cantonesa junto à Praça do Chile – ao almoço, ao jantar e para levar.",
        "about_eyebrow": "O restaurante",
        "about_h": "Cozinha chinesa junto à Praça do Chile",
        "quote": "Restaurante obrigatório para quem aprecia comida chinesa.",
        "about": ["O Grand Palace Hong-Kong, também conhecido como Grande Palácio Hong Kong, fica na Rua Pascoal de Melo, n.º 8-A, junto à Praça do Chile, em Lisboa. Serve cozinha chinesa ao almoço e ao jantar.",
                  "Recebe crianças, famílias, amigos e grupos e tem esplanada. A comida também pode ser levada para casa."],
        "menu_id": "casa", "menu_nav": "O restaurante", "menu_eyebrow": "Na mesa", "menu_h": "Cozinha chinesa e cantonesa",
        "menu": [("fork", "Cozinha chinesa", "A especialidade da casa, de inspiração cantonesa."),
                 ("fork", "Almoço e jantar", "Refeições à mesa, ao almoço e ao jantar."),
                 ("check", "Famílias e grupos", "Espaço adequado para crianças, famílias e grupos."),
                 ("bag", "Take-away", "A comida também pode ser levada para casa.")],
        "menu_note": "Oferta descrita pela própria casa na ficha Páginas Amarelas. Pratos e preços a acrescentar com o restaurante.",
        "features": [("spark", "Esplanada"), ("wifi", "Wi-Fi"), ("card", "Multibanco e dinheiro")],
        "address": "Rua Pascoal de Melo 8-A, Lisboa",
        "address_short": "Rua Pascoal de Melo 8-A",
        "maps_q": "Rua Pascoal de Melo 8-A, Lisboa",
        "phones": ["218 123 349"],
        "email": "ki-bom@hotmail.com",
        "cta_label": "Ligar para reservar",
        "contact_eyebrow": "Reservas",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue para o restaurante para reservar mesa ou encomendar para levar.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para o restaurante para reservar mesa ou encomendar para levar.",
        "photo": {"src": "https://images.pexels.com/photos/32393810/pexels-photo-32393810.jpeg", "focus": "50% 50%",
                  "alt": "Dim sum em cestos de bambu (fotografia ilustrativa)",
                  "author": "Change C.C", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/steamed-dim-sum-in-bamboo-steamers-32393810/"},
        "sources": [("ficha Páginas Amarelas", PAI + "84106-grand-palace-hong-kong"),
                    ("Time Out Lisboa", "https://www.timeout.pt/lisboa/pt/restaurantes/grande-palacio-hong-kong"),
                    ("perfil do local (exa.ai)", "https://exa.ai/library/place/gd0d3l0chj3")],
        "theme": {"hero": "#2a0d0d", "hero-art": "linear-gradient(135deg,#4a1414 0%,#160505 100%)", "kicker": "#ffe0a8",
                  "accent": "#e8b04a", "accent-d": "#8f5f0b", "accent-ink": "#261502"},
    },
    {
        "slug": "pastelaria-bago-d-amor",
        "checked": "13 de dezembro de 2026",
        "name": "Pastelaria Bago d'Amor",
        "industry": "Pastelaria e padaria",
        "area": "Algueirão-Mem Martins, Sintra",
        "lead": "Pastelaria e padaria na Rua António Silva, em Mem Martins – para o pequeno-almoço, um café ou uma sobremesa.",
        "about_eyebrow": "A pastelaria",
        "about_h": "Uma pastelaria de bairro em Mem Martins",
        "about": ["A Pastelaria Bago d'Amor fica na Rua António Silva, n.º 6, em Algueirão-Mem Martins (Sintra). É uma pastelaria e padaria onde pode tomar o pequeno-almoço, um café ou uma sobremesa.",
                  "Pode comer e beber no local, e a entrada é acessível a pessoas em cadeira de rodas."],
        "menu_id": "casa", "menu_nav": "Na casa", "menu_eyebrow": "Na casa", "menu_h": "Pastelaria, padaria e café",
        "menu": [("cup", "Café", "Para começar o dia ou para uma pausa."),
                 ("fork", "Pequeno-almoço", "Servido no local."),
                 ("spark", "Pastelaria e sobremesas", "Doces de pastelaria e confeitaria."),
                 ("check", "Para comer no local", "Pode comer e beber na pastelaria.")],
        "menu_note": "Oferta indicada nas fichas Páginas Amarelas e Cylex e no perfil do local. Produtos e preços a acrescentar com a pastelaria.",
        "features": [("access", "Entrada acessível"), ("cup", "Café e pequeno-almoço")],
        "address": "Rua António Silva 6, Algueirão-Mem Martins",
        "address_short": "Rua António Silva 6",
        "maps_q": "Rua António Silva 6, Algueirão-Mem Martins",
        "phones": ["219 207 478"],
        "email": "anapferreira39@gmail.com",
        "cta_label": "Ligar para a pastelaria",
        "contact_eyebrow": "Contacto",
        "contact_h": "Fale com a pastelaria",
        "contact_p": "Ligue para a pastelaria ou envie um e-mail para saber mais.",
        "cta_h": "Fale com a pastelaria",
        "cta_p": "Ligue para a pastelaria ou envie um e-mail para saber mais.",
        "photo": {"src": "https://images.pexels.com/photos/41466138/pexels-photo-41466138.jpeg", "focus": "50% 50%",
                  "alt": "Montra de pastelaria com croissants e tartes (fotografia ilustrativa)",
                  "author": "Meilany Wijaya", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/delicious-bakery-display-with-fresh-pastries-41466138/"},
        "sources": [("ficha Páginas Amarelas", PAI + "218668-pastelaria-bago-d-amor-lda"),
                    ("Cylex", "https://www.cylex.pt/mem-martins/bago-d%27amor--lda--102238.html"),
                    ("MenuRadar", "https://menuradar.pt/place/hg0ZHOvt2e0KiqqQ1oV1uL")],
        "theme": {"hero": "#2b1620", "hero-art": "linear-gradient(135deg,#47212f 0%,#170a10 100%)", "kicker": "#ffd9e4",
                  "accent": "#e98aa6", "accent-d": "#a23a5a", "accent-ink": "#2c0714"},
    },
    {
        "slug": "talho-do-carlos",
        "checked": "13 de dezembro de 2026",
        "name": "Talho do Carlos",
        "industry": "Talho",
        "area": "Estrada de Benfica, Lisboa",
        "lead": "Carnes vermelhas, enchidos e chouriços na Estrada de Benfica – com encomendas e entregas ao domicílio.",
        "about_eyebrow": "O talho",
        "about_h": "Um talho de bairro na Estrada de Benfica",
        "quote": "Qualidade em primeiro lugar!",
        "about": ["O Talho do Carlos fica na Estrada de Benfica, n.º 329 A, em Lisboa. Trabalha com carnes vermelhas, enchidos e chouriços.",
                  "Aceita encomendas e faz entregas ao domicílio. Para encomendar, ligue ou envie mensagem por WhatsApp."],
        "menu_id": "talho", "menu_nav": "O talho", "menu_eyebrow": "No talho", "menu_h": "Carne, enchidos e encomendas",
        "menu": [("fork", "Carnes vermelhas", "Cortes de carne ao balcão."),
                 ("check", "Enchidos e chouriços", "Enchidos e chouriços para a sua mesa."),
                 ("phone", "Encomendas", "Encomende por telefone ou WhatsApp."),
                 ("bag", "Entregas ao domicílio", "As encomendas também podem ser entregues em casa.")],
        "menu_note": "Produtos e serviços indicados pelo próprio talho nas fichas Páginas Amarelas e opendi. Produtos e preços a acrescentar com o talho.",
        "features": [("bag", "Entregas ao domicílio"), ("check", "Aceita encomendas"), ("card", "Cartão, MB WAY, Multibanco e dinheiro")],
        "address": "Estrada de Benfica 329 A, 1500-075 Lisboa",
        "address_short": "Estrada de Benfica 329 A",
        "maps_q": "Estrada de Benfica 329 A, 1500-075 Lisboa",
        "phones": ["217 783 670", "962 409 721"],
        "whatsapp": "962 409 721",
        "email": "talhodocarlos.lisboa@gmail.com",
        "cta_label": "Ligar para encomendar",
        "contact_eyebrow": "Encomendas",
        "contact_h": "Faça a sua encomenda",
        "contact_p": "Ligue ou envie mensagem por WhatsApp para encomendar e combinar a entrega ao domicílio.",
        "cta_h": "Faça a sua encomenda",
        "cta_p": "Ligue ou envie mensagem por WhatsApp para encomendar e combinar a entrega ao domicílio.",
        "photo": {"src": "https://images.pexels.com/photos/17481109/pexels-photo-17481109.jpeg", "focus": "50% 50%",
                  "alt": "Bife cru numa tábua de madeira com alecrim (fotografia ilustrativa)",
                  "author": "Luis Merlos Vega", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/raw-steak-on-cutting-board-17481109/"},
        "sources": [("ficha Páginas Amarelas", PAI + "295161-talho-do-carlos"),
                    ("opendi", "https://www.opendi.pt/lisboa/31110.html"),
                    ("perfil do local (exa.ai)", "https://exa.ai/library/place/3w8c5p3tfbt")],
        "theme": {"hero": "#14201c", "hero-art": "linear-gradient(135deg,#1f352d 0%,#09110e 100%)", "kicker": "#f3dccb",
                  "accent": "#d9835c", "accent-d": "#94401c", "accent-ink": "#2a0f03"},
    },
    {
        "slug": "estudio-hair-marta-martins",
        "checked": "13 de dezembro de 2026",
        "name": "Estúdio hair Marta Martins",
        "industry": "Cabeleireiro e estética",
        "area": "Setúbal",
        "lead": "Cabeleireiro unissexo, tratamentos capilares, unhas e estética, na Rua de Santa Catarina, em Setúbal.",
        "about_eyebrow": "O estúdio",
        "about_h": "Cabelo, unhas e estética em Setúbal",
        "quote": "Tratamentos, cortes e penteados, de acordo com os gostos das clientes.",
        "about": ["O Estúdio hair Marta Martins fica na Rua de Santa Catarina, n.º 12, em Setúbal. É um cabeleireiro unissexo, com tratamentos capilares, estética e cuidados de unhas.",
                  "Faz cortes, coloração, madeixas e californianas, alisamentos e penteados para noivas e momentos especiais – sempre de acordo com o gosto de cada cliente."],
        "menu_id": "servicos", "menu_nav": "Serviços", "menu_eyebrow": "Serviços", "menu_h": "O que fazemos",
        "menu": [("scissors", "Cortes, extensões e penteados", "Cabeleireiro unissexo, com penteados e arranjos para noivas e momentos especiais."),
                 ("spark", "Coloração", "Coloração, madeixas e californianas."),
                 ("check", "Tratamentos capilares", "Alisamento brasileiro, escova progressiva e marroquina, selagem, hidratação com queratina, tratamentos anticaspa e antiqueda."),
                 ("flower", "Estética e unhas", "Manicure, verniz gel e unhas de gel, limpeza de pele, massagem estética, drenagem linfática e depilação feminina e masculina.")],
        "menu_note": "Serviços descritos pelo próprio estúdio na ficha Páginas Amarelas. Preços a acrescentar com o estúdio.",
        "features": [("spark", "Aberto aos sábados"), ("card", "MB WAY e dinheiro")],
        "hours": [[("09:30", "19:00")], None] + [[("09:30", "19:00")]] * 4 + [None],
        "hours_live": True,
        "hours_note": "Horário publicado pelo estúdio (a ficha Páginas Amarelas e o perfil Google coincidem).",
        "address": "Rua de Santa Catarina 12, 2900-599 Setúbal",
        "address_short": "Rua de Santa Catarina 12",
        "maps_q": "Rua de Santa Catarina 12, 2900-599 Setúbal",
        "phones": ["911 891 380"],
        "whatsapp": "911 891 380",
        "email": "martamartins.estetica@gmail.com",
        "cta_label": "Ligar para marcar",
        "contact_eyebrow": "Marcações",
        "contact_h": "Marque a sua visita",
        "contact_p": "Ligue ou envie mensagem por WhatsApp para marcar o dia e a hora que lhe dão mais jeito.",
        "cta_h": "Marque a sua próxima visita",
        "cta_p": "Ligue ou envie mensagem por WhatsApp para marcar o dia e a hora que lhe dão mais jeito.",
        "photo": {"src": "https://images.pexels.com/photos/8468125/pexels-photo-8468125.jpeg", "focus": "50% 35%",
                  "alt": "Cabeleireira a aplicar coloração no cabelo de uma cliente (fotografia ilustrativa)",
                  "author": "Nataliya Vaitkevich", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/a-hairdresser-coloring-a-woman-s-hair-8468125/"},
        "sources": [("ficha Páginas Amarelas", PAI + "394065-estudio-hair-marta-martins"),
                    ("perfil do local (exa.ai)", "https://exa.ai/library/place/hmzdhh79cpy"),
                    ("Cylex", "https://www.cylex.pt/setubal/est%C3%BAdio-hair-marta-martins-96490.html")],
        "theme": {"hero": "#241520", "hero-art": "linear-gradient(135deg,#3d2236 0%,#140a12 100%)", "kicker": "#f6d6e8",
                  "accent": "#d98bb8", "accent-d": "#93376b", "accent-ink": "#2a0a1d"},
    },
    {
        "slug": "casa-lagarto",
        "checked": "13 de dezembro de 2026",
        "name": "Casa Lagarto",
        "industry": "Restaurante",
        "area": "Avenida Luísa Todi, Setúbal",
        "lead": "Choco frito com molho caseiro, na Avenida Luísa Todi – ao almoço, ao jantar e para levar.",
        "about_eyebrow": "A casa",
        "about_h": "Choco frito na Avenida Luísa Todi",
        "quote": "Prove o nosso maravilhoso Choco Frito acompanhado pelo nosso molho caseiro.",
        "about": ["A Casa Lagarto fica na Avenida Luísa Todi, n.º 46, em Setúbal. A especialidade da casa é o choco frito, servido com o molho caseiro.",
                  "Serve almoços e jantares, com pratos de peixe, de carne e vegetarianos, e tem esplanada. Recebe crianças, famílias, amigos e grupos, e a comida também pode ser levada para casa."],
        "menu_id": "casa", "menu_nav": "A casa", "menu_eyebrow": "Na mesa", "menu_h": "Choco frito, peixe e carne",
        "menu": [("fork", "Choco frito", "A especialidade da casa, com molho caseiro."),
                 ("fork", "Peixe e carne", "Pratos de peixe e de carne, ao almoço e ao jantar."),
                 ("check", "Pratos vegetarianos", "Opções vegetarianas na ementa."),
                 ("bag", "Take-away", "A comida também pode ser levada para casa.")],
        "menu_note": "Oferta descrita pela própria casa na ficha Páginas Amarelas e no Facebook. Pratos e preços a acrescentar com o restaurante.",
        "features": [("spark", "Esplanada"), ("access", "Acesso para mobilidade reduzida"), ("wifi", "Wi-Fi"), ("card", "Multibanco, Visa e dinheiro")],
        "address": "Avenida Luísa Todi 46, 2900-154 Setúbal",
        "address_short": "Avenida Luísa Todi 46",
        "maps_q": "Avenida Luísa Todi 46, 2900-154 Setúbal",
        "phones": ["265 417 308"],
        "email": "casalagarto@gmail.com",
        "cta_label": "Ligar para o restaurante",
        "contact_eyebrow": "Contacto",
        "contact_h": "Fale com a Casa Lagarto",
        "contact_p": "Ligue para o restaurante ou envie um e-mail para saber mais ou encomendar para levar.",
        "cta_h": "Fale com a Casa Lagarto",
        "cta_p": "Ligue para o restaurante ou envie um e-mail para saber mais ou encomendar para levar.",
        "photo": {"src": "https://images.pexels.com/photos/32153517/pexels-photo-32153517.jpeg", "focus": "50% 50%",
                  "alt": "Prato de lulas fritas com limão (fotografia ilustrativa)",
                  "author": "Ahmet ÇÖTÜR", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/crispy-fried-calamari-with-lemon-wedge-32153517/"},
        "sources": [("ficha Páginas Amarelas", PAI + "508915-casa-lagarto"),
                    ("Facebook", "https://www.facebook.com/casalagarto.PT"),
                    ("perfil do local (exa.ai)", "https://exa.ai/library/place/61syzrc0svh")],
        "theme": {"hero": "#0f1d24", "hero-art": "linear-gradient(135deg,#17323d 0%,#071014 100%)", "kicker": "#ffe2b0",
                  "accent": "#e9a94c", "accent-d": "#8f5a0e", "accent-ink": "#271602"},
    },
    {
        "slug": "ivomar",
        "checked": "13 de dezembro de 2026",
        "name": "Ivomar",
        "industry": "Restaurante de peixe",
        "area": "Troino, Setúbal",
        "lead": "Peixe ao almoço, de terça a sábado, numa casa no Troino – só por reserva.",
        "about_eyebrow": "A casa",
        "about_h": "Peixe ao almoço no Troino",
        "about": ["O Ivomar fica na Rua Clube Recreativo da Palhavã, n.º 101, no Troino, em Setúbal. É um restaurante de cozinha tradicional portuguesa, com o peixe no centro da mesa.",
                  "Abre só ao almoço, de terça a sábado, e funciona apenas por reserva: ligue antes de vir."],
        "menu_id": "casa", "menu_nav": "A casa", "menu_eyebrow": "Na mesa", "menu_h": "Peixe e cozinha tradicional",
        "menu": [("fork", "Peixe da época", "O peixe é o centro da mesa."),
                 ("fork", "Cozinha tradicional", "Cozinha tradicional portuguesa."),
                 ("clock", "Só ao almoço", "De terça a sábado, das 12h00 às 15h00."),
                 ("phone", "Só por reserva", "Reserve por telefone antes de vir.")],
        "menu_note": "Oferta descrita nos guias All About Portugal e Lifecooler e no perfil Google do restaurante. Pratos e preços a acrescentar com o restaurante.",
        "features": [("phone", "Só por reserva"), ("card", "Pagamento em dinheiro")],
        "hours": [None] + [[("12:00", "15:00")]] * 5 + [None],
        "hours_live": True,
        "hours_note": "Horário indicado no perfil Google e no guia All About Portugal (coincidem).",
        "address": "Rua Clube Recreativo da Palhavã 101, Setúbal",
        "address_short": "Rua Clube Recreativo da Palhavã 101",
        "maps_q": "Rua Clube Recreativo da Palhavã 101, Setúbal",
        "phones": ["914 089 400"],
        "whatsapp": "914 089 400",
        "cta_label": "Ligar para reservar",
        "contact_eyebrow": "Reservas",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "O Ivomar funciona só por reserva. Ligue ou envie mensagem por WhatsApp para reservar mesa ao almoço.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "O Ivomar funciona só por reserva. Ligue ou envie mensagem por WhatsApp para reservar mesa ao almoço.",
        "photo": {"src": "https://images.pexels.com/photos/34206383/pexels-photo-34206383.jpeg", "focus": "50% 50%",
                  "alt": "Peixe a grelhar numa grelha ao ar livre (fotografia ilustrativa)",
                  "author": "Vladimir Srajber", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/grilled-fish-on-outdoor-barbecue-grill-34206383/"},
        "sources": [("ficha Páginas Amarelas", PAI + "323802-ivomar-restauracao-unipessoal-lda"),
                    ("perfil do local (exa.ai)", "https://exa.ai/library/place/qdgtjdz0xcr"),
                    ("All About Portugal", "https://www.allaboutportugal.pt/pt/setubal/restaurantes/ivomar"),
                    ("Lifecooler", "https://lifecooler.com/artigo/atividades/restaurante-ivomar/447662")],
        "theme": {"hero": "#0d1b22", "hero-art": "linear-gradient(135deg,#123040 0%,#060e12 100%)", "kicker": "#cdeaf2",
                  "accent": "#5fb8cf", "accent-d": "#1d6a7e", "accent-ink": "#04202a"},
    },
    {
        "slug": "sushima",
        "checked": "13 de dezembro de 2026",
        "name": "Sushima",
        "industry": "Restaurante japonês",
        "area": "Setúbal",
        "lead": "Sushi e cozinha japonesa na Rua Barão do Rio Zêzere, em Setúbal – à mesa ou com entrega ao domicílio.",
        "about_eyebrow": "O restaurante",
        "about_h": "Cozinha japonesa em Setúbal",
        "about": ["O Sushima é um restaurante de comida japonesa na Rua Barão do Rio Zêzere, n.º 6, em Setúbal. O sushi está no centro da ementa.",
                  "Tem opções vegetarianas e também faz entregas ao domicílio através da Uber Eats. Para reservar mesa, ligue para o restaurante."],
        "menu_id": "casa", "menu_nav": "O restaurante", "menu_eyebrow": "Na mesa", "menu_h": "Sushi e cozinha japonesa",
        "menu": [("fork", "Sushi", "Nigiri e outras peças, com salmão, atum (maguro) e salmão braseado."),
                 ("fork", "Cozinha japonesa", "Comida japonesa à mesa."),
                 ("check", "Opções vegetarianas", "Pratos vegetarianos na ementa."),
                 ("bag", "Entregas ao domicílio", "Também através da Uber Eats.")],
        "menu_note": "Oferta indicada pelo restaurante no Facebook, no TheFork e na Uber Eats. Pratos e preços a acrescentar com o restaurante.",
        "features": [("bag", "Entregas ao domicílio (Uber Eats)"), ("check", "Opções vegetarianas")],
        "address": "Rua Barão do Rio Zêzere 6, Setúbal",
        "address_short": "Rua Barão do Rio Zêzere 6",
        "maps_q": "Rua Barão do Rio Zêzere 6, Setúbal",
        "phones": ["265 532 972"],
        "email": "sushimalx@gmail.com",
        "cta_label": "Ligar para reservar",
        "contact_eyebrow": "Reservas",
        "contact_h": "Reserve a sua mesa",
        "contact_p": "Ligue para o restaurante para reservar mesa ou saber mais.",
        "cta_h": "Reserve a sua mesa",
        "cta_p": "Ligue para o restaurante para reservar mesa ou saber mais.",
        "photo": {"src": "https://images.pexels.com/photos/31393446/pexels-photo-31393446.jpeg", "focus": "50% 50%",
                  "alt": "Travessa de sushi com sashimi e rolos variados (fotografia ilustrativa)",
                  "author": "Matheus Bertelli", "site": "Pexels",
                  "page": "https://www.pexels.com/photo/exquisite-sushi-platter-with-assorted-sashimi-and-rolls-31393446/"},
        "sources": [("ficha Páginas Amarelas", PAI + "651571-ramos-albino-lda"),
                    ("Facebook", "https://www.facebook.com/RestauranteSushima"),
                    ("TheFork", "https://www.thefork.pt/restaurante/sushima-setubal-r721731"),
                    ("Uber Eats", "https://www.ubereats.com/pt/store/sushima/uIyP11ZMSqGwyasYHbyRdw")],
        "theme": {"hero": "#1a0f10", "hero-art": "linear-gradient(135deg,#341a1c 0%,#0c0607 100%)", "kicker": "#ffd9d2",
                  "accent": "#e8735f", "accent-d": "#a2321f", "accent-ink": "#2b0904"},
    },
]


def pages(site: str) -> dict:
    """{relative output path: html}; written by build.py (not listed anywhere)."""
    return {f"preview/{b['slug']}/index.html": render(b, site) for b in LEADS}
