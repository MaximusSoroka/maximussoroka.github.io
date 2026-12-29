(function () {
  'use strict';
  var TO = 'desire.studio.agency@gmail.com';
  var ENDPOINT = 'https://desire-contact.desire-studio-agency.workers.dev/';
  var lang = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var texts = {
    en: {
      sending: 'Sending your enquiry…',
      success: 'Thank you – your enquiry was sent. We will reply by email.',
      errorTitle: 'We could not confirm that your enquiry was sent.',
      errorText: 'Your entries are still here. Please send them directly by email with the prefilled message below, or try again.',
      mail: 'Send by email',
      copy: 'Copy message',
      copied: 'Message copied.',
      copyFail: 'Select and copy the message below.',
      limited: 'Too many attempts in a short time. Please send your enquiry by email or wait a minute and try again.',
      labels: { name: 'Name', email: 'Email', negocio: 'Business', pacote: 'Package', message: 'Message', simulacao: 'Calculator', landing_page: 'Page' }
    },
    de: {
      sending: 'Deine Anfrage wird gesendet…',
      success: 'Vielen Dank – deine Anfrage wurde gesendet. Wir antworten per E-Mail.',
      errorTitle: 'Wir konnten den Versand deiner Anfrage nicht bestätigen.',
      errorText: 'Deine Angaben sind noch hier. Sende sie bitte direkt per E-Mail mit der vorausgefüllten Nachricht oder versuche es erneut.',
      mail: 'Per E-Mail senden',
      copy: 'Nachricht kopieren',
      copied: 'Nachricht kopiert.',
      copyFail: 'Markiere und kopiere die Nachricht unten.',
      limited: 'Zu viele Versuche in kurzer Zeit. Sende deine Anfrage bitte per E-Mail oder versuche es in einer Minute erneut.',
      labels: { name: 'Name', email: 'E-Mail', negocio: 'Unternehmen', pacote: 'Paket', message: 'Nachricht', simulacao: 'Rechner', landing_page: 'Seite' }
    },
    pt: {
      sending: 'A enviar o seu pedido…',
      success: 'Obrigado – o seu pedido foi enviado. Responderemos por e-mail.',
      errorTitle: 'Não foi possível confirmar o envio do seu pedido.',
      errorText: 'Os seus dados continuam aqui. Envie-os diretamente por e-mail com a mensagem preenchida abaixo ou tente novamente.',
      mail: 'Enviar por e-mail',
      copy: 'Copiar mensagem',
      copied: 'Mensagem copiada.',
      copyFail: 'Selecione e copie a mensagem abaixo.',
      limited: 'Demasiadas tentativas em pouco tempo. Envie o seu pedido por e-mail ou tente novamente dentro de um minuto.',
      labels: { name: 'Nome', email: 'E-mail', negocio: 'Negócio', pacote: 'Pacote', message: 'Mensagem', simulacao: 'Calculadora', landing_page: 'Página' }
    }
  };
  var T = texts[lang] || texts.en;

  function enc(s) {
    return encodeURIComponent(String(s).replace(/[\uD800-\uDFFF]/g, function (c, i, str) {
      // Preserve valid surrogate pairs; replace only isolated surrogates.
      var code = c.charCodeAt(0);
      if (code >= 0xD800 && code <= 0xDBFF) {
        var n = str.charCodeAt(i + 1);
        if (n >= 0xDC00 && n <= 0xDFFF) return c;
      } else {
        var p = str.charCodeAt(i - 1);
        if (p >= 0xD800 && p <= 0xDBFF) return c;
      }
      return '\uFFFD';
    }));
  }

  function collect(form) {
    var params = new URLSearchParams();
    new FormData(form).forEach(function (v, k) {
      if (typeof v === 'string') params.append(k, v);
    });
    if (!params.get('landing_page')) params.set('landing_page', location.origin + location.pathname);
    params.delete('_captcha');
    params.delete('_template');
    params.set('_ajax', '1');
    return params;
  }

  function message(params) {
    return Object.keys(T.labels).filter(function (k) { return params.get(k); }).map(function (k) {
      return T.labels[k] + ': ' + params.get(k);
    }).join('\n');
  }

  function el(tag, css, text) {
    var e = document.createElement(tag);
    if (css) e.style.cssText = css;
    if (text) e.textContent = text;
    return e;
  }

  function init(form) {
    if (form.getAttribute('data-contact-ready')) return;
    form.setAttribute('data-contact-ready', '1');
    var button = form.querySelector('button[type="submit"]');
    var status = el('div', 'margin:1rem 0 0;');
    status.className = 'contact-form-status';
    status.hidden = true;
    status.setAttribute('tabindex', '-1');
    form.appendChild(status);
    var busy = false;
    var mode = '';

    function renderError(kind) {
      var params = collect(form);
      var body = message(params);
      var subject = params.get('_subject') || 'Website enquiry';
      status.textContent = '';
      status.hidden = false;
      status.setAttribute('role', 'alert');
      status.style.cssText = 'margin:1rem 0 0;padding:1rem;border:2px solid #b45309;border-radius:10px;background:#fff7ed;color:#431407;text-align:left;line-height:1.5;overflow-wrap:anywhere;';
      status.appendChild(el('p', 'margin:0 0 .5rem;font-weight:700;color:#431407;', T.errorTitle));
      status.appendChild(el('p', 'margin:0 0 .8rem;color:#431407;', kind === 'limited' ? T.limited : T.errorText));
      var a = el('a', 'display:inline-block;padding:.7rem 1rem;border-radius:8px;background:#431407;color:#fff;font-weight:700;text-decoration:underline;margin:0 .5rem .5rem 0;', T.mail);
      a.className = 'contact-fallback-mail';
      a.href = 'mailto:' + TO + '?subject=' + enc(subject) + '&body=' + enc(body.replace(/\r?\n/g, '\r\n'));
      status.appendChild(a);

      var copy = el('button', 'display:inline-block;width:auto;padding:.7rem 1rem;border-radius:8px;border:1px solid #431407;background:#fff;color:#431407;font:inherit;cursor:pointer;margin:0 0 .5rem;', T.copy);
      copy.type = 'button';
      status.appendChild(copy);
      var details = el('details', 'margin-top:.3rem;color:#431407;');
      details.appendChild(el('summary', 'cursor:pointer;color:#431407;', TO));
      var area = el('textarea', 'display:block;width:100%;box-sizing:border-box;margin-top:.5rem;padding:.5rem;background:#fff;color:#431407;');
      area.rows = 6;
      area.readOnly = true;
      area.value = body;
      area.setAttribute('aria-label', T.copy);
      details.appendChild(area);
      status.appendChild(details);
      var copied = el('p', 'margin:.4rem 0 0;color:#431407;');
      copied.setAttribute('aria-live', 'polite');
      status.appendChild(copied);
      copy.addEventListener('click', function () {
        function manual() {
          details.open = true;
          area.focus();
          area.select();
          copied.textContent = T.copyFail;
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(body).then(function () { copied.textContent = T.copied; }, manual);
        } else manual();
      });
    }

    var lastError = '';
    form.addEventListener('input', function (e) {
      if (mode === 'error' && !status.contains(e.target)) renderError(lastError);
    });
    form.addEventListener('change', function (e) {
      if (mode === 'error' && !status.contains(e.target)) renderError(lastError);
    });

    function reveal() {
      try { status.focus({ preventScroll: true }); } catch (e) { status.focus(); }
      status.scrollIntoView({ block: 'nearest', behavior: 'auto' });
    }

    form.addEventListener('submit', function (event) {
      if (!window.fetch || !window.URLSearchParams || !window.FormData) return;
      event.preventDefault();
      if (busy) return;
      busy = true;
      var params = collect(form);
      var honey = params.get('_honey');
      var controller = window.AbortController ? new AbortController() : null;
      var timer;
      if (button) button.disabled = true;
      form.setAttribute('aria-busy', 'true');
      mode = 'sending';
      status.hidden = false;
      status.setAttribute('role', 'status');
      status.style.cssText = 'margin:1rem 0 0;';
      status.textContent = T.sending;

      function finish() {
        clearTimeout(timer);
        busy = false;
        if (button) button.disabled = false;
        form.removeAttribute('aria-busy');
      }

      var timeout = new Promise(function (_, reject) {
        timer = setTimeout(function () {
          if (controller) controller.abort();
          reject(new Error('timeout'));
        }, 12000);
      });

      var request = fetch(ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8' },
        body: params.toString(),
        credentials: 'omit',
        signal: controller ? controller.signal : undefined
      }).then(function (res) {
        return res.json().catch(function () { return {}; }).then(function (data) {
          if (!res.ok || !data || data.ok !== true) {
            var err = new Error('failed');
            err.status = res.status;
            throw err;
          }
          return data;
        });
      });

      Promise.race([request, timeout]).then(function () {
        finish();
        mode = 'success';
        status.setAttribute('role', 'status');
        status.style.cssText = 'margin:1rem 0 0;padding:1rem;border:2px solid #15803d;border-radius:10px;background:#f0fdf4;color:#14532d;font-weight:600;text-align:left;';
        status.textContent = T.success;
        if (!honey) form.reset();
        reveal();
      }, function (err) {
        finish();
        mode = 'error';
        lastError = err && err.status === 429 ? 'limited' : '';
        renderError(lastError);
        reveal();
      });
    });

    window.addEventListener('pageshow', function () {
      if (!busy && button) button.disabled = false;
    });
  }

  function start() {
    document.querySelectorAll('form[action="' + ENDPOINT + '"]').forEach(init);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
