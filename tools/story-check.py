#!/usr/bin/env python3
"""Check the 'A walk with Quickler' story on a guide page.

Usage: tools/story-check.py PAGE.njk [PAGE.njk ...]

Flags, for the story block only:
  - any number (digits, or the words two..twenty, hundred) not found elsewhere on the same page
  - any citation (Regulation 10, section 7, Act 2022, Order 2005, Schedule 1 ...) not found verbatim elsewhere
  - any quoted rule phrase not found elsewhere (quotes next to an input verb are the person's own
    words and are exempt, though numbers inside them are still checked)
  - any input type outside: voice note, photo, location pin, typed answer
  - length outside 120 to 220 words, missing 'illustrative' and 'ours', links, dashes, emoji
Exit code 0 when every page passes.
"""
import json, re, sys, html

HEAD = "A walk with Quickler"
WORDS = {"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9,"ten":10,"eleven":11,
         "twelve":12,"thirteen":13,"fourteen":14,"fifteen":15,"sixteen":16,"seventeen":17,"eighteen":18,
         "nineteen":19,"twenty":20,"hundred":100}
BAD_INPUT = ["video","document","upload","attach","scan","qr","barcode","sketch","signature","email","e-mail",
             "text message","sms","spreadsheet","drawing","selfie","clip","recording of"]
GOOD_INPUT = ["voice note","photo","location pin","typed answer","types","typed"]
CITE = re.compile(r"(?:regulations?\s+\d+(?:\(\d+\))*(?:\([a-z]\))?|sections?\s+\d+[a-z]?(?:\(\d+\))*|"
                  r"schedule\s+\d+|paragraphs?\s+\d+|"
                  r"[A-Z][A-Za-z()' ]*?\b(?:Act|Order|Regulations|Rules|Code)\s+(?:of\s+)?(?:\(Northern Ireland\)\s+)?\d{4}|"
                  r"L\d{2,3}|HSG\d+|BS\s?\d+|PUWER|LOLER|COSHH|RIDDOR|CDM\s*\d*)", re.I)
SPEECH = re.compile(r"voice note|typed|types|type |says|said|reads|send|sends|sent|answer|dictat|tells|replies|writes", re.I)

def strip(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return html.unescape(re.sub(r"\s+", " ", s)).strip()

def load(path):
    t = open(path).read()
    j = json.loads(t.split("---json", 1)[1].split("\n---\n", 1)[0])
    return j

def split_story(j):
    story = None; others = []
    for p in j.get("articlePanels", []):
        if isinstance(p, dict) and (p.get("heading") or "").startswith(HEAD):
            story = p.get("html", "")
        else:
            others.append(json.dumps(p))
    for k, v in j.items():
        if k == "articlePanels": continue
        if k == "seoBody" and isinstance(v, str):
            v = re.sub(r"<h2>" + re.escape(HEAD) + r".*?(?=<h2>|$)", "", v, flags=re.S)
        others.append(json.dumps(v) if not isinstance(v, str) else v)
    return story, others

def flat(others):
    txt = []
    for o in others:
        try:
            o2 = json.loads(o) if o.startswith(("{", "[")) else o
        except Exception:
            o2 = o
        def walk(x):
            if isinstance(x, str): txt.append(strip(x))
            elif isinstance(x, dict):
                for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk(o2)
    return " ".join(txt)

def nums(s):
    out = set()
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", s):
        out.add(m.group(0).replace(",", "").rstrip("."))
    for w in re.findall(r"[a-z]+", s.lower()):
        if w in WORDS: out.add(("w", w))
    return out

def has_num(n, page, pagenums):
    if isinstance(n, tuple):
        return n in pagenums or str(WORDS[n[1]]) in pagenums
    if n in pagenums: return True
    rev = [w for w, v in WORDS.items() if str(v) == n]
    return any(("w", w) in pagenums for w in rev)

def check(path):
    j = load(path); story, others = split_story(j); errs = []
    if story is None: return ["no story panel"]
    page = flat(others); pl = page.lower()
    pagenums = nums(page)
    text = strip(story); low = text.lower()
    wc = len(text.split())
    if not 120 <= wc <= 220: errs.append(f"{wc} words, need 120 to 220")
    if "illustrative" not in low or "ours" not in low: errs.append("not labelled illustrative and ours")
    if "<a " in story.lower(): errs.append("link inside story")
    if re.search("[–—]", story) or re.search("[\U0001F000-\U0001FAFF☀-➿]", story): errs.append("dash or emoji")
    for n in sorted(nums(text), key=str):
        if not has_num(n, page, pagenums): errs.append(f"number not elsewhere on page: {n}")
    for m in CITE.finditer(text):
        c = m.group(0).strip()
        if len(c) > 3 and c.lower() not in pl: errs.append(f"citation not elsewhere on page: {c}")
    for m in re.finditer(r"[\"“]([^\"”]{4,})[\"”]", text):
        q = m.group(1).strip().rstrip(".,")
        ctx = text[max(0, m.start() - 60):m.start()]
        if SPEECH.search(ctx) or SPEECH.search(text[m.end():m.end()+40]): continue
        if q.lower() not in pl: errs.append(f"quoted phrase not elsewhere on page: {q}")
    for b in BAD_INPUT:
        if re.search(r"\b" + re.escape(b), low): errs.append(f"input type outside allowed list: {b}")
    if not any(g in low for g in GOOD_INPUT[:4]): errs.append("shows none of voice note, photo, location pin, typed answer")
    return errs

if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        e = check(p)
        print(("FAIL " if e else "ok   ") + p)
        for x in e: print("     " + x)
        bad += bool(e)
    sys.exit(1 if bad else 0)
