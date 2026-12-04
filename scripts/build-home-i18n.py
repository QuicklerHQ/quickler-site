#!/usr/bin/env python3
"""Generate the translated home pages src/<lang>/index.njk from src/index.njk (English, the master)
plus scripts/home_i18n_texts.py, and add the hreflang set to the English home. Run from the repo root."""
import json, os, sys, copy
sys.path.insert(0, os.path.dirname(__file__))
from home_i18n_texts import T

SRC = 'src/index.njk'
raw = open(SRC).read()
head, rest = raw.split('\n---\n', 1)
en = json.loads(head[len('---json\n'):])
LANGS = ['fr', 'de', 'it', 'es', 'pt', 'nl', 'pl', 'ro', 'cs', 'sv', 'el', 'hu', 'da', 'fi', 'sk', 'bg', 'hr', 'lt', 'sl', 'lv', 'et', 'mt', 'ga']
HREF = {'en-GB': 'https://quickler.co/', **{l: f'https://quickler.co/{l}/' for l in LANGS}, 'x-default': 'https://quickler.co/'}
hreflang = [{'lang': k, 'href': v} for k, v in HREF.items()]

def dump(fm, body):
    return '---json\n' + json.dumps(fm, indent=2, ensure_ascii=False) + '\n---\n' + body

# English master: full hreflang set
en['seo']['hreflang'] = hreflang
open(SRC, 'w').write(dump(en, rest))

for l in LANGS:
    t = T[l]; fm = copy.deepcopy(en)
    fm['permalink'] = f'/{l}/index.html'
    s = fm['seo']
    s.update(title=t['title'], description=t['desc'], canonical=f'https://quickler.co/{l}/', lang=l, ogLocale=t['locale'],
             twitterTitle='Quickler', twitterDescription=t['short'], ogTitle='Quickler', ogDescription=t['short'])
    s['keywords'] = ''
    s['jsonld'] = ''
    fm['hero']['heading'] = f'<span class="nw">{t["h1"][0]}</span> <span class="nw">{t["h1"][1]}</span>'
    fm['hero']['sub'] = f'<span class="sub-line">{t["sub"][0]}</span> <span class="sub-line">{t["sub"][1]}</span>'
    fm['hero']['actions'][0]['label'] = t['btn']
    fm['hero']['actionNote'] = t['note']
    fm['ui'] = dict(note=t['note'], watch=t['watch'], graemeTitle=t['graemeTitle'], more=t['more'], walk=t['walk'], help=t['help'])
    assert len(t['menu']) == len(fm['homeMenu'])
    for m, (a, b) in zip(fm['homeMenu'], t['menu']): m['label'], m['what'] = a, b
    fm['wall']['heading'], fm['wall']['sub'] = t['wall_h'], t['wall_sub']
    assert len(t['wall']) == len(fm['wall']['items'])
    for it, tr in zip(fm['wall']['items'], t['wall']):
        it['who'] = tr['who']; it['quote'] = tr['quote']
        if 'bold' in tr:
            assert tr['bold'] in tr['quote'], (l, tr['bold'])
            it['bold'] = tr['bold']
        for k in ('big', 'text'):
            if k in tr: it[k] = tr[k]
    assert len(t['features']) == len(fm['homeFeatures'])
    for f, (a, b) in zip(fm['homeFeatures'], t['features']): f['title'], f['text'] = a, b
    assert len(t['more_items']) == len(fm['homeMore']['items']), (l, len(fm['homeMore']['items']))
    for it, lab in zip(fm['homeMore']['items'], t['more_items']): it['label'] = lab
    fm['homeMore']['heading'] = t['more']
    fm['letter']['html'] = ''.join(f'<p>{p}</p>' for p in t['letter'])
    fm['letter']['role'] = t['role']
    fm['homeFaq']['heading'] = t['faq_h']
    assert len(t['faq']) == len(fm['homeFaq']['items'])
    for it, (q, a) in zip(fm['homeFaq']['items'], t['faq']): it['q'], it['a'] = q, a
    fm['homeEnd'].update(heading=t['end'][0], sub=t['end'][1], label=t['end'][2], note=t['end'][3])
    os.makedirs(f'src/{l}', exist_ok=True)
    out = dump(fm, rest)
    if l == 'fr':  # French typography: no line break before : ; ! ?
        import re
        out = re.sub(r'(?<=[^\s:]) ([:;!?»])', '\u00a0\\1', out); out = out.replace('« ', '«\u00a0')
    open(f'src/{l}/index.njk', 'w').write(out)
    print('wrote', l)
