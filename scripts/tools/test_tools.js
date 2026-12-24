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
console.log(fail ? fail + " of " + n + " checks FAILED" : "all " + n + " checks passed");
process.exit(fail ? 1 : 0);
