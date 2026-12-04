#!/usr/bin/env python3
"""Generate /es/ /it/ /pt/ versions of the Telegram page and two feature pages, and add hreflang to the English
originals. Texts: scripts/telegram_i18n_texts.py. Run from the repo root. (4 Dec 2026)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from telegram_i18n_texts import T, ul, faq as faqhtml

EN = {  # key -> (english file, english url)
 'telegram': ('src/features/telegram/index.njk', 'https://quickler.co/features/telegram/'),
 'several': ('src/pages/feature-several-checks-and-people.njk', 'https://quickler.co/pages/feature-several-checks-and-people.html'),
 'own': ('src/pages/feature-your-own-format.njk', 'https://quickler.co/pages/feature-your-own-format.html'),
}
HL = {'es': 'es', 'it': 'it', 'pt': 'pt-BR'}
def url(l, key): return f"https://quickler.co/{l}/{T[l]['slugs'][key]}/"
def hreflang(key):
    out = [{'lang': 'en-GB', 'href': EN[key][1]}]
    out += [{'lang': HL[l], 'href': url(l, key)} for l in ('es', 'it', 'pt')]
    out.append({'lang': 'x-default', 'href': EN[key][1]})
    return out
def dump(fm, body): return '---json\n' + json.dumps(fm, indent=2, ensure_ascii=False) + '\n---\n' + body

# English originals: hreflang only
for key, (path, _) in EN.items():
    raw = open(path).read(); head, body = raw.split('\n---\n', 1)
    fm = json.loads(head[len('---json\n'):]); fm['seo']['hreflang'] = hreflang(key)
    open(path, 'w').write(dump(fm, body))

for l, t in T.items():
    os.makedirs(f'src/{l}', exist_ok=True)
    for key in ('telegram', 'several', 'own'):
        d = t[key]; slugs = t['slugs']
        take = d.get('take')
        panels = [{'kind': 'default', 'heading': h, 'html': html} for h, html in d['panels']]
        more = d['more'].format(**slugs)
        panels.append({'kind': 'default', 'heading': t['guide'] if False else {'es': 'Más', 'it': 'Altro', 'pt': 'Mais'}[l],
                       'html': f'<p>{more}</p><p><a href="{t["home"]}">{t["homeLabel"]}</a>.</p>'})
        ap = [{'kind': 'lede', 'html': f'<p>{d["lede"]}</p>'}]
        if take: ap.append({'kind': 'takeaways', 'heading': t['takeQ'], 'html': ul(take)})
        ap += panels
        ap.append({'kind': 'faq', 'heading': t['faqlabel'], 'html': faqhtml(d['faq'])})
        hero = {'eyebrow': t['eyebrow'], 'heading': d['h1'], 'lede': d['lede']}
        if key != 'telegram':
            hero['actions'] = [{'label': a, 'href': h, 'style': s} for (a, h), s in zip(t['actions'], ('btn-primary', 'btn-secondary'))]
            hero['actionNote'] = t['note']
        import re
        strip = lambda s: re.sub('<[^>]+>', '', s)
        ld = {'@context': 'https://schema.org', '@graph': [
          {'@type': 'Article', 'headline': d['title'], 'description': d['desc'], 'inLanguage': t['htmllang'],
           'author': {'@type': 'Organization', 'name': 'Quickler'},
           'publisher': {'@type': 'Organization', 'name': 'Quickler', 'url': 'https://quickler.co'},
           'datePublished': '2026-12-04', 'dateModified': '2026-12-04', 'mainEntityOfPage': url(l, key)},
          {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in d['faq']]}]}
        fm = {
          'layout': 'layouts/story.njk', 'appMode': 'share',
          'share': {'check': t['eyebrow'], 'day': t['day'], 'ledeQ': t['ledeQ'], 'introQ': t['introQ'], 'takeawaysQ': t['takeQ'],
                    'introLabel': t['inshort'], 'blocksLabel': t['inshort'], 'panelsLabel': t['guide']},
          'permalink': f'/{l}/{slugs[key]}/index.html', 'bodyClass': 'page-story',
          'hero': hero, 'articlePanels': ap,
          'seo': {'title': d['title'], 'description': d['desc'], 'canonical': url(l, key), 'keywords': '',
                  'hasAuthor': True, 'hasTwitterDesc': False, 'hasTwitter': True, 'hasOg': True, 'ogType': 'article',
                  'hasMetaTitle': True, 'hreflang': hreflang(key), 'lang': t['htmllang'], 'ogLocale': t['locale'],
                  'jsonld': json.dumps(ld, indent=2, ensure_ascii=False)},
          'scripts': ['/js/analytics-events.js'],
        }
        open(f'src/{l}/{slugs[key]}.njk', 'w').write(dump(fm, ''))
