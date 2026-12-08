/* Ditoman price strip: one line of prices under the site header, on every page.
   Swipe it sideways; any price opens the prices page.

   First it shows the site's own market file (market/latest.json, refreshed by the market workflow),
   so it works everywhere the site works. Then it asks Nobitex and CoinGecko for live tether and
   bitcoin prices and labels those rates individually.
   Loaded by search.js. Styles are in theme.css (.tk). */
(function () {
  var header = document.querySelector("header");
  // pages reserve the strip's place under the header (<div class="tk" data-ph>), so nothing moves when it fills in
  var ph = document.querySelector(".tk[data-ph]");
  if (!header || (document.querySelector(".tk") && !ph)) return;
  var en = document.documentElement.getAttribute("data-lang-lock") === "en";
  var pricesUrl = en ? "prices.en.html" : "prices.html";
  if (/(^|\/)prices(\.[a-z]{2})?\.html$/.test(location.pathname)) { if (ph) ph.remove(); return; } // the prices page already shows all of this

  var bar = ph || document.createElement("div");
  bar.className = "tk";
  bar.removeAttribute("data-ph");
  bar.removeAttribute("aria-hidden");
  bar.innerHTML = '<div class="tk-track" tabindex="0" aria-label="Prices"></div>';
  if (!ph) header.parentNode.insertBefore(bar, header.nextSibling);
  var track = bar.firstChild;

  var nf = function (v, d) { return Number(v).toLocaleString("en-US", { maximumFractionDigits: d || 0, minimumFractionDigits: d || 0 }); };
  var both = function (fa, e) { return '<span lang="fa">' + fa + '</span><span lang="en">' + e + "</span>"; };
  var data = {}, reportTime = NaN;
  var liveMaxAge = 5 * 60 * 1000;
  var dailyMaxAge = 36 * 60 * 60 * 1000;

  function getJSON(url, cache) {
    var controller = new AbortController();
    var timeout = setTimeout(function () { controller.abort(); }, 8000);
    return fetch(url, { cache: cache, signal: controller.signal }).then(function (response) {
      if (!response.ok) throw Error(response.status);
      return response.json();
    }).finally(function () { clearTimeout(timeout); });
  }

  function reportDate(timestamp, locale) {
    return new Intl.DateTimeFormat(locale, {
      month: "short", day: "numeric", timeZone: "Asia/Tehran"
    }).format(timestamp);
  }

  function item(key, fa, e, value, unitFa, unitEn, chg) {
    var c = "";
    if (chg != null && !isNaN(chg) && Math.abs(chg) >= 0.005) {
      c = '<i class="' + (chg >= 0 ? "up" : "dn") + '">' + (chg >= 0 ? "▲" : "▼") + " " + Math.abs(chg).toFixed(2) + "%</i>";
    }
    var rate = data[key];
    var live = rate.time && Date.now() - rate.time <= liveMaxAge;
    var state = rate.time
      ? (live ? both("لحظه‌ای", "Live") : both("با تأخیر", "Delayed"))
      : both("گزارش", "Report");
    return '<a class="tk-item" data-k="' + key + '" href="' + pricesUrl + '"><span class="tk-l">' + both(fa, e) + "</span><b>" + value +
      "</b><small>" + both(unitFa, unitEn) + "</small>" + c + "<small>" + state + "</small></a>";
  }

  function draw() {
    var h = "", d = data;
    var report = "";
    if (Number.isFinite(reportTime)) {
      report = "<small>" + both("گزارش " + reportDate(reportTime, "fa"), "Report " + reportDate(reportTime, "en"));
      if (Date.now() - reportTime > dailyMaxAge) report += " · " + both("با تأخیر", "Delayed");
      report += "</small>";
    }
    h += '<a class="tk-item tk-head" href="' + pricesUrl + '">' + both("قیمت‌ها", "Prices") + report + "</a>";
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
    var keep = track.scrollLeft;
    track.innerHTML = h;
    track.scrollLeft = keep;
  }

  getJSON("market/latest.json", "no-cache").then(function (j) {
    var ir = j.iran || {}, g = j.global || {};
    var put = function (k, src, field) { if (src && Number.isFinite(+src[field]) && +src[field] > 0) data[k] = data[k] || { v: +src[field], c: src.chg }; };
    put("usd", ir.usd, "value_toman"); put("eur", ir.eur, "value_toman");
    put("cny", ir.cny, "value_toman");
    // No Tehran-market yuan quote in the file: fall back to the cross rate (dollar in toman / USD-CNY)
    var fx = (j.forex || {})["USD/CNY"];
    if (!data.cny && data.usd && fx && fx.value) data.cny = { v: data.usd.v / fx.value, c: null };
    put("gold18", ir.gold18_gram, "value_toman"); put("coin", ir.coin_emami, "value_toman");
    put("btc", g.btc, "value"); put("xau", g.gold, "value"); put("brent", g.brent, "value");
    reportTime = Date.parse(j.fetched_utc);
    draw();
  }).catch(function () {});

  var pulling = false;
  function pull() {
    if (pulling || document.hidden) return;
    pulling = true;
    var tether = getJSON("https://api.nobitex.ir/market/stats?srcCurrency=usdt&dstCurrency=rls", "no-store")
      .then(function (j) {
        var rate = (j.stats || {})["usdt-rls"];
        if (rate && Number.isFinite(+rate.latest) && +rate.latest > 0) {
          data.usdt = { v: +rate.latest / 10, c: +rate.dayChange, time: Date.now() };
        }
      }).catch(function () {});
    var bitcoin = getJSON("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true&include_last_updated_at=true", "no-store")
      .then(function (j) {
        var rate = j.bitcoin;
        if (!rate || !Number.isFinite(+rate.usd) || +rate.usd <= 0) return;
        var timestamp = Number(rate.last_updated_at) * 1000;
        var previous = data.btc && data.btc.time;
        if (timestamp > 0 && timestamp <= Date.now() && (!previous || timestamp >= previous)) {
          data.btc = { v: +rate.usd, c: rate.usd_24h_change, time: timestamp };
        }
      }).catch(function () {});
    Promise.all([tether, bitcoin]).then(function () {
      pulling = false;
      draw();
    });
  }

  draw();
  pull();
  setInterval(pull, 60000);
  document.addEventListener("visibilitychange", function () {
    if (!document.hidden) { draw(); pull(); }
  });
})();
