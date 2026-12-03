#!/usr/bin/env python3
"""Submit changed quickler.co URLs to IndexNow (https://www.indexnow.org).

Reads the sitemap, keeps pages whose <lastmod> is on or after a cut-off date,
and POSTs them in one batch to api.indexnow.org (shared with Bing, Yandex, Seznam).

  tools/indexnow.py                      last 7 days
  tools/indexnow.py --since 2026-12-01   since a date
  tools/indexnow.py --since-commit abc1  since that commit's date
  tools/indexnow.py --sitemap _site/sitemap.xml --dry-run

Key file: 736d1ddfd55e83d9a251ced5e4d3f12d.txt at the site root (must be live first).
Prints the API status; 200 or 202 means accepted.
"""
import argparse, json, re, subprocess, sys, urllib.request, urllib.error
from datetime import date, timedelta

HOST = "quickler.co"
KEY = "736d1ddfd55e83d9a251ced5e4d3f12d"
KEY_URL = f"https://{HOST}/{KEY}.txt"
API = "https://api.indexnow.org/indexnow"
SITEMAPS = [f"https://{HOST}/sitemap.xml"]  # video-sitemap: add here if wanted


def load(src):
    if src.startswith("http"):
        return urllib.request.urlopen(src, timeout=30).read().decode()
    return open(src, encoding="utf-8").read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="YYYY-MM-DD")
    ap.add_argument("--since-commit", help="use this commit's date")
    ap.add_argument("--sitemap", action="append", help="URL or file (default: live sitemap)")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.since_commit:
        cut = subprocess.check_output(["git", "show", "-s", "--format=%cs", a.since_commit], text=True).strip()
    elif a.since:
        cut = a.since
    else:
        cut = (date.today() - timedelta(days=7)).isoformat()
    urls = []
    for sm in a.sitemap or SITEMAPS:
        for blk in re.findall(r"<url>(.*?)</url>", load(sm), re.S):
            loc = re.search(r"<loc>([^<]+)</loc>", blk)
            lm = re.search(r"<lastmod>([^<]+)</lastmod>", blk)
            if loc and lm and lm.group(1)[:10] >= cut and loc.group(1).startswith(f"https://{HOST}/"):
                urls.append(loc.group(1))
    urls = sorted(set(urls))
    print(f"{len(urls)} URLs with lastmod >= {cut}")
    if not urls or a.dry_run:
        return 0
    status = 0
    for i in range(0, len(urls), 10000):
        body = json.dumps({"host": HOST, "key": KEY, "keyLocation": KEY_URL, "urlList": urls[i:i + 10000]}).encode()
        req = urllib.request.Request(API, body, {"Content-Type": "application/json; charset=utf-8"})
        try:
            r = urllib.request.urlopen(req, timeout=30)
            code, txt = r.status, r.read().decode()[:200]
        except urllib.error.HTTPError as e:
            code, txt = e.code, e.read().decode()[:200]
        print(f"IndexNow response: {code} {txt}")
        if code not in (200, 202):
            status = 1
    return status


sys.exit(main())
