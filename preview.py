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
    email = f'<div><dt>{t["email"]}</dt><dd><a href="mailto:{_e(b["email"])}">{_e(b["email"])}</a></dd></div>' if b.get("email") else ""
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
            facts.append(f'<div class="fact">{ico("mail")}<div><small>{t["email"]}</small><a href="mailto:{_e(b["email"])}">{_e(b["email"])}</a></div></div>')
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
<p>{t['source'].format(sources=sources, checked=t['checked'])} {t["no_form"]}</p>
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
]


def pages(site: str) -> dict:
    """{relative output path: html}; written by build.py (not listed anywhere)."""
    return {f"preview/{b['slug']}/index.html": render(b, site) for b in LEADS}
