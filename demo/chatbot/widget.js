/* Desire Agency – FAQ-Demo-Widget.
   Ohne data-ai-endpoint: rein clientseitig, keine externen Requests.
   Mit data-ai-endpoint="…/chat" (Cloudflare Worker, Workers AI): die Frage und bis zu 5 vorherige
   Nachrichten gehen per POST an diesen Endpunkt; bei Fehler/Timeout/leerer Antwort lokale FAQ.
   Kein Tracking, keine Cookies, kein localStorage/sessionStorage.
   Nutzertext und KI-Antwort werden nur per textContent ausgegeben (nie innerHTML).
   Trefferlogik: Übernahme der Stichwortsuche aus ../bot.py (faq_fallback), erweitert um
   FAQ-Stichwörter je Sprache, Akzent-Normalisierung und Wortgrenzen für Phrasen. */
(function (global) {
  "use strict";

  // ---------------------------------------------------------------- Suche
  var STOP = new Set(("a o os as um uma de do da dos das em no na nos nas e ou que qual quais como para por " +
    "com se eu meu minha tem ha é the a an of to is are what how do does can i my you your in on for and " +
    "or der die das ein eine und oder wie was welche ist sind ich mein meine für mit " +
    "vos vosso vossa vocês você me te there any please por favor ola olá hello hi hey have has got some get " +
    "would could will we us our they it this that at be am so").split(/\s+/));

  // Synonyme -> Stamm (aus bot.py, akzentfrei), plus wenige Ergänzungen für die Demo
  var STEM_MAP = {
    custa: "prec", custo: "prec", custam: "prec", preis: "prec", price: "prec", prec: "prec",
    cost: "prec", costs: "prec", much: "prec",
    hours: "hora", hour: "hora", offnu: "hora", hora: "hora", open: "hora",
    locat: "mora", onde: "mora", where: "mora", addre: "mora", adres: "mora", mora: "mora",
    deliv: "entr", entr: "entr",
    payme: "paga", pagar: "paga", paga: "paga",
    order: "enco", enco: "enco"
  };

  function normalize(s) {
    return String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }

  function tokens(s) {
    var m = normalize(s).match(/[a-z0-9]+/g) || [];
    return m.filter(function (w) { return w.length > 2 && !STOP.has(w); });
  }

  function stem(w) {
    // Plural-s entfernen, dann auf 5 Zeichen kürzen (hours->hour->hora, prices->price->prec)
    if (w.length > 3 && /s$/.test(w) && !/ss$/.test(w)) w = w.slice(0, -1);
    w = w.slice(0, 5);
    return STEM_MAP[w] || w;
  }

  // Mehrdeutige Einzelwörter zählen nur als Phrase ("opening hours", nicht "job opening")
  // dazu generische Verben wie "aceitam/accept": allein kein Thema
  var PHRASE_ONLY = new Set(["openi", "aceit", "accep"]);

  function stemSet(list) {
    var out = new Set();
    list.forEach(function (t) { var s = stem(t); if (!PHRASE_ONLY.has(s)) out.add(s); });
    return out;
  }

  function phraseHit(normQuestion, phrase) {
    var p = normalize(phrase).trim();
    if (!p) return false;
    var esc = p.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    return new RegExp("(^|[^a-z0-9])" + esc + "([^a-z0-9]|$)").test(normQuestion);
  }

  function buildIndex(faq) {
    var docs = faq.items.map(function (it) {
      var kw = [].concat(it.keywords.pt || [], it.keywords.en || []);
      var head = stemSet(tokens([it.q.pt, it.q.en].concat(kw).join(" ")));
      // Antworttext nur als schwaches Signal (Gewicht 0.5), sonst ziehen beiläufige Wörter
      // wie "mesa/table" oder "bakery" themenfremde Fragen in einen Eintrag.
      var body = stemSet(tokens([it.a.pt, it.a.en].join(" ")));
      var phrases = kw.filter(function (k) { return /\s|-/.test(k.trim()); });
      return { item: it, head: head, body: body, phrases: phrases };
    });
    var df = {};
    docs.forEach(function (d) {
      var all = new Set([].concat(Array.from(d.head), Array.from(d.body)));
      all.forEach(function (w) { df[w] = (df[w] || 0) + 1; });
    });
    return { docs: docs, df: df, n: Math.max(docs.length, 1) };
  }

  var MIN_SCORE = 2.0; // Treffer nur über den Antworttext (Gewicht 0.5) reichen nicht

  /* Gibt {id, score} des besten FAQ-Eintrags zurück oder null (Fallback). */
  function match(question, index) {
    var q = stemSet(tokens(question));
    var nq = normalize(question);
    var best = null, bestScore = 0;
    index.docs.forEach(function (d) {
      var s = 0;
      q.forEach(function (w) {
        if (d.head.has(w) || d.body.has(w)) {
          s += Math.log(1 + index.n / index.df[w]) * (d.head.has(w) ? 3 : 0.5);
        }
      });
      d.phrases.forEach(function (p) { if (phraseHit(nq, p)) s += 3; });
      if (s > bestScore + 1e-9) { best = d; bestScore = s; }
    });
    if (!best || bestScore < MIN_SCORE) return null;
    return { id: best.item.id, score: Math.round(bestScore * 100) / 100, item: best.item };
  }

  function pickLang(navLang) {
    return /^pt\b|^pt-/i.test(String(navLang || "")) ? "pt" : "en";
  }

  var api = { buildIndex: buildIndex, match: match, pickLang: pickLang, normalize: normalize, tokens: tokens };

  // ---------------------------------------------------------------- UI
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  var AI_TIMEOUT_MS = 10000;

  /* Letzte <= 6 Nachrichten (Nutzer + Assistent) fuer den KI-Endpunkt, je <= 300 Zeichen. */
  function aiMessages(history, lang) {
    var out = [];
    history.forEach(function (m) {
      if (m.greeting || m.pending) return; // Begruessung / Ladeplatzhalter nicht mitschicken
      var txt = typeof m.text === "string" ? m.text : (m.text[lang] || m.text.en);
      txt = String(txt || "").slice(0, 300);
      if (txt) out.push({ role: m.role === "user" ? "user" : "assistant", content: txt });
    });
    return out.slice(-6);
  }

  /* POST an den Worker. Loest immer auf: {reply, source} oder null (= lokale FAQ nutzen). */
  function askAi(endpoint, lang, messages) {
    var ctrl = typeof AbortController !== "undefined" ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, AI_TIMEOUT_MS);
    var opts = {
      method: "POST",
      credentials: "omit",
      cache: "no-store",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lang: lang, messages: messages })
    };
    if (ctrl) opts.signal = ctrl.signal;
    return fetch(endpoint, opts)
      .then(function (r) {
        // Body auch bei Nicht-200 lesen: ein Limit-Hinweis darf trotzdem angezeigt werden.
        return r.json().then(function (d) {
          if (!d || typeof d !== "object") return null;
          var notice = "";
          if (d.limit && typeof d.limit === "object" && d.limit.reached === true &&
              typeof d.limit.notice === "string" && d.limit.notice.trim()) {
            notice = d.limit.notice;
          }
          var ok = r.status === 200 && typeof d.reply === "string" && d.reply.trim();
          if (!ok && !notice) return null;
          return { reply: ok ? d.reply : null, source: typeof d.source === "string" ? d.source : "", notice: notice };
        }, function () { return null; });
      }, function () { return null; })
      .then(function (res) { clearTimeout(timer); return res; },
            function () { clearTimeout(timer); return null; });
  }

  function initWidget(root, faq, endpoint) {
    var index = buildIndex(faq);
    endpoint = String(endpoint || "").trim();
    var lang = pickLang(navigator.language || (navigator.languages && navigator.languages[0]));
    var history = []; // {role:'user'|'bot', text:{pt,en}|string}

    // Grundgerüst per DOM-API
    var chat = el("section", "faqw");
    chat.setAttribute("aria-labelledby", "faqw-title");

    var head = el("header", "faqw-head");
    var titleWrap = el("div", "faqw-titles");
    var avatar = el("span", "faqw-avatar", "🥐");
    avatar.setAttribute("aria-hidden", "true");
    var h2 = el("h2", "faqw-title"); h2.id = "faqw-title";
    var sub = el("p", "faqw-sub");
    titleWrap.appendChild(h2); titleWrap.appendChild(sub);

    var langBox = el("div", "faqw-lang");
    langBox.setAttribute("role", "group");
    var btnPt = el("button", "faqw-lang-btn", "PT"); btnPt.type = "button"; btnPt.lang = "pt";
    var btnEn = el("button", "faqw-lang-btn", "EN"); btnEn.type = "button"; btnEn.lang = "en";
    btnPt.setAttribute("aria-label", "Português"); btnEn.setAttribute("aria-label", "English");
    langBox.appendChild(btnPt); langBox.appendChild(btnEn);
    head.appendChild(avatar); head.appendChild(titleWrap); head.appendChild(langBox);

    var log = el("div", "faqw-log");
    log.setAttribute("role", "log");
    log.setAttribute("aria-live", "polite");
    log.setAttribute("aria-relevant", "additions");
    log.tabIndex = 0;

    var chipsWrap = el("div", "faqw-chips");
    var chipsLabel = el("p", "faqw-chips-label"); chipsLabel.id = "faqw-chips-label";
    chipsWrap.setAttribute("role", "group");
    chipsWrap.setAttribute("aria-labelledby", "faqw-chips-label");
    var chips = el("div", "faqw-chips-row");
    chipsWrap.appendChild(chipsLabel); chipsWrap.appendChild(chips);

    var form = el("form", "faqw-form");
    form.setAttribute("autocomplete", "off");
    var label = el("label", "faqw-sr", ""); label.htmlFor = "faqw-input";
    var input = el("input", "faqw-input");
    input.id = "faqw-input"; input.type = "text"; input.maxLength = 300;
    input.setAttribute("enterkeyhint", "send");
    var send = el("button", "faqw-send"); send.type = "submit";
    form.appendChild(label); form.appendChild(input); form.appendChild(send);

    chat.appendChild(head); chat.appendChild(log); chat.appendChild(chipsWrap); chat.appendChild(form);
    root.replaceChildren(chat);

    function t(key) { return faq.ui[lang][key]; }

    function localized(entry) {
      if (typeof entry === "string") return entry;
      return entry[lang] || entry.en;
    }

    function renderLog() {
      log.replaceChildren();
      history.forEach(function (m) {
        var row = el("div", "faqw-msg faqw-msg-" + m.role + (m.fallback ? " faqw-msg-fallback" : ""));
        var who = el("span", "faqw-sr", (m.role === "user" ? t("you") : t("bot")) + ": ");
        var bubble = el("p", "faqw-bubble");
        bubble.textContent = localized(m.text); // nur textContent
        row.appendChild(who); row.appendChild(bubble);
        if (m.role === "bot" && !m.pending && typeof m.notice === "string" && m.notice.trim()) {
          var note = el("p", "faqw-limit-note");
          note.textContent = m.notice; // nur textContent
          row.appendChild(note);
        }
        log.appendChild(row);
      });
      log.scrollTop = log.scrollHeight;
    }

    function renderChrome() {
      document.documentElement.lang = lang === "pt" ? "pt-PT" : "en-GB";
      h2.textContent = t("chat_title");
      sub.textContent = t("chat_sub");
      label.textContent = t("input_label");
      input.placeholder = t("placeholder");
      send.textContent = t("send");
      send.setAttribute("aria-label", t("send"));
      chipsLabel.textContent = t("chips_label");
      log.setAttribute("aria-label", t("log_label"));
      langBox.setAttribute("aria-label", t("lang_label"));
      btnPt.setAttribute("aria-pressed", String(lang === "pt"));
      btnEn.setAttribute("aria-pressed", String(lang === "en"));

      // Hinweise außerhalb des Widgets (Seite)
      document.querySelectorAll("[data-faqw-text]").forEach(function (n) {
        var k = n.getAttribute("data-faqw-text");
        if (faq.ui[lang][k] != null) n.textContent = faq.ui[lang][k];
      });

      chips.replaceChildren();
      (faq.chips || []).slice(0, 4).forEach(function (id) {
        var it = faq.items.find(function (x) { return x.id === id; });
        if (!it) return;
        var b = el("button", "faqw-chip", it.q[lang]); b.type = "button";
        b.addEventListener("click", function () {
          ask(it.q[lang], it); // Chip: bekannter Eintrag, direkter Treffer
          input.focus();
        });
        chips.appendChild(b);
      });
    }

    function localBotMessage(text, knownItem) {
      var hit = knownItem ? { item: knownItem } : match(text, index);
      if (hit) {
        return { role: "bot", text: { pt: hit.item.a.pt, en: hit.item.a.en }, id: hit.item.id, source: "local-faq" };
      }
      return { role: "bot", fallback: true, text: { pt: faq.ui.pt.fallback, en: faq.ui.en.fallback }, source: "local-fallback" };
    }

    function ask(text, knownItem) {
      text = String(text || "").trim();
      if (!text) return;
      history.push({ role: "user", text: text });
      if (!endpoint) {
        history.push(localBotMessage(text, knownItem));
        renderLog();
        return;
      }
      var payload = aiMessages(history, lang);
      // KI-Modus: Platzhalter "…" bis die Antwort da ist (oder die lokale FAQ einspringt)
      var pending = { role: "bot", pending: true, text: "…" };
      history.push(pending);
      renderLog();
      askAi(endpoint, lang, payload).then(function (res) {
        var i = history.indexOf(pending);
        var msg = res && typeof res.reply === "string" ? { role: "bot", text: res.reply, source: res.source || "ai" }
                      : localBotMessage(text, knownItem);
        if (res && res.notice) msg.notice = res.notice;
        if (i >= 0) history[i] = msg; else history.push(msg);
        renderLog();
      });
    }

    function setLang(l) {
      lang = l === "pt" ? "pt" : "en";
      renderChrome();
      renderLog();
    }

    btnPt.addEventListener("click", function () { setLang("pt"); });
    btnEn.addEventListener("click", function () { setLang("en"); });
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = input.value;
      input.value = "";
      ask(v);
    });

    history.push({ role: "bot", greeting: true, text: { pt: faq.ui.pt.greeting, en: faq.ui.en.greeting } });
    setLang(lang);
  }

  function boot() {
    var roots = document.querySelectorAll("[data-faq-widget]");
    if (!roots.length) return;
    var src = roots[0].getAttribute("data-faq") || "faq.json";
    fetch(src, { credentials: "omit", cache: "no-cache" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
      .then(function (faq) {
        roots.forEach(function (r) { initWidget(r, faq, r.getAttribute("data-ai-endpoint")); });
      })
      .catch(function () {
        roots.forEach(function (r) {
          var p = el("p", "faqw-error", "FAQ nicht geladen / FAQ not loaded / FAQ não carregadas.");
          p.setAttribute("role", "alert");
          r.replaceChildren(p);
        });
      });
  }

  api.initWidget = initWidget;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.FaqWidget = api;
  if (typeof document !== "undefined") {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
    else boot();
  }
})(typeof globalThis !== "undefined" ? globalThis : this);
