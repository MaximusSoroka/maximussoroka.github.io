#!/usr/bin/env python3
"""Connect all public contact forms to the Cloudflare contact worker. Idempotent."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ENDPOINT = "https://desire-contact.desire-studio-agency.workers.dev/"
OLD = "https://formsubmit.co/desire.studio.agency@gmail.com"
SCRIPT = '<script src="/js/contact-form.js?v=20261229" defer></script>'

REPLACEMENTS = [
 ("The form is delivered to our inbox by the service FormSubmit.", "The form is delivered to our inbox by Cloudflare, which processes the submission to send the email."),
 ("Das Formular wird über den Dienst FormSubmit an unser Postfach zugestellt.", "Das Formular wird über Cloudflare an unser Postfach zugestellt, das die Angaben zum Versand der E-Mail verarbeitet."),
 ("O formulário é entregue na nossa caixa de correio através do serviço FormSubmit.", "O formulário é entregue na nossa caixa de correio através da Cloudflare, que trata os dados para enviar o e-mail."),
 ("delivered to our inbox by FormSubmit (formsubmit.co).", "delivered to our inbox by Cloudflare."),
 ("über FormSubmit (formsubmit.co) an unser Postfach zugestellt.", "über Cloudflare an unser Postfach zugestellt."),
 ("através do FormSubmit (formsubmit.co).", "através da Cloudflare."),
 ("FormSubmit delivers this form to our inbox and will ask you to complete a short spam check.", "Cloudflare delivers this form to our inbox."),
 ("delivered via FormSubmit", "delivered via Cloudflare"),
 ("The form is delivered to our inbox by the service FormSubmit (formsubmit.co), which processes the submission to deliver it.", "The form is delivered to our inbox by Cloudflare, which processes the submission to deliver it and uses the visitor's IP address to limit abuse. The contact form service does not store your submission."),
 ("GitHub (hosting), FormSubmit (form delivery), our email provider, and Cloudflare (chatbot demo only).", "GitHub (hosting), our email provider, and Cloudflare (form delivery and chatbot demo)."),
 ("O formulário é entregue na nossa caixa de correio pelo serviço FormSubmit (formsubmit.co), que trata o envio para o entregar.", "O formulário é entregue na nossa caixa de correio pela Cloudflare, que trata o envio para o entregar e utiliza o endereço IP do visitante para limitar abusos. O serviço do formulário de contacto não guarda o seu pedido."),
 ("GitHub (alojamento), o FormSubmit (entrega do formulário), o nosso fornecedor de e-mail e a Cloudflare (apenas na demo do chatbot).", "GitHub (alojamento), o nosso fornecedor de e-mail e a Cloudflare (entrega do formulário e demo do chatbot)."),
]

def transform(t, html_page=False):
    if html_page:
        def form_sub(m):
            f = m.group(0)
            opening = f[:f.index(">") + 1]
            if OLD not in opening and ENDPOINT not in opening:
                return f
            # Point generated forms at the worker.
            opening2 = opening.replace(OLD, ENDPOINT)
            f = opening2 + f[len(opening):]
            f = re.sub(r'<input\b[^>]*\bname=["\']_(?:captcha|template)["\'][^>]*>\s*', '', f)
            return f
        t = re.sub(r'<form\b[^>]*>.*?</form>', form_sub, t, flags=re.S | re.I)
        if re.search(r'<form\b[^>]*\baction=["\']' + re.escape(ENDPOINT) + r'["\']', t):
            if '/js/contact-form.js' not in t:
                if '</body>' not in t:
                    raise ValueError("Missing closing body")
                t = t.replace('</body>', SCRIPT + '\n</body>', 1)
    for a, b in REPLACEMENTS:
        t = t.replace(a, b)
    return t

def apply():
    changed = []
    sources = ["build.py", "calculator.py", "i18n_pt.py", "landing_en.py", "llms.txt"]
    paths = [ROOT / p for p in sources if (ROOT / p).exists()]
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT)
        if any(part.startswith(".") or part in ("node_modules", "preview", "demos", "demo") for part in rel.parts):
            continue
        paths.append(p)
    for p in paths:
        t = p.read_text(encoding="utf-8")
        if "formsubmit" not in t.lower() and ENDPOINT not in t:
            continue
        n = transform(t, p.suffix == ".html")
        if p.name == "build.py":
            n = n.replace('FORM_ACTION = "https://formsubmit.co/" + "desire.studio.agency@gmail.com"', f'FORM_ACTION = "{ENDPOINT}"')
        if p.name == "landing_en.py":
            n = n.replace('action="https://formsubmit.co/{EMAIL}"', f'action="{ENDPOINT}"')
        if n != t:
            p.write_text(n, encoding="utf-8")
            changed.append(str(p.relative_to(ROOT)))
    return changed

if __name__ == "__main__":
    for name in apply():
        print(name)
