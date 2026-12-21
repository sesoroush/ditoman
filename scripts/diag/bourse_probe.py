"""Read-only probe: which public Tehran-exchange sources answer from a GitHub runner. Writes nothing to the site."""
import re, time, urllib.request, gzip, concurrent.futures as cf, pathlib, socket
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
q="&".join(f"paperTypes[{i}]={t}" for i,t in enumerate(range(1,10)))
U={
"tgju_ajax":"https://call1.tgju.org/ajax.json",
"tgju_bourse":"https://www.tgju.org/bourse",
"rahavard_stocks":"https://rahavard365.com/api/v2/market-data/stocks?last_trade=any",
"rahavard_idx1":"https://rahavard365.com/api/v2/market-data/indices",
"rahavard_idx2":"https://rahavard365.com/api/v2/market-data/indexes",
"rahavard_idx3":"https://rahavard365.com/api/v2/market-data/indexes?last_trade=any",
"sahamyab":"https://www.sahamyab.com/stockwatch",
"shakhesban":"https://www.shakhesban.com/markets/stock",
"tradersarena":"https://tradersarena.ir/",
"bourse24":"https://www.bourse24.ir/",
}
out=pathlib.Path("probe-out"); out.mkdir(exist_ok=True)
def f(kv):
    k,u=kv; t=time.time()
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Accept":"*/*","Accept-Encoding":"gzip"}),timeout=75)
        b=r.read()
        if b[:2]==b"\x1f\x8b": b=gzip.decompress(b)
        (out/k).write_bytes(b)
        return k,f"HTTP {r.status} {len(b)}B {time.time()-t:.1f}s {re.sub(rb'\s+',b' ',b[:160]).decode('utf8','replace')}"
    except Exception as e: return k,f"FAIL {time.time()-t:.1f}s {e}"
with cf.ThreadPoolExecutor(12) as ex:
    for k,v in ex.map(f,U.items()): print("PROBE",k,"|",v,flush=True)
