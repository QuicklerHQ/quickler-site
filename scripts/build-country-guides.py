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
# German law guides: scripts/country_guides_de_<key>.py, same shape (5 Dec 2026). GUIDE_ONLY=<lang>_<key> or <key> (nl).
# Spanish law guides: scripts/country_guides_es_<key>.py, same shape (5 Dec 2026).
# Portuguese law guides: scripts/country_guides_pt_<key>.py, same shape (5 Dec 2026).
_only_mods = []
for _l in ('nl', 'de', 'es', 'pt', 'fr'):
    for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), f'country_guides_{_l}_*.py'))):
        name = os.path.basename(f)[:-3]
        if ONLY and name not in (f'country_guides_nl_{ONLY}', f'country_guides_{ONLY}'): continue
        mod = importlib.import_module(name)
        if hasattr(mod, 'GUIDE'):
            EXTRA.append((_l, mod.GUIDE)); _only_mods.append(mod.GUIDE)
# Italian law guides: scripts/country_guides_it_<key>.py, same shape (5 Dec 2026). GUIDE_ONLY=it_<key>.
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'country_guides_it_*.py'))):
    name = os.path.basename(f)[:-3]
    if ONLY and name != f'country_guides_{ONLY}': continue
    mod = importlib.import_module(name)
    if hasattr(mod, 'GUIDE'):
        EXTRA.append(('it', mod.GUIDE)); _only_mods.append(mod.GUIDE)
if ONLY: EXTRA = [e for e in EXTRA if any(e[1] is g for g in _only_mods)]

strip = lambda s: re.sub('<[^>]+>', '', s)
for l, t in ([] if ONLY else [(l, t) for l, t in G.items() if l in PUBLISH]) + EXTRA:
    url = f"https://quickler.co/{l}/{t['slug']}/"
    ap = [{'kind': 'lede', 'html': f'<p>{t["lede"]}</p>'}, {'kind': 'takeaways', 'heading': t['takeQ'], 'html': ul(t['take'])}]
    # Optional "problem" and "solve" fields: dicts {eyebrow, heading, html}, shown after the takeaways (17 Dec 2026).
    for _k in ('problem', 'solve'):
        if t.get(_k):
            ap.append({'kind': 'default', 'eyebrow': t[_k]['eyebrow'], 'heading': t[_k]['heading'], 'html': t[_k]['html']})
    ap += [{'kind': 'default', 'heading': x[0], 'html': ''.join(x[1:])} for x in t['panels']]
    ap.append({'kind': 'default', 'heading': {'fr': 'Aller plus loin', 'de': 'Weiter', 'es': 'Más', 'it': 'Altro', 'pt': 'Mais', 'nl': 'Verder'}[l],
               'html': t.get('more') or f'<p><a href="{t["home"]}">{t["homeLabel"]}</a>.</p>'})
    ap.append({'kind': 'faq', 'heading': t['faqlabel'], 'html': ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in t['faq'])})
    ld = {'@context': 'https://schema.org', '@graph': [
      {'@type': 'Article', 'headline': t['title'], 'description': t['desc'], 'inLanguage': t['htmllang'],
       'author': {'@type': 'Organization', 'name': 'Quickler'},
       'publisher': {'@type': 'Organization', 'name': 'Quickler', 'url': 'https://quickler.co'},
       'datePublished': t.get('published', '2026-12-04'), 'dateModified': t.get('modified', '2026-12-04'), 'mainEntityOfPage': url},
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
