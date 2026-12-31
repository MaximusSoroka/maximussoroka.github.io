"""Industry landing pages (PT-PT + EN): restaurants & cafés, barbershops & salons.
Copy: /workspace/marketing/branchen_landingpages_2026-12-13.md (Marketing, 13.12.2026).
Built by build.py via verticals.build(globals()); sitemap/llms entries via sitemap_entries() / llms_lines()."""
from __future__ import annotations
import json
import re

DATE = "2026-12-13"
OFFER_PT = "Um site Vitrine de uma página fica pronto em 5–7 dias úteis após um briefing completo. Vê primeiro o site acabado e só paga após a sua aceitação. Sem sinal e sem mensalidade obrigatória. Os acessos e ficheiros são entregues após a receção do pagamento; os ficheiros são seus e o domínio fica em seu nome."
OFFER_EN = "A one-page Vitrine site is ready in 5–7 working days after a complete briefing. You see the finished site first and pay only after you approve it. No deposit, no mandatory subscription. Access and files are handed over once payment is received; the files are yours and the domain is set up in your name."
OFFER_HERO = {
    "pt": "Preços públicos fixos. Orçamento por escrito em 24 h úteis — pagamento apenas após a sua aceitação do site, sem sinal.",
    "en": "Fixed package prices. Written quote in 24 business hours — pay only after you approve the site, no deposit.",
}
VAT_NOTE = {
    "pt": "Preços finais. IVA isento ao abrigo do artigo 53.º do CIVA. Os prazos contam a partir do briefing completo (textos, fotografias, logótipo, acessos), não da primeira mensagem.",
    "en": "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal). Delivery times count from the complete briefing (texts, photos, logo, access), not from the first message.",
}
TRUST = {
    "pt": "Resposta por escrito em 24 horas · Pagamento após a aceitação do site pelo cliente · Ficheiros e domínio em seu nome",
    "en": "Written reply within 24 hours · Payment after you approve the site · Files and domain in your name",
}
STRIP = {
    "pt": [("Primeiro vê, depois paga", "Orçamento por escrito antes de começar. Pagamento após a aceitação do site pelo cliente."),
           ("Preço final, sem mensalidade obrigatória", "Preços finais. IVA isento ao abrigo do artigo 53.º do CIVA. O plano Care é opcional e os ficheiros ficam seus."),
           ("Feito a partir de Lisboa, em PT e EN", "Para pequenos negócios de Lisboa, com preços públicos aqui no site.")],
    "en": [("See it first, then pay", "A written quote before we start. Payment after you approve the site. Access and files are handed over once payment is received."),
           ("Final price, no mandatory monthly fee", "Final prices. No VAT charged – exempt under Art. 53 CIVA (Portugal). Care is optional and the files are yours."),
           ("Built from Lisbon, in PT and EN", "For small businesses in Lisbon, with public prices right here on the site.")],
}
UI = {
    "pt": {"strip_h": "Porque a Desire Agency", "sit": "Situação", "sol": "Como o site resolve", "pkg_note_cta": "Pedir um orçamento por escrito",
           "offer_h": "Veja primeiro, pague após a aceitação", "more": "Para saber mais", "cares_cancel": "",
           "demo_open": "Ver demo →", "demo_mark": "Demo", "root_label": "Início", "crumb": "Sites por setor"},
    "en": {"strip_h": "Why Desire Agency", "sit": "Situation", "sol": "How the site solves it", "pkg_note_cta": "Get a written quote",
           "offer_h": "See it first, pay after approval", "more": "Further reading", "cares_cancel": "",
           "demo_open": "Open demo →", "demo_mark": "Demo", "root_label": "Home", "crumb": "Websites by industry"},
}

V = {
 "restaurantes": {
  "paths": {"pt": "/pt/restaurantes/", "en": "/restaurants/"},
  "hero_img": ("tasca-desktop", "cafe-mobile", "Tasca do Pátio Azul · demo"),
  "mock_alt": {
    "pt": ("Captura de ecrã em computador da demo Tasca do Pátio Azul (tasca fictícia em Lisboa)", "Captura de ecrã no telemóvel da demo Linden & Oat (café fictício em Dublin)"),
    "en": ("Desktop screenshot of the demo site Tasca do Pátio Azul (fictional tasca in Lisbon)", "Phone screenshot of the demo site Linden & Oat (fictional café in Dublin)")},
  "reco_badge": {"pt": "Recomendado para público turístico", "en": "Recommended for tourist audiences"},
  "reco_pkg": "Maison",
  "form_pkg_default": None,
  "pt": {
    "title": "Sites para restaurantes e cafés em Lisboa — Desire Agency",
    "description": "Site para o seu restaurante ou café em Lisboa: ementa em texto, horário e reservas no telemóvel. Orçamento por escrito, pagamento após a aceitação do site pelo cliente. Desde 390 €.",
    "eyebrow": "Restaurantes & cafés · Lisboa",
    "h1": "Um site para o seu restaurante ou café em Lisboa, pronto para o telemóvel",
    "sub": "Ementa em texto, horário certo, pedido de reserva e mapa num só sítio – em português e, se quiser, em inglês. Recebe primeiro um orçamento por escrito. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal.",
    "cta": "Pedir orçamento por escrito", "cta2": "Ver a demo de restaurante →", "cta2_href": "/demos/tasca/",
    "pain_h": "O que os clientes procuram no site de um restaurante – e como resolvemos",
    "pains": [
      ("A ementa está num PDF ou numa fotografia, difícil de ler no telemóvel.", "Ementa escrita em texto, por secções e com preços: lê-se bem, pode ser traduzida e o Google consegue lê-la. O prato do dia tem um lugar próprio, fácil de atualizar."),
      ("O horário no site já não corresponde ao horário atual.", "Horário completo no topo, com dias de fecho e horários de fim de semana por extenso. No lançamento verificamos que o seu perfil Google mostra o mesmo nome, morada, horário e telefone."),
      ("Turistas e visitantes estrangeiros procuram a ementa em inglês.", "Versão em inglês da ementa, do horário e das reservas, com o mesmo cuidado da versão portuguesa (pacote Maison, dois idiomas)."),
      ("Quem quer reservar não encontra logo como o fazer, nem como chegar.", "Um botão principal bem visível – ligar, WhatsApp ou pedido de reserva – e um mapa com botão de direções e uma frase sobre o metro ou elétrico mais perto."),
    ],
    "demo_h": "Veja como pode ficar o site do seu restaurante",
    "demo_p": "Sites de demonstração que pode abrir e usar no telemóvel. Os negócios são fictícios e estão assinalados como tal; os sites são reais.",
    "demos": [("tasca", "Tasca do Pátio Azul", "Demo · Tasca / restaurante · Graça, Lisboa", "Prato do dia, ementa completa em PT/EN/DE, pedido de reserva, horário e mapa. Exemplo do pacote Maison.", "/demos/tasca/"),
              ("natal", "Tasca do Lume Calmo", "Demo · Campanha de Natal · Santos, Lisboa", "Menus de festa, vales de oferta e reservas para a época de Natal e Ano Novo. Exemplo do pacote Vitrine.", "/demos/natal/"),
              ("cafe", "Linden & Oat", "Demo · Café de bairro · Dublin", "Quadro de ementa, bolo do dia, encomendas de bolos e horário. Exemplo do pacote Vitrine.", "/demos/cafe/pt/")],
    "demo_note": "",
    "more": [("Guia: Site para restaurante em Lisboa: o que tem mesmo de ter →", "/pt/guias/site-para-restaurante-em-lisboa/"),
             ("Checklist gratuita: site e SEO local para cafés, restaurantes e salões →", "/pt/guias/checklist-site-lisboa/"),
             ("Todas as demos →", "/demos/")],
    "pkg_h": "Pacotes e preços para restaurantes e cafés",
    "pkg_reco": "A nossa recomendação: para um restaurante ou café com muitos visitantes estrangeiros, o Maison (até 8 páginas, dois idiomas). Se o seu público é sobretudo local, uma página Vitrine bem feita com ementa, horário e contacto costuma chegar; o Atelier serve se quiser páginas separadas, por exemplo para a ementa e para eventos.",
    "faq_h": "Perguntas de quem tem um restaurante ou café",
    "faq": [
      ("Tenho de pagar alguma coisa antes?", "Não. Recebe primeiro um orçamento por escrito. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal."),
      ("E se eu não tiver textos ou fotografias prontos?", "Trabalhamos com o que já tem: a ementa atual, fotografias do telemóvel da sala e dos pratos. Dizemos-lhe por escrito o que falta. Sessões fotográficas não estão incluídas; o prazo começa quando tivermos o material."),
      ("A ementa em PDF que já tenho pode ficar no site?", "Pode ficar como ligação adicional, mas recomendamos a ementa também em texto: lê-se melhor no telemóvel e é mais fácil de atualizar."),
      ("Posso ligar o site ao meu perfil no Google ou às redes sociais?", "Sim. Ligamos o site aos seus perfis e, no lançamento, verificamos que nome, morada, horário e telefone coincidem com o perfil Google."),
      ("O site fica meu?", "Sim. Os ficheiros são seus e o domínio fica registado em seu nome. Não há mensalidade obrigatória; o Care (29 €/mês) é opcional."),
    ],
    "form_h": "Pedir orçamento para o seu restaurante ou café",
    "form_p": "Conte-nos um pouco sobre o seu restaurante ou café. Respondemos por escrito, por e-mail, com perguntas ou um orçamento – sem compromisso e sem telefonemas. Pagamento apenas após a sua aceitação do site acabado, sem sinal.",
    "ph": "Ex.: Tenho um café na Graça e gostava de um site com a ementa em texto, horário e pedido de reserva, também em inglês.",
    "send": "Enviar pedido de orçamento", "subject": "Novo pedido (PT) – Restaurantes",
  },
  "en": {
    "title": "Websites for restaurants and cafés in Lisbon — Desire Agency",
    "description": "A website for your restaurant or café in Lisbon: menu as text, opening hours and table requests on mobile. Written quote first, payment after you approve the site. From €390.",
    "eyebrow": "Restaurants & cafés · Lisbon",
    "h1": "A website for your restaurant or café in Lisbon, made for the phone",
    "sub": "Menu as text, correct opening hours, table requests and a map in one place – in Portuguese and, if you like, in English. You get a written quote first. Payment after you approve the site. Access and files are handed over once payment is received. No deposit.",
    "cta": "Get a written quote", "cta2": "See the restaurant demo →", "cta2_href": "/demos/tasca/en/",
    "pain_h": "What guests look for on a restaurant website – and how we solve it",
    "pains": [
      ("The menu is a PDF or a photo that is hard to read on a phone.", "The menu is written as text, by section and with prices: easy to read, easy to translate, and readable for Google. The dish of the day gets its own spot that is easy to update."),
      ("The opening hours on the site no longer match the current ones.", "Full opening hours at the top, with closing days and weekend hours written out. At launch we check that your Google profile shows the same name, address, hours and phone number."),
      ("Tourists and international guests look for the menu in English.", "An English version of the menu, opening hours and bookings, with the same care as the Portuguese version (Maison package, two languages)."),
      ("Guests who want to book can't immediately see how, or how to get there.", "One clearly visible main button – call, WhatsApp or table request – plus a map with a directions button and a line about the nearest metro or tram."),
    ],
    "demo_h": "See how your restaurant website could look",
    "demo_p": "Demo sites you can open and use on your phone. The businesses are fictional and labelled as such; the sites are real.",
    "demos": [("tasca", "Tasca do Pátio Azul", "Demo · Tavern / restaurant · Graça, Lisbon", "Dish of the day, full menu in PT/EN/DE, table requests, opening hours and a map. Example of the Maison package.", "/demos/tasca/en/"),
              ("natal", "Tasca do Lume Calmo", "Demo · Christmas campaign · Santos, Lisbon", "Festive menus, gift vouchers and bookings for the Christmas and New Year season. Example of the Vitrine package.", "/demos/natal/en/"),
              ("cafe", "Linden & Oat", "Demo · Neighbourhood café · Dublin", "Menu board, today's bake, cake orders and opening hours. Example of the Vitrine package.", "/demos/cafe/")],
    "demo_note": "",
    "more": [("Checklist: website & local SEO for cafés, restaurants & salons in Lisbon →", "/guides/website-checklist-lisbon/"),
             ("Guide: Small business website in Lisbon: what it actually needs →", "/guides/small-business-website-lisbon/"),
             ("All demos →", "/demos/en/")],
    "pkg_h": "Packages and prices for restaurants and cafés",
    "pkg_reco": "Our recommendation: for a restaurant or café with many international guests, Maison (up to 8 pages, two languages). If your guests are mostly local, a well-made one-page Vitrine site with menu, opening hours and contact is usually enough; Atelier fits if you want separate pages, for example for the menu and for events.",
    "faq_h": "Questions from restaurant and café owners",
    "faq": [
      ("Do I have to pay anything upfront?", "No. You get a written quote first. Payment after you approve the site. Access and files are handed over once payment is received. No deposit."),
      ("What if I don't have texts or photos ready?", "We work with what you already have: your current menu and phone photos of the room and the dishes. We tell you in writing what is missing. Photo shoots are not included; delivery time starts once we have the material."),
      ("Can the menu PDF I already have stay on the site?", "It can stay as an extra link, but we recommend the menu as text as well: it is easier to read on a phone and easier to update."),
      ("Can you link the site to my Google profile or social media?", "Yes. We link the site to your profiles and, at launch, check that name, address, opening hours and phone number match your Google profile."),
      ("Will I own the site?", "Yes. You own the files, and the domain is set up in your name. There is no mandatory monthly fee; Care (€29/month) is optional."),
    ],
    "form_h": "Get a quote for your restaurant or café",
    "form_p": "Tell us a little about your restaurant or café. We reply in writing, by email, with questions or a written quote – no obligation and no sales calls. Payment only after you approve the finished site, no deposit.",
    "ph": "E.g. I run a café in Graça and would like a site with the menu as text, opening hours and table requests, also in English.",
    "send": "Send quote request", "subject": "New enquiry (EN) – Restaurants",
  },
 },
 "barbearias": {
  "paths": {"pt": "/pt/barbearias/", "en": "/barbershops/"},
  "hero_img": ("barbearia-desktop", "barbearia-mobile", "Barbearia Navalha d'Ouro · demo"),
  "mock_alt": {
    "pt": ("Captura de ecrã em computador da demo Barbearia Navalha d'Ouro (barbearia fictícia em Lisboa)", "Captura de ecrã no telemóvel da demo Barbearia Navalha d'Ouro (barbearia fictícia em Lisboa)"),
    "en": ("Desktop screenshot of the demo site Barbearia Navalha d'Ouro (fictional barbershop in Lisbon)", "Phone screenshot of the demo site Barbearia Navalha d'Ouro (fictional barbershop in Lisbon)")},
  "reco_badge": {"pt": "Recomendado para barbearias e salões", "en": "Recommended for barbershops and salons"},
  "reco_pkg": "Vitrine",
  "pt": {
    "title": "Sites para barbearias e salões em Lisboa — Desire Agency",
    "description": "Site para barbearia ou salão em Lisboa: serviços, preços e marcação por WhatsApp no telemóvel. Orçamento por escrito, pagamento após a aceitação do site pelo cliente. Desde 390 €.",
    "eyebrow": "Barbearias & salões · Lisboa",
    "h1": "Um site para a sua barbearia ou salão em Lisboa, com serviços, preços e marcação à vista",
    "sub": "Serviços e preços em texto, horário completo e um botão de marcação por WhatsApp logo no topo, no telemóvel. Recebe primeiro um orçamento por escrito. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal.",
    "cta": "Pedir orçamento por escrito", "cta2": "Ver a demo de barbearia →", "cta2_href": "/demos/barbearia/",
    "pain_h": "O que os clientes procuram no site de uma barbearia ou salão – e como resolvemos",
    "pains": [
      ("Os serviços e preços não estão claros, ou só aparecem numa fotografia da tabela.", "Lista de serviços em texto, com preço e duração aproximada de cada um. Poupa perguntas e evita surpresas."),
      ("Quem quer marcar não encontra logo um botão para o fazer.", "Um botão principal de marcação por WhatsApp, com mensagem já preparada, visível logo no topo no telemóvel – ou uma ligação para a sua ferramenta de marcações atual."),
      ("O horário e os dias de folga não se percebem num relance.", "Horário completo no topo, com dias de folga por extenso, e indicação de “aberto agora” como na nossa demo. No lançamento verificamos que o perfil Google mostra o mesmo."),
      ("O trabalho feito não se vê, ou as fotografias são genéricas.", "Galeria com fotografias reais do espaço e dos cortes, leves para abrir depressa em dados móveis."),
    ],
    "demo_h": "Veja como pode ficar o site da sua barbearia",
    "demo_p": "Site de demonstração que pode abrir e usar no telemóvel. O negócio é fictício e está assinalado como tal; o site é real.",
    "demos": [("barbearia", "Barbearia Navalha d'Ouro", "Demo · Barbearia · Arroios, Lisboa", "Serviços e preços, pedido de marcação, galeria, horário com “aberto agora” e mapa. Exemplo do pacote Vitrine.", "/demos/barbearia/")],
    "demo_note": "Na demo, o formulário de marcação não envia dados. No site real, o pedido chega por WhatsApp ou e-mail.",
    "more": [("Guia: Site para barbearia em Lisboa: o que tem mesmo de ter →", "/pt/guias/site-para-barbearia-em-lisboa/"),
             ("Checklist gratuita: site e SEO local para cafés, restaurantes e salões →", "/pt/guias/checklist-site-lisboa/"),
             ("Todas as demos →", "/demos/")],
    "pkg_h": "Pacotes e preços para barbearias e salões",
    "pkg_reco": "A nossa recomendação: para a maioria das barbearias e salões, o Vitrine – uma página com serviços e preços, galeria, horário, mapa e marcação por WhatsApp. Se quiser páginas separadas, por exemplo para a equipa, os serviços ou uma segunda morada, o Atelier (até 5 páginas). Se atende muitos clientes estrangeiros, o Maison em dois idiomas.",
    "faq_h": "Perguntas de quem tem uma barbearia ou salão",
    "faq": [
      ("Tenho de pagar alguma coisa antes?", "Não. Recebe primeiro um orçamento por escrito. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal."),
      ("Já uso uma ferramenta de marcações como Fresha ou Booksy. Posso mantê-la?", "Sim. O botão de marcação do site pode levar diretamente à sua página nessas ferramentas. Assim mantém o sistema que já usa, sem precisar de um sistema próprio."),
      ("E se eu não tiver textos ou fotografias prontos?", "Trabalhamos com a sua lista de serviços atual e com fotografias do telemóvel do espaço e dos trabalhos. Dizemos-lhe por escrito o que falta. Sessões fotográficas não estão incluídas; o prazo começa quando tivermos o material."),
      ("O site fica meu?", "Sim. Os ficheiros são seus e o domínio fica registado em seu nome. Não há mensalidade obrigatória; o Care (29 €/mês) é opcional e cancela-se com 30 dias de aviso."),
    ],
    "form_h": "Pedir orçamento para a sua barbearia ou salão",
    "form_p": "Conte-nos um pouco sobre a sua barbearia ou salão. Respondemos por escrito, por e-mail, com perguntas ou um orçamento – sem compromisso e sem telefonemas. Pagamento apenas após a sua aceitação do site acabado, sem sinal.",
    "ph": "Ex.: Tenho uma barbearia em Arroios e gostava de um site com serviços, preços, horário e marcação por WhatsApp.",
    "send": "Enviar pedido de orçamento", "subject": "Novo pedido (PT) – Barbearias",
  },
  "en": {
    "title": "Websites for barbershops and salons in Lisbon — Desire Agency",
    "description": "A website for your barbershop or salon in Lisbon: services, prices and WhatsApp booking on mobile. Written quote first, payment after you approve the site. From €390.",
    "eyebrow": "Barbershops & salons · Lisbon",
    "h1": "A website for your barbershop or salon in Lisbon, with services, prices and booking in view",
    "sub": "Services and prices as text, full opening hours and a WhatsApp booking button right at the top, on the phone. You get a written quote first. Payment after you approve the site. Access and files are handed over once payment is received. No deposit.",
    "cta": "Get a written quote", "cta2": "See the barbershop demo →", "cta2_href": "/demos/barbearia/en/",
    "pain_h": "What clients look for on a barbershop or salon website – and how we solve it",
    "pains": [
      ("Services and prices aren't clear, or only appear as a photo of the price list.", "A service list written as text, with the price and approximate duration of each one. It saves questions and avoids surprises."),
      ("Clients who want to book can't immediately find a button to do it.", "One main WhatsApp booking button with a pre-filled message, visible right at the top on a phone – or a link to the booking tool you already use."),
      ("Opening hours and days off aren't clear at a glance.", "Full opening hours at the top, with days off written out, and an “open now” indicator as in our demo. At launch we check that your Google profile shows the same."),
      ("Your work isn't shown, or the photos are generic.", "A gallery with real photos of the space and your cuts, kept light so they open quickly on mobile data."),
    ],
    "demo_h": "See how your barbershop website could look",
    "demo_p": "A demo site you can open and use on your phone. The business is fictional and labelled as such; the site is real.",
    "demos": [("barbearia", "Navalha d'Ouro Barbershop", "Demo · Barbershop · Arroios, Lisbon", "Services and prices, booking request, gallery, opening hours with “open now” and a map. Example of the Vitrine package.", "/demos/barbearia/en/")],
    "demo_note": "In the demo, the booking form doesn't send data. On a real site, the request arrives by WhatsApp or email.",
    "more": [("Checklist: website & local SEO for cafés, restaurants & salons in Lisbon →", "/guides/website-checklist-lisbon/"),
             ("Guide: Small business website in Lisbon: what it actually needs →", "/guides/small-business-website-lisbon/"),
             ("All demos →", "/demos/en/")],
    "pkg_h": "Packages and prices for barbershops and salons",
    "pkg_reco": "Our recommendation: for most barbershops and salons, Vitrine – one page with services and prices, gallery, opening hours, map and WhatsApp booking. If you want separate pages, for example for the team, the services or a second location, Atelier (up to 5 pages). If you serve many international clients, Maison in two languages.",
    "faq_h": "Questions from barbershop and salon owners",
    "faq": [
      ("Do I have to pay anything upfront?", "No. You get a written quote first. Payment after you approve the site. Access and files are handed over once payment is received. No deposit."),
      ("I already use a booking tool like Fresha or Booksy. Can I keep it?", "Yes. The booking button on the site can link straight to your page on those tools. You keep the system you already use, without needing a system of your own."),
      ("What if I don't have texts or photos ready?", "We work with your current service list and phone photos of the space and your work. We tell you in writing what is missing. Photo shoots are not included; delivery time starts once we have the material."),
      ("Will I own the site?", "Yes. You own the files, and the domain is set up in your name. There is no mandatory monthly fee; Care (€29/month) is optional and can be cancelled with 30 days’ notice."),
    ],
    "form_h": "Get a quote for your barbershop or salon",
    "form_p": "Tell us a little about your barbershop or salon. We reply in writing, by email, with questions or a written quote – no obligation and no sales calls. Payment only after you approve the finished site, no deposit.",
    "ph": "E.g. I run a barbershop in Arroios and would like a site with services, prices, opening hours and WhatsApp booking.",
    "send": "Send quote request", "subject": "New enquiry (EN) – Barbershops",
  },
 },
}
KEYS = tuple(V)
FOOT_LABEL = {"pt": "Para o seu setor", "en": "For your industry", "de": "For your industry"}
FOOT_LINKS = {
    "pt": [("Restaurantes e cafés", "/pt/restaurantes/"), ("Barbearias e salões", "/pt/barbearias/")],
    "en": [("Restaurants & cafés", "/restaurants/"), ("Barbershops & salons", "/barbershops/")],
}


def pkey(k: str) -> str:
    return "vert-" + k


def footer_industry(lang: str, root: str) -> str:
    """Footer block (two links) in the page language; German pages show the English pair."""
    lk = "pt" if lang == "pt" else "en"
    items = "".join(f'\n            <li><a href="{root}{p.lstrip("/")}" hreflang="{"pt-PT" if lk == "pt" else "en"}">{t}</a></li>' for t, p in FOOT_LINKS[lk])
    return f'\n          <h3>{FOOT_LABEL[lang]}</h3>\n          <ul>{items}\n          </ul>'


def pkg_cards(ns, lang: str, v: dict) -> str:
    esc = ns["esc"]
    t = ns["WEBSITES"][lang]
    reco = v["reco_pkg"]
    out = []
    for name, sub, who, feats, price, monthly, delivery, revs in t["packages"]:
        fl = "".join(f"<li>{esc(f)}</li>" for f in feats)
        meta = ""
        if delivery:
            meta = (f'<dl class="pkg-meta"><div><dt>{esc(t["delivery"])}</dt><dd>{esc(delivery)}</dd></div>'
                    f'<div><dt>{esc(t["revisions"])}</dt><dd>{esc(revs)}</dd></div></dl>')
        pre = "" if monthly else f'<span class="price-from">{esc(t["from"])}</span>'
        post = f'<span class="price-sub">{esc(t["per_month"])}</span>' if monthly else ""
        isr = name == reco
        badge = f'<span class="pill pill-reco">{esc(v["reco_badge"][lang])}</span>' if isr else ""
        btn = "btn btn-primary" if isr else "btn btn-ghost"
        out.append(f"""
          <article class="product pkg{" is-featured" if isr else ""}" id="pkg-{name.lower()}">
            <span class="pill">{esc(sub)}</span>{badge}
            <h3>{esc(name)}</h3>
            <p>{esc(who)}</p>
            <div class="price-line">{pre}<span class="price-big">{esc(price)}</span>{post}</div>
            <ul class="checks checks-sm">{fl}</ul>
            {meta}
            <div class="actions"><a class="{btn}" href="?pacote={esc(name)}#contacto">{esc(t["ask"].format(name=name))} <span class="arrow" aria-hidden="true">→</span></a></div>
          </article>""")
    return "".join(out)


def demo_cards(ns, lang: str, v: dict, root: str) -> str:
    esc = ns["esc"]
    ui = UI[lang]
    out = []
    for slug, name, niche, feat, href in v[lang]["demos"]:
        out.append(f"""
          <a class="product demo-card" href="{root}{href.lstrip("/")}">
            <img src="{root}img/demos/{slug}.svg" width="800" height="500" alt="" loading="lazy" decoding="async">
            <div class="demo-card-body">
              <span class="pill pill-demo">{ui["demo_mark"]}</span>
              <p class="demo-kicker">{esc(niche)}</p>
              <h3>{esc(name)}</h3>
              <p>{esc(feat)}</p>
              <span class="text-link">{ui["demo_open"]}</span>
            </div>
          </a>""")
    return "".join(out)


def hero_visual(ns, lang: str, v: dict, root: str) -> str:
    esc = ns["esc"]
    d, m, label = v["hero_img"]
    a_d, a_m = v["mock_alt"][lang]
    return (f'<figure class="device-duo">'
            f'<div class="device-desktop"><div class="dbar" aria-hidden="true"><i></i><i></i><i></i><span>{esc(label)}</span></div>'
            f'<img src="{root}img/mockups/{d}.svg" width="1200" height="750" alt="{esc(a_d)}" decoding="async" fetchpriority="high"></div>'
            f'<div class="device-phone"><img src="{root}img/mockups/{m}.svg" width="360" height="780" alt="{esc(a_m)}" decoding="async" fetchpriority="high"></div>'
            f'<figcaption>{esc(ns["MOCK_CAP"][lang])}</figcaption></figure>')


def body(ns, key: str, lang: str) -> str:
    esc = ns["esc"]
    v = V[key]
    c = v[lang]
    ui = UI[lang]
    root = ns["page_paths"](lang, 0, pkey(key))["root"]
    strip = "".join(f"<li><strong>{esc(h)}</strong><span>{esc(p)}</span></li>" for h, p in STRIP[lang])
    pains = "".join(f'<li class="pain"><p class="pain-sit"><span class="pain-lbl">{ui["sit"]}</span>{esc(s)}</p>'
                    f'<p class="pain-sol"><span class="pain-lbl">{ui["sol"]}</span>{esc(a)}</p></li>' for s, a in c["pains"])
    more = "".join(f'<li><a href="{root}{p.lstrip("/")}">{esc(t)}</a></li>' for t, p in c["more"])
    demo_note = f'<p class="note">{esc(c["demo_note"])}</p>' if c["demo_note"] else ""
    faq = "".join(f'<details><summary>{esc(q)}</summary><div class="faq-a"><p>{esc(a)}</p></div></details>' for q, a in c["faq"])
    offer = OFFER_PT if lang == "pt" else OFFER_EN
    cta_href = "#contacto"
    return f"""
      <header class="hero web-hero has-visual vert-hero">
        <div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div>
        <div class="hero-copy">
        <p class="kicker">{esc(c["eyebrow"])}</p>
        <h1 class="page-title">{esc(c["h1"])}</h1>
        <p class="lede">{esc(c["sub"])}</p>
        <div class="actions">
          <a class="btn btn-primary" href="{cta_href}">{esc(c["cta"])} <span class="arrow" aria-hidden="true">→</span></a>
        </div>
        <p class="hero-links"><a href="{root}{c["cta2_href"].lstrip("/")}">{esc(c["cta2"])}</a></p>
        <p class="hero-trust" role="note">{esc(TRUST[lang])}</p>
        <p class="hero-offer"><a href="#startangebot">{esc(OFFER_HERO[lang])}</a></p>
        </div>
        {hero_visual(ns, lang, v, root)}
      </header>
      <section class="section vstrip-sec" aria-labelledby="why-h">
        <h2 class="visually-hidden" id="why-h">{ui["strip_h"]}</h2>
        <ul class="vstrip">{strip}</ul>
      </section>
      <section class="section" id="problemas">
        <div class="section-head"><h2>{esc(c["pain_h"])}</h2></div>
        <ul class="pain-grid">{pains}</ul>
      </section>
      <section class="section examples-section" id="demos">
        <div class="section-head"><div><h2>{esc(c["demo_h"])}</h2><p>{esc(c["demo_p"])}</p></div></div>
        <div class="products demo-grid vert-demos n{len(c["demos"])}">{demo_cards(ns, lang, v, root)}
        </div>
        {demo_note}
        <ul class="vert-more">{more}</ul>
      </section>
      <section class="section" id="pacotes">
        <div class="section-head"><h2>{esc(c["pkg_h"])}</h2></div>
        <p class="pkg-reco">{esc(c["pkg_reco"])}</p>
        <div class="products products-4">{pkg_cards(ns, lang, v)}
        </div>
        <p class="note">{esc(VAT_NOTE[lang])}</p>
        <aside class="intro-offer" id="startangebot">
          <h2>{ui["offer_h"]}</h2>
          <p>{esc(offer)}</p>
          <p class="actions"><a class="btn btn-ghost" href="#contacto">{esc(ui["pkg_note_cta"])} <span class="arrow" aria-hidden="true">→</span></a></p>
        </aside>
      </section>
      <section class="section" id="perguntas">
        <div class="section-head"><h2>{esc(c["faq_h"])}</h2></div>
        <div class="faq">{faq}</div>
      </section>{ns["contact_form"](lang, {"form_h": c["form_h"], "form_p": c["form_p"], "subject": c["subject"],
                                           "next": ns["site_url"](v["paths"][lang]) + "?enviado=1#obrigado", "ph": c["ph"], "send": c["send"]})}
"""


def jsonld(ns, key: str, lang: str) -> str:
    c = V[key][lang]
    payload = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]],
        "url": ns["site_url"](V[key]["paths"][lang]),
    }
    dumped = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'  <script type="application/ld+json">\n{dumped}\n  </script>\n'


def build(ns: dict) -> None:
    """ns = build.py globals."""
    reg = ns["CANONICAL"]
    for key in KEYS:
        p = V[key]["paths"]
        for lg in ("pt", "en"):
            reg[(lg, pkey(key))] = p[lg]
        reg[("de", pkey(key))] = reg[("de", "websites")]
    for key in KEYS:
        for lang in ("pt", "en"):
            c = V[key][lang]
            doc = ns["shell"](lang, pkey(key), 0, c["title"], c["description"], body(ns, key, lang), extra_head=jsonld(ns, key, lang))
            doc = ns["split_h1"](doc)
            # hreflang only between the PT-PT page and its EN counterpart (no DE version of these pages)
            doc = re.sub(r'  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", doc)
            alt = (f'  <link rel="alternate" hreflang="pt-PT" href="{ns["site_url"](V[key]["paths"]["pt"])}">\n'
                   f'  <link rel="alternate" hreflang="en" href="{ns["site_url"](V[key]["paths"]["en"])}">\n'
                   f'  <link rel="alternate" hreflang="x-default" href="{ns["site_url"](V[key]["paths"]["en"])}">\n')
            doc = doc.replace('  <meta name="theme-color"', alt + '  <meta name="theme-color"', 1)
            # header CTA jumps to the form on this page
            doc = re.sub(r'(class="btn btn-primary btn-sm nav-cta" href=")[^"]*#contacto"', r'\1#contacto"', doc, count=1)
            ns["write"](ns["ROOT"] / V[key]["paths"][lang].strip("/") / "index.html", doc)


def sitemap_entries():
    return [(V[k]["paths"][lg], "0.8", "monthly", DATE) for k in KEYS for lg in ("pt", "en")]


def llms_lines(site: str) -> str:
    out = []
    desc = {
        "restaurantes": ("Restaurants & cafés in Lisbon", "Landing pages for restaurants and cafés in Lisbon: menu as text, correct opening hours, English menu, table requests and map. Written quote first, payment after you approve the site (no deposit), packages Vitrine from €390, Atelier from €750, Maison from €1,190, final prices (Art. 53 CIVA), FAQ and links to fictional demo sites."),
        "barbearias": ("Barbershops & salons in Lisbon", "Landing pages for barbershops and salons in Lisbon: services and prices as text, WhatsApp booking button, opening hours, gallery. Written quote first, payment after you approve the site (no deposit), packages Vitrine from €390, Atelier from €750, Maison from €1,190, final prices (Art. 53 CIVA), FAQ and a fictional demo site."),
    }
    for k in KEYS:
        t, d = desc[k]
        p = V[k]["paths"]
        out.append(f"- Industry page, {t}: [PT]({site}{p['pt']}) · [EN]({site}{p['en']}). {d}")
    return "\n".join(out)
