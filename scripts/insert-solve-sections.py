#!/usr/bin/env python3
"""Insert "The problem" and "How Quickler solves it" panels into hand-written guide pages.

Usage (from the repo root):
  python3 scripts/insert-solve-sections.py texts.json            # write the pages
  python3 scripts/insert-solve-sections.py texts.json --dry-run  # diff summary only, writes nothing
  python3 scripts/insert-solve-sections.py texts.json --pages-dir src/pages

texts.json: {"<slug>": {"problem_title": "...", "problem_html": "...",
                         "solve_title": "...", "solve_html": "..."}, ...}
<slug> is the file name without .njk, in src/pages/. Pages are JSON front matter ("---json").

Both panels go straight after the "takeaways" panel (The short version), as in the Tennessee
sample (commit 26a17106). Running again replaces the panels it finds (eyebrow "The problem" /
"How Quickler solves it"), so it is idempotent. The file text outside the two panels is never
re-formatted. Checks per page: front matter JSON parses, forbidden words in the inserted text,
panel order (lede, takeaways, problem, solve, then the rest). Exit code 1 if any page fails;
failing pages are not written. (17 Dec 2026)
"""
import argparse, difflib, json, os, re, sys

EYE_PROBLEM = 'The problem'
EYE_SOLVE = 'How Quickler solves it'
EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍]')
FORBIDDEN = [('engineer', re.compile('engineer', re.I)), ('detect', re.compile('detect', re.I)),
             ('flag', re.compile('flag', re.I)), ('certif', re.compile(r'certif(y|ies|ied)\b', re.I)),
             ('em dash', re.compile('—')), ('en dash', re.compile('–')),
             ('emoji', EMOJI), ('compliant', re.compile('complian', re.I))]
KEYS = ('problem_title', 'problem_html', 'solve_title', 'solve_html')


def split_page(text):
    m = re.match(r'---json\n(.*?)\n---\n', text, re.S)
    if not m:
        raise ValueError('no ---json front matter')
    return m.group(1), text[m.end():], m.start(1), m.end(1)


def panel_blocks(fm_text):
    """Return (lines, array_open_idx, array_close_idx, [(start, end)]) for top-level articlePanels."""
    lines = fm_text.split('\n')
    try:
        a = lines.index('  "articlePanels": [')
    except ValueError:
        raise ValueError('no top-level articlePanels array')
    z = next(i for i in range(a + 1, len(lines)) if lines[i] == '  ],' or lines[i] == '  ]')
    blocks, start = [], None
    for i in range(a + 1, z):
        if lines[i] == '    {':
            start = i
        elif lines[i] in ('    }', '    },'):
            blocks.append((start, i)); start = None
    return lines, a, z, blocks


def block_obj(lines, s, e):
    t = '\n'.join(lines[s:e + 1]).rstrip().rstrip(',')
    return json.loads(t)


def render(obj):
    body = json.dumps(obj, indent=2, ensure_ascii=False)
    return '\n'.join('    ' + l for l in body.split('\n'))


def process(text, t):
    fm_text, rest, a, b = split_page(text)
    json.loads(fm_text)  # must parse before
    lines, ai, zi, blocks = panel_blocks(fm_text)
    objs = [block_obj(lines, s, e) for s, e in blocks]
    keep = [(o, '\n'.join(lines[s:e + 1]).rstrip().rstrip(',')) for o, (s, e) in zip(objs, blocks)
            if o.get('eyebrow') not in (EYE_PROBLEM, EYE_SOLVE)]
    idx = [i for i, (o, _) in enumerate(keep) if o.get('kind') == 'takeaways']
    if len(idx) != 1:
        raise ValueError('expected exactly one takeaways panel, found %d' % len(idx))
    prob = {'kind': 'default', 'eyebrow': EYE_PROBLEM, 'heading': t['problem_title'], 'html': t['problem_html']}
    solv = {'kind': 'default', 'eyebrow': EYE_SOLVE, 'heading': t['solve_title'], 'html': t['solve_html']}
    texts = [x for _, x in keep]
    texts[idx[0] + 1:idx[0] + 1] = [render(prob), render(solv)]
    new_lines = lines[:ai + 1] + [',\n'.join(texts)] + lines[zi:]
    new_fm = '\n'.join(new_lines)
    out = text[:a] + new_fm + text[b:]
    problems = verify(out, t)
    return out, problems


def verify(out, t):
    probs = []
    try:
        fm_text, _, _, _ = split_page(out)
        fm = json.loads(fm_text)
    except Exception as ex:
        return ['front matter JSON does not parse: %s' % ex]
    for k in KEYS:
        v = t.get(k)
        if not isinstance(v, str) or not v.strip():
            probs.append('missing or empty field %s' % k)
            continue
        for name, rx in FORBIDDEN:
            if rx.search(v):
                probs.append('forbidden "%s" in %s' % (name, k))
    ap = fm.get('articlePanels', [])
    kinds = [(p.get('kind'), p.get('eyebrow')) for p in ap]
    ti = [i for i, p in enumerate(ap) if p.get('kind') == 'takeaways']
    pi = [i for i, p in enumerate(ap) if p.get('eyebrow') == EYE_PROBLEM]
    si = [i for i, p in enumerate(ap) if p.get('eyebrow') == EYE_SOLVE]
    if not (len(ti) == len(pi) == len(si) == 1 and pi[0] == ti[0] + 1 and si[0] == ti[0] + 2):
        probs.append('panel order wrong: %s' % kinds[:6])
    if not ap or ap[0].get('kind') != 'lede':
        probs.append('first panel is not the lede')
    return probs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('texts')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--pages-dir', default='src/pages')
    ap.add_argument('--eyebrows', help='"problem|solve" eyebrows for another language, e.g. "Het probleem|Hoe Quickler het oplost"')
    args = ap.parse_args()
    if args.eyebrows:
        global EYE_PROBLEM, EYE_SOLVE
        EYE_PROBLEM, EYE_SOLVE = args.eyebrows.split('|')
    data = json.load(open(args.texts, encoding='utf-8'))
    bad = changed = same = 0
    for slug, t in data.items():
        path = os.path.join(args.pages_dir, slug + '.njk')
        if not os.path.exists(path):
            print('FAIL %s: no such page' % slug); bad += 1; continue
        text = open(path, encoding='utf-8').read()
        try:
            out, probs = process(text, t)
        except Exception as ex:
            print('FAIL %s: %s' % (slug, ex)); bad += 1; continue
        if probs:
            print('FAIL %s: %s' % (slug, '; '.join(probs))); bad += 1; continue
        if out == text:
            print('same %s (no change)' % slug); same += 1; continue
        n = sum(1 for l in difflib.unified_diff(text.split('\n'), out.split('\n'), lineterm='') if l[:1] in '+-' and l[:3] not in ('+++', '---'))
        print('%s %s (%d diff lines)' % ('would change' if args.dry_run else 'wrote', slug, n)); changed += 1
        if not args.dry_run:
            open(path, 'w', encoding='utf-8').write(out)
    print('summary: %d changed, %d unchanged, %d failed%s' % (changed, same, bad, ' (dry run)' if args.dry_run else ''))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
