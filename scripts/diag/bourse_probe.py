"""Read-only probe: which public Tehran-exchange sources answer from a GitHub runner. Writes nothing to the site."""
import re, time, urllib.request, gzip, concurrent.futures as cf, pathlib, socket
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
q="&".join(f"paperTypes[{i}]={t}" for i,t in enumerate(range(1,10)))
U={
"tsetmc_mw":f"https://cdn.tsetmc.com/api/ClosingPrice/GetMarketWatch?market=0&{q}&showTraded=false&withBestLimits=true",
"tsetmc_index":"https://cdn.tsetmc.com/api/Index/GetIndexB1LastAll/All/1",
"tsetmc_overview":"https://cdn.tsetmc.com/api/MarketData/GetMarketOverview/1",
"tsetmc_old_plus":"http://old.tsetmc.com/tsev2/data/MarketWatchPlus.aspx?h=0&r=0",
"tsetmc_old_init":"http://old.tsetmc.com/tsev2/data/MarketWatchInit.aspx?h=0&r=0",
"tsetmc_members_xls":"http://members.tsetmc.com/tsev2/excel/MarketWatchPlus.aspx?d=0",
"tse_json7":"https://tse.ir/json/MarketWatch/data_7.json",
"tse_json1":"https://tse.ir/json/MarketWatch/data_1.json",
"tse_home":"https://tse.ir/",
"ifb_home":"https://www.ifb.ir/",
"tgju_ajax":"https://call1.tgju.org/ajax.json",
"tgju_stocks":"https://www.tgju.org/stocks",
"tgju_bourse":"https://www.tgju.org/bourse",
"tgju_stock_profile":"https://www.tgju.org/stocks/instance/%D9%81%D9%88%D9%84%D8%A7%D8%AF",
"rahavard_stocks":"https://rahavard365.com/api/v2/market-data/stocks?last_trade=any",
"rahavard_stock_page":"https://rahavard365.com/stock",
"sahamyab":"https://www.sahamyab.com/stockwatch",
"shakhesban":"https://www.shakhesban.com/markets/stock",
"fipiran":"https://www.fipiran.ir/",
"tradersarena":"https://tradersarena.ir/",
"bourse24":"https://www.bourse24.ir/",
"boursepress":"https://boursepress.ir/",
"boursenews":"https://www.boursenews.ir/",
"sena":"https://www.sena.ir/",
"nabzebourse":"https://nabzebourse.com/",
"donya":"https://donya-e-eqtesad.com/",
"eghtesadnews":"https://www.eghtesadnews.com/",
"codal":"https://www.codal.ir/",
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
