"""Personalised concept pages for individual leads (noindex), 2026-12-10. Imported by build.py.

Each page is a small one-page homepage CONCEPT proposed by Desire Agency for a local business that
has no website of its own. Content = only what the business itself has made public (Páginas Amarelas
listing, checked 2026-12-10): name, address, hours, phone, e-mail, services/description.
Nothing is invented: no reviews, ratings, prices, testimonials, numbers or photos.
Visuals are CSS gradients and inline icons. No external requests, no frameworks.
Pages live at /preview/<slug>/index.html, carry noindex,nofollow and are NOT listed in the sitemap,
llms.txt, robots.txt or any navigation/overview.
"""
from __future__ import annotations
from html import escape as _e

LOGO = "../assets/desire-neon-512.svg"  # /workspace/website/logo/neon-original/desire-neon-512.png (unchanged copy)
CREDIT_URL = "https://desire-agency.com/pt/websites/"
CHECKED = "10 de dezembro de 2026"
DAYS = ["Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"]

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
    "people": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.2A5 5 0 0 1 21 19"/>',
    "parking": '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M9.5 17V8h3.2a2.7 2.7 0 0 1 0 5.4H9.5"/>',
    "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3z"/>',
}


def ico(name: str, size: int = 22) -> str:
    return (f'<svg class="ico" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


CSS = """
:root{--bg:#fbfaff;--surface:#fff;--ink:#120f1c;--ink2:#2a2e37;--muted:#5e5873;--line:#e7e3f0;--radius:16px;--radius-l:24px;
--shadow:0 1px 2px rgba(14,16,20,.04),0 8px 24px -8px rgba(14,16,20,.10);
--sans:"Inter",ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:var(--sans);color:var(--ink);background:var(--bg);line-height:1.6;font-size:17px}
a{color:var(--accent-d);text-underline-offset:3px}
.wrap{width:min(1040px,calc(100% - 2.5rem));margin:0 auto}
.banner{position:sticky;top:0;z-index:20;background:#fff3c4;color:#4a3a00;border-bottom:2px solid #e0b100;font-size:.92rem;font-weight:600;line-height:1.4}
.banner .wrap{padding:.6rem 0;display:flex;gap:.6rem;align-items:flex-start}
.banner b{background:#4a3a00;color:#fff3c4;border-radius:6px;padding:.05rem .45rem;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
.hero{background:var(--hero);color:var(--hero-ink);position:relative;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;background:var(--hero-art);opacity:.95}
.hero .wrap{position:relative;padding:4.2rem 0 3.6rem;display:grid;grid-template-columns:1.25fr .75fr;gap:2.5rem;align-items:center}
.kicker{display:inline-flex;gap:.5rem;align-items:center;font-size:.85rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--kicker)}
h1{font-family:var(--display);font-size:clamp(2.2rem,5.4vw,3.8rem);line-height:1.05;margin:.7rem 0 .9rem;letter-spacing:-.02em;font-weight:700}
.lead{font-size:1.15rem;max-width:34rem;color:var(--hero-muted);margin:0 0 1.6rem}
.btns{display:flex;flex-wrap:wrap;gap:.7rem}
.btn{display:inline-flex;gap:.5rem;align-items:center;min-height:46px;padding:.65rem 1.15rem;border-radius:999px;font-weight:650;font-size:.97rem;text-decoration:none;border:1.5px solid transparent}
.btn-p{background:var(--accent);color:var(--accent-ink)}.btn-p:hover{filter:brightness(1.08)}
.btn-g{background:rgba(255,255,255,.07);color:var(--hero-ink);border-color:rgba(255,255,255,.3)}.btn-g:hover{border-color:#fff}
.chip{display:inline-flex;align-items:center;gap:.5rem;margin-top:1.4rem;padding:.4rem .85rem;border-radius:999px;background:rgba(255,255,255,.1);font-size:.9rem;font-weight:600}
.chip i{width:9px;height:9px;border-radius:50%;background:#9aa0a6;display:inline-block}.chip.open i{background:#3ccf91;box-shadow:0 0 0 4px rgba(60,207,145,.25)}.chip.closed i{background:#ff9a7a}
.emblem{justify-self:center;width:min(280px,70vw);aspect-ratio:1;border-radius:50%;display:grid;place-items:center;background:var(--emblem);box-shadow:0 30px 60px -20px rgba(0,0,0,.5),inset 0 0 0 1px rgba(255,255,255,.18);color:var(--emblem-ink)}
.emblem .ico{width:44%;height:44%;stroke-width:1.2}
section{padding:3.4rem 0 0}
h2{font-family:var(--display);font-size:clamp(1.55rem,3vw,2.15rem);line-height:1.15;margin:0 0 1rem;letter-spacing:-.015em}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:1.25rem 1.3rem;box-shadow:var(--shadow)}
.card h3{margin:.55rem 0 .3rem;font-size:1.05rem}.card p{margin:0;color:var(--muted);font-size:.97rem}
.card .ico{color:var(--accent-d)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem}
table.hours{width:100%;border-collapse:collapse;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow)}
.hours th,.hours td{text-align:left;padding:.62rem 1rem;border-bottom:1px solid var(--line);font-size:.98rem}.hours tr:last-child th,.hours tr:last-child td{border-bottom:0}
.hours th{font-weight:600}.hours td{text-align:right;font-variant-numeric:tabular-nums;color:var(--ink2)}
.hours tr.today{background:var(--accent-soft)}.hours tr.today th::after{content:" · hoje";color:var(--accent-d);font-weight:700}
.ph{border:2px dashed var(--line);border-radius:var(--radius);padding:1.1rem 1.3rem;color:var(--muted);background:repeating-linear-gradient(135deg,transparent 0 12px,rgba(0,0,0,.025) 12px 24px);font-size:.97rem}
.ph b{color:var(--ink2)}
.list{list-style:none;padding:0;margin:0;display:grid;gap:.55rem}.list li{display:flex;gap:.6rem;align-items:flex-start}.list .ico{margin-top:.2rem;color:var(--accent-d);flex:none}
.contact dl{margin:0;display:grid;gap:.9rem}.contact dt{font-size:.8rem;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);font-weight:700}.contact dd{margin:.1rem 0 0;font-size:1.05rem}
.note{font-size:.88rem;color:var(--muted)}
footer{margin-top:4rem;background:#0b0b16;color:#c9c5de;padding:2.2rem 0 2.6rem;font-size:.92rem}
footer a{color:#ff9cf0}
footer .wrap{display:grid;grid-template-columns:auto 1fr;gap:1.2rem;align-items:center}
footer img{width:56px;height:56px;border-radius:12px;display:block}
footer p{margin:.25rem 0}
@media(max-width:760px){.hero .wrap{grid-template-columns:1fr;padding:2.6rem 0 2.4rem}.emblem{width:150px;order:-1;justify-self:start}.two{grid-template-columns:1fr}body{font-size:16px}.banner .wrap{flex-direction:column;gap:.3rem}}
"""

JS = """
(function(){
var H=window.__HOURS__,chip=document.getElementById('openchip');if(!H||!chip)return;
var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Lisbon',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date()),g={};
p.forEach(function(x){g[x.type]=x.value});
var d=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(g.weekday),m=(+g.hour%24)*60+(+g.minute),o=false;
(H[d]||[]).forEach(function(r){var a=r[0].split(':'),b=r[1].split(':'),s=a[0]*60+ +a[1],e=b[0]*60+ +b[1];if(e<=s)e+=1440;if(m>=s&&m<e)o=true});
chip.className='chip '+(o?'open':'closed');chip.querySelector('span').textContent=o?'Aberto agora (segundo o horário da ficha pública)':'Fechado agora (segundo o horário da ficha pública)';
var rows=document.querySelectorAll('table.hours tr');if(rows[d])rows[d].className='today';
})();
"""


def _hours_rows(hours: list) -> str:
    out = []
    for i, h in enumerate(hours):
        txt = "Fechado" if not h else " / ".join(f"{a}–{b}" for a, b in h)
        out.append(f"<tr><th scope=\"row\">{DAYS[i]}</th><td>{_e(txt)}</td></tr>")
    return "\n".join(out)


def _hours_js(hours: list) -> str:
    return "[" + ",".join("[" + ",".join(f'["{a}","{b}"]' for a, b in (h or [])) + "]" for h in hours) + "]"

# Banner / title / footer wording per lead language (b["lang"] = "pt" | "en", default "pt").
TEXTS = {
    "pt": {
        "html_lang": "pt-PT",
        "badge": "Conceito",
        "banner": "Conceito – esboço para {name}, não é um site oficial",
        "title": "Conceito – {name} (esboço de Desire Agency)",
        "description": "Conceito de homepage para {name}, esboço de Desire Agency. Não é um site oficial.",
        "footer": '<strong>Conceito</strong> – esboço de <a href="{credit}">Desire Agency</a>, Lisboa, para {name}. Não é um site oficial.',
        "source": "Fonte da informação: ficha pública em {label} ({url}), consultada a {checked}. Sem fotografias, avaliações, preços ou números inventados – tudo o que está aqui é só um ponto de partida.",
        "unlisted": "Esta página não está listada em nenhum índice e não deve ser partilhada publicamente.",
        "checked": "10 de dezembro de 2026",
    },
    "en": {
        "html_lang": "en",
        "badge": "Concept",
        "banner": "Concept sketch, not an official site",
        "title": "Concept sketch – {name} (by Desire Agency)",
        "description": "Concept sketch of a homepage for {name}, by Desire Agency. Not an official site.",
        "footer": '<strong>Concept sketch</strong> by <a href="{credit}">Desire Agency</a>, Lisbon, for {name}. Not an official site.',
        "source": "Source of the information: public listing on {label} ({url}), checked on {checked}. No invented photos, reviews, prices or numbers – everything here is only a starting point.",
        "unlisted": "This page is not listed in any index and should not be shared publicly.",
        "checked": "10 December 2026",
    },
}


def _tel(n: str) -> str:
    return "+351" + "".join(c for c in n if c.isdigit())


def render(b: dict, site: str) -> str:
    name = b["name"]
    url = f"{site}/preview/{b['slug']}/"
    lang = "en" if b.get("lang") == "en" else "pt"  # lead language; default PT
    t = TEXTS[lang]
    banner = t["banner"].format(name=name)
    maps = "https://www.google.com/maps/search/?api=1&query=" + _e(b["maps_q"].replace(" ", "+"), quote=True)
    phones = b["phones"]
    cards = "".join(
        f'<div class="card">{ico(i)}<h3>{_e(t)}</h3><p>{_e(p)}</p></div>' for i, t, p in b["cards"])
    feats = "".join(f'<li>{ico(i, 20)}<span>{_e(t)}</span></li>' for i, t in b["features"])
    phone_links = " · ".join(f'<a href="tel:{_tel(p)}">{_e(p)}</a>' for p in phones)
    extra_ph = b.get("placeholder")
    ph_html = f'<div class="ph"><b>{_e(extra_ph[0])}</b> {_e(extra_ph[1])}</div>' if extra_ph else ""
    style_vars = ";".join(f"--{k}:{v}" for k, v in b["theme"].items())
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
<meta name="theme-color" content="{b['theme']['hero']}">
<style>{CSS}</style>
</head>
<body style="{style_vars}">
<div class="banner" role="note"><div class="wrap"><b>{t["badge"]}</b><span>{_e(banner)}</span></div></div>
<header class="hero"><div class="wrap">
<div>
<span class="kicker">{ico(b['icon'], 18)} {_e(b['industry'])} · {_e(b['area'])}</span>
<h1>{_e(name)}</h1>
<p class="lead">{_e(b['lead'])}</p>
<div class="btns"><a class="btn btn-p" href="tel:{_tel(phones[0])}">{ico('phone', 18)} Ligar {_e(phones[0])}</a><a class="btn btn-g" href="{maps}" rel="noopener">{ico('pin', 18)} Como chegar</a></div>
<div class="chip" id="openchip"><i></i><span>Horário na secção abaixo</span></div>
</div>
<div class="emblem" aria-hidden="true">{ico(b['icon'], 120)}</div>
</div></header>
<main class="wrap">
<section><h2>{_e(b['about_h'])}</h2>
<p style="max-width:44rem;margin:0 0 1.4rem">{_e(b['about'])}</p>
<div class="cards">{cards}</div></section>
<section class="two">
<div><h2>Horário</h2>
<table class="hours"><tbody>
{_hours_rows(b['hours'])}
</tbody></table>
<p class="note">Horário tal como publicado na ficha pública do negócio ({CHECKED}). A confirmar com o negócio.</p></div>
<div><h2>{_e(b['feat_h'])}</h2>
<ul class="list">{feats}</ul>
<div style="height:1rem"></div>{ph_html}</div>
</section>
<section class="contact"><h2>Contacto e morada</h2>
<div class="card"><dl>
<div><dt>Morada</dt><dd>{_e(b['address'])}<br><a href="{maps}" rel="noopener">Abrir no mapa</a></dd></div>
<div><dt>Telefone</dt><dd>{phone_links}</dd></div>
<div><dt>E-mail</dt><dd><a href="mailto:{_e(b['email'])}">{_e(b['email'])}</a></dd></div>
</dl></div>
<p class="note">Dados de contacto publicados pelo próprio negócio na ficha {_e(b['source_label'])}. Esta página não tem formulário nem recolhe dados.</p>
</section>
</main>
<footer><div class="wrap">
<img src="{LOGO}" alt="Logótipo Desire Agency" width="56" height="56">
<div>
<p>{t["footer"].format(name=_e(name), credit=CREDIT_URL)}</p>
<p>{t['source'].format(label=_e(b['source_label']), url=_e(b['source_url']), checked=t['checked'])}</p>
<p>{t["unlisted"]}</p>
</div></div></footer>
<script>window.__HOURS__={_hours_js(b['hours'])};{JS}</script>
</body>
</html>
"""


WEEK_9_20 = [[("08:00", "20:00")]] * 5 + [[("08:00", "13:00")], None]
LEADS = [
    {
        "slug": "mario-cabeleireiros",
        "name": "Mário Cabeleireiros",
        "industry": "Salão de cabeleireiro",
        "area": "Campo de Ourique, Lisboa",
        "icon": "scissors",
        "lead": "Cortes de cabelo, colorações e styling em Campo de Ourique.",
        "about_h": "O salão",
        "about": "Salão de cabeleireiro na Rua 4 de Infantaria, em Campo de Ourique, Lisboa. Na ficha pública, o salão apresenta cortes de cabelo, colorações e styling e refere que tem produtos profissionais.",
        "cards": [
            ("scissors", "Cortes de cabelo", "Serviço indicado na ficha pública do salão."),
            ("spark", "Colorações e styling", "Serviços indicados na ficha pública do salão."),
            ("bag", "Produtos profissionais", "O salão refere que tem produtos profissionais para o cuidado do cabelo."),
        ],
        "feat_h": "Pagamento e dias de abertura",
        "features": [("card", "Cartão de crédito, Visa, Multibanco e dinheiro"), ("clock", "Aberto aos sábados (até às 13h00)")],
        "placeholder": ("Lista de serviços e preços:", "a fornecer pelo salão – só será publicada com a confirmação do próprio negócio."),
        "hours": WEEK_9_20,
        "address": "Rua 4 de Infantaria 5B, 1350-271 Lisboa (Campo de Ourique)",
        "maps_q": "Rua 4 de Infantaria 5B, 1350-271 Lisboa",
        "phones": ["213 976 305"],
        "email": "ma.cab@sapo.pt",
        "source_label": "Páginas Amarelas",
        "source_url": "https://www.pai.pt/paginas/45909-mario-cabeleireiros",
        "theme": {"hero": "#1d2330", "hero-ink": "#f6f1ec", "hero-muted": "#cfc6bf", "kicker": "#e9a77c", "accent": "#c8794a",
                  "accent-d": "#9c4f27", "accent-ink": "#fff", "accent-soft": "#fbeadf",
                  "hero-art": "radial-gradient(circle at 85% 20%,rgba(200,121,74,.35),transparent 45%),linear-gradient(135deg,#1d2330 0%,#2b3345 100%)",
                  "emblem": "linear-gradient(145deg,#c8794a,#7d3d1c)", "emblem-ink": "#fff6ee", "display": "var(--serif)"},
    },
    {
        "slug": "tempero-e-paladar",
        "name": "Tempero e Paladar",
        "industry": "Restaurante",
        "area": "Avenida Infante Santo, Lisboa",
        "icon": "fork",
        "lead": "Comida típica portuguesa, hambúrgueres e tapas – ao almoço e ao jantar.",
        "about_h": "O restaurante",
        "about": "Comida típica portuguesa, também com hambúrgueres e tapas, na Avenida Infante Santo, em Lisboa. Serve almoço e jantar, todos os dias.",
        "cards": [
            ("fork", "Comida portuguesa", "Comida típica portuguesa, como o restaurante a descreve."),
            ("spark", "Hambúrgueres e tapas", "Também disponíveis, segundo a ficha pública."),
            ("clock", "Almoço e jantar", "Aberto todos os dias, das 10h00 às 22h00."),
        ],
        "feat_h": "Comodidades indicadas na ficha",
        "features": [("wifi", "Wi-Fi"), ("snow", "Ar condicionado"), ("access", "Acesso para pessoas com mobilidade reduzida"),
                     ("parking", "Estacionamento pago"), ("people", "Ideal para famílias, amigos e refeições de negócios"),
                     ("card", "Multibanco, MB WAY, Visa, PayPal, cartão de crédito e dinheiro")],
        "placeholder": ("Ementa:", "a ficha pública organiza a ementa em Entradas, Saladas, Pratos de Carne, Pratos de Peixe, Sobremesas, Sangria e Digestivos, Vinhos e Refrigerantes. Pratos e preços a fornecer pelo restaurante."),
        "hours": [[("10:00", "22:00")]] * 7,
        "address": "Avenida Infante Santo 32C, 1350-179 Lisboa",
        "maps_q": "Avenida Infante Santo 32C, 1350-179 Lisboa",
        "phones": ["213 900 947", "920 357 190"],
        "email": "temperoepalador@gmail.com",
        "source_label": "Páginas Amarelas",
        "source_url": "https://www.pai.pt/paginas/293338-tempero-e-paladar",
        "theme": {"hero": "#7a2a17", "hero-ink": "#fff6ec", "hero-muted": "#f2d9c4", "kicker": "#ffd29a", "accent": "#d9822b",
                  "accent-d": "#a4471c", "accent-ink": "#1b0d04", "accent-soft": "#fbe9d8",
                  "hero-art": "radial-gradient(circle at 12% 110%,rgba(255,196,120,.35),transparent 50%),linear-gradient(140deg,#8f3319 0%,#5a1b0e 100%)",
                  "emblem": "radial-gradient(circle at 30% 25%,#f5c27a,#c0612a)", "emblem-ink": "#4a1d0b", "display": "var(--serif)"},
    },
    {
        "slug": "cafe-da-gema",
        "name": "Café da Gema",
        "industry": "Café e pastelaria",
        "area": "Rua Coelho da Rocha, Lisboa",
        "icon": "cup",
        "lead": "Lanches e bebidas que fazem lembrar os tempos em casa – um pedaço do Brasil em Lisboa.",
        "about_h": "O café",
        "about": "“Temos lanches e bebidas que te farão relembrar os tempos em casa. Levamos a você um pedaço do Brasil em Lisboa.” (texto do próprio café na ficha pública).",
        "cards": [
            ("cup", "Lanches e bebidas", "Como o café se apresenta na ficha pública."),
            ("bag", "Aceita encomendas", "Indicado na ficha pública; combinar diretamente com o café."),
            ("clock", "Segunda a sábado", "Das 08h00 às 18h00 durante a semana e das 09h00 às 13h30 ao sábado."),
        ],
        "feat_h": "Pagamento e encomendas",
        "features": [("card", "Multibanco e dinheiro"), ("bag", "Aceita encomendas")],
        "placeholder": ("Lista de produtos e preços:", "a fornecer pelo café – só será publicada com a confirmação do próprio negócio."),
        "hours": [[("08:00", "18:00")]] * 5 + [[("09:00", "13:30")], None],
        "address": "Rua Coelho da Rocha 130, 1350-081 Lisboa",
        "maps_q": "Rua Coelho da Rocha 130, 1350-081 Lisboa",
        "phones": ["214 046 272", "962 468 613"],
        "email": "petrone.gabriel@gmail.com",
        "source_label": "Páginas Amarelas",
        "source_url": "https://www.pai.pt/paginas/431207-cafe-da-gema",
        "theme": {"hero": "#0d4f4a", "hero-ink": "#fffbea", "hero-muted": "#cfe6df", "kicker": "#ffd94d", "accent": "#f2b705",
                  "accent-d": "#0d6b63", "accent-ink": "#1b1500", "accent-soft": "#e4f4f0",
                  "hero-art": "radial-gradient(circle at 82% 25%,rgba(255,217,77,.45),transparent 40%),linear-gradient(135deg,#0d4f4a 0%,#093735 100%)",
                  "emblem": "radial-gradient(circle at 35% 30%,#ffe27a,#f2b705)", "emblem-ink": "#5a4300", "display": "var(--sans)"},
    },
]


def pages(site: str) -> dict:
    """{relative output path: html}; written by build.py (not listed anywhere)."""
    return {f"preview/{b['slug']}/index.html": render(b, site) for b in LEADS}
