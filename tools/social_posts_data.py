#!/usr/bin/env python3
"""Make src/_data/socialPosts.json from the live post log (postlog's CSV).
Run: python3 tools/social_posts_data.py   (then commit, push, publish)
Only live posts with a real link to the post itself; comment/reply rows, profile pages and search links are left out."""
import csv, datetime, json, os, re
LOG = os.environ.get("POSTLOG_FILE", "/home/claude/areas/website/plans/POST-LOG.csv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "_data", "socialPosts.json")
LABEL = {"youtube": "YouTube", "linkedin": "LinkedIn", "x": "X", "facebook": "Facebook", "instagram": "Instagram"}
REAL = {  # a URL counts as the post itself only if it matches
    "youtube": r"youtube\.com/(watch\?v=|shorts/)|youtu\.be/",
    "linkedin": r"linkedin\.com/feed/update/",
    "x": r"x\.com/QuicklerHQ/status/",
    "facebook": r"facebook\.com/(reel/|\d+/videos/|permalink\.php)",
    "instagram": r"instagram\.com/quicklerhq/(p|reel)/",
}
NOT_A_POST = re.compile(r"^(first comment|first-comment|link reply|reply to|link before)", re.I)
_VJ = (json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "_data", "videos.json"))))
VIDEOS = {v["slug"]: v["poster"] for v in _VJ}
VIDFILE = {v["slug"]: v["video"] for v in _VJ}
R2 = "https://videos.quickler.co/"
EXTRA = {"graeme-3min-film": R2 + "graeme-3-minute-film-thumb.jpg", "graeme-main-film": R2 + "graeme-main-film-thumb.jpg"}
OVR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "social_posts_overrides.json")))  # real title and picture per content_id, found in the sched/in captions and covers
rows = list(csv.DictReader(open(LOG, newline="", encoding="utf-8")))
titles = {}
for r in rows:
    if r["title"] and r["content_id"] not in titles:
        titles[r["content_id"]] = r["title"]


def short(t):
    t = t.splitlines()[0] if t else ""
    t = re.sub(r"#\w+", "", t)
    t = re.sub(r"\s*\|\s*Quickler\s*$", "", t).strip()
    t = re.sub(r"\s*\([^)]*\)\s*$", "", t)
    return t.replace("\u2014", ",").replace("\u2013", "-")


out, seen = [], set()
for r in rows:
    p = r["platform"]
    if r["status"] not in ("live", "posted") or p not in REAL:
        continue
    if not re.search(REAL[p], r["url"]):
        continue
    if NOT_A_POST.match(r["notes"] or "") or re.search(r"first-?comment|first reply", r["content_id"] + " " + r["title"], re.I):
        continue
    key = r["url"].rstrip("/")
    if key in seen:
        continue
    seen.add(key)
    t = short(r["title"] or titles.get(r["content_id"], "")) or r["content_id"].replace("-", " ").capitalize()
    d = (r["posted_at"] or "")[:10]
    if not d:
        continue
    img = VIDEOS.get(r["content_id"]) or EXTRA.get(r["content_id"]) or ""
    o = OVR.get(r["content_id"], {})
    t = o.get("title") or t
    img = img or o.get("image", "")
    vid = o.get("video") or VIDFILE.get(r["content_id"], "")
    dt = datetime.date.fromisoformat(d)
    out.append({"dateText": f"{dt.day} {dt.strftime('%b %Y')}", "video": vid, "vertical": bool(o.get("vertical")), "date": d, "platform": p, "platformLabel": LABEL[p], "text": t, "url": r["url"], "image": img})
out.sort(key=lambda x: x["date"], reverse=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(len(out), "posts ->", os.path.normpath(OUT))
