"""Resolve approved local artwork by ISIN. Never substitute illustrations or remote icons."""
import argparse
from hashlib import sha256
import csv
import pathlib
import sys
import re
from urllib.parse import urlparse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from tse.model import ROOT, HERE, issuers, snapshot, read


# Some bilingual marks include Persian lettering despite a false legacy flag.
# Prefer language-neutral alternatives on the English site.
PERSIAN_LETTERING = set("""
mobarakeh-steel bank-mellat aryasasol chadormalu bank-tejarat bank-eghtesad-novin
bank-karafarin post-bank-iran hamkaran-system tajalli-mines-metals bank-day
saman-kish-payment asan-pardakht parsian-ecommerce melal-credit behpardakht-mellat
zahravi bank-resalat pars-paper iran-kish-credit-card latif-paper towlide-fibre-iran
""".split())


def catalogue(companies):
    more = read(HERE / 'artwork.json')
    seen = {}
    for co in companies:
        slug = co.get('page')
        meta = read(ROOT / f'data/companies/{slug}.json') if slug else {}
        for lang in ('fa', 'en'):
            art = more.get(co['id'], {}).get(lang)
            if not art and meta.get('logo') and (lang == 'fa' or (not meta.get('logo_fa_only') and slug not in PERSIAN_LETTERING)):
                credit = meta.get('logo_credit') or {'fa': 'نشان تجاری ' + co['fa'], 'en': 'Trademark of ' + co['en']}
                art = dict(path=f'companies/{slug}/' + meta['logo'], credit=credit[lang], source=credit.get('url') or f'https://ditoman.com/{slug}.html')
            if not art and slug in ('bank-sina', 'bank-saderat', 'mobarakeh-steel', 'bank-tejarat'):
                pic = meta['photos']['main']
                if not pic.get('illustration') and pic.get('credit'):
                    credit = pic['credit'][lang]
                    if lang == 'en' and slug == 'bank-saderat':
                        credit = 'Photo by Darpit · Wikimedia Commons · CC BY-SA 4.0'
                    art = dict(path=f'companies/{slug}/' + pic['file'], credit=credit,
                               source=pic['credit']['url'], alt=pic['alt'][lang])
            if not art:
                continue
            path = art['path']
            if (not re.fullmatch(r'companies/[\w-]+/[\w.-]+\.(?:png|webp|jpg|jpeg|svg)', path)
                    or not (ROOT / path).is_file() or not art['credit']
                    or urlparse(art['source']).scheme not in ('http', 'https')):
                raise ValueError(f'Incomplete artwork {co["id"]} {path}')
            digest = sha256((ROOT / path).read_bytes()).digest()
            if seen.setdefault(digest, co['id']) != co['id']:
                raise ValueError('Artwork shared across issuers ' + path)
            co.setdefault('art', {})[lang] = art
        for rec in meta.get('record', []):
            if not isinstance(rec, dict):
                continue
            label = rec.get('label', {}).get('en', '').lower()
            if 'exported' in label and rec.get('when') and rec.get('src'):
                source = next((s for s in meta['sources'] if s['id'] == rec['src'][0]), None)
                if source:
                    co['exports'] = {lang: ' · '.join([rec['value'][lang], rec['label'][lang], rec['when'][lang]])
                                     for lang in ('fa','en')}
                    co['exports']['url'] = source['url']
        for fact in meta.get('facts', []):
            if fact['label']['en'] in ('Products', 'Main products', 'Output', 'Employees', 'Capacity', 'Known models', 'Activity'):
                co.setdefault('facts', []).append([fact['label'], fact['value']])
    return companies


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--csv')
    parser.add_argument('--require-all', action='store_true')
    args = parser.parse_args()
    companies = catalogue(issuers(snapshot()))
    gaps = [[c['id'], c['sym'], c['fa'], c['en'], ' '.join(x for x in ('fa', 'en') if x not in c.get('art', {}))]
            for c in companies if len(c.get('art', {})) < 2]
    print('Companies', len(companies), 'incomplete', len(gaps))
    for lang in ('fa', 'en'):
        print(lang, sum(lang in c.get('art', {}) for c in companies))
    if args.csv:
        with open(args.csv, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['ISIN', 'Ticker', 'Company (FA)', 'Company (EN)', 'Missing artwork'])
            writer.writerows(gaps)
    if gaps and args.require_all:
        raise SystemExit('Missing verified company artwork')
