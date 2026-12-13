"""Resolve approved local artwork by ISIN. Never substitute illustrations or remote icons."""
import argparse
import csv
import pathlib
import sys
import re
from urllib.parse import urlparse

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from tse.model import ROOT, HERE, issuers, snapshot, read


def catalogue(companies):
    more = read(HERE / 'artwork.json')
    seen = {}
    for co in companies:
        slug = co.get('page')
        meta = read(ROOT / f'data/companies/{slug}.json') if slug else {}
        for lang in ('fa', 'en'):
            art = more.get(co['id'], {}).get(lang)
            if not art and meta.get('logo') and (lang == 'fa' or not meta.get('logo_fa_only')):
                credit = meta.get('logo_credit') or {'fa': 'نشان تجاری ' + co['fa'], 'en': 'Trademark of ' + co['en']}
                art = dict(path=f'companies/{slug}/' + meta['logo'], credit=credit[lang], source=credit.get('url') or f'https://ditoman.com/{slug}.html')
            if not art and slug in ('bank-sina', 'bank-saderat'):
                pic = meta['photos']['main']
                if not pic.get('illustration') and pic.get('credit'):
                    art = dict(path=f'companies/{slug}/' + pic['file'], credit=pic['credit'][lang],
                               source=pic['credit']['url'], alt=pic['alt'][lang])
            if not art:
                continue
            path = art['path']
            if (not re.fullmatch(r'companies/[\w-]+/[\w.-]+\.(?:png|webp|jpg|jpeg|svg)', path)
                    or not (ROOT / path).is_file() or not art['credit']
                    or urlparse(art['source']).scheme not in ('http', 'https')):
                raise ValueError(f'Incomplete artwork {co["id"]} {path}')
            if seen.setdefault(path, co['id']) != co['id']:
                raise ValueError('Artwork shared across issuers ' + path)
            co.setdefault('art', {})[lang] = art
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
            writer = csv.writer(f)
            writer.writerow(['ISIN', 'Ticker', 'Company (FA)', 'Company (EN)', 'Missing artwork'])
            writer.writerows(gaps)
    if gaps and args.require_all:
        raise SystemExit('Missing verified company artwork')
