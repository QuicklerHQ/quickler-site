"""Shared pieces for the core-page translations (4 Dec 2026): which English pages, which strings, the walker."""
import json, glob, re, hashlib
SKIP = {'href', 'jsonld', 'keywords', 'canonical', 'permalink', 'layout', 'kind', 'style', 'type', 'bodyClass', 'scripts', 'lang',
        'headStyle', 'appMode', 'hreflang', 'ogLocale', 'robots', 'slug', 'icon', 'id', 'src', 'class', 'video'}
# key -> (english source file, english url path)
PAGES = {
 'features': ('src/pages/features.njk', '/pages/features.html'),
 'pricing': ('src/pages/pricing.njk', '/pages/pricing.html'),
 'how-it-works': ('src/pages/how-it-works.njk', '/pages/how-it-works.html'),
 'demo': ('src/pages/demo.njk', '/pages/demo.html'),
 'any-phone': ('src/pages/any-phone.njk', '/pages/any-phone.html'),
 'customers': ('src/pages/customers.njk', '/pages/customers.html'),
 'alternatives': ('src/pages/alternatives.njk', '/pages/alternatives.html'),
 'before-and-after': ('src/pages/before-and-after.njk', '/pages/before-and-after.html'),
 'faq': ('src/pages/help/faq.njk', '/pages/help/faq.html'),
 'telegram': ('src/features/telegram/index.njk', '/features/telegram/'),
 'about': ('src/about-new/index.njk', '/pages/about.html'),
 'contact': ('src/pages/help/contact.njk', '/pages/help/contact.html'),
 'support': ('src/pages/help/index.njk', '/pages/help/'),
 'security': ('src/pages/security.njk', '/pages/security.html'),
 'help-getting-started': ('src/pages/help/getting-started.njk', '/pages/help/getting-started.html'),
 'help-troubleshooting': ('src/pages/help/troubleshooting.njk', '/pages/help/troubleshooting.html'),
 'help-workflows': ('src/pages/help/workflows.njk', '/pages/help/workflows.html'),
 'help-engineers': ('src/pages/help/engineers.njk', '/pages/help/engineers.html'),
 'help-team': ('src/pages/help/team.njk', '/pages/help/team.html'),
 'help-plans': ('src/pages/help/plans.njk', '/pages/help/plans.html'),
}
for p in sorted(glob.glob('src/pages/feature-*.njk')):
    s = p.split('/')[-1][:-4]
    PAGES[s] = (p, '/pages/' + s + '.html')
LANGS = ['es', 'it', 'pt', 'fr', 'de', 'nl', 'pl', 'ro', 'cs', 'sv', 'el', 'hu', 'da', 'fi', 'sk', 'bg', 'hr', 'lt', 'lv', 'sl', 'et', 'mt', 'ga']
BIG = ['es', 'it', 'pt', 'fr', 'de', 'nl']
def _legacy_price(m):
    """Keys were made when prices were typed as pounds (75 and 750). Price tokens are read back
    to that English text only for hashing, so every saved translation key stays valid."""
    v = {'month': 75, 'year': 750}[m.group(1)]
    for op, n in re.findall(r'([*/])([0-9.]+)', m.group(2)): v = v * float(n) if op == '*' else v / float(n)
    v = int(v) if v == int(v) else int(v * 100 + 0.5 + 1e-9) / 100
    return '\u00a3%d' % v if v == int(v) else '\u00a3%.2f' % v
def sid(s):
    s = re.sub(r'\[\[price:(month|year)((?:[*/][0-9.]+)*)\]\]', _legacy_price, s)
    return hashlib.sha1(s.encode()).hexdigest()[:8]
def load(path):
    raw = open(path).read(); head, body = raw.split('\n---\n', 1)
    return json.loads(head[len('---json\n'):]), body
def dump(fm, body): return '---json\n' + json.dumps(fm, indent=2, ensure_ascii=False) + '\n---\n' + body
def translatable(s): return bool(re.search('[A-Za-z]{3}', s))
def walk(o, fn, drop_seobody, k=None):
    """Return o with every translatable string passed through fn(string, key)."""
    if isinstance(o, dict):
        return {kk: (v if (kk in SKIP or (drop_seobody and kk == 'seoBody') or kk == 'seo') else walk(v, fn, drop_seobody, kk)) for kk, v in o.items()}
    if isinstance(o, list): return [walk(v, fn, drop_seobody, k) for v in o]
    if isinstance(o, str) and translatable(o): return fn(o, k)
    return o
def page_strings(key):
    fm, body = load(PAGES[key][0]); out = []
    walk(fm, lambda s, k: (out.append(s), s)[1], 'articlePanels' in fm)
    if body.strip(): out.append(body)
    seo = fm.get('seo', {})
    for k in ('title', 'description'):
        if seo.get(k): out.append(seo[k])
    return out
