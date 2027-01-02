// Checks of the calculations in tools.js against figures worked out independently.
//   node scripts/tools/test_tools.js
const T = require("../../tools.js");
let fail = 0, n = 0;
function near(name, got, want, tol) {
  n++;
  const ok = Math.abs(got - want) <= (tol == null ? 0.5 : tol);
  if (!ok) { fail++; console.log("FAIL", name, "got", got, "want", want); }
}
function same(name, got, want) { n++; if (got !== want) { fail++; console.log("FAIL", name, "\n  got ", JSON.stringify(got), "\n  want", JSON.stringify(want)); } }

// numbers typed in Persian, Arabic or Latin digits
near("parse fa", T.parse("۱۲٬۳۴۵٫۶"), 12345.6, 1e-9);
near("parse en", T.parse("12,345.6"), 12345.6, 1e-9);
near("parse slash decimal", T.parse("۲/۵"), 2.5, 1e-9);
near("parse arabic digits", T.parse("٤٥٠"), 450, 1e-9);
same("parse empty", Number.isNaN(T.parse("")), true);
same("fmt fa", T.fmt(25036900, 0, false), "۲۵٬۰۳۶٬۹۰۰");
same("fmt en", T.fmt(25036900.456, 2, true), "25,036,900.46");
same("fmt neg fa", T.fmt(-1500, 0, false), "\u200E−۱٬۵۰۰");
same("pct", T.pct(0.075, 1, false), "۷٫۵٪");

// dates: Tehran clock and Solar Hijri day, on a working day (clock time) and on a holiday (day only)
same("when working day fa", T.when("2026-12-24T16:59:52+03:30", false), "۳ دی ۱۴۰۵، ساعت ۱۶:۵۹");
same("when working day en", T.when("2026-12-24T16:59:52+03:30", true), "24 Dec 2026, 16:59 Tehran time");
same("when holiday fa", T.when("2026-12-22T00:00:00+03:30", false), "۱ دی ۱۴۰۵");
same("when holiday en", T.when("2026-12-22T00:00:00+03:30", true), "22 Dec 2026");
same("when plain day", T.when("2026-12-23", false), "۲ دی ۱۴۰۵");
same("when utc past midnight in Tehran", T.when("2026-12-23T21:10:00+00:00", false), "۳ دی ۱۴۰۵، ساعت ۰۰:۴۰");
same("when nothing", T.when("", false) + T.when("x", true), "");
[["2026-03-21", "1405,1,1"], ["2027-03-20", "1405,12,29"], ["2027-03-21", "1406,1,1"], ["2025-03-20", "1403,12,30"], ["2025-03-21", "1404,1,1"], ["2029-03-20", "1408,1,1"]].forEach(([g, j]) =>
  same("solar day of " + g, T.g2j(...g.split("-").map(Number)).join(","), j));

// words
same("words 0", T.wordsFa(0), "صفر");
same("words 1000", T.wordsFa(1000), "یک هزار");
same("words 25036900", T.wordsFa(25036900), "بیست و پنج میلیون و سی و شش هزار و نهصد");
same("words 100", T.wordsFa(100), "یکصد");
same("words 1e9+1", T.wordsFa(1000000001), "یک میلیارد و یک");
same("words 2500e9", T.wordsFa(2500e9), "دو هزار و پانصد میلیارد");
same("words 111111", T.wordsFa(111111), "یکصد و یازده هزار و یکصد و یازده");
same("words en", T.wordsEn(25036900), "twenty-five million thirty-six thousand nine hundred");
same("words en 1015", T.wordsEn(1015), "one thousand fifteen");
same("human fa", T.human(25036900, false), "۲۵ میلیون و ۳۶ هزار و ۹۰۰");
same("human fa big", T.human(2522600000, false), "۲ میلیارد و ۵۲۲ میلیون و ۶۰۰ هزار");
same("human en", T.human(25036900, true), "25.04 million");

// gold: the worked example published with the same formula (value 26,199,270; wage 18%; profit 7%; VAT 10%)
let g = T.gold({ w: 1, p18: 26199270, carat: 18, wagePct: 18, profitPct: 7, vatPct: 10 });
near("gold wage", g.wage, 4715869, 1); near("gold profit", g.profit, 2164060, 1); near("gold vat", g.vat, 687993, 1); near("gold total", g.total, 33767191, 2);
g = T.gold({ w: 5, p18: 25036900, carat: 18, wagePct: 15, profitPct: 7, vatPct: 10 });
near("gold 5g", g.total, 125184500 + 18777675 + 10077352.25 + 2885502.725, 0.01);
near("gold 24k", T.gold({ w: 1, p18: 18000000, carat: 24 }).gold, 24000000, 1e-6);
near("gold world", T.gold18World(3618, 289500), 3618 * 289500 / 31.1035 * 0.75, 1e-6);

// coin: 8.133 g x 0.9 / 31.1035 = 0.23533 ounce of pure gold
let c = T.coin({ oz: 3618, usd: 289500, weight: 8.133, mint: 0, market: 252260000 });
near("coin intrinsic", c.intrinsic, 3618 * 289500 * 0.23533364412365, 50);
near("coin bubble", c.bubble, 252260000 - c.intrinsic, 1e-6);
near("coin implied usd", c.impliedUsd, 252260000 / (3618 * 0.23533364412365), 1);
near("coin implied = usd when no bubble", T.coin({ oz: 3000, usd: 100000, weight: 8.133, market: 3000 * 100000 * 8.133 * 0.9 / 31.1035 }).impliedUsd, 100000, 1e-3);

// loan: 100,000,000 at 23% over 36 months (annuity)
let l = T.loan({ P: 100e6, rate: 23, n: 36 });
near("loan pay", l.pay, 3870972.16, 1);
near("loan balance ends at zero", l.years[l.years.length - 1].balance, 0, 1);
near("loan principal sums to P", l.years.reduce((a, y) => a + y.principal, 0), 100e6, 1);
near("loan 0%", T.loan({ P: 120e6, rate: 0, n: 12 }).pay, 10e6, 1e-6);
near("loan 4% 60m on 300m", T.loan({ P: 300e6, rate: 4, n: 60 }).pay, 5524956.6, 5);

// deposit
let d = T.deposit({ P: 100e6, rate: 20.5, n: 12, mode: "payout" });
near("dep monthly", d.monthly, 1708333.33, 1); near("dep profit", d.profit, 20.5e6, 1);
d = T.deposit({ P: 100e6, rate: 24, n: 12, mode: "compound", infl: 40 });
near("dep compound", d.final, 100e6 * Math.pow(1.02, 12), 1); near("dep eff", d.eff, Math.pow(1.02, 12) - 1, 1e-9);
near("dep real", d.real, Math.pow(1.02, 12) / 1.4 - 1, 1e-9);

// rent: 30,000 tomans a month for each million of deposit
let r = T.rent({ dep: 500e6, rent: 20e6, perM: 30000, mode: "dep", target: 300e6 });
near("rent after lowering deposit", r.newRent, 26e6, 1e-6); near("full deposit", r.fullDep, 500e6 + 20e6 / 0.03, 1); near("full rent", r.fullRent, 35e6, 1e-6);
r = T.rent({ dep: 500e6, rent: 20e6, perM: 30000, mode: "rent", target: 5e6 });
near("deposit after lowering rent", r.newDep, 1000e6, 1e-3);
same("impossible mix", T.rent({ dep: 100e6, rent: 3e6, perM: 30000, mode: "dep", target: 300e6 }).ok, false);

// salary tax 1405
near("tax 40m", T.tax(40e6).tax, 0, 1e-9); near("tax 90m", T.tax(90e6).tax, 5.5e6, 1e-6); near("tax 150m", T.tax(150e6).tax, 19e6, 1e-6);
near("tax 140m", T.tax(140e6).tax, 4e6 + 3e6 + 4e6 + 5e6, 1e-6); near("tax 60m", T.tax(60e6).tax, 2e6, 1e-6);

// trading
let a = T.average([{ price: 100, qty: 10 }, { price: 50, qty: 30 }], 80);
near("avg", a.avg, 62.5, 1e-9); near("avg pl", a.pl, 40 * 80 - 2500, 1e-9);
let p = T.profitLoss({ buy: 100, sell: 120, qty: 10, feeBuy: 0.25, feeSell: 0.25 });
near("pl net", p.net, 1200 - 1000 - 2.5 - 3, 1e-9); near("pl breakeven", p.breakeven, 100 * 1.0025 / 0.9975, 1e-9);
near("recover 50", T.recover(50), 1, 1e-12); near("recover 20", T.recover(20), 0.25, 1e-12);
let ps = T.position({ capital: 1000e6, riskPct: 1, entry: 50000, stop: 47500 });
near("position qty", ps.qty, 4000, 1e-9); near("position value", ps.value, 200e6, 1e-3);

// import: 1,000 units x $10 + $1,500 freight + $100 insurance; bought at 289,500, customs at 285,000; duty 15%, VAT 10%
let im = T.landed({ unit: 10, qty: 1000, freight: 1500, insurance: 100, buyRate: 289500, customsRate: 285000, dutyPct: 15, vatPct: 10, other: 50e6, marginPct: 20 });
near("imp paid", im.paid, 11600 * 289500, 1e-3); near("imp duty", im.duty, 11600 * 285000 * 0.15, 1e-3);
near("imp vat", im.vat, 11600 * 285000 * 1.15 * 0.10, 1e-3);
near("imp total", im.total, 11600 * 289500 + 11600 * 285000 * 0.15 + 11600 * 285000 * 1.15 * 0.1 + 50e6, 1e-2);
near("imp sale", im.sale, im.total / 1000 * 1.2, 1e-6);

// conversion and the rates file
near("convert", T.convert(500, 310700, 1, 0), 155350000, 1e-6); near("convert fee", T.convert(1000, 289500, 1, 2), 283710000, 1e-6);
const R = T.rates(JSON.parse(require("fs").readFileSync(__dirname + "/../../market/latest.json", "utf8")));
same("rates usd is a number", R.USD > 1000, true); same("rates gbp cross", R.GBP > R.USD, true); same("rates gold", R.G18 > 1e6, true);

// ---------- the second set ----------
// the calendar both ways, for every day of two centuries
{ let bad = 0;
  for (let d = Date.UTC(1900, 0, 1); d < Date.UTC(2100, 0, 1); d += 864e5) { const u = new Date(d), j = T.g2j(u.getUTCFullYear(), u.getUTCMonth() + 1, u.getUTCDate()), g = T.j2g(...j);
    if (Date.UTC(g[0], g[1] - 1, g[2]) !== d) bad++; }
  same("solar and Gregorian days agree both ways", bad, 0); }
near("typed solar date", T.parseDay("۱۴۰۵/۱۱/۱۵"), Date.UTC(2027, 1, 4) / 864e5, 0); near("typed Gregorian date", T.parseDay("2027-02-04"), Date.UTC(2027, 1, 4) / 864e5, 0);
near("typed the other way round", T.parseDay("15-11-1405"), T.parseDay("14051115"), 0); near("leap day", T.parseDay("1403/12/30"), Date.UTC(2025, 2, 20) / 864e5, 0);
["1405/12/30", "1405/13/1", "1405/7/31", "2027-02-30", "", "1405/11", "abc"].forEach(x => same("no such day: " + x, Number.isNaN(T.parseDay(x)), true));
same("day in words fa", T.dayOut(T.parseDay("1405/11/15"), false).solar + "|" + T.dayOut(T.parseDay("1405/11/15"), false).world, "۱۵ بهمن ۱۴۰۵|۴ فوریه ۲۰۲۷");
same("day in words en", T.dayOut(T.parseDay("1405/11/15"), true).solar + "|" + T.dayOut(T.parseDay("1405/11/15"), true).world, "15 Bahman 1405|4 Feb 2027");
same("today in Tehran, just after midnight there", T.dayOut(T.today(Date.UTC(2026, 11, 24, 20, 31)), true).world, "25 Dec 2026"); same("and just before", T.dayOut(T.today(Date.UTC(2026, 11, 24, 20, 29)), true).world, "24 Dec 2026");

// the price index file reproduces the inflation rates the Statistical Centre published
const C = JSON.parse(require("fs").readFileSync(__dirname + "/../../data/cpi-iran.json", "utf8")), P = (k, b) => (C.m[k] / C.m[b] - 1) * 100;
near("Azar 1405 on a year before", P("1405-09", "1404-09"), 94.9, 0.05); near("Azar 1405 on Aban", P("1405-09", "1405-08"), 6.3, 0.05); near("Aban 1405 on a year before", P("1405-08", "1404-08"), 91.0, 0.05); near("Aban 1405 on Mehr", P("1405-08", "1405-07"), 4.7, 0.05); near("Bahman 1404 on a year before", P("1404-11", "1403-11"), 68.1, 0.05);
near("Azar 1404 on a year before", P("1404-09", "1403-09"), 52.6, 0.05); near("Esfand 1404 on a year before", P("1404-12", "1403-12"), 71.8, 0.05);
{ const k = Object.keys(C.m).sort(), sum = a => a.reduce((x, y) => x + C.m[y], 0); near("twelve months to Azar 1405", (sum(k.slice(-12)) / sum(k.slice(-24, -12)) - 1) * 100, 83.4, 0.05);
  for (let y = 1396; y <= 1404; y++) near("yearly inflation " + y, (C.y[y] / C.y[y - 1] - 1) * 100, C.rate[y], 0.11); same("the last month is in the file", C.m[C.last] > 0 && k[k.length - 1] === C.last, true); }
let f = T.inflation({ amount: 100e6, at: { index: 100, pos: 1400.5 }, to: { index: 400, pos: 1404.5 } });
near("inflation value", f.value, 400e6, 1e-6); near("inflation a year", f.yearly, Math.SQRT2 - 1, 1e-12); near("inflation, cash kept", f.left, 25e6, 1e-6); near("inflation, lost", f.lost, 0.75, 1e-12);

// pay in 1405, against figures published for minimum-wage workers (in rials: 202,977,615 single, 207,627,615 married; hour 756,050)
let w = T.payslip({ base: 16625550, seniority: 0, days: 30 });
near("minimum wage, single, net", w.net * 10, 202977615, 0.5); near("hourly wage", w.hour * 10, 756050, 0.6); near("minimum wage, no tax", w.tax, 0, 1e-9);
w = T.payslip({ base: 16625550, seniority: 0, days: 30, married: true }); near("minimum wage, married, net", w.net * 10, 207627615, 0.5); near("insurance", w.insurance * 10, 15627885, 0.5);
w = T.payslip({ base: 16625550, seniority: 0, days: 30, married: true, children: 2 }); near("child allowance carries no insurance", w.insurance * 10, 15627885, 0.5); near("child allowance", w.children, 2 * 1662555, 1e-6);
w = T.payslip({ base: 16625550, seniority: 500000, days: 30, overtime: 10, night: 5, friday: 4, shift: 15 });
{ const h = 17125550 / 30 / 7.33; near("overtime, night, Friday, shift", w.extra, 10 * h * 1.4 + 5 * h * .35 + 4 * h * .4 + 17125550 * .15, 1e-6); }
near("31 days", T.payslip({ base: 30e6, seniority: 0, days: 31 }).wage, 31e6, 1e-6); near("half a month of allowances", T.payslip({ base: 30e6, seniority: 0, days: 15 }).housing, 1.5e6, 1e-6);
w = T.payslip({ base: 200e6, seniority: 0, days: 30 }); near("insurance ceiling", w.insurance, 7 * 554185 * 30 * .07, 1e-6); near("tax after insurance", w.tax, T.tax(w.gross - w.insurance).tax, 1e-9);

// bonus and severance: 60 and 90 days of the minimum wage, as published
let b = T.yearEnd({ wage: 16625550, days: 365, years: 1, leave: 0 });
near("bonus floor", b.bonus, 33251100, 1e-6); near("severance of one year", b.severance, 16625550, 1e-6); near("nothing taxable", b.taxable, 0, 1e-9);
b = T.yearEnd({ wage: 60e6, days: 365, years: 2.5, leave: 6 }); near("bonus ceiling", b.bonus, 49876650, 1e-6); near("taxable part", b.taxable, 9876650, 1e-6); near("severance 2.5 years", b.severance, 150e6, 1e-6); near("leave", b.leave, 12e6, 1e-6); same("ceiling flagged", b.capped, true);
near("half a year", T.yearEnd({ wage: 16625550, days: 182.5, years: 0, leave: 0 }).bonus, 33251100 / 2, 1e-6);

// cheques: the example on the page, and today's worth
let q = T.averageDay([{ amount: 100, day: 1030 }, { amount: 200, day: 1090 }], 1000); near("average date", q.day, 1070, 0); near("average days", q.days, 70, 1e-9); near("total", q.total, 300, 1e-9); near("without a return, worth the total", q.now, 300, 1e-9);
near("worth today at 2% a month", T.averageDay([{ amount: 100, day: 1030 }, { amount: 200, day: 1060 }], 1000, 2).now, 100 / 1.02 + 200 / 1.02 ** 2, 1e-9);

// instalments: the annuity turned round, the "3% a month" example, and a price with no extra
near("the rate of a 23% loan comes back", T.instalments({ cash: 100e6, pay: 3870972.16, n: 36 }).nominal, 0.23, 1e-6);
let i3 = T.instalments({ cash: 100e6, pay: 136e6 / 12, n: 12 }); near("3% a month on the whole debt, monthly", i3.monthly, 0.051, 0.0005); near("and a year", i3.yearly, 0.81, 0.005);
near("no extra, no rate", T.instalments({ cash: 120e6, down: 0, pay: 10e6, n: 12 }).yearly, 0, 1e-12); near("extra", T.instalments({ cash: 80e6, down: 20e6, pay: 7e6, n: 12 }).extra, 24e6, 1e-6);

// gold units
near("quote to 18k gram", T.QUOTE, 4.3318, 0.00001); near("nokhod", T.WEIGHTS.nokhod, 0.192, 0.0001); near("ounce", T.WEIGHTS.oz, 31.1035, 1e-9);

// savings goal
same("ten months", T.goal({ price: 1000, have: 0, monthly: 100 }).months, 10); same("already there", T.goal({ price: 1000, have: 1000, monthly: 0 }).months, 0); same("never", T.goal({ price: 1e9, have: 0, monthly: 1000, priceUp: 40 }).months, Infinity);
{ const a = { price: 1e9, have: 3e8, priceUp: 35, earn: 25, saveUp: 30 }, m = T.goalNeed(a, 24), r = T.goal({ ...a, monthly: m * 1.000001 }); same("the saving it asks for gets there on time", r.months, 24); same("a little less does not", T.goal({ ...a, monthly: m * 0.999 }).months > 24, true); }

// capital increase: the published example (6,000 rials, 200% in cash -> 2,666 and 1,666 rials), bonus shares, a dividend, and nothing gained or lost
let k = T.capital({ price: 600, cash: 200, qty: 1000 }); near("theoretical price", k.after * 10, 2666.67, 0.01); near("right", k.right * 10, 1666.67, 0.01); near("money needed", k.pay, 200000, 1e-9); near("nothing gained or lost", k.value - k.pay, k.before, 1e-6);
near("bonus shares", T.capital({ price: 600, bonus: 20 }).after, 500, 1e-9); near("dividend and bonus", T.capital({ price: 600, bonus: 100, dps: 100 }).after, 250, 1e-9);

// Treasury bills and transfers
let z = T.maturity({ price: 80000, face: 100000, days: 365, sum: 1e6 }); near("yield over a year", z.yearly, 0.25, 1e-12); near("bills bought", z.qty, 12, 0); near("half a year", T.maturity({ price: 80000, face: 100000, days: 182.5 }).yearly, 0.5625, 1e-12); near("with a fee", T.maturity({ price: 80000, face: 100000, days: 365, fee: 1 }).yearly, 100000 / 80800 - 1, 1e-12);
let x = T.transfer({ amount: 1000, rate: 300, fixed: 10, pct: 1, market: 310 }); near("received", x.got, 990 * .99 * 300, 1e-9); near("real cost", x.cost, 310000 - 990 * .99 * 300, 1e-9);

console.log(fail ? fail + " of " + n + " checks FAILED" : "all " + n + " checks passed");
process.exit(fail ? 1 : 0);
