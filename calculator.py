#!/usr/bin/env python3
"""Generates the Website ROI & package calculator pages:
  /calculator/index.html        (EN)
  /pt/calculadora/index.html    (pt-PT)
Head, header and footer are taken from the existing /websites/ and /pt/websites/ pages so the design system stays identical.
Run from the repo root: python3 calculator.py   (does not touch any other page; build.py is unaffected)
"""
import json, re, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://desire-agency.com"
OFFER_END_TXT = {"en": "31 December 2026", "pt": "31 de dezembro de 2026"}
PRICES = {"vitrine": 390, "atelier": 750, "maison": 1190}


def money(n, lang):
    n = round(n * 100) / 100
    if n == int(n):
        n = int(n)
        s = f"{n:,}" if lang == "en" else str(n)
    else:
        s = f"{n:,.2f}" if lang == "en" else f"{n:.2f}".replace(".", ",")
    return s + "\u00a0€"


E = html.escape

LANGS = {
"en": {
  "src": "websites/index.html", "out": "calculator/index.html", "code": "en", "locale": "en-US", "htmllang": "en",
  "canonical": "/calculator/", "alt_other": ("pt-PT", "/pt/calculadora/"), "og_locale": "en_US",
  "title": "Website ROI & package calculator for small businesses in Lisbon — Desire Agency",
  "desc": "Interactive calculator: find the right Desire Agency website package (Vitrine €390, Atelier €750, Maison €1,190), see the 25% introductory offer until 31 Dec 2026 and an example estimate of what missed enquiries could be worth. Final prices, VAT-exempt under Art. 53 CIVA.",
  "skip": "Skip to content",
  "kicker": "Calculator",
  "h1": "Find your website package and see what it could be worth",
  "lede": "Answer a few questions and get a package recommendation with the real price, including the introductory offer. The ROI figures are an example estimate based on your own numbers, never a promise.",
  "notice": "Example estimate only — a website does not guarantee enquiries or revenue.",
  "hero_links": [("#result", "Jump to your recommendation"), ("#pacotes", "Compare the packages"), ("#contacto", "Ask for a written quote")],
  "steps": ["Your business", "Your numbers (example estimate)", "What the site needs", "Optional extras"],
  "industry_legend": "Industry",
  "ind": {"restaurant": "Restaurant / café", "barbershop": "Barbershop / salon", "clinic": "Clinic / health", "florist": "Florist / shop", "service": "Local service"},
  "ind_help": "Starting values are only examples for this kind of business. Change every number to your own.",
  "sl_value": "Average value of one customer", "sl_value_h": "What one customer typically spends or what one job is worth. Use your own figure.",
  "sl_missed": "Enquiries you miss per month", "sl_missed_h": "Calls, messages and walk-ins that never turn into a visit, for example because people cannot find your hours, menu or prices online. Estimate, adjust it.",
  "sl_conv": "Share that would become customers", "sl_conv_h": "Your own guess. 30% is only a starting point, not a benchmark.",
  "est_tag": "Example estimate",
  "langs_legend": "Languages on the site", "l1": "1 language", "l2": "2 or more languages",
  "menu": "Full menu, price list or booking requests", "menu_h": "A short list fits on one page. A full menu, a price list or a booking-request form gets its own page. Booking requests arrive by form or WhatsApp; a full booking system is not included and is quoted separately.",
  "pages": "More than one page", "pages_h": "For example About, gallery, several services or a map page.",
  "extras_intro": "Not part of the introductory offer. Prices are final, no VAT charged.",
  "gpp": "Google Profile Plus — €149 one-time", "gpp_h": "Your Google profile set up properly: categories, services, description in PT and EN, photos. No promises about ranking.",
  "care_legend": "Monthly care (optional)", "care_none": "No monthly care", "care_c": "Care — €29/month", "care_c_h": "Hosting, uptime check, small changes up to 30 min a month. Cancel with 30 days’ notice.",
  "care_p": "Care Plus — €49/month", "care_p_h": "More room for changes by email, such as prices, photos or holiday hours. Details in the written quote. Cancel with 30 days’ notice.",
  "res_h": "Your recommendation", "from": "from", "offer_badge": "Introductory offer: −25% until 31 Dec 2026",
  "offer_note": "The 25% applies to the website package only, with no conditions attached. Extras and monthly care are not discounted.",
  "offer_over": "The 25% introductory offer ended on 31 December 2026, so the regular price applies.",
  "l_pkg": "{n} (package)", "l_save": "Introductory offer −25%", "l_gpp": "Google Profile Plus", "l_once": "One-time total", "l_care": "Care", "l_careplus": "Care Plus", "l_year": "First year in total", "per_month": "/month",
  "cta": "Request a written quote with this summary", "cta_h": "Opens the enquiry form below with your summary filled in. You can edit it. No obligation, payment after you approve the site. Access and files are handed over once payment is received.",
  "vat": "Final prices. No VAT charged: VAT-exempt under Art. 53 CIVA (Portugal). Isento de IVA ao abrigo do art.º 53.º do CIVA.",
  "roi_h": "What your numbers add up to", "roi_calc": "{m} missed enquiries × {c}% × {v} ≈ {t} per month. This is the value of enquiries that currently go elsewhere, not a forecast.",
  "roi_need": "The package price of {p} is equal to about {n} customers at your average value.", "roi_need1": "The package price of {p} is equal to about {n} customer at your average value.",
  "roi_months": "At these example numbers that would be roughly {n} months of those enquiries, but only if the site actually wins them.", "roi_months1": "At these example numbers that would be roughly 1 month of those enquiries, but only if the site actually wins them.",
  "roi_warn": "Example estimate (estimativa indicativa) based on the numbers you entered. A website can make you easier to find and contact, but we cannot promise enquiries, customers or revenue.",
  "bar_cta": "See summary",
  "pk_h": "The three packages", "pk_sub": "Final prices, no VAT charged. The recommended package is highlighted. A written quote confirms the exact price before you commit.",
  "pk": {
    "vitrine": {"pill": "One-page site", "tag": "One long page, one language", "p": "For a local business or a single offer.", "checks": ["One long page, one language (PT, EN or DE)", "WhatsApp button and/or contact form", "Basic SEO and preview image"], "meta": [("Delivery", "5–7 working days"), ("Revisions", "2 rounds")]},
    "atelier": {"pill": "Business site, 3–5 pages", "tag": "Up to 5 pages, one language", "p": "A good fit if you need more than one page.", "checks": ["Everything in Vitrine", "Up to 5 pages, one language", "Navigation, 404 page, shared footer", "Optional embedded map and links to your profiles"], "meta": [("Delivery", "10–14 working days"), ("Revisions", "2 rounds")]},
    "maison": {"pill": "Up to 8 pages, two languages", "tag": "Up to 8 pages, two languages", "p": "For international or tourist audiences.", "checks": ["Everything in Atelier", "Up to 8 pages, two languages with switcher", "SEO per language with hreflang"], "meta": [("Delivery", "14–21 working days"), ("Revisions", "3 rounds")]},
  },
  "reco_flag": "Recommended for you", "offer_line": "With the introductory offer:", "ask": "Ask about {n}",
  "why": {"langs": "You need two or more languages, which is what Maison is built for (two languages with switcher and SEO per language).", "menu": "A full menu, price list or booking-request page needs more than one page.", "pages": "You want more than one page.", "oneLang": "Atelier covers up to 5 pages in one language.", "one": "One clear page is enough for your needs, so Vitrine is the fastest and cheapest fit."},
  "faq_h": "Questions about the calculator",
  "faq": [("Is the recommended price final?", "The packages are “from” prices and are final prices without VAT. We confirm the exact amount in a written quote before you commit. Payment after you approve the site. Access and files are handed over once payment is received. No deposit."),
          ("Is the ROI figure a promise?", "No. It multiplies the numbers you enter and shows what the package price would be worth in customers. It is an example estimate. A website can make you easier to find and contact, but nobody can promise enquiries or revenue."),
          ("Which parts are covered by the 25% introductory offer?", "Until 31 December 2026 the first clients get 25% off Vitrine, Atelier and Maison, with no conditions attached. Care, Care Plus and Google Profile Plus are not discounted."),
          ("Why is there no VAT on the prices?", "Desire Agency is VAT-exempt under Art. 53 CIVA (Portugal), so the prices you see are the prices you pay.")],
  "contact_h": "Send an enquiry", "contact_p": "Your calculator summary is filled in below. Add a few lines about your business. We reply in writing, by email, with questions or a written quote, with no obligation and no sales calls.",
  "thanks": "Thank you – your message was sent. We will reply by email.",
  "subject": "New enquiry (EN) – Calculator", "origin": "en-calculator", "next": "/calculator/?enviado=1#obrigado",
  "f_name": "Name", "f_email": "Email", "f_biz": "Business name or current website (optional)", "f_pkg": "Package", "f_notsure": "Not sure yet", "f_msg": "Message", "f_ph": "Click “Request a written quote” above to fill in your summary, or write your own message here.",
  "privacy": "Privacy: we use your details only to answer your enquiry. The form is delivered to our inbox by Cloudflare, which processes the submission to send the email. This site stores none of your details, and the calculator sends nothing anywhere until you submit this form. No newsletter, no sharing.",
  "send": "Send enquiry", "legal": "/legal/", "legal_t": "Privacy", "mail": "Prefer email? Write to", "mailsub": "Enquiry%20Calculator",
  "aside_h": "How we work with you",
  "aside": [("In writing only", "Everything by email: questions, quote and review rounds. No sales calls."), ("Free written quote", "We reply within 24 hours with questions or a quote."), ("€0 deposit", "Payment after you approve the site. Access and files are handed over once payment is received."), ("Final prices", "No VAT charged – exempt under Art. 53 CIVA (Portugal)."), ("Introductory offer", "Until 31 December 2026, the first clients get 25% off Vitrine, Atelier and Maison. No conditions attached.")],
  "noscript": "The calculator needs JavaScript. Without it, you can still see the packages below or write to us in the form.",
  "sum": {"head": "Calculator summary (indicative, from desire-agency.com/calculator/)", "ind": "Industry", "pkg": "Recommended package", "offer": "introductory offer until 31 Dec 2026", "langs": "Languages", "l1": "1", "l2": "2 or more", "needs": "Needs", "menu": "full menu / price list / booking requests", "pages": "more than one page", "add": "Extras", "once": "one-time", "noOffer": "not part of the offer", "none": "none", "est": "Example estimate (not a forecast)", "tail": "About my business:"},
  "l": {"pkg": "{n} (package)", "care": "Care", "carePlus": "Care Plus", "gpp": "Google Profile Plus", "perMonth": "/month", "from": "from"},
  "nav_calc": "Calculator", "path_websites": "../websites/", "app_name": "Website ROI & package calculator",
},
"pt": {
  "src": "pt/websites/index.html", "out": "pt/calculadora/index.html", "code": "pt", "locale": "pt-PT", "htmllang": "pt-PT",
  "canonical": "/pt/calculadora/", "alt_other": ("en", "/calculator/"), "og_locale": "pt_PT",
  "title": "Calculadora de site e ROI para pequenos negócios em Lisboa — Desire Agency",
  "desc": "Calculadora interativa: descubra o pacote de site da Desire Agency que serve o seu negócio (Vitrine 390 €, Atelier 750 €, Maison 1190 €), veja a oferta de arranque de 25% até 31/12/2026 e uma estimativa indicativa do valor das solicitações que perde. Preços finais, IVA isento (art.º 53.º do CIVA).",
  "skip": "Saltar para o conteúdo",
  "kicker": "Calculadora",
  "h1": "Descubra o pacote de site certo e o que pode valer",
  "lede": "Responda a algumas perguntas e receba uma recomendação de pacote com o preço real, incluindo a oferta de arranque. Os valores de retorno são uma estimativa indicativa com base nos seus próprios números, nunca uma promessa.",
  "notice": "Apenas uma estimativa indicativa — um site não garante pedidos nem faturação.",
  "hero_links": [("#result", "Ir para a recomendação"), ("#pacotes", "Comparar os pacotes"), ("#contacto", "Pedir orçamento por escrito")],
  "steps": ["O seu negócio", "Os seus números (estimativa indicativa)", "O que o site precisa", "Extras opcionais"],
  "industry_legend": "Setor",
  "ind": {"restaurant": "Restaurante / café", "barbershop": "Barbearia / salão", "clinic": "Clínica / saúde", "florist": "Florista / loja", "service": "Serviço local"},
  "ind_help": "Os valores iniciais são apenas exemplos para este tipo de negócio. Altere todos os números para os seus.",
  "sl_value": "Valor médio de um cliente", "sl_value_h": "O que um cliente gasta, em média, ou quanto vale um trabalho. Use o seu valor.",
  "sl_missed": "Pedidos que perde por mês", "sl_missed_h": "Chamadas, mensagens e visitas que nunca se concretizam, por exemplo porque as pessoas não encontram o horário, a ementa ou os preços online. Estimativa, ajuste-a.",
  "sl_conv": "Parte que se tornaria cliente", "sl_conv_h": "A sua própria estimativa. 30% é só um ponto de partida, não uma referência de mercado.",
  "est_tag": "Estimativa indicativa",
  "langs_legend": "Idiomas do site", "l1": "1 idioma", "l2": "2 ou mais idiomas",
  "menu": "Ementa completa, lista de preços ou pedidos de marcação", "menu_h": "Uma lista curta cabe numa página. Uma ementa completa, uma lista de preços ou um formulário de pedido de marcação tem página própria. Os pedidos chegam por formulário ou WhatsApp; um sistema de marcações completo não está incluído e é orçamentado à parte.",
  "pages": "Mais do que uma página", "pages_h": "Por exemplo Sobre nós, galeria, vários serviços ou uma página com mapa.",
  "extras_intro": "Fora da oferta de arranque. Preços finais, IVA isento.",
  "gpp": "Perfil Google Plus — 149 € (valor único)", "gpp_h": "O seu perfil Google bem configurado: categorias, serviços, descrição em PT e EN, fotografias. Sem promessas de posição.",
  "care_legend": "Manutenção mensal (opcional)", "care_none": "Sem manutenção mensal", "care_c": "Care — 29 €/mês", "care_c_h": "Alojamento, monitorização e pequenas alterações até 30 minutos por mês. Cancela com 30 dias de aviso prévio.",
  "care_p": "Care Plus — 49 €/mês", "care_p_h": "Mais margem para alterações por e-mail, como preços, fotografias ou horário de feriados. Detalhes no orçamento por escrito. Cancela com 30 dias de aviso prévio.",
  "res_h": "A sua recomendação", "from": "a partir de", "offer_badge": "Oferta de arranque: −25% até 31/12/2026",
  "offer_note": "Os 25% aplicam-se apenas ao pacote do site, sem condições. Extras e manutenção mensal não têm desconto.",
  "offer_over": "A oferta de arranque de 25% terminou a 31 de dezembro de 2026, por isso aplica-se o preço normal.",
  "l_pkg": "{n} (pacote)", "l_save": "Oferta de arranque −25%", "l_gpp": "Perfil Google Plus", "l_once": "Total único", "l_care": "Care", "l_careplus": "Care Plus", "l_year": "Total no primeiro ano", "per_month": "/mês",
  "cta": "Pedir orçamento por escrito com este resumo", "cta_h": "Abre o formulário abaixo com o seu resumo preenchido. Pode editá-lo. Sem compromisso, pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento.",
  "vat": "Preços finais. IVA isento ao abrigo do art.º 53.º do CIVA (Portugal). Isento de IVA ao abrigo do art.º 53.º do CIVA.",
  "roi_h": "O que os seus números dão", "roi_calc": "{m} pedidos perdidos × {c}% × {v} ≈ {t} por mês. É o valor dos pedidos que hoje vão para outro lado, não uma previsão.",
  "roi_need": "O preço do pacote, {p}, equivale a cerca de {n} clientes ao seu valor médio.", "roi_need1": "O preço do pacote, {p}, equivale a cerca de {n} cliente ao seu valor médio.",
  "roi_months": "Com estes números de exemplo seriam cerca de {n} meses desses pedidos, mas só se o site realmente os conquistar.", "roi_months1": "Com estes números de exemplo seria cerca de 1 mês desses pedidos, mas só se o site realmente os conquistar.",
  "roi_warn": "Estimativa indicativa com base nos números que introduziu. Um site pode tornar mais fácil encontrá-lo e contactá-lo, mas não prometemos pedidos, clientes nem faturação.",
  "bar_cta": "Ver resumo",
  "pk_h": "Os três pacotes", "pk_sub": "Preços finais, IVA isento. O pacote recomendado fica em destaque. Um orçamento por escrito confirma o valor exato antes de se comprometer.",
  "pk": {
    "vitrine": {"pill": "Site de uma página", "tag": "Uma página longa, um idioma", "p": "Para um negócio local ou uma única oferta.", "checks": ["Uma página longa, num idioma (PT, EN ou DE)", "Botão de WhatsApp e/ou formulário de contacto", "SEO básico e imagem de pré-visualização"], "meta": [("Prazo", "5–7 dias úteis"), ("Revisões", "2 rondas")]},
    "atelier": {"pill": "Site de empresa, 3–5 páginas", "tag": "Até 5 páginas, um idioma", "p": "Indicado se precisa de mais do que uma página.", "checks": ["Tudo o que o Vitrine inclui", "Até 5 páginas, num idioma", "Navegação, página 404 e rodapé comum", "Mapa incorporado e ligações aos seus perfis (opcional)"], "meta": [("Prazo", "10–14 dias úteis"), ("Revisões", "2 rondas")]},
    "maison": {"pill": "Até 8 páginas, dois idiomas", "tag": "Até 8 páginas, dois idiomas", "p": "Para público internacional ou turístico.", "checks": ["Tudo o que o Atelier inclui", "Até 8 páginas, dois idiomas com seletor", "SEO por idioma com hreflang"], "meta": [("Prazo", "14–21 dias úteis"), ("Revisões", "3 rondas")]},
  },
  "reco_flag": "Recomendado para si", "offer_line": "Com a oferta de arranque:", "ask": "Pedir o {n}",
  "why": {"langs": "Precisa de dois ou mais idiomas, para o que o Maison foi pensado (dois idiomas com seletor e SEO por idioma).", "menu": "Uma ementa completa, lista de preços ou pedido de marcação precisa de mais do que uma página.", "pages": "Quer mais do que uma página.", "oneLang": "O Atelier cobre até 5 páginas num idioma.", "one": "Uma página clara chega para o que precisa, por isso o Vitrine é a opção mais rápida e mais acessível."},
  "faq_h": "Perguntas sobre a calculadora",
  "faq": [("O preço recomendado é final?", "Os pacotes têm preços “a partir de” e são preços finais, sem IVA. Confirmamos o valor exato num orçamento por escrito antes de se comprometer. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal."),
          ("O valor de retorno é uma promessa?", "Não. Multiplica os números que introduz e mostra quantos clientes equivalem ao preço do pacote. É uma estimativa indicativa. Um site pode tornar mais fácil encontrá-lo e contactá-lo, mas ninguém pode prometer pedidos nem faturação."),
          ("O que está coberto pela oferta de arranque de 25%?", "Até 31 de dezembro de 2026, os primeiros clientes têm 25% de desconto no Vitrine, no Atelier e no Maison, sem condições. O Care, o Care Plus e o Perfil Google Plus não têm desconto."),
          ("Porque é que os preços não têm IVA?", "A Desire Agency está isenta de IVA ao abrigo do art.º 53.º do CIVA (Portugal), por isso o preço que vê é o preço que paga.")],
  "contact_h": "Pedir orçamento", "contact_p": "O resumo da calculadora já está preenchido abaixo. Acrescente algumas linhas sobre o seu negócio. Respondemos por escrito, por e-mail, com perguntas ou um orçamento – sem compromisso e sem telefonemas.",
  "thanks": "Obrigado – a sua mensagem foi enviada. Respondemos por e-mail.",
  "subject": "Novo pedido (PT) – Calculadora", "origin": "pt-calculadora", "next": "/pt/calculadora/?enviado=1#obrigado",
  "f_name": "Nome", "f_email": "E-mail", "f_biz": "Nome do negócio ou site atual (opcional)", "f_pkg": "Pacote", "f_notsure": "Ainda não sei", "f_msg": "Mensagem", "f_ph": "Clique em “Pedir orçamento por escrito” acima para preencher o resumo, ou escreva aqui a sua mensagem.",
  "privacy": "Privacidade: usamos os seus dados apenas para responder ao seu pedido. O formulário é entregue na nossa caixa de correio através da Cloudflare, que trata os dados para enviar o e-mail. Este site não guarda os seus dados e a calculadora não envia nada até submeter este formulário. Sem newsletter, sem partilha com terceiros.",
  "send": "Enviar pedido", "legal": "/pt/legal/", "legal_t": "Privacidade e dados", "mail": "Prefere e-mail? Escreva para", "mailsub": "Pedido%20Calculadora",
  "aside_h": "Como trabalhamos consigo",
  "aside": [("Só por escrito", "Tudo por e-mail: perguntas, orçamento e rondas de revisão. Sem telefonemas."), ("Orçamento gratuito por escrito", "Respondemos em 24 horas com perguntas ou um orçamento."), ("0 € de sinal", "Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento."), ("Preços finais", "IVA isento ao abrigo do art.º 53.º do CIVA."), ("Oferta de arranque", "Até 31 de dezembro de 2026, os primeiros clientes têm 25% de desconto no Vitrine, no Atelier e no Maison. Sem condições.")],
  "noscript": "A calculadora precisa de JavaScript. Sem ele, pode ver os pacotes abaixo ou escrever-nos no formulário.",
  "sum": {"head": "Resumo da calculadora (indicativo, de desire-agency.com/pt/calculadora/)", "ind": "Setor", "pkg": "Pacote recomendado", "offer": "oferta de arranque até 31/12/2026", "langs": "Idiomas", "l1": "1", "l2": "2 ou mais", "needs": "Necessidades", "menu": "ementa completa / lista de preços / pedidos de marcação", "pages": "mais do que uma página", "add": "Extras", "once": "valor único", "noOffer": "fora da oferta", "none": "nenhum", "est": "Estimativa indicativa (não é uma previsão)", "tail": "Sobre o meu negócio:"},
  "l": {"pkg": "{n} (pacote)", "care": "Care", "carePlus": "Care Plus", "gpp": "Perfil Google Plus", "perMonth": "/mês", "from": "a partir de"},
  "nav_calc": "Calculadora", "path_websites": "../websites/", "app_name": "Calculadora de site e ROI",
},
}


def rep1(s, old, new, count=1):
    assert old in s, "missing: " + old[:80]
    return s.replace(old, new, count)


def build(lang):
    C = LANGS[lang]
    src = (ROOT / C["src"]).read_text(encoding="utf-8")
    i = src.index('<main id="content">')
    k = src.index("</main>")
    head, foot = src[:i], src[k + len("</main>"):]
    url = SITE + C["canonical"]
    # --- head
    head = re.sub(r"<title>.*?</title>", f"<title>{E(C['title'])}</title>", head, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + E(C["desc"], quote=True) + m.group(2), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), head)
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head)
    en_url, pt_url = SITE + "/calculator/", SITE + "/pt/calculadora/"
    alts = f'\n  <link rel="alternate" hreflang="en" href="{en_url}">\n  <link rel="alternate" hreflang="pt-PT" href="{pt_url}">\n  <link rel="alternate" hreflang="x-default" href="{en_url}">'
    head = re.sub(r'(<link rel="canonical" href="[^"]*">)', lambda m: m.group(1) + alts, head, count=1)
    for prop in ("og:title", "twitter:title"):
        head = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*(")' % prop, lambda m: m.group(1) + E(C["title"], quote=True) + m.group(2), head)
    for prop in ("og:description", "twitter:description"):
        head = re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*(")' % prop, lambda m: m.group(1) + E(C["desc"], quote=True) + m.group(2), head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), head)
    # JSON-LD (replace FAQ block)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": C["app_name"], "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "inLanguage": C["htmllang"],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "publisher": {"@type": "Organization", "name": "Desire Agency", "url": SITE + "/"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C["faq"]]},
    ]}
    ldtxt = json.dumps(ld, ensure_ascii=False, indent=2).replace("</", "<\\/")
    head, n = re.subn(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">\n' + ldtxt + "\n  </script>", head, flags=re.S)
    assert n == 1
    head = rep1(head, '<link rel="stylesheet" href="%scss/site.css">' % ("../" if lang == "en" else "../../"),
                '<link rel="stylesheet" href="%scss/site.css">\n  <link rel="stylesheet" href="%scss/calculator.css">' % (("../",) * 2 if lang == "en" else ("../../",) * 2))
    # --- nav (header lives in head part)
    if lang == "en":
        head = rep1(head, '<a class="nav-hot" href="./" aria-current="page">', '<a class="nav-hot" href="../websites/">')
        head = rep1(head, 'from €390</small></a>', 'from €390</small></a><a href="./" aria-current="page">Calculator</a>')
        head = rep1(head, 'href="./#contacto"', 'href="#contacto"')
        foot = rep1(foot, '<li><a href="./">Websites</a></li>', '<li><a href="../websites/">Websites</a></li>\n            <li><a href="./">Calculator</a></li>')
        head = head.replace('../pt/websites/', '../pt/calculadora/'); foot = foot.replace('../pt/websites/', '../pt/calculadora/')
        # hreflang EN link in lang switcher is href="#" aria-current already
    else:
        head = rep1(head, '<a class="nav-hot" href="./" aria-current="page">', '<a class="nav-hot" href="../websites/">')
        head = rep1(head, 'desde 390 €</small></a>', 'desde 390 €</small></a><a href="./" aria-current="page">Calculadora</a>')
        head = rep1(head, 'href="./#contacto"', 'href="#contacto"')
        foot = rep1(foot, '<li><a href="./">Sites</a></li>', '<li><a href="../websites/">Sites</a></li>\n            <li><a href="./">Calculadora</a></li>')
        head = head.replace('href="../../websites/"', 'href="../../calculator/"'); foot = foot.replace('href="../../websites/"', 'href="../../calculator/"')
    pre = "../" if lang == "en" else "../../"
    foot = rep1(foot, '<script src="%sjs/site.js" defer></script>' % pre, '<script src="%sjs/site.js" defer></script>\n  <script src="%sjs/calculator.js" defer></script>' % (pre, pre))

    # --- body
    orig = "https://desire-agency.com" + C["canonical"]
    def pk_card(key, featured=False):
        p = C["pk"][key]; price = PRICES[key]
        offer_price = money(price * 0.75, lang)
        lis = "".join(f"<li>{E(x)}</li>" for x in p["checks"])
        meta = "".join(f"<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>" for a, b in p["meta"])
        name = key.capitalize()
        return f"""
          <article class="product pkg{' is-featured' if featured else ''}" id="pkg-{key}" data-pkg="{key}">
            <span class="pill reco-flag">{E(C['reco_flag'])}</span>
            <span class="pill">{E(p['pill'])}</span>
            <h3>{name}</h3>
            <p>{E(p['p'])}</p>
            <div class="price-line"><span class="price-from">{E(C['from'])}</span><span class="price-big">{money(price, lang)}</span></div>
            <p class="note offer-line">{E(C['offer_line'])} <b>{offer_price}</b></p>
            <ul class="checks checks-sm">{lis}</ul>
            <dl class="pkg-meta">{meta}</dl>
          </article>"""
    ind_opts = "".join(
        f'<label class="opt"><input type="radio" name="industry" value="{k}"{" checked" if k == "restaurant" else ""}><span>{E(v)}</span></label>' for k, v in C["ind"].items())
    def rng(id_, label, helptxt, mn, mx, step, val, out_id):
        return f"""
          <div class="rng">
            <div class="rng-top"><label for="{id_}">{E(label)} <span class="calc-tag">{E(C['est_tag'])}</span></label><output for="{id_}" id="{out_id}"></output></div>
            <input type="range" id="{id_}" min="{mn}" max="{mx}" step="{step}" value="{val}" aria-describedby="{id_}-h">
            <p class="calc-help" id="{id_}-h">{E(helptxt)}</p>
          </div>"""
    care_opts = f"""
            <label class="opt"><input type="radio" name="care" value="none" checked><span>{E(C['care_none'])}</span></label>
            <label class="opt"><input type="radio" name="care" value="care"><span>{E(C['care_c'])}<small>{E(C['care_c_h'])}</small></span></label>
            <label class="opt"><input type="radio" name="care" value="plus"><span>{E(C['care_p'])}<small>{E(C['care_p_h'])}</small></span></label>"""
    faq = "".join(f"<details><summary>{E(q)}</summary><div class=\"faq-a\"><p>{E(a)}</p></div></details>" for q, a in C["faq"])
    hero_words = "".join(f'<span class="w" style="--i:{i}">{E(w)}</span> ' for i, w in enumerate(C["h1"].split())).strip()
    hero_links = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in C["hero_links"])
    aside = "".join(f"<li><strong>{E(a)}</strong><span>{E(b)}</span></li>" for a, b in C["aside"])
    i18n = {"locale": C["locale"], "ind": C["ind"], "why": C["why"], "sum": C["sum"], "l": C["l"],
            "pk": {k: {"tag": v["tag"]} for k, v in C["pk"].items()},
            "roi": {"calc": C["roi_calc"], "need": C["roi_need"], "need1": C["roi_need1"], "months": C["roi_months"], "months1": C["roi_months1"]}}
    i18n_json = json.dumps(i18n, ensure_ascii=False).replace("</", "<\\/")
    sel_opts = "".join(f'<option value="{o}">{o}</option>' for o in ("Vitrine", "Atelier", "Maison"))
    body = f"""<main id="content">
    <div class="wrap">

      <header class="hero web-hero calc-hero">
        <div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
        <div class="hero-copy">
        <p class="kicker">{E(C['kicker'])}</p>
        <h1 class="wsplit page-title">{hero_words}</h1>
        <p class="lede">{E(C['lede'])}</p>
        <p class="notice notice-info">{E(C['notice'])}</p>
        <p class="hero-links">{hero_links}</p>
        </div>
      </header>

      <noscript><p class="notice">{E(C['noscript'])}</p></noscript>
      <div class="calc-grid" id="calc">
        <div class="calc-form" role="group" aria-label="{E(C['app_name'])}">
          <fieldset class="calc-step">
            <legend><span class="step-n">1</span>{E(C['steps'][0])}</legend>
            <div class="opt-grid" role="radiogroup" aria-label="{E(C['industry_legend'])}">{ind_opts}</div>
            <p class="calc-help">{E(C['ind_help'])}</p>
          </fieldset>
          <fieldset class="calc-step">
            <legend><span class="step-n">2</span>{E(C['steps'][1])}</legend>{rng('c-value', C['sl_value'], C['sl_value_h'], 5, 500, 5, 30, 'c-value-o')}{rng('c-missed', C['sl_missed'], C['sl_missed_h'], 0, 60, 1, 10, 'c-missed-o')}{rng('c-conv', C['sl_conv'], C['sl_conv_h'], 5, 60, 5, 30, 'c-conv-o')}
          </fieldset>
          <fieldset class="calc-step">
            <legend><span class="step-n">3</span>{E(C['steps'][2])}</legend>
            <div class="calc-subs">
              <div class="opt-grid is-2" role="radiogroup" aria-label="{E(C['langs_legend'])}">
                <label class="opt"><input type="radio" name="langs" value="1" checked><span>{E(C['l1'])}</span></label>
                <label class="opt"><input type="radio" name="langs" value="2"><span>{E(C['l2'])}</span></label>
              </div>
              <div><label class="opt is-check"><input type="checkbox" id="c-menu"><span>{E(C['menu'])}</span></label><p class="calc-help">{E(C['menu_h'])}</p></div>
              <div><label class="opt is-check"><input type="checkbox" id="c-pages"><span>{E(C['pages'])}</span></label><p class="calc-help">{E(C['pages_h'])}</p></div>
            </div>
          </fieldset>
          <fieldset class="calc-step">
            <legend><span class="step-n">4</span>{E(C['steps'][3])}</legend>
            <p class="calc-help" style="margin:0 0 .8rem">{E(C['extras_intro'])}</p>
            <div class="calc-subs">
              <div><label class="opt is-check"><input type="checkbox" id="c-gpp"><span>{E(C['gpp'])}</span></label><p class="calc-help">{E(C['gpp_h'])}</p></div>
              <div class="opt-stack" role="radiogroup" aria-label="{E(C['care_legend'])}">{care_opts}
              </div>
            </div>
          </fieldset>
        </div>

        <aside class="calc-result" id="result" aria-label="{E(C['res_h'])}">
          <section class="res-card">
            <h2>{E(C['res_h'])}</h2>
            <div aria-live="polite">
              <p class="res-name" id="r-name">Atelier</p>
              <p class="res-tagline" id="r-tag"></p>
              <p class="res-price"><span class="from">{E(C['from'])}</span><span class="now" id="r-now"></span><span class="old" id="r-old"></span></p>
              <p class="res-offer" id="r-offer">{E(C['offer_badge'])}</p>
              <ul class="res-why" id="r-why"></ul>
            </div>
            <dl class="res-lines">
              <div><dt id="l-pkg-n"></dt><dd id="l-pkg-v"></dd></div>
              <div id="l-save"><dt>{E(C['l_save'])}</dt><dd id="l-save-v"></dd></div>
              <div id="l-gpp"><dt>{E(C['l_gpp'])}</dt><dd>{money(149, lang)}</dd></div>
              <div class="tot"><dt>{E(C['l_once'])}</dt><dd id="l-once-v"></dd></div>
              <div id="l-care"><dt id="l-care-n"></dt><dd id="l-care-v"></dd></div>
              <div id="l-year"><dt>{E(C['l_year'])}</dt><dd id="l-year-v"></dd></div>
            </dl>
            <a class="btn btn-primary" id="calc-cta" href="#contacto">{E(C['cta'])} <span class="arrow" aria-hidden="true">→</span></a>
            <p class="res-fine">{E(C['cta_h'])}</p>
            <p class="res-fine">{E(C['vat'])}</p>
            <p class="res-fine">{E(C['offer_note'])}</p>
          </section>
          <section class="roi-card" aria-label="{E(C['roi_h'])}">
            <h3>{E(C['roi_h'])} <span class="calc-tag">{E(C['est_tag'])}</span></h3>
            <p class="roi-big" id="roi-val"></p>
            <p id="roi-calc"></p>
            <p id="roi-need"></p>
            <p id="roi-months"></p>
            <p class="roi-warn">{E(C['roi_warn'])}</p>
          </section>
        </aside>
      </div>

      <section class="section" id="pacotes">
        <div class="section-head"><div><h2>{E(C['pk_h'])}</h2><p>{E(C['pk_sub'])}</p></div></div>
        <div class="products pkg-cmp" style="grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))">{pk_card('vitrine')}{pk_card('atelier', True)}{pk_card('maison')}
        </div>
        <p class="note">{E(C['vat'])}</p>
      </section>

      <section class="section" id="perguntas">
        <div class="section-head"><h2>{E(C['faq_h'])}</h2></div>
        <div class="faq">{faq}</div>
      </section>

      <section class="section" id="contacto">
        <div class="section-head"><h2>{E(C['contact_h'])}</h2><p>{E(C['contact_p'])}</p></div>
        <p class="notice notice-info form-thanks" id="obrigado" role="status">{E(C['thanks'])}</p>
        <div class="contact-grid">
        <form class="panel contact-form" action="https://desire-contact.desire-studio-agency.workers.dev/" method="POST" accept-charset="UTF-8">
          <input type="hidden" name="_subject" value="{E(C['subject'], quote=True)}">
          <input type="hidden" name="_captcha" value="true">
          <input type="hidden" name="_template" value="table">
          <input type="hidden" name="_next" value="{SITE}{C['next']}">
          <input type="hidden" name="origem" value="{C['origin']}" id="origem">
          <input type="hidden" name="simulacao" value="" id="f-sim">
          <input type="hidden" name="utm_source" value="">
          <input type="hidden" name="utm_medium" value="">
          <input type="hidden" name="utm_campaign" value="">
          <input type="hidden" name="utm_content" value="">
          <input type="hidden" name="utm_term" value="">
          <div class="hp" aria-hidden="true"><label><span class="visually-hidden">Leave empty</span><input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
          <div class="form-row">
            <label>{E(C['f_name'])}<input type="text" name="name" required autocomplete="name" maxlength="120"></label>
            <label>{E(C['f_email'])}<input type="email" name="email" required autocomplete="email" maxlength="160"></label>
          </div>
          <label>{E(C['f_biz'])}<input type="text" name="negocio" maxlength="200"></label>
          <label>{E(C['f_pkg'])}<select name="pacote"><option value="{E(C['f_notsure'])}">{E(C['f_notsure'])}</option>{sel_opts}</select></label>
          <label>{E(C['f_msg'])}<textarea name="message" rows="7" required maxlength="3000" placeholder="{E(C['f_ph'], quote=True)}"></textarea></label>
          <p class="note form-privacy">{E(C['privacy'])}</p>
          <div class="actions"><button class="btn btn-primary" type="submit">{E(C['send'])} <span class="arrow" aria-hidden="true">→</span></button></div>
          <p class="note form-legal-link"><a href="{C['legal']}">{E(C['legal_t'])}</a></p>
          <p class="note">{E(C['mail'])} <a href="mailto:desire.studio.agency@gmail.com?subject={C['mailsub']}">desire.studio.agency@gmail.com</a>.</p>
        </form>
        <aside class="panel contact-aside" aria-label="{E(C['aside_h'])}"><h3>{E(C['aside_h'])}</h3><ul class="trust-list">{aside}</ul></aside>
        </div>
        <script>(function(){{try{{var f=document.querySelector("form.contact-form");if(!f)return;var q=new URLSearchParams(location.search),clean=function(v){{return String(v||"").replace(/[^a-zA-Z0-9_-]/g,"").slice(0,100);}},vals={{}};["utm_source","utm_medium","utm_campaign","utm_content","utm_term"].forEach(function(k){{var v=q.has(k)?clean(q.get(k)):"";if(v){{try{{sessionStorage.setItem(k,v);}}catch(e){{}}}}else{{try{{v=clean(sessionStorage.getItem(k));}}catch(e){{v="";}}}}vals[k]=v;var el=f.querySelector('input[type=hidden][name="'+k+'"]');if(el)el.value=v;}});var o=document.getElementById("origem"),u=["utm_source","utm_medium","utm_campaign","utm_content"].map(function(k){{return vals[k]?k+"="+vals[k]:"";}}).filter(Boolean).join("&");if(o&&u)o.value=o.value+" | "+u;}}catch(e){{}}}})();</script>
      </section>

    </div>
    <div class="calc-bar is-hidden" id="calc-bar" role="region" aria-label="{E(C['res_h'])}"><span><small>{E(C['res_h'])}</small><b><span id="bar-name"></span> · <span id="bar-price"></span></b></span><a class="btn btn-primary btn-sm" href="#result">{E(C['bar_cta'])}</a></div>
    <script type="application/json" id="calc-i18n">{i18n_json}</script>
  </main>"""
    out = head + body + foot
    p = ROOT / C["out"]
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(out, encoding="utf-8")
    print("wrote", C["out"], len(out))


if __name__ == "__main__":
    for lg in ("en", "pt"):
        build(lg)
