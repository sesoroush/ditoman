/* tools.html: find a tool, filter by subject, and a small converter at today's rate (25 Dec 2026).
   Without this script the page is still the full list: the bar and the converter stay hidden. Nothing typed is stored or sent. */
(function () {
  "use strict";
  var $ = function (i) { return document.getElementById(i); };
  var en = document.documentElement.getAttribute("data-lang") === "en" || document.documentElement.lang === "en";
  var FA = "۰۱۲۳۴۵۶۷۸۹", AR = "٠١٢٣٤٥٦٧٨٩";
  function latin(s) { return String(s).replace(/[۰-۹٠-٩]/g, function (c) { var i = FA.indexOf(c); return i < 0 ? AR.indexOf(c) : i; }); }
  function show(s) { return en ? s : s.replace(/[0-9]/g, function (c) { return FA[c]; }).replace(/,/g, "٬").replace(/\./g, "٫"); }
  function norm(s) {
    return latin(String(s).toLowerCase()).replace(/ي/g, "ی").replace(/ك/g, "ک").replace(/[أإآ]/g, "ا").replace(/ة/g, "ه").replace(/[\u200c\u200f\u064b-\u0652]/g, "").replace(/\s+/g, " ").trim();
  }

  var bar = $("tlBar"), find = $("tlFind"), none = $("tlNone");
  var groups = [].slice.call(document.querySelectorAll(".tl-g")), chips = [].slice.call(document.querySelectorAll(".tl-chips button")), now = "";
  if (bar && find) {
    find.placeholder = find.getAttribute(en ? "data-en" : "data-fa");
    var cards = groups.map(function (g) {
      var head = norm(g.querySelector("h2").textContent);
      return [].slice.call(g.querySelectorAll(".tl-c")).map(function (c) { return { el: c, text: head + " " + norm(c.textContent + " " + (c.getAttribute("data-w") || "")) }; });
    });
    var apply = function () {
      var words = norm(find.value).split(" ").filter(Boolean), any = false;
      groups.forEach(function (g, i) {
        var seen = false, mine = !now || g.getAttribute("data-g") === now;
        cards[i].forEach(function (c) {
          var ok = mine && words.every(function (w) { return c.text.indexOf(w) >= 0; });
          c.el.hidden = !ok; seen = seen || ok;
        });
        g.hidden = !seen; any = any || seen;
        g.querySelector(".tl-grid").classList.toggle("sift", words.length > 0);
      });
      none.hidden = any;
    };
    var pick = function (g) {
      now = g;
      chips.forEach(function (b) { var on = b.getAttribute("data-g") === g; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); });
    };
    chips.forEach(function (b) {
      b.addEventListener("click", function () {
        pick(b.getAttribute("data-g")); find.value = ""; apply();
        if (bar.getBoundingClientRect().top <= 1) window.scrollTo(0, bar.parentNode.getBoundingClientRect().top + window.pageYOffset + bar.offsetTop - bar.parentNode.offsetTop - 1);
      });
    });
    find.addEventListener("input", function () { if (find.value && now) pick(""); apply(); });
    bar.hidden = false; apply();
  }

  var box = $("tlQuick"), amt = $("tlAmt"), cur = $("tlCur"), out = $("tlOut");
  if (!box || !window.fetch) return;
  [].forEach.call(cur.options, function (o) { o.textContent = o.textContent.split(" | ")[en ? 1 : 0]; });
  fetch("market/latest.json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    var ir = d.iran || {};
    function rate(k) { return ir[k] && ir[k].value_toman > 0 ? ir[k].value_toman : 0; }
    if (!rate("usd")) return;
    [].slice.call(cur.options).forEach(function (o) { if (!rate(o.value)) cur.removeChild(o); });
    function calc() {
      var n = parseFloat(latin(amt.value).replace(/[,٬\s]/g, "").replace("٫", ".")), v = n * rate(cur.value);
      out.textContent = n >= 0 && isFinite(v) ? show(Math.round(v).toLocaleString("en-US")) + (en ? " toman" : " تومان") : "—";
    }
    function when() {
      var u = ir[cur.value].updated || "";
      $("tlWhen").textContent = en ? "Tehran open market, latest recorded rate." : "نرخ بازار آزاد تهران" + (u ? "، آخرین ثبت: " + u : "") + ".";
    }
    amt.value = show("100");
    amt.addEventListener("input", calc);
    amt.addEventListener("focus", function () { amt.select(); });
    cur.addEventListener("change", function () { if (/gold|coin/.test(cur.value) && latin(amt.value) === "100") amt.value = show("1"); calc(); when(); });
    box.addEventListener("submit", function (e) { e.preventDefault(); });
    calc(); when(); box.hidden = false;
  }).catch(function () {});
})();
