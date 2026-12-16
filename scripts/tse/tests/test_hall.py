"""Offline checks for the market snapshot and the daily updater."""
import copy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tse import model, media, refresh


class HallTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snap = model.snapshot()
        cls.cs = media.catalogue(model.issuers(cls.snap))
        cls.series = model.archive()

    def test_date_and_identity(self):
        day = self.snap['date']
        self.assertEqual(len(self.cs), len({c['id'] for c in self.cs}))
        for key in model.INDEX:
            self.assertEqual(max(self.series[key]), day)
        for c in self.cs:
            if c['cap'] is None:
                self.assertIsNone(c['change'])
                continue
            if c['traded']:
                self.assertGreater(c['value'], 0)
                self.assertEqual(c['last'], day)
                self.assertEqual(self.series[c['id']][day], c['close'])
            else:
                self.assertEqual(c['value'], 0)
                self.assertIsNone(c['change'])
                self.assertNotEqual(c['last'], day)
            self.assertAlmostEqual(c['cap'], c['close'] * c['shares'] / 1e9)

    def test_small_trades_and_coverage(self):
        row = dict(ztt=1, qtj=7, qtc=700, pcl=100, py=80, ztd=1e8, flow=1, insCode='92345678901234')
        rec = model.quote(row)
        self.assertTrue(rec['traded'])
        self.assertEqual(rec['change'], 25)
        self.assertEqual(rec['cap'], 1)
        self.assertEqual(rec['value'], 7e-8)
        row['py'] = 0
        self.assertIsNone(model.quote(row)['change'])
        info = model.stats(self.cs)
        self.assertEqual(info['traded'], sum(info[k] for k in ('up','down','flat','missing')))
        self.assertEqual(info['covered'], len(self.snap['rows']))
        self.assertGreater(info['covered'], 700)

    def test_profiles_and_attribution(self):
        by_sym = {c['sym']:c for c in self.cs}
        self.assertEqual(by_sym['سامان']['page'], 'bank-saman')
        self.assertNotEqual(by_sym['فرابورس']['page'], 'bank-saman')
        self.assertEqual(by_sym['فولاد']['page'], 'mobarakeh-steel')
        self.assertEqual(by_sym['فملی']['page'], 'nicico')
        self.assertNotEqual(by_sym['دارو']['page'], by_sym['وپخش']['page'])
        for c in self.cs:
            for art in c.get('art',{}).values():
                self.assertTrue(art['source'] and art['credit'])
                self.assertTrue((model.ROOT / art['path']).stat().st_size)
        self.assertNotIn('IRO1DARO0001', {c['id'] for c in self.cs if c['sales']})

    def test_mixed_and_partial_rejected(self):
        prior = self.snap
        with self.assertRaises(ValueError):
            refresh.validate(prior['rows'], prior, '2000-01-01')
        with self.assertRaises(ValueError):
            refresh.validate({}, prior, prior['date'])
        fixture = {str(b*1000+i):dict(flow=b,pcl=100 if i < 25 else 1,ztd=10,
                   insCode=i,qtj=10,ztt=1,py=2,qtc=45) for b in (1,2,4) for i in range(100)}
        old = dict(rows=fixture,date=prior['date'])
        refresh.validate(fixture, old, old['date'])
        with self.assertRaisesRegex(ValueError,'market value'):
            refresh.validate({k:v for k,v in fixture.items() if v['insCode'] not in (23,24)},old,old['date'])
        with self.assertRaisesRegex(ValueError,'mixed'):
            refresh.validate({k:dict(v, dEven=20190101) for k,v in fixture.items()},old,old['date'])

    def test_persian_artwork_stays_off_english_page(self):
        # The text is part of the image, so browser text checks cannot see it.
        items = {c['id']: c for c in media.catalogue(model.issuers(self.snap))}
        for ticker in ('IRO3DIBZ0001', 'IRO1ASIA0001', 'IRO1BALB0001',
                       'IRO1BARZ0001', 'IRO3ATAP0001', 'IRO3NGRE0001'):
            if ticker not in items:
                continue
            art = items[ticker].get('art', {})
            self.assertIn('fa', art)
            self.assertNotEqual(art['fa']['path'], art.get('en', {}).get('path'))
        for ticker in ('IRO1BSDR0001', 'IRO1VSIN0001'):
            if ticker in items:
                self.assertFalse(items[ticker]['art']['en']['path'].endswith('/cover.webp'))

    def test_missing_watch_rows_require_dated_zero_trades(self):
        day = "2026-12-13"
        row = dict(insCode="12345678901234", last="2026-12-10", pcl=100, ztt=5, qtc=100, qtj=1)
        point = dict(insCode=row["insCode"], dEven=20261213, zTotTran=0, qTotTran5J=0,
                     qTotCap=0, pClosing=90)
        with patch.object(refresh, "get", return_value={"closingPriceDaily":[point]}):
            out = refresh.inactive_row(row, day)
            self.assertEqual((out["last"], out["pcl"], out["ztt"]), (row["last"], 100, 0))
            self.assertFalse(model.quote(dict(out,flow=1,ztd=10))["traded"])
        for bad in (dict(zTotTran=2), dict(insCode="1"), dict(dEven=20261212),
                    dict(qTotTran5J=None), dict(qTotCap=10)):
            with patch.object(refresh, "get", return_value={"closingPriceDaily":[point | bad]}):
                with self.assertRaises(ValueError):
                    refresh.inactive_row(row, day)

    def test_unique_active_listings(self):
        self.assertEqual(len(self.cs), len({c["sym"] for c in self.cs}))
        self.assertNotIn("IRO7GKHP0001", self.snap["rows"])
        self.assertTrue(any(c["sym"] == "غبهار" and c["id"] == "IRO3GKHP0001" for c in self.cs))

    def test_history(self):
        row = dict(insCode='100',dEven=20261201,pClosing=357,zTotTran=7)
        data = dict(closingPriceDaily=[row,dict(row,dEven=20261202,zTotTran=0)])
        self.assertEqual(refresh.history(data,'100','2026-12-02'), {'2026-12-01':35.7})
        with self.assertRaises(ValueError):
            refresh.history(data,'101','2026-12-02')
        with self.assertRaises(ValueError):
            refresh.history(data,'100','2026-11-30')
        data['closingPriceDaily'].append(dict(row,pClosing=359))
        with self.assertRaises(ValueError):
            refresh.history(data,'100','2026-12-02')

    def test_updater_preserves_archives_on_disclosure_outage(self):
        rows = copy.deepcopy(self.snap['rows'])
        for r in rows.values():
            r['py'] = r['py'] or 0
            r.pop('last', None)
        day = self.snap['date']
        code_map = {str(r['insCode']): r for r in rows.values()}
        def get(url):
            if '/Index/' in url:
                code = url.split('/')[-1]
                key = next(k for k,v in model.INDEX.items() if v == code)
                return dict(indexB2=[dict(insCode=code, dEven=int(d.replace('-','')),xNivInuClMresIbs=v)
                                   for d,v in self.series[key].items()])
            code = url.split('/')[-2]
            return dict(closingPriceDaily=[dict(insCode=code,dEven=int(day.replace('-','')),
                        zTotTran=1,pClosing=code_map[code]['pcl'])])
        with patch.object(refresh,'market',return_value=rows), patch.object(refresh,'get',get), \
                patch.object(refresh,'disclosures',return_value=[]):
            updated, series = refresh.prepare(day,self.snap,self.series)
        self.assertEqual(updated['filings'], self.snap['filings'])
        for k,r in rows.items():
            if k in series and not r['ztt'] and series[k][max(series[k])] == r['pcl']/10:
                self.assertEqual(updated['rows'][k]['last'], max(series[k]))
            if k in self.series:
                self.assertEqual(series[k], self.series[k])

    def test_benchmarks_and_filing_links(self):
        for key in ('gold18_gram','usd_free'):
            self.assertTrue(model.benchmark(key))
        last = ''
        for start,end,price,url in model.read(model.HERE/'cpi.json'):
            self.assertTrue(last < start < end and price>0 and url.startswith('https://'))
            last = end
        for key,reports in self.snap['filings'].items():
            self.assertIn(key,self.snap['rows'])
            for _,_,url in reports:
                self.assertRegex(url,r'^https://(www\.)?codal\.ir/Reports/')
        for key,rec in model.read(model.HERE/'statements.json').items():
            self.assertRegex(rec['url'],r'^https://fundai\.ir/company/[\w-]+/report/income-statement/?$')
            self.assertIn(rec['months'], (3,6,9,12))


if __name__ == '__main__':
    unittest.main()
