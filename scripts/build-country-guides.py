#!/usr/bin/env python3
"""Generate the five country guide pages (src/<lang>/<slug>.njk). Texts: scripts/country_guides_texts.py. Run from repo root. (4 Dec 2026)"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from country_guides_texts import G, ul
from country_guides_es import ES
G['es']=ES
try:
    from country_guides_it import IT
    G['it']=IT
except ImportError:
    pass
try:
    from country_guides_nl import NL
    G['nl']=NL
except ImportError:
    pass
PUBLISH = ('es', 'it', 'nl')
EXTRA = []  # more generic [G] pages per language: (lang, texts)
try:
    from country_guides_nl_g1_a import INSPECTIE
    from country_guides_nl_g1_b import VGM
    from country_guides_nl_g1_c import DAG
    from country_guides_nl_g1_d import OPL
    from country_guides_nl_g1_e import VOER
    EXTRA += [('nl', x) for x in (INSPECTIE, VGM, DAG, OPL, VOER)]
except ImportError:
    pass
# Extra Dutch law guides: scripts/country_guides_nl_<key>.py, each exposing GUIDE (same keys as NL). (4 Dec 2026)
import glob, importlib
ONLY = os.environ.get('GUIDE_ONLY')  # build just one extra guide while writing it
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'country_guides_nl_*.py'))):
    if ONLY and not f.endswith(f'country_guides_nl_{ONLY}.py'): continue
    mod = importlib.import_module(os.path.basename(f)[:-3])
    if hasattr(mod, 'GUIDE'): EXTRA.append(('nl', mod.GUIDE))
if ONLY: EXTRA = [e for e in EXTRA if e[1] is getattr(importlib.import_module(f'country_guides_nl_{ONLY}'), 'GUIDE', None)]

strip = lambda s: re.sub('<[^>]+>', '', s)
for l, t in ([] if ONLY else [(l, t) for l, t in G.items() if l in PUBLISH]) + EXTRA:
    url = f"https://quickler.co/{l}/{t['slug']}/"
    ap = [{'kind': 'lede', 'html': f'<p>{t["lede"]}</p>'}, {'kind': 'takeaways', 'heading': t['takeQ'], 'html': ul(t['take'])}]
    ap += [{'kind': 'default', 'heading': x[0], 'html': ''.join(x[1:])} for x in t['panels']]
    ap.append({'kind': 'default', 'heading': {'fr': 'Aller plus loin', 'de': 'Weiter', 'es': 'Más', 'it': 'Altro', 'pt': 'Mais', 'nl': 'Verder'}[l],
               'html': t.get('more') or f'<p><a href="{t["home"]}">{t["homeLabel"]}</a>.</p>'})
    ap.append({'kind': 'faq', 'heading': t['faqlabel'], 'html': ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in t['faq'])})
    ld = {'@context': 'https://schema.org', '@graph': [
      {'@type': 'Article', 'headline': t['title'], 'description': t['desc'], 'inLanguage': t['htmllang'],
       'author': {'@type': 'Organization', 'name': 'Quickler'},
       'publisher': {'@type': 'Organization', 'name': 'Quickler', 'url': 'https://quickler.co'},
       'datePublished': '2026-12-04', 'dateModified': t.get('modified', '2026-12-04'), 'mainEntityOfPage': url},
      {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in t['faq']]}]}
    fm = {
      'layout': 'layouts/story.njk', 'appMode': 'share',
      'share': {'check': t['eyebrow'], 'day': t['day'], 'ledeQ': t['ledeQ'], 'introQ': t['introQ'], 'takeawaysQ': t['takeQ'],
                'introLabel': t['inshort'], 'blocksLabel': t['inshort'], 'panelsLabel': t['guide']},
      'permalink': f"/{l}/{t['slug']}/index.html", 'bodyClass': 'page-story',
      'hero': {'eyebrow': t['eyebrow'], 'heading': t['h1'], 'lede': t['lede']},
      'articlePanels': ap,
      'seo': {'title': t['title'], 'description': t['desc'], 'canonical': url, 'keywords': '',
              'hasAuthor': True, 'hasTwitterDesc': False, 'hasTwitter': True, 'hasOg': True, 'ogType': 'article',
              'hasMetaTitle': True, 'lang': t['htmllang'], 'ogLocale': t['locale'], 'jsonld': json.dumps(ld, indent=2, ensure_ascii=False)},
      'scripts': ['/js/analytics-events.js'],
    }
    os.makedirs(f'src/{l}', exist_ok=True)
    open(f"src/{l}/{t['slug']}.njk", 'w').write('---json\n' + json.dumps(fm, indent=2, ensure_ascii=False) + '\n---\n')
    print('wrote', l, t['slug'])
