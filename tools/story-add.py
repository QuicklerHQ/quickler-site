#!/usr/bin/env python3
"""Put a story walk on a guide page (text-level edit, keeps the file's formatting).

Usage: tools/story-add.py PAGE.njk STORY.html [--replace "Heading prefix"]...

STORY.html holds the panel body (paragraphs and a list). The panel (eyebrow "Worked example",
heading "A walk with Quickler (illustrative example, ours)") goes before the Official sources panel
(else before the FAQ panel), and the same text goes into seoBody as an h2 before its Official sources
h2 (else at the end). An existing story is replaced. --replace removes another panel of that heading
(and its seoBody section) first. Then run tools/story-check.py on the page.
"""
import json, re, sys
HEAD = "A walk with Quickler (illustrative example, ours)"
args = sys.argv[1:]
page, story_file = args[0], args[1]
repl = [args[i+1] for i, a in enumerate(args) if a == "--replace"]
story = open(story_file).read().strip().replace("\n", "")
t = open(page).read()

def drop_panel(t, prefix):
    pat = re.compile(r'\n    \{\n      "kind": "default",\n(?:      "[a-z]+": .*\n)*?      "heading": "' + re.escape(prefix) + r'[^"]*",\n(?:      "[a-z]+": .*\n)*?    \},?(?=\n)')
    t2, n = pat.subn("", t, count=1)
    return t2, n

def drop_seo(t, prefix):
    m = re.search(r'\n  "seoBody": (".*"),?\n', t)
    if not m: return t
    s = json.loads(m.group(1))
    s2 = re.sub(r"<h[23]>" + re.escape(prefix) + r".*?(?=<h[23]>|$)", "", s, flags=re.S)
    if s2 == s: return t
    return t[:m.start(1)] + json.dumps(s2, ensure_ascii=False) + t[m.end(1):]

for pre in [HEAD[:20]] + repl:
    t, n = drop_panel(t, pre)
    t = drop_seo(t, pre)

panel = ('    {\n      "kind": "default",\n      "eyebrow": "Worked example",\n      "heading": %s,\n      "html": %s\n    },\n'
         % (json.dumps(HEAD), json.dumps(story, ensure_ascii=False)))
for anchor in ('    {\n      "kind": "default",\n      "eyebrow": "Sources"', '    {\n      "kind": "faq"'):
    i = t.find(anchor)
    if i >= 0:
        t = t[:i] + panel + t[i:]; break
else:
    sys.exit("no anchor for panel")

m = re.search(r'\n  "seoBody": (".*"),?\n', t)
if m:
    s = json.loads(m.group(1))
    h2 = "<h2>" + HEAD + "</h2>" + story
    k = s.find("<h2>Official sources")
    s = s[:k] + h2 + s[k:] if k >= 0 else s + h2
    t = t[:m.start(1)] + json.dumps(s, ensure_ascii=False) + t[m.end(1):]
open(page, "w").write(t)
# prove the front matter still parses
json.loads(t.split("---json", 1)[1].split("\n---\n", 1)[0])
print("ok", page)
