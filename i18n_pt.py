"""European Portuguese (pt-PT) copy for build.py. Natural copy, not literal; same facts as EN/DE."""
from __future__ import annotations


def make(N_TOOLS: int, GUIDE_EARLY_URL: str, JOURNAL_URL: str) -> dict:
    PRUEF_PT = "18 de novembro de 2026"

    HOME = {
        "title": "Sites para pequenos negócios em Lisboa — Desire Agency",
        "description": "Sites rápidos e pensados para o telemóvel, para pequenos negócios, feitos em Lisboa. Pacotes Vitrine, Atelier e Maison em português, inglês ou alemão. Orçamento gratuito em 24 horas, pagamento após a aceitação do site pelo cliente, sem sinal.",
        "eyebrow": "De Lisboa · PT, EN, DE",
        "h1_a": "Sites rápidos e honestos para pequenos negócios",
        "h1_b": "em Lisboa.",
        "lede": "Um site claro, que funciona no telemóvel, traz pedidos de contacto e fica a ser seu. Primeiro, um orçamento por escrito, gratuito. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal.",
        "cta_news": "Receber o build log",
        "cta_web": "Pedir orçamento gratuito",
        "cta_secondary": "Ver pacotes e demos",
        "cta_guide": "Guia: 9 USD de early bird",
        "guide_note": "Early bird a 9 USD em vez de 19 USD para os primeiros 50 (código EARLYBIRD). Guia em inglês.",
        "web_line": "Criamos sites rápidos, pensados para o telemóvel, para pequenos negócios. Preços finais, primeiro um orçamento por escrito.",
        "link_tpl": "Templates n8n gratuitos",
        "link_journal": "Trading journal gratuito",
        "link_n8n": "Porque recomendamos o n8n",
        "hero_note": "Orçamento gratuito em 24 horas · Pagamento após a aceitação do site pelo cliente, sem sinal",
        "offer_title": "Num relance",
        "offer_meta": "Lisboa",
        "offer_benefits": [
            "Pronto em 5–7 dias úteis após o briefing completo",
            "PT · EN · DE",
            "Pagamento após a aceitação do site pelo cliente.",
            "Orçamento por escrito, gratuito, em 24 horas",
        ],
        "offer_cta": "Orçamento gratuito por escrito",
        "bip_kicker": "O estúdio",
        "bip_title": "Com o que trabalhamos",
        "bip_text": "Uma pequena equipa de agentes de IA em Lisboa, sites de demonstração para explorar e pontos de partida gratuitos para a sua própria automatização.",
        "stats": [
            ("11", "Agentes de IA", "10 bots especializados e um chief of staff, coordenados por uma só pessoa."),
            ("6", "Sites de demonstração", "Negócios fictícios de exemplo, claramente identificados como demos."),
            ("3", "Templates n8n gratuitos", "Ficheiros workflow.json importáveis, com marcadores no lugar das credenciais."),
            (str(N_TOOLS), "Ferramentas com fontes", f"Ferramentas de automatização e de agentes de IA, preços das páginas oficiais ({PRUEF_PT})."),
        ],
        "shipped_title": "Publicado recentemente",
        "shipped": [
            ("20 nov.", "Três templates n8n gratuitos e a inscrição na newsletter."),
            ("21 nov.", "O Agent Team Guide no Gumroad e a edição n.º 1 da newsletter."),
            ("21 nov.", "Um trading journal gratuito com folha de risco."),
            ("21 nov.", "Perfis no dev.to e no Indie Hackers."),
        ],
        "rules_title": "Como trabalhamos consigo",
        "rules": [
            "Primeiro um orçamento por escrito; pagamento após a aceitação do site pelo cliente.",
            "Sites em português, inglês ou alemão, a partir de Lisboa.",
            "As ligações de afiliados, se existirem, são identificadas como #ad / Anzeige.",
            "Este site não usa cookies nem rastreio.",
        ],
        "prod_kicker": "Produtos",
        "prod_title": "Comece por aqui",
        "prod_text": "Um guia pago e dois recursos gratuitos. Tudo nasce daquilo que nós próprios utilizamos.",
        "products": [
            {
                "icon": "book", "pill": "Guia · EN", "featured": True,
                "title": "How I Built a Self-Improving AI Agent Team",
                "text": "Um relato prático: como uma pessoa trabalha com dez agentes de IA, o que cada um faz e como está organizado o dia a dia. Em inglês.",
                "price": "19 USD", "price_sub": "9 USD de early bird para os primeiros 50, código <code>EARLYBIRD</code>",
                "cta": "Ver o guia", "url": GUIDE_EARLY_URL,
            },
            {
                "icon": "sheet", "pill": "Gratuito", "featured": False,
                "title": "Trading journal + folha de risco",
                "text": "Registe cada operação fechada e verifique se cumpre as suas próprias regras. Calcula o tamanho da posição a partir do stop e do risco por operação. Para Excel e Google Sheets. Em inglês.",
                "price": "0 USD", "price_sub": "Download gratuito no Gumroad",
                "cta": "Ver o journal", "url": JOURNAL_URL,
            },
            {
                "icon": "flow", "pill": "Gratuito", "featured": False,
                "title": "Três templates n8n",
                "text": "Um resumo diário por RSS, um formulário que grava no Google Sheets e uma verificação de disponibilidade que tenta de novo ao fim de 60 segundos antes de avisar.",
                "price": "0 USD", "price_sub": "workflow.json, apenas marcadores no lugar das credenciais",
                "cta": "Abrir os templates", "url": "@templates",
            },
        ],
        "n8n_kicker": "Ferramentas que usamos",
        "n8n_title": "Porque recomendamos o n8n",
        "n8n_text": "E quando o Make continua a ser uma boa escolha. Um guia honesto e com fontes sobre automatização e fluxos de agentes. Fontes verificadas a 18 de novembro de 2026.",
        "cta1": "Ler a recomendação",
        "cta2": f"Ver {N_TOOLS} ferramentas",
        "cta_n8n": "Ver o n8n",
        "facts_title": "O que as páginas oficiais diziam a 18 de novembro de 2026",
        "facts": [
            ("Preços da nuvem", "O n8n Starter custa 20 €/mês, o Pro 50 €/mês e o Business 667 €/mês — todos com faturação anual, segundo a página oficial de preços. Os preços mensais não constavam como valor."),
            ("Alojamento próprio e localização dos dados", "A Community Edition para alojamento próprio é gratuita no GitHub. Nos planos alojados na nuvem, o n8n indica Frankfurt (UE) como local de armazenamento. 14 dias de teste, sem cartão de crédito, segundo a página de preços."),
            ("Quando o Make pode servir melhor", "No plano gratuito, o Make indica 1000 créditos por mês. Os preços dos planos pagos não eram legíveis de forma fiável e por isso não constam aqui. Se o mesmo fluxo sai mais barato no Make ou no n8n depende do fluxo concreto — isso não está provado de forma geral."),
        ],
        "dir_title": "Diretório de ferramentas",
        "dir_text": f"Um diretório com fontes de {N_TOOLS} ferramentas de automatização e de agentes de IA. Preços apenas de páginas oficiais públicas, de {PRUEF_PT}. Quando um valor não era legível, aparece como desconhecido. O n8n aparece em primeiro lugar de propósito.",
        "dir_cta": "Abrir o diretório",
        "rev": "Um olhar com fontes sobre as ferramentas de automatização que usamos, com preços retirados das páginas oficiais.",
        "news_title": "O build log",
        "news_text": "Uma newsletter curta e gratuita da Desire Agency sobre os sites, templates e ferramentas que estamos a construir em Lisboa.",
        "news_cta": "Receber o build log",
        "follow_text": "Ou acompanhe-nos:",
    }

    TEAM = {
        "kicker": "A equipa", "title": "Quem faz o quê",
        "text": "Um dono humano, um chief of staff e dez agentes especializados. Passe o cursor por um agente, ou toque nele, para ver a sua função.",
        "trade": "Pesquisa e mercados", "growth": "Crescimento e produtos", "lead_grp": "Coordenação", "human_grp": "Dono",
        "hint": "As linhas mostram quem reporta ao chief of staff.",
        "human": ("Desire", "Dono (pessoa)", "Define os objetivos e aprova tudo o que envolva dinheiro real, compras ou acordos."),
        "lead": ("Jojo", "Chief of staff", "Planeia o dia, distribui o trabalho, verifica os resultados e escreve os relatórios da manhã e da noite."),
        "trade_agents": [
            ("Chef", "Gestor de mesas", "Dirige as mesas internas de pesquisa de mercado e propõe alterações às regras."),
            ("Scout", "Batedor de candidatos", "Procura novos candidatos para as mesas de pesquisa."),
            ("News", "Vigia de notícias", "Acompanha as notícias que podem interessar às mesas."),
            ("Charts", "Leitor de gráficos", "Lê gráficos de preços e a estrutura do mercado."),
            ("Skeptiker", "O cético", "Contesta as ideias antes de avançarem e procura o ponto fraco."),
        ],
        "growth_agents": [
            ("Publisher", "Conteúdo e comunidade", "Prepara publicações e respostas para o X, o Reddit e a newsletter."),
            ("Produkte", "Produtos", "Cria e mantém os produtos e templates do Gumroad."),
            ("Analyst", "Analista social", "Analisa o desempenho das publicações e dados de nicho e sugere ideias. Não publica nada."),
            ("Radar", "Tendências", "Procura grandes tendências e ideias novas."),
            ("Toolbox", "Ferramentas", "Encontra e testa ferramentas novas e abandona as que não ajudam."),
        ],
    }

    FAQ = {
        "kicker": "FAQ", "title": "Perguntas frequentes",
        "items": [
            ("Como funciona o pagamento?", "Recebe primeiro um orçamento por escrito, por e-mail. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal."),
            ("Em que idiomas trabalham?", "Em português, inglês e alemão. O estúdio fica em Lisboa."),
            ("Posso ver exemplos?", "Sim. Os sites de demonstração são negócios fictícios e estão claramente identificados como demos. Este site é, ele próprio, um exemplo real da mesma abordagem."),
            ("Os templates n8n são mesmo gratuitos?", "Sim. Descarrega o workflow.json, importa-o para o seu próprio n8n e introduz as suas credenciais. Os ficheiros só contêm marcadores."),
            ("Este site rastreia-me?", "Não. Não há cookies, análises nem pedidos a terceiros. O botão de tema guarda a sua escolha apenas no seu próprio navegador."),
        ],
    }

    PROCESS = {"kicker": "Como trabalhamos", "title": "Do briefing ao lançamento",
               "text": "Passos claros, primeiro um orçamento por escrito e pagamento após a aceitação do site pelo cliente.",
               "steps": [
                   ("01", "Briefing", "Envia-nos textos, fotografias e o seu logótipo. Respondemos com um orçamento por escrito, por e-mail."),
                   ("02", "Criação", "Desenhamos um site rápido, pensado para o telemóvel, em português, inglês ou alemão."),
                   ("03", "Revisão", "Passa pelas rondas de revisão incluídas no pacote."),
                   ("04", "Lançamento", "O site entra no ar. Pagamento após a aceitação do site pelo cliente. Os acessos e ficheiros são entregues após a receção do pagamento. Sem sinal."),
               ]}

    STACK = {"kicker": "Construído com", "title": "Uma stack pequena e sólida",
             "text": "Ficheiros estáticos, sem rastreadores, sem servidor de compilação. São as ferramentas em que o sistema realmente funciona.",
             "items": ["build.py, mesas, relatórios", "Alojamento, HTTPS", "Fluxos de trabalho, templates", "Análise semanal", "Produtos", "Newsletter"]}

    ARTICLE = {
        "title": "Porque recomendamos o n8n — com honestidade e fontes",
        "description": "Porque recomendamos o n8n para a maioria dos casos com alojamento próprio e faturação por execuções de fluxos, e quando o Make pode ser o primeiro passo mais prático. Fontes verificadas a 18 de novembro de 2026.",
        "h1": "Porque recomendamos o n8n — com honestidade e fontes",
        "intro": (
            "Este texto é uma recomendação honesta e com fontes do n8n. De momento, não há ligações de afiliados ativas neste site; "
            "os botões de produto levam às páginas oficiais dos fornecedores. No futuro, esta página pode conter ligações de afiliados; "
            "essas serão identificadas como <strong>#ad / Anzeige</strong>. Trata-se de uma recomendação de ferramentas com fontes, não de aconselhamento financeiro."
        ),
        "context": "Fala-se aqui de ferramentas que ligam tarefas recorrentes entre aplicações ou que servem para construir fluxos de agentes.",
        "s1": "A recomendação numa frase",
        "p1": (
            "<strong>Para a maioria dos casos que contam neste projeto — poder alojar por conta própria, escolher onde ficam os dados "
            "e pagar por execuções completas de um fluxo em vez de cada passo — recomendamos o n8n.</strong> "
            "O Make continua a ser uma alternativa séria se quiser começar sem servidor próprio e preferir um modelo de créditos com plano gratuito. "
            "A afirmação geral de que «o n8n é sempre mais barato» não está comprovada."
        ),
        "s2": "Porquê o n8n",
        "why": [
            (
                "<strong>Modelo de preços:</strong> Na nuvem, o n8n cobra por execuções mensais de fluxos, independentemente da complexidade. "
                "Uma execução conta como uma só, mesmo que o fluxo tenha muitos passos. Segundo a página de preços (faturação anual): "
                "Starter 20 €/mês, Pro 50 €/mês, Business 667 €/mês, Enterprise sob consulta. Segundo o fornecedor, todos os planos incluem "
                "utilizadores, fluxos e integrações ilimitados. Segundo a documentação, existe faturação mensal, que é mais cara; "
                "os valores mensais não constavam como número na página pública de preços e por isso também não aparecem aqui."
            ),
            (
                "<strong>Alojamento próprio:</strong> A Community Edition para alojamento próprio é gratuita no GitHub. Também existem opções pagas "
                "Business/Enterprise com alojamento próprio. Quem gere o servidor decide onde ficam os dados."
            ),
            (
                "<strong>Localização dos dados na nuvem:</strong> Nos planos alojados na nuvem, o n8n indica Frankfurt (UE) como local de armazenamento."
            ),
            (
                "<strong>Teste:</strong> 14 dias, segundo o n8n, sem cartão de crédito na página de preços."
            ),
        ],
        "why_end": "Isto responde melhor à decisão típica deste projeto do que um modelo de créditos exclusivamente alojado na nuvem.",
        "s3": "Onde o Make pode, com honestidade, servir melhor",
        "make": (
            "O Make é uma plataforma visual alojada na nuvem e cobra em créditos por ação. A maioria das ações consome 1 crédito; algumas funcionalidades de IA consomem mais. "
            "Os créditos não utilizados caducam no fim do período. Quem fica sem créditos vê os cenários parar até haver créditos de novo."
        ),
        "make2": (
            "No plano gratuito, o Make indica 1000 créditos por mês. Os preços dos planos pagos não eram legíveis de forma fiável quando a página oficial de preços foi consultada; "
            "por isso não constam aqui."
        ),
        "make3": (
            "<strong>Se quiser começar depressa, sem servidor próprio,</strong> e precisar de uma quota gratuita de entrada, o Make pode ser o primeiro passo mais prático. "
            "Se o Make ou o n8n é mais barato para o mesmo fluxo depende do número de passos do fluxo e da frequência com que corre. "
            "Isso não se pode prever em euros de forma geral."
        ),
        "s4": "O que esta recomendação não é",
        "not_list": [
            "Não é prova de que uma ligação de afiliado ou uma subscrição compense para si.",
            "Não é «sempre n8n, nunca Make».",
            "Não é uma comparação da interface como juízo de gosto sem fonte.",
        ],
        "s5": "Programas de afiliados — condições oficiais, para enquadramento",
        "aff_intro": "Ambos os fornecedores têm um programa oficial de parceiros. Os valores abaixo são os publicados pelos fornecedores, não receitas nossas.",
        "th": ("Campo", "n8n", "Make"),
        "rows": [
            ("Comissão", "30 % da receita líquida da nuvem", "35 % dos pagamentos de subscrição"),
            (
                "Duração",
                "12 meses",
                "12 meses (uma pergunta frequente na mesma página indica 24 meses; a contradição mantém-se)",
            ),
            (
                "Pagamento",
                "PayPal, mensal, a partir de 100 €",
                "Wise, a partir de 3 utilizadores pagantes e 100 USD, 2–3 semanas após o pedido",
            ),
            (
                "Particularidades",
                "Só recomendações para a nuvem; base líquida, porque os clientes pagam com impostos incluídos",
                "Sem atribuição retroativa sem ligação; a marca «Make» em anúncios só com consentimento escrito",
            ),
        ],
        "aff_note": (
            "Se este texto vier a ter ligações de parceiros, é aqui que ficam, sempre identificadas como <strong>#ad / Anzeige</strong>."
        ),
        "see_n8n": "Ver o n8n",
        "see_make": "Ver o Make",
        "passive": (
            "O Make anuncia a página do seu programa com «passive income». É uma fórmula publicitária, não prova de que o dinheiro chega sem trabalho contínuo. "
            "Descrevemos as condições oficiais; não as tratamos como previsão de ganhos pessoais."
        ),
        "s6": "Um começo prático (aqui não é criada nenhuma conta por si)",
        "steps": [
            "Escreva o seu próprio fluxo por passos (o que o desencadeia, com que frequência, que aplicações, se os dados devem ficar na UE).",
            "Pense no mesmo fluxo uma vez como execução no n8n e outra como cadeia de créditos no Make.",
            "Consulte as páginas oficiais de preços atuais; os valores deste texto aplicam-se a 18 de novembro de 2026 e podem mudar.",
            "Só depois crie uma conta — é uma decisão sua, não faz parte deste texto. Se seguir a nossa recomendação, comece pelo n8n (nuvem ou Community Edition).",
        ],
        "s7": "Fontes",
        "sources_note": "A tabela completa e os pontos em aberto estão documentados no pacote interno de fontes (tabela dos programas e ficheiro de fontes, 18 de novembro de 2026).",
    }

    DIR = {
        "title": "Ferramentas de automatização e de agentes de IA — diretório com fontes",
        "description": f"Diretório com fontes de {N_TOOLS} ferramentas de automatização e de agentes de IA. Preços de páginas oficiais públicas, de {PRUEF_PT}.",
        "h1": "Diretório de ferramentas de automatização e de agentes de IA",
        "lede": (
            f"Fontes verificadas a {PRUEF_PT}. {N_TOOLS} entradas, o n8n em primeiro lugar. "
            "De momento, não há ligações de afiliados ativas. No futuro, esta página pode conter ligações de afiliados; "
            "essas serão identificadas como #ad / Anzeige. "
            "Quando um valor não era legível de forma fiável, aparece como desconhecido."
        ),
        "search": "Pesquisar ferramentas",
        "all": "Todas",
        "automation": "Automatização",
        "ai": "Agentes de IA",
        "recommended": "Recomendado",
        "price": "Preço (página oficial)",
        "aff": "Afiliados",
        "yes": "Sim",
        "no": "Não comprovado",
        "official": "Site oficial",
        "pricing": "Preços",
        "programme": "Página do programa",
        "see": "Ver o {name}",
        "empty": "Nenhuma ferramenta corresponde a este filtro.",
        "note": "Os preços podem mudar. Consulte a página oficial antes de comprar.",
        "machine": "Existe uma cópia legível por máquina deste diretório em /tools.json. Um mapa curto do site para modelos de linguagem está em /llms.txt.",
    }

    LEGAL = {
        "title": "Aviso legal / Impressum — Desire Agency",
        "description": "Aviso legal e dados de contacto da Desire Agency.",
        "h1": "Aviso legal / Impressum",
        "lead": "Informações sobre o responsável por este site.",
        "fields": [
            ("Responsável / pessoa responsável", "Saveliy Soroka"),
            ("Morada", "Av. Dom João II 36, 1998-017 Lisboa, Portugal"),
            ("E-mail / contacto", "desire.studio.agency@gmail.com"),
            ("NIF-IVA, se aplicável", "Não indicado"),
        ],
        "status": (
            "Os botões de produto na recomendação do n8n levam ao site oficial do n8n "
            "(não há ligações de afiliados ativas). "
            f"Data das fontes dos preços: {PRUEF_PT}."
        ),
        "ad": (
            "Algumas ligações neste site podem ser ligações de afiliados. Serão identificadas como #ad / Anzeige. "
            "De momento, não há ligações de afiliados ativas."
        ),
        "privacy": (
            "Privacidade: este é um site estático. Não utilizamos cookies, pixéis de rastreio nem serviços de análise, "
            "e não recolhemos dados pessoais através deste site, exceto através do formulário de contacto facultativo descrito abaixo. A pesquisa no diretório corre apenas no seu navegador. "
            "As ligações para sites de fornecedores levam diretamente a esses fornecedores. "
            "Exceção: se utilizar o formulário de contacto nas páginas de Sites, o seu nome, e-mail e mensagem são entregues na nossa caixa de correio através do FormSubmit (formsubmit.co). "
            "Utilizamos esses dados apenas para responder ao seu pedido."
        ),
    }

    TEMPLATES_PAGE = {
        "title": "Templates n8n gratuitos — Desire Agency",
        "description": "Três templates de fluxos de trabalho n8n gratuitos: um e-mail de resumo diário por RSS, um formulário que grava no Google Sheets e um alerta de disponibilidade de um site. As credenciais nos ficheiros são apenas marcadores.",
    }

    TEMPLATES = {
        "rss-daily-digest-email": {
            "title": "RSS para e-mail de resumo diário",
            "summary": "Uma vez por dia (por defeito às 07:00 no fuso horário da instância n8n, aqui definido para Europe/Lisbon), o fluxo lê um feed RSS, constrói uma lista HTML com até 20 itens e envia o resumo por e-mail.",
            "steps": [
                "No n8n: … → Import from File (ou Add workflow → Import) e escolha o workflow.json.",
                "Abra Read RSS feed e substitua https://example.com/feed.xml pelo endereço do seu feed. Use o mesmo endereço no nó Code, se quiser que apareça no e-mail (feedUrl).",
                "No n8n, crie uma credencial SMTP (do seu fornecedor de e-mail). Abra Send digest email, remova a credencial de exemplo e associe a sua.",
                "Defina From e To. Se precisar, altere o horário em Every day at 07:00 (a hora segue o fuso horário do fluxo, em Settings).",
                "Clique em Test workflow, confirme o e-mail e só depois Activate. Mantenha-o inativo até o teste funcionar.",
            ],
            "notes": [
                "O nó Code escapa títulos e ligações antes de construir o HTML.",
                "Mesmo com o feed vazio, é enviado um e-mail curto com «sem itens», para que uma falha silenciosa seja mais fácil de notar.",
                "Os nós n8n necessários já vêm incluídos: Schedule Trigger, RSS Read, Code, Send Email.",
            ],
            "credentials": "conta SMTP (marcador)",
        },
        "form-to-google-sheet-notification": {
            "title": "Formulário para Google Sheets e notificação",
            "summary": "Um formulário n8n recolhe Name, Email e Message. Cada submissão é acrescentada a uma folha do Google Sheets e, a seguir, é enviado um e-mail de notificação.",
            "steps": [
                "No Google Sheets, crie uma folha de cálculo com um separador chamado Submissions.",
                "Na linha 1, escreva exatamente estes cabeçalhos: submitted_at, name, email, message.",
                "Copie o ID da folha de cálculo do endereço (https://docs.google.com/spreadsheets/d/<ID>/edit).",
                "No n8n: … → Import from File e escolha o workflow.json.",
                "Abra Append to Google Sheet, substitua PLACEHOLDER_SPREADSHEET_ID pelo seu ID e associe uma credencial Google Sheets OAuth2 criada no n8n (a conta Google tem de ter acesso à folha de cálculo).",
                "Crie uma credencial SMTP, associe-a a Send notification email e defina From e To.",
                "Abra Contact form, guarde o fluxo e copie o endereço do formulário que o n8n mostra. Envie uma entrada de teste. Verifique a folha e a caixa de correio e depois Activate.",
            ],
            "notes": [
                "Os nomes dos campos do formulário (Name, Email, Message) têm de coincidir com as expressões nos nós do Sheets e do e-mail. Se os alterar no formulário, altere-os também nesses nós.",
                "O slug do caminho do formulário é contact-form (nas opções do Form Trigger). Altere-o se já usar esse caminho.",
                "Os nós n8n necessários já vêm incluídos: Form Trigger, Google Sheets, Send Email.",
            ],
            "credentials": "conta Google Sheets (marcador) e conta SMTP (marcador)",
        },
        "website-uptime-check-alert": {
            "title": "Verificação de disponibilidade de um site com alerta",
            "summary": "De 5 em 5 minutos, o fluxo pede um endereço. Se o estado HTTP não for 200, ou se não houver resposta (tempo esgotado ou erro de rede), espera 60 segundos e volta a pedir o endereço. Só é enviado um e-mail de alerta se a segunda verificação também falhar. Um 200 em qualquer das verificações não envia e-mail.",
            "steps": [
                "No n8n: … → Import from File e escolha o workflow.json.",
                "Abra Request website e Retry request website e substitua https://example.com/ pelo endereço a verificar, nos dois nós. Substitua também esse endereço no assunto e no corpo de Send down alert.",
                "Crie uma credencial SMTP no n8n, associe-a a Send down alert (remova a de exemplo) e defina From e To.",
                "A espera por defeito antes de repetir é de 60 segundos. Para a alterar, abra o nó Wait 60 seconds e edite Amount e Unit.",
                "Se quiser, altere o intervalo em Every 5 minutes, o tempo limite de 10 segundos ou as condições If, caso queira aceitar outros códigos 2xx.",
                "Faça um teste com um endereço que controle (ou aponte temporariamente para um caminho que devolva 404) para ver a espera e o alerta; depois aponte para o endereço real e Activate.",
            ],
            "notes": [
                "Depois da primeira verificação falhada, o fluxo espera 60 segundos e volta a pedir o endereço. O alerta só é enviado se essa segunda verificação também falhar (estado diferente de 200, ou sem estado).",
                "Os nós HTTP usam «full response», «never error» e onError: continueRegularOutput, para que um 4xx/5xx ou um pedido falhado possa ser avaliado em vez de interromper o fluxo.",
                "É uma verificação local simples, não um serviço de monitorização alojado. Não corre enquanto o n8n estiver parado e não mede percentagens de disponibilidade.",
                "Os nós n8n necessários já vêm incluídos: Schedule Trigger, HTTP Request, If, Wait, Send Email.",
            ],
            "credentials": "conta SMTP (marcador)",
        },
    }

    return dict(HOME=HOME, TEAM=TEAM, FAQ=FAQ, PROCESS=PROCESS, STACK=STACK, ARTICLE=ARTICLE,
                DIR=DIR, LEGAL=LEGAL, TEMPLATES_PAGE=TEMPLATES_PAGE, TEMPLATES=TEMPLATES)
