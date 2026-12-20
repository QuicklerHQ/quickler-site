#!/usr/bin/env python3
"""Generate the core pages in every language that has a complete translation (scripts/i18n/out/LANG-N.json + LANG-slugs.json)
from the English pages (scripts/i18n_core.py lists them), and write src/_data/pagemap.json (English url -> each language's url).
Run from the repo root: python3 scripts/build-core-i18n.py [lang ...]  (4 Dec 2026)"""
import json, os, sys, copy, re
sys.path.insert(0, os.path.dirname(__file__))
from i18n_core import *
from home_i18n_texts import T as HOME
from telegram_i18n_texts import T as TG
OLD = {'telegram': 'telegram', 'feature-several-checks-and-people': 'several', 'feature-your-own-format': 'own'}  # existing es/it/pt pages
chrome = json.load(open('src/_data/chrome.json'))
SHARE = {'ledeQ': 'The answer', 'introQ': 'About this guide', 'introLabel': 'In short', 'blocksLabel': 'At a glance', 'panelsLabel': 'The guide'}
HELD_RE = re.compile(r'(^|-)(help|faq|privacy|terms|cookies|security|passkey|support)(-|$)')  # never written by this script
HELD_SLUGS = {'personen-in-quickler-hinzufuegen'}
def held(key, slug): return bool(HELD_RE.search(key)) or slug in HELD_SLUGS
skipped = {}  # (lang, key) -> missing-key count
held_pages = []
would_change = []  # existing live files that differ from a fresh generate: never overwritten
want = sys.argv[1:] or LANGS

def complete(l):
    try:
        for n in range(1, 7): json.load(open(f'scripts/i18n/out/{l}-{n}.json'))
        json.load(open(f'scripts/i18n/out/{l}-slugs.json')); return True
    except Exception: return False

pagemap = {k: {'en': u} for k, (_, u) in PAGES.items()}
for l in LANGS:
    for key, old in OLD.items():
        if l in TG: pagemap[key][l] = f'/{l}/{TG[l]["slugs"][old]}/'
done = []
for l in want:
    if not complete(l): print('skip (not complete):', l); continue
    tr = {}
    for n in range(1, 7): tr.update(json.load(open(f'scripts/i18n/out/{l}-{n}.json')))
    slugs = json.load(open(f'scripts/i18n/out/{l}-slugs.json'))
    for key, (path, enurl) in PAGES.items():
        if key in OLD and l in TG: continue
        pagemap[key][l] = f'/{l}/{slugs[key]}/'
    done.append(l)
try:  # legal pages (scripts/build-legal-i18n.py) live in the same map: keep them when this script rewrites it
    for k, v in json.load(open('src/_data/pagemap.json')).items():
        if k in ('privacy', 'cookies', 'terms', 'customer-terms'): pagemap[k] = v
except Exception: pass
json.dump(pagemap, open('src/_data/pagemap.json', 'w'), indent=1, ensure_ascii=False)

MISSING = []
def t_of(tr, s):
    if s.startswith('/') or s.startswith('http'): return s
    k = sid(s)
    if k not in tr: MISSING.append(k); return s
    return tr[k]
for l in done:
    tr = {}
    for n in range(1, 7): tr.update(json.load(open(f'scripts/i18n/out/{l}-{n}.json')))
    slugs = json.load(open(f'scripts/i18n/out/{l}-slugs.json'))
    for key, (path, enurl) in PAGES.items():
        if key in OLD and l in TG: continue
        if held(key, slugs[key]): held_pages.append((l, key)); continue
        del MISSING[:]
        fm, body = load(path); fm = copy.deepcopy(fm)
        art = 'articlePanels' in fm
        fm['blocks'] = [b for b in fm.get('blocks', []) if b.get('type') != 'featureVideos'] if 'blocks' in fm else None
        if fm['blocks'] is None: del fm['blocks']
        fm = walk(fm, lambda s, k: t_of(tr, s), art)
        if art: fm.pop('seoBody', None)
        if body.strip(): body = t_of(tr, body)
        seo = fm.setdefault('seo', {}); en_seo = load(path)[0].get('seo', {})
        slug = pagemap[key][l]
        for k in ('title', 'description'):
            if en_seo.get(k): seo[k] = t_of(tr, en_seo[k])
        seo.update(canonical='https://quickler.co' + slug, lang=l, ogLocale=HOME[l]['locale'], keywords='', jsonld='')
        seo.pop('hreflang', None)
        for k in ('ogTitle', 'twitterTitle'):
            if k in en_seo: seo[k] = seo['title']
        for k in ('ogDescription', 'twitterDescription'):
            if k in en_seo: seo[k] = seo['description']
        fm['permalink'] = slug + 'index.html'
        if fm.get('appMode') == 'share' or 'share' in fm:
            fm.setdefault('share', {}).update({k: chrome[l][v] for k, v in SHARE.items()})
        if MISSING: skipped[(l, key)] = len(set(MISSING)); continue
        os.makedirs(f'src/{l}', exist_ok=True)
        out = f'src/{l}/{slugs[key]}.njk'; new = dump(fm, body)
        if os.path.exists(out):  # live pages carry hand fixes: never overwrite, only report
            if open(out).read() != new: would_change.append(f'{l}/{slugs[key]}')
            continue
        open(out, 'w').write(new)
    print('wrote', l)
print('held (not written):', len(held_pages), 'pages')
print('skipped for missing keys:', len(skipped), 'pages,', sum(skipped.values()), 'missing keys')
print('existing pages that differ from a fresh generate (left untouched):', len(would_change))
for (l, key), n in sorted(skipped.items()): print(f'  {l}/{key}: {n} missing')
# the existing English telegram/several/own pages and their es/it/pt copies: hreflang now comes from the map
for key in OLD:
    for p in [PAGES[key][0]] + [f'src/{l}/{TG[l]["slugs"][OLD[key]]}.njk' for l in TG]:
        if os.path.exists(p):
            fm, body = load(p)
            if 'hreflang' in fm.get('seo', {}): del fm['seo']['hreflang']; open(p, 'w').write(dump(fm, body))
