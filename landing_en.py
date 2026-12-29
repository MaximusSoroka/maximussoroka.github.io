#!/usr/bin/env python3
"""Generate English landing-page drafts. Default: standalone files in /workspace/landing_en.
Production: python3 build_drafts.py --repo /path/to/site --publish
Publishing mode only writes files into the given local repo; it never pushes anything.
"""
import argparse, base64, html, json, os, re
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--repo", default=str(Path(__file__).resolve().parent / "source_assets"), help="Site source used for CSS, logo and demo images")
ap.add_argument("--out", default=None)
ap.add_argument("--publish", action="store_true", help="Write integration-ready files using the site's shared assets")
args = ap.parse_args()
REPO = Path(args.repo)
OUT = Path(args.out) if args.out else (REPO if args.publish else Path(__file__).resolve().parent)
SITE = "https://desire-agency.com"
EMAIL = "desire.studio.agency@gmail.com"
E = lambda s: html.escape(str(s), quote=True)

def datauri(path, mime):
    return f"data:{mime};base64," + base64.b64encode((REPO / path).read_bytes()).decode()

# Keep public website prices aligned with the source of truth without executing build.py.
import ast
tree = ast.parse((REPO / "build.py").read_text(encoding="utf-8"))
web = None
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "WEBSITES" for t in node.targets):
        for k, v in zip(node.value.keys, node.value.values):
            if isinstance(k, ast.Constant) and k.value == "en":
                web = {}
                for kk, vv in zip(v.keys, v.values):
                    if isinstance(kk, ast.Constant) and kk.value in ("packages", "vat", "not"):
                        web[kk.value] = ast.literal_eval(vv)
if not web:
    raise SystemExit("Could not read WEBSITES from build.py")
PK = {p[0]: p for p in web["packages"]}
def price(n):
    return "€" + PK[n][4].replace("€", "").strip()
def num(n):
    return PK[n][4].replace("€", "").strip().replace(",", "")
V, A, M, C = (price(n) for n in ("Vitrine", "Atelier", "Maison", "Care"))

DEMOS = {
 "cafe": ("Linden & Oat", "Café · Dublin", "/demos/cafe/", "Menu board, today’s bake, cake and catering orders, and opening hours."),
 "handyman": ("Tidy Joist", "Handyman · Bristol", "/demos/handyman/", "Services with starting prices, quote requests with photos, service area and a call button."),
 "tasca": ("Tasca do Pátio Azul", "Restaurant · Lisbon", "/demos/tasca/en/", "Dish of the day, full menu, table requests, opening hours and a map."),
 "barbearia": ("Barbearia Navalha d'Ouro", "Barbershop · Lisbon", "/demos/barbearia/en/", "Services, gallery, opening hours, a map and a demonstration booking feature."),
 "sapateiro": ("Sapataria Meia-Sola", "Shoe repair & keys · Lisbon", "/demos/sapateiro/en/", "Repair price list, quote requests with photos, opening hours and a map."),
}

PRICE_A = f"Vitrine (one page) starts at {V}, Atelier (3–5 pages) at {A}, and Maison (up to 8 pages, two languages) at {M}. Optional Care is {C} per month. Prices are final. We are a Portuguese sole trader under the VAT exemption scheme (Art. 53 CIVA); for business clients outside Portugal, VAT is reverse-charged where applicable."
PAY = "Payment is by SEPA bank transfer in euros (EUR) only. UK businesses can pay in euros via SEPA. If your bank is outside the SEPA area, you can send the euro amount by SEPA transfer, for example through Wise, to our SEPA account."
PAY_FAQ = ("How do I pay?", PAY)
COMMON = {
 "cost": ("How much does a business website cost?", PRICE_A),
 "pay": ("Do I pay anything before I approve the website?", "No. You receive a written quote first and pay after you approve the website. There is no deposit. We hand over access and files once payment is received."),
 "time": ("How long does it take, and what do you need from me?", "Vitrine takes 5–7 working days, Atelier 10–14 and Maison 14–21. The time starts once we have your complete briefing: texts, photos, logo and any access we need."),
 "remote": ("Can we work together if my business is outside Portugal?", "Yes. Desire Agency is run by a sole proprietor based in Portugal and works remotely with businesses in other countries. Enquiries, quotes and review rounds all happen in writing, by email. We communicate in English, German, Russian or Ukrainian, and websites are available in English, Portuguese or German."),
 "own": ("Who owns the website and the domain?", "You own the website files, and the domain is set up in your name. Hosting on GitHub Pages with HTTPS is included in the first year. Domain registry fees are separate."),
 "monthly": ("Is there a compulsory monthly fee?", f"No. There is no builder subscription and no compulsory monthly fee. Optional Care costs {C} per month and includes hosting, HTTPS, uptime checks, backups via Git history and up to 30 minutes of small content changes per month. You can cancel Care with 30 days’ notice."),
 "b2b": ("Do you build private websites or personal blogs?", "No. Desire Agency works exclusively with businesses, including sole traders and independent professionals who need a website for their business."),
}

PAGES = [
dict(slug="", key="global", label="Worldwide", nav="International", lang="en", locale="en_GB",
 title=f"Fast Websites for Small Businesses Worldwide | Desire Agency",
 desc=f"Remote web design for small businesses worldwide. One-page websites from {V}, no deposit and no compulsory monthly fee. Pay after you approve your site.",
 eyebrow="For businesses worldwide · Remote web design",
 h1="Fast, modern websites for small businesses worldwide",
 lede=f"We build mobile-first websites that tell your customers what you do and make it easy to contact you. Start with a one-page site from {V}. You get a written quote first, and you pay only after you approve the finished website.",
 hero="cafe", demos=["cafe","handyman","barbearia"], featured="Vitrine",
 section_h="A business website you own, built entirely by email",
 section_p="Whether you are launching your first website or replacing an outdated one, we keep the project focused on the information your customers came to find.",
 cards=[
  ("Designed for the phone first","Your services, prices, opening hours and location are laid out for small screens, with one clear action: call, send a WhatsApp message or use a form."),
  ("A replacement for an outdated site","Send us your current website address with your enquiry. We will suggest which package fits and put the scope in a written quote before starting."),
  ("Built with technical SEO in mind","Every package includes page titles, meta descriptions, a sitemap, robots.txt and a preview image for links people share. We do not promise a particular Google ranking."),
  ("Ready for customers in two languages",f"Vitrine and Atelier include one language. Maison, from {M}, supports up to eight pages in two languages, with a language switcher and SEO settings for each language."),
  ("Check your business details at launch","We compare your name, address, opening hours and phone number with your Google profile and check that the website, call and directions buttons work."),
  ("No tracking unless you ask","Your website has no visitor tracking unless you request it. Basic legal pages are included."),
 ],
 pkg_p="Choose Vitrine for one business or a single offer, Atelier for separate service pages, or Maison if your customers need a larger or bilingual website.",
 local_h="Remote work, without sales calls",
 local_p="Desire Agency is a sole proprietorship based in Portugal. You can review the demos, send your brief and approve your website online. Prices are published in euros.",
 local_links=True,
 market_slug="global",
 faqs=[COMMON["cost"],COMMON["pay"],PAY_FAQ,COMMON["time"],COMMON["remote"],COMMON["own"],COMMON["monthly"],COMMON["b2b"]],
 cta="Tell us about your business",
 hint="Include your country, the type of business you run and your current website, if you have one."
),
dict(slug="uk", key="uk", label="UK businesses", nav="UK", lang="en-GB", locale="en_GB",
 title="Website Design for Small Businesses in the UK | Desire Agency",
 desc=f"Fixed written quotes for websites for UK small businesses. Mobile-first sites from {V}, built remotely by email. No deposit; pay after you approve the site.",
 eyebrow="For UK businesses · Remote web design",
 h1="Website design for small businesses across the UK",
 lede=f"Replace an outdated website, or give your business a home beyond social media. We build fast, mobile-first websites for UK shops, cafés, trades and service businesses, from {V}, with a written quote before work begins.",
 hero="handyman", demos=["handyman","cafe","barbearia"], featured="Vitrine",
 section_h="What a UK customer needs to see before getting in touch",
 section_p="Your website should answer the practical questions quickly. These are the sections we typically plan with a small business.",
 cards=[
  ("Services and prices in plain English","Put your services and starting prices into readable text, written in British English. Visitors should not have to open a PDF or scroll through social posts to understand what you offer."),
  ("Your town and service area","For a shop or café, show the address, opening hours and directions. For a mobile service, list the towns and areas you cover so people know whether to enquire."),
  ("One clear way to contact you","Choose a tap-to-call button, WhatsApp or a contact form as the main action on the page. We link your existing profiles where relevant."),
  ("Consistent details across Google and your site","At launch, we check that your Google profile shows the same business name, address, opening hours and phone number, and that its website, call and directions buttons work."),
  ("No mandatory monthly subscription",f"The website is a one-off project. Care at {C} per month is optional and covers hosting, uptime checks, backups and small content changes."),
  ("A UK example you can open now","Tidy Joist is our demonstration website for a fictional handyman business in Bristol. Open it on your phone to see how services, areas and quote requests fit together."),
 ],
 pkg_p=f"A single-location shop can start with Vitrine from {V}. If you want separate pages for several services, Atelier from {A} gives you three to five pages.",
 local_h="Working with a UK business from Portugal",
 local_p="We are based in Portugal and do not have a UK office. The whole project runs remotely by email, from the first enquiry to the final review. Our prices are in euros (EUR); your bank or payment provider may charge currency conversion or transfer fees.",
 market_slug="uk",
 faqs=[COMMON["cost"],
  ("Which currency will I be quoted in, and how do I pay?", f"We quote in euros. Vitrine starts at {V}, Atelier at {A} and Maison at {M}. You receive the exact scope and price in a written quote before we start. " + PAY + " Check with your bank about any conversion or international transfer fees."),
  ("Do you have an office in the UK?", "No. Desire Agency is based in Portugal and works remotely. We handle UK projects by email, and you do not need to attend a meeting or a sales call."),
  ("Can I keep my existing domain, such as a .co.uk domain?", "Yes, an existing domain can be connected to your new website. The domain remains in your name. Tell us which domain you use when you request a quote."),
  COMMON["pay"],PAY_FAQ,COMMON["time"],COMMON["b2b"]],
 cta="Get a written quote for your UK business",
 hint="Tell us your town or service area, what your business does and whether you already have a domain."
),
dict(slug="ireland", key="ireland", label="Irish businesses", nav="Ireland", lang="en-IE", locale="en_IE",
 title="Web Design for Small Businesses in Ireland | Desire Agency",
 desc=f"Remote website design for Irish small businesses, priced in euros from {V}. Written quote first, no deposit, and you own your website and domain.",
 eyebrow="For businesses in Ireland · Prices in euro",
 h1="Web design for small businesses in Ireland",
 lede=f"A fast, modern website for your café, salon, shop or service business in Ireland. Prices start at {V}, with no deposit and no compulsory monthly subscription. You review and approve the website before you pay.",
 hero="cafe", demos=["cafe","barbearia","sapateiro"], featured="Atelier",
 section_h="Help local customers in Ireland find the essentials",
 section_p="From a neighbourhood café to a service business covering several towns, the website starts with what your customers need to know.",
 cards=[
  ("Show where to find you","List your address and Eircode, opening hours and holiday closures, with a link to directions. In Atelier, an embedded map is optional."),
  ("Two languages for visitors",f"If Irish or international visitors need more than one language, Maison offers up to eight pages in two languages chosen from English, Portuguese and German, including a switcher and hreflang settings."),
  ("A simple page or several services","Put a compact offer on one Vitrine page, or use Atelier to separate your services, menu, gallery and contact information."),
  ("Keep your existing booking tool","Already take appointments or reservations through another service? We can add a clear link to it. Building a new booking system is not part of the standard packages."),
  ("Your domain, your files","You own the files after handover. If you already have a domain, such as an .ie domain, we can connect it and it stays in your name."),
  ("An Irish café demo","Linden & Oat is a fictional neighbourhood café in Dublin. Its demo website shows a menu board, today’s bake, cake and catering orders, and opening hours."),
 ],
 pkg_p=f"All prices are in euro. Start with Vitrine from {V}, or choose Atelier from {A} if you need separate pages for your services and contact details.",
 local_h="Remote service for businesses throughout Ireland",
 local_p="We are based in Portugal and work with businesses across Ireland by email. We do not have an office in Ireland. Your enquiry, quote and revisions are handled in writing.",
 market_slug="ireland",
 faqs=[COMMON["cost"],
  ("Are your prices for Irish businesses in euro?", f"Yes. Prices are published in euro: Vitrine from {V}, Atelier from {A}, Maison from {M}, and optional Care at {C} per month. Payment is by SEPA bank transfer in euros (EUR) only. UK businesses can pay in euros via SEPA. If your bank is outside the SEPA area, you can send the euro amount by SEPA transfer, for example through Wise, to our SEPA account."),
  ("Can you connect my existing .ie domain?", "Yes. An existing domain can be connected to the new website, and it remains registered in your name. Send us the domain with your enquiry."),
  ("Can the website be available in more than one language?", f"Yes. Maison, from {M}, includes up to eight pages in two languages from English, Portuguese and German, with a language switcher."),
  COMMON["pay"],PAY_FAQ,COMMON["time"],COMMON["b2b"]],
 cta="Get a written quote for your Irish business",
 hint="Tell us where your business is, which services you offer and whether you already have a website."
),
dict(slug="restaurants-cafes", key="food", label="Restaurants & cafés", nav="Restaurants & cafés", lang="en", locale="en_GB",
 title="Restaurant & Café Website Design | Desire Agency",
 desc=f"Mobile-first websites for restaurants and cafés, from {V}. Show your menu, opening hours and location, with optional bilingual pages. Pay after approval.",
 eyebrow="Restaurants & cafés · Worldwide",
 h1="Restaurant and café websites with your menu easy to read",
 lede=f"Give guests your menu, opening hours and directions on a website that works on their phone. We build sites for independent restaurants and cafés from {V}, remotely and with a written quote first.",
 hero="tasca", demos=["tasca","cafe"], featured="Vitrine",
 section_h="What guests look for before they visit",
 section_p="A restaurant website does not need to be complicated. It needs to make the next visit easy to plan.",
 cards=[
  ("A menu written as text","We turn the menu you supply into readable sections with dish descriptions and prices. It is easier to read on a phone than a photo of a printed menu, and search engines can read it."),
  ("Opening hours guests can rely on","Show opening hours and closed days clearly. At launch, we check that your Google profile matches your website."),
  ("A simple way to request a table","Choose a call button, WhatsApp or a contact form as the main action. If you already use a reservation service, we can link to it."),
  ("Cake and catering enquiries","Cafés can include a section explaining how to enquire about custom cakes or catering. Linden & Oat, our fictional Dublin café, shows one way to do this."),
  ("A second language for visitors",f"Maison, from {M}, includes up to eight pages in two languages from English, Portuguese and German, with a language switcher and separate SEO settings."),
  ("Updates after launch",f"When your menu or hours change, optional Care at {C} per month includes up to 30 minutes of small content changes each month."),
 ],
 pkg_p="Vitrine suits a single page with your menu, hours and location. Choose Atelier for separate pages, or Maison for a bilingual restaurant website with a larger menu.",
 local_h="Know what is included before you choose",
 local_p="Online shops, payment checkout and booking systems are not included in the standard packages. If you already use a delivery, ordering or reservation provider, mention it in your enquiry so the quote can include a link to that service.",
 market_slug="restaurants-cafes",
 faqs=[
  ("How much does a restaurant or café website cost?", PRICE_A),
  ("Can you put our existing menu on the website?", "Yes. Send us your current menu, including prices and any allergen information you want to display. We set it out as readable text. Please make sure the information you supply is accurate and up to date."),
  ("Do you include online ordering or restaurant bookings?", "No. Online shops and booking systems are not included in the standard packages. Your website can link to an ordering or reservation service you already use, or offer a call, WhatsApp or contact-form option."),
  ("Can visitors switch between two languages?", f"Yes, with Maison from {M}. It includes up to eight pages in two languages from English, Portuguese and German."),
  COMMON["pay"],PAY_FAQ,COMMON["time"],COMMON["monthly"]],
 cta="Get a written quote for your restaurant or café",
 hint="Tell us about your venue, its location and whether you need one language or two."
),
dict(slug="tradesmen", key="trades", label="Tradespeople", nav="Trades", lang="en", locale="en_GB",
 title="Fast Website Design for Tradespeople | Desire Agency",
 desc=f"Fast, mobile-first websites for tradespeople, plumbers, electricians and handymen, from {V}. Show your services and area and make quote requests easy.",
 eyebrow="Tradespeople & repair businesses · Worldwide",
 h1="Fast websites for tradespeople and repair businesses",
 lede=f"When someone needs a repair or a quote, your website should show what you do, where you work and how to reach you. We build mobile-first sites for trade businesses from {V}. No deposit, and you pay after approving the site.",
 hero="handyman", demos=["handyman","sapateiro"], featured="Atelier",
 section_h="Make it easy for a customer to ask for a quote",
 section_p="The project is handled by email, so there are no sales calls to fit between jobs.",
 cards=[
  ("Your services and starting prices","List the jobs you take on as readable text. If you provide starting prices, show them alongside the service so customers know what to expect."),
  ("The areas you cover","Name the towns or regions you serve. Customers outside your area can see that before calling, and customers inside it can get in touch."),
  ("One main action on mobile","A tap-to-call button, WhatsApp button or contact form gives visitors a clear next step while they are standing in front of the problem."),
  ("Photos of your own work","Send us photos of completed jobs and we can use them to show the kind of work you do. Photography itself is not included in the packages."),
  ("Separate pages for different trades or services",f"Atelier, from {A}, includes three to five pages. For example, you could use a home page, two service pages and a contact page."),
  ("Matching details on Google","At launch, we compare your business name, address, hours and phone number with your Google profile and check the website, call and directions buttons."),
 ],
 pkg_p=f"Vitrine from {V} covers a straightforward trade business on one page. Atelier from {A} is a better fit when several services each need their own page.",
 local_h="For sole traders and trade companies",
 local_p="This service is for businesses: sole traders, independent contractors and companies. If all you have today is a social profile or a listing, start by telling us your services and the area you cover.",
 market_slug="tradesmen",
 faqs=[
  ("How much does a website for a trade business cost?", PRICE_A),
  ("I don't have a website yet. Can you still build one?", "Yes. Send us a description of your business, your services, your service area and your contact details. You will receive a written quote first."),
  ("Can customers send photos of the job?", "Our Tidy Joist and Sapataria Meia-Sola demos show examples of quote requests with photos. Tell us if you need photo requests; we will confirm the exact contact setup in your written quote."),
  COMMON["remote"],COMMON["pay"],PAY_FAQ,COMMON["time"],COMMON["own"]],
 cta="Get a written quote for your trade business",
 hint="Include your trade, the areas you cover and how you prefer customers to contact you."
),
dict(slug="salons", key="salons", label="Salons & barbershops", nav="Salons", lang="en", locale="en_GB",
 title="Hair Salon & Barbershop Website Design | Desire Agency",
 desc=f"Websites for hair salons, beauty salons and barbershops, from {V}. Show services and prices and link to your existing booking tool. No deposit.",
 eyebrow="Salons & barbershops · Worldwide",
 h1="Websites for hair salons and barbershops",
 lede=f"Show your services, prices and opening hours on a fast website built for phones, and send clients to the booking tool you already use. Websites for salons and barbershops start at {V}.",
 hero="barbearia", demos=["barbearia","cafe"], featured="Vitrine",
 section_h="What clients want to know before choosing a salon",
 section_p="Keep the practical information close to your photos, especially on a phone.",
 cards=[
  ("Services, prices and duration","Replace a photo of your price list with readable text. Provide the service names, prices and approximate durations, and we will organise them into clear sections."),
  ("A link to your existing booking tool","Keep using your current booking service. We add a prominent link to it, or a WhatsApp button or contact form for appointment enquiries."),
  ("Your work in your own photos","Use photos of your salon, team and finished work. We arrange the images you supply; professional photography is not included."),
  ("Opening hours and directions","Show opening hours, days off and directions together. At launch, we check that these details match your Google profile."),
  ("One page or a dedicated gallery",f"Vitrine from {V} puts the essentials on one long page. Atelier from {A} allows three to five pages, for example home, services, gallery and contact."),
  ("Easy updates to prices and holiday hours",f"Optional Care at {C} per month includes up to 30 minutes of small content changes per month, such as updated prices or holiday opening hours."),
 ],
 pkg_p="Vitrine is usually enough for a salon that needs a price list, photos and a booking link. Atelier gives you room for separate gallery and team pages.",
 local_h="Keep the booking system you already use",
 local_p="The barbershop demo contains a demonstration booking feature. Standard packages do not include building a new booking system; your site can link to your existing one.",
 market_slug="salons",
 faqs=[
  ("How much does a salon or barbershop website cost?", PRICE_A),
  ("Can I keep my current salon booking system?", "Yes. Send us the link to the booking tool you use, and we can add a clear button to it. Building a new booking system is not included in the standard packages."),
  ("Is the booking feature in your barbershop demo included?", "The demo shows a fictional barbershop and includes a demonstration booking feature to illustrate the experience. A custom booking system is not part of the standard packages; the written quote lists exactly what your website will contain."),
  ("What can I do when my prices change?", f"You own the website files. Optional Care at {C} per month includes up to 30 minutes of small content changes each month. A self-editing content management system is not included."),
  COMMON["pay"],PAY_FAQ,COMMON["time"],COMMON["b2b"]],
 cta="Get a written quote for your salon",
 hint="Include your location, the services you offer and the booking tool you use, if any."
),
]

EXTRA_CSS = """
/* Landing-page layout; colours and typography come from the existing css/site.css. */
.lp-wrap{width:min(100% - 2rem,1120px);margin-inline:auto}
body{margin:0;background:var(--bg);color:var(--ink)}
.lp-header{border-bottom:1px solid var(--line);background:var(--bg)}
.lp-header .lp-wrap{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding-block:1rem}
.lp-brand{display:flex;align-items:center;gap:.65rem;color:var(--ink);text-decoration:none;font-weight:750;font-size:1.1rem;white-space:nowrap}
.lp-brand svg{width:38px;height:38px;flex:none}
.lp-brand small{display:block;color:var(--muted);font-size:.72rem;font-weight:450;line-height:1.3}
.lp-nav{margin-left:auto;display:flex;align-items:center;gap:1.1rem;flex-wrap:wrap}
.lp-nav a,.lp-foot a,.lp-crumb a{color:var(--ink-2);text-decoration:none}
.lp-nav a:hover,.lp-foot a:hover{color:var(--accent);text-decoration:underline}
.lp-nav a[aria-current=page]{color:var(--accent)}
.lp-nav .lp-btn{color:var(--accent-ink)}
.lp-toggle{display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--line-2);background:var(--surface);color:var(--ink);border-radius:10px;width:40px;height:40px;cursor:pointer;font-size:1rem}
.lp-crumb{font-size:.85rem;color:var(--muted);padding:1.2rem 0 0}
.lp-crumb ol{display:flex;flex-wrap:wrap;gap:.4rem;list-style:none;padding:0;margin:0}
.lp-crumb li+li:before{content:"/";margin-right:.4rem}
.lp-hero{padding:3rem 0 4rem;display:grid;grid-template-columns:1.08fr .92fr;gap:3rem;align-items:center}
.lp-eyebrow{color:var(--accent);font-size:.8rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;margin:0 0 1rem}
.lp h1{font-size:clamp(2.25rem,4.7vw,4rem);line-height:1.06;letter-spacing:-.045em;margin:0 0 1.4rem;color:var(--ink)}
.lp h2{font-size:clamp(1.7rem,3vw,2.5rem);line-height:1.15;letter-spacing:-.03em;margin:0 0 1rem;color:var(--ink)}
.lp h3{font-size:1.15rem;line-height:1.3;margin:0 0 .6rem;color:var(--ink)}
.lp p,.lp li{line-height:1.65}
.lp .lp-lede{font-size:1.15rem;color:var(--ink-2);max-width:60ch;margin:0 0 1.6rem}
.lp-actions{display:flex;gap:.75rem;flex-wrap:wrap;align-items:center}
.lp a.lp-btn,.lp-nav a.lp-btn{display:inline-flex;justify-content:center;align-items:center;gap:.4rem;min-height:46px;padding:.7rem 1.15rem;border-radius:12px;font-weight:650;text-decoration:none;border:1px solid transparent;line-height:1.3}
.lp-btn{display:inline-flex}
a.lp-primary{background:var(--accent);color:var(--accent-ink)!important}
a.lp-primary:hover{background:var(--accent-2)}
a.lp-secondary{border-color:var(--line-2)!important;color:var(--ink);background:var(--surface)}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.lp-trust{display:flex;flex-wrap:wrap;gap:.45rem 1.1rem;list-style:none;padding:0;margin:1.4rem 0 0;color:var(--muted);font-size:.88rem}
.lp-trust li:before{content:"✓";color:var(--good);font-weight:700;margin-right:.4rem}
.lp-visual{position:relative;padding:1.25rem;background:radial-gradient(circle at 85% 0%,rgba(180,92,255,.3),transparent 55%),linear-gradient(145deg,#15132e,#07071a);border:1px solid #2d2a46;border-radius:var(--radius-l);box-shadow:var(--shadow-l)}
.lp-browser{display:flex;align-items:center;gap:6px;padding:0 .1rem .8rem;color:#c6c1dc;font-size:.78rem}
.lp-browser i{width:9px;height:9px;background:#5d5878;border-radius:50%;display:inline-block}
.lp-browser span{margin-left:.5rem}
.lp-visual img{display:block;width:100%;height:auto;border-radius:12px}
.lp-visual figcaption{color:#e5e1f2;font-size:.85rem;margin:1rem 0 0;display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap}
.lp-visual figcaption a{color:#fff;text-underline-offset:3px}
.lp-section{padding:3.8rem 0;border-top:1px solid var(--line)}
.lp-alt{background:var(--bg-2)}
.lp-head{max-width:760px;margin-bottom:2rem}
.lp-head p:last-child{color:var(--ink-2);margin-bottom:0}
.lp-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem}
.lp-two{grid-template-columns:repeat(2,minmax(0,1fr));max-width:900px}
.lp-four{grid-template-columns:repeat(4,minmax(0,1fr))}
.lp-card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:1.45rem;min-width:0}
.lp-card p{color:var(--ink-2);margin:0}
.lp-demo{padding:0;overflow:hidden;display:flex;flex-direction:column;text-decoration:none;color:var(--ink);transition:transform .2s,border-color .2s}
a.lp-demo:hover{transform:translateY(-3px);border-color:var(--accent)}
.lp-demo img{width:100%;height:auto;aspect-ratio:8/5;object-fit:cover;object-position:top;display:block;border-bottom:1px solid var(--line)}
.lp-demo-body{padding:1.2rem;display:flex;flex:1;flex-direction:column}
.lp-tag{font-size:.75rem;color:var(--muted);font-weight:600;margin:0 0 .5rem!important;text-transform:uppercase;letter-spacing:.04em}
.lp-more{display:inline-block;margin-top:1rem;color:var(--accent);font-weight:650;text-decoration:none}
.lp-demo .lp-more{margin-top:auto;padding-top:1rem}
.lp-price{border-top:3px solid var(--line-2);display:flex;flex-direction:column}
.lp-price.featured{border-color:var(--accent);box-shadow:var(--shadow)}
.lp-badge{color:var(--accent);font-size:.76rem;font-weight:700;min-height:1.4rem;margin-bottom:.4rem}
.lp-amount{font-size:2.3rem;font-weight:750;letter-spacing:-.04em;line-height:1.2;margin:.3rem 0 1rem;color:var(--ink)!important}
.lp-amount small{font-size:.9rem;letter-spacing:0;font-weight:450;color:var(--muted)}
.lp-price ul,.lp-check{padding-left:1.15rem;margin:0 0 1.2rem;color:var(--ink-2)}
.lp-price li{margin:.4rem 0}
.lp-meta{font-size:.88rem;border-top:1px solid var(--line);padding-top:.8rem;margin-top:auto!important}
.lp-included{margin-top:1.5rem;display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.lp-note{font-size:.88rem;color:var(--muted)!important;margin:1rem 0 0!important}
.lp-proof{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:1.5rem 0}
.lp-score{padding:1.7rem;border:1px solid var(--line);border-radius:var(--radius-l);background:var(--surface)}
.lp-score.ours{border-color:var(--accent)}
.lp-score .big{font-size:4.5rem;line-height:1;font-weight:780;letter-spacing:-.06em;margin:.5rem 0;color:var(--ink)}
.lp-score.ours .big{color:var(--good)}
.lp-bar{height:9px;background:var(--bg-2);border:1px solid var(--line);border-radius:99px;overflow:hidden;margin:1rem 0}
.lp-bar span{display:block;height:100%;background:var(--muted);border-radius:99px}
.ours .lp-bar span{background:var(--good)}
.lp-score dl{display:flex;justify-content:space-between;gap:1rem;margin:.9rem 0 0;flex-wrap:wrap}
.lp-score dt{color:var(--muted);font-size:.9rem}.lp-score dd{margin:0;font-weight:700}
.lp-steps{list-style:none;padding:0;margin:0;counter-reset:step}
.lp-steps li:before{counter-increment:step;content:"0" counter(step);display:block;color:var(--accent);font-weight:750;font-family:var(--mono);margin-bottom:.8rem}
.lp-faq{max-width:860px}
.lp-faq details{border:1px solid var(--line);background:var(--surface);border-radius:12px;margin-bottom:.65rem;padding:0 1.2rem}
.lp-faq summary{cursor:pointer;padding:1.1rem 0;font-weight:650;color:var(--ink)}
.lp-faq details p{margin:0 0 1.2rem;color:var(--ink-2)}
.lp-cta{background:radial-gradient(circle at 100% 0%,rgba(180,92,255,.28),transparent 50%),#07071a;border-radius:var(--radius-l);padding:clamp(1.5rem,5vw,3.5rem);margin-block:3rem;color:#f4f4f7}
.lp .lp-cta h2{color:#fff}.lp-cta p{color:#d9d4ea;max-width:65ch}
.lp .lp-cta a.lp-secondary{color:#fff;background:transparent;border-color:#77718f!important}
.lp-cta .lp-actions{margin-top:1.5rem}
.lp-foot{border-top:1px solid var(--line);padding:2.5rem 0;font-size:.9rem}
.lp-foot-grid{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:2rem}
.lp-foot h3{font-size:1rem;margin:0 0 .8rem}
.lp-foot ul{list-style:none;padding:0;margin:0}
.lp-foot li{margin:.45rem 0}
.lp-foot p{color:var(--muted)}
.lp-bottom{margin-top:2rem;padding-top:1.2rem;border-top:1px solid var(--line);display:flex;gap:1rem;flex-wrap:wrap;color:var(--muted)}
.lp-skip{position:absolute;left:1rem;top:-100px;background:var(--surface);padding:.6rem 1rem;z-index:20}
.lp-skip:focus{top:.5rem}
.lp-draft{background:var(--warn);color:var(--ad-ink);text-align:center;padding:.45rem 1rem;font-size:.8rem}
@media(max-width:900px){
 .lp-hero{grid-template-columns:1fr;gap:2rem;padding-top:2rem}
 .lp-four{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lp-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lp-header .lp-wrap{flex-wrap:wrap}
 .lp-nav{order:3;width:100%;gap:.6rem 1.2rem;font-size:.9rem}
 .lp-header .lp-nav a.lp-btn{display:none}
}
@media(max-width:600px){
 .lp-grid,.lp-grid.lp-two,.lp-grid.lp-four,.lp-proof,.lp-included{grid-template-columns:1fr}
 .lp-hero{padding:1.7rem 0 2.5rem}
 .lp-section{padding:2.7rem 0}
 .lp-foot-grid{grid-template-columns:1fr 1fr}
 .lp-foot-grid>div:first-child{grid-column:1/-1}
 .lp-visual{padding:.75rem}
 .lp-actions .lp-btn{width:100%;box-sizing:border-box}
 .lp-brand{font-size:1rem}
}

/* Conversion improvements */
.lp main [id],.lp main section{scroll-margin-top:1rem}
html:has(body.lp){scroll-padding-bottom:5rem}
.lp a.lp-textlink{color:var(--ink-2);text-underline-offset:4px;display:inline-flex;align-items:center;min-height:44px;padding:.3rem .4rem;font-weight:550}
.lp .lp-hero-note{font-size:.86rem;margin-top:.65rem!important}
.lp-quick{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem;margin:0 0 3rem;padding:1.2rem 1.4rem;border:1px solid var(--line);border-radius:var(--radius);background:var(--bg-2)}
.lp-quick div{min-width:0}.lp-quick strong{display:block;color:var(--ink);font-size:1rem}.lp-quick span{display:block;color:var(--ink-2);font-size:.88rem;line-height:1.5;margin-top:.2rem}
.lp a.lp-concept{display:grid;grid-template-columns:minmax(0,280px) 1fr;gap:1.4rem;align-items:center;margin-top:1.5rem;padding:0;overflow:hidden;text-decoration:none;color:var(--ink)}
.lp-concept img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;aspect-ratio:8/5}
.lp-concept-body{padding:1.2rem 1.2rem 1.2rem 0}
.lp-demo-actions{display:flex;gap:1rem 1.5rem;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-top:1.5rem}
.lp-demo-actions>*{margin:0}
.lp-swipe{display:none}
.lp a.lp-package{display:flex;margin-top:1rem;text-align:center}
.lp-contact-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(1.5rem,4vw,3rem);align-items:start}
.lp-form{display:grid;gap:1rem;background:var(--surface);color:var(--ink);border:1px solid var(--line-2);border-radius:var(--radius);padding:clamp(1.1rem,3vw,1.8rem);position:relative}
.lp-form label{display:grid;gap:.35rem;font-size:.92rem;font-weight:600;color:var(--ink)}
.lp-form input,.lp-form select,.lp-form textarea{box-sizing:border-box;width:100%;min-width:0;min-height:48px;padding:.7rem .85rem;border:1px solid var(--line-2);border-radius:10px;background:var(--bg);color:var(--ink);font:inherit;font-size:16px;font-weight:400}
.lp-form textarea{resize:vertical;min-height:120px}
.lp-form input:focus-visible,.lp-form select:focus-visible,.lp-form textarea:focus-visible{outline:3px solid var(--accent);outline-offset:1px}
.lp-form-row{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.lp .lp-form p{margin:0;color:var(--ink-2);font-size:.84rem;max-width:none}
.lp .lp-form a{color:var(--accent);text-underline-offset:3px}
.lp-form button[type=submit]{width:100%;min-height:50px;border:0;border-radius:12px;background:var(--accent);color:var(--accent-ink);font:inherit;font-weight:700;cursor:pointer;padding:.75rem 1rem}
.lp-form button[type=submit]:hover{background:var(--accent-2)}
.lp-hp{position:absolute!important;left:0;top:0;width:1px!important;height:1px!important;margin:0!important;padding:0!important;overflow:hidden!important;clip-path:inset(50%)!important}
.lp .lp-cta .lp-contact-copy ul{list-style:none;padding:0;margin:1.2rem 0;display:grid;gap:.6rem;color:#e5e1f2}
.lp-cta .lp-contact-copy li:before{content:"✓";color:#ff9cf0;margin-right:.55rem;font-weight:700}
.lp .lp-cta a.lp-email{color:#fff;text-decoration:underline;text-underline-offset:4px;overflow-wrap:anywhere;font-weight:650}
.lp-email-row{display:flex;align-items:center;gap:.5rem;flex-wrap:wrap}
.lp-copy{background:transparent;color:#fff;border:1px solid #77718f;border-radius:10px;min-height:40px;padding:.35rem .75rem;font:inherit;font-size:.82rem;cursor:pointer}
.lp-copy[hidden]{display:none}
.lp .lp-cta .lp-thanks{display:none;margin-bottom:1rem;padding:1rem;border-radius:12px;background:#fff;color:#120f1c;font-weight:650}
.lp .lp-cta .lp-thanks:target,.lp .lp-cta .lp-thanks.is-visible{display:block}
.lp-about{display:grid;grid-template-columns:1fr 1fr;gap:2rem;align-items:center}
.lp-about address{font-style:normal;color:var(--ink-2);line-height:1.7}
.lp-about address a{color:var(--accent);overflow-wrap:anywhere}
.lp-sticky{display:none}
.lp-faq-more{margin-top:1rem}
.lp .lp-faq-more>summary{border:1px dashed var(--line-2);border-radius:12px;padding:1rem 1.2rem;color:var(--ink)}
.lp-faq-more[open]>summary{margin-bottom:.65rem}
@media(max-width:900px){
 .lp-contact-grid,.lp-about{grid-template-columns:1fr}
 .lp-header .lp-wrap{padding-block:.65rem;gap:.25rem 1rem}
 .lp-nav{gap:0 1.2rem}
 .lp-nav a{display:inline-flex;align-items:center;min-height:40px}
 .lp .lp-nav a.lp-btn,.lp-header .lp-nav a.lp-btn{display:none}
}
@media(max-width:600px){
 .lp-crumb{padding-top:.7rem;font-size:.76rem}
 .lp-hero{padding:1.15rem 0 1.8rem;gap:1.5rem}
 .lp-eyebrow{margin-bottom:.65rem;font-size:.72rem;line-height:1.4}
 .lp h1{font-size:clamp(2rem,9vw,2.65rem);line-height:1.08;margin-bottom:1rem;text-wrap:balance}
 .lp .lp-lede{font-size:1rem;line-height:1.5;margin-bottom:1.15rem}
 .lp-hero .lp-actions{gap:.35rem .5rem;justify-content:center}
 .lp-hero .lp-actions a.lp-textlink{font-size:.92rem;text-align:center;justify-content:center}
 .lp-trust{margin-top:.85rem;gap:.25rem .9rem;font-size:.8rem}
 .lp-quick{grid-template-columns:1fr;gap:.7rem;margin-bottom:1.8rem;padding:1rem}
 .lp-quick div{display:grid;grid-template-columns:6.6rem 1fr;gap:.6rem}
 .lp-quick strong,.lp-quick span{font-size:.85rem;margin:0;line-height:1.4}
 .lp-section{padding:2.3rem 0}
 .lp-head{margin-bottom:1.3rem}
 .lp a.lp-concept{grid-template-columns:1fr;gap:0}
 .lp-concept-body{padding:1.1rem}
 .lp-form-row{grid-template-columns:1fr}
 .lp-cta{padding:1.25rem;margin-block:1.8rem}
 #demos .lp-grid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-inline:0;padding:.15rem .15rem .7rem;gap:.8rem;overscroll-behavior-x:contain}
 #demos .lp-demo{flex:0 0 88%;scroll-snap-align:start}
 .lp .lp-swipe{display:block;margin:0 0 .7rem;color:var(--muted);font-size:.82rem}
 .lp-sticky{display:flex;align-items:center;gap:.65rem;position:fixed;z-index:30;left:0;right:0;bottom:0;padding:.65rem 1rem calc(.65rem + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--line-2);box-shadow:0 -8px 24px rgba(0,0,0,.15);transform:translateY(110%);visibility:hidden;transition:transform .2s,visibility .2s}
 .lp-sticky.is-visible{transform:translateY(0);visibility:visible}
 .lp-sticky a{flex:1;width:100%;box-sizing:border-box}
}
@media(prefers-reduced-motion:reduce){.lp-sticky{transition:none}}
@media print{.lp-sticky{display:none!important}}

@media(max-width:900px){
 .lp-contact-grid{display:flex;flex-direction:column;gap:1.25rem}
 .lp-contact-copy{display:contents}
 .lp-contact-intro{order:1}
 .lp-form{order:2;width:100%;box-sizing:border-box}
 .lp-contact-extra{order:3}
 .lp-contact-intro h2{font-size:1.8rem}
}
@media(max-width:600px){
 .lp a.lp-concept{grid-template-columns:1fr}
 .lp-concept img{aspect-ratio:2/1}
}

@media(min-width:901px){
 .lp-contact-intro{grid-column:1;grid-row:1;align-self:start}
 .lp-contact-extra{grid-column:1;grid-row:2;align-self:start}
 .lp-contact-grid>.lp-form{grid-column:2;grid-row:1 / span 2}
 .lp-contact-grid{row-gap:0;align-content:start;grid-template-rows:auto 1fr}
 .lp-contact-grid::after{content:"";grid-column:1;grid-row:3}
}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}
.lp-featured{margin-top:1.5rem}
@media(max-width:600px){
 #demos .lp-featured{margin-top:0}
 .lp .lp-featured-swipe{margin-top:1.5rem}
}
"""

source = (REPO / "index.html").read_text(encoding="utf-8")
logo = re.search(r'<svg class="brand-mark".*?</svg>', source, re.S).group(0)
logo = logo.replace('class="brand-mark"', 'width="38" height="38"')

def path_of(p):
    return "/en/" + (p["slug"] + "/" if p["slug"] else "")

def link(p, target, fragment=""):
    if args.publish:
        return path_of(target) + fragment
    current_dir = Path(path_of(p).strip("/"))
    dest = Path(path_of(target).strip("/")) / "index.html"
    return Path(os.path.relpath(dest, current_dir)).as_posix() + fragment

def image(slug, eager=False):
    d = DEMOS[slug]
    src = f"/img/demos/{slug}.svg" if args.publish else datauri(f"img/demos/{slug}.svg", "image/svg+xml")
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{src}" width="800" height="500" alt="Demo website for {E(d[0])}, a fictional business" {load} decoding="async">'


CONCEPTS = {'cafe-dublin-demo': ('Sorrel & Steam', 'Café · Dublin', 'Menu highlights, opening hours, directions and a demonstration contact form.'),
 'plumber-manchester-demo': ('Gable & Gasket Plumbing',
                             'Plumbing · Manchester',
                             'Emergency information, plumbing services, service areas and a demonstration call-back form.'),
 'hair-salon-cork-demo': ('Thistle & Shear', 'Hair salon · Cork', 'Hair services with prices, opening hours and a demonstration booking request.'),
 'restaurant-london-demo': ('Hearth & Juniper', 'Restaurant · London', 'Seasonal menu, private dining, opening hours and a demonstration table request.')}
PAGE_CONCEPT = {'global': ['cafe-dublin-demo', 'plumber-manchester-demo', 'hair-salon-cork-demo', 'restaurant-london-demo'],
 'uk': ['restaurant-london-demo', 'plumber-manchester-demo'],
 'ireland': ['cafe-dublin-demo', 'hair-salon-cork-demo'],
 'food': ['cafe-dublin-demo', 'restaurant-london-demo'],
 'trades': ['plumber-manchester-demo'],
 'salons': ['hair-salon-cork-demo']}

HERO_COPY = {
 "global": f"We build mobile-first websites that show what your business does and make it easy to get in touch. From {V}, with a free written quote before any work starts.",
 "uk": f"New websites and replacements for outdated ones, for businesses across the UK. From {V}, built remotely by email, with a free written quote first.",
 "ireland": f"A mobile-first website for your café, salon, shop or service business in Ireland. From {V}, with a free written quote and no compulsory subscription.",
 "food": f"Show guests your menu, opening hours and directions on a website made for their phone. For independent restaurants and cafés, from {V}, with a free written quote first.",
 "trades": f"Show customers what you do, where you work and how to reach you. Mobile-first websites for trade businesses from {V}, with a free written quote first.",
 "salons": f"Show your services, prices and opening hours on a website made for phones, and link to the booking tool you already use. From {V}, with a free written quote first.",
}

def asset(path):
    if args.publish:
        return "/" + path
    return datauri(path, "image/svg+xml" if path.endswith(".svg") else "image/jpeg")

def concept(p):
    selected = PAGE_CONCEPT[p["key"]]
    cards = []
    for slug in selected:
        name, kind, desc = CONCEPTS[slug]
        img = (f'<img src="{asset("img/landing-en/"+slug+".svg")}" width="800" height="500" loading="lazy" decoding="async" '
               f'alt="Demo website for {E(name)}, a fictional business">')
        info = (f'<p class="lp-tag">Demo – fictional business · {E(kind)}</p>'
                f'<h3>{E(name)}</h3><p>{E(desc)}</p><span class="lp-more">Open demo →</span>')
        if len(selected) == 1:
            return f'<a class="lp-card lp-concept" rel="nofollow" href="{SITE}/demo/{slug}/">{img}<div class="lp-concept-body">{info}</div></a>'
        cards.append(f'<a class="lp-card lp-demo" rel="nofollow" href="{SITE}/demo/{slug}/">{img}<div class="lp-demo-body">{info}</div></a>')
    cls = "lp-two" if len(selected) == 2 else "lp-four"
    return f'<p class="lp-swipe lp-featured-swipe">Swipe to see {len(selected)} more demo websites →</p><div class="lp-grid {cls} lp-featured">{"".join(cards)}</div>'

def contact(pkg=None):
    return "#contact"

def render(p):
    url = SITE + path_of(p)
    d = DEMOS[p["hero"]]
    subject = "Website enquiry – " + p["label"]
    included = (
        "What is included in the price?",
        f"Every website package includes a mobile-first design, one main contact action, technical SEO, basic legal pages, a check of your Google profile details and hosting with HTTPS for the first year. "
        f"Vitrine is a one-page site with two revision rounds; Atelier has up to five pages and two revision rounds; Maison has up to eight pages in two languages and three revision rounds. "
        f"Domain registry fees are separate. Shops, booking systems, member areas and other extras are not included and are quoted before work starts. Care at {C} per month is optional."
    )
    original = list(p["faqs"])
    timeline = next(x for x in original if x[0].startswith("How long"))
    payment_combined = (
        "When and how do I pay?",
        "You receive a written quote first and pay after you approve the website. There is no deposit. We hand over access and files once payment is received. "
        + PAY + (" UK businesses should check with their bank about conversion or transfer fees." if p["key"] == "uk" else "")
    )
    visible_faqs = [original[0], included, timeline, payment_combined]
    used = {q for q, _ in original[:1]} | {timeline[0], COMMON["pay"][0], "How do I pay?", "Which currency will I be quoted in, and how do I pay?"}
    more_faqs = [x for x in original if x[0] not in used]
    if not any(q == COMMON["b2b"][0] for q, _ in more_faqs):
        more_faqs.append(COMMON["b2b"])
    p = dict(p, faqs=visible_faqs + more_faqs)
    from urllib.parse import quote
    email_country = {"uk":"United Kingdom","ireland":"Ireland"}.get(p["key"], "")
    email_body = "Hello Desire Agency,\n\nI'd like a written quote for my business.\n\nBusiness name and what you do:\nCountry and town: " + email_country + "\nCurrent website (if any):\nWhat I need:\n"
    mailto = f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(email_body)}"
    faq_schema = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faqs"]]}
    crumbs = [(PAGES[0]["label"], SITE + "/en/")]
    if p["slug"]:
        crumbs.append((p["label"], url))
    breadcrumb = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs)]}
    area = {"uk":{"@type":"Country","name":"United Kingdom"},"ireland":{"@type":"Country","name":"Ireland"}}.get(p["key"])
    service = {"@context":"https://schema.org","@type":"Service","name":p["h1"],"serviceType":"Website design for businesses",
               "description":p["desc"],"url":url,
               "provider":{"@type":"Organization","name":"Desire Agency","url":SITE+"/","email":EMAIL,"founder":{"@type":"Person","name":"Saveliy Soroka"},"address":{"@type":"PostalAddress","addressLocality":"Lisbon","addressCountry":"PT"}},
               "audience":{"@type":"BusinessAudience","audienceType":"Small businesses"},
               "offers":[{"@type":"Offer","name":n,"url":url+"#pricing",
                          "priceSpecification":{"@type":"PriceSpecification","minPrice":num(n),"priceCurrency":"EUR"}}
                         for n in ("Vitrine","Atelier","Maison")]}
    if area: service["areaServed"] = area
    schemas = "\n".join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False).replace("</","<\\/")+"</script>" for x in (faq_schema,breadcrumb,service))

    if args.publish:
        styles = '<link rel="stylesheet" href="/fonts/inter.css" media="print" onload="this.media=\'all\'">\n<noscript><link rel="stylesheet" href="/fonts/inter.css"></noscript>\n<link rel="stylesheet" href="/css/site.css">\n<link rel="stylesheet" href="/css/landing-en.css">'
        icon = "/favicon.svg"
    else:
        styles = "<style>\n" + (REPO/"fonts/inter.css").read_text() + "\n" + (REPO/"css/site.css").read_text() + "\n" + EXTRA_CSS + "\n</style>"
        icon = datauri("favicon.svg","image/svg+xml")

    # Separate regional pages are distinct documents, not translations.
    # Only declare alternates where equivalent language versions exist.
    alternates = f'<link rel="alternate" hreflang="{p["lang"]}" href="{url}">'
    if p["key"] in ("global","uk","ireland"):
        cluster = [("en",PAGES[0]),("en-GB",PAGES[1]),("en-IE",PAGES[2]),("x-default",PAGES[0])]
        alternates = "\n".join(f'<link rel="alternate" hreflang="{h}" href="{SITE+path_of(t)}">' for h,t in cluster)

    nav = "".join(
        f'<a href="{link(p,t)}"' + (' aria-current="page"' if t is p else '') + f'>{E(t["nav"])}</a>'
        for t in (PAGES[1],PAGES[2]))
    nav += '<a href="#pricing">Pricing</a><a href="#demos">Demos</a>'
    cards = "".join(f'<article class="lp-card"><h3>{E(t)}</h3><p>{E(x)}</p></article>' for t,x in p["cards"])
    demo_cards = ""
    for s in p["demos"]:
        name,kind,href,desc = DEMOS[s]
        demo_cards += f'<a class="lp-card lp-demo" href="{SITE+href}">{image(s)}<div class="lp-demo-body"><p class="lp-tag">Demo – fictional business · {E(kind)}</p><h3>{E(name)}</h3><p>{E(desc)}</p><span class="lp-more">Open demo →</span></div></a>'

    pricing = ""
    for n in ("Vitrine","Atelier","Maison","Care"):
        name,typ,summary,features,_,monthly,delivery,revisions = PK[n]
        features = list(features)
        featured = n == p["featured"]
        badge = "A good starting point" if featured else typ
        amount = f'{E(price(n))}<small> / month</small>' if monthly else f'<small>from </small>{E(price(n))}'
        meta = "Cancel with 30 days’ notice" if monthly else f'{E(delivery)} · {E(revisions)} of revisions'.replace(" rounds of revisions"," revision rounds")
        pricing += f'<article class="lp-card lp-price{" featured" if featured else ""}" id="pkg-{n.lower()}"><div class="lp-badge">{E(badge)}</div><h3>{E(n)}</h3><p class="lp-amount">{amount}</p><p>{E(typ if featured else summary)}</p><ul style="margin-top:1rem">' + "".join(f"<li>{E(f)}</li>" for f in features) + f'</ul><p class="lp-meta">{meta}</p><a class="lp-btn lp-secondary lp-package" data-package="{E(n)}" href="{contact(n)}">Ask about {E(n)} →</a></article>'

    related = "".join(f'<a class="lp-card" style="text-decoration:none" href="{link(p,t)}"><h3>{E(t["h1"])}</h3><span class="lp-more" style="margin-top:0">{E(t["label"])} →</span></a>' for t in PAGES if t is not p)
    footlinks = "".join(f'<li><a href="{link(p,t)}">{E(t["label"])}</a></li>' for t in PAGES)
    faqs = "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in visible_faqs)
    faqs += '<details class="lp-faq-more"><summary>More questions</summary><div>' + "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in more_faqs) + '</div></details>'
    crumb = f'<nav class="lp-wrap lp-crumb" aria-label="Breadcrumb"><ol><li><a href="{SITE}/">Desire Agency</a></li>' + (f'<li><a href="{link(p,PAGES[0])}">International</a></li><li aria-current="page">{E(p["label"])}</li>' if p["slug"] else '<li aria-current="page">International</li>') + '</ol></nav>'
    robots = "index, follow" if args.publish else "noindex, nofollow"
    draft = "" if args.publish else '<div class="lp-draft">Draft for review — not published</div>'
    footer_logo = logo.replace('id="ng"','id="ng-footer"').replace('url(#ng)','url(#ng-footer)')

    og_url = SITE + "/img/landing-en/og-" + (p['slug'] or 'worldwide') + ".svg"
    og_alt = "Desire Agency – " + p['h1'] + ". Websites from " + V + ", no deposit."
    package_options = '<option value="Not sure yet">Not sure yet</option>' + "".join(
        '<option value="' + n + '">' + n + ' – ' + (price(n) + ' / month' if n == 'Care' else 'from ' + price(n)) + '</option>'
        for n in ("Vitrine","Atelier","Maison","Care"))
    utm_fields = "".join(
        '<input type="hidden" name="' + k + '" value="' + (E("landing_"+p["market_slug"]) if k == "utm_content" else "") + '">'
        for k in ("utm_source","utm_medium","utm_campaign","utm_content","utm_term"))
    placeholder = {
        "uk":"For example: I run a café in Bristol and need a website with our menu and opening hours.",
        "ireland":"For example: I run a salon in Cork and would like to replace my outdated website.",
        "food":"For example: We run a café and need our menu, opening hours and directions online.",
        "trades":"For example: I'm a plumber and want customers to see my services and request quotes.",
        "salons":"For example: I run a hair salon and need a website with prices and a link to my booking tool.",
        "global":"For example: I run a small shop and need a new website. My business is based in…"
    }[p["key"]]

    return f"""<!DOCTYPE html>
<html lang="{p['lang']}" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{robots}">
<title>{E(p['title'])}</title>
<meta name="description" content="{E(p['desc'])}">
<link rel="canonical" href="{url}">
{alternates}
<meta name="theme-color" content="#06060c">
<link rel="icon" href="{icon}" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Desire Agency">
<meta property="og:title" content="{E(p['title'])}">
<meta property="og:description" content="{E(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:secure_url" content="{og_url}">
<meta property="og:image:type" content="image/svg+xml">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(og_alt)}">
<meta property="og:locale" content="{p['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(p['title'])}">
<meta name="twitter:description" content="{E(p['desc'])}">
<meta name="twitter:image" content="{og_url}">
<meta name="twitter:image:alt" content="{E(og_alt)}">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
{styles}
{schemas}
</head>
<body class="lp">
<a class="lp-skip" href="#content">Skip to content</a>
{draft}
<header class="lp-header"><div class="lp-wrap">
<a class="lp-brand" href="{link(p,PAGES[0])}">{logo}<span>Desire Agency<small>Websites for small businesses</small></span></a>
<nav class="lp-nav" aria-label="Main">{nav}<a class="lp-btn lp-primary" href="{contact()}">Get a free written quote</a></nav>
<button class="lp-toggle" type="button" aria-label="Toggle light and dark theme">◐</button>
</div></header>
<main id="content">
{crumb}
<div class="lp-wrap">
<section class="lp-hero" aria-labelledby="hero-title">
<div>
<p class="lp-eyebrow">{E(p['eyebrow'])}</p>
<h1 id="hero-title">{E(p['h1'])}</h1>
<p class="lp-lede">{E(HERO_COPY[p['key']])}</p>
<div class="lp-actions"><a class="lp-btn lp-primary" id="hero-cta" href="{contact()}">Get a free written quote →</a><a class="lp-textlink" href="#demos">See demo websites</a></div>
<ul class="lp-trust"><li>No deposit</li><li>You own your website</li><li>For businesses only</li></ul>
<p class="lp-note lp-hero-note">Built by Saveliy Soroka, an independent web designer in Lisbon, Portugal. Everything by email. <a href="#about">Who is behind it</a></p>
</div>
<figure class="lp-visual" style="margin:0">
<div class="lp-browser"><i></i><i></i><i></i><span>Demo – fictional business</span></div>
{image(p['hero'],True)}
<figcaption><span>{E(d[0])} · {E(d[1])}</span><a href="{SITE+d[2]}">Open demo →</a></figcaption>
</figure>
</section>
<div class="lp-quick" aria-label="The offer at a glance">
<div><strong>From {V}</strong><span>One-off price. No compulsory monthly subscription.</span></div>
<div><strong>5–7 working days</strong><span>For a one-page website, starting with your complete briefing.</span></div>
<div><strong>Pay after approval</strong><span>No deposit. Payment by SEPA bank transfer in euros.</span></div>
</div>
</div></div>

<section class="lp-section lp-alt" id="demos"><div class="lp-wrap">
<div class="lp-head"><p class="lp-eyebrow">Explore the work</p><h2>Open a demo and try it on your phone</h2><p>These are clickable demonstration websites. Every business shown is fictional; the demos are not client projects.</p></div>
<p class="lp-swipe">Swipe to see {len(p['demos'])} demo websites →</p>
<div class="lp-grid{' lp-two' if len(p['demos'])==2 else ''}">{demo_cards}</div>
{concept(p)}
<div class="lp-demo-actions"><a class="lp-more" href="{SITE}/demos/en/">See all demo websites →</a><a class="lp-btn lp-primary" href="#contact">Request a quote for my business →</a></div>
</div></section>

<section class="lp-section" id="pricing"><div class="lp-wrap">
<div class="lp-head"><p class="lp-eyebrow">Packages and prices</p><h2>Business websites from {V}</h2><p>{E(p['pkg_p'])}</p></div>
<div class="lp-grid lp-four">{pricing}</div>
<p class="lp-note">All prices in euros. Prices are final. We are a Portuguese sole trader under the VAT exemption scheme (Art. 53 CIVA); for business clients outside Portugal, VAT is reverse-charged where applicable. Delivery times count from the complete briefing (texts, photos, logo and access), not from the first message.</p>
<div class="lp-included">
<article class="lp-card"><h3>Included in every website package</h3><ul class="lp-check" style="margin:0">
<li>Mobile-first design and one clear main action: WhatsApp, call or form</li>
<li>Technical SEO and basic legal pages; no tracking unless you ask for it</li>
<li>Hosting on GitHub Pages with HTTPS in the first year</li>
<li>You own the files; the domain is in your name</li>
<li>Google profile details checked at launch</li>
</ul></article>
<article class="lp-card"><h3>{E(p['local_h'])}</h3><p>{E(p['local_p'])}</p><p class="lp-note">{E(web['not'])} Domain registry fees are separate.</p></article>
</div>
</div></section>

<section class="lp-section lp-alt" id="services"><div class="lp-wrap">
<div class="lp-head"><p class="lp-eyebrow">What we build</p><h2>{E(p['section_h'])}</h2><p>{E(p['section_p'])}</p></div>
<div class="lp-grid">{cards}</div>
</div></section>

<section class="lp-section" id="process"><div class="lp-wrap">
<div class="lp-head"><p class="lp-eyebrow">How it works</p><h2>From your first email to launch</h2><p>Everything happens in writing. No sales calls.</p></div>
<ol class="lp-grid lp-four lp-steps">
<li class="lp-card"><h3>Send your enquiry</h3><p>Tell us about your business through the contact form or by email. We reply with questions or a free written quote.</p></li>
<li class="lp-card"><h3>Send your materials</h3><p>Agree on the written quote, then send your texts, photos, logo and any access needed. Delivery time starts when the briefing is complete.</p></li>
<li class="lp-card"><h3>Review your website</h3><p>We build the site and you review it. Vitrine and Atelier include two revision rounds; Maison includes three.</p></li>
<li class="lp-card"><h3>Approve, pay and launch</h3><p>You pay after approving the website, with no deposit. Access and files are handed over once payment is received, and the site goes live.</p></li>
</ol>
</div></section>

<section class="lp-section lp-alt" id="about"><div class="lp-wrap lp-about">
<div><p class="lp-eyebrow">Who you work with</p><h2>One person builds your website</h2>
<p>I'm Saveliy Soroka. Desire Agency is my one-person business in Lisbon, Portugal. I design websites exclusively for businesses and work with you remotely, in writing, from the first enquiry to launch.</p></div>
<article class="lp-card"><h3>Desire Agency</h3><address>Saveliy Soroka, sole proprietor<br>Av. Dom João II 36, 1998-017 Lisboa, Portugal<br><a href="{mailto}">{EMAIL}</a></address>
<p class="lp-note"><a href="{SITE}/legal/">Legal notice</a> · <a href="{SITE}/privacy/">Privacy policy</a></p></article>
</div></section>

<section class="lp-section" id="faq"><div class="lp-wrap">
<div class="lp-head"><p class="lp-eyebrow">FAQ</p><h2>Questions from business owners</h2></div>
<div class="lp-faq">{faqs}</div>
</div></section>

<div class="lp-wrap"><section class="lp-cta" id="contact" aria-labelledby="contact-title">
<p class="lp-thanks" id="obrigado" role="status">Thank you – your enquiry was sent. We will reply by email.</p>
<div class="lp-contact-grid">
<div class="lp-contact-copy">
<div class="lp-contact-intro">
<p class="lp-eyebrow" style="color:#ff9cf0">Free written quote · Businesses only</p>
<h2 id="contact-title">{E(p['cta'])}</h2>
<p>{E(p['hint'])}</p>
</div>
</div>
<form class="lp-form" id="enquiry-form" action="https://desire-contact.desire-studio-agency.workers.dev/" method="POST" accept-charset="UTF-8" aria-label="Request a written quote">
<input type="hidden" name="_subject" value="New enquiry (EN) – Websites">
<input type="hidden" name="_captcha" value="true">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{url}?enviado=1#obrigado">
<input type="hidden" id="origem" name="origem" value="en">
<input type="hidden" name="landing_page" value="{url}">
{utm_fields}
<div class="lp-hp" aria-hidden="true"><label>Leave empty<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
<div class="lp-form-row">
<label>Your name<input type="text" name="name" autocomplete="name" maxlength="120" required></label>
<label>Email<input type="email" name="email" autocomplete="email" inputmode="email" maxlength="160" required></label>
</div>
<div class="lp-form-row">
<label><span>Business name or website <small style="font-weight:400;color:var(--muted)">(optional)</small></span><input type="text" name="negocio" autocomplete="organization" maxlength="200"></label>
<label>Package<select name="pacote" id="enquiry-package">{package_options}</select></label>
</div>
<label>About your business<textarea name="message" maxlength="3000" rows="4" required placeholder="{E(placeholder)}"></textarea></label>
<p>For business enquiries only. We use your details only to answer your enquiry. Cloudflare delivers this form to our inbox. This site stores none of your details. Campaign information from your visit, if any, is sent with the form. <a href="{SITE}/privacy/">Privacy policy</a></p>
<button type="submit">Send enquiry for a free quote →</button>
</form>
<div class="lp-contact-copy lp-contact-extra">
<ul><li>No obligation and no sales calls</li><li>Written quote before any work starts</li><li>No deposit – pay after you approve the website</li></ul>
<p style="margin-bottom:.4rem">Prefer email? Write to us directly:</p>
<div class="lp-email-row"><a class="lp-email" href="{mailto}">{EMAIL}</a><button class="lp-copy" type="button" hidden>Copy email</button></div>
<p class="lp-copy-status" role="status" aria-live="polite" style="font-size:.82rem;margin:.4rem 0 0"></p>
<p style="margin-top:1.2rem;font-size:.9rem">If you received an email from us, you can also reply directly to that email.</p>
</div>

</div>
</section></div>

<section class="lp-section lp-alt" id="proof"><div class="lp-wrap">
<div class="lp-head"><p class="lp-eyebrow">Measured on mobile</p><h2>The same shop content, two very different speed results</h2><p>On 6 December 2026, we compared two drafts for the same small shop using a local mobile Lighthouse test: a draft generated by Google Stitch and our own demo. Both drafts used the same shop content.</p></div>
<div class="lp-proof">
<article class="lp-card lp-score"><h3>Google Stitch draft</h3><div class="big">58<span style="font-size:1.3rem;letter-spacing:0">/100</span></div><p>Lighthouse mobile performance</p><div class="lp-bar" aria-hidden="true"><span style="width:58%"></span></div><dl><dt>Largest Contentful Paint (LCP)</dt><dd>8.4 s</dd></dl></article>
<article class="lp-card lp-score ours"><h3>Our Desire Agency demo</h3><div class="big">98<span style="font-size:1.3rem;letter-spacing:0">/100</span></div><p>Lighthouse mobile performance</p><div class="lp-bar" aria-hidden="true"><span style="width:98%"></span></div><dl><dt>Largest Contentful Paint (LCP)</dt><dd>2.3 s</dd></dl></article>
</div>
<p class="lp-note">Lighthouse 12.8.2, mobile emulation, local test server. LCP measures when the largest visible content appears. This was an internal test of two drafts, not a before-and-after comparison of a live client website. Results vary by device, content and connection and are not a guarantee for every project.</p>
</div></section>

<section class="lp-section" id="related"><div class="lp-wrap">
<div class="lp-head"><p class="lp-eyebrow">Markets and industries</p><h2>Find the website that fits your business</h2></div>
<div class="lp-grid">{related}</div>
</div></section>
</main>
<footer class="lp-foot"><div class="lp-wrap">
<div class="lp-foot-grid">
<div><a class="lp-brand" href="{link(p,PAGES[0])}">{footer_logo}<span>Desire Agency</span></a><p>Websites exclusively for businesses. Run by Saveliy Soroka, sole proprietor.</p><p>Av. Dom João II 36, 1998-017 Lisboa, Portugal<br><a href="{mailto}">{EMAIL}</a></p></div>
<div><h3>International websites</h3><ul>{footlinks}</ul></div>
<div><h3>Desire Agency</h3><ul>
<li><a href="{SITE}/websites/">All website packages</a></li>
<li><a href="{SITE}/demos/en/">Demo websites</a></li>
<li><a href="{SITE}/de/websites/" lang="de" hreflang="de">Deutsch</a></li>
<li><a href="{SITE}/pt/websites/" lang="pt-PT" hreflang="pt-PT">Português</a></li>
</ul></div>
</div>
<div class="lp-bottom"><span>© {__import__('datetime').date.today().year} Desire Agency</span><a href="{SITE}/legal/">Legal notice</a><a href="{SITE}/privacy/">Privacy policy</a><span>No cookies, no tracking.</span></div>
</div></footer>
<nav class="lp-sticky" id="mobile-cta" aria-label="Quick enquiry"><a class="lp-btn lp-primary" href="#contact">Get a free written quote →</a></nav>
<script>
(function(){{
 var form=document.getElementById('enquiry-form');
 var select=document.getElementById('enquiry-package');
 var keys=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'];
 var q=new URLSearchParams(location.search), vals={{}};
 keys.forEach(function(k){{
   var v=q.has(k)?q.get(k):'';
   if(!v){{try{{v=sessionStorage.getItem(k)||''}}catch(e){{v=''}}}}
   v=String(v||'').replace(/[^a-zA-Z0-9_-]/g,'').slice(0,100);
   if(v&&q.has(k)){{try{{sessionStorage.setItem(k,v)}}catch(e){{}}}}
   vals[k]=v;
 }});
 if(!vals.utm_content)vals.utm_content='landing_{p['market_slug']}';
 keys.forEach(function(k){{var el=form.querySelector('input[name="'+k+'"]');if(el)el.value=vals[k];}});
 var origin=keys.slice(0,4).filter(function(k){{return vals[k]}}).map(function(k){{return k+'='+vals[k]}}).join('&');
 form.querySelector('#origem').value='en'+(origin?' | '+origin:'');
 function choose(v){{for(var i=0;i<select.options.length;i++){{if(select.options[i].value===v)select.selectedIndex=i;}}}}
 choose(q.get('pacote'));
 document.querySelectorAll('[data-package]').forEach(function(a){{a.addEventListener('click',function(){{choose(a.getAttribute('data-package'));}});}});
 if(q.get('enviado')==='1')document.getElementById('obrigado').classList.add('is-visible');
 var copy=document.querySelector('.lp-copy');
 if(copy&&navigator.clipboard&&window.isSecureContext){{
   copy.hidden=false;
   copy.addEventListener('click',function(){{
     navigator.clipboard.writeText('{EMAIL}').then(function(){{document.querySelector('.lp-copy-status').textContent='Email address copied.';}},function(){{document.querySelector('.lp-copy-status').textContent='Select the email address above to copy it.';}});
   }});
 }}
 var bar=document.getElementById('mobile-cta'), hero=document.getElementById('hero-cta'), contact=document.getElementById('contact');
 function updateBar(){{
   var h=hero.getBoundingClientRect(), c=contact.getBoundingClientRect();
   var atContact=c.bottom>0&&c.top<window.innerHeight;
   var below=c.bottom<=0;
   var editing=document.activeElement&&form.contains(document.activeElement);
   bar.classList.toggle('is-visible',h.bottom<0&&!atContact&&!below&&!editing);
 }}
 window.addEventListener('scroll',updateBar,{{passive:true}});
 window.addEventListener('resize',updateBar);
 document.addEventListener('focusin',updateBar);
 document.addEventListener('focusout',function(){{setTimeout(updateBar,0)}});
 updateBar();
}})();
</script>

<script>
document.querySelector('.lp-toggle').addEventListener('click',function(){{
 var root=document.documentElement, t=root.getAttribute('data-theme')==='dark'?'light':'dark';
 root.setAttribute('data-theme',t);try{{localStorage.setItem('theme',t)}}catch(e){{}}
}});
(function(){{
 var keys=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'];
 var q=new URLSearchParams(location.search), found={{}};
 keys.forEach(function(k){{
   var v=q.get(k);
   if(!v){{try{{v=sessionStorage.getItem(k)}}catch(e){{}}}}
   if(v){{v=String(v).replace(/[^a-zA-Z0-9_-]/g,'').slice(0,100);if(v)found[k]=v;}}
 }});
 document.querySelectorAll('a[href]').forEach(function(a){{
   if(!/^https?:/.test(a.href))return;
   var u=new URL(a.href);
   if((u.origin!==location.origin && u.origin!=='https://desire-agency.com') || (u.pathname!=='/websites/' && u.pathname.indexOf('/en/')!==0))return;
   Object.keys(found).forEach(function(k){{u.searchParams.set(k,found[k]);}});
      if(u.pathname==='/websites/'){{
     if(!found.utm_content)u.searchParams.set('utm_content','landing_{p['market_slug']}');
   }}
   if(Object.keys(found).length || u.pathname==='/websites/')a.href=u.toString();
 }});
}})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    if args.publish and REPO.resolve() == (Path(__file__).resolve().parent / "source_assets").resolve() and not args.out:
        raise SystemExit("--publish requires --repo pointing to the website repository")
    if args.publish:
        print("NOTE: publication mode writes reviewable files; resolve TODO comments before deploying.")
    for p in PAGES:
        dest = OUT / path_of(p).strip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(p), encoding="utf-8")
        print(dest)
    if args.publish:
        (OUT/"css"/"landing-en.css").write_text(EXTRA_CSS,encoding="utf-8")
    else:
        (OUT/"landing-en.css").write_text(EXTRA_CSS,encoding="utf-8")
