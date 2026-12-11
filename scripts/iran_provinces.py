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


def data():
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
                     "p": pop, "a": area, "h": heritage[g["en"]], "d": g["d"]})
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
        "tot": [tp, ta],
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
  R.forEach(function (r) { r.den = r.p / r.a; r.hn = r.h.length; });
  var L = {
    p: { v: function (r) { return r.p; }, f: function (v) { return nf(v / 1e6, 2) + T(" میلیون", " m"); }, pal: ["#FBF1D6", "#F6D98A", "#F0B92E", "#C77F12", "#7A4A0A"] },
    d: { v: function (r) { return r.den; }, f: function (v) { return nf(v) + T(" نفر/کیلومتر²", " per km²"); }, pal: ["#EAF4F2", "#B5E3DA", "#57D9C7", "#1E9C8A", "#0B5D52"] },
    a: { v: function (r) { return r.a; }, f: function (v) { return nf(v) + T(" کیلومتر²", " km²"); }, pal: ["#EEF0FA", "#C6CCEE", "#8E99DC", "#4C5BBF", "#192B78"] },
    h: { v: function (r) { return r.hn; }, f: function (v) { return nf(v) + T(" اثر", v === 1 ? " site" : " sites"); }, pal: ["#3A4A4D", "#F6D98A", "#F0B92E", "#C77F12", "#7A4A0A"] }
  };
  var layer = "p", sel = null, paths = box.querySelectorAll(".pm-map path");
  function breaks(k) {
    if (k === "h") return [1, 2, 3, 4];
    var vs = R.map(L[k].v).sort(function (a, b) { return a - b; });
    return [1, 2, 3, 4].map(function (i) { return vs[Math.floor(vs.length * i / 5)]; });
  }
  function cls(k, v, b) { var i = 0; while (i < 4 && v >= b[i]) i++; return i; }
  function paint() {
    var b = breaks(layer), pal = L[layer].pal;
    paths.forEach(function (p) { var r = R[+p.getAttribute("data-i")]; p.style.fill = pal[cls(layer, L[layer].v(r), b)]; });
    var leg = box.querySelector(".pm-leg");
    var labs = layer === "h" ? ["0", "1", "2", "3", "4+"] : [T("کم", "Low"), "", "", "", T("زیاد", "High")];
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
        row(T("تراکم", "Density"), nf(TP / TA) + T(" نفر/کیلومتر²", " per km²")) +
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


def section():
    rows, national = data()
    ins = insights(rows, national)
    tp, ta = ins.pop("tot")
    vb = " ".join(str(x) for x in GEO["viewBox"])
    paths = "".join(f'<path d="{r["d"]}" data-i="{i}" tabindex="0" role="button" aria-label="{html.escape(r["fa"])} | {html.escape(r["en"])}"><title>{html.escape(r["fa"])} | {html.escape(r["en"])}</title></path>' for i, r in enumerate(rows))
    js_rows = [{k: r[k] for k in ("fa", "en", "cf", "ce", "p", "a", "h")} for r in rows]
    payload = json.dumps({"rows": js_rows, "tot": [tp, ta], "ins": ins}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    tabs = "".join(f'<button type="button" data-l="{k}" aria-pressed="{"true" if k == "p" else "false"}">{t(fa, en)}</button>'
                   for k, fa, en in (("p", "جمعیت", "Population"), ("d", "تراکم جمعیت", "Density"), ("a", "مساحت", "Area"), ("h", "میراث جهانی", "World Heritage")))
    order = sorted(range(len(rows)), key=lambda i: rows[i]["fa"])
    opts = "".join(f'<option value="{i}">{html.escape(rows[i]["fa"])} | {html.escape(rows[i]["en"])}</option>' for i in order)
    trs = "".join(f'<tr><td>{t(r["fa"], r["en"])}</td><td>{t(r["cf"], r["ce"])}</td><td class="n">{t(fa_num(r["p"]), f"{r["p"]:,}")}</td>'
                  f'<td class="n">{t(fa_num(r["a"]), f"{r["a"]:,}")}</td><td class="n">{t(fa_num(r["p"] / r["a"]), f"{r["p"] / r["a"]:,.0f}")}</td>'
                  f'<td class="n">{t(fa_num(len(r["h"])), str(len(r["h"])))}</td></tr>'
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
          <figure class="pm-map"><svg viewBox="{vb}" role="group" aria-label="نقشه‌ی استان‌های ایران | Map of Iran's provinces">{paths}</svg>
            <figcaption class="pm-leg"></figcaption></figure>
          <div><div class="pm-card" aria-live="polite"></div>
            <label class="hd2-sr" for="pmPick">{t("انتخاب استان", "Choose a province")}</label>
            <select class="pm-pick" id="pmPick"><option value="">همه‌ی ایران | All of Iran</option>{opts}</select></div>
        </div>
        <details class="pm-table"><summary>{t("جدول ۳۱ استان", "Table of the 31 provinces")}</summary>
          <div style="overflow-x:auto"><table><thead><tr><th>{t("استان", "Province")}</th><th>{t("مرکز", "Capital")}</th><th>{t("جمعیت ۱۳۹۵", "Population 2016")}</th>
          <th>{t("مساحت (کیلومتر²)", "Area (km²)")}</th><th>{t("تراکم", "Density")}</th><th>{t("میراث جهانی", "World Heritage")}</th></tr></thead><tbody>{trs}</tbody></table></div></details>
        <p class="pm-src">{t("منابع: جمعیت، سرشماری عمومی نفوس و مسکن ۱۳۹۵، مرکز آمار ایران · مساحت، مرکز آمار ایران · میراث جهانی، فهرست یونسکو (آثار چنداستانی در هر استانی که به آن می‌رسند شمرده شده‌اند؛ راه‌آهن سراسری و کاروانسراهای ایرانی جداگانه) · مرز استان‌ها، Natural Earth (مالکیت عمومی)، ساده‌شده برای وب.",
                                 "Sources: population, 2016 national census, Statistical Centre of Iran · area, Statistical Centre of Iran · heritage, UNESCO World Heritage List (sites spanning several provinces counted in each; the Trans-Iranian Railway and the Persian Caravanserai listed apart) · boundaries, Natural Earth (public domain), simplified for the web.")}</p>
        <a class="ng-go" href="iran-population-map.html">{t("گزارش پراکندگی جمعیت ایران", "Report: how Iran's population is spread")}</a>
      </div>
      <script type="application/json" id="pm-data">{payload}</script>{CSS}{JS}
    </section>'''


if __name__ == "__main__":
    s = section()
    print(len(s), "characters")
