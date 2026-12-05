#!/usr/bin/env python3
"""Check one language's translation files: python3 scripts/i18n_check.py LANG  (run from repo root).
Reads scripts/i18n/work/chunk-N.json (English) and scripts/i18n/out/LANG-N.json + LANG-slugs.json."""
import json, re, sys, os, glob
lang = sys.argv[1]; bad = 0
def tags(s): return sorted(re.findall(r'<[^>]+>', s))
def hrefs(s): return sorted(re.findall(r'href="([^"]*)"', s))
for n in range(1, 7):
    ef, of = f'scripts/i18n/work/chunk-{n}.json', f'scripts/i18n/out/{lang}-{n}.json'
    if not os.path.exists(of): print('MISSING', of); bad += 1; continue
    en = json.load(open(ef)); tr = json.load(open(of))
    for k, e in en.items():
        if k not in tr: print(n, k, 'missing id'); bad += 1; continue
        t = tr[k]
        if not isinstance(t, str) or not t.strip(): print(n, k, 'empty'); bad += 1; continue
        if re.findall(r'<(\w+)', e) != re.findall(r'<(\w+)', t): print(n, k, 'tag sequence differs'); bad += 1
        if hrefs(e) != hrefs(t): print(n, k, 'href differs', hrefs(e), hrefs(t)); bad += 1
        for tok in re.findall(r'£[\d.,]+|\+44[\d ]+|https?://[^\s"<)]+|[\w.]+@quickler\.co', e):
            tok = tok.strip().rstrip('.,')
            alts = {tok}
            if tok.startswith('£'):  # local decimal comma ([[price:month/10]]) is the same price as [[price:month/10]]
                alts.add(tok.replace('.', ','))
                alts.add(tok.translate(str.maketrans('.,', ',.')))
            if not any(a in t for a in alts): print(n, k, 'lost', tok); bad += 1
        if '—' in t or '–' in t: print(n, k, 'dash'); bad += 1
        if re.search('[\U0001F300-\U0001FAFF☀-➿]', t): print(n, k, 'emoji'); bad += 1
    extra = set(tr) - set(en)
    if extra: print(n, 'extra ids', extra); bad += 1
sf = f'scripts/i18n/out/{lang}-slugs.json'
if not os.path.exists(sf): print('MISSING', sf); bad += 1
else:
    sl = json.load(open(sf)); en = json.load(open('scripts/i18n/work/slugs.json'))
    for k in en:
        v = sl.get(k, '')
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', v) or len(v) > 70: print('bad slug', k, repr(v)); bad += 1
    if len(set(sl.values())) != len(sl): print('duplicate slugs'); bad += 1
print('OK' if not bad else f'{bad} problems')
sys.exit(1 if bad else 0)
