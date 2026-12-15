"""Lead-magnet checklist pages (PT-PT + EN), rendered into seo.ARTICLES.
Content: /workspace/marketing/leadmagnet_checkliste_lisboa_2026-12.md (Marketing, 11.12.2026), internal header omitted.
Checkboxes are pure client-side: nothing is stored or sent."""
from __future__ import annotations
from html import escape as _e

DATA = {'pt': {'title': 'Checklist: site e SEO local para cafés, restaurantes e salões em Lisboa',
        'seo_title': 'Checklist de site e SEO local para negócios em Lisboa',
        'description': 'Checklist gratuita com 31 pontos Sim/Não para cafés, restaurantes e salões em Lisboa: telemóvel, perfil Google, ementa e horário, '
                       'confiança e contacto. Para imprimir ou guardar em PDF.',
        'eyebrow': 'Checklist · Lisboa',
        'sub': 'Um check de 10 minutos que pode fazer sozinho, com o telemóvel na mão.',
        'how': 'Marque ☑ para cada resposta “Sim”. No fim, conte os “Sim” e comece pelos pontos que ficaram por marcar.',
        'before': 'Antes de começar: abra o seu site no telemóvel, com dados móveis, e pesquise o nome do seu negócio no Google.',
        'sections': [('1. Telemóvel e velocidade',
                      ['O site abre bem no telemóvel, sem ter de fazer zoom nem deslizar para o lado?',
                       'Consegue usar o site com uma só mão: botões grandes e fáceis de tocar?',
                       'A página abre depressa em dados móveis?',
                       'As fotografias são leves e redimensionadas, sem vídeos de fundo ou animações pesadas a atrasar a página?',
                       'O texto lê-se bem no telemóvel (tamanho de letra confortável, bom contraste)?']),
                     ('2. Perfil Google e SEO local em Lisboa',
                      ['O seu negócio tem um perfil no Google (Google Business Profile) que consegue gerir?',
                       'O nome, a morada, o horário e o telefone no site são exatamente iguais aos do perfil no Google?',
                       'O perfil no Google tem a ligação para o seu site, e os botões “Site”, “Ligar” e “Direções” funcionam?',
                       'O perfil no Google mostra o horário atual, incluindo feriados e dias de fecho?',
                       'As fotografias do perfil no Google são reais e recentes (sala, esplanada, pratos, trabalhos)?',
                       'O site diz o bairro e a cidade (por exemplo “café em Campo de Ourique, Lisboa”), para quem pesquisa por zona?',
                       'As fotografias do site têm texto alternativo que descreve o que mostram?']),
                     ('3. Oferta, ementa ou preços e horário',
                      ['O horário, a morada e o telefone estão logo no topo, sem obrigar a descer a página?',
                       'O dia de fecho semanal e os horários diferentes ao fim de semana estão escritos por extenso?',
                       'O horário no site está atualizado e é igual em todo o lado (site, Google, redes sociais)?',
                       'A ementa, a lista de serviços ou os preços estão em texto, e não só numa fotografia ou PDF?',
                       'A ementa ou a lista de serviços está organizada por secções, com os preços?',
                       'Se tem prato do dia ou especial do dia, tem um lugar próprio e fácil de atualizar no telemóvel?',
                       'As fotografias mostram o espaço, os pratos ou os trabalhos como são de verdade?']),
                     ('4. Confiança e dois idiomas (PT/EN)',
                      ['O site mostra quem está por trás do negócio (nome, história curta ou fotografia da equipa)?',
                       'Se mostra avaliações, são avaliações reais, com ligação à fonte?',
                       'Um visitante que não fala português encontra a informação essencial em inglês (ementa ou serviços, preços, horário)?',
                       'A versão em inglês tem o mesmo cuidado e a mesma atualização que a versão em português?',
                       'Há um mapa e um botão de direções, idealmente com uma frase sobre metro, elétrico ou estacionamento perto?',
                       'O site tem as páginas legais básicas (por exemplo, aviso legal e privacidade)?']),
                     ('5. Contacto e marcação sem fricção',
                      ['Há uma ação principal clara (ligar, WhatsApp ou pedido de reserva/marcação), em vez de várias opções com o mesmo destaque?',
                       'Essa ação principal está visível logo no topo, no telemóvel?',
                       'Um pedido de reserva ou marcação pede só o essencial (por exemplo nome, data, hora e número de pessoas, ou serviço)?',
                       'O pedido chega mesmo ao seu email ou telemóvel? (Já testou enviando um pedido?)',
                       'O número de telefone é clicável no telemóvel?',
                       'O formulário ou pedido funciona bem no telemóvel, com campos fáceis de preencher?'])],
        'res_h': 'O seu resultado',
        'res_count': 'Sim: {n} de 31',
        'res': [('Veja os pontos sem marca:', 'são a sua lista de tarefas, começando pela secção 1 e pela secção 2.'),
                ('Escolha 3 pontos para esta semana.',
                 'Pequenas correções, como igualar o horário no site e no Google ou passar a ementa para texto, já fazem diferença para quem procura.')],
        'cta_h': 'Quer uma segunda opinião por escrito?',
        'cta_p': ['A Desire Agency, em Lisboa, faz sites rápidos e pensados primeiro para o telemóvel para pequenos negócios, em português, inglês ou alemão.',
                  'Envie-nos o formulário e respondemos por email com um orçamento por escrito, sem compromisso. Se quiser, preparamos um primeiro rascunho e '
                  'enviamo-lo como link. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal.'],
        'links': [('Pacotes e formulário', 'https://desire-agency.com/pt/websites/'),
                  ('Exemplos (negócios fictícios, assinalados como tal)', 'https://desire-agency.com/demos/'),
                  ('Guia: site para restaurante em Lisboa', 'https://desire-agency.com/pt/guias/site-para-restaurante-em-lisboa/')],
        'print_btn': 'Imprimir / guardar em PDF',
        'reset_btn': 'Limpar marcações',
        'private': 'As marcações ficam só neste separador do navegador. Nada é guardado nem enviado.'},
 'en': {'title': 'Checklist: website & local SEO for cafés, restaurants & salons in Lisbon',
        'seo_title': 'Website & local SEO checklist for small businesses in Lisbon',
        'description': 'Free 31-point yes/no checklist for cafés, restaurants and salons in Lisbon: mobile speed, Google Business Profile, menu and hours, '
                       'trust and contact. Print it or save it as a PDF.',
        'eyebrow': 'Checklist · Lisbon',
        'sub': 'A 10-minute check you can do yourself, phone in hand.',
        'how': 'Tick ☑ for every “Yes”. At the end, count your “Yes” answers and start with the points you left unticked.',
        'before': 'Before you start: open your website on your phone, using mobile data, and search for your business name on Google.',
        'sections': [('1. Mobile and speed',
                      ['Does the site display well on a phone, without zooming or scrolling sideways?',
                       'Can you use the site with one hand, with large, easy-to-tap buttons?',
                       'Does the page open quickly on mobile data?',
                       'Are the photos light and resized, with no background videos or heavy animations slowing the page down?',
                       'Is the text easy to read on a phone (comfortable font size, good contrast)?']),
                     ('2. Google Business Profile and local SEO in Lisbon',
                      ['Does your business have a Google Business Profile that you can manage?',
                       'Are the name, address, opening hours and phone number on your site exactly the same as on your Google profile?',
                       'Does your Google profile link to your website, and do the “Website”, “Call” and “Directions” buttons work?',
                       'Does your Google profile show current opening hours, including public holidays and closing days?',
                       'Are the photos on your Google profile real and recent (room, terrace, dishes, work)?',
                       'Does the site mention the neighbourhood and the city (for example “café in Campo de Ourique, Lisbon”), for people searching by area?',
                       'Do the photos on the site have alt text describing what they show?']),
                     ('3. Offer, menu or prices and opening hours',
                      ['Are the opening hours, address and phone number right at the top, without scrolling?',
                       'Are the weekly closing day and different weekend hours written out in full?',
                       'Are the opening hours on the site up to date and the same everywhere (site, Google, social media)?',
                       'Are the menu, service list or prices written as text, and not only as a photo or PDF?',
                       'Is the menu or service list organised by section, with prices?',
                       'If you have a dish of the day or daily special, does it have its own spot that is easy to update from a phone?',
                       'Do the photos show the space, the dishes or the work as they really are?']),
                     ('4. Trust and two languages (PT/EN)',
                      ['Does the site show who is behind the business (name, short story or team photo)?',
                       'If the site shows reviews, are they real reviews that link to their source?',
                       "Can a visitor who doesn't speak Portuguese find the key information in English (menu or services, prices, opening hours)?",
                       'Does the English version get the same care and the same updates as the Portuguese version?',
                       'Is there a map and a directions button, ideally with a line about the nearest metro, tram or parking?',
                       'Does the site have the basic legal pages (for example legal notice and privacy)?']),
                     ('5. Contact and booking without friction',
                      ['Is there one clear main action (call, WhatsApp or a booking/appointment request), rather than several options with equal prominence?',
                       'Is that main action visible right at the top on a phone?',
                       'Does a booking or appointment request ask only for the essentials (for example name, date, time and number of people, or service)?',
                       'Does the request actually reach your email or phone? (Have you tested it by sending one?)',
                       'Is the phone number tappable on a phone?',
                       'Does the form or request work well on a phone, with fields that are easy to fill in?'])],
        'res_h': 'Your result',
        'res_count': 'Yes: {n} of 31',
        'res': [('Look at the unticked points:', 'they are your to-do list, starting with section 1 and section 2.'),
                ('Pick 3 points for this week.',
                 'Small fixes, like matching the opening hours on your site and on Google or putting the menu into text, already make a difference for people '
                 'searching.')],
        'cta_h': 'Would you like a second opinion in writing?',
        'cta_p': ['Desire Agency, based in Lisbon, builds fast, mobile-first websites for small businesses, in Portuguese, English or German.',
                  'Send us the form and we reply by email with a written quote, with no obligation. If you like, we prepare a first draft and send it as a '
                  'link. Payment after you approve the site. Access and files are handed over once payment is received. No deposit.'],
        'links': [('Packages and form', 'https://desire-agency.com/websites/'),
                  ('Examples (fictional businesses, labelled as such)', 'https://desire-agency.com/demos/en/'),
                  ('Guide: small business website in Lisbon', 'https://desire-agency.com/guides/small-business-website-lisbon/')],
        'print_btn': 'Print / save as PDF',
        'reset_btn': 'Clear ticks',
        'private': 'Your ticks stay in this browser tab only. Nothing is stored or sent.'}}

PATHS = {"pt": "/pt/guias/checklist-site-lisboa/", "en": "/guides/website-checklist-lisbon/"}
DATE = "2026-12-11"

_JS = ("<script>(function(){var r=document.querySelector('.ck');if(!r)return;var b=r.querySelectorAll('input[type=checkbox]'),"
       "o=r.querySelector('[data-ck-n]');function u(){var n=0;for(var i=0;i<b.length;i++)if(b[i].checked)n++;if(o)o.textContent=n;}"
       "r.addEventListener('change',u);var p=r.querySelector('[data-ck-print]');if(p)p.addEventListener('click',function(){window.print();});"
       "var c=r.querySelector('[data-ck-reset]');if(c)c.addEventListener('click',function(){for(var i=0;i<b.length;i++)b[i].checked=false;u();});u();})();</script>")


def body(lang: str) -> str:
    d = DATA[lang]
    n = 0
    secs = []
    for h, items in d["sections"]:
        lis = []
        for it in items:
            n += 1
            lis.append(f'<li><label><input type="checkbox" name="ck{n}"><span class="ck-box" aria-hidden="true"></span><span class="ck-t">{_e(it)}</span></label></li>')
        secs.append(f'<section class="ck-sec"><h2>{_e(h)}</h2><ol class="ck-list" start="{n - len(items) + 1}">{"".join(lis)}</ol></section>')
    res = "".join(f"<li><strong>{_e(a)}</strong> {_e(b)}</li>" for a, b in d["res"])
    count = _e(d["res_count"]).replace("{n}", '<span data-ck-n>0</span>')
    links = "".join(f'<li><a href="{u}">{_e(t)}</a></li>' for t, u in d["links"])
    tools = (f'<p class="ck-tools no-print"><button type="button" class="btn btn-primary" data-ck-print>{_e(d["print_btn"])}</button> '
             f'<button type="button" class="btn btn-ghost" data-ck-reset>{_e(d["reset_btn"])}</button></p>')
    return f"""
      <article class="ck">
        <p class="eyebrow">{_e(d["eyebrow"])}</p>
        <h1>{_e(d["title"])}</h1>
        <p class="lede"><strong>{_e(d["sub"])}</strong></p>
        <p>{_e(d["how"])}</p>
        <p>{_e(d["before"])}</p>
        {tools}
        <p class="note no-print">{_e(d["private"])}</p>
        <div class="ck-form">{"".join(secs)}</div>
        <section class="ck-result"><h2>{_e(d["res_h"])}</h2><p class="ck-count">{count}</p><ul>{res}</ul></section>
        <section class="ck-cta"><h2>{_e(d["cta_h"])}</h2>{"".join(f"<p>{_e(p)}</p>" for p in d["cta_p"])}<ul>{links}</ul>
          <p class="no-print"><a class="btn btn-primary" href="{{websites}}#contacto">{_e("Pedir orçamento" if lang == "pt" else "Get a written quote")} <span class="arrow" aria-hidden="true">→</span></a></p></section>
        {tools}
      </article>
{_JS}
"""


def articles() -> list:
    return [{"lang": l, "slug": PATHS[l].strip("/").split("/")[-1], "path": PATHS[l], "date": DATE,
             "title": DATA[l]["seo_title"], "description": DATA[l]["description"], "body": body(l), "jsonld": True}
            for l in ("pt", "en")]
