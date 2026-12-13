/* Website ROI & package calculator. Vanilla JS, no dependencies, no network requests, nothing stored. */
(function () {
  "use strict";
  var root = document.getElementById("calc");
  var i18nEl = document.getElementById("calc-i18n");
  if (!root || !i18nEl) return;
  var T = JSON.parse(i18nEl.textContent);
  var PK = { vitrine: { n: "Vitrine", p: 390 }, atelier: { n: "Atelier", p: 750 }, maison: { n: "Maison", p: 1190 } };
  var GPP = 149, CARE = { none: 0, care: 29, plus: 49 }, DISC = 0.25, OFFER_END = "2026-12-31";
  var PRESETS = {
    restaurant: { v: 30, m: 10, c: 30, menu: true, pages: false },
    barbershop: { v: 25, m: 12, c: 30, menu: false, pages: false },
    clinic: { v: 80, m: 6, c: 30, menu: false, pages: true },
    florist: { v: 40, m: 8, c: 30, menu: false, pages: false },
    service: { v: 90, m: 5, c: 30, menu: false, pages: false }
  };
  var nf = new Intl.NumberFormat(T.locale, { minimumFractionDigits: 0, maximumFractionDigits: 2 });
  var nf2 = new Intl.NumberFormat(T.locale, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  function eur(n) { n = Math.round(n * 100) / 100; return (n % 1 === 0 ? nf.format(n) : nf2.format(n)) + "\u00a0\u20ac"; }
  function $(id) { return document.getElementById(id); }
  function checked(name) { var e = root.querySelector('input[name="' + name + '"]:checked'); return e ? e.value : ""; }
  function setRadio(name, val) { var e = root.querySelector('input[name="' + name + '"][value="' + val + '"]'); if (e) e.checked = true; }
  function fmt(s, o) { return s.replace(/\{(\w+)\}/g, function (m, k) { return o[k] != null ? o[k] : m; }); }

  function offerActive() {
    try { return new Date().toLocaleDateString("en-CA", { timeZone: "Europe/Lisbon" }) <= OFFER_END; }
    catch (e) { return new Date() < new Date("2027-01-01T00:00:00Z"); }
  }
  var OFFER = offerActive();

  function applyPreset(key) {
    var p = PRESETS[key]; if (!p) return;
    $("c-value").value = p.v; $("c-missed").value = p.m; $("c-conv").value = p.c;
    $("c-menu").checked = p.menu; $("c-pages").checked = p.pages;
  }

  function state() {
    return {
      ind: checked("industry") || "restaurant",
      v: +$("c-value").value, m: +$("c-missed").value, c: +$("c-conv").value,
      langs: checked("langs") || "1",
      menu: $("c-menu").checked, pages: $("c-pages").checked,
      gpp: $("c-gpp").checked, care: checked("care") || "none"
    };
  }

  function recommend(s) {
    var why = [];
    if (s.langs === "2") { why.push(T.why.langs); return { k: "maison", why: why }; }
    if (s.menu || s.pages) {
      if (s.menu) why.push(T.why.menu);
      if (s.pages) why.push(T.why.pages);
      why.push(T.why.oneLang);
      return { k: "atelier", why: why };
    }
    why.push(T.why.one);
    return { k: "vitrine", why: why };
  }

  var last = null;
  function render() {
    var s = state(), r = recommend(s), pk = PK[r.k];
    var price = OFFER ? pk.p * (1 - DISC) : pk.p;
    var once = price + (s.gpp ? GPP : 0), monthly = CARE[s.care];
    var year1 = once + monthly * 12;
    $("c-value-o").textContent = eur(s.v);
    $("c-missed-o").textContent = String(s.m);
    $("c-conv-o").textContent = s.c + "%";

    $("r-name").textContent = pk.n;
    $("r-tag").textContent = T.pk[r.k].tag;
    $("r-now").textContent = eur(price);
    var old = $("r-old"); old.hidden = !OFFER; old.textContent = eur(pk.p);
    var off = $("r-offer"); off.hidden = !OFFER;
    var why = $("r-why"); why.textContent = "";
    r.why.forEach(function (w) { var li = document.createElement("li"); li.textContent = w; why.appendChild(li); });

    $("l-pkg-n").textContent = fmt(T.l.pkg, { n: pk.n });
    $("l-pkg-v").textContent = eur(price);
    $("l-save").hidden = !OFFER; $("l-save-v").textContent = "\u2212" + eur(pk.p * DISC);
    $("l-gpp").hidden = !s.gpp;
    $("l-once-v").textContent = eur(once);
    $("l-care").hidden = !monthly;
    $("l-care-n").textContent = s.care === "plus" ? T.l.carePlus : T.l.care;
    $("l-care-v").textContent = eur(monthly) + T.l.perMonth;
    $("l-year").hidden = !monthly;
    $("l-year-v").textContent = eur(year1);

    var val = s.m * (s.c / 100) * s.v;
    var need = s.v > 0 ? Math.max(1, Math.ceil(price / s.v)) : 0;
    $("roi-calc").textContent = fmt(T.roi.calc, { m: s.m, c: s.c, v: eur(s.v), t: eur(val) });
    $("roi-val").textContent = "≈ " + eur(val) + T.l.perMonth;
    $("roi-need").textContent = need ? fmt(need === 1 ? T.roi.need1 : T.roi.need, { n: need, p: eur(price) }) : "";
    var mo = $("roi-months");
    if (val > 0 && price > 0) { mo.hidden = false; var mn = Math.max(1, Math.round(price / val)); mo.textContent = fmt(mn === 1 ? T.roi.months1 : T.roi.months, { n: nf.format(mn) }); }
    else { mo.hidden = true; }

    var cards = document.querySelectorAll("[data-pkg]");
    for (var i = 0; i < cards.length; i++) {
      var k = cards[i].getAttribute("data-pkg"), on = k === r.k;
      cards[i].classList.toggle("is-reco", on);
      var ol = cards[i].querySelector(".offer-line");
      if (ol) { ol.hidden = !OFFER; }
    }
    var bar = $("calc-bar");
    if (bar) { $("bar-name").textContent = pk.n; $("bar-price").textContent = T.l.from + " " + eur(price); }

    last = { s: s, r: r, pk: pk, price: price, once: once, monthly: monthly, val: val, need: need };
    $("f-sim").value = summary();
  }

  function summary() {
    var x = last, s = x.s, L = T.sum, out = [];
    out.push(L.head);
    out.push(L.ind + ": " + T.ind[s.ind]);
    out.push(L.pkg + ": " + x.pk.n + " - " + T.l.from + " " + eur(x.price) + (OFFER ? " (" + eur(x.pk.p) + " \u2212 25%, " + L.offer + ")" : ""));
    out.push(L.langs + ": " + (s.langs === "2" ? L.l2 : L.l1));
    var ex = [];
    if (s.menu) ex.push(L.menu);
    if (s.pages) ex.push(L.pages);
    if (ex.length) out.push(L.needs + ": " + ex.join("; "));
    var add = [];
    if (s.gpp) add.push(T.l.gpp + " " + eur(GPP) + " " + L.once);
    if (x.monthly) add.push((s.care === "plus" ? T.l.carePlus : T.l.care) + " " + eur(x.monthly) + T.l.perMonth);
    out.push(L.add + ": " + (add.length ? add.join("; ") + " (" + L.noOffer + ")" : L.none));
    out.push(L.est + ": " + fmt(T.roi.calc, { m: s.m, c: s.c, v: eur(s.v), t: eur(x.val) }));
    return out.join("\n");
  }

  function fillForm() {
    if (!last) return;
    var sel = document.querySelector('.contact-form select[name="pacote"]');
    if (sel) {
      var want = last.pk.n;
      for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === want) sel.selectedIndex = i;
    }
    var ta = document.querySelector('.contact-form textarea[name="message"]');
    if (ta && !ta.getAttribute("data-dirty")) ta.value = summary() + "\n\n" + T.sum.tail + "\n";
  }

  function syncBar() {
    var bar = $("calc-bar"); if (!bar || !("IntersectionObserver" in window)) return;
    document.body.classList.add("has-calc-bar");
    var vis = {};
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { vis[e.target.id] = e.isIntersecting; });
      bar.classList.toggle("is-hidden", !!(vis.result || vis.contacto));
    });
    ["result", "contacto"].forEach(function (id) { var e = $(id); if (e) io.observe(e); });
  }

  // Wire up
  root.addEventListener("change", function (e) {
    if (e.target.name === "industry") applyPreset(e.target.value);
    render();
  });
  root.addEventListener("input", function (e) { if (e.target.type === "range") render(); });
  var cta = $("calc-cta"); if (cta) cta.addEventListener("click", fillForm);
  var ta0 = document.querySelector('.contact-form textarea[name="message"]');
  if (ta0) ta0.addEventListener("input", function () { ta0.setAttribute("data-dirty", "1"); });

  var q = new URLSearchParams(location.search), sk = (q.get("sector") || q.get("setor") || "").toLowerCase();
  if (PRESETS[sk]) setRadio("industry", sk);
  applyPreset(checked("industry") || "restaurant");
  root.classList.add("is-ready");
  render();
  syncBar();
})();
