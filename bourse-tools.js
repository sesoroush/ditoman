/* Ditoman exchange tools. Local, dated observations only. */
(() => {
  'use strict';
  const $ = id => document.getElementById('bh-' + id);
  const D = JSON.parse($('data').textContent);
  const en = document.documentElement.dataset.lang === 'en' || document.documentElement.lang === 'en';
  const lang = en ? 'en' : 'fa', tr = (fa, english) => en ? english : fa;
  const escape = s => String(s ?? '').replace(/[&<>"']/g, c =>
    ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'})[c]);
  function link(url, label) {
    if (!/^(https:\/\/|[a-z0-9-]+(?:\.en)?\.html$)/.test(url)) return '';
    return '<a href="' + escape(url) + '">' + escape(label) + '</a>';
  }
  const n = (v, d=0) => Number.isFinite(v) ? '<bdi dir="ltr">' +
    v.toLocaleString(tr('fa-IR','en-US'), {maximumFractionDigits:d}) + '</bdi>' : '—';
  const pct = v => !Number.isFinite(v) ? '—' :
    '<bdi class="' + (v > 0 ? 'up' : v < 0 ? 'dn' : '') + '" dir="ltr">' +
    (v > 0 ? '+' : '') + n(v, 2) + tr('٪', '%') + '</bdi>';
  const dates = new Intl.DateTimeFormat(tr('fa-IR-u-ca-persian','en-GB'),
    {day:'numeric', month:'short', year:'numeric', timeZone:'UTC'});
  const date = d => d ? dates.format(new Date(d + 'T12:00:00Z')) : '—';
  const group = c => c.group[+en];
  const symbol = c => en ? c.id.slice(4,8) : c.sym;
  const name = c => en ? c.en : c.sym + ' · ' + c.fa;
  const companies = new Map(D.rows.map(c => [c.id,c]));
  const sectors = new Map();
  for (const c of D.rows) {
    if (!c.sector || c.cap === null) continue;
    const k = c.branch + '/' + c.sector;
    if (!sectors.has(k)) sectors.set(k, {name:group(c), members:[]});
    sectors.get(k).members.push(c);
  }

  function art(c) {
    const a = c.art?.[lang];
    return a ? '<img class="bh-logo' + (a.dark ? ' bh-dark' : '') + '" src="' + escape(a.path) + '" alt="' +
      escape(a.alt || c[lang]) + '" title="' + escape(a.credit) + '">' : '';
  }
  function table(header, rows) {
    return '<div class="bh-tw bh-vs"><table><thead><tr>' +
      header.map(h => '<th scope="col">' + h + '</th>').join('') +
      '</tr></thead><tbody>' + rows.map(([label, ...cells]) =>
        '<tr><th scope="row">' + label + '</th>' +
        cells.map(v => '<td>' + v + '</td>').join('') + '</tr>').join('') + '</tbody></table></div>';
  }
  function pairTable(pair, title, labels, fields) {
    return table([title, ...labels], fields.map(([label,fn]) => [label,...pair.map(fn)]));
  }
  const pair = ['IRO1MSMI0001','IRO1FOLD0001'];
  const groups = [...sectors.keys()].slice(0,2);
  const selected = () => $('mode').value === 'groups' ? groups : pair;
  const first = $('a'), second = $('b');
  function choose(savedDates) {
    const stocks = selected() === pair;
    const options = [...(stocks ? companies : sectors)].map(([k,c]) =>
      [k, stocks ? name(c) : c.name]).sort((a,b) => a[1].localeCompare(b[1],lang));
    [first,second].forEach((el,i) => {
      el.replaceChildren(...options.map(([k,label]) => new Option(label,k)));
      el.value = selected()[i];
    });
    drawPair(savedDates);
  }
  for (const opt of $('mode').options) opt.textContent = opt.dataset[lang];
  $('mode').onchange = () => choose();
  [first,second].forEach((el,i) => {
    el.onchange = () => {
      const current = selected();
      if (el.value === current[1-i]) current[1-i] = current[i];
      current[i] = el.value;
      first.value = current[0]; second.value = current[1];
      drawPair();
    };
  });

  function drawGroups() {
    const gs = groups.map(k => sectors.get(k));
    const sum = (g,key) => g.members.reduce((v,c) => v+c[key],0);
    return pairTable(gs, tr('صنعت','Sector'), gs.map(g => escape(g.name)), [
      [tr('نماد دارای قیمت','Priced shares'), g => n(g.members.length)],
      [tr('معامله‌شده','Traded'), g => n(g.members.filter(c => c.traded).length)],
      [tr('صعودی / نزولی','Up / down'), g => n(g.members.filter(c => c.change > 0).length) +
        ' / ' + n(g.members.filter(c => c.change < 0).length)],
      [tr('ارزش بازار','Market cap'), g => n(sum(g,'cap'),1)],
      [tr('ارزش معاملات','Turnover'), g => n(sum(g,'value'),1)],
      [tr('بزرگ‌ترین شرکت','Largest company'), g => art(g.members[0]) + escape(name(g.members[0]))]
    ]) + '<p class="bh-src">' + tr('گروه‌بندی صنایع بر اساس فهرست شرکت‌های دیتومان است. این ارقام فقط نمادهای دارای قیمت را پوشش می‌دهند.',
      'Ditoman industry groups cover priced stocks only.') + '</p>';
  }
  function sources(c) {
    const refs = [link('https://www.codal.ir/ReportList.aspx?search&Symbol=' + encodeURIComponent(c.sym),
      tr('جست‌وجو در کدال','Search Codal'))];
    if (c.ins) refs.push(link('https://www.tsetmc.com/instInfo/' + c.ins,'TSETMC'));
    if (c.page) refs.push(link(c.page + tr('.html','.en.html'), tr('پرونده شرکت','Company profile')));
    if (c.art?.[lang]) {
      const asset = c.art[lang];
      refs.push(link(asset.source,tr('منبع تصویر','Image credit')) + '<small>' + escape(asset.credit) + '</small>');
    }
    return refs.join('<br>');
  }
  function reports(c) {
    return (D.reports[c.id] || []).map(([d,title,url]) =>
      link(url, (en ? 'Codal filing' : title) + ' · ' + d)).join('<br>') || '—';
  }
  function peers(cs) {
    const examples = {
      IRO1MSMI0001: ['Freeport-McMoRan',25915,2204,
        'https://www.sec.gov/Archives/edgar/data/831259/000083125926000012/fcx-20251231.htm'],
      IRO1FOLD0001: ['Nucor',32494,1744,
        'https://www.sec.gov/Archives/edgar/data/73309/000119312526127746/d51842dars.pdf#page=6']
    };
    const rows = cs.filter(c => examples[c.id]).map(c => {
      const [peer,sales,profit,url] = examples[c.id];
      return [escape(name(c)) + ' · ' + link(url,peer),n(sales),n(profit)];
    });
    if (!rows.length) return '';
    return '<details><summary>' + tr('شرکت‌های بین‌المللی هم‌صنعت','International peers') +
      '</summary><p>' + tr('سال مالی ۲۰۲۵، میلیون دلار. دوره و مبنای گزارشگری این شرکت‌ها با شرکت‌های ایرانی متفاوت است.',
      'FY 2025, USD million. Reporting periods and accounting bases differ from the Iranian statements.') +
      '</p>' + table([tr('شرکت و همتای خارجی','Company and peer'), tr('درآمد','Revenue'),
        tr('سود منتسب به سهام عادی','Income attributable to common shares')], rows) + '</details>';
  }
  function drawPair(savedDates) {
    if (selected() === groups) {
      $('pair').innerHTML = drawGroups();
      return;
    }
    const cs = pair.map(id => companies.get(id));
    const statement = c => D.statements[c.id];
    const fields = [
      ['ISIN', c => escape(c.id)],
      [tr('صنعت','Sector'), c => escape(group(c))],
      [tr('آخرین معامله','Last traded'), c => date(c.last)],
      [tr('پایانی، تومان','Close, toman'), c => n(c.close,1)],
      [tr('تغییر روز','Daily change'), c => c.traded ? pct(c.change) :
        (c.cap ? tr('بدون معامله','No trade') : '—')],
      [tr('ارزش بازار','Market cap'), c => n(c.cap,1)],
      [tr('ارزش معاملات','Turnover'), c => n(c.value,2)],
      [tr('حجم معاملات، سهم','Volume, shares'), c => n(c.volume)],
      [tr('تعداد معاملات','Trades'), c => n(c.count)],
      [tr('سود هر سهم، ریال','EPS, rial'), c => n(c.eps,2)],
      ['P/E', c => n(c.pe,2)]
    ];
    if (D.fx) fields.splice(5,0,[tr('ارزش تقریبی، میلیون دلار','Est. cap, USD million') +
      '<small>' + tr('دلار آزاد در ','USD rate on ') + date(D.fxday) + ' · ' + n(D.fx) + tr(' تومان',' toman') + '</small>',
      c => c.cap && c.last === D.date ? n(c.cap * 1000 / D.fx,1) : '—']);
    if (cs.some(statement)) fields.push(
      [tr('دوره مالی، تقویم شمسی','Reporting period, Solar Hijri'), c => {
        const s = statement(c);
        return s ? link(s.url, s.months + tr(' ماه تا ',' months to ') + s.end) : '—';
      }],
      [tr('درآمد عملیاتی','Operating revenue'), c => n(statement(c)?.revenue / 10000,1)],
      [tr('سود خالص','Net profit'), c => n(statement(c)?.profit / 10000,1)],
      [tr('حاشیه سود خالص','Net margin'), c => {
        const s = statement(c);
        return s?.revenue > 0 ? n(100*s.profit/s.revenue,2) + tr('٪','%') : '—';
      }]);
    if (cs.some(c => c.sales)) fields.push([link('https://imi100.imi.ir/Ranking/p/500',
      tr('فروش ۱۴۰۳، IMI','Sales, 1403 SH · IMI')), c => n(c.sales)]);
    if (cs.some(c => c.exports)) fields.push([tr('صادرات مستند','Reported exports'), c =>
      c.exports ? link(c.exports.url,c.exports[lang]) : '—']);
    if (cs.some(c => c.facts)) fields.push([tr('فعالیت و تولید','Operations'), c =>
      c.facts?.map(([k,v]) => escape(k[lang]) + ' · ' + escape(v[lang])).join('<br>') || '—']);
    if (cs.some(c => D.reports[c.id])) fields.push([tr('اطلاعیه‌های ثبت‌شده','Archived filings'),reports]);
    fields.push([tr('منابع و جزئیات','Sources and details'),sources]);
    $('pair').innerHTML = pairTable(cs,tr('شرکت','Company'),cs.map(c => art(c) + escape(name(c))), fields) + peers(cs);
    loadReturns(cs, savedDates);
  }

  const search = $('in'), box = $('res');
  search.placeholder = tr('مثلاً فولاد یا فملی','Try Mobarakeh or FOLD');
  const normal = s => s.toLowerCase().replace(/ك/g,'ک').replace(/[يى]/g,'ی')
    .replace(/[آأإ]/g,'ا').replace(/[\s‌ـ.,()\-]/g,'');
  const lookup = D.rows.map(c => [c,[c.sym,c.fa,c.en,c.id,symbol(c),c.id.slice(4,8),c.id.slice(4,8)+'1'].map(normal)]);
  let active = -1;
  function close() {
    box.hidden = true; active = -1;
    search.setAttribute('aria-expanded','false');
    search.removeAttribute('aria-activedescendant');
  }
  function searchNow() {
    const q = normal(search.value);
    close();
    if (!q) return;
    const found = [];
    for (const [c,keys] of lookup) {
      const rank = keys.includes(q) ? 0 : keys.some(k => k.startsWith(q)) ? 1 :
        keys.some(k => k.includes(q)) ? 2 : 3;
      if (rank < 3) found.push({rank,c});
    }
    found.sort((a,b) => a.rank-b.rank);
    box.innerHTML = found.slice(0,12).map(({c},i) =>
      '<a class="bh-ri" id="bho'+i+'" role="option" aria-selected="false" href="#stock-' + c.id + '">' +
      '<span>' + art(c) + '</span><span><b>' + escape(symbol(c)) + '</b><span class="nm">' +
      escape(c[lang]) + '</span></span><span class="px">' + n(c.close,1) +
      '<br>' + pct(c.change) + '</span></a>').join('') || '<div class="bh-rh">' +
        tr('شرکتی پیدا نشد','No matching companies') + '</div>';
    box.hidden = false;
    search.setAttribute('aria-expanded','true');
  }
  search.addEventListener('input',searchNow);
  search.addEventListener('focus',searchNow);
  search.addEventListener('keydown',e => {
    if (e.key === 'Escape' || e.key === 'Tab') return close();
    if (box.hidden || e.isComposing) return;
    const opts = box.querySelectorAll('a');
    if (!opts.length) return;
    if (e.key === 'Enter') {e.preventDefault(); opts[Math.max(0,active)].click(); return;}
    if (!['ArrowDown','ArrowUp'].includes(e.key)) return;
    e.preventDefault();
    active = e.key === 'ArrowDown' ? (active+1)%opts.length : (active<=0 ? opts.length-1 : active-1);
    opts.forEach((a,i) => {
      a.classList.toggle('act',i===active);
      a.setAttribute('aria-selected',String(i===active));
    });
    search.setAttribute('aria-activedescendant',opts[active].id);
    opts[active].scrollIntoView({block:'nearest'});
  });
  document.addEventListener('click', e => {
    if (!e.target.closest('#bhq')) close();
    const a = e.target.closest('.bh a[href^="#stock-"]');
    if (a && !e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey) {
      e.preventDefault();
      close();
      if (location.hash === a.hash) jump(); else location.hash = a.hash;
    }
  });
  $('learn').querySelector('a[href="#bh-practice"]').onclick = () => { $('practice').open = true; };
  function jump() {
    if (location.hash === '#bh-practice') {
      $('practice').open = true;
      $('practice').scrollIntoView({block:'start'});
      return;
    }
    const saved = /^#bh-practice\/(IR[A-Z0-9]{10})\/(IR[A-Z0-9]{10})\/(\d{4}-\d{2}-\d{2})\/(\d{4}-\d{2}-\d{2})$/.exec(location.hash);
    if (saved && saved[1] !== saved[2] && companies.has(saved[1]) && companies.has(saved[2])) {
      pair.splice(0, 2, saved[1], saved[2]);
      $('mode').value = 'stocks';
      $('practice').open = true;
      choose(saved.slice(3));
      $('practice').scrollIntoView({block:'start'});
      return;
    }
    const id = location.hash.slice(7);
    if (!location.hash.startsWith('#stock-') || !companies.has(id)) return;
    if (pair[1] === id) pair[1] = pair[0];
    pair[0] = id;
    $('mode').value = 'stocks';
    choose();
    first.focus({preventScroll:true});
    $('compare').scrollIntoView({block:'start'});
  }
  $('more').onclick = () => {
    const show = $('more').getAttribute('aria-expanded') === 'false';
    document.querySelectorAll('#bh-top .bh-extra').forEach(el => {el.hidden = !show;});
    $('more').setAttribute('aria-expanded',String(show));
    $('more').textContent = show ? tr('نمایش ۲۰ شرکت','Show top 20') : tr('نمایش ۱۰۰ شرکت','Show top 100');
    if (!show) $('top').scrollIntoView();
  };

  const cache = new Map();
  function fetchJSON(path) {
    if (!cache.has(path)) cache.set(path, fetch(path).then(res => {
      if (!res.ok) throw new Error('Data unavailable');
      return res.json();
    }).catch(err => {cache.delete(path); throw err;}));
    return cache.get(path);
  }
  async function prices(key) {
    const data = await fetchJSON('market/series/' + key + '.json');
    if (data.unit !== 'toman' || data.key !== key) throw new Error('Unexpected units');
    return Object.fromEntries(data.data);
  }
  const valid = x => Number.isFinite(x) && x > 0;
  let generation = 0, series = [], days = [];
  const period = $('period'), from = $('from'), to = $('to'), result = $('result');
  const month = day => D.cpi.find(([a,b]) => a <= day && day <= b);
  for (const [k,label] of [
    ['cpi',tr('با پوشش تورم','With CPI')],['1',tr('یک ماه','1 month')],['3',tr('سه ماه','3 months')],
    ['6',tr('شش ماه','6 months')],['12',tr('یک سال','1 year')],['all',tr('کل سابقه مشترک','All common dates')],
    ['custom',tr('انتخاب دستی','Custom')]]) period.add(new Option(label,k));
  async function loadReturns(cs, savedDates) {
    $('case').replaceChildren();
    const id = ++generation;
    from.replaceChildren(); to.replaceChildren();
    period.disabled = from.disabled = to.disabled = true;
    $('series').textContent = cs.map(name).join(' · ') + tr(' · انتخاب در ابزار مقایسه شرکت‌ها',' · Select shares in Compare companies');
    result.textContent = tr('در حال دریافت سابقه…','Loading history…');
    try {
      const [a,b,usd,gold] = await Promise.all([
        ...cs.map(async c => {
          const bucket = c.id.charCodeAt(5) % 16;
          return (await fetchJSON('market/exchange/raw-' + bucket + '.json'))[c.id] || {};
        }), prices('usd_free').catch(() => ({})),prices('gold18_gram').catch(() => ({}))]);
      if (id !== generation) return;
      days = Object.keys(a).filter(d => d <= D.date && valid(a[d]) && valid(b[d])).sort();
      if (days.length < 2) {
        result.textContent = tr('برای این دو سهم، دو روز معاملاتی مشترک در دسترس نیست.','These stocks lack two shared trading dates.');
        return;
      }
      series = [[name(cs[0]),a,'#101010'],[name(cs[1]),b,'#be8900'],
        [tr('دلار آزاد','USD'),usd,'#6d6256'],[tr('طلای ۱۸ عیار','18K gold'),gold,'#a85b23']];
      for (const el of [from,to]) el.replaceChildren(...days.map(d => new Option(date(d),d)));
      period.disabled = from.disabled = to.disabled = false;
      const covered = days.filter(d => month(d) && valid(usd[d]) && valid(gold[d]));
      const hasCPI = covered.length > 1 && month(covered[0]) !== month(covered.at(-1));
      period.options[0].disabled = !hasCPI;
      if (savedDates) {
        period.value = 'custom';
        [from.value, to.value] = savedDates;
        if (!from.value || !to.value || from.value >= to.value) {
          result.textContent = tr('بازهٔ ذخیره‌شده موجود نیست. بازهٔ دیگری انتخاب کنید.',
            'Saved dates unavailable. Choose a different period.');
        } else renderReturns();
        $('practice').scrollIntoView({block:'start'});
        return;
      }
      if ((!hasCPI && period.value === 'cpi') || period.value === 'custom') period.value = 'all';
      setPeriod();
    } catch (e) {
      if (id === generation) result.textContent = tr('سابقه بارگیری نشد. دوباره تلاش کنید.','History unavailable. Please try again.');
    }
  }
  function setPeriod() {
    if (period.value === 'custom') return;
    let pool = days;
    if (period.value === 'cpi') {
      pool = days.filter(d => month(d) && series.every(([,data]) => valid(data[d])));
    }
    if (Number(period.value)) {
      const both = days.filter(d => series.every(([,data]) => valid(data[d])));
      if (both.length >= 2) pool = both;
    }
    const last = pool.at(-1);
    let start = pool[0];
    if (Number(period.value)) {
      const target = new Date(last + 'T12:00:00Z');
      const day = target.getUTCDate();
      target.setUTCDate(1);
      target.setUTCMonth(target.getUTCMonth() - Number(period.value));
      const limit = new Date(Date.UTC(target.getUTCFullYear(),target.getUTCMonth()+1,0)).getUTCDate();
      target.setUTCDate(Math.min(day,limit));
      const iso = target.toISOString().slice(0,10);
      start = pool.find(d => d >= iso);
      if (pool[0] > iso || start === last) {
        $('case').replaceChildren();
        from.value = ''; to.value = last;
        result.textContent = tr('سابقه برای این بازه کافی نیست. بازه کوتاه‌تر یا دستی را انتخاب کنید.',
          'Insufficient history for this period. Choose a shorter or custom range.');
        return;
      }
    }
    from.value = start; to.value = last;
    renderReturns();
  }
  period.onchange = setPeriod;
  from.onchange = to.onchange = () => {period.value = 'custom'; renderReturns();};

  function chart(dates,available) {
    const points = available.map(([,data]) => dates.map(d => valid(data[d]) ? 100*data[d]/data[dates[0]] : null));
    const numbers = points.flat().filter(Number.isFinite);
    const low = Math.min(98,...numbers), high = Math.max(102,...numbers);
    const y = v => (177-(v-low)/(high-low)*158).toFixed(2);
    const x = i => (52 + 628*i/(dates.length-1)).toFixed(2);
    let svg = '<svg class="bh-plot" viewBox="0 0 700 195" role="img" aria-label="' +
      tr('مسیر قیمت در روزهای معاملاتی مشترک، مبنای آغاز ۱۰۰','Price index, 100 at start, shared trading sessions') + '" dir="ltr">';
    for (const v of [low,100,high]) {
      if (v !== 100 && Math.abs(y(v)-y(100)) < 20) continue;
      svg += '<path stroke="#ded3c6" d="M50 ' + y(v) + 'H680"/><text x="44" y="' + y(v) +
        '" direction="ltr" text-anchor="end" dominant-baseline="middle" font-size="16">' + v.toFixed(0) + '</text>';
    }
    points.forEach((vals,j) => {
      const path = vals.map((v,i) => v == null ? '' :
        (i === 0 || vals[i-1] == null ? 'M':'L') + x(i) + ' ' + y(v)).join(' ');
      svg += '<path d="' + path + '" fill="none" stroke="' + available[j][2] +
        '" stroke-width="2.3"' + (j>=2 ? ' stroke-dasharray="6 3"' : '') + '/>';
    });
    return '<div class="bh-box"><div class="bh-legend">' +
      available.map(([label,,color]) => '<span style="border-color:' + color + '">' + escape(label) + '</span>').join('') +
      '</div>' + svg + '</svg><p class="bh-src">' + tr('مبنای شروع ۱۰۰ · از چپ به راست، به ترتیب جلسات مشترک دو سهم',
        'Start = 100 · Shared sessions from left to right') + '</p></div>';
  }
  function renderReturns() {
    const a = from.value, b = to.value;
    $('case').replaceChildren();
    if (!a || !b || a >= b) {
      result.textContent = tr('تاریخ شروع باید پیش از پایان باشد.','Select a start date before the end date.');
      return;
    }
    const x = month(a), y = month(b);
    const infl = x && y && x !== y && valid(x[2]) && valid(y[2]) ? y[2]/x[2] : null;
    const rows = series.map(([label,data]) => {
      const mult = valid(data[a]) && valid(data[b]) ? data[b]/data[a] : null;
      return [escape(label),n(data[a],1),n(data[b],1),mult ? pct((mult-1)*100) : '—',
        infl && mult ? pct((mult/infl-1)*100) : '—'];
    });
    rows.push([tr('شاخص قیمت مصرف‌کننده','Consumer prices'), x ? link(x[3],String(x[2])) : '—',
      y ? link(y[3],String(y[2])) : '—',infl ? pct((infl-1)*100) : '—','—']);
    const shown = series.filter(([,data]) => valid(data[a]) && valid(data[b]));
    result.innerHTML = chart(days.filter(d => d >= a && d <= b),shown) +
      table([tr('تومان / شاخص','Toman / index'),date(a),date(b),tr('تغییر','Change'),tr('تغییر واقعی تقریبی','Est. real change')],rows) +
      (shown.length < 4 ? '<p class="bh-src">' + tr('دادهٔ دلار یا طلا در یکی از دو تاریخ وجود ندارد. قیمت روز دیگری جایگزین نشده است.', 'USD or gold is missing on an endpoint. No other day’s price was used.') + '</p>' : '') +
      '<p class="bh-src">' + (infl ? tr('تغییر واقعی تقریبی از تقسیم نسبت قیمت بر نسبت شاخص قیمت مصرف‌کننده محاسبه شده است.',
        'Estimated real change divides the price ratio by the monthly CPI ratio and subtracts one.') :
        tr('برای این دو تاریخ، تورم دو ماه متمایز در دسترس نیست.','Two distinct monthly CPI observations are unavailable.')) + '</p>';
    practice(a, b, infl);
  }
  // Build the exercise from the exact endpoints used by the table. No account or score storage.
  function practice(a, b, infl) {
    const box = $('case');
    const [[left, p], [right, q]] = series;
    const r = (p[b] / p[a] - 1) * 100, s = (q[b] / q[a] - 1) * 100;
    const gap = Math.abs(r - s);
    const spread = gap < 0.005 ? tr('کمتر از ۰٫۰۰۵ واحد درصد','Under 0.005 percentage points') :
      n(gap,2) + tr(' واحد درصد',' percentage points');
    const value = x => n(x,1) + tr(' تومان',' toman');
    const question = [
      [tr('برای محاسبهٔ بازده قیمتی ','To find the price return of ') + escape(left) +
        tr('، تغییر قیمت را بر چه عددی تقسیم می‌کنید؟',', what should you divide the price change by?'),
        [tr('قیمت شروع','Starting price'),tr('قیمت پایان','Ending price'),tr('میانگین دو قیمت','Average of the prices')],
        tr('مبنای محاسبه، قیمت شروع است.','Use the starting price as the base.') + ' ' +
        '<bdi dir="ltr">(' + n(p[b],1) + ' ÷ ' + n(p[a],1) + ' − 1) × 100 ≈ ' + pct(r) + '</bdi>'],
      [tr('فاصلهٔ بازده قیمتی دو سهم چقدر است؟','How far apart are the two price returns?'),
        [spread, n(gap > 0.02 ? gap/2 : gap+1,2) + tr(' واحد درصد',' percentage points'), n(gap > 0.02 ? gap*2 : gap+5,2) + tr(' واحد درصد',' percentage points')],
        escape(left) + ' ' + pct(r) + ' · ' + escape(right) + ' ' + pct(s) + '. ' +
        tr('قدر مطلق اختلاف دو بازده پیش از گرد کردن، ','The absolute difference before rounding is ') + spread + tr(' است.','.')],
      infl ? [tr('برای برآورد تغییر قدرت خرید چه محاسبه‌ای لازم است؟','How can we estimate the change in purchasing power?'),
        [tr('تقسیم نسبت قیمت سهم بر نسبت شاخص قیمت مصرف‌کننده، سپس کسر یک','Divide the stock price ratio by the CPI ratio, then subtract one'),
         tr('جمع بازده قیمتی و نرخ تورم','Add price return and inflation'),
         tr('تقسیم بازده درصدی سهم بر نرخ تورم','Divide the percentage return by the inflation rate')],
        tr('با شاخص ماهانه، تغییر واقعی تقریبی برای ','Using monthly CPI, the estimated real change for ') +
          escape(left) + ' ' + pct((p[b]/p[a]/infl-1)*100) + tr(' است.','.')]:
        [tr('برای مقایسه با تورم چه داده‌ای کم داریم؟','What is missing for an inflation comparison?'),
         [tr('شاخص قیمت مصرف‌کننده برای دو ماه متمایز','CPI observations for two distinct months'),
          tr('آخرین قیمت دلار','The latest dollar rate'),tr('حجم معاملات دو سهم','Trading volume for both shares')],
         tr('شاخص ماهانه برای هر دو ماه لازم است. تورم نامعلوم را صفر نمی‌گیریم.',
           'Both monthly readings are needed. Missing inflation is not zero.')]
    ];
    const today = new Date();
    const review = [
      [7,tr('قیمت شروع را پیدا کنید و بازده سهم دوم را دوباره حساب کنید.','Recalculate the second return from its starting price.')],
      [30,tr('قیمت پایانی یک روز را در سابقهٔ معاملات و سایت بورس تطبیق دهید. واحد ریال و تومان را بررسی کنید.',
        'Cross-check one closing price in the archive and on TSETMC. Check rial and toman units.')],
      [90,tr('دو سهم جدید انتخاب کنید و اختلاف بازده آن‌ها را در یک بازهٔ مشترک توضیح دهید.',
        'Choose two different stocks and explain their return gap over the same dates.')]
    ].map(([offset, task]) => {
      const d = new Date(Date.UTC(today.getFullYear(),today.getMonth(),today.getDate()+offset));
      return [d.toISOString().slice(0,10),task,offset];
    });
    const orders = question.map(([,choices]) => {
      const order = choices.map((_,i) => i);
      for (let i=order.length-1;i>0;i--) {
        const j = Math.floor(Math.random()*(i+1));
        [order[i],order[j]] = [order[j],order[i]];
      }
      return order;
    });
    box.innerHTML = '<p><b>' + date(a) + ' – ' + date(b) + '</b><br>' +
      series.slice(0,2).map(([label, prices]) => escape(label) + ' · ' + value(prices[a]) +
        tr(' تا ',' to ') + value(prices[b])).join('<br>') + '</p>' +
      '<form>' + question.map(([title, choices],i) =>
        '<fieldset><legend>' + n(i+1) + '. ' + title + '</legend>' + orders[i].map(j =>
          '<label><input required type="radio" name="q' + i + '" value="' + j + '"><span>' +
          choices[j] + '</span></label>').join('') + '</fieldset>').join('') +
      '<button type="submit">' + tr('بررسی پاسخ‌ها','Check answers') + '</button></form>' +
      '<div id="bh-feedback" tabindex="-1" aria-live="polite"></div>';
    const form = box.querySelector('form'), feedback = $('feedback');
    form.onchange = () => feedback.replaceChildren();
    form.onsubmit = event => {
      event.preventDefault();
      const answers = new FormData(form);
      const correct = question.map((_,i) => answers.get('q'+i) === '0');
      feedback.innerHTML = '<p><b>' + tr('پاسخ درست','Correct answers') + ' · ' + n(correct.filter(Boolean).length) +
        ' / ' + n(question.length) + '</b></p>' +
        question.map(([,choices,why],i) => '<div class="bh-answer"><b>' + n(i+1) + ' · ' +
          (correct[i] ? tr('درست','Correct') : tr('نیاز به مرور','Review')) + '</b> · ' +
          choices[0] + '<br>' + why + '</div>').join('') +
        '<h3>' + tr('مرور پیشنهادی','Suggested review') + '</h3>' +
        review.map(([d, task, offset]) => '<p><b>' + tr('روز ','Day ') + n(offset) + ' · ' + date(d) + '</b> · ' + task + '</p>').join('') +
        '<button type="button">' + tr('دریافت سه یادآور تقویم (ICS)','Download three calendar reminders (ICS)') + '</button>';
      feedback.querySelector('button').onclick = () => calendar(review, a, b);
      feedback.focus();
    };
  }

  function calendar(review, a, b) {
    const stamp = new Date().toISOString().replace(/[-:]/g,'').slice(0,15) + 'Z';
    const route = 'https://ditoman.com/bourse' + (en ? '.en' : '') + '.html#bh-practice/' + pair.join('/') + '/' + a + '/' + b;
    const rows = ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Ditoman//Stock practice//'+lang.toUpperCase()];
    const context = pair.join(' / ') + ' · ' + a + ' – ' + b;
    for (const [d, task, offset] of review) {
      rows.push('BEGIN:VEVENT','UID:'+pair.join('-')+'-'+a+'-'+b+'-'+offset+'-'+d+'@ditoman.com',
        'DTSTAMP:'+stamp,'DTSTART;VALUE=DATE:'+d.replace(/-/g,''),'TRANSP:TRANSPARENT',
        'SUMMARY:'+tr('دیتومان · مرور بازده سهام','Ditoman · Review stock returns'),
        'DESCRIPTION:'+task.replace(/[,;]/g,'\\$&')+'\\n'+context+'\\n'+route, 'URL:'+route,'END:VEVENT');
    }
    rows.push('END:VCALENDAR','');
    // Keep each physical line under 75 octets, including continuation spaces.
    const encoder = new TextEncoder();
    const content = rows.map(row => {
      let line = '', size = 0;
      for (const c of row) {
        const bytes = encoder.encode(c).length;
        if (size+bytes > 74) { line += '\r\n '; size = 1; }
        line += c; size += bytes;
      }
      return line;
    }).join('\r\n');
    const file = document.createElement('a');
    file.href = URL.createObjectURL(new Blob([content],{type:'text/calendar;charset=utf-8'}));
    file.download = 'ditoman-stock-review.ics';
    file.click();
    setTimeout(() => URL.revokeObjectURL(file.href),60000);
  }
  choose();
  addEventListener('hashchange',jump);
  jump();
})();
