"""SEO articles for desire-agency.com (built by build.py via seo.build / seo.sitemap_entries)."""
from __future__ import annotations
import re

ARTICLES = [
    {
        "lang": "pt",
        "slug": "site-para-restaurante-em-lisboa",
        "path": "/pt/guias/site-para-restaurante-em-lisboa/",
        "date": "2026-12-11",
        "title": "Site para restaurante em Lisboa: o que deve ter",
        "description": "O que um site de restaurante em Lisboa precisa de ter: horário, ementa em texto, reservas, fotografias, mapa. Quanto custa e quanto demora.",
        "body": "\n      <article>\n        <p class=\"eyebrow\">Guia · Lisboa</p>\n        <h1>Site para restaurante em Lisboa: o que tem mesmo de ter</h1>\n        <p>Quem procura um sítio para comer em Lisboa pesquisa no telemóvel, muitas vezes já na rua e com fome. Se o seu restaurante, tasca ou café não aparece com a informação certa em poucos segundos, a pessoa segue para o próximo. Este guia diz o que um site de restaurante precisa de ter, o que pode ficar de fora e quanto custa ter um bem feito, sem rodeios.</p>\n\n        <h2>1. Horário, morada e telefone, logo no topo</h2>\n        <p>A pergunta mais frequente de quem visita o site de um restaurante é simples: está aberto agora e como chego lá? Ponha o horário, a morada e um botão para ligar bem visíveis, sem obrigar a descer a página. Se fecha um dia por semana ou tem horário diferente ao fim de semana, escreva-o por extenso. Um horário desatualizado é pior do que nenhum.</p>\n        <p>Atenção também à consistência: o nome, a morada, o horário e o telefone no site devem ser iguais aos do seu perfil no Google. Quando há diferenças, os clientes ficam sem saber em qual acreditar.</p>\n\n        <h2>2. A ementa em texto, não só numa fotografia ou PDF</h2>\n        <p>Uma fotografia da ementa de papel é difícil de ler no telemóvel, não se pode copiar nem traduzir e os motores de busca não a leem bem. Escreva a ementa em texto, por secções (entradas, pratos, sobremesas, bebidas), com os preços. Se tem prato do dia, dê-lhe um lugar próprio e fácil de atualizar. Se mudar de preços, altera-se o texto e pronto.</p>\n        <p>Se quiser que turistas também o encontrem, uma versão em inglês da ementa ajuda. Pode ser uma segunda página, com o mesmo cuidado da primeira.</p>\n\n        <h2>3. Uma forma clara de reservar ou pedir informação</h2>\n        <p>Escolha uma ação principal e deixe-a evidente: ligar, enviar mensagem por WhatsApp ou preencher um pequeno formulário de pedido de reserva. Três opções com o mesmo destaque confundem. Um pedido de reserva com nome, data, hora e número de pessoas, que chega ao seu email ou telemóvel, é suficiente para a maioria dos restaurantes pequenos. Não precisa de um sistema de reservas complicado para começar.</p>\n\n        <h2>4. Fotografias reais e leves</h2>\n        <p>Mostre a sala, a esplanada e os pratos como são. Fotografias genéricas de bancos de imagens não enganam ninguém e não trazem ninguém à porta. Também contam para a velocidade: imagens demasiado pesadas deixam o site lento em dados móveis, e uma página que demora a abrir perde visitantes. Poucas fotografias, bem tratadas e redimensionadas, funcionam melhor do que uma galeria enorme.</p>\n\n        <h2>5. Mapa e como chegar</h2>\n        <p>Um mapa incorporado e um botão de direções poupam chamadas e enganos. Se há estacionamento difícil, metro ou elétrico perto, uma frase a dizê-lo vale ouro para quem não conhece o bairro.</p>\n\n        <h2>6. O que pode deixar para depois</h2>\n        <ul>\n          <li>Animações pesadas e vídeos de fundo que atrasam a página.</li>\n          <li>Um blogue que ninguém vai atualizar.</li>\n          <li>Uma loja online, a não ser que venda mesmo produtos para enviar.</li>\n          <li>Rastreio e banners de cookies, se não precisar de estatísticas detalhadas. Menos coisas para gerir e para explicar aos clientes.</li>\n        </ul>\n\n        <h2>7. Quanto custa e quanto tempo demora</h2>\n        <p>Para um restaurante pequeno, uma página bem feita costuma chegar: horário, ementa, fotografias, mapa e contacto. Na Desire Agency, em Lisboa, é o pacote Vitrine, <strong>desde 390 €</strong>, em português, inglês ou alemão, pronto em 5–7 dias úteis depois de recebermos o briefing completo (textos, fotografias, logótipo, acessos). Se precisar de mais páginas, por exemplo ementa, eventos e contactos separados, o pacote Atelier começa nos 750 €. Os preços são finais; estamos isentos de IVA ao abrigo do artigo 53.º do CIVA.</p>\n        <p>Recebe primeiro um orçamento por escrito e só paga depois de o site estar concluído, sem sinal. Os ficheiros e o domínio ficam em seu nome. Não há mensalidade de construtor de sites; existe um plano opcional de manutenção (Care, 29 € por mês, cancelável com 30 dias de aviso).</p>\n\n        <h2>8. Veja como pode ficar</h2>\n        <p>Preparámos sites de demonstração para vários tipos de negócio. Os negócios são fictícios, servem apenas para mostrar o estilo e as funções. Para restaurantes, veja a <em>Tasca do Pátio Azul</em> (prato do dia, ementa completa, pedido de reserva, horário e mapa) e a <em>Tasca do Lume Calmo</em> (campanha de Natal com menus de festa e reservas). Pode vê-las em <a href=\"{demos}\">exemplos</a>.</p>\n\n        <h2>Lista rápida antes de lançar o site</h2>\n        <ol>\n          <li>Horário, morada e telefone iguais aos do perfil no Google.</li>\n          <li>Ementa em texto, com preços atualizados.</li>\n          <li>Um botão principal: ligar, WhatsApp ou pedido de reserva.</li>\n          <li>Fotografias reais, leves e com texto alternativo.</li>\n          <li>Mapa e direções.</li>\n          <li>Abrir o site no telemóvel e testar tudo com uma só mão.</li>\n        </ol>\n\n        <p>Quer um site assim para o seu restaurante? Veja os <a href=\"{websites}\">pacotes e preços</a> ou <a href=\"{websites}#contacto\">peça um orçamento por escrito</a>. Respondemos em 24 horas.</p>\n      </article>\n",
    },
]


def build(ns: dict) -> None:
    """ns = build.py globals."""
    from pathlib import Path
    for a in ARTICLES:
        key = "seo-" + a["slug"]
        lang = a["lang"]
        ns["CANONICAL"][(lang, key)] = a["path"]
        for other in ("en", "de", "pt"):
            if other != lang:
                ns["CANONICAL"][(other, key)] = ns["CANONICAL"][(other, "websites")]
        paths = ns["page_paths"](lang, 0, key)
        body = a["body"].replace("{websites}", paths["websites"]).replace("{demos}", paths["demos"])
        doc = ns["shell"](lang, key, 0, a["title"] + " — Desire Agency", a["description"], body)
        doc = doc.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
        doc = re.sub(r'  <link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', "", doc)
        doc = doc.replace('<div class="wrap">\n\n      <article>', '<div class="wrap-narrow">\n\n      <article>', 1)
        ns["write"](ns["ROOT"] / a["path"].strip("/") / "index.html", doc)


def sitemap_entries():
    return [(a["path"], "0.7", "monthly", a["date"]) for a in ARTICLES]
