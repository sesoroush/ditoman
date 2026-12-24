/* Ditoman financial tools (pages built by scripts/build_tools.py).
   Everything is calculated in the reader's browser: nothing typed here is stored or sent anywhere.
   Market rates come from the site's own market/latest.json and market/series/*.json. */
(function (root) {
  "use strict";
  var doc = root.document || null;
  var EN = !!doc && (doc.documentElement.getAttribute("data-lang") === "en" || doc.documentElement.lang === "en");
  var FA_D = "۰۱۲۳۴۵۶۷۸۹";
  var OZ = 31.1035;          // grams in a troy ounce
  var COIN_FINE = 0.9;       // Iranian bank coins: 900 fineness

  // ---------- numbers ----------
  function faDigits(s) { return String(s).replace(/\d/g, function (d) { return FA_D[d]; }); }
  function ascii(s) {
    return String(s == null ? "" : s)
      .replace(/[۰-۹]/g, function (c) { return String(c.charCodeAt(0) - 0x06F0); })
      .replace(/[٠-٩]/g, function (c) { return String(c.charCodeAt(0) - 0x0660); });
  }
  /* "۱۲٬۳۴۵٫۶", "12,345.6" and "۲/۵" (the slash Iranians write for a decimal point) all parse. */
  function parse(v) {
    if (typeof v === "number") return v;
    var s = ascii(v).replace(/[٬,،\s_]/g, "").replace(/[٫\/]/g, ".").replace(/[^0-9.]/g, "");
    var i = s.indexOf(".");
    if (i >= 0) s = s.slice(0, i + 1) + s.slice(i + 1).replace(/\./g, "");
    if (s === "" || s === ".") return NaN;
    var n = parseFloat(s);
    return isFinite(n) ? n : NaN;
  }
  function fmt(n, d, en) {
    if (n == null || !isFinite(n)) return "—";
    var neg = n < 0;
    var s = Math.abs(n).toLocaleString("en-US", { maximumFractionDigits: d || 0 });
    if (s === "0") neg = false;
    if (en == null ? EN : en) return (neg ? "-" : "") + s;
    return (neg ? "\u200E−" : "") + faDigits(s).replace(/,/g, "٬").replace(/\./g, "٫");
  }
  function pct(x, d, en) {
    if (x == null || !isFinite(x)) return "—";
    return (en == null ? EN : en) ? fmt(x * 100, d == null ? 1 : d, true) + "%" : fmt(x * 100, d == null ? 1 : d, false) + "٪";
  }

  // ---------- dates ----------
  var SOLAR = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"];
  var MONTH = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  /* Gregorian -> Solar Hijri day, [year, month, day] */
  function g2j(gy, gm, gd) {
    var before = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334], gy2 = gm > 2 ? gy + 1 : gy;
    var days = 355666 + 365 * gy + Math.floor((gy2 + 3) / 4) - Math.floor((gy2 + 99) / 100) + Math.floor((gy2 + 399) / 400) + gd + before[gm - 1];
    var jy = -1595 + 33 * Math.floor(days / 12053); days %= 12053;
    jy += 4 * Math.floor(days / 1461); days %= 1461;
    if (days > 365) { jy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
    return days < 186 ? [jy, 1 + Math.floor(days / 31), 1 + days % 31] : [jy, 7 + Math.floor((days - 186) / 30), 1 + (days - 186) % 30];
  }
  /* A moment as Tehran reads it: «۳ دی ۱۴۰۵، ساعت ۱۶:۵۹» / "24 Dec 2026, 16:59 Tehran time". A plain day, or midnight, shows the day only. */
  function when(v, en) {
    en = en == null ? EN : en;
    var day = /^\d{4}-\d\d-\d\d$/.test(v || ""), dt = new Date(day ? v + "T00:00:00+03:30" : v || NaN);
    if (isNaN(dt)) return "";
    var th = new Date(dt.getTime() + 12600000);   // Iran keeps UTC+3:30 all year
    var h = th.getUTCHours(), m = th.getUTCMinutes(), hm = h || m ? (h < 10 ? "0" : "") + h + ":" + (m < 10 ? "0" : "") + m : "";
    if (en) return th.getUTCDate() + " " + MONTH[th.getUTCMonth()] + " " + th.getUTCFullYear() + (hm ? ", " + hm + " Tehran time" : "");
    var j = g2j(th.getUTCFullYear(), th.getUTCMonth() + 1, th.getUTCDate());
    return faDigits(j[2]) + " " + SOLAR[j[1] - 1] + " " + faDigits(j[0]) + (hm ? "، ساعت " + faDigits(hm) : "");
  }

  /* Solar Hijri -> Gregorian day, [year, month, day] */
  function j2g(jy, jm, jd) {
    jy += 1595;
    var days = -355668 + 365 * jy + Math.floor(jy / 33) * 8 + Math.floor((jy % 33 + 3) / 4) + jd + (jm < 7 ? (jm - 1) * 31 : (jm - 7) * 30 + 186);
    var gy = 400 * Math.floor(days / 146097); days %= 146097;
    if (days > 36524) { gy += 100 * Math.floor(--days / 36524); days %= 36524; if (days >= 365) days++; }
    gy += 4 * Math.floor(days / 1461); days %= 1461;
    if (days > 365) { gy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
    var gd = days + 1, len = [31, (gy % 4 === 0 && gy % 100 !== 0) || gy % 400 === 0 ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], m = 0;
    while (m < 12 && gd > len[m]) { gd -= len[m]; m++; }
    return [gy, m + 1, gd];
  }
  /* A date typed as «۱۴۰۵/۱۱/۱۵», "15-11-1405" or "2027-02-04" -> days since 1 January 1970; NaN when there is no such day. */
  function parseDay(v) {
    var p = (ascii(v).match(/\d+/g) || []).map(Number);
    if (p.length === 1 && p[0] > 1e7) p = [Math.floor(p[0] / 1e4), Math.floor(p[0] / 100) % 100, p[0] % 100];
    if (p.length !== 3) return NaN;
    if (p[2] > 1000) p.reverse();
    var y = p[0], m = p[1], d = p[2];
    if (!(m >= 1 && m <= 12 && d >= 1 && d <= 31)) return NaN;
    if (y >= 1800 && y <= 2200) { var u = Date.UTC(y, m - 1, d), b = new Date(u); return b.getUTCMonth() === m - 1 && b.getUTCDate() === d ? u / 864e5 : NaN; }
    if (y < 1200 || y > 1600) return NaN;
    var g = j2g(y, m, d), j = g2j(g[0], g[1], g[2]);
    return j[0] === y && j[1] === m && j[2] === d ? Date.UTC(g[0], g[1] - 1, g[2]) / 864e5 : NaN;
  }
  var SOLAR_EN = ["Farvardin", "Ordibehesht", "Khordad", "Tir", "Mordad", "Shahrivar", "Mehr", "Aban", "Azar", "Dey", "Bahman", "Esfand"];
  /* day number -> {solar: «۱۵ بهمن ۱۴۰۵» / "15 Bahman 1405", world: «۴ فوریه‌ی ۲۰۲۷» / "4 Feb 2027", box: "1405/11/15"} */
  var WORLD_FA = ["ژانویه", "فوریه", "مارس", "آوریل", "مه", "ژوئن", "ژوئیه", "اوت", "سپتامبر", "اکتبر", "نوامبر", "دسامبر"];
  function dayOut(n, en) {
    en = en == null ? EN : en;
    if (!isFinite(n)) return { solar: "—", world: "—", box: "" };
    var t = new Date(n * 864e5), g = [t.getUTCFullYear(), t.getUTCMonth() + 1, t.getUTCDate()], j = g2j(g[0], g[1], g[2]), z = function (x) { return (x < 10 ? "0" : "") + x; };
    return { solar: en ? j[2] + " " + SOLAR_EN[j[1] - 1] + " " + j[0] : faDigits(j[2]) + " " + SOLAR[j[1] - 1] + " " + faDigits(j[0]),
             world: en ? g[2] + " " + MONTH[g[1] - 1] + " " + g[0] : faDigits(g[2]) + " " + WORLD_FA[g[1] - 1] + " " + faDigits(g[0]),
             box: j[0] + "/" + z(j[1]) + "/" + z(j[2]) };
  }
  /* today in Tehran, as a day number */
  function today(ms) { return Math.floor(((ms == null ? Date.now() : ms) + 12600000) / 864e5); }

  // ---------- numbers in words ----------
  var FA_ONE = ["", "یک", "دو", "سه", "چهار", "پنج", "شش", "هفت", "هشت", "نه", "ده", "یازده", "دوازده", "سیزده", "چهارده", "پانزده", "شانزده", "هفده", "هجده", "نوزده"];
  var FA_TEN = ["", "", "بیست", "سی", "چهل", "پنجاه", "شصت", "هفتاد", "هشتاد", "نود"];
  var FA_HUN = ["", "یکصد", "دویست", "سیصد", "چهارصد", "پانصد", "ششصد", "هفتصد", "هشتصد", "نهصد"];
  function fa3(n) {
    var p = [];
    if (n >= 100) { p.push(FA_HUN[Math.floor(n / 100)]); n %= 100; }
    if (n >= 20) { p.push(FA_TEN[Math.floor(n / 10)]); n %= 10; }
    if (n > 0) p.push(FA_ONE[n]);
    return p.join(" و ");
  }
  /* Whole numbers below 10^15, in the formal style used on cheques ("یک هزار", "یکصد"). */
  function wordsFa(n) {
    n = Math.floor(Math.abs(n));
    if (!isFinite(n) || n >= 1e15) return "";
    if (n === 0) return "صفر";
    var p = [];
    var bil = Math.floor(n / 1e9), rest = n - bil * 1e9;
    if (bil > 0) p.push(wordsFa(bil) + " میلیارد");
    var mil = Math.floor(rest / 1e6), th = Math.floor((rest % 1e6) / 1e3), u = rest % 1e3;
    if (mil > 0) p.push(fa3(mil) + " میلیون");
    if (th > 0) p.push(fa3(th) + " هزار");
    if (u > 0) p.push(fa3(u));
    return p.join(" و ");
  }
  var EN_ONE = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"];
  var EN_TEN = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"];
  function en3(n) {
    var p = [];
    if (n >= 100) { p.push(EN_ONE[Math.floor(n / 100)] + " hundred"); n %= 100; }
    if (n >= 20) { p.push(EN_TEN[Math.floor(n / 10)] + (n % 10 ? "-" + EN_ONE[n % 10] : "")); }
    else if (n > 0) p.push(EN_ONE[n]);
    return p.join(" ");
  }
  function wordsEn(n) {
    n = Math.floor(Math.abs(n));
    if (!isFinite(n) || n >= 1e15) return "";
    if (n === 0) return "zero";
    var names = ["", " thousand", " million", " billion", " trillion"], p = [], i = 0;
    while (n > 0) {
      var c = n % 1000;
      if (c) p.unshift(en3(c) + names[i]);
      n = Math.floor(n / 1000); i++;
    }
    return p.join(" ");
  }
  /* A short reading of a large amount: "۲۵ میلیون و ۳۶ هزار" / "25.04 million". */
  function human(n, en) {
    en = en == null ? EN : en;
    n = Math.abs(n);
    if (!isFinite(n) || n < 1000) return "";
    if (en) {
      var u = [[1e12, "trillion"], [1e9, "billion"], [1e6, "million"], [1e3, "thousand"]];
      for (var i = 0; i < u.length; i++) if (n >= u[i][0]) return fmt(n / u[i][0], 2, true) + " " + u[i][1];
      return "";
    }
    n = Math.round(n);
    var p = [], bil = Math.floor(n / 1e9), rest = n - bil * 1e9;
    var mil = Math.floor(rest / 1e6), th = Math.floor((rest % 1e6) / 1e3), un = rest % 1e3;
    if (bil > 0) p.push(fmt(bil, 0, false) + " میلیارد");
    if (mil > 0) p.push(fmt(mil, 0, false) + " میلیون");
    if (th > 0) p.push(fmt(th, 0, false) + " هزار");
    if (un > 0 && bil === 0) p.push(fmt(un, 0, false));
    return p.join(" و ");
  }

  // ---------- the calculations (pure functions; tested in scripts/tools/test_tools.js) ----------
  var CARATS = { "24": 24, "22": 22, "21.6": 21.6, "21": 21, "18": 18, "14": 14 };
  function gold(a) {
    var g = a.w * a.p18 * (a.carat || 18) / 18;
    var wage = g * (a.wagePct || 0) / 100;
    var profit = (g + wage) * (a.profitPct || 0) / 100;
    var vat = (wage + profit) * (a.vatPct || 0) / 100;
    var total = g + wage + profit + vat;
    return { gold: g, wage: wage, profit: profit, vat: vat, total: total, perGram: a.w ? total / a.w : NaN, over: g ? (total - g) / g : NaN, extra: total - g };
  }
  /* Price of a gram of 18k gold implied by the world ounce and the dollar: ounce x dollar / 31.1035 x 0.75 */
  function gold18World(oz, usd) { return oz * usd / OZ * 0.75; }
  var COINS = { emami: 8.133, bahar: 8.133, half: 4.0665, quarter: 2.03325 };
  function coin(a) {
    var metal = a.oz * a.usd * a.weight * COIN_FINE / OZ;
    var intrinsic = metal + (a.mint || 0);
    var bubble = a.market - intrinsic;
    return { metal: metal, intrinsic: intrinsic, bubble: bubble, bubblePct: intrinsic ? bubble / intrinsic : NaN,
             impliedUsd: (a.oz && a.weight) ? (a.market - (a.mint || 0)) * OZ / (a.oz * a.weight * COIN_FINE) : NaN };
  }
  /* Instalment formula of the Central Bank of Iran (the usual annuity): A x r(1+r)^n / ((1+r)^n - 1), r = annual rate / 12 */
  function loan(a) {
    var P = a.P, n = Math.round(a.n), r = (a.rate || 0) / 1200;
    if (!(P > 0) || !(n > 0)) return null;
    var pay = r === 0 ? P / n : P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1);
    var bal = P, years = [], yi = 0, yp = 0, yInt = 0, first = null;
    for (var m = 1; m <= n; m++) {
      var it = bal * r, pr = pay - it;
      if (m === 1) first = { interest: it, principal: pr };
      bal -= pr; yi += it; yp += pr; yInt += it;
      if (m % 12 === 0 || m === n) { years.push({ year: Math.ceil(m / 12), months: m % 12 === 0 ? 12 : m % 12, principal: yp, interest: yi, balance: Math.max(0, bal) }); yi = 0; yp = 0; }
    }
    return { pay: pay, total: pay * n, interest: pay * n - P, first: first, years: years, ratio: (pay * n - P) / P };
  }
  function deposit(a) {
    var P = a.P, n = a.n, r = (a.rate || 0) / 1200;
    if (!(P > 0) || !(n > 0)) return null;
    var monthly = P * r, out = { monthly: monthly };
    if (a.mode === "compound") { out.final = P * Math.pow(1 + r, n); out.profit = out.final - P; }
    else { out.profit = monthly * n; out.final = P + out.profit; }
    out.eff = a.mode === "compound" ? Math.pow(1 + r, 12) - 1 : (a.rate || 0) / 100;
    out.nominal = out.profit / P;
    if (a.infl != null && isFinite(a.infl)) {
      out.real = (1 + out.nominal) / Math.pow(1 + a.infl / 100, n / 12) - 1;
      out.realValue = out.final / Math.pow(1 + a.infl / 100, n / 12);
    }
    return out;
  }
  /* perM: monthly rent, in tomans, that market custom puts on each 1,000,000 tomans of deposit (30,000 = 3% a month) */
  function rent(a) {
    var k = (a.perM || 0) / 1e6;
    if (!(k > 0)) return null;
    var o = { fullDep: a.dep + a.rent / k, fullRent: a.rent + a.dep * k };
    if (a.mode === "rent") { o.newRent = a.target; o.newDep = a.dep + (a.rent - a.target) / k; }
    else { o.newDep = a.target; o.newRent = a.rent + (a.dep - a.target) * k; }
    o.ok = o.newDep >= 0 && o.newRent >= 0;
    return o;
  }
  /* Salary tax, 1405 budget law: monthly brackets in tomans [upper limit, rate] */
  var TAX_1405 = [[40e6, 0], [80e6, 0.10], [100e6, 0.15], [120e6, 0.20], [140e6, 0.25], [Infinity, 0.30]];
  function tax(income, table) {
    table = table || TAX_1405;
    var rows = [], lo = 0, total = 0;
    for (var i = 0; i < table.length; i++) {
      var hi = table[i][0], part = Math.max(0, Math.min(income, hi) - lo), t = part * table[i][1];
      rows.push({ lo: lo, hi: hi, rate: table[i][1], base: part, tax: t });
      total += t; lo = hi;
    }
    return { tax: total, net: income - total, eff: income ? total / income : 0, rows: rows };
  }
  /* rows: [{price, qty}] */
  function average(rows, cur) {
    var q = 0, c = 0;
    rows.forEach(function (r) { if (r.price > 0 && r.qty > 0) { q += r.qty; c += r.qty * r.price; } });
    if (!(q > 0)) return null;
    var o = { qty: q, cost: c, avg: c / q };
    if (cur > 0) { o.value = q * cur; o.pl = o.value - c; o.plPct = o.pl / c; }
    return o;
  }
  function profitLoss(a) {
    var fb = (a.feeBuy || 0) / 100, fs = (a.feeSell || 0) / 100;
    var cost = a.buy * a.qty, proceeds = a.sell * a.qty;
    var fees = cost * fb + proceeds * fs;
    var net = proceeds - cost - fees, paid = cost * (1 + fb);
    return { cost: cost, proceeds: proceeds, fees: fees, net: net, pct: paid ? net / paid : NaN, breakeven: a.buy * (1 + fb) / (1 - fs) };
  }
  function recover(lossPct) { var l = lossPct / 100; return l >= 1 ? Infinity : l / (1 - l); }
  function position(a) {
    var riskAmt = a.capital * a.riskPct / 100, per = Math.abs(a.entry - a.stop);
    if (!(per > 0)) return null;
    var qty = riskAmt / per;
    return { riskAmt: riskAmt, qty: qty, value: qty * a.entry, share: a.capital ? qty * a.entry / a.capital : NaN, stopPct: per / a.entry };
  }
  /* Landed cost of an import. Goods are paid for at buyRate; customs values them at customsRate. */
  function landed(a) {
    var goods = a.unit * a.qty, cif = goods + (a.freight || 0) + (a.insurance || 0);
    var paid = cif * a.buyRate, cv = cif * (a.customsRate || a.buyRate);
    var duty = cv * (a.dutyPct || 0) / 100, vat = (cv + duty) * (a.vatPct || 0) / 100;
    var total = paid + duty + vat + (a.other || 0);
    var per = a.qty ? total / a.qty : NaN;
    return { goods: goods, cif: cif, paid: paid, customsValue: cv, duty: duty, vat: vat, total: total, perUnit: per,
             sale: per * (1 + (a.marginPct || 0) / 100), factor: goods && a.buyRate ? total / (goods * a.buyRate) : NaN };
  }
  function convert(amount, fromT, toT, feePct) { return amount * fromT / toT * (1 - (feePct || 0) / 100); }

  /* Buying power between two readings of the consumer price index. at / to: {index, pos}, pos = the year with its fraction. */
  function inflation(a) {
    var k = a.to.index / a.at.index, years = a.to.pos - a.at.pos;
    if (!(k > 0) || !isFinite(a.amount)) return null;
    return { value: a.amount * k, times: k, growth: k - 1, left: a.amount / k, lost: 1 - 1 / k, years: years, yearly: years > 0 ? Math.pow(k, 1 / years) - 1 : NaN };
  }
  /* Labour Code pay in 1405 (tomans): daily minimum wage, monthly allowances set by the Supreme Labour Council, insurance shares and ceiling,
     and the part of the new-year bonus free of tax (a twelfth of the yearly salary-tax exemption). Change these every spring. */
  var LABOUR = { year: 1405, days: 365, day: 554185, housing: 3000000, food: 2200000, married: 500000, seniority: 500000, hours: 7.33,
                 worker: 0.07, employer: 0.23, ceiling: 7, bonusFree: 40000000 };
  /* One month's pay slip. base and seniority are for a 30-day month. */
  function payslip(a) {
    var K = LABOUR, days = a.days, part = Math.min(1, days / 30);
    if (!(a.base > 0) || !(days > 0)) return null;
    var hour = (a.base + (a.seniority || 0)) / 30 / K.hours, wage = a.base / 30 * days, sen = (a.seniority || 0) / 30 * days;
    var o = { hour: hour, wage: wage, seniority: sen, housing: K.housing * part, food: K.food * part, married: a.married ? K.married * part : 0,
              children: (a.children || 0) * 3 * K.day * part, overtime: (a.overtime || 0) * hour * 1.4, night: (a.night || 0) * hour * 0.35,
              friday: (a.friday || 0) * hour * 0.4, shift: (wage + sen) * (a.shift || 0) / 100, other: a.other || 0 };
    o.extra = o.overtime + o.night + o.friday + o.shift;
    o.allow = o.housing + o.food + o.married + o.children;
    o.insurable = wage + sen + o.housing + o.food + o.married + o.extra + o.other;   // the child allowance carries no insurance
    o.gross = o.insurable + o.children;
    var based = Math.min(o.insurable, K.ceiling * K.day * days);
    o.insurance = based * K.worker;
    o.tax = tax(o.gross - o.insurance).tax;
    o.net = o.gross - o.insurance - o.tax;
    o.employer = o.gross + based * K.employer;
    return o;
  }
  /* New-year bonus (60 days' wage, at most 90 days of the minimum wage), severance (30 days' last wage a year) and unused leave */
  function yearEnd(a) {
    var K = LABOUR, daily = a.wage / 30, part = Math.min(1, Math.max(0, a.days / K.days));
    if (!(a.wage > 0)) return null;
    var full = 60 * daily, cap = 90 * K.day, o = { daily: daily, bonus: Math.min(full, cap) * part, capped: full > cap, cap: cap, floor: 60 * K.day };
    o.taxable = Math.max(0, o.bonus - K.bonusFree);
    o.severance = 30 * daily * (a.years || 0);
    o.leave = daily * (a.leave || 0);
    o.total = o.bonus + o.severance + o.leave;
    return o;
  }
  /* Average due date of several cheques, weighted by their amounts. rows: [{amount, day}], base: the day counting starts from. */
  function averageDay(rows, base, monthly) {
    var sum = 0, w = 0, now = 0, first = Infinity, last = -Infinity, r = (monthly || 0) / 100;
    rows.forEach(function (x) {
      if (!(x.amount > 0) || !isFinite(x.day)) return;
      var d = x.day - base;
      sum += x.amount; w += x.amount * d; now += x.amount / Math.pow(1 + r, d / 30);
      first = Math.min(first, x.day); last = Math.max(last, x.day);
    });
    if (!(sum > 0)) return null;
    return { total: sum, days: w / sum, day: base + Math.round(w / sum), now: now, first: first, last: last };
  }
  /* The rate hidden in buying by instalments: the monthly rate at which the instalments are worth the cash price minus the down payment. */
  function instalments(a) {
    var owed = a.cash - (a.down || 0), n = Math.round(a.n), A = a.pay;
    if (!(owed > 0) || !(n > 0) || !(A > 0)) return null;
    var total = (a.down || 0) + A * n, o = { owed: owed, total: total, extra: total - a.cash, extraPct: (total - a.cash) / a.cash };
    if (A * n <= owed) { o.monthly = 0; o.cheap = A * n < owed; }
    else {
      var worth = function (i) { return A * (1 - Math.pow(1 + i, -n)) / i; }, lo = 1e-9, hi = 1;
      while (worth(hi) > owed && hi < 1e6) hi *= 2;
      for (var k = 0; k < 200; k++) { var m = (lo + hi) / 2; if (worth(m) > owed) lo = m; else hi = m; }
      o.monthly = (lo + hi) / 2;
    }
    o.nominal = o.monthly * 12; o.yearly = Math.pow(1 + o.monthly, 12) - 1;
    return o;
  }
  /* Gold weights in grams; the quote («مظنه») is the price of one mesghal of 705 gold. */
  var MESGHAL = 4.6083, WEIGHTS = { g: 1, mesghal: MESGHAL, oz: OZ, sut: 0.001, nokhod: MESGHAL / 24, kg: 1000, tola: 11.6638 };
  var QUOTE = MESGHAL * 705 / 750;   // grams of 18k gold in one quote: 4.3318
  /* How long until savings reach a price that is itself rising. Rates are yearly percentages. */
  function goal(a) {
    var up = Math.pow(1 + (a.priceUp || 0) / 100, 1 / 12), earn = Math.pow(1 + (a.earn || 0) / 100, 1 / 12), price = a.price, have = a.have || 0, m = a.monthly || 0, put = have;
    if (!(price > 0)) return null;
    for (var k = 0; k <= 1200; k++) {
      if (have >= price) return { months: k, price: price, have: have, put: put };
      have = have * earn + m; put += m; price *= up;
      if ((k + 1) % 12 === 0) m *= 1 + (a.saveUp || 0) / 100;
    }
    return { months: Infinity };
  }
  /* the first monthly saving that reaches it in n months */
  function goalNeed(a, n) {
    var earn = Math.pow(1 + (a.earn || 0) / 100, 1 / 12), have = a.have || 0, unit = 0, m = 1;
    for (var k = 0; k < n; k++) { have *= earn; unit = unit * earn + m; if ((k + 1) % 12 === 0) m *= 1 + (a.saveUp || 0) / 100; }
    return Math.max(0, (a.price * Math.pow(1 + (a.priceUp || 0) / 100, n / 12) - have) / unit);
  }
  /* Tehran Stock Exchange: price after a capital increase. cash and bonus are percentages; par value 100 tomans; dps: dividend per share. */
  function capital(a) {
    var c = (a.cash || 0) / 100, b = (a.bonus || 0) / 100, par = 100;
    if (!(a.price > 0) || !(c + b > 0 || a.dps > 0)) return null;
    var after = (a.price - (a.dps || 0) + par * c) / (1 + c + b), q = a.qty || 0;
    return { after: after, right: after - par, change: after / a.price - 1, rights: q * c, bonusQty: q * b, pay: q * c * par,
             before: q * a.price, shares: q * (1 + c + b), value: q * (1 + c + b) * after, dividend: q * (a.dps || 0), worth: q * c * (after - par) };
  }
  /* A security with no coupon (Islamic Treasury bills): yield to maturity */
  function maturity(a) {
    var paid = a.price * (1 + (a.fee || 0) / 100);
    if (!(paid > 0) || !(a.days > 0) || !(a.face > 0)) return null;
    var k = a.face / paid;
    return { paid: paid, total: k - 1, simple: (k - 1) * 365 / a.days, yearly: Math.pow(k, 365 / a.days) - 1, qty: a.sum ? Math.floor(a.sum / paid) : 0 };
  }
  /* What an offer to send money really delivers, against the market rate */
  function transfer(a) {
    var got = Math.max(0, a.amount - (a.fixed || 0)) * (1 - (a.pct || 0) / 100) * a.rate, fair = a.amount * a.market;
    return { got: got, cost: fair - got, costPct: fair ? (fair - got) / fair : NaN, real: got / a.amount };
  }

  /* market/latest.json -> the value of one unit of each thing, in tomans */
  function rates(d) {
    var ir = d.iran || {}, g = d.global || {}, fx = d.forex || {};
    function t(k) { return ir[k] && ir[k].value_toman > 0 ? ir[k].value_toman : NaN; }
    function f(k) { return fx[k] && fx[k].value > 0 ? fx[k].value : NaN; }
    function gl(k) { return g[k] && g[k].value > 0 ? g[k].value : NaN; }
    var usd = t("usd");
    return {
      IRT: 1, IRR: 0.1, USD: usd, EUR: t("eur"), AED: t("aed"), CNY: t("cny"),
      GBP: usd * f("GBP/USD"), TRY: usd / f("USD/TRY"), JPY: usd / f("USD/JPY"), CHF: usd / f("USD/CHF"),
      BTC: usd * gl("btc"), G18: t("gold18_gram"), COIN: t("coin_emami"),
      oz: gl("gold"), btcUsd: gl("btc"),
      quoted: ir.usd && ir.usd.quoted_at || "", fetched: d.fetched_utc || ""
    };
  }

  var API = { parse: parse, fmt: fmt, pct: pct, faDigits: faDigits, wordsFa: wordsFa, wordsEn: wordsEn, human: human, gold: gold, gold18World: gold18World,
              coin: coin, COINS: COINS, g2j: g2j, when: when, loan: loan, deposit: deposit, rent: rent, tax: tax, TAX_1405: TAX_1405, average: average, profitLoss: profitLoss,
              recover: recover, position: position, landed: landed, convert: convert, rates: rates,
              j2g: j2g, parseDay: parseDay, dayOut: dayOut, today: today, inflation: inflation, LABOUR: LABOUR, payslip: payslip, yearEnd: yearEnd, averageDay: averageDay,
              instalments: instalments, WEIGHTS: WEIGHTS, QUOTE: QUOTE, goal: goal, goalNeed: goalNeed, capital: capital, maturity: maturity, transfer: transfer };
  if (typeof module !== "undefined" && module.exports) { module.exports = API; }
  root.DitomanTools = API;
  if (!doc) return;

  // ---------- page side ----------
  var L = function (fa, en) { return EN ? en : fa; };
  var TOMAN = L("تومان", "tomans");
  function T(n, d) { return isFinite(n) ? fmt(n, d || 0) + " " + TOMAN : "—"; }
  function qsa(el, s) { return [].slice.call(el.querySelectorAll(s)); }

  var UNITS = [
    ["IRT", "تومان", "Toman", 0], ["IRR", "ریال", "Rial", 0], ["USD", "دلار آمریکا", "US dollar", 2], ["EUR", "یورو", "Euro", 2],
    ["GBP", "پوند انگلیس", "British pound", 2], ["AED", "درهم امارات", "UAE dirham", 2], ["TRY", "لیر ترکیه", "Turkish lira", 2],
    ["CNY", "یوان چین", "Chinese yuan", 2], ["CHF", "فرانک سوئیس", "Swiss franc", 2], ["JPY", "ین ژاپن", "Japanese yen", 0],
    ["USDT", "تتر", "Tether (USDT)", 2], ["BTC", "بیت‌کوین", "Bitcoin", 6], ["G18", "گرم طلای ۱۸ عیار", "Gram of 18k gold", 3], ["COIN", "سکه‌ی امامی", "Emami gold coin", 3]
  ];
  var OPTS = {
    unit: UNITS.map(function (u) { return [u[0], u[1], u[2]]; }),
    carat: [["18", "۱۸ عیار (۷۵۰)", "18k (750)"], ["24", "۲۴ عیار (شمش)", "24k (bullion)"], ["22", "۲۲ عیار", "22k"], ["21.6", "۲۱٫۶ عیار (۹۰۰)", "21.6k (900)"], ["21", "۲۱ عیار", "21k"], ["14", "۱۴ عیار", "14k"]],
    coin: [["emami", "سکه‌ی امامی (طرح جدید)", "Emami coin (new design)"], ["bahar", "سکه‌ی بهار آزادی (طرح قدیم)", "Bahar Azadi coin (old design)"], ["half", "نیم‌سکه", "Half coin"], ["quarter", "ربع‌سکه", "Quarter coin"]],
    rcur: [["USD", "دلار آمریکا", "US dollar"], ["EUR", "یورو", "Euro"], ["GBP", "پوند انگلیس", "British pound"], ["AED", "درهم امارات", "UAE dirham"], ["TRY", "لیر ترکیه", "Turkish lira"], ["CHF", "فرانک سوئیس", "Swiss franc"]],
    weight: [["g", "گرم", "Gram"], ["mesghal", "مثقال", "Mesghal (4.6083 g)"], ["oz", "اونس (تروا)", "Troy ounce"], ["sut", "سوت (میلی‌گرم)", "Sut (milligram)"], ["nokhod", "نخود", "Nokhod (1/24 mesghal)"], ["tola", "توله", "Tola"], ["kg", "کیلوگرم", "Kilogram"]],
    shift: [["0", "نوبت‌کاری ندارم", "No shift work"], ["10", "صبح و عصر (۱۰٪)", "Morning and evening (10%)"], ["15", "صبح، عصر و شب (۱۵٪)", "Morning, evening and night (15%)"], ["22.5", "صبح و شب، یا عصر و شب (۲۲٫۵٪)", "Morning and night, or evening and night (22.5%)"]],
    cur: [["USD", "دلار آمریکا", "US dollar"], ["CNY", "یوان چین", "Chinese yuan"], ["EUR", "یورو", "Euro"], ["AED", "درهم امارات", "UAE dirham"], ["TRY", "لیر ترکیه", "Turkish lira"]]
  };
  function fill(el) {
    qsa(el, "select[data-set]").forEach(function (s) {
      var def = s.getAttribute("data-def");
      s.innerHTML = OPTS[s.getAttribute("data-set")].map(function (o) { return '<option value="' + o[0] + '"' + (o[0] === def ? " selected" : "") + ">" + (EN ? o[2] : o[1]) + "</option>"; }).join("");
    });
  }

  /* Typed numbers are grouped as you type (۱۲٬۳۴۵), with Persian digits on the Persian page; the caret stays where it was. */
  function shown(n, d) {
    if (!isFinite(n)) return "";
    var s = Number(n).toLocaleString("en-US", { maximumFractionDigits: d == null ? 6 : d });
    return EN ? s : faDigits(s).replace(/,/g, "٬").replace(/\./g, "٫");
  }
  function regroup(inp) {
    var v = inp.value, caret = inp.selectionStart == null ? v.length : inp.selectionStart;
    var sig = ascii(v.slice(0, caret)).replace(/[٫\/]/g, ".").replace(/[^0-9.]/g, "").length;
    var s = ascii(v).replace(/[٫\/]/g, ".").replace(/[^0-9.]/g, "");
    var i = s.indexOf(".");
    if (i >= 0) s = s.slice(0, i + 1) + s.slice(i + 1).replace(/\./g, "");
    var a = i >= 0 ? s.slice(0, i) : s, b = i >= 0 ? s.slice(i) : "";
    a = a.replace(/^0+(?=\d)/, "").replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    var out = a + b;
    if (!EN) out = faDigits(out).replace(/,/g, "٬").replace(/\./g, "٫");
    if (out === v) return;
    inp.value = out;
    var pos = 0, seen = 0;
    while (pos < out.length && seen < sig) { if (/[0-9۰-۹.٫]/.test(out[pos])) seen++; pos++; }
    try { inp.setSelectionRange(pos, pos); } catch (e) {}
  }
  function setIn(inp, n, d) { if (inp) inp.value = shown(n, d); }
  function vals(el) {
    var o = {};
    qsa(el, "[data-k]").forEach(function (i) {
      var k = i.getAttribute("data-k");
      if (i.type === "radio") { if (i.checked) o[k] = i.value; }
      else if (i.tagName === "SELECT") o[k] = i.value;
      else if (i.classList.contains("ft-d")) o[k] = parseDay(i.value);
      else o[k] = parse(i.value);
    });
    return o;
  }
  function put(el, o) {
    Object.keys(o).forEach(function (k) {
      qsa(el, '[data-o="' + k + '"]').forEach(function (n) {
        var v = o[k];
        if (v && typeof v === "object") { n.textContent = v.t; n.setAttribute("data-tone", v.tone || ""); if (v.html) n.innerHTML = v.html; }
        else n.textContent = v == null ? "—" : v;
      });
    });
  }
  function show(el, sel, on) { qsa(el, sel).forEach(function (n) { n.hidden = !on; }); }
  function inp(el, k) { return el.querySelector('[data-k="' + k + '"]:not([type="radio"])'); }
  /* A rate the page filled in is replaced when fresher data comes; one the reader typed is left alone. */
  function auto(el, k, n, d) {
    var i = inp(el, k);
    if (!i || !isFinite(n) || (i.value !== "" && i.getAttribute("data-auto") !== "1")) return;
    setIn(i, n, d); i.setAttribute("data-auto", "1");
  }
  function mount(el, compute) {
    fill(el);
    var run = function () { try { put(el, compute(vals(el), el) || {}); } catch (e) { if (root.console) console.error(e); } };
    el.addEventListener("input", function (e) {
      var t = e.target;
      if (t.classList && t.classList.contains("ft-n")) { t.removeAttribute("data-auto"); regroup(t); }
      if (!EN && t.classList && t.classList.contains("ft-d") && /\d/.test(t.value)) { var at = t.selectionStart; t.value = faDigits(t.value); try { t.setSelectionRange(at, at); } catch (x) {} }
      run();
    });
    el.addEventListener("change", run);
    qsa(el, "input.ft-n").forEach(regroup);
    run();
    return run;
  }
  function tone(n) { return n > 0 ? "up" : n < 0 ? "down" : ""; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  // ---------- market rates ----------
  var RATES = null, waiting = [];
  function stamp(r) {
    if (!r) return L("نرخ روز در دسترس نبود؛ نرخ را خودتان وارد کنید.", "Today's rates could not be loaded; enter the rate yourself.");
    var at = when(r.quoted) || when(r.fetched);
    return L("نرخ بازار آزاد تهران، " + at + " · منبع: شبکه‌ی اطلاع‌رسانی طلا و ارز (TGJU) و بازارهای جهانی", "Tehran open-market rates, " + at + " · Source: TGJU and world markets");
  }
  function withRates(fn) {
    if (RATES !== null) { fn(RATES || null); return; }
    waiting.push(fn);
    if (waiting.length > 1) return;
    var done = function (r) { RATES = r || false; waiting.splice(0).forEach(function (f) { f(r); }); qsa(doc, "[data-rates-stamp]").forEach(function (n) { n.textContent = stamp(r); }); };
    var pre = root.DITOMAN_RATES;   // a snapshot can be handed to the page (used by the offline preview)
    if (pre) { done(rates(pre)); return; }
    fetch("market/latest.json", { cache: "no-cache" }).then(function (x) { return x.json(); }).then(function (d) { done(rates(d)); }).catch(function () { done(null); });
  }
  /* the last daily price of a series: fn(value, "YYYY-MM-DD") */
  function lastOf(key, fn) {
    var pre = root.DITOMAN_SERIES && root.DITOMAN_SERIES[key];
    if (pre) { fn(pre[1], pre[0]); return; }
    fetch("market/series/" + key + ".json").then(function (x) { return x.json(); }).then(function (d) { var a = d.data || [], z = a[a.length - 1]; if (z) fn(z[1], z[0]); else fn(NaN, ""); }).catch(function () { fn(NaN, ""); });
  }

  // ---------- the tools ----------
  var TOOLS = {};

  TOOLS.fx = function (el) {
    var R = { IRT: 1, IRR: 0.1 }, usdtDay = "";
    var unit = function (k) { return UNITS.filter(function (u) { return u[0] === k; })[0]; };
    var run = mount(el, function (v) {
      var a = unit(v.from), b = unit(v.to), fa = R[v.from], fb = R[v.to];
      var rate = fa / fb, typed = inp(el, "rate"), custom = typed && typed.getAttribute("data-auto") !== "1" && isFinite(v.rate);
      // the box shows today's rate until the reader types one; while they are typing in it, it is left alone
      if (!custom && typed && isFinite(rate) && doc.activeElement !== typed) { setIn(typed, rate, rate < 1 ? 8 : 4); typed.setAttribute("data-auto", "1"); }
      if (custom) rate = v.rate;
      var res = v.amount * rate * (1 - (isFinite(v.fee) ? v.fee : 0) / 100);
      var nameA = EN ? a[2] : a[1], nameB = EN ? b[2] : b[1];
      var list = UNITS.filter(function (u) { return u[0] !== v.from && isFinite(R[u[0]]) && ["IRT", "USD", "EUR", "GBP", "AED", "TRY", "CNY", "USDT", "G18"].indexOf(u[0]) >= 0; })
        .map(function (u) { var x = v.amount * fa / R[u[0]]; return "<div><dt>" + esc(EN ? u[2] : u[1]) + "</dt><dd>" + (isFinite(x) ? fmt(x, x < 10 ? 4 : u[3]) : "—") + "</dd></div>"; }).join("");
      return {
        res: isFinite(res) ? fmt(res, res < 10 ? 6 : b[3]) + " " + nameB : "—",
        resH: b[0] === "IRT" || b[0] === "IRR" ? human(res) + (human(res) ? " " + nameB : "") : "",
        line: isFinite(rate) ? L("هر ۱ " + nameA + " = " + fmt(rate, rate < 1 ? 8 : 2) + " " + nameB, "1 " + nameA + " = " + fmt(rate, rate < 1 ? 8 : 2) + " " + nameB) : L("برای این واحد نرخ روز نداریم؛ نرخ را در کادر «نرخ تبدیل» وارد کنید.", "No rate for this unit today; type one in the rate box."),
        day: usdtDay && !custom && (v.from === "USDT" || v.to === "USDT") ? L("نرخ تتر، آخرین نرخ روزانه‌ی ثبت‌شده است: " + usdtDay, "Tether is at its last recorded daily price: " + usdtDay) : "",
        feeAmt: isFinite(v.fee) && v.fee > 0 && isFinite(res) ? fmt(v.amount * rate * v.fee / 100, b[3]) + " " + nameB : "—",
        all: { t: "", html: list }
      };
    });
    inp(el, "rate").addEventListener("blur", run);
    var sw = el.querySelector("[data-swap]");
    if (sw) sw.addEventListener("click", function () {
      var f = inp(el, "from"), t = inp(el, "to"), x = f.value; f.value = t.value; t.value = x;
      var r = inp(el, "rate"); if (r) { r.value = ""; r.setAttribute("data-auto", "1"); }
      run();
    });
    qsa(el, 'select[data-k="from"], select[data-k="to"]').forEach(function (s) { s.addEventListener("change", function () { var r = inp(el, "rate"); if (r) { r.value = ""; r.setAttribute("data-auto", "1"); } run(); }); });
    withRates(function (r) { if (!r) return; UNITS.forEach(function (u) { if (isFinite(r[u[0]])) R[u[0]] = r[u[0]]; }); run(); lastOf("usdt", function (x, day) { if (isFinite(x)) { R.USDT = x; usdtDay = when(day); run(); } }); });
  };

  TOOLS.gold = function (el) {
    var world = NaN;
    var run = mount(el, function (v) {
      var g = gold({ w: v.w, p18: v.p18, carat: parseFloat(v.carat), wagePct: v.wage, profitPct: v.profit, vatPct: v.vat });
      var prem = isFinite(world) && v.p18 > 0 ? v.p18 / world - 1 : NaN;
      return {
        total: T(g.total), totalH: human(g.total) ? human(g.total) + " " + TOMAN : "", gold: T(g.gold), wage: T(g.wage), profit: T(g.profit), vat: T(g.vat),
        perGram: T(g.perGram), extra: T(g.extra), over: pct(g.over), resale: T(g.gold),
        world: isFinite(world) ? T(world) : "—",
        prem: isFinite(prem) ? (prem > 0 ? "+" : "") + pct(prem) : "—"
      };
    });
    withRates(function (r) { if (!r) return; auto(el, "p18", r.G18, 0); world = gold18World(r.oz, r.USD); run(); });
  };

  TOOLS.coin = function (el) {
    var market = {}, days = {};
    var run = mount(el, function (v) {
      var c = coin({ oz: v.oz, usd: v.usd, weight: COINS[v.type], mint: isFinite(v.mint) ? v.mint : 0, market: v.market });
      var word = !isFinite(c.bubble) ? "" : c.bubble > 0 ? L("حباب مثبت: قیمت بازار بالاتر از ارزش طلای سکه است.", "Positive premium: the market price is above the value of the gold in the coin.")
        : c.bubble < 0 ? L("حباب منفی: قیمت بازار پایین‌تر از ارزش طلای سکه است.", "Negative premium: the market price is below the value of the gold in the coin.") : "";
      return {
        bubble: T(c.bubble), bubbleH: human(c.bubble) ? human(c.bubble) + " " + TOMAN : "", bubblePct: pct(c.bubblePct),
        intrinsic: T(c.intrinsic), marketOut: T(v.market), implied: T(c.impliedUsd), weight: fmt(COINS[v.type], 3) + " " + L("گرم", "g"),
        pure: fmt(COINS[v.type] * COIN_FINE, 3) + " " + L("گرم", "g"), word: word,
        day: days[v.type] && inp(el, "market").getAttribute("data-auto") === "1" ? L("آخرین نرخ روزانه‌ی ثبت‌شده: " + days[v.type], "Last recorded daily price: " + days[v.type]) : ""
      };
    });
    var setMarket = function () {
      var t = inp(el, "type").value, m = market[t], i = inp(el, "market");
      if (i && (i.value === "" || i.getAttribute("data-auto") === "1")) { if (isFinite(m)) { setIn(i, m, 0); i.setAttribute("data-auto", "1"); } else if (t !== "emami") { i.value = ""; i.setAttribute("data-auto", "1"); } }
      show(el, "[data-bahar-note]", t === "bahar");
      run();
    };
    inp(el, "type").addEventListener("change", setMarket);
    withRates(function (r) {
      if (!r) return;
      auto(el, "oz", r.oz, 2); auto(el, "usd", r.USD, 0); market.emami = r.COIN; setMarket();
      lastOf("coin_half", function (x, day) { market.half = x; days.half = when(day); setMarket(); });
      lastOf("coin_quarter", function (x, day) { market.quarter = x; days.quarter = when(day); setMarket(); });
    });
  };

  TOOLS.loan = function (el) {
    mount(el, function (v) {
      var n = v.unit === "year" ? v.term * 12 : v.term, r = loan({ P: v.P, rate: v.rate, n: n });
      if (!r) return { pay: "—", payH: "", total: "—", interest: "—", ratio: "—", firstI: "—", firstP: "—", table: { t: "", html: "" } };
      var rows = r.years.map(function (y) {
        return "<tr><td>" + fmt(y.year) + "</td><td>" + fmt(y.principal) + "</td><td>" + fmt(y.interest) + "</td><td>" + fmt(y.balance) + "</td></tr>";
      }).join("");
      return { pay: T(r.pay), payH: human(r.pay) ? human(r.pay) + " " + TOMAN : "", total: T(r.total), interest: T(r.interest), ratio: pct(r.ratio),
               firstI: T(r.first.interest), firstP: T(r.first.principal), table: { t: "", html: rows } };
    });
  };

  TOOLS.dep = function (el) {
    mount(el, function (v) {
      var r = deposit({ P: v.P, rate: v.rate, n: v.n, mode: v.mode, infl: v.infl });
      show(el, "[data-real]", !!r && isFinite(v.infl));
      if (!r) return { monthly: "—", monthlyH: "", profit: "—", final: "—", eff: "—", real: "—", realValue: "—" };
      return { monthly: T(r.monthly), monthlyH: human(r.monthly) ? human(r.monthly) + " " + TOMAN : "", profit: T(r.profit), final: T(r.final), eff: pct(r.eff, 2),
               real: r.real == null ? "—" : { t: pct(r.real), tone: tone(r.real) }, realValue: r.realValue == null ? "—" : T(r.realValue) };
    });
  };

  TOOLS.rent = function (el) {
    mount(el, function (v) {
      var byRent = v.mode === "rent";
      show(el, "[data-m-dep]", !byRent); show(el, "[data-m-rent]", byRent);
      var r = rent({ dep: v.dep || 0, rent: v.rent || 0, perM: v.perM, mode: v.mode, target: byRent ? v.tRent : v.tDep });
      if (!r) return { main: "—", mainH: "", fullDep: "—", fullRent: "—", note: "" };
      var x = byRent ? r.newDep : r.newRent, okX = isFinite(x);
      var note = !okX ? "" : !r.ok ? L("این ترکیب ممکن نیست: با این نرخ، حداکثر رهن (رهن کامل) " + T(r.fullDep) + " و حداکثر اجاره (اجاره‌ی کامل) " + T(r.fullRent) + " است.",
        "This mix is not possible: at this rate the largest deposit (no rent) is " + T(r.fullDep) + " and the highest rent (no deposit) is " + T(r.fullRent) + ".") : "";
      return { main: okX && r.ok ? T(x) : "—", mainH: okX && r.ok && human(x) ? human(x) + " " + TOMAN : "", fullDep: T(r.fullDep), fullRent: T(r.fullRent), note: note,
               ratePct: pct(v.perM / 1e6, 2) };
    });
  };

  TOOLS.tax = function (el) {
    mount(el, function (v) {
      var inc = v.income;
      if (!(inc >= 0)) return { tax: "—", taxH: "", net: "—", eff: "—", yearTax: "—", table: { t: "", html: "" } };
      var r = tax(inc), M = L("میلیون", "m");
      var rows = r.rows.map(function (b) {
        var range = b.hi === Infinity ? L("بیش از " + fmt(b.lo / 1e6) + " " + M, "Above " + fmt(b.lo / 1e6) + M) : (b.lo === 0 ? L("تا " + fmt(b.hi / 1e6) + " " + M, "Up to " + fmt(b.hi / 1e6) + M) : fmt(b.lo / 1e6) + L(" تا ", " to ") + fmt(b.hi / 1e6) + (EN ? M : " " + M));
        return "<tr" + (b.base > 0 ? ' class="on"' : "") + "><td>" + range + "</td><td>" + (b.rate ? pct(b.rate, 0) : L("معاف", "Exempt")) + "</td><td>" + fmt(b.base) + "</td><td>" + fmt(b.tax) + "</td></tr>";
      }).join("");
      return { tax: T(r.tax), taxH: human(r.tax) ? human(r.tax) + " " + TOMAN : "", net: T(r.net), eff: pct(r.eff, 2), yearTax: T(r.tax * 12), table: { t: "", html: rows } };
    });
  };

  TOOLS.avg = function (el) {
    var body = el.querySelector("[data-rows]"), tpl = body.querySelector("[data-row]").cloneNode(true);
    var run = mount(el, function (v) {
      var byAmt = v.kind === "amount";
      qsa(el, "[data-h-qty]").forEach(function (n) { n.hidden = byAmt; }); qsa(el, "[data-h-amt]").forEach(function (n) { n.hidden = !byAmt; });
      var rows = qsa(body, "[data-row]").map(function (r) {
        var p = parse(r.querySelector("[data-rp]").value), x = parse(r.querySelector("[data-rx]").value);
        return { price: p, qty: byAmt ? x / p : x };
      });
      var a = average(rows, v.cur);
      if (!a) return { avg: "—", qty: "—", cost: "—", value: "—", pl: "—", plPct: "—" };
      return { avg: fmt(a.avg, a.avg < 100 ? 4 : 0), qty: fmt(a.qty, 6), cost: fmt(a.cost, 0), value: a.value == null ? "—" : fmt(a.value, 0),
               pl: a.pl == null ? "—" : { t: fmt(a.pl, 0), tone: tone(a.pl) }, plPct: a.plPct == null ? "—" : { t: pct(a.plPct, 2), tone: tone(a.pl) } };
    });
    el.querySelector("[data-add]").addEventListener("click", function () {
      var r = tpl.cloneNode(true); qsa(r, "input").forEach(function (i) { i.value = ""; }); body.appendChild(r); r.querySelector("input").focus(); run();
    });
    body.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-del]") : null;
      if (b && qsa(body, "[data-row]").length > 1) { b.closest("[data-row]").remove(); run(); }
    });
  };

  TOOLS.pl = function (el) {
    mount(el, function (v) {
      var r = profitLoss({ buy: v.buy, sell: v.sell, qty: v.qty, feeBuy: isFinite(v.feeBuy) ? v.feeBuy : 0, feeSell: isFinite(v.feeSell) ? v.feeSell : 0 });
      return { net: isFinite(r.net) ? { t: fmt(r.net, Math.abs(r.net) < 100 ? 2 : 0), tone: tone(r.net) } : "—", pct: isFinite(r.pct) ? { t: pct(r.pct, 2), tone: tone(r.net) } : "—",
               fees: isFinite(r.fees) ? fmt(r.fees, r.fees < 100 ? 2 : 0) : "—", cost: isFinite(r.cost) ? fmt(r.cost, 0) : "—", proceeds: isFinite(r.proceeds) ? fmt(r.proceeds, 0) : "—",
               breakeven: isFinite(r.breakeven) ? fmt(r.breakeven, r.breakeven < 100 ? 4 : 0) : "—" };
    });
  };

  TOOLS.risk = function (el) {
    mount(el, function (v) {
      var r = position({ capital: v.capital, riskPct: v.risk, entry: v.entry, stop: v.stop }), need = recover(v.loss);
      var o = { need: isFinite(need) && isFinite(v.loss) ? pct(need, 1) : "—" };
      if (!r || !isFinite(r.qty)) { o.qty = "—"; o.value = "—"; o.riskAmt = "—"; o.share = "—"; o.stopPct = "—"; return o; }
      o.qty = fmt(r.qty, r.qty < 100 ? 6 : 2); o.value = fmt(r.value, 0); o.riskAmt = fmt(r.riskAmt, 0); o.share = pct(r.share, 1); o.stopPct = pct(r.stopPct, 2);
      return o;
    });
  };

  TOOLS.words = function (el) {
    mount(el, function (v) {
      var n = v.n, rial = v.unit === "rial";
      if (!(n >= 0) || n >= 1e15) return { fa: "—", en: "—", other: "—", figure: "—" };
      n = Math.floor(n);
      var toman = rial ? n / 10 : n, rl = rial ? n : n * 10;
      return {
        fa: wordsFa(n) + (rial ? " ریال" : " تومان"),
        en: wordsEn(n) + (rial ? " rials" : " tomans"),
        other: rial ? L(fmt(toman, 1) + " تومان", fmt(toman, 1) + " tomans") : L(fmt(rl) + " ریال", fmt(rl) + " rials"),
        otherW: rial ? (toman === Math.floor(toman) ? wordsFa(toman) + " تومان" : "") : wordsFa(rl) + " ریال",
        figure: fmt(n) + " " + (rial ? L("ریال", "rials") : TOMAN)
      };
    });
    qsa(el, "[data-copy]").forEach(function (b) {
      b.addEventListener("click", function () {
        var t = el.querySelector('[data-o="' + b.getAttribute("data-copy") + '"]').textContent;
        var ok = function () { var o = b.textContent; b.textContent = L("کپی شد", "Copied"); setTimeout(function () { b.textContent = o; }, 1500); };
        if (root.navigator && navigator.clipboard) navigator.clipboard.writeText(t).then(ok, function () {});
      });
    });
  };

  TOOLS.imp = function (el) {
    var R = null;
    var run = mount(el, function (v) {
      var z = function (x) { return isFinite(x) ? x : 0; };
      var r = landed({ unit: v.unit, qty: v.qty, freight: z(v.freight), insurance: z(v.insurance), buyRate: v.buyRate, customsRate: isFinite(v.customsRate) ? v.customsRate : v.buyRate,
                       dutyPct: z(v.duty), vatPct: z(v.vat), other: z(v.other), marginPct: z(v.margin) });
      return { total: T(r.total), totalH: human(r.total) ? human(r.total) + " " + TOMAN : "", perUnit: T(r.perUnit), sale: T(r.sale), paid: T(r.paid), customsValue: T(r.customsValue),
               duty: T(r.duty), vatAmt: T(r.vat), otherOut: T(z(v.other)), cif: isFinite(r.cif) ? fmt(r.cif, 2) + " " + v.cur : "—", factor: isFinite(r.factor) ? fmt(r.factor, 2) + L(" برابر", "x") : "—" };
    });
    var setRate = function () {
      if (!R) return;
      var c = inp(el, "cur").value, a = inp(el, "buyRate"), b = inp(el, "customsRate");
      [a, b].forEach(function (i) { if (i && (i.value === "" || i.getAttribute("data-auto") === "1") && isFinite(R[c])) { setIn(i, R[c], 0); i.setAttribute("data-auto", "1"); } });
      run();
    };
    inp(el, "cur").addEventListener("change", setRate);
    withRates(function (r) { R = r; setRate(); });
  };

  // ---------- the second set (25 December 2026) ----------
  function Hu(n) { var h = human(n); return h ? h + " " + TOMAN : ""; }
  function z0(x) { return isFinite(x) ? x : 0; }
  /* «آبان ۱۴۰۵» / "Aban 1405 (Oct–Nov 2026)" */
  function solarMonth(y, m) {
    if (!EN) return SOLAR[m - 1] + " " + faDigits(y);
    var a = j2g(y, m, 1), b = j2g(y, m, 29);
    return SOLAR_EN[m - 1] + " " + y + " (" + MONTH[a[1] - 1] + (a[0] === b[0] ? "" : " " + a[0]) + "–" + MONTH[b[1] - 1] + " " + b[0] + ")";
  }

  TOOLS.infl = function (el) {
    var C = JSON.parse(el.getAttribute("data-cpi")), P = {}, years = Object.keys(C.y).sort(), months = Object.keys(C.m).sort();
    years.forEach(function (y) { P[y] = { index: C.y[y], pos: +y + 0.5, name: L("میانگین سال " + faDigits(y), y + " average (" + (+y + 621) + "/" + String(+y + 622).slice(2) + ")") }; });
    months.forEach(function (k) { var y = +k.slice(0, 4), m = +k.slice(5); P[k] = { index: C.m[k], pos: y + (m - 0.5) / 12, name: solarMonth(y, m) }; });
    var last = months[months.length - 1], group = function (label, keys, on) {
      return '<optgroup label="' + label + '">' + keys.map(function (k) { return '<option value="' + k + '"' + (k === on ? " selected" : "") + ">" + P[k].name + "</option>"; }).join("") + "</optgroup>";
    };
    [["at", "1400"], ["to", last]].forEach(function (x) {
      inp(el, x[0]).innerHTML = group(L("ماه به ماه", "Month by month"), months.slice().reverse(), x[1]) + group(L("میانگین سال", "Yearly average"), years.slice().reverse(), x[1]);
    });
    mount(el, function (v) {
      var a = P[v.at], b = P[v.to], r = inflation({ amount: v.amount, at: a, to: b });
      if (!r) return { value: "—", valueH: "", times: "—", growth: "—", yearly: "—", left: "—", lost: "—", word: "" };
      return { value: T(r.value), valueH: Hu(r.value), times: fmt(r.times, 2) + L(" برابر", "x"), growth: pct(r.growth, 1), yearly: isFinite(r.yearly) ? pct(r.yearly, 1) : "—",
               left: T(r.left), lost: r.lost > 0 ? { t: pct(r.lost, 1), tone: "down" } : pct(-r.lost, 1),
               word: L("سبدی که در " + a.name + " با " + T(v.amount) + " خریده می‌شد، در " + b.name + " " + T(r.value) + " قیمت دارد.",
                       "A basket that cost " + T(v.amount) + " in " + a.name + " costs " + T(r.value) + " in " + b.name + ".") };
    });
  };

  TOOLS.pay = function (el) {
    mount(el, function (v) {
      var r = payslip({ base: v.base, seniority: z0(v.seniority), days: v.days, married: v.married === "yes", children: z0(v.children), overtime: z0(v.overtime), night: z0(v.night),
                        friday: z0(v.friday), shift: parseFloat(v.shift) || 0, other: z0(v.other) });
      if (!r) return { net: "—", netH: "", gross: "—", baseOut: "—", allow: "—", extra: "—", insurance: "—", tax: "—", hour: "—", over: "—", employer: "—", low: "" };
      return { net: T(r.net), netH: Hu(r.net), gross: T(r.gross), baseOut: T(r.wage + r.seniority), allow: T(r.allow), extra: T(r.extra + r.other), insurance: T(r.insurance), tax: T(r.tax),
               hour: T(r.hour), over: T(r.hour * 1.4), employer: T(r.employer),
               low: v.base < LABOUR.day * 30 - 1 ? L("این مزد از حداقل مزد سال ۱۴۰۵ برای کار تمام‌وقت (" + T(LABOUR.day * 30) + " برای ۳۰ روز) کمتر است.",
                                                     "This is below the 1405 minimum wage for full-time work (" + T(LABOUR.day * 30) + " for 30 days).") : "" };
    });
  };

  TOOLS.eidi = function (el) {
    mount(el, function (v) {
      var r = yearEnd({ wage: v.wage, days: v.days, years: z0(v.years), leave: z0(v.leave) });
      if (!r) return { total: "—", totalH: "", bonus: "—", severance: "—", leave: "—", taxable: "—", floor: "—", cap: "—", note: "" };
      return { total: T(r.total), totalH: Hu(r.total), bonus: T(r.bonus), severance: T(r.severance), leave: T(r.leave), taxable: T(r.taxable), floor: T(r.floor), cap: T(r.cap),
               note: r.capped ? L("عیدی شما به سقف قانونی رسیده است: ۹۰ روز حداقل مزد. کارفرما می‌تواند بیشتر بدهد، ولی ملزم نیست.",
                                  "Your bonus has reached the legal ceiling of 90 days of the minimum wage. An employer may pay more but does not have to.") : "" };
    });
  };

  TOOLS.ras = function (el) {
    var body = el.querySelector("[data-rows]"), now = today(), d0 = function (n) { var b = dayOut(n).box; return EN ? b : faDigits(b); };
    qsa(body, "[data-rd]").forEach(function (i) { if (!i.value) i.value = d0(now + parseInt(i.getAttribute("data-in"), 10)); });
    if (!inp(el, "base").value) inp(el, "base").value = d0(now);
    var tpl = body.querySelector("[data-row]").cloneNode(true);
    var run = mount(el, function (v) {
      var bad = 0, rows = qsa(body, "[data-row]").map(function (r) {
        var a = parse(r.querySelector("[data-ra]").value), i = r.querySelector("[data-rd]"), d = parseDay(i.value), wrong = i.value !== "" && !isFinite(d);
        i.parentNode.setAttribute("data-wrong", wrong ? "1" : ""); if (wrong) bad++;
        return { amount: a, day: d };
      });
      var base = isFinite(v.base) ? v.base : now, r = averageDay(rows, base, z0(v.monthly));
      show(el, "[data-now]", z0(v.monthly) > 0);
      var note = bad ? L("یک یا چند تاریخ درست نیست. تاریخ را مثل ۱۴۰۵/۱۱/۱۵ بنویسید.", "One or more dates are not valid. Write them like 1405/11/15 or 2027-02-04.") : "";
      if (!r) return { day: "—", dayH: "", total: "—", days: "—", now: "—", firstLast: "—", note: note };
      var o = dayOut(r.day), D = function (n) { return fmt(n) + L(" روز", n === 1 ? " day" : " days"); };
      return { day: EN ? o.world : o.solar, dayH: EN ? o.solar : o.world, total: T(r.total), days: D(Math.round(r.days)), now: T(r.now), firstLast: D(r.last - r.first), note: note };
    });
    el.querySelector("[data-add]").addEventListener("click", function () {
      var r = tpl.cloneNode(true); qsa(r, "input").forEach(function (i) { i.value = ""; }); body.appendChild(r); r.querySelector("input").focus(); run();
    });
    body.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-del]") : null;
      if (b && qsa(body, "[data-row]").length > 1) { b.closest("[data-row]").remove(); run(); }
    });
  };

  TOOLS.inst = function (el) {
    mount(el, function (v) {
      var r = instalments({ cash: v.cash, down: z0(v.down), pay: v.pay, n: v.n }), E = { yearly: "—", yearlyH: "", nominal: "—", monthly: "—", total: "—", extra: "—", extraPct: "—", fair: "—", note: "" };
      if (!r) return E;
      var fair = loan({ P: r.owed, rate: 23, n: v.n });
      return { yearly: pct(r.yearly, 1), nominal: pct(r.nominal, 1), monthly: pct(r.monthly, 2), total: T(r.total), extra: { t: T(r.extra), tone: r.extra > 0 ? "down" : "up" }, extraPct: pct(r.extraPct, 1),
               fair: fair ? T(fair.pay) : "—",
               note: r.cheap ? L("جمع پرداخت شما از قیمت نقدی کمتر است؛ عددها را دوباره ببینید.", "You would pay less than the cash price; check the figures.") : "" };
    });
  };

  TOOLS.gunit = function (el) {
    var run = mount(el, function (v) {
      var g = v.w * WEIGHTS[v.unit], k = parseFloat(v.carat), g18 = g * k / 18, G = L(" گرم", " g");
      if (!isFinite(g)) return { value: "—", valueH: "", grams: "—", mesghal: "—", ounce: "—", sut: "—", pure: "—", g18: "—" };
      return { value: T(g18 * v.p18), valueH: Hu(g18 * v.p18), grams: fmt(g, 4) + G, mesghal: fmt(g / MESGHAL, 4), ounce: fmt(g / OZ, 5), sut: fmt(g * 1000, 1), pure: fmt(g * k / 24, 4) + G, g18: fmt(g18, 4) + G };
    });
    withRates(function (r) { if (!r) return; auto(el, "p18", r.G18, 0); run(); });
  };

  TOOLS.quote = function (el) {
    var gram = NaN, run = mount(el, function (v) {
      var g18 = v.q / QUOTE;
      return { g18: T(g18), g18H: Hu(g18), g24: T(g18 * 24 / 18), g705: T(v.q / MESGHAL), market: isFinite(gram) ? T(gram) : "—",
               gap: isFinite(gram) && isFinite(g18) ? pct(g18 / gram - 1, 2) : "—" };
    });
    withRates(function (r) { if (!r) return; gram = r.G18; auto(el, "q", r.G18 * QUOTE, 0); run(); });
  };

  TOOLS.goal = function (el) {
    mount(el, function (v) {
      var a = { price: v.price, have: z0(v.have), monthly: z0(v.monthly), priceUp: z0(v.priceUp), earn: z0(v.earn), saveUp: z0(v.saveUp) }, r = goal(a), n = Math.round(v.want);
      if (!r) return { time: "—", timeH: "", then: "—", put: "—", grown: "—", need: "—", note: "" };
      var need = n > 0 && n <= 1200 ? T(goalNeed(a, n)) : "—";
      if (r.months === Infinity) return { time: L("نمی‌رسید", "Out of reach"), timeH: "", then: "—", put: "—", grown: "—", need: need,
        note: L("با این عددها قیمت هدف تندتر از پس‌انداز شما بالا می‌رود. پس‌انداز ماهانه یا بازده را بیشتر کنید.", "With these figures the price rises faster than your savings. Raise the monthly saving or the return.") };
      var y = Math.floor(r.months / 12), m = r.months % 12;
      var time = r.months === 0 ? L("همین حالا", "Right now") : EN ? [y ? y + (y > 1 ? " years" : " year") : "", m ? m + (m > 1 ? " months" : " month") : ""].filter(Boolean).join(" and ")
        : [y ? fmt(y) + " سال" : "", m ? fmt(m) + " ماه" : ""].filter(Boolean).join(" و ");
      return { time: time, timeH: r.months > 11 ? L(fmt(r.months) + " ماه", fmt(r.months) + " months") : "", then: T(r.price), put: T(r.put), grown: T(r.have - r.put), need: need, note: "" };
    });
  };

  TOOLS.cap = function (el) {
    mount(el, function (v) {
      var r = capital({ price: v.price, qty: z0(v.qty), cash: z0(v.cash), bonus: z0(v.bonus), dps: z0(v.dps) }), hasR = z0(v.cash) > 0;
      if (!r) return { after: "—", change: "—", right: "—", rights: "—", bonusQty: "—", pay: "—", before: "—", value: "—", note: "" };
      return { after: T(r.after, 1), change: { t: pct(r.change, 1), tone: tone(r.change) }, right: hasR ? T(r.right, 1) : "—", rights: hasR ? fmt(r.rights) : "—", bonusQty: r.bonusQty ? fmt(r.bonusQty) : "—",
               pay: hasR ? T(r.pay) : "—", before: T(r.before), value: T(r.value),
               note: hasR && r.right < 0 ? L("قیمت تئوریک زیر ارزش اسمی (۱۰۰ تومان) است؛ پذیره‌نویسی حق تقدم با این قیمت به صرفه نیست.", "The theoretical price is below par (100 tomans); taking up the rights does not pay at this price.") : "" };
    });
  };

  TOOLS.ytm = function (el) {
    var now = today(), box = inp(el, "mat"), b = dayOut(now + 300).box;
    if (!box.value) box.value = EN ? b : faDigits(b);
    mount(el, function (v) {
      var d = v.mat - now, r = maturity({ price: v.price, face: v.face, fee: z0(v.fee), days: d, sum: v.sum });
      box.parentNode.setAttribute("data-wrong", isFinite(v.mat) && d > 0 ? "" : "1");
      if (!r) return { yearly: "—", simple: "—", total: "—", days: "—", qty: "—", spent: "—", gain: "—",
                       note: isFinite(v.mat) && d <= 0 ? L("سررسید باید بعد از امروز باشد.", "The maturity date has to be after today.") : isFinite(v.mat) ? "" : L("سررسید را مثل ۱۴۰۶/۰۵/۲۵ بنویسید.", "Write the maturity date like 1406/05/25 or 2027-08-16.") };
      return { yearly: { t: pct(r.yearly, 2), tone: tone(r.yearly) }, simple: pct(r.simple, 2), total: pct(r.total, 2), days: fmt(d) + L(" روز", " days"), qty: r.qty ? fmt(r.qty) : "—",
               spent: r.qty ? T(r.qty * r.paid) : "—", gain: r.qty ? T(r.qty * (v.face - r.paid)) : "—", note: "" };
    });
  };

  TOOLS.remit = function (el) {
    var R = null, run = mount(el, function (v) {
      var a = transfer({ amount: v.amount, rate: v.rateA, fixed: z0(v.fixA), pct: z0(v.pctA), market: v.market }), b = transfer({ amount: v.amount, rate: v.rateB, fixed: z0(v.fixB), pct: z0(v.pctB), market: v.market });
      var d = a.got - b.got, ok = isFinite(d), cost = function (x) { return isFinite(x.cost) ? { t: T(x.cost) + (EN ? " (" + pct(x.costPct, 1) + ")" : " (" + pct(x.costPct, 1) + ")"), tone: x.cost > 0 ? "down" : "up" } : "—"; };
      return { best: !ok ? "—" : Math.abs(d) < 1 ? L("هر دو یکی است", "Both deliver the same") : d > 0 ? L("پیشنهاد اول", "Offer one") : L("پیشنهاد دوم", "Offer two"),
               bestH: ok && Math.abs(d) >= 1 ? L(T(Math.abs(d)) + " بیشتر به دست گیرنده می‌رسد", T(Math.abs(d)) + " more reaches the recipient") : "",
               gotA: T(a.got), gotB: T(b.got), costA: cost(a), costB: cost(b), realA: T(a.real), realB: T(b.real) };
    });
    var setRate = function () {
      if (!R) return;
      var m = R[inp(el, "cur").value];
      [["market", m], ["rateA", m * 0.985], ["rateB", m * 0.995]].forEach(function (x) { auto(el, x[0], Math.round(x[1] / 10) * 10, 0); });
      qsa(el, "[data-unit]").forEach(function (n) { n.textContent = inp(el, "cur").value; });
      run();
    };
    inp(el, "cur").addEventListener("change", setRate);
    withRates(function (r) { R = r; setRate(); });
  };

  function start() {
    qsa(doc, "[data-tool]").forEach(function (el) { var f = TOOLS[el.getAttribute("data-tool")]; if (f) f(el); });
    if (qsa(doc, "[data-rates-stamp]").length) withRates(function () {});
  }
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", start); else start();
})(typeof window !== "undefined" ? window : globalThis);
