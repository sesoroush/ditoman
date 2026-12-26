"""Iran Navigator: "Iran, province by province", the interactive map that replaces the placeholder on iran.html.

Persian and English pages only (nav_v2.py swaps it in and can swap the placeholder back, like the header).
Every number carries its source:
  population   2016 national census (1395), Statistical Centre of Iran (amar.org.ir), as tabulated by citypopulation.de and statoids.com
  area         Statistical Centre of Iran, as tabulated by statoids.com
  heritage     UNESCO World Heritage List, from data/iran/unesco.json (serial sites counted in each province they reach; the
               Trans-Iranian Railway and the Persian Caravanserais run across the country and are listed apart)
  boundaries   Natural Earth 1:10m admin-1 (public domain), data/iran/provinces-map.json
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
GEO = json.loads((ROOT / "data" / "iran" / "provinces-map.json").read_text(encoding="utf-8"))
UNESCO = json.loads((ROOT / "data" / "iran" / "unesco.json").read_text(encoding="utf-8"))

# Natural Earth name -> (Persian capital, English capital, population 2016, area km2)
P = {
 "Alborz": ("کرج", "Karaj", 2712400, 5122), "Ardebil": ("اردبیل", "Ardabil", 1270420, 17800),
 "Bushehr": ("بوشهر", "Bushehr", 1163400, 22743), "Chahar Mahall and Bakhtiari": ("شهرکرد", "Shahrekord", 947763, 16328),
 "East Azarbaijan": ("تبریز", "Tabriz", 3909652, 45651), "Esfahan": ("اصفهان", "Isfahan", 5120850, 107018),
 "Fars": ("شیراز", "Shiraz", 4851274, 122608), "Gilan": ("رشت", "Rasht", 2530696, 14042),
 "Golestan": ("گرگان", "Gorgan", 1868819, 20367), "Hamadan": ("همدان", "Hamadan", 1738234, 19368),
 "Hormozgan": ("بندرعباس", "Bandar Abbas", 1776415, 70697), "Ilam": ("ایلام", "Ilam", 580158, 20133),
 "Kerman": ("کرمان", "Kerman", 3164718, 180726), "Kermanshah": ("کرمانشاه", "Kermanshah", 1952434, 25009),
 "Khuzestan": ("اهواز", "Ahvaz", 4710509, 64055), "Kohgiluyeh and Buyer Ahmad": ("یاسوج", "Yasuj", 713052, 15504),
 "Kordestan": ("سنندج", "Sanandaj", 1603011, 29137), "Lorestan": ("خرم‌آباد", "Khorramabad", 1760649, 28294),
 "Markazi": ("اراک", "Arak", 1429475, 29127), "Mazandaran": ("ساری", "Sari", 3283582, 23842),
 "North Khorasan": ("بجنورد", "Bojnurd", 863092, 28434), "Qazvin": ("قزوین", "Qazvin", 1273761, 15567),
 "Qom": ("قم", "Qom", 1292283, 11526), "Razavi Khorasan": ("مشهد", "Mashhad", 6434501, 118851),
 "Semnan": ("سمنان", "Semnan", 702360, 97491), "Sistan and Baluchestan": ("زاهدان", "Zahedan", 2775014, 181785),
 "South Khorasan": ("بیرجند", "Birjand", 768898, 95385), "Tehran": ("تهران", "Tehran", 13267637, 13692),
 "West Azarbaijan": ("ارومیه", "Urmia", 3265219, 37411), "Yazd": ("یزد", "Yazd", 1138533, 129285),
 "Zanjan": ("زنجان", "Zanjan", 1057461, 21773),
}
EN = {"Ardebil": "Ardabil", "Esfahan": "Isfahan", "Kordestan": "Kurdistan", "Chahar Mahall and Bakhtiari": "Chaharmahal and Bakhtiari",
      "East Azarbaijan": "East Azerbaijan", "West Azarbaijan": "West Azerbaijan"}
# UNESCO "pen" field -> provinces (Natural Earth names); None = across the country
WHERE = {
 "West and East Azerbaijan": ["West Azarbaijan", "East Azarbaijan"],
 "Nine gardens in six provinces": ["Fars", "Esfahan", "Mazandaran", "Kerman", "Yazd", "South Khorasan"],
 "Kerman and Sistan and Baluchestan": ["Kerman", "Sistan and Baluchestan"],
 "Eleven qanats in six provinces": ["Razavi Khorasan", "South Khorasan", "Yazd", "Markazi", "Esfahan", "Kerman"],
 "Gilan, Mazandaran and Golestan": ["Gilan", "Mazandaran", "Golestan"],
 "Kurdistan and Kermanshah": ["Kordestan", "Kermanshah"],
 "Caspian Sea to Persian Gulf": None, "54 caravanserais across Iran": None,
}
ALIAS = {"Isfahan": "Esfahan", "West Azerbaijan": "West Azarbaijan", "East Azerbaijan": "East Azarbaijan", "Ardabil": "Ardebil",
         "Kurdistan": "Kordestan"}


# Card payments by province: Shaparak economic report no. 137 (Aban 1405 / Oct-Nov 2026), verified extract in data/iran/shaparak/137
SHP = ROOT / "data" / "iran" / "shaparak" / "137"
SID = {"east-azerbaijan": "East Azarbaijan", "west-azerbaijan": "West Azarbaijan", "ardabil": "Ardebil", "isfahan": "Esfahan",
       "alborz": "Alborz", "ilam": "Ilam", "bushehr": "Bushehr", "tehran": "Tehran", "chaharmahal-bakhtiari": "Chahar Mahall and Bakhtiari",
       "south-khorasan": "South Khorasan", "razavi-khorasan": "Razavi Khorasan", "north-khorasan": "North Khorasan", "khuzestan": "Khuzestan",
       "zanjan": "Zanjan", "semnan": "Semnan", "sistan-baluchestan": "Sistan and Baluchestan", "fars": "Fars", "qazvin": "Qazvin", "qom": "Qom",
       "kurdistan": "Kordestan", "kerman": "Kerman", "kermanshah": "Kermanshah", "kohgiluyeh-boyer-ahmad": "Kohgiluyeh and Buyer Ahmad",
       "golestan": "Golestan", "gilan": "Gilan", "lorestan": "Lorestan", "mazandaran": "Mazandaran", "markazi": "Markazi",
       "hormozgan": "Hormozgan", "hamadan": "Hamadan", "yazd": "Yazd"}
PSP_EN = {"asan-pardakht": "Asan Pardakht", "damavand-card": "Damavand Electronic Card", "behpardakht-mellat": "Behpardakht Mellat",
          "sadad-payment": "Sadad", "pasargad-payment": "Pasargad Payment", "saman-kish-payment": "Saman Electronic Payment (SEP)",
          "sepehr-payment": "Sepehr Payment", "pardakht-novin-arian": "Pardakht Novin Arian", "parsian-ecommerce": "Parsian E-Commerce",
          "arvand-omid": "Farapardazan Arvand Omid", "fanava-card": "Fanava Card", "iran-kish-credit-card": "Iran Kish Credit Card"}


def payments():
    import csv
    rd = lambda f: list(csv.DictReader(open(SHP / f, encoding="utf-8-sig")))
    out = {v: {} for v in SID.values()}
    for r in rd("province_transactions.csv"):
        out[SID[r["province_id"]]].update(tx=int(r["count_aban"]), tv=float(r["value_million_irr_aban"]), tc=float(r["count_change_pct"]),
                                          vc=float(r["value_change_pct"]))
    for r in rd("province_pos_per_adult.csv"):
        out[SID[r["province_id"]]]["pa"] = float(r["aban"])
    share = {}
    for r in rd("province_psp_pos_count_share.csv"):
        share.setdefault(SID[r["province_id"]], []).append((float(r["value"]), r["psp_id"], r["psp_fa"]))
    for k, v in share.items():
        out[k]["ps"] = [[fa, PSP_EN[i], i, sh] for sh, i, fa in sorted(v, reverse=True)[:3]]
    for k, v in out.items():
        if set(v) != {"tx", "tv", "tc", "vc", "pa", "ps"}:
            raise SystemExit(f"iran_provinces: Shaparak data incomplete for {k}: {sorted(v)}")
    return out


def data():
    pay = payments()
    heritage = {k: [] for k in P}
    national = []
    for s in UNESCO["sites"]:
        where = WHERE.get(s["pen"], [ALIAS.get(s["pen"], s["pen"])])
        if where is None:
            national.append([s["fa"], s["en"]])
            continue
        for w in where:
            if w not in heritage:
                raise SystemExit(f"iran_provinces: unknown province {w!r} for {s['en']}")
            heritage[w].append([s["fa"], s["en"]])
    rows = []
    for g in GEO["provinces"]:
        cap_fa, cap_en, pop, area = P[g["en"]]
        rows.append({"k": g["en"], "fa": g["fa"], "en": EN.get(g["en"], g["en"]), "cf": cap_fa, "ce": cap_en,
                     "p": pop, "a": area, "h": heritage[g["en"]], "d": g["d"], **pay[g["en"]]})
    return rows, national


def fa_num(n, dec=0):
    s = f"{n:,.{dec}f}".replace(",", "٬").replace(".", "٫")
    return s.translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def insights(rows, national):
    tp, ta = sum(r["p"] for r in rows), sum(r["a"] for r in rows)
    by = lambda key: sorted(rows, key=key, reverse=True)
    teh = next(r for r in rows if r["k"] == "Tehran")
    alb = next(r for r in rows if r["k"] == "Alborz")
    top5 = by(lambda r: r["p"])[:5]
    dens = by(lambda r: r["p"] / r["a"])
    big3 = by(lambda r: r["a"])[:3]
    heri = by(lambda r: len(r["h"]))
    ta_pct = (teh["a"] + alb["a"]) / ta * 100
    tp_pct = (teh["p"] + alb["p"]) / tp * 100
    t5 = sum(r["p"] for r in top5) / tp * 100
    d_hi, d_lo = dens[0], dens[-1]
    b3a, b3p = sum(r["a"] for r in big3) / ta * 100, sum(r["p"] for r in big3) / tp * 100
    in_prov = len([s for s in UNESCO["sites"] if WHERE.get(s["pen"], 1) is not None])
    return {
        "p": [f"تهران و البرز با {fa_num(ta_pct, 1)} درصد خاک ایران، {fa_num(tp_pct, 1)} درصد جمعیت را دارند. پنج استان پرجمعیت، {fa_num(t5)} درصد مردم ایران را در خود جا داده‌اند.",
              f"Tehran and Alborz hold {tp_pct:.1f}% of Iran's people on {ta_pct:.1f}% of its land. The five most populous provinces are home to {t5:.0f}% of Iranians."],
        "d": [f"در هر کیلومتر مربع {d_hi['fa']} {fa_num(d_hi['p'] / d_hi['a'])} نفر زندگی می‌کنند و در {d_lo['fa']} {fa_num(d_lo['p'] / d_lo['a'])} نفر؛ یعنی حدود {fa_num((d_hi['p'] / d_hi['a']) / (d_lo['p'] / d_lo['a']))} برابر.",
              f"{d_hi['en']} has {d_hi['p'] / d_hi['a']:,.0f} people per square kilometre; {d_lo['en']} has {d_lo['p'] / d_lo['a']:,.0f}, about {(d_hi['p'] / d_hi['a']) / (d_lo['p'] / d_lo['a']):,.0f} times fewer."],
        "a": [f"{big3[0]['fa']}، {big3[1]['fa']} و {big3[2]['fa']}، سه استان بزرگ ایران، {fa_num(b3a)} درصد خاک و فقط {fa_num(b3p)} درصد جمعیت را دارند.",
              f"{big3[0]['en']}, {big3[1]['en']} and {big3[2]['en']}, the three largest provinces, cover {b3a:.0f}% of the land but hold only {b3p:.0f}% of the people."],
        "h": [f"ایران {fa_num(len(UNESCO['sites']))} اثر در فهرست میراث جهانی یونسکو دارد. {heri[0]['fa']} با {fa_num(len(heri[0]['h']))} اثر پیشتاز است؛ {fa_num(len(national))} اثر، راه‌آهن سراسری و کاروانسراهای ایرانی، در سراسر کشور گسترده‌اند.",
              f"Iran has {len(UNESCO['sites'])} UNESCO World Heritage properties. {heri[0]['en']} leads with {len(heri[0]['h'])}; {len(national)}, the Trans-Iranian Railway and the Persian Caravanserai, stretch across the country."],
        **pay_insights(rows, tp),
        "tot": [tp, ta],
    }


def pay_insights(rows, tp):
    by = lambda key: sorted(rows, key=key, reverse=True)
    tx = sum(r["tx"] for r in rows)
    tv = sum(r["tv"] for r in rows)
    teh = next(r for r in rows if r["k"] == "Tehran")
    pc = by(lambda r: r["tx"] / r["p"])
    av = by(lambda r: r["tv"] / r["tx"])
    pa = by(lambda r: r["pa"])
    up = [r for r in rows if r["tc"] > 0]
    sh_c, sh_v = teh["tx"] / tx * 100, teh["tv"] / tv * 100
    avg = tv / tx / 10   # million toman per transaction
    lead = {}
    for r in rows:
        lead.setdefault(r["ps"][0][2], []).append(r)
    top_psp, top_n = max(lead.items(), key=lambda kv: len(kv[1]))
    tpf, tpe = top_n[0]["ps"][0][0], top_n[0]["ps"][0][1]
    return {
        "t": [f"در آبان ۱۴۰۵، {fa_num(tx / 1e6)} میلیون پرداخت کارتی در استان‌ها ثبت شد. تهران {fa_num(sh_c, 1)} درصد تعداد و {fa_num(sh_v, 1)} درصد مبلغ را داشت. بیشترین پرداخت به ازای هر نفر در {pc[0]['fa']} و کمترین در {pc[-1]['fa']} بود. فقط {fa_num(len(up))} استان نسبت به مهر رشد کردند: {'، '.join(r['fa'] for r in up)}.",
              f"In Aban 1405 (Oct-Nov 2026), {tx / 1e6:,.0f} million card payments were recorded across the provinces. Tehran had {sh_c:.1f}% of them and {sh_v:.1f}% of their value. Payments per resident were highest in {pc[0]['en']} and lowest in {pc[-1]['en']}. Only {len(up)} provinces grew on the month before: {', '.join(r['en'] for r in up)}."],
        "v": [f"میانگین هر پرداخت کارتی در کشور {fa_num(avg, 2)} میلیون تومان بود. {av[0]['fa']} با {fa_num(av[0]['tv'] / av[0]['tx'] / 10, 2)} میلیون تومان بالاترین و {av[-1]['fa']} با {fa_num(av[-1]['tv'] / av[-1]['tx'] / 10, 2)} میلیون تومان پایین‌ترین میانگین را داشتند.",
              f"The average card payment was {avg:.2f} million toman. {av[0]['en']} had the highest average at {av[0]['tv'] / av[0]['tx'] / 10:.2f} million toman and {av[-1]['en']} the lowest at {av[-1]['tv'] / av[-1]['tx'] / 10:.2f} million."],
        "k": [f"به ازای هر هزار نفر بالای ۱۸ سال، {pa[0]['fa']} {fa_num(pa[0]['pa'] * 1000)} کارتخوان فروشگاهی فعال دارد و {pa[-1]['fa']} {fa_num(pa[-1]['pa'] * 1000)}. در همه‌ی ۳۱ استان شمار کارتخوان‌های فعال نسبت به مهر کم شد.",
              f"For every thousand adults, {pa[0]['en']} has {pa[0]['pa'] * 1000:,.0f} active shop card readers and {pa[-1]['en']} {pa[-1]['pa'] * 1000:,.0f}. The number of active readers fell in all 31 provinces on the month before."],
        "s": [f"{tpf} در {fa_num(len(top_n))} استان از ۳۱ استان بیشترین سهم تراکنش کارتخوان‌ها را دارد. رنگ هر استان سهم شرکت اول آن استان را نشان می‌دهد؛ هرچه پررنگ‌تر، بازار متمرکزتر.",
              f"{tpe} leads shop card reader payments in {len(top_n)} of the 31 provinces. Each province's colour shows the share of its leading company: the darker, the more concentrated the market."],
    }


def t(fa, en):
    return f'<span class="i-fa" lang="fa">{fa}</span><span class="i-en" lang="en">{en}</span>'


CSS = """
<style>
/* Iran, province by province (iran_provinces.py, 11 Dec 2026) */
.pm .pm-lead{margin:4px 0 14px;color:#3d3832;line-height:1.9}
.pm-tabs{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:12px}
.pm-tabs button{min-height:40px;padding:0 14px;border-radius:999px;border:1px solid #cdbfae;background:#fff;color:#090909;font:inherit;font-weight:800;cursor:pointer}
.pm-tabs button[aria-pressed="true"]{background:#090909;border-color:#090909;color:#FFD000}
.pm-grid{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:16px;align-items:start}
.pm-map{margin:0;background:#101F22;border-radius:14px;padding:12px;position:relative}
.pm-map svg{display:block;width:100%;height:auto}
.pm-map path{stroke:#101F22;stroke-width:1.2;stroke-linejoin:round;cursor:pointer;transition:fill .25s}
.pm-map path:hover,.pm-map path:focus{stroke:#fff;stroke-width:2;outline:none}
.pm-map path.on{stroke:#FFD000;stroke-width:3}
.pm-map path.pm-ln{fill:none;stroke:#e9e3da;stroke-width:.7;pointer-events:none;cursor:default}
.pm-dt{fill:#fff;stroke:#101F22;stroke-width:.6}
.pm-names{pointer-events:none}
.pm-names text{font-family:inherit;font-size:9.6px;font-weight:800;text-anchor:middle;dominant-baseline:middle;fill:#090909;stroke:rgba(255,255,255,.55);stroke-width:1.6px;paint-order:stroke;stroke-linejoin:round}
.pm-names text.i-en{font-size:7.8px;direction:ltr}
.pm-names text.lt{fill:#fff;stroke:rgba(16,31,34,.6)}
.pm-names text.pm-out{fill:#fff;stroke:#101F22;stroke-width:2.4px}
@media (max-width:640px){.pm-map{padding:8px 4px}.pm-names text{font-size:11.4px}.pm-names text.i-en{font-size:8.8px}}
.pm-leg{display:flex;align-items:center;gap:8px;color:#e9e3da;font-size:.78rem;margin-top:8px;flex-wrap:wrap}
.pm-leg i{display:inline-block;width:22px;height:10px;border-radius:2px}
.pm-card{background:#fff;border:1px solid #E2D5C5;border-radius:14px;padding:16px}
.pm-card h3{margin:0 0 2px;font-size:1.35rem}
.pm-card .cap{color:#5C5248;font-size:.9rem;margin-bottom:10px}
.pm-row{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-bottom:1px solid #f0e7dc;align-items:baseline}
.pm-row:last-of-type{border-bottom:0}
.pm-row b{font-size:1.08rem}
.pm-row small{color:#5C5248}
.pm-ins{background:#FBF6EF;border-inline-start:4px solid #FFD000;border-radius:8px;padding:10px 12px;margin:12px 0 0;line-height:1.9;font-size:.95rem}
.pm-top{list-style:none;margin:10px 0 0;padding:0}
.pm-top li{display:grid;grid-template-columns:1.4em minmax(0,1fr) auto;gap:8px;align-items:center;padding:4px 0;font-size:.9rem}
.pm-top li button{all:unset;cursor:pointer;font-weight:700}
.pm-top li button:focus-visible{outline:2px solid #FFD000}
.pm-bar{height:6px;border-radius:3px;background:#F0B92E;grid-column:2/4}
.pm-her{margin:6px 0 0;padding-inline-start:18px;font-size:.9rem;line-height:1.8}
.pm-pick{margin-top:10px;width:100%;height:44px;border:1px solid #cdbfae;border-radius:8px;padding:0 10px;background:#fff;font:inherit;font-size:16px}
.pm-src{font-size:.8rem;color:#5C5248;line-height:1.8;margin-top:12px}
.pm-table{margin-top:12px}
.pm-table summary{cursor:pointer;font-weight:800;min-height:40px;display:flex;align-items:center}
.pm-table table{width:100%;border-collapse:collapse;font-size:.85rem}
.pm-table th,.pm-table td{padding:6px 8px;border-bottom:1px solid #f0e7dc;text-align:start}
.pm-table td.n{font-variant-numeric:tabular-nums;white-space:nowrap}
.pm-tabs .pm-sep{flex-basis:100%;height:0}
.pm-tabs .pm-k{align-self:center;font-size:.8rem;font-weight:800;color:#5C5248}
.pm .ng-go{display:inline-block;margin:6px 0 0;margin-inline-end:18px}
.pm-psp{flex-direction:column;align-items:stretch!important}
.pm-psp > span:last-child{line-height:1.9}
.pm-psp a{color:inherit;text-decoration:underline;text-underline-offset:3px}
@media (max-width:820px){.pm-grid{grid-template-columns:minmax(0,1fr)}}
</style>
"""

JS = r"""
<script>
(function () {
  var box = document.getElementById("pm"), D = JSON.parse(document.getElementById("pm-data").textContent);
  if (!box) return;
  var en = function () { return document.documentElement.getAttribute("data-lang") === "en"; };
  var FD = function (s) { return en() ? s : s.replace(/\d/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }).replace(/,/g, "٬").replace(/\./g, "٫"); };
  var nf = function (v, d) { return FD(Number(v).toLocaleString("en-US", { maximumFractionDigits: d || 0, minimumFractionDigits: d || 0 })); };
  var T = function (fa, e) { return en() ? e : fa; };
  var R = D.rows, TP = D.tot[0], TA = D.tot[1];
  R.forEach(function (r) { r.den = r.p / r.a; r.hn = r.h.length; r.tpc = r.tx / r.p; r.avg = r.tv / r.tx / 10; r.k1 = r.pa * 1000; r.s1 = r.ps[0][3]; });
  var TX = R.reduce(function (a, r) { return a + r.tx; }, 0), TV = R.reduce(function (a, r) { return a + r.tv; }, 0);
  var PAY = { t: 1, v: 1, k: 1, s: 1 };
  var sgn = function (v) { return (v > 0 ? "+" : v < 0 ? "−" : "") + nf(Math.abs(v), 2) + "%"; };
  var plink = function (x) { return '<a href="' + x[2] + (en() ? ".en.html" : ".html") + '">' + T(x[0], x[1]) + "</a> " + nf(x[3], 1) + "%"; };
  var L = {
    p: { v: function (r) { return r.p; }, f: function (v) { return nf(v / 1e6, 2) + T(" میلیون", " m"); }, pal: ["#FBF1D6", "#F6D98A", "#F0B92E", "#C77F12", "#7A4A0A"] },
    d: { v: function (r) { return r.den; }, f: function (v) { return nf(v) + T(" نفر/کیلومتر²", " per km²"); }, pal: ["#EAF4F2", "#B5E3DA", "#57D9C7", "#1E9C8A", "#0B5D52"] },
    a: { v: function (r) { return r.a; }, f: function (v) { return nf(v) + T(" کیلومتر²", " km²"); }, pal: ["#EEF0FA", "#C6CCEE", "#8E99DC", "#4C5BBF", "#192B78"] },
    h: { v: function (r) { return r.hn; }, f: function (v) { return nf(v) + T(" اثر", v === 1 ? " site" : " sites"); }, pal: ["#3A4A4D", "#F6D98A", "#F0B92E", "#C77F12", "#7A4A0A"] },
    t: { v: function (r) { return r.tpc; }, f: function (v) { return nf(v, 1) + T(" پرداخت به ازای هر نفر", " per resident"); }, pal: ["#EAF4F2", "#B5E3DA", "#57D9C7", "#1E9C8A", "#0B5D52"] },
    v: { v: function (r) { return r.avg; }, f: function (v) { return nf(v, 2) + T(" میلیون تومان", " m toman"); }, pal: ["#FBF1D6", "#F6D98A", "#F0B92E", "#C77F12", "#7A4A0A"] },
    k: { v: function (r) { return r.k1; }, f: function (v) { return nf(v) + T(" در هر هزار بزرگسال", " per 1,000 adults"); }, pal: ["#EEF0FA", "#C6CCEE", "#8E99DC", "#4C5BBF", "#192B78"] },
    s: { v: function (r) { return r.s1; }, f: function (v) { return nf(v, 1) + T("٪ سهم شرکت اول", "% leader's share"); }, pal: ["#F7ECF2", "#E8BFD6", "#CF7FAE", "#A3417C", "#5E1A45"] }
  };
  var layer = "p", sel = null, paths = box.querySelectorAll(".pm-map path[data-i]"), tags = box.querySelectorAll(".pm-names text:not(.pm-out)");
  function breaks(k) {
    if (k === "h") return [1, 2, 3, 4];
    if (k === "s") return [17, 20, 23, 26];
    var vs = R.map(L[k].v).sort(function (a, b) { return a - b; });
    return [1, 2, 3, 4].map(function (i) { return vs[Math.floor(vs.length * i / 5)]; });
  }
  function cls(k, v, b) { var i = 0; while (i < 4 && v >= b[i]) i++; return i; }
  function paint() {
    var b = breaks(layer), pal = L[layer].pal;
    paths.forEach(function (p) { var r = R[+p.getAttribute("data-i")]; p.style.fill = pal[cls(layer, L[layer].v(r), b)]; });
    // a name is dark on a light province and light on a dark one
    tags.forEach(function (n) {
      var c = pal[cls(layer, L[layer].v(R[+n.getAttribute("data-n")]), b)], v = c.length === 4 ? c.replace(/([0-9a-f])/gi, "$1$1") : c;
      var k = [1, 3, 5].map(function (i) { return parseInt(v.substr(i, 2), 16); });
      n.classList.toggle("lt", k[0] * .3 + k[1] * .59 + k[2] * .11 < 128);
    });
    var leg = box.querySelector(".pm-leg");
    var labs = layer === "h" ? ["0", "1", "2", "3", "4+"] : layer === "s" ? [T("زیر ۱۷٪", "<17%"), T("۱۷ تا ۲۰٪", "17–20%"), T("۲۰ تا ۲۳٪", "20–23%"), T("۲۳ تا ۲۶٪", "23–26%"), T("۲۶٪ و بیشتر", "26%+")] : [T("کم", "Low"), "", "", "", T("زیاد", "High")];
    leg.innerHTML = pal.map(function (c, i) { return '<span><i style="background:' + c + '"></i> ' + FD(labs[i]) + "</span>"; }).join("");
    box.querySelectorAll(".pm-tabs button").forEach(function (x) { x.setAttribute("aria-pressed", x.getAttribute("data-l") === layer ? "true" : "false"); });
    card();
  }
  function row(k, v, s) { return '<div class="pm-row"><span>' + k + "</span><span><b>" + v + "</b>" + (s ? " <small>" + s + "</small>" : "") + "</span></div>"; }
  function rank(r, k) { var s = R.slice().sort(function (a, b) { return L[k].v(b) - L[k].v(a); }); return s.indexOf(r) + 1; }
  function card() {
    var c = box.querySelector(".pm-card"), h;
    if (sel === null) {
      var top = R.slice().sort(function (a, b) { return L[layer].v(b) - L[layer].v(a); }).slice(0, 5), mx = L[layer].v(top[0]) || 1;
      h = "<h3>" + T("ایران", "Iran") + '</h3><div class="cap">' + T("۳۱ استان · روی هر استان بزنید", "31 provinces · tap any province") + "</div>" +
        row(T("جمعیت (سرشماری ۱۳۹۵)", "Population (2016 census)"), nf(TP)) + row(T("مساحت", "Area"), nf(TA) + T(" کیلومتر²", " km²")) +
        (PAY[layer] ? row(T("پرداخت کارتی، آبان ۱۴۰۵", "Card payments, Aban 1405"), nf(TX / 1e6) + T(" میلیون", " m")) +
          row(T("مبلغ", "Value"), nf(TV / 1e7) + T(" همت", " trillion toman")) :
          row(T("تراکم", "Density"), nf(TP / TA) + T(" نفر/کیلومتر²", " per km²"))) +
        '<p class="pm-ins">' + D.ins[layer][en() ? 1 : 0] + "</p>" +
        '<ol class="pm-top">' + top.map(function (r, i) {
          return '<li><span>' + FD(String(i + 1)) + '</span><button type="button" data-i="' + R.indexOf(r) + '">' + T(r.fa, r.en) + "</button><span>" + L[layer].f(L[layer].v(r)) +
            '</span><span class="pm-bar" style="width:' + Math.max(4, L[layer].v(r) / mx * 100) + '%"></span></li>';
        }).join("") + "</ol>";
    } else {
      var r = R[sel];
      h = "<h3>" + T(r.fa, r.en) + '</h3><div class="cap">' + T("مرکز: ", "Capital: ") + T(r.cf, r.ce) + "</div>" +
        row(T("جمعیت (۱۳۹۵)", "Population (2016)"), nf(r.p), T("رتبه‌ی ", "rank ") + FD(String(rank(r, "p"))) + T(" از ۳۱", " of 31")) +
        row(T("سهم از جمعیت ایران", "Share of Iran's people"), nf(r.p / TP * 100, 1) + "%") +
        row(T("مساحت", "Area"), nf(r.a) + T(" کیلومتر²", " km²"), nf(r.a / TA * 100, 1) + "%") +
        row(T("تراکم", "Density"), nf(r.den) + T(" نفر/کیلومتر²", " per km²"), T("رتبه‌ی ", "rank ") + FD(String(rank(r, "d")))) +
        row(T("میراث جهانی یونسکو", "UNESCO World Heritage"), r.hn ? nf(r.hn) : T("ندارد", "none")) +
        (r.hn ? '<ul class="pm-her">' + r.h.map(function (x) { return "<li>" + T(x[0], x[1]) + "</li>"; }).join("") + "</ul>" : "") +
        '<h4 style="margin:14px 0 2px;font-size:1rem">' + T("پرداخت کارتی، آبان ۱۴۰۵", "Card payments, Aban 1405") + "</h4>" +
        row(T("شمار پرداخت", "Payments"), nf(r.tx / 1e6, 1) + T(" میلیون", " m"), T("نسبت به مهر ", "vs month before ") + sgn(r.tc)) +
        row(T("سهم از کشور", "Share of Iran"), nf(r.tx / TX * 100, 1) + "%", T("رتبه‌ی ", "rank ") + FD(String(rank(r, "t"))) + T(" در سرانه", " per resident")) +
        row(T("مبلغ", "Value"), nf(r.tv / 1e7, 1) + T(" همت", " tn toman"), T("نسبت به مهر ", "vs month before ") + sgn(r.vc)) +
        row(T("میانگین هر پرداخت", "Average payment"), nf(r.avg, 2) + T(" میلیون تومان", " m toman")) +
        row(T("کارتخوان فعال", "Active card readers"), nf(r.k1) + T(" در هر هزار بزرگسال", " per 1,000 adults")) +
        '<div class="pm-row pm-psp"><span>' + T("شرکت‌های پرداخت اول", "Leading payment companies") + "</span><span>" + r.ps.map(plink).join("<br>") + "</span></div>" +
        '<p class="pm-ins">' + T("برای دیدن کل ایران، دوباره روی همین استان بزنید.", "Tap the province again to return to the whole of Iran.") + "</p>";
    }
    c.innerHTML = h;
    c.querySelectorAll("button[data-i]").forEach(function (b) { b.addEventListener("click", function () { pick(+b.getAttribute("data-i")); }); });
    paths.forEach(function (p) { p.classList.toggle("on", +p.getAttribute("data-i") === sel); });
    var s = box.querySelector(".pm-pick"); if (s) s.value = sel === null ? "" : String(sel);
  }
  function pick(i) { sel = sel === i ? null : i; card(); }
  paths.forEach(function (p) {
    var i = +p.getAttribute("data-i");
    p.addEventListener("click", function () { pick(i); });
    p.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(i); } });
  });
  box.querySelectorAll(".pm-tabs button").forEach(function (b) { b.addEventListener("click", function () { layer = b.getAttribute("data-l"); paint(); }); });
  var s = box.querySelector(".pm-pick");
  if (s) s.addEventListener("change", function () { sel = s.value === "" ? null : +s.value; card(); });
  paint();
  new MutationObserver(function () { paint(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-lang"] });
})();
</script>
"""


# The name of every province stands on the map. index in GEO["provinces"]: (x, y, Persian lines, English lines[, leader end x, y]).
# A province too small for its name has the name beside the country, with a line to it.
NAMES = {
    "West Azerbaijan": (-8, 142, "آذربایجان|غربی", "West|Azerbaijan", 34, 92), "East Azerbaijan": (61, 59, "آذربایجان|شرقی", "East|Azerb."), "Ardabil": (106, 47, "اردبیل", "Ardabil"),
    "Gilan": (146, 84, "گیلان", "Gilan"), "Kurdistan": (77, 129, "کردستان", "Kurdistan"), "Kermanshah": (62, 162, "کرمانشاه", "Kermanshah"), "Ilam": (22, 226, "ایلام", "Ilam", 60, 200),
    "Khuzestan": (127, 237, "خوزستان", "Khuzestan"), "North Khorasan": (329, 72, "خراسان|شمالی", "North|Khorasan"), "Golestan": (281, 76, "گلستان", "Golestan"),
    "Razavi Khorasan": (383, 128, "خراسان|رضوی", "Razavi|Khorasan"), "South Khorasan": (392, 229, "خراسان|جنوبی", "South|Khorasan"), "Sistan and Baluchestan": (422, 372, "سیستان و|بلوچستان", "Sistan and|Baluchestan"),
    "Bushehr": (140, 336, "بوشهر", "Bushehr", 186, 334), "Hormozgan": (304, 371, "هرمزگان", "Hormozgan"), "Mazandaran": (214, 111, "مازندران", "Mazandaran"), "Semnan": (281, 134, "سمنان", "Semnan"),
    "Zanjan": (110, 100, "زنجان", "Zanjan"), "Qazvin": (170, 40, "قزوین", "Qazvin", 153, 108), "Markazi": (143, 172, "مرکزی", "Markazi"), "Isfahan": (208, 200, "اصفهان", "Isfahan"),
    "Chaharmahal and Bakhtiari": (44, 296, "چهارمحال و|بختیاری", "Chaharmahal|and Bakhtiari", 164, 236), "Kohgiluyeh and Buyer Ahmad": (62, 344, "کهگیلویه و|بویراحمد", "Kohgiluyeh and|Buyer Ahmad", 170, 278),
    "Fars": (240, 332, "فارس", "Fars"), "Kerman": (340, 298, "کرمان", "Kerman"), "Hamadan": (117, 144, "همدان", "Hamadan"), "Lorestan": (103, 192, "لرستان", "Lorestan"), "Yazd": (306, 212, "یزد", "Yazd"),
    "Qom": (177, 158, "قم", "Qom"), "Tehran": (240, 40, "تهران", "Tehran", 196, 128), "Alborz": (206, 22, "البرز", "Alborz", 173, 115)}


def names(rows):
    """Text on the map. It is hidden from screen readers (each province is already a named button) and lets clicks through."""
    out = []
    for i, r in enumerate(rows):
        x, y, fa, en, *to = NAMES[r["en"]]
        if to:
            n = len(fa.split("|"))
            y0 = y + 3 if to[1] > y + 20 else y - 3
            out.append(f'<path class="pm-ln" d="M{x},{y0 + (n - 1) * 5} {to[0]},{to[1]}"/><circle class="pm-dt" cx="{to[0]}" cy="{to[1]}" r="1.7"/>')
        for lang, name in (("i-fa", fa), ("i-en", en)):
            parts = name.split("|")
            y1 = y - (len(parts) - 1) * 5.2
            out.append(f'<text class="{lang}{" pm-out" if to else ""}" data-n="{i}" x="{x}" y="{y1:g}">' + "".join(f'<tspan x="{x}" dy="{0 if k == 0 else 10.4}">{html.escape(w)}</tspan>' for k, w in enumerate(parts)) + "</text>")
    return '<g class="pm-names" aria-hidden="true">' + "".join(out) + "</g>"


def section():
    rows, national = data()
    ins = insights(rows, national)
    tp, ta = ins.pop("tot")
    x0, y0, w0, h0 = GEO["viewBox"]
    vb = f"{x0 - 36} {y0} {w0 + 36} {h0}"  # room on the left for the names that stand beside the country
    paths = "".join(f'<path d="{r["d"]}" data-i="{i}" tabindex="0" role="button" aria-label="{html.escape(r["fa"])} | {html.escape(r["en"])}"><title>{html.escape(r["fa"])} | {html.escape(r["en"])}</title></path>' for i, r in enumerate(rows))
    js_rows = [{k: r[k] for k in ("fa", "en", "cf", "ce", "p", "a", "h", "tx", "tv", "tc", "vc", "pa", "ps")} for r in rows]
    payload = json.dumps({"rows": js_rows, "tot": [tp, ta], "ins": ins}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    tabs = "".join(f'<button type="button" data-l="{k}" aria-pressed="{"true" if k == "p" else "false"}">{t(fa, en)}</button>'
                   for k, fa, en in (("p", "جمعیت", "Population"), ("d", "تراکم جمعیت", "Density"), ("a", "مساحت", "Area"), ("h", "میراث جهانی", "World Heritage")))
    tabs += f'<span class="pm-sep"></span><span class="pm-k">{t("پرداخت کارتی (شاپرک):", "Card payments (Shaparak):")}</span>' + "".join(
        f'<button type="button" data-l="{k}" aria-pressed="false">{t(fa, en)}</button>'
        for k, fa, en in (("t", "پرداخت به ازای هر نفر", "Payments per resident"), ("v", "میانگین هر پرداخت", "Average payment"),
                          ("k", "کارتخوان در هر هزار نفر", "Card readers per 1,000"), ("s", "تمرکز بازار", "Market concentration")))
    order = sorted(range(len(rows)), key=lambda i: rows[i]["fa"])
    opts = "".join(f'<option value="{i}">{html.escape(rows[i]["fa"])} | {html.escape(rows[i]["en"])}</option>' for i in order)
    trs = "".join(f'<tr><td>{t(r["fa"], r["en"])}</td><td>{t(r["cf"], r["ce"])}</td><td class="n">{t(fa_num(r["p"]), f"{r["p"]:,}")}</td>'
                  f'<td class="n">{t(fa_num(r["a"]), f"{r["a"]:,}")}</td><td class="n">{t(fa_num(r["p"] / r["a"]), f"{r["p"] / r["a"]:,.0f}")}</td>'
                  f'<td class="n">{t(fa_num(len(r["h"])), str(len(r["h"])))}</td>'
                  f'<td class="n">{t(fa_num(r["tx"] / 1e6, 1), f"{r["tx"] / 1e6:,.1f}")}</td><td class="n">{t(fa_num(r["tv"] / 1e7, 1), f"{r["tv"] / 1e7:,.1f}")}</td>'
                  f'<td class="n">{t(fa_num(r["pa"] * 1000), f"{r["pa"] * 1000:,.0f}")}</td></tr>'
                  for r in sorted(rows, key=lambda r: -r["p"]))
    smallest = min(rows, key=lambda r: r["p"])
    largest = max(rows, key=lambda r: r["p"])
    lead = t(f"۳۱ استان، از {smallest['fa']} با {fa_num(round(smallest['p'] / 1000))} هزار نفر تا {largest['fa']} با {fa_num(largest['p'] / 1e6, 1)} میلیون نفر. یک لایه را انتخاب کنید و روی هر استان بزنید.",
             f"31 provinces, from {smallest['en']} with {smallest['p'] / 1000:,.0f} thousand people to {largest['en']} with {largest['p'] / 1e6:.1f} million. Choose a layer and tap any province.")
    return f'''<section class="ng-sec pm" id="map">
      <h2>{t("ایران، استان به استان", "Iran, province by province")}</h2>
      <p class="pm-lead">{lead}</p>
      <div id="pm">
        <div class="pm-tabs" role="group" aria-label="لایه | Layer">{tabs}</div>
        <div class="pm-grid">
          <figure class="pm-map"><svg viewBox="{vb}" role="group" aria-label="نقشه‌ی استان‌های ایران | Map of Iran's provinces">{paths}{names(rows)}</svg>
            <figcaption class="pm-leg"></figcaption></figure>
          <div><div class="pm-card" aria-live="polite"></div>
            <label class="hd2-sr" for="pmPick">{t("انتخاب استان", "Choose a province")}</label>
            <select class="pm-pick" id="pmPick"><option value="">همه‌ی ایران | All of Iran</option>{opts}</select></div>
        </div>
        <details class="pm-table"><summary>{t("جدول ۳۱ استان", "Table of the 31 provinces")}</summary>
          <div style="overflow-x:auto"><table><thead><tr><th>{t("استان", "Province")}</th><th>{t("مرکز", "Capital")}</th><th>{t("جمعیت ۱۳۹۵", "Population 2016")}</th>
          <th>{t("مساحت (کیلومتر²)", "Area (km²)")}</th><th>{t("تراکم", "Density")}</th><th>{t("میراث جهانی", "World Heritage")}</th>
          <th>{t("پرداخت کارتی آبان ۱۴۰۵ (میلیون)", "Card payments, Aban 1405 (m)")}</th><th>{t("مبلغ (همت)", "Value (tn toman)")}</th><th>{t("کارتخوان در هر هزار بزرگسال", "Card readers per 1,000 adults")}</th></tr></thead><tbody>{trs}</tbody></table></div></details>
        <p class="pm-src">{t("منابع: جمعیت، سرشماری عمومی نفوس و مسکن ۱۳۹۵، مرکز آمار ایران · مساحت، مرکز آمار ایران · میراث جهانی، فهرست یونسکو (آثار چنداستانی در هر استانی که به آن می‌رسند شمرده شده‌اند؛ راه‌آهن سراسری و کاروانسراهای ایرانی جداگانه) · مرز استان‌ها، Natural Earth (مالکیت عمومی)، ساده‌شده برای وب · پرداخت کارتی، گزارش اقتصادی شماره‌ی ۱۳۷ شاپرک، آبان ۱۴۰۵ (جدول‌های ۲-۱۴، ۲-۱۵ و ۴-۱۳)؛ «به ازای هر نفر» با جمعیت سرشماری ۱۳۹۵ حساب شده و «کارتخوان در هر هزار بزرگسال» عدد خود شاپرک است، با جمعیت بالای ۱۸ سال همان سرشماری.",
                                 "Sources: population, 2016 national census, Statistical Centre of Iran · area, Statistical Centre of Iran · heritage, UNESCO World Heritage List (sites spanning several provinces counted in each; the Trans-Iranian Railway and the Persian Caravanserai listed apart) · boundaries, Natural Earth (public domain), simplified for the web · card payments, Shaparak economic report no. 137, Aban 1405 (tables 2-14, 2-15 and 4-13); per-resident figures use the 2016 census population, and card readers per 1,000 adults is Shaparak's own figure, based on the over-18 population of the same census.")}</p>
        <a class="ng-go" href="iran-population-map.html">{t("گزارش پراکندگی جمعیت ایران", "Report: how Iran's population is spread")}</a>
        <a class="ng-go" href="shaparak-iran-card-payments-aban-1405.html">{t("گزارش پرداخت کارتی ایران در آبان ۱۴۰۵", "Report: Iran's card payments in Aban 1405")}</a>
      </div>
      <script type="application/json" id="pm-data">{payload}</script>{CSS}{JS}
    </section>'''


if __name__ == "__main__":
    s = section()
    print(len(s), "characters")
