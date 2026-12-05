#!/usr/bin/env python3
"""Layout clash detector for the built site (_site/).

Opens pages in headless Chromium at several widths and flags:
  overlap     two visible text boxes / images / buttons that overlap
  spill       text running past its container, or past the viewport edge
  hscroll     the page scrolls sideways
  edge        text touching the viewport edge (no margin)

Intended overlays (text on a hero photo etc.) are ignored when the element or
an ancestor carries  data-layout-ok  (any value). Decorative, aria-hidden,
invisible and fixed-position elements (cookie banner, floating button) are
skipped automatically.

Usage:
  python3 tools/layout-check.py [--site _site] [--out layout-report]
         [--widths 360,768,1024,1280,1440,1920] [--chrome-all] [--max-pages N]

Pages: one page per template per language (full checks), plus, with
--chrome-all, the nav and footer on EVERY page (at the chrome widths).
Report: <out>/report.md, <out>/report.json, <out>/crops/*.png.
Exit code 1 when any clash is found (the workflow runs it report-only).
"""
import argparse, hashlib, http.server, json, os, re, socketserver, sys, threading
from pathlib import Path
from urllib.parse import unquote

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("pip install playwright && playwright install chromium")

WIDTHS = [360, 768, 1024, 1280, 1440, 1920]
CHROME_WIDTHS = [360, 1024, 1440, 1920]
LANGS = set("bg cs da de el es et fi fr ga hr hu it lt lv mt nl pl pt ro sk sl sv".split())

DETECT_JS = r"""
(opts) => {
  const vw = document.documentElement.clientWidth, out = [];
  const scope = opts.scope ? [...document.querySelectorAll(opts.scope)] : null;
  const inScope = el => !scope || scope.some(s => s.contains(el));
  const desc = el => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    const c = (typeof el.className === 'string' ? el.className : '').trim().split(/\s+/).filter(Boolean).slice(0, 2);
    if (c.length) s += '.' + c.join('.');
    const t = (el.innerText || el.getAttribute('alt') || el.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 30);
    return t ? s + ' "' + t + '"' : s;
  };
  const okCache = new Map();
  const skipEl = el => {   // marked ok, hidden, decorative, fixed
    if (okCache.has(el)) return okCache.get(el);
    let r = false;
    for (let e = el; e && e !== document.documentElement; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (e.hasAttribute('data-layout-ok') || e.getAttribute('aria-hidden') === 'true'
          || cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) < 0.05
          || cs.position === 'fixed' || e.tagName === 'SCRIPT' || e.tagName === 'STYLE'
          || e.tagName === 'NOSCRIPT' || e.tagName === 'TEMPLATE' || e.hasAttribute('hidden')
          || (cs.position === 'absolute' && cs.clip !== 'auto')
          || (cs.overflowX !== 'visible' && e.getBoundingClientRect().width <= 2)) { r = true; break; }
    }
    okCache.set(el, r); return r;
  };
  const clipOf = el => {   // intersect rect with overflow-clipping ancestors
    let box = null;
    for (let e = el.parentElement; e && e !== document.documentElement; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.overflowX !== 'visible' || cs.overflowY !== 'visible') {
        const r = e.getBoundingClientRect();
        const b = { l: cs.overflowX !== 'visible' ? r.left : -1e9, r: cs.overflowX !== 'visible' ? r.right : 1e9,
                    t: cs.overflowY !== 'visible' ? r.top : -1e9, b: cs.overflowY !== 'visible' ? r.bottom : 1e9 };
        box = box ? { l: Math.max(box.l, b.l), r: Math.min(box.r, b.r), t: Math.max(box.t, b.t), b: Math.min(box.b, b.b) } : b;
      }
    }
    return box;
  };
  const items = [];
  const push = (kind, el, r) => {
    if (r.width < 2 || r.height < 2) return;
    const c = clipOf(el);
    let l = r.left, rt = r.right, t = r.top, b = r.bottom;
    if (c) { l = Math.max(l, c.l); rt = Math.min(rt, c.r); t = Math.max(t, c.t); b = Math.min(b, c.b); if (rt - l < 2 || b - t < 2) return; }
    items.push({ kind, el, l: l + scrollX, r: rt + scrollX, t: t + scrollY, b: b + scrollY, full: { l: r.left + scrollX, r: r.right + scrollX } });
  };
  // text boxes: one per line of every non-empty text node
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = walker.nextNode())) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement;
    if (!el || skipEl(el) || !inScope(el)) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) {
      // font boxes are taller than the line: judge on the middle 60% so tight headings do not false-alarm
      const m = r.height * 0.2;
      push('text', el, new DOMRect(r.left, r.top + m, r.width, r.height - 2 * m));
    }
  }
  // images and icons
  for (const el of document.querySelectorAll('img, svg, video, canvas, picture')) {
    if (skipEl(el) || !inScope(el)) continue;
    if (el.tagName === 'svg' && el.closest('svg') !== el) continue;
    if (el.tagName === 'IMG' && el.closest('picture')) continue;
    const cs = getComputedStyle(el);
    if (cs.position === 'absolute' && el.parentElement) {   // background-style fills are layers, not content
      const pr = el.parentElement.getBoundingClientRect(), r = el.getBoundingClientRect();
      if (r.width >= pr.width - 2 && r.height >= pr.height - 2) continue;
    }
    push('image', el, el.getBoundingClientRect());
  }
  // buttons and links drawn as boxes
  for (const el of document.querySelectorAll('a, button, input, select, textarea')) {
    if (skipEl(el) || !inScope(el)) continue;
    const cs = getComputedStyle(el);
    const boxed = cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none' || parseFloat(cs.borderTopWidth) > 0;
    if (boxed) push('control', el, el.getBoundingClientRect());
  }
  // 1. overlaps (sweep on left edge)
  items.sort((a, b) => a.l - b.l);
  const seen = new Set();
  for (let i = 0; i < items.length; i++) {
    const A = items[i];
    for (let j = i + 1; j < items.length && items[j].l < A.r - 2; j++) {
      const B = items[j];
      if (A.el === B.el || A.el.contains(B.el) || B.el.contains(A.el)) continue;
      if (A.kind === 'control' && B.kind === 'control' && (A.el.contains(B.el) || B.el.contains(A.el))) continue;
      // a box under its own text is not a clash
      if ((A.kind === 'control') !== (B.kind === 'control') && A.kind !== 'image' && B.kind !== 'image') {
        const ctl = A.kind === 'control' ? A : B, oth = ctl === A ? B : A;
        if (ctl.el.contains(oth.el)) continue;
      }
      const w = Math.min(A.r, B.r) - Math.max(A.l, B.l), h = Math.min(A.b, B.b) - Math.max(A.t, B.t);
      if (w <= 3 || h <= 3) continue;
      const small = Math.min((A.r - A.l) * (A.b - A.t), (B.r - B.l) * (B.b - B.t));
      if (w * h < 0.15 * small) continue;
      // two controls that merely wrap the same content, or a control and text it visually frames, are not clashes
      if (A.kind === 'control' && B.kind === 'text' && w * h < 0.5 * small) continue;
      if (B.kind === 'control' && A.kind === 'text' && w * h < 0.5 * small) continue;
      const key = desc(A.el) + '|' + desc(B.el);
      if (seen.has(key)) continue; seen.add(key);
      out.push({ type: 'overlap', a: desc(A.el), b: desc(B.el), kinds: A.kind + '/' + B.kind,
                 rect: { l: Math.min(A.l, B.l), t: Math.min(A.t, B.t), r: Math.max(A.r, B.r), b: Math.max(A.b, B.b) } });
    }
  }
  // 2. text spilling out of its box
  for (const el of document.querySelectorAll('body *')) {
    if (!inScope(el) || skipEl(el)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'inline' || cs.display === 'contents' || cs.overflowX !== 'visible') continue;
    if (el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && [...el.childNodes].some(c => c.nodeType === 3 && c.nodeValue.trim())) {
      const r = el.getBoundingClientRect();
      out.push({ type: 'spill', a: desc(el), b: 'its own box (' + Math.round(r.width) + 'px wide, text needs ' + el.scrollWidth + 'px)',
                 rect: { l: r.left + scrollX, t: r.top + scrollY, r: r.left + scrollX + Math.max(el.scrollWidth, r.width), b: r.bottom + scrollY } });
    }
  }
  for (const it of items) {
    if (it.kind !== 'text') continue;
    if (it.r - scrollX > vw + 1.5 || it.l - scrollX < -1.5) {   // clipped box: ellipsis-truncated text is deliberate
      out.push({ type: 'spill', a: desc(it.el), b: 'the viewport edge (' + vw + 'px)',
                 rect: { l: Math.max(0, it.l), t: it.t, r: Math.min(vw, it.r) + 20, b: it.b } });
    } else if (it.l < 6 || it.r > vw - 6) {
      out.push({ type: 'edge', a: desc(it.el), b: 'no margin to the viewport edge',
                 rect: { l: it.l, t: it.t, r: it.r, b: it.b } });
    }
  }
  // 3. sideways scroll
  const sw = document.documentElement.scrollWidth;
  if (sw > vw + 1) out.push({ type: 'hscroll', a: 'page', b: 'scrolls sideways: ' + sw + 'px wide in a ' + vw + 'px window', rect: null });
  return out;
}
"""


class Handler(http.server.SimpleHTTPRequestHandler):
    root = "."

    def translate_path(self, path):
        p = unquote(path.split("?")[0].split("#")[0]).lstrip("/")
        f = Path(self.root) / p
        if f.is_dir():
            f = f / "index.html"
        if not f.exists() and Path(str(f) + ".html").exists():
            f = Path(str(f) + ".html")
        return str(f)

    def log_message(self, *a):
        pass


def serve(root):
    Handler.root = root
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def page_list(site):
    """[(url_path, lang, template_key)] for every html page."""
    pages = []
    for f in sorted(Path(site).rglob("*.html")):
        rel = f.relative_to(site).as_posix()
        if rel.startswith(("appui/", "print/", "twiml/", "templates-files/")) or "/templates-files/" in rel:
            continue
        top = rel.split("/")[0]
        lang = top if top in LANGS else "en"
        try:
            html = f.read_text("utf-8", "ignore")
        except OSError:
            continue
        if re.search(r'http-equiv="refresh"', html[:6000]) and "<nav" not in html[:6000]:
            continue   # redirect stubs
        m = re.search(r"<body[^>]*class=\"([^\"]*)\"", html[:6000])
        body = " ".join(sorted((m.group(1) if m else "").split()))
        # template signature: body classes + the set of classes on structural blocks
        blocks = set()
        for tag in re.findall(r"<(?:main|section|article|aside|header|footer|form|table)\b[^>]*class=\"([^\"]*)\"", html):
            blocks.update(tag.split())
        sig = hashlib.md5((body + "|" + " ".join(sorted(blocks))).encode()).hexdigest()[:8]
        key = f"{lang}|{sig}"
        pages.append(("/" + rel, lang, key))
    return pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="_site")
    ap.add_argument("--out", default="layout-report")
    ap.add_argument("--widths", default=",".join(map(str, WIDTHS)))
    ap.add_argument("--chrome-all", action="store_true", help="nav + footer on every page")
    ap.add_argument("--chrome-widths", default=",".join(map(str, CHROME_WIDTHS)))
    ap.add_argument("--max-pages", type=int, default=0)
    ap.add_argument("--only", default="", help="substring filter on page path (testing)")
    ap.add_argument("--exe", default=os.environ.get("CHROMIUM_EXE", ""))
    ap.add_argument("--max-crops", type=int, default=80)
    a = ap.parse_args()
    widths = [int(w) for w in a.widths.split(",")]
    out = Path(a.out); (out / "crops").mkdir(parents=True, exist_ok=True)

    pages = page_list(a.site)
    if a.only:
        pages = [p for p in pages if a.only in p[0]]
    seen, sample = set(), []
    for p in pages:
        if p[2] not in seen:
            seen.add(p[2]); sample.append(p)
    for p in pages:   # every language home is always sampled
        if p[0] in ("/index.html",) or (p[0].count("/") == 2 and p[0].endswith("/index.html") and p[1] in LANGS):
            if p not in sample:
                sample.append(p)
    if a.max_pages:
        sample = sample[: a.max_pages]
    sample_set = {p[0] for p in sample}
    chrome_only = [p for p in pages if p[0] not in sample_set] if a.chrome_all else []
    print(f"{len(pages)} pages; {len(sample)} sampled in full, {len(chrome_only)} chrome-only", flush=True)

    srv, port = serve(a.site)
    base = f"http://127.0.0.1:{port}"
    findings, crops_made = [], 0

    with sync_playwright() as pw:
        kw = {"executable_path": a.exe} if a.exe else {}
        br = pw.chromium.launch(args=["--no-sandbox", "--disable-gpu"], **kw)
        ctx_by_w = {}
        for w in widths:
            ctx_by_w[w] = br.new_context(viewport={"width": w, "height": 900}, reduced_motion="reduce")
            ctx_by_w[w].route(re.compile(r".*\.(mp4|webm|mov)(\?.*)?$"), lambda r: r.abort())
        jobs = [(p, None) for p in sample] + [(p, "nav, footer, .site-foot") for p in chrome_only]
        cw = [int(w) for w in a.chrome_widths.split(",")]
        for (path, lang, key), scope in jobs:
            for w in (cw if scope else widths):
                if w not in ctx_by_w:
                    ctx_by_w[w] = br.new_context(viewport={"width": w, "height": 900}, reduced_motion="reduce")
                ctx = ctx_by_w[w]
                pg = ctx.new_page()
                try:
                    pg.goto(base + path, wait_until="load" if not scope else "domcontentloaded", timeout=30000)
                    pg.wait_for_timeout(250 if not scope else 120)
                    pg.add_style_tag(content="*{animation:none!important;transition:none!important}")
                    res = pg.evaluate(DETECT_JS, {"scope": scope})
                    if True:   # the header turns into a slim full-width bar once scrolled: check that state too
                        pg.evaluate("window.scrollTo(0, 500)"); pg.wait_for_timeout(350)
                        for f in pg.evaluate(DETECT_JS, {"scope": "nav"}):
                            f["a"] = "[scrolled] " + f["a"]; res.append(f)
                        pg.evaluate("window.scrollTo(0, 0)")
                    for f in res:
                        f.update(page=path, width=w, lang=lang, template=key, crop=None)
                        if f["rect"] and crops_made < a.max_crops and f["type"] != "hscroll":
                            r = f["rect"]
                            clip = {"x": max(0, r["l"] - 24), "y": max(0, r["t"] - 24),
                                    "width": min(w, r["r"] - r["l"] + 48), "height": min(400, r["b"] - r["t"] + 48)}
                            clip["width"] = min(clip["width"], w - clip["x"])
                            fn = f"{len(findings):04d}-{lang}-{w}-{f['type']}.png"
                            try:
                                pg.screenshot(path=str(out / "crops" / fn), clip=clip, full_page=True)
                                f["crop"] = "crops/" + fn; crops_made += 1
                            except Exception:
                                pass
                        findings.append(f)
                except Exception as e:
                    findings.append({"type": "error", "page": path, "width": w, "lang": lang, "a": str(e)[:120], "b": "", "rect": None, "crop": None, "template": key})
                finally:
                    pg.close()
        br.close()
    srv.shutdown()

    # group identical clashes (same type, elements) across widths and pages
    groups = {}
    for f in findings:
        g = groups.setdefault((f["type"], f["lang"], f["a"], f["b"]), {"f": f, "widths": set(), "pages": set()})
        g["widths"].add(f["width"]); g["pages"].add(f["page"])
    real = [g for k, g in groups.items() if k[0] != "error"]
    by_type, by_lang = {}, {}
    for g in real:
        by_type[g["f"]["type"]] = by_type.get(g["f"]["type"], 0) + 1
        by_lang[g["f"]["lang"]] = by_lang.get(g["f"]["lang"], 0) + 1
    (out / "report.json").write_text(json.dumps({"by_type": by_type, "by_lang": by_lang, "raw_findings": len(findings),
        "findings": [dict(g["f"], widths=sorted(g["widths"]), pages=sorted(g["pages"])[:5], page_count=len(g["pages"])) for g in real]}, indent=1, default=str))
    lines = ["# Layout clash report", "",
             f"Clashes (grouped): **{len(real)}**. By type: {by_type or 'none'}. By language: {by_lang or 'none'}.", "",
             "Report-only: this does not block deploys.", ""]
    for g in sorted(real, key=lambda g: (g["f"]["type"], g["f"]["lang"])):
        f = g["f"]
        lines += [f"## {f['type']} | {f['lang']} | widths {sorted(g['widths'])}",
                  f"- page: {f['page']} ({len(g['pages'])} page(s))", f"- A: {f['a']}", f"- B: {f['b']}"]
        if f.get("crop"):
            lines.append(f"- crop: {f['crop']}")
        lines.append("")
    errs = [f for f in findings if f["type"] == "error"]
    if errs:
        lines += ["## Page errors (not clashes)"] + [f"- {e['page']} @{e['width']}: {e['a']}" for e in errs[:20]]
    (out / "report.md").write_text("\n".join(lines))
    print("\n".join(lines[:4]))
    print(f"report: {out}/report.md")
    sys.exit(1 if real else 0)


if __name__ == "__main__":
    main()
