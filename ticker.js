/* Ditoman price strip: one line of prices under the site header, on every page.
   Swipe it sideways; a price opens its own page (usd-price.html, ...), the first and last items open the prices page.

   First it shows the site's own market file (market/latest.json, refreshed by the market workflow),
   so it works everywhere the site works. Then it asks Nobitex and CoinGecko for live tether and
   bitcoin prices and, if they answer, replaces those two numbers and marks the strip "live".
   Loaded by search.js. Styles are in theme.css (.tk). */
(function () {
  var header = document.querySelector("header");
  // pages reserve the strip's place under the header (<div class="tk" data-ph>), so nothing moves when it fills in
  var ph = document.querySelector(".tk[data-ph]");
  if (!header || (document.querySelector(".tk") && !ph)) return;
  var en = document.documentElement.getAttribute("data-lang-lock") === "en";
  var pricesUrl = en ? "prices.en.html" : "prices.html";
  // navigation v2 (Persian and English pages, 11 Dec 2026): the strip is one of the four header rows, on every page, and moves by itself
  var run = document.body && document.body.getAttribute("data-nav") === "2", t0 = Date.now();
  if (!run && /(^|\/)prices(\.[a-z]{2})?\.html$/.test(location.pathname)) { if (ph) ph.remove(); return; } // the prices page already shows all of this

  var bar = ph || document.createElement("div");
  bar.className = "tk";
  bar.removeAttribute("data-ph");
  bar.removeAttribute("aria-hidden");
  bar.innerHTML = '<div class="tk-track" tabindex="0" aria-label="Prices"></div>';
  if (!ph) header.parentNode.insertBefore(bar, header.nextSibling);
  var track = bar.firstChild;

  // the other editions write numbers their own way: 290.190 in Turkish and German, 290 190 in Russian, French, Spanish and Portuguese (29 Dec 2026)
  var site = document.documentElement.getAttribute("data-site-lang"),
    SEP = { tr: [".", ","], de: [".", ","], ru: ["\u00a0", ","], fr: ["\u202f", ","], es: ["\u00a0", ","], pt: ["\u00a0", ","] }[site];
  var own10 = function (s) { return SEP ? s.replace(/[.,]/g, function (c) { return c === "," ? SEP[0] : SEP[1]; }) : s; };
  var nf = function (v, d) { return own10(Number(v).toLocaleString("en-US", { maximumFractionDigits: d || 0, minimumFractionDigits: d || 0 })); };
  var both = function (fa, e) { return '<span lang="fa">' + fa + '</span><span lang="en">' + e + "</span>"; };
  var data = {}, live = false, stamp = "";

  // each price has its own page, in Persian and English; the other editions open the prices page (24 Dec 2026)
  var PAGES = { usdt: "usdt-price", usd: "usd-price", cny: "cny-price", gold18: "gold-18k-price", coin: "emami-coin-price",
    btc: "bitcoin-price", xau: "gold-ounce-price", brent: "brent-oil-price", eur: "eur-price" };
  var own = !document.documentElement.hasAttribute("data-site-lang");

  function item(key, fa, e, value, unitFa, unitEn, chg) {
    var c = "";
    if (chg != null && !isNaN(chg) && Math.abs(chg) >= 0.005) {
      c = '<i class="' + (chg >= 0 ? "up" : "dn") + '">' + (chg >= 0 ? "▲" : "▼") + " " + (site === "tr" ? "%" + own10(Math.abs(chg).toFixed(2)) : own10(Math.abs(chg).toFixed(2)) + "%") + "</i>";
    }
    var url = own && PAGES[key] ? PAGES[key] + (en ? ".en.html" : ".html") : pricesUrl;
    return '<a class="tk-item" data-k="' + key + '" href="' + url + '"><span class="tk-l">' + both(fa, e) + "</span><b>" + value +
      "</b><small>" + both(unitFa, unitEn) + "</small>" + c + "</a>";
  }

  function draw() {
    var h = "", d = data;
    h += '<a class="tk-item tk-head" href="' + pricesUrl + '"><em class="' + (live ? "on" : "") + '"></em>' +
      (live ? both("قیمت زنده", "Live prices") : both("قیمت‌ها", "Prices")) + (stamp ? "<small>" + stamp + "</small>" : "") + "</a>";
    if (d.usdt) h += item("usdt", "تتر", "Tether", nf(d.usdt.v), "تومان", "toman", d.usdt.c);
    if (d.usd) h += item("usd", "دلار", "US dollar", nf(d.usd.v), "تومان", "toman", d.usd.c);
    if (d.cny) h += item("cny", "یوان چین", "Chinese yuan", nf(d.cny.v), "تومان", "toman", d.cny.c);
    if (d.gold18) h += item("gold18", "طلای ۱۸ عیار", "18k gold, gram", nf(d.gold18.v / 1e6, 2), "میلیون تومان", "M toman", d.gold18.c);
    if (d.coin) h += item("coin", "سکه امامی", "Emami coin", nf(d.coin.v / 1e6, 1), "میلیون تومان", "M toman", d.coin.c);
    if (d.btc) h += item("btc", "بیت‌کوین", "Bitcoin", nf(d.btc.v), "دلار", "USD", d.btc.c);
    if (d.xau) h += item("xau", "اونس طلا", "Gold, ounce", nf(d.xau.v), "دلار", "USD", d.xau.c);
    if (d.brent) h += item("brent", "نفت برنت", "Brent oil", nf(d.brent.v, 1), "دلار", "USD", d.brent.c);
    if (d.eur) h += item("eur", "یورو", "Euro", nf(d.eur.v), "تومان", "toman", d.eur.c);
    h += '<a class="tk-item tk-all" href="' + pricesUrl + '">' + both("همه‌ی قیمت‌ها و نمودارها ←", "All prices and charts →") + "</a>";
    if (run) {   // two copies on one belt: when the belt has moved by one copy, it starts again without a jump
      bar.classList.add("tk-run");
      track.innerHTML = '<div class="tk-belt"><div>' + h + '</div><div aria-hidden="true">' + h.replace(/<a /g, '<a tabindex="-1" ') + "</div></div>";
      var w = track.firstChild.firstChild.scrollWidth || 1200, dur = Math.max(25, Math.round(w / 45));
      track.firstChild.style.setProperty("--tk-dur", dur + "s");
      // a refresh of the numbers keeps the belt where it was
      track.firstChild.style.animationDelay = -(((Date.now() - t0) / 1000) % dur).toFixed(2) + "s";
      return;
    }
    var keep = track.scrollLeft;
    track.innerHTML = h;
    track.scrollLeft = keep;
  }

  // Tehran time (the eight other editions keep the reader's own time); Persian pages add the Solar Hijri day: «۱ دی ۱۴۰۵، ۲۱:۳۴» (23 Dec 2026)
  function hhmm(dt) {
    if (isNaN(dt)) return "";
    var p = function (n) { return (n < 10 ? "0" : "") + n; }, th = new Date(dt.getTime() + 12600000);   // Iran keeps UTC+3:30 all year
    if (document.documentElement.hasAttribute("data-site-lang")) return p(dt.getHours()) + ":" + p(dt.getMinutes());
    var hm = p(th.getUTCHours()) + ":" + p(th.getUTCMinutes()), lang = document.documentElement.lang || "fa";
    if (en || lang.slice(0, 2) === "en") return hm + " Tehran";
    if (lang.slice(0, 2) !== "fa") return hm;
    var fa = function (x) { return String(x).replace(/\d/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }); }, day = "";
    try {
      var o = {};
      new Intl.DateTimeFormat("en-US-u-ca-persian", { timeZone: "UTC", year: "numeric", month: "numeric", day: "numeric" })
        .formatToParts(th).forEach(function (x) { o[x.type] = x.value; });
      var m = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"][o.month - 1];
      if (m && +o.day && +o.year) day = fa(+o.day) + " " + m + " " + fa(+o.year) + "، ";
    } catch (e) {}
    return '<bdi dir="rtl">' + day + fa(hm) + "</bdi>";   // the strip runs left to right
  }

  fetch("market/latest.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (j) {
    var ir = j.iran || {}, g = j.global || {};
    var put = function (k, src, field) { if (src && src[field] != null) data[k] = data[k] || { v: +src[field], c: src.chg }; };
    put("usd", ir.usd, "value_toman"); put("eur", ir.eur, "value_toman");
    put("cny", ir.cny, "value_toman");
    // No Tehran-market yuan quote in the file: fall back to the cross rate (dollar in toman / USD-CNY)
    var fx = (j.forex || {})["USD/CNY"];
    if (!data.cny && data.usd && fx && fx.value) data.cny = { v: data.usd.v / fx.value, c: null };
    put("gold18", ir.gold18_gram, "value_toman"); put("coin", ir.coin_emami, "value_toman");
    put("btc", g.btc, "value"); put("xau", g.gold, "value"); put("brent", g.brent, "value");
    if (!live && j.fetched_utc) stamp = hhmm(new Date(j.fetched_utc));
    draw();
    pull();
    setInterval(pull, 60000);
  }).catch(function () { bar.remove(); });

  function pull() {
    if (document.hidden) return;
    var got = false, done = 0;
    var fin = function () { if (++done < 2) return; if (got) { live = true; stamp = hhmm(new Date()); draw(); } };
    fetch("https://api.nobitex.ir/market/stats?srcCurrency=usdt&dstCurrency=rls", { cache: "no-store" })
      .then(function (r) { return r.json(); }).then(function (j) {
        var s = (j.stats || {})["usdt-rls"];
        if (s && +s.latest) { data.usdt = { v: +s.latest / 10, c: +s.dayChange }; got = true; }
      }).catch(function () {}).then(fin);
    fetch("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true", { cache: "no-store" })
      .then(function (r) { return r.json(); }).then(function (j) {
        if (j.bitcoin && j.bitcoin.usd) { data.btc = { v: j.bitcoin.usd, c: j.bitcoin.usd_24h_change }; got = true; }
      }).catch(function () {}).then(fin);
  }
})();
