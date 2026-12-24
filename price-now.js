/* Ditoman price pages (usd-price.html and the others): today's rate, kept fresh between two builds of the page.

   The page is built twice a day (scripts/build_price_pages.py). market/latest.json is refreshed more often, by the
   price strip. When its quote for this page is newer than the one in the page, the box at the top gets the new price,
   the day's change, the time and the rial (or toman) line, in the page's own language. Nothing else moves, and without
   a newer quote nothing changes: the sentence, the tables and the chart below carry their own dates. (24 Dec 2026) */
(function () {
  var box = document.querySelector(".pp-hero[data-key]");
  if (!box || !window.fetch) return;
  var en = document.documentElement.lang === "en", mine = en ? ".i-en" : ".i-fa";
  var time = box.querySelector("time"), key = box.getAttribute("data-key"), dec = +box.getAttribute("data-dec") || 0;
  var shown = time ? time.getAttribute("datetime") || "" : "", was = +box.getAttribute("data-val");

  function local(s) {
    return en ? s : s.replace(/,/g, "٬").replace(/\./g, "٫").replace(/\d/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; });
  }
  function num(v, d) {
    return local(Number(v).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d }));
  }
  function put(el, words) {
    var x = el && el.querySelector(mine);
    if (x) x.textContent = words;
  }
  function day(s) {   // "2026-12-24T..." -> «۳ دی ۱۴۰۵» or "24 Dec 2026"
    var d = new Date(s.slice(0, 10) + "T12:00:00Z"), o = {};
    if (en) return d.getUTCDate() + " " + "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ")[d.getUTCMonth()] + " " + d.getUTCFullYear();
    new Intl.DateTimeFormat("en-US-u-ca-persian", { timeZone: "UTC", year: "numeric", month: "numeric", day: "numeric" })
      .formatToParts(d).forEach(function (p) { o[p.type] = parseInt(p.value, 10); });
    var m = "فروردین اردیبهشت خرداد تیر مرداد شهریور مهر آبان آذر دی بهمن اسفند".split(" ")[o.month - 1];
    return m && o.day && o.year ? local(String(o.day)) + " " + m + " " + local(String(o.year)) : "";
  }

  fetch("market/latest.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (j) {
    var all = j.quotes || {}, q = all[key] || {}, v = +q.value, at = String(q.quoted_at || "");
    // Tehran's own clock, as TGJU gives it; 00:00:00 is its mark for a day that is over, not a time
    if (!(v > 0) || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+03:30$/.test(at) || at.slice(11, 19) === "00:00:00") return;
    var newer = at.slice(0, 10) > shown.slice(0, 10) || (shown.length > 10 && at > shown);
    if (!newer || !(Math.abs(v / was - 1) <= 0.25)) return;
    // world prices: only when the strip's own source agrees (the same limit as in build_price_pages.py)
    var two = ((j.global || {})[{ btc: "btc", gold_oz: "gold", silver_oz: "silver", brent: "brent" }[key]] || {}).value;
    if (two && Math.abs(v / two - 1) > 0.02) return;
    var on = day(at), hm = at.slice(11, 16), val = box.querySelector(".pp-val " + mine), now = box.querySelector(".pp-now");
    if (!on || !val || !now) return;

    val.firstChild.nodeValue = num(v, dec) + " ";
    var badge = box.querySelector(".pp-chg"), chg = Math.round(q.chg * 10) / 10;
    if (badge) badge.remove();
    if (chg) {
      badge = document.createElement("span");
      badge.className = "pp-chg " + (chg > 0 ? "up" : "down");
      badge.innerHTML = '<span dir="ltr"></span> <small></small>';
      badge.firstChild.textContent = (chg > 0 ? "+" : "-") + num(Math.abs(chg), 1) + (en ? "%" : "٪");
      badge.lastChild.textContent = en ? "on the previous trading day" : "نسبت به روز معاملاتی قبل";
      now.appendChild(badge);
    }
    var other = box.querySelector(".pp-alt b"), usdt = (all.usdt || {}).value;
    if (key !== "btc") put(other, num(v * 10, 0) + (en ? " rial" : " ریال"));
    else if (usdt > 0) put(other, num(v * usdt, 0) + (en ? " toman" : " تومان"));
    put(box.querySelector(".pp-when"), en ? "Latest rate: " : "آخرین نرخ: ");
    put(time, en ? on + ", " + hm + " Tehran time" : on + "، ساعت " + local(hm) + " به وقت تهران");
    time.setAttribute("datetime", at);
  }).catch(function () {});
})();
