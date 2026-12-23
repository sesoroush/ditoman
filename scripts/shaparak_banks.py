#!/usr/bin/env python3
"""Banks in the card-payment network: a section on the technology branch page.

Source: Shaparak economic report no. 137 (Aban 1405), chapter 5, as extracted in
data/iran/shaparak/137/. Exchange symbols come only from data/iran/listed.json
(TSETMC). The section sits between <!--shp-banks:start--> and <!--shp-banks:end-->
in iran-technology.html and iran-technology.en.html, just before "Companies in
this branch"; running this again replaces it. build_iran.py calls it after a rebuild.
"""
import csv, html, json, pathlib
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHP = ROOT / "data/iran/shaparak/137"
START, END = "<!--shp-banks:start-->", "<!--shp-banks:end-->"
TOTAL_BN_RIAL = 43_847_928.012  # table 2-1, Aban 1405 value in billion rials

# bank_report_id is the row number in this report only, never a permanent id.
EN = {
    1: "EN Bank (Eghtesad Novin)", 2: "Iran Zamin Bank", 3: "Parsian Bank", 4: "Bank Pasargad",
    5: "Tejarat Bank", 6: "Tose'e Ta'avon Bank", 7: "Export Development Bank of Iran", 8: "Middle East Bank",
    9: "Day Bank", 10: "Refah Kargaran Bank", 11: "Saman Bank", 12: "Bank Sepah", 13: "Sarmayeh Bank",
    14: "Sina Bank", 15: "Bank Shahr", 16: "Bank Saderat Iran", 17: "Bank of Industry and Mine",
    18: "Resalat Gharzolhasaneh Bank", 19: "Mehr Iran Gharzolhasaneh Bank", 20: "Karafarin Bank",
    21: "Bank Keshavarzi", 22: "Tourism Bank", 23: "Central Bank of Iran", 24: "Bank Maskan",
    25: "Iran–Venezuela Bi-National Bank", 26: "Bank Mellat", 27: "Bank Melli Iran", 28: "Post Bank of Iran",
    29: "Melal Credit Institution",
}
SYM = {1: "ونوین", 3: "وپارس", 4: "وپاسار", 5: "وتجارت", 8: "وخاور", 9: "دی", 11: "سامان", 13: "سمایه",
       14: "وسینا", 15: "وشهر", 16: "وبصادر", 18: "وسالت", 20: "وکار", 26: "وبملت", 28: "وپست", 29: "وملل"}
MARKET = {"bourse": ("بورس تهران", "Tehran Stock Exchange"), "farabourse": ("فرابورس", "Iran Fara Bourse"),
          "base": ("بازار پایه فرابورس", "Fara Bourse base market")}
CBI = 23
from companies_banks_2026_12 import SLUGS  # record page of each report row (data/companies/<slug>.json)


def rd(name):
    with open(SHP / name, encoding="utf-8-sig") as f:
        return {int(r["bank_report_id"]): r for r in csv.DictReader(f)}


def fa_num(n, dec=0):
    s = f"{n:,.{dec}f}".replace(",", "٬").replace(".", "٫")
    return s.translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def data():
    tx, cards, tn = rd("bank_transaction_share.csv"), rd("bank_issuer_card_type_market_share.csv"), rd("bank_turnover_netflow.csv")
    usd = rd("bank_acquirer_channel_count_share.csv")
    own = rd("bank_own_channel_value_mix.csv")
    listed = {c["sym"]: c for c in json.load(open(ROOT / "data/iran/listed.json", encoding="utf-8"))["companies"]}
    assert set(tx) == set(cards) == set(tn) == set(EN) == set(range(1, 30)), "bank rows do not line up"
    rows = []
    for i in EN:
        t, c, n = tx[i], cards[i], tn[i]
        assert t["name_fa"] == c["name_fa"] == n["name_fa"], i
        sym = SYM.get(i)
        if sym and sym not in listed:
            raise SystemExit(f"shaparak_banks: symbol {sym} not in listed.json")
        rows.append({
            "id": i, "fa": t["name_fa"], "en": EN[i],
            "ic": float(t["issued_count_share"]), "ac": float(t["acquired_count_share"]),
            "iv": float(t["issued_value_share"]), "av": float(t["acquired_value_share"]),
            "debit": float(c["debit"]), "credit": float(c["credit"]),
            "tv": int(n["turnover_billion_rial"]) / 1e4, "nf": int(n["net_value_billion_rial"]) / 1e4,
            "ussd": float(usd[i]["ussd"]), "inet_v": float(own[i]["internet"]),
            "sym": sym, "mkt": listed[sym]["market"] if sym else None,
        })
    # turnover = issued + acquired value; every chart label must agree with table 5-12
    for r in rows:
        assert abs(r["tv"] * 1e4 - (r["iv"] + r["av"]) / 100 * TOTAL_BN_RIAL) < 0.0001 * TOTAL_BN_RIAL * 1.01, r["fa"]
    rows.sort(key=lambda r: -r["tv"])
    with open(SHP / "bank_hhi_history.csv", encoding="utf-8-sig") as f:
        hhi = {(h["role"], h["dimension"]): int(float(h["aban"])) for h in csv.DictReader(f)}
    return rows, hhi


def section(lang, rows, hhi):
    en_only = lang == "en"

    def t(fa, en):
        e = f'<span class="i-en" lang="en">{en}</span>'
        return e if en_only else f'<span class="i-fa" lang="fa">{fa}</span>{e}'

    def num(v, dec=1, sign=False, pct=False):
        sg = ("+" if v > 0 else "−" if v < 0 else "") if sign else ""
        a = abs(v) if sign else v
        tail = "٪" if pct else ""
        f = f'<bdi dir="ltr">{sg}{fa_num(a, dec)}{tail}</bdi>'
        e = f'<bdi dir="ltr">{sg}{a:,.{dec}f}{"%" if pct else ""}</bdi>'
        return t(f, e)

    by = {r["id"]: r for r in rows}
    mel, mli, sep, cbi, sad, res = by[26], by[27], by[12], by[CBI], by[11], by[18]
    nlisted = sum(1 for r in rows if r["sym"])
    out_top = min(rows, key=lambda r: r["nf"])
    in_top = max(rows, key=lambda r: r["nf"])
    assert out_top["id"] == 27 and in_top["id"] == CBI, "insight wording assumes Melli and the CBI at the extremes"
    pg = "iran-technology.en.html" if en_only else "iran-technology.html"
    art = "shaparak-iran-card-payments-aban-1405" + (".en.html" if en_only else ".html")
    mp = "iran.en.html" if en_only else "iran.html"

    ins = [
        t(f"بانک ملت با گردش {fa_num(mel['tv'], 0)} همت بزرگ‌ترین بانک این شبکه است: {fa_num(mel['ac'], 2)}٪ تعداد و {fa_num(mel['av'], 2)}٪ مبلغ پرداخت‌ها به حساب پذیرندگان آن واریز شده است.",
          f"Bank Mellat is the largest bank in the network, with turnover of {mel['tv']:,.0f} trillion toman: {mel['ac']:.2f}% of payments by count and {mel['av']:.2f}% by value were paid into its merchants' accounts."),
        t(f"بانک ملی ایران {fa_num(mli['ic'], 2)}٪ تراکنش‌ها را با کارت‌های خودش صادر کرده اما فقط {fa_num(mli['ac'], 2)}٪ را پذیرفته است؛ خالص خروج مبلغ از آن {fa_num(-mli['nf'], 1)} همت بوده، بیشترین در میان بانک‌ها. پس از آن بانک سامان با {fa_num(-sad['nf'], 1)} همت خالص خروج است.",
          f"Bank Melli Iran's cards made {mli['ic']:.2f}% of transactions, but it acquired only {mli['ac']:.2f}%: a net outflow of {-mli['nf']:,.1f} trillion toman, the largest of any bank. Saman Bank comes next, with a net outflow of {-sad['nf']:,.1f} trillion toman."),
        t(f"بانک مرکزی بیشترین خالص ورود مبلغ را دارد ({fa_num(cbi['nf'], 1)} همت) و {fa_num(cbi['inet_v'], 2)}٪ مبلغی که پذیرفته از درگاه‌های اینترنتی آمده است. بانک مرکزی بانک تجاری نیست و این عدد را نباید با سهم بازار بانک‌ها مقایسه کرد.",
          f"The Central Bank has the largest net inflow ({cbi['nf']:,.1f} trillion toman), and {cbi['inet_v']:.2f}% of the value it acquired came through internet gateways. It is not a commercial bank, so this figure should not be read as market share."),
        t(f"بانک سپه {fa_num(sep['ac'], 2)}٪ تعداد پرداخت‌ها را پذیرفته اما فقط {fa_num(sep['av'], 2)}٪ مبلغ را؛ یعنی سهم مبلغ آن حدود یک‌سوم سهم تعدادش است.",
          f"Bank Sepah acquired {sep['ac']:.2f}% of payments by count but only {sep['av']:.2f}% by value, so its value share is about a third of its count share."),
        t(f"در پذیرش کارتخوان رقابت برقرار است (شاخص هرفیندال {fa_num(hhi[('acquirer', 'pos')])})، اما کدهای دستوری USSD متمرکز است ({fa_num(hhi[('acquirer', 'ussd')])}): بانک ملت {fa_num(mel['ussd'], 2)}٪ و بانک رسالت {fa_num(res['ussd'], 2)}٪ این تراکنش‌ها را پذیرفته‌اند. در صدور هر سه نوع کارت، بازار رقابتی است.",
          f"Card-reader acquiring is competitive (HHI {hhi[('acquirer', 'pos')]:,}), but USSD codes are concentrated ({hhi[('acquirer', 'ussd')]:,}): Bank Mellat acquired {mel['ussd']:.2f}% and Resalat Bank {res['ussd']:.2f}% of them. Issuing is competitive for all three card types."),
        t(f"{fa_num(nlisted)} نهاد از این ۲۹ نهاد در بورس یا فرابورس نماد دارند. نماد و بازار از داده‌ی رسمی بورس (TSETMC) آمده است، نه از گزارش شاپرک.",
          f"{nlisted} of these 29 institutions have a symbol on the Tehran Stock Exchange or Fara Bourse. Symbol and market come from official exchange data (TSETMC), not from the Shaparak report."),
    ]

    head = ["#", t("بانک یا مؤسسه", "Bank or institution"), t("نماد بورسی", "Exchange symbol"),
            t("سهم پذیرش (تعداد)", "Acquired, count"), t("سهم پذیرش (مبلغ)", "Acquired, value"),
            t("سهم صدور (تعداد)", "Issued, count"), t("سهم صدور (مبلغ)", "Issued, value"),
            t("سهم کارت برداشت", "Debit cards"), t("سهم کارت اعتباری", "Credit cards"),
            t("گردش (همت)", "Turnover (trillion toman)"), t("خالص ورود و خروج (همت)", "Net flow (trillion toman)")]
    body = []
    for k, r in enumerate(rows, 1):
        nm = f'<a href="{SLUGS[r["id"] - 1]}{".en" if lang == "en" else ""}.html">{t(html.escape(r["fa"]), html.escape(r["en"]))}</a>'
        if r["id"] == CBI:
            nm += f' <small style="color:var(--muted)">· {t("بانک تجاری نیست", "not a commercial bank")}</small>'
        if r["sym"]:
            mf, me = MARKET[r["mkt"]]
            sym = f'<b>{html.escape(r["sym"])}</b> <small style="color:var(--muted)">· {t(mf, me)}</small>'
        else:
            sym = f'<span style="color:var(--muted)">{t("ندارد", "none")}</span>'
        cells = [f'<td class="n">{num(k, 0)}</td>', f'<td class="name">{nm}</td>', f"<td>{sym}</td>"]
        cells += [f"<td>{num(r[x], 2, pct=True)}</td>" for x in ("ac", "av", "ic", "iv", "debit", "credit")]
        cells += [f'<td class="v">{num(r["tv"], 1)}</td>', f'<td class="v">{num(r["nf"], 1, sign=True)}</td>']
        body.append("<tr>" + "".join(cells) + "</tr>")

    css = """<style>
#banks .ir-top-wrap { overflow-x: auto; border: 1px solid var(--line); border-radius: 18px; background: rgba(10, 24, 32, 0.6); }
#banks .ir-top { width: 100%; border-collapse: collapse; font-size: 0.92rem; min-width: 1100px; }
#banks .ir-top th, #banks .ir-top td { padding: 9px 12px; text-align: start; border-bottom: 1px solid var(--line); white-space: nowrap; }
#banks .ir-top th { color: var(--muted); font-weight: 700; font-size: 0.82rem; background: #0a1820; white-space: normal; vertical-align: bottom; }
#banks .ir-top tr:last-child td { border-bottom: 0; }
#banks .ir-top td.n { color: var(--muted); width: 2.5em; }
#banks .ir-top td.v { font-weight: 700; }
#banks .ir-top td.name { white-space: normal; min-width: 13em; }
#banks .shb-ins { margin: 0 0 18px; padding-inline-start: 1.2em; line-height: 2; }
#banks .shb-note { color: var(--muted); font-size: 0.9rem; line-height: 1.9; margin-top: 14px; max-width: 62em; }
#banks .shb-go { display: inline-block; margin: 10px 0 0; margin-inline-end: 18px; }
</style>"""
    note = [
        t("مبلغ‌ها به همت (هزار میلیارد تومان) و سهم‌ها درصد از کل شبکه است. «پذیرش» یعنی حساب فروشنده نزد این بانک است و «صدور» یعنی کارت خریدار را این بانک صادر کرده. گردش = مبلغ صادرشده + مبلغ پذیرفته‌شده؛ خالص = مبلغ پذیرفته‌شده منهای مبلغ صادرشده؛ عدد مثبت یعنی پولی که با پرداخت کارتی به حساب‌های این بانک وارد شده بیشتر از پولی بوده که با کارت‌های خودش پرداخت شده.",
          "Amounts in trillion toman; shares are percent of the whole network. Acquired means the merchant's account is at this bank; issued means this bank issued the buyer's card. Turnover = issued value + acquired value. Net flow = acquired value minus issued value; a positive figure means card payments brought more money into this bank's accounts than its own cards paid out."),
        t("به‌دلیل ادغام‌های ابلاغی بانک مرکزی، بانک آینده (از آبان ۱۴۰۴) و مؤسسه اعتباری نور (از بهمن ۱۴۰۲) در ردیف بانک ملی ایران، و بانک‌های حکمت، قوامین، مهر اقتصاد، کوثر و انصار (از بهمن ۱۳۹۹) در ردیف بانک سپه آمده‌اند.",
          "Following Central Bank merger orders, Ayandeh Bank (from Aban 1404) and Noor Credit Institution (from Bahman 1402) are counted under Bank Melli Iran, and Hekmat, Ghavamin, Mehr Eqtesad, Kowsar and Ansar banks (from Bahman 1399) under Bank Sepah."),
        t("منبع: گزارش اقتصادی شاپرک، شماره ۱۳۷، آبان ۱۴۰۵، فصل ۵ (جدول‌های ۵-۱، ۵-۴، ۵-۸، ۵-۱۲ و شکل‌های ۵-۶ و ۵-۷؛ گردش و خالص از برچسب نمودار خوانده و با جدول ۵-۱۲ کنترل شده است). نماد بورسی: سامانه‌ی مدیریت فناوری بورس تهران (TSETMC).",
          "Source: Shaparak economic report no. 137, Aban 1405, chapter 5 (tables 5-1, 5-4, 5-8, 5-12 and figures 5-6 and 5-7; turnover and net flow read from the chart labels and checked against table 5-12). Exchange symbols: TSETMC."),
    ]
    return f"""{START}
    <section class="ir-sec" id="banks">
      {css}
      <h2>{t("بانک‌ها در شبکه‌ی پرداخت کارتی", "Banks in the card-payment network")}</h2>
      <p class="ir-lead" style="margin:0 0 14px">{t("۲۹ بانک و مؤسسه‌ی اعتباری که در آبان ۱۴۰۵ در شبکه‌ی شاپرک کارت صادر کرده یا پرداخت پذیرفته‌اند؛ بخشی از زیرشاخه‌ی بانک، بیمه و بازار سرمایه.", "The 29 banks and credit institutions that issued cards or acquired payments on the Shaparak network in Aban 1405; part of the banking, insurance and capital markets sub-branch.")}</p>
      <ul class="shb-ins">{"".join(f"<li>{x}</li>" for x in ins)}</ul>
      <div class="ir-top-wrap"><table class="ir-top"><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>{"".join(body)}</tbody></table></div>
      {"".join(f'<p class="shb-note">{x}</p>' for x in note)}
      <a class="shb-go" href="{art}">{t("گزارش کامل پرداخت کارتی آبان ۱۴۰۵", "Full report: card payments in Aban 1405")}</a><a class="shb-go" href="{mp}">{t("پرداخت کارتی در نقشه‌ی استان‌ها", "Card payments on the province map")}</a>
    </section>
    {END}"""


def apply(path, lang, rows, hhi):
    s = fa_only.restore(path.read_text(encoding="utf-8"))
    block = section(lang, rows, hhi)
    if START in s:
        a, b = s.index(START), s.index(END) + len(END)
        s = s[:a] + block + s[b:]
    else:
        key = "Companies in this branch</span></h2>"
        k = s.index(key)
        a = s.rindex('<section class="ir-sec">', 0, k)
        s = s[:a] + block + "\n\n    " + s[a:]
    path.write_text(s, encoding="utf-8")


def main():
    rows, hhi = data()
    apply(ROOT / "iran-technology.html", "fa", rows, hhi)
    apply(ROOT / "iran-technology.en.html", "en", rows, hhi)
    print(f"shaparak_banks: {len(rows)} banks, {sum(1 for r in rows if r['sym'])} with exchange symbols")


if __name__ == "__main__":
    main()
