/* bourse.html: near-live market data (23 Dec 2026).
   Reads the small file scripts/bourse/live.py writes during the trading session and refreshes the date line, the
   index, the market view, the day changes of the largest companies and the search. Two copies of the same file
   are asked, and the newer one wins: the one on this site (goes out with each publish) and the one on the
   repository's live-data branch (refreshed every few minutes). If neither answers, the page stays as it was built.
   Nothing is computed that the file does not carry; a symbol without a trade in the session says "no trade". */
(function () {
  "use strict";
  var CO = window.BH_CO, st = document.getElementById("bh-stamp");
  if (!CO || !st || !window.fetch) return;
  var EN = document.documentElement.getAttribute("data-lang") === "en";
  var URLS = ["market/bourse/live.json", "https://raw.githubusercontent.com/sesoroush/ditoman/live-data/bourse.json"];
  var SRC = { tsetmc: ["سامانه‌ی معاملات (TSETMC)", "TSETMC", "قیمت پایانی", "closing prices"],
              rahavard: ["ره‌آورد ۳۶۵", "Rahavard 365", "قیمت آخرین معامله", "last-trade prices"] };
  var MON = EN ? ["Farvardin", "Ordibehesht", "Khordad", "Tir", "Mordad", "Shahrivar", "Mehr", "Aban", "Azar", "Dey", "Bahman", "Esfand"]
               : ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"];
  var cur = st.getAttribute("data-ref") + "|" + (st.getAttribute("data-at") ? new Date(st.getAttribute("data-at")).toISOString() : "");

  function fa(s) { return EN ? String(s) : String(s).replace(/[0-9]/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }).replace(/\./g, "٫").replace(/,/g, "٬"); }
  function num(v, d) { return fa(Number(v).toLocaleString("en-US", { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 })); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function g2j(gy, gm, gd) {
    var g = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334], gy2 = gm > 2 ? gy + 1 : gy;
    var days = 355666 + 365 * gy + Math.floor((gy2 + 3) / 4) - Math.floor((gy2 + 99) / 100) + Math.floor((gy2 + 399) / 400) + gd + g[gm - 1];
    var jy = -1595 + 33 * Math.floor(days / 12053); days %= 12053;
    jy += 4 * Math.floor(days / 1461); days %= 1461;
    if (days > 365) { jy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
    return days < 186 ? [jy, 1 + Math.floor(days / 31), 1 + days % 31] : [jy, 7 + Math.floor((days - 186) / 30), 1 + (days - 186) % 30];
  }
  function jdate(y, m, d) { var j = g2j(y, m, d); return fa(j[2] + " " + MON[j[1] - 1] + " " + j[0]); }
  function tehran(ms) { return new Date(ms + 12600000); }   /* Iran keeps UTC+3:30 all year; read with getUTC* */
  function pct(p) {
    if (p == null) return '<span class="c">' + (EN ? "No trade" : "بدون معامله") + "</span>";
    if (Math.abs(p) < 0.005) return '<span class="c">' + num(0, 2) + "%</span>";
    return '<span class="c ' + (p > 0 ? "up" : "dn") + '" dir="ltr">' + (p > 0 ? "▲ " : "▼ ") + num(Math.abs(p), 2) + "%</span>";
  }
  function co(c) {
    var inner = "<b>" + esc(c[0]) + '</b><span class="nm">' + esc(c[1]) + "</span>";
    return c[5] ? '<a href="' + esc(c[5]) + '">' + inner + "</a>" : "<span>" + inner + "</span>";
  }
  function box(title, items, value) {
    var li = items.map(function (x) {
      return "<li>" + co(x.c) + '<span class="px">' + num(x.r[0]) + "</span>" + (value ? '<span class="c">' + num(x.r[2]) + "</span>" : pct(x.r[1])) + "</li>";
    }).join("");
    var last = value ? (EN ? "Value, bn toman" : "ارزش، میلیارد تومان") : (EN ? "Change" : "تغییر");
    return '<div class="bh-box"><h3>' + title + '</h3><div class="bh-lh"><span>' + (EN ? "Symbol" : "نماد") + "</span><span>" +
      (EN ? "Price, toman" : "قیمت، تومان") + "</span><span>" + last + '</span></div><ul class="bh-ml">' + li + "</ul></div>";
  }
  function set(id, html) { var e = document.getElementById(id); if (e) e.innerHTML = html; return e; }

  /* the continuous session ends at 13:00 from Tuesday 8 Dey 1405 (29 Dec 2026), at 12:30 before that */
  function closing(d) { return d >= Date.UTC(2026, 11, 29) ? 780 : 750; }

  function flags(day) {
    /* "delayed" as the page builder counts it: more than data-late-after finished sessions since the data's day */
    var late = document.getElementById("bh-late"), open = document.getElementById("bh-open");
    var tn = tehran(Date.now()), today = Date.UTC(tn.getUTCFullYear(), tn.getUTCMonth(), tn.getUTCDate());
    var mins = tn.getUTCHours() * 60 + tn.getUTCMinutes(), w = tn.getUTCDay(), n = 0, lim = +st.getAttribute("data-late-after") || 1;
    for (var d = Date.parse(day + "T00:00:00Z") + 864e5; d <= today; d += 864e5) {
      var wd = new Date(d).getUTCDay();
      if (wd !== 4 && wd !== 5 && (d < today || mins >= closing(today))) n++;
    }
    if (late) late.hidden = !(n > lim);
    /* "market open" only when the file itself is of today's session and the clock is inside it */
    if (open) open.hidden = !(Date.parse(day + "T00:00:00Z") === today && w !== 4 && w !== 5 && mins >= 540 && mins < closing(today));
  }

  function render(j) {
    var rows = j.rows, src = SRC[j.source] || SRC.tsetmc, traded = [], i;
    for (i = 0; i < CO.length; i++) {
      var c = CO[i], r = rows[c[0]];
      if (r && r[0]) c[3] = Math.round(r[0]);
      c[4] = r ? r[1] : null;
      /* counted like the Telegram card: bourse and Fara Bourse (market 1 and 2), without the base market */
      if (r && r[1] != null && (c[2] === 1 || c[2] === 2)) traded.push({ c: c, r: r });
    }
    if (traded.length < 100) return;
    /* date line */
    var d = j.session_date.split("-"), at = tehran(Date.parse(j.fetched_utc));
    var hm = ("0" + at.getUTCHours()).slice(-2) + ":" + ("0" + at.getUTCMinutes()).slice(-2);
    var sd = st.querySelector(".bh-sd"), fd = st.querySelector(".bh-fd");
    if (sd) sd.textContent = (EN ? "Last trading session: " : "آخرین جلسه‌ی معاملاتی: ") + jdate(+d[0], +d[1], +d[2]);
    if (fd) fd.textContent = EN ? src[1] + " data fetched: " + jdate(at.getUTCFullYear(), at.getUTCMonth() + 1, at.getUTCDate()) + ", " + hm + " Tehran time"
                                : "دریافت داده از " + src[0] + ": " + jdate(at.getUTCFullYear(), at.getUTCMonth() + 1, at.getUTCDate()) + "، ساعت " + fa(hm);
    st.setAttribute("data-ref", j.session_date);
    flags(j.session_date);
    set("bh-source", EN ? "Data source: " + src[1] + ", " + src[3] + "." : "منبع داده: " + src[0] + "، " + src[2] + ".");
    /* index */
    var ix = j.index || {}, x = ix.tedpix, k = document.getElementById("bh-idx");
    if (k && x && x.v) {
      var more = [["equal", "هم‌وزن", "Equal-weight"], ["ifb", "فرابورس", "Fara Bourse"]].filter(function (m) { return ix[m[0]] && ix[m[0]].v; })
        .map(function (m) { return (EN ? m[2] : m[1]) + " " + num(ix[m[0]].v); }).join(" · ");
      k.className = "bh-kpi";
      k.innerHTML = '<span class="l">' + (EN ? "TEDPIX" : "شاخص کل") + "</span><b>" + num(x.v) + "</b>" +
        (x.p == null ? "" : pct(x.p).replace('class="c', 'class="c ip')) + '<span class="s">' + more + "</span>";
    }
    /* market view */
    var adv = 0, dec = 0, total = 0;
    traded.forEach(function (x) { if (x.r[1] > 0.005) adv++; else if (x.r[1] < -0.005) dec++; total += x.r[2]; });
    var aw = adv / traded.length * 100, dw = dec / traded.length * 100;
    set("bh-val", num(total));
    set("bh-ad", '<span class="up">' + num(adv) + '</span> · <span class="dn">' + num(dec) + "</span>");
    set("bh-bar", '<i style="width:' + aw.toFixed(1) + '%;background:#239F40"></i><i style="width:' + (100 - aw - dw).toFixed(1) +
      '%;background:#bbb"></i><i style="width:' + dw.toFixed(1) + '%;background:#C8102E"></i>');
    var liquid = traded.filter(function (x) { return x.r[2] >= 20; });
    var ups = liquid.slice().sort(function (a, b) { return b.r[1] - a.r[1]; }).slice(0, 5);
    var downs = liquid.slice().sort(function (a, b) { return a.r[1] - b.r[1]; }).slice(0, 5);
    var active = traded.slice().sort(function (a, b) { return b.r[2] - a.r[2]; }).slice(0, 5);
    set("bh-movers", box(EN ? "Top gainers" : "بیشترین رشد", ups) + box(EN ? "Top losers" : "بیشترین افت", downs) +
      box(EN ? "Most traded" : "بیشترین ارزش معاملات", active, true));
    /* day change of the largest companies */
    var trs = document.querySelectorAll("#bh-top tr[data-s]");
    for (i = 0; i < trs.length; i++) {
      var rr = rows[trs[i].getAttribute("data-s")], cell = trs[i].querySelector(".dc");
      if (cell) cell.innerHTML = pct(rr ? rr[1] : null);
    }
  }

  function ok(j) { return j && j.v === 1 && j.rows && /^\d{4}-\d\d-\d\d$/.test(j.session_date || "") && !isNaN(Date.parse(j.fetched_utc)); }
  function key(j) { return j.session_date + "|" + new Date(j.fetched_utc).toISOString(); }
  function pull() {
    var bust = "?t=" + Math.floor(Date.now() / 60000);
    Promise.all(URLS.map(function (u) {
      return fetch(u + bust, { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
    })).then(function (js) {
      var best = null;
      js.forEach(function (j) { if (ok(j) && (!best || key(j) > key(best))) best = j; });
      if (best && key(best) > cur) { cur = key(best); try { render(best); } catch (e) { /* the built page stays */ } }
      else flags(st.getAttribute("data-ref") || "1970-01-01");
    });
  }
  function session() {   /* Saturday to Wednesday, 08:45 to 13:00 Tehran: the file can change every few minutes */
    var tn = tehran(Date.now()), w = tn.getUTCDay(), m = tn.getUTCHours() * 60 + tn.getUTCMinutes();
    return w !== 4 && w !== 5 && m >= 525 && m <= 780;
  }
  var last = 0;
  function tick() {
    if (document.hidden) return;
    var every = session() ? 60000 : 600000;
    if (Date.now() - last >= every - 500) { last = Date.now(); pull(); }
  }
  tick();
  setInterval(tick, 30000);
  document.addEventListener("visibilitychange", tick);
})();
