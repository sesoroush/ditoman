import json,re
d=json.load(open('probe-out/rahavard_stocks'))['data']; print(len(d)); 
for n in('فولاد','فملی','شپنا'):
    for r in d:
        if r['name']==n: print(json.dumps(r,ensure_ascii=False))
from collections import Counter
print(Counter(r.get('exchange_id') for r in d),Counter(str(r.get('trade_date_time'))[:10] for r in d).most_common(5))
st=json.load(open('data/iran/tse/stocks.json'))['companies']; names={r['name'].replace('ي','ی').replace('ك','ک') for r in d}
print('stocks',len(st),'match',sum(c['sym'] in names for c in st),'missing top100',[c['sym'] for c in st[:100] if c['sym'] not in names])
t=json.load(open('probe-out/tgju_ajax'))['current']
for k,v in t.items():
    if re.search('bourse|index|tse|ifb|tedpix',k,re.I): print(k,v)
for f in('tgju_bourse','shakhesban','tradersarena','sahamyab','bourse24'):
    s=open('probe-out/'+f,encoding='utf8',errors='replace').read(); x=re.sub(r'<(script|style).*?</\1>',' ',s,flags=re.S); x=re.sub(r'<[^>]+>',' ',x); x=re.sub(r'\s+',' ',x)
    print('##',f); 
    for m in list(re.finditer('شاخص کل|شاخص كل',x))[:4]: print('  ',x[max(0,m.start()-60):m.start()+180])
