#!/usr/bin/env python3
"""Legal pages (privacy, cookies, website terms, customer terms) in every language site (5 Dec 2026, Philip Q65 yes).
Same pipeline as the core pages (sid() hash of each English text, JSON under scripts/i18n/out, pagemap.json) but sentence by
sentence: the English body is cut into its headings, paragraphs, list items and labels (inline <strong>/<em>/<a> kept inside),
each keyed by sid(English text). When the English changes, only the changed texts need translating again:
  python3 scripts/build-legal-i18n.py extract        write scripts/i18n/work/legal-segments.json (English texts and ids)
  python3 scripts/build-legal-i18n.py check [LANG..]  list missing ids, stale ids, broken tags or links, untranslated texts
  python3 scripts/build-legal-i18n.py build [LANG..]  write src/<lang>/<slug>.njk and merge the legal pages into pagemap.json
Translations: scripts/i18n/out/legal-LANG.json (or legal-LANG-1.json, -2.json ...) = {id: translated html};
slugs: scripts/i18n/out/legal-LANG-slugs.json = {privacy, cookies, terms, customer-terms: slug}.
The English page stays the master: each translated page opens with the 'note' text (a convenience translation, English prevails)."""
import json, os, re, sys, glob, copy
sys.path.insert(0, os.path.dirname(__file__))
from i18n_core import LANGS, sid, load, dump
from home_i18n_texts import T as HOME
PAGES = {'privacy': ('src/pages/privacy.njk', '/pages/privacy.html'), 'cookies': ('src/pages/cookies.njk', '/pages/cookies.html'),
         'terms': ('src/pages/terms.njk', '/pages/terms.html'), 'customer-terms': ('src/pages/customer-terms.njk', '/pages/customer-terms.html')}
NOTE_EN = 'This page is a translation, provided for convenience. If it differs in any way from the <a href="{EN}">English version</a>, the English version prevails.'
# the 'detail-note' box is a div holding plain text, so it is named here; without it a rebuild puts English on every translated page
SEG = re.compile(r'<(h[1-6]|p|li|span|div(?=\s+class="detail-note"))(\s[^>]*)?>(.*?)</\1>', re.S)
BLOCK = re.compile(r'<(p|li|h[1-6]|div|section|article|ul|table|span)\b')
WORK = 'scripts/i18n/work/legal-segments.json'

def segments(body):
    out = []
    for m in SEG.finditer(body):
        inner = m.group(3)
        if BLOCK.search(inner): raise SystemExit('nested block in: ' + inner[:80])
        if re.search('[A-Za-z]{3}', re.sub(r'<[^>]+>', '', inner)): out.append(inner)
    return out
def seo_texts(fm): return [fm['seo'][k] for k in ('title', 'description') if fm.get('seo', {}).get(k)]
def extract():
    segs, pages = {}, {}
    for key, (path, url) in PAGES.items():
        fm, body = load(path); ids = []
        for s in segments(body) + seo_texts(fm): segs[sid(s)] = s; ids.append(sid(s))
        pages[key] = ids
    segs['note'] = NOTE_EN
    json.dump({'segments': segs, 'pages': pages}, open(WORK, 'w'), indent=1, ensure_ascii=False)
    print(len(segs), 'texts'); return segs, pages
def tr_of(l):
    d = {}
    for p in sorted(glob.glob(f'scripts/i18n/out/legal-{l}.json') + glob.glob(f'scripts/i18n/out/legal-{l}-[0-9]*.json')): d.update(json.load(open(p)))
    return d
def skeleton(h): return [re.sub(r'\s+', ' ', x) for x in re.findall(r'</?[a-z0-9]+|href="[^"]*"|target="[^"]*"|rel="[^"]*"', h)]
def check(l):
    segs, pages = extract(); tr = tr_of(l); bad = []
    slugs = f'scripts/i18n/out/legal-{l}-slugs.json'
    if not os.path.exists(slugs): bad.append('no slugs file')
    else:
        s = json.load(open(slugs))
        for k in PAGES:
            if not re.fullmatch(r'[a-z0-9-]+', s.get(k, '')): bad.append('bad slug ' + k)
    for i, en in segs.items():
        if i not in tr: bad.append(f'missing {i}: {en[:60]}'); continue
        t = tr[i]
        if skeleton(en.replace('{EN}', 'X')) != skeleton(t.replace('{EN}', 'X')): bad.append(f'tags/links differ {i}: {t[:60]}')
        if '—' in t or '–' in t and '–' not in en: pass
    for i in tr:
        if i not in segs: bad.append('stale ' + i)
    print(l, 'OK' if not bad else f'{len(bad)} problems'); [print('  ', b) for b in bad[:40]]
    return not bad
def build(l, pagemap, rev):
    segs, pages = extract(); tr = tr_of(l); slugs = json.load(open(f'scripts/i18n/out/legal-{l}-slugs.json'))
    for key, (path, enurl) in PAGES.items():
        fm, body = load(path); fm = copy.deepcopy(fm)
        body = SEG.sub(lambda m: (f'<{m.group(1)}{m.group(2) or ""}>{tr[sid(m.group(3))]}</{m.group(1)}>' if sid(m.group(3)) in tr else m.group(0)), body)
        def link(m):
            h = m.group(1)
            k = rev.get(h)
            return 'href="' + (pagemap[k][l] if k and l in pagemap[k] else 'https://quickler.co' + h) + '"' if h.startswith('/') else m.group(0)
        body = re.sub(r'href="([^"]*)"', link, body)
        note = tr['note'].replace('{EN}', 'https://quickler.co' + enurl)
        body = body.replace('<div class="page-shell">', '<div class="page-shell">\n            <p class="legal-translation-note" style="margin:0 0 1rem;font-size:.95rem">' + note + '</p>', 1)
        slug = f'/{l}/{slugs[key]}/'
        seo = fm['seo']
        for k in ('title', 'description'): seo[k] = tr[sid(load(path)[0]['seo'][k])]
        seo.update(canonical='https://quickler.co' + slug, lang=l, ogLocale=HOME[l]['locale'], keywords='', jsonld='')
        seo.pop('hreflang', None)
        fm['permalink'] = slug + 'index.html'
        os.makedirs(f'src/{l}', exist_ok=True)
        open(f'src/{l}/{slugs[key]}.njk', 'w').write(dump(fm, body))
        pagemap.setdefault(key, {'en': enurl})[l] = slug
    print('wrote', l)
if __name__ == '__main__':
    mode = sys.argv[1]; want = sys.argv[2:] or LANGS
    if mode == 'extract': extract()
    elif mode == 'check': sys.exit(0 if all([check(l) for l in want]) else 1)
    elif mode == 'build':
        pm = json.load(open('src/_data/pagemap.json'))
        for key, (_, u) in PAGES.items(): pm.setdefault(key, {'en': u})
        rev = {v['en']: k for k, v in pm.items()}
        ok = [l for l in want if check(l)]
        for l in ok:  # every legal slug first, so the pages link to each other
            sl = json.load(open(f'scripts/i18n/out/legal-{l}-slugs.json'))
            for key in PAGES: pm[key][l] = f'/{l}/{sl[key]}/'
        for l in ok: build(l, pm, rev)
        json.dump(pm, open('src/_data/pagemap.json', 'w'), indent=1, ensure_ascii=False)
