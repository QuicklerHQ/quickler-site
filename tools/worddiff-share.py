#!/home/claude/ops-venv/bin/python
"""Word diff for pages moved to the share (shared Record) format.

Proves the words a reader sees did not change: renders the pre-change build
and the new build in headless Chromium, takes the visible text of <main>
(every <details> opened first), and compares the words.

  worddiff-share.py --base DIR [--build] PAGE [PAGE ...]
    --base DIR  a pre-change build (npx @11ty/eleventy --output=DIR at the old commit)
    --build     rebuild _site from the working tree first
    PAGE        a page slug (site-safety-inspection-uk) or a site path

Report per page:
  missing  lines of the old page (layout labels removed) not found word for word in
           the new page (must be none); words gone = words absent altogether
  added    words only in the new page (expected: Record labels such as "In short",
           "At a glance", the head meta line)
  glue     new words that are two old words stuck together (a heading glued to
           its text, as happened in the pilot)
Exit 1 if any page has removed words or glue.
"""
import argparse, collections, functools, http.server, os, re, subprocess, sys, threading

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve(root):
    h = functools.partial(Quiet, directory=root)
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]


def words(text):
    out = []
    for t in text.split():
        t = t.strip(".,;:!?()[]\"'“”‘’·•–—-")
        if t:
            out.append(t)
    return out


# Labels drawn by the OLD guide layout itself, not words of the article
# (Step N, IN SHORT, Transcript, the meta line "Quickler guide · Quickler Ltd").
OLD_CHROME = ".q-type, .site-rec-label, .site-group-label, .site-rec-meta, .site-rec-top"
JS = """(drop) => { document.querySelectorAll('details').forEach(d => d.open = true);
  if (drop) document.querySelectorAll(drop).forEach(e => e.remove());
  const m = document.querySelector('main') || document.body; return m.innerText; }"""


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--show", type=int, default=40)
    ap.add_argument("pages", nargs="+")
    a = ap.parse_args()
    if a.build:
        subprocess.run(["npx", "@11ty/eleventy", "--quiet"], cwd=SITE, check=True,
                       stdout=subprocess.DEVNULL)
    from playwright.sync_api import sync_playwright
    pb, pn = serve(os.path.abspath(a.base)), serve(os.path.join(SITE, "_site"))
    bad = 0
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 390, "height": 900})
        for page in a.pages:
            path = page if page.startswith("/") else "/pages/%s.html" % page
            texts = []
            for port, drop in ((pb, OLD_CHROME), (pn, "")):
                pg.goto("http://127.0.0.1:%d%s" % (port, path), wait_until="load")
                texts.append(pg.evaluate(JS, drop))
            old, new = collections.Counter(words(texts[0])), collections.Counter(words(texts[1]))
            removed, added = old - new, new - old
            # every line of the old page must appear, word for word, in the new page
            newflat = norm(texts[1])
            missing = [norm(l) for l in texts[0].splitlines() if norm(l) and norm(l) not in newflat]
            gone = set(old) - set(new)
            oldset = set(old)
            glue = []
            for w in added:
                for i in range(1, len(w)):
                    l, r = w[:i].strip(".,;:!?"), w[i:].strip(".,;:!?")
                    if l in oldset and r in oldset and len(l) > 1 and len(r) > 1:
                        glue.append(w); break
            ok = not missing and not gone and not glue
            bad += not ok
            print("%s %s  old %d words, new %d, lines missing %d, words gone %d, glue %d, fewer copies %d, added %d" % (
                "PASS" if ok else "FAIL", path, sum(old.values()), sum(new.values()), len(missing),
                len(gone), len(glue), sum(removed.values()), sum(added.values())))
            for l in missing[: a.show]:
                print("  missing line:", l[:200])
            if removed:
                print("  fewer copies (a duplicate dropped is fine if no line is missing):", " ".join("%s x%d" % kv for kv in removed.most_common(a.show)))
            if glue:
                print("  glue:", " ".join(glue[: a.show]))
            if added:
                print("  added:", " ".join("%s x%d" % kv for kv in added.most_common(a.show)))
        br.close()
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
