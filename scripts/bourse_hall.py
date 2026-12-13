"""Bilingual exchange hall. Rendering never makes a network request."""
import json
from datetime import date
from tse.model import HERE, HISTORY, INDEX, benchmark, issuers, read, snapshot, stats
from tse.media import catalogue
FA_D = str.maketrans("0123456789.,", "۰۱۲۳۴۵۶۷۸۹٫٬")
MONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]

def g2j(gy, gm, gd):
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + 365 * gy + (gy2 + 3) // 4 - (gy2 + 99) // 100 + (gy2 + 399) // 400 + gd + g_d_m[gm - 1]
    jy = -1595 + 33 * (days // 12053); days %= 12053
    jy += 4 * (days // 1461); days %= 1461
    if days > 365:
        jy += (days - 1) // 365; days = (days - 1) % 365
    if days < 186:
        return jy, 1 + days // 31, 1 + days % 31
    return jy, 7 + (days - 186) // 30, 1 + (days - 186) % 30



def body(t, esc):
    snap = snapshot()
    cs = catalogue(issuers(snap))
    info = stats(cs)
    day = snap['date']
    jy, jm, jd = g2j(*map(int, day.split('-')))
    label = f"{jd} {MONTHS[jm-1]} {jy}".translate(FA_D)
    when = date.fromisoformat(day).strftime('%d %b %Y')
    pct10 = info['top10'] / info['cap'] * 100
    usd = benchmark('usd_free')
    fxday = max((d for d in usd if d <= day), default=None)
    payload = dict(rows=cs, date=day, reports=snap['filings'], cpi=read(HERE/'cpi.json'),
                   statements=read(HERE/'statements.json'), fxday=fxday, fx=usd.get(fxday))
    data = json.dumps(payload, ensure_ascii=False, allow_nan=False, separators=(',', ':')).replace('<', r'\u003c')

    def num(value, digits=0, suffix=''):
        s = f"{value:,.{digits}f}" + suffix
        return t(s.translate(FA_D).replace('%', '٪'), s)

    def pct(x):
        if x is None:
            return '—'
        s = f"{x:+.2f}%" if x else '0.00%'
        color = 'up' if x > 0 else 'dn' if x < 0 else ''
        return f'<span dir="ltr" class="c {color}">{t(s.translate(FA_D).replace("%", "٪"), s)}</span>'

    def company(c):
        def link(lang):
            art = c.get('art', {}).get(lang)
            name = esc(c[lang])
            symbol = c['id'][4:8] if lang == 'en' else esc(c['sym'])
            pic = ''
            if art:
                alt = esc(art.get('alt', c[lang]))
                theme = ' bh-dark' if art.get('dark') else ''
                pic = f'<img class="bh-logo{theme}" loading="lazy" src="{art["path"]}" alt="{alt}" title="{esc(art["credit"])}">'
            return f'<a class="bh-co" href="#stock-{c["id"]}">{pic}<span><b>{symbol}</b><span class="nm">{name}</span></span></a>'
        return t(link('fa'), link('en'))

    def movers(fa, en, records, money=False):
        items = []
        for c in records[:5]:
            change = f'<span class="nu">{num(c["value"],1)}</span>' if money else pct(c['change'])
            items.append(f'<li>{company(c)}<span class="px">{num(c["close"],1)}</span>{change}</li>')
        unit = t('میلیارد تومان', 'bn toman') if money else t('تغییر', 'Day')
        return (f'<div class="bh-box"><h3>{t(fa, en)}</h3><div class="bh-lh"><span>{t("شرکت","Company")}</span>'
                f'<span>{t("تومان","Toman")}</span><span>{unit}</span></div><ul class="bh-ml">{"".join(items)}</ul></div>')

    indices = read(HISTORY / 'raw-index.json')
    cards = []
    for key, title in zip(INDEX, [('شاخص کل', 'TEDPIX'), ('شاخص کل هم‌وزن', 'Equal weight'), ('شاخص فرابورس', 'IFB')]):
        points = indices.get(key, {})
        days = sorted(d for d in points if d < day)
        if days and day in points:
            x = points[day]
            link = 'https://www.tsetmc.com/instInfo/' + INDEX[key]
            cards.append(f'<div class="bh-kpi"><a class="l" href="{link}">{t(*title)}</a><b>{num(x,2)}</b>{pct(100*(x/points[days[-1]]-1))}</div>')
    active = [c for c in cs if c['traded']]
    ups = sorted([c for c in active if (c['change'] or 0) > 0], key=lambda c: -c['change'])
    downs = sorted([c for c in active if (c['change'] or 0) < 0], key=lambda c: c['change'])
    busy = sorted(active, key=lambda c: -c['value'])
    adv = len(ups) * 100 / len(active)
    dec = len(downs) * 100 / len(active)
    # Give each linked issuer one addressable, readable quote before JavaScript loads.
    # A stock can be present in more than one leaderboard.
    top = [c for c in cs if c['cap']][:100]
    targets = {}
    for c in top + ups[:5] + downs[:5] + busy[:5]:
        title = t(esc(c['sym'] + ' · ' + c['fa']), esc(c['en']))
        targets[c['id']] = (f'<div class="bh-target" id="stock-{c["id"]}">{title} · '
                            f'<bdi dir="ltr">{c["id"]}</bdi> · {num(c["close"],1)} '
                            f'{t("تومان", "toman")}</div>')

    rows = []
    for i, c in enumerate(top, 1):
        more = ' class="bh-extra" hidden' if i > 20 else ''
        rows.append(f'<tr{more}><td class="rk">{num(i)}</td><td>{company(c)}</td><td>{num(c["cap"]/1000,2)}</td><td>{pct(c["change"])}</td></tr>')
    source = f'<a href="{esc(snap["source"])}">{t("آرشیو معاملات", "Trading archive")}</a>' if snap.get('source') else ''
    stamp = snap.get('fetched', '')[:16].replace('T', ' ')
    if stamp:
        source += ' · ' + t('دریافت ' + stamp.translate(FA_D) + ' به وقت تهران', 'Retrieved ' + stamp + ' Tehran time')
    nav = ''.join(f'<a href="#bh-{k}">{t(f,e)}</a>' for k, f, e in (
        ('market','نمای بازار','Market view'), ('compare','ابزار مقایسه شرکت‌ها و صنایع','Compare companies & sectors'),
        ('returns','ابزار سنجش بازده','Compare returns'), ('top','۱۰۰ شرکت بزرگ','Top 100'),
        ('learn','آموزش','Learn'), ('history','تاریخچه','History')))
    return f"""
    <style>{CSS}</style>
    <section class="bh">
      <div class="bh-head">
        <div><h1>{t("تالار بورس", "Stock exchange hall")}</h1>
        <p class="bh-sub"><a class="bh-iran" href="iran.html">{t("بورس تهران و فرابورس ایران", "Tehran Stock Exchange and Iran Fara Bourse")}</a></p></div>
        <div class="bh-q" id="bhq">
          <label for="bh-in">{t("جست‌وجو با نماد، نام فارسی یا انگلیسی و شناسه سهم", "Search by company, ticker or ISIN")}</label>
          <div class="bh-qb"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l5 5" stroke="currentColor" stroke-width="2"/></svg><input id="bh-in" type="search" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="bh-res" aria-autocomplete="list"></div>
          <div class="bh-res" id="bh-res" role="listbox" hidden></div>
        </div>
      </div>
      <p class="bh-stamp">{t("جلسهٔ معاملاتی " + label + "، جست‌وجو در " + str(len(cs)).translate(FA_D) + " شرکت", "Trading session · " + when + " · " + str(len(cs)) + " companies in search")} <a href="https://www.tsetmc.com/">TSETMC</a> {source}</p>
      <nav class="bh-sub-nav">{nav}</nav>
      <section class="bh-sec" id="bh-market"><h2>{t("بورس ایران در یک نگاه","Iran’s stock market at a glance")}</h2>
        <div class="bh-kpis">
          {''.join(cards)}
          <div class="bh-kpi"><span class="l">{t("ارزش معاملات سهام","Equity turnover")}</span><b>{num(info['value'],1)}</b><span class="s">{t("میلیارد تومان", "billion toman")}</span></div>
          <div class="bh-kpi"><span class="l">{t("نمادهای معامله‌شده","Stocks traded")}</span><b>{t(f"{info['traded']} از {info['covered']}".translate(FA_D), f"{info['traded']} of {info['covered']}")}</b><span class="s">{num(info['covered']-info['traded'])} {t("بدون معامله","without trades")}</span></div>
          <div class="bh-kpi wide"><span class="l">{t("رشد، بدون تغییر، افت", "Advancers, unchanged, decliners")}</span><b class="bh-ratio"><span class="up">{num(info['up'])}</span><span>{num(info['flat'])}</span><span class="dn">{num(info['down'])}</span></b>
            <span class="bh-bar"><i style="width:{adv:.2f}%;background:#239F40"></i><i style="width:{100-adv-dec:.2f}%;background:#bbb"></i><i style="width:{dec:.2f}%;background:#C8102E"></i></span></div>
        </div>
        <div class="bh-grid3">{movers("بیشترین رشد", "Top gainers", ups)}{movers("بیشترین افت", "Top losers", downs)}{movers("بیشترین ارزش معاملات", "Highest turnover", busy, True)}</div>
      </section>
      <section class="bh-sec" id="bh-compare">
        <h2>{t("مقایسه شرکت‌ها و صنایع","Compare companies and sectors")}</h2>
        <div class="bh-ctrl">
          <label>{t("مقایسه بر اساس","Compare by")}<select id="bh-mode"><option value="stocks" data-fa="شرکت" data-en="Company"></option><option value="groups" data-fa="صنعت" data-en="Sector"></option></select></label>
          <label>{t("گزینه اول","First")}<select id="bh-a"></select></label>
          <label>{t("گزینه دوم","Second")}<select id="bh-b"></select></label>
        </div>
        <div id="bh-pair" aria-live="polite"></div>
        {''.join(targets.values())}
        <p class="bh-src">{t("تغییر روز نسبت به قیمت مرجع بورس است. مبالغ به میلیارد تومان است، مگر آنکه واحد دیگری ذکر شود. مبنای ارزش بازار، آخرین قیمت پایانی و تعداد سهام در دسترس است. برای نمادهای متوقف، تاریخ آخرین معامله را ببینید. خط تیره یعنی داده کافی نیست. دوره‌های مالی را پیش از مقایسه بررسی کنید.","Daily change uses the exchange reference price. Amounts in billion toman unless specified. Market cap uses the last available close and share count. Check the last trading date for suspended stocks. A dash means insufficient data. Check reporting periods before comparing.")}</p>
      </section>
      <section class="bh-sec" id="bh-returns">
        <h2>{t("بازده قیمتی سهام در برابر دلار، طلا و تورم","Share price performance, dollar, gold and inflation")}</h2>
        <p class="bh-sub" id="bh-series"></p>
        <div class="bh-ctrl">
          <label>{t("بازه","Period")}<select id="bh-period"></select></label>
          <label>{t("شروع","From")}<select id="bh-from"></select></label>
          <label>{t("پایان","To")}<select id="bh-to"></select></label>
        </div>
        <div id="bh-result" aria-live="polite"></div>
        <p class="bh-src">{t("این مقایسه بر پایهٔ قیمت پایانی خام است. سود نقدی و افزایش سرمایه لحاظ نشده‌اند و ممکن است تغییر قیمت را گمراه‌کننده کنند. هر دو سهم باید در دو تاریخ انتخابی معامله شده باشند. <a href='lesson12.html'>تورم</a> از نسبت شاخص قیمت مصرف‌کننده در دو ماه متفاوت به دست می‌آید.","Unadjusted closing prices exclude dividends and capital changes. Corporate actions can distort price changes. Both stocks must trade on both dates. <a href='lesson12.en.html'>Inflation</a> uses consumer price indices for two different months.")}</p>
        <p class="bh-src"><a href="https://github.com/alitamizi/tse-data/tree/a79f98f09938a576e762e164baa5522cf64f1657">{t("سابقه معاملات","Price history")}</a> · <a href="market/series/usd_free.json">{t("دلار آزاد","USD in toman")}</a> · <a href="market/series/gold18_gram.json">{t("هر گرم طلای ۱۸ عیار","18K gold per gram")}</a></p>
        <details id="bh-practice" class="bh-box">
          <summary><b>{t("تمرین با دو سهم انتخابی · بازده قیمتی را چطور حساب کنیم؟","Practice with your two stocks · How do you calculate a price return?")}</b></summary>
          <div class="caption">
            <p>{t("تفاوت دو قیمت را بر قیمت شروع تقسیم کنید و حاصل را در ۱۰۰ ضرب کنید. برای مقایسهٔ دو سهم، تاریخ شروع و پایان هر دو باید یکسان باشد. اختلاف دو بازده را با «واحد درصد» می‌سنجیم.","Divide the change in price by the starting price and multiply by 100. Use the same start and end dates for both stocks. The difference between the two returns is measured in percentage points.")}</p>
            <div id="bh-case"></div>
            <p class="bh-src">{t("مطالعهٔ بیشتر","Further reading")} · <a href="lesson40.html">{t("مبانی سهام","Stock basics")}</a> · <a href="lesson12.html">{t("قدرت خرید","Purchasing power")}</a> · <a href="lesson18.html">{t("طلا و دلار","Gold and the dollar")}</a></p>
            <p class="bh-src">{t("پاسخ‌ها فقط در همین صفحه بررسی می‌شوند. این تمرین پاداش توکنی ندارد.","Answers are checked on this page only. This exercise carries no token reward.")} <a href="learn-earn.html">{t("شرایط دورهٔ یادگیری و پاداش","Learn and Earn programme terms")}</a></p>
          </div>
        </details>
      </section>
      <section class="bh-sec" id="bh-top"><h2>{t("بزرگ‌ترین شرکت‌های بورس", "Largest listed companies")} <small>{t("ارزش بازار، هزار میلیارد تومان", "market value, trillion toman")}</small></h2>
        <p>{t(("ارزش بازار نمادهای دارای قیمت " + f"{info['cap']/1000:,.1f}" + " هزار میلیارد تومان، سهم ده شرکت بزرگ " + f"{pct10:.1f}٪").translate(FA_D), f"Market cap {info['cap']/1000:,.1f} trillion toman · Top ten share {pct10:.1f}%")}</p>
        <div class="bh-tw"><table><thead><tr><th>#</th><th>{t("نماد و شرکت", "Stock and company")}</th><th>{t("ارزش بازار", "Market value")}</th><th>{t("تغییر روز", "Day")}</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
        <button id="bh-more" type="button" aria-expanded="false">{t("نمایش ۱۰۰ شرکت","Show top 100")}</button>
      </section>
      <div class="bh-two">
        <section class="bh-sec" id="bh-learn"><h2>{t("آموزش بورس", "Learn")}</h2>
          <ul class="bh-ml bh-links"><li><a href="#bh-practice"><b>{t("تمرین محاسبه و مقایسهٔ بازده دو سهم", "Practise comparing two stock returns")}</b></a></li>
          <li><a href="lesson40.html"><b>{t("سهام، اوراق و صندوق به زبان ساده", "Shares, bonds and funds made simple")}</b></a></li>
          <li><a href="lesson10.html"><b>{t("چرا قیمت یک‌دفعه می‌ریزد؟", "Why do prices suddenly fall?")}</b></a></li>
          <li><a href="book-the-intelligent-investor.html"><b>{t("خلاصه‌ی کتاب سرمایه‌گذار هوشمند", "The Intelligent Investor, summarised")}</b></a></li></ul>
        </section>
        <section class="bh-sec" id="bh-history"><h2>{t("تاریخچه‌ی بورس تهران", "A short history")}</h2>
          <ul class="bh-tl">
            <li><b>{t("۱۳۶۸", "1989")}</b><p>{t("تجدید فعالیت بورس در قالب برنامه‌ی اول توسعه، به‌عنوان زمینه‌ی خصوصی‌سازی.", "The exchange is revived under the First Development Plan, to prepare for privatisation.")}</p></li>
            <li><b>{t("۱۳۸۴", "2005")}</b><p>{t("تصویب قانون بازار اوراق بهادار در آذر ۱۳۸۴؛ نظارت از اداره‌ی بازار جدا شد و سازمان بورس شکل گرفت.", "The Securities Market Act (December 2005) separates supervision from operation and creates the Securities and Exchange Organization.")}</p></li>
            <li><b>{t("۱۳۸۶", "2007")}</b><p>{t("تأسیس بورس کالای ایران.", "The Iran Mercantile Exchange is founded.")}</p></li>
            <li><b>{t("۱۳۸۷", "2008")}</b><p>{t("تأسیس فرابورس ایران؛ آغاز رسمی معاملات از مهر ۱۳۸۸.", "Fara Bourse is founded; official trading starts in September 2009.")}</p></li>
            <li><b>{t("۱۳۹۱", "2012")}</b><p>{t("تأسیس بورس انرژی، چهارمین بورس رسمی کشور.", "The Iran Energy Exchange, the fourth exchange, is founded.")}</p></li>
            <li><b>{t("۱۳۹۹", "2020")}</b><p>{t("شاخص کل در ۱۹ مرداد به حدود ۲٫۱ میلیون واحد رسید و سپس در سه ماه بیش از ۴۰ درصد افت کرد.", "The index peaks near 2.1 million points on 9 August, then falls more than 40% in three months.")}</p></li>
            <li><b>{t("۱۴۰۲", "2023")}</b><p>{t("بورس اوراق بهادار تهران به «بورس تهران» تغییر نام داد.", "The exchange is renamed Tehran Stock Exchange (Bourse-e Tehran).")}</p></li>
          </ul>
          <p class="bh-src"><a href="https://www.tse.ir/">{t("تاریخچهٔ بازار سرمایه", "Capital market history")}</a></p>
        </section>
      </div>
      <p class="bh-disc">{t("اطلاعات این صفحه آماری است و توصیه‌ی خرید یا فروش نیست. قیمت‌ها به تومان و از سامانه‌ی معاملات بورس تهران (TSETMC) هستند.",
                             "This page is statistical information, not advice to buy or sell. Prices are in toman, from the Tehran Stock Exchange trading system (TSETMC).")}</p>
    </section>
    <script type="application/json" id="bh-data">{data}</script>
    <script src="bourse-tools.js" defer></script>
    """.rstrip()


CSS = """
.bh{color:#090909}
.bh a{color:inherit;text-decoration:none}
.bh-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:14px;padding:8px 0 10px;border-bottom:2px solid #090909}
.bh h1{margin:0;font-size:2rem;font-weight:900;line-height:1.3}
.bh-sub{margin:4px 0 0;color:#5C5248;font-size:.92rem}
.bh-q{position:relative;width:min(440px,100%)}
.bh-q label{display:block;font-size:.78rem;font-weight:800;color:#5C5248;margin-bottom:5px}
.bh-qb{display:flex;align-items:center;gap:8px;background:#fff;border:2px solid #090909;border-radius:8px;padding:0 12px;height:50px}
.bh-qb svg{width:20px;height:20px;color:#5C5248;flex:none}
.bh-qb input{flex:1;min-width:0;border:0;outline:0;font:inherit;font-size:16px;background:transparent;color:#090909}
.bh-qb:focus-within{box-shadow:0 0 0 3px #FFD000}
.bh-res{position:absolute;top:100%;inset-inline:0;margin-top:6px;background:#fff;border:1px solid #cdbfae;border-radius:8px;box-shadow:0 12px 28px rgba(0,0,0,.18);z-index:20;max-height:420px;overflow-y:auto}
.bh-rh{font-size:.78rem;color:#5C5248;padding:8px 12px;border-bottom:1px solid #f0e7dc;position:sticky;top:0;background:#fff}
.bh-re{padding:14px 12px;font-size:.88rem;color:#5C5248}
.bh-ri{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 10px;padding:9px 12px;border-bottom:1px solid #f4ede4;min-height:48px}
.bh-ri:hover,.bh-ri.act{background:#FBF6EF}
.bh-ri b{font-weight:900} .bh-ri mark{background:#FFE98A;color:inherit;border-radius:2px}
.bh-ri em{font-style:normal;font-size:.68rem;border:1px solid #cdbfae;border-radius:4px;padding:0 5px;margin-inline-start:6px;color:#5C5248}
.bh-ri .nm{font-size:.78rem;color:#5C5248} .bh-ri .px{text-align:end;font-weight:700;font-size:.85rem} .bh-ri .c{text-align:end;font-size:.78rem}
.bh-stamp{display:inline-block;margin:10px 0 0;font-size:.76rem;color:#5C5248;background:#FBF6EF;border:1px solid #E2D5C5;border-radius:999px;padding:5px 11px}
.bh-intro{margin-top:16px;background:#fff;border:1px solid #E2D5C5;border-radius:8px;padding:16px 18px}
.bh-intro h2,.bh-sec>h2{margin:0 0 8px;font-size:1.25rem;font-weight:900}
.bh-intro p{margin:0 0 10px;line-height:1.95;max-width:820px}
.bh-facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.bh-facts div{border-top:3px solid #FFD000;padding-top:6px} .bh-facts b{display:block;font-size:1.35rem;font-weight:900} .bh-facts span{font-size:.76rem;color:#5C5248}
.bh-sub-nav{display:flex;gap:8px;overflow-x:auto;padding:14px 0 4px}
.bh-sub-nav a{flex:none;font-size:.85rem;font-weight:800;padding:8px 14px;border-radius:999px;border:1px solid #cdbfae;background:#fff;min-height:40px;display:inline-flex;align-items:center}
.bh-sec{margin-top:26px} .bh-sec>h2{padding-top:8px;border-top:2px solid #090909} .bh-sec>h2 small{font-size:.75rem;font-weight:500;color:#5C5248}
.bh-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.bh-kpi{background:#fff;border:1px solid #E2D5C5;border-radius:8px;padding:12px 14px;display:flex;flex-direction:column;gap:2px}
.bh-kpi .l,.bh-kpi .s{font-size:.78rem;color:#5C5248} .bh-kpi b{font-size:1.5rem;font-weight:900} .bh-kpi.na b{font-size:.95rem;color:#5C5248}
.bh-bar{display:flex;height:8px;border-radius:4px;overflow:hidden;margin-top:8px} .bh-bar i{display:block}
.bh-grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:12px}
.bh-box{background:#fff;border:1px solid #E2D5C5;border-radius:8px;padding:12px 14px} .bh-box h3{margin:0 0 6px;font-size:1rem;font-weight:900}
.bh-lh{display:grid;grid-template-columns:1fr 90px 84px;font-size:.7rem;color:#5C5248;padding-bottom:4px;border-bottom:1px solid #E2D5C5}
.bh-lh span:not(:first-child){text-align:end}
.bh-ml{list-style:none;margin:0;padding:0}
.bh-ml li{display:grid;grid-template-columns:minmax(0,1fr) 90px 84px;align-items:center;padding:8px 0;border-bottom:1px solid #f0e7dc;min-height:44px}
.bh-ml li:last-child{border-bottom:0} .bh-links li{grid-template-columns:1fr}
.bh b{font-weight:900} .bh .nm{display:block;font-size:.72rem;color:#5C5248;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:190px}
.bh .px,.bh .nu{text-align:end;font-weight:700;font-size:.85rem} .bh .c{text-align:end;font-weight:700;font-size:.8rem;display:block}
.bh .up{color:#1b7a34} .bh .dn{color:#C8102E}
.bh-tw{overflow-x:auto;background:#fff;border:1px solid #E2D5C5;border-radius:8px}
.bh table{width:100%;border-collapse:collapse}
.bh th{font-size:.72rem;color:#5C5248;font-weight:500;text-align:start;padding:10px 12px;border-bottom:1px solid #E2D5C5}
.bh td{padding:9px 12px;border-bottom:1px solid #f0e7dc;font-size:.85rem} .bh td.rk{color:#5C5248;width:30px} .bh td .c{text-align:start}
.bh-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.bh-tl{list-style:none;margin:0;padding:0 18px 0 0;border-inline-start:2px solid #090909;padding-inline-start:18px}
.bh-tl li{position:relative;padding:0 0 12px} .bh-tl li::before{content:"";position:absolute;inset-inline-start:-25px;top:6px;width:12px;height:12px;border-radius:50%;background:#FFD000;border:2px solid #090909}
.bh-tl p{margin:2px 0 0;font-size:.88rem;line-height:1.75;color:#3d3832}
.bh-src{font-size:.72rem;color:#5C5248}
.bh-disc{margin-top:26px;font-size:.8rem;color:#5C5248;border-top:1px solid #E2D5C5;padding-top:12px}
@media (max-width:1020px){.bh-grid3{grid-template-columns:minmax(0,1fr)}}
@media (max-width:760px){.bh-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.bh-kpi.wide{grid-column:auto}.bh-grid3,.bh-two{grid-template-columns:minmax(0,1fr)}.bh h1{font-size:1.7rem}.bh .nm{max-width:150px}}
"""

CSS += """
.bh .bh-stamp a{margin-inline-start:.6em}
.bh .bh-ratio{display:flex;gap:15px}
.bh .bh-ml li,.bh .bh-lh{column-gap:8px}
.bh .bh-ml .c{text-align:left}
html[lang=en] .bh .bh-ml .c{text-align:right}
.bh .bh-ml .px,.bh .bh-lh span:nth-child(2){text-align:center}
.bh .bh-co{display:flex;align-items:center;gap:8px;min-width:0}
.bh .bh-co>span,.bh .bh-ml li>span,.bh-ctrl label{min-width:0}
.bh a:focus-visible,.bh button:focus-visible,.bh select:focus-visible{outline:3px solid #FFD000;outline-offset:1px}
.bh .bh-co:hover b,.bh-src a,.bh-stamp a,.bh-pair a,.bh td a:not(.bh-co),.bh details a{text-decoration:underline;text-underline-offset:3px}
.bh .bh-logo{width:36px;height:36px;flex:none;object-fit:contain;background:#fff}
.bh .bh-logo.bh-dark{background:#090909;padding:2px}
.bh .bh-res .bh-logo{width:32px;height:32px}
.bh .bh-res .bh-ri{grid-template-columns:38px minmax(0,1fr) auto;align-items:center;text-align:start}
.bh .bh-res .nm{max-width:none;white-space:normal}
.bh .bh-ml .nm{max-width:100%}
.bh .bh-kpi .c{text-align:start;align-self:start}
.bh-target{display:none}
.bh-target:target{display:block;scroll-margin-top:100px}
#bh-pair:not(:empty) ~ .bh-target{display:none}
.bh .bh-ctrl{display:grid;grid-template-columns:1fr 2fr 2fr;gap:12px;margin:12px 0}
.bh .bh-ctrl label,.bh details{font-size:.84rem;font-weight:600}
.bh details{margin:12px 0;line-height:1.9}
.bh details p,.bh .bh-src{font-weight:400;line-height:1.85}
.bh summary,.bh button,.bh select{cursor:pointer}
.bh select,.bh button{padding:7px 10px;display:block;font:inherit;background:#fff;color:#090909;border:1px solid #cdbfae;border-radius:6px;min-height:44px;margin-top:5px}
.bh select{width:100%;text-overflow:ellipsis}
.bh button{font-size:.88rem;font-weight:700}
.bh button:hover{background:#FFD000}
.bh .bh-vs table{table-layout:fixed;overflow-wrap:anywhere}
.bh .bh-vs th,.bh .bh-vs td{vertical-align:top;line-height:1.65}
.bh .bh-vs tr:first-child th{font-weight:800;font-size:.88rem;background:#FBF6EF}
.bh .bh-vs .bh-logo{width:56px;height:48px;display:block;margin:0 0 6px}
.bh .bh-vs small{display:block;color:#5C5248}
.bh .bh-vs tr:first-child th:first-child{width:26%}
.bh .bh-vs a{display:inline-block}
.bh .bh-src{font-size:.8rem}
.bh-plot{width:100%;height:auto;max-height:225px;display:block}
.bh .bh-legend{display:flex;flex-wrap:wrap;font-size:.8rem;gap:8px 18px;margin:5px 0}
.bh-legend span{border-inline-start:8px solid;padding-inline-start:6px}
.bh .bh-sec,#bh-practice{scroll-margin-top:106px}
#bh-practice{border-inline-start:3px solid #FFD000;padding:12px 16px}
#bh-practice .caption{color:inherit;text-align:start;font-size:.92rem;line-height:1.9;overflow-wrap:anywhere}
#bh-practice fieldset{min-width:0;border:none;padding:0;margin:16px 0}
#bh-practice legend{font-weight:700;padding:0}
#bh-practice label{display:flex;align-items:center;gap:8px;cursor:pointer;min-height:44px}
#bh-practice input{width:18px;height:18px;flex-shrink:0;accent-color:#090909}
#bh-practice .bh-answer{border-top:1px solid #E2D5C5;padding-block:8px}
#bh-practice summary{padding:4px 0;font-size:1rem;align-items:center}
#bh-practice summary::after{color:#090909;flex:none;margin-inline-end:6px;transform:none}
#bh-practice[open] summary::after{content:"−";transform:none}
#bh-practice p{color:#3d3832;max-width:none;padding:6px 0;margin:0}
#bh-practice a{color:inherit;text-decoration-color:currentColor}
#bh-practice .caption{font-weight:400}
#bh-practice summary:focus-visible{outline:2px solid #be8900}
.bh .bh-tw .bh-extra[hidden]{display:none}
@media(max-width:760px){
.bh .bh-ctrl{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.bh .bh-ctrl label:first-child{grid-column:1/-1}
.bh .bh-tw td,.bh .bh-tw th,.bh .bh-vs tr:first-child th{padding:8px 5px;font-size:.76rem}
.bh .bh-kpi{padding:10px 8px}
.bh .bh-kpi b{font-size:clamp(.95rem,4vw,1.3rem)}
.bh #bh-top table{table-layout:fixed}
.bh #bh-top th:first-child{width:10%}
.bh #bh-top th:nth-child(2){width:43%}
.bh .bh-logo{width:28px;height:28px}
.bh .bh-ml:not(.bh-links) li,.bh .bh-lh{grid-template-columns:minmax(0,1fr) 78px 70px}
.bh .bh-ml .px,.bh .bh-ml .nu,.bh .bh-ml .c{font-size:.75rem}
.bh .bh-vs tr:first-child th:first-child{width:28%}
.bh .bh-tw .nm{max-width:100%;white-space:normal;overflow-wrap:anywhere}
.bh .bh-qb input{width:100%}
}
"""
