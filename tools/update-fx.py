#!/usr/bin/env python3
"""Refresh src/_data/fxrates.json (units of each currency per 1 GBP).

Main source: fawazahmed0 currency API (CC0, daily, 300+ currencies), with its
mirror as fallback. Cross-check, never shown: open.er-api.com. The file is kept
and nothing is written when the download fails or when a rate moves more than 15%
since the last file. A currency on which the two sources differ by more than 3% is
left out of the file (its countries then show US dollars), never shown wrong. Run by hand or from cron; the Eleventy build only reads the file.

    python3 tools/update-fx.py            # refresh
    python3 tools/update-fx.py --dry-run  # show, do not write
"""
import json, os, sys, tempfile, urllib.request

MAIN = "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/gbp.json"
MIRROR = "https://latest.currency-api.pages.dev/v1/currencies/gbp.json"
CHECK = "https://open.er-api.com/v6/latest/GBP"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "src", "_data", "fxrates.json")
# Every currency we show: all countries in tools/countries.json plus the language defaults.
EXTRA = ["GBP", "EUR", "SEK", "DKK", "PLN", "CZK", "HUF", "RON"]
MAX_SOURCE_GAP = 0.03
MAX_MOVE = 0.15


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "quickler-fx/1"}), timeout=25) as r:
        return json.load(r)


def needed():
    c = json.load(open(os.path.join(HERE, "countries.json")))
    return sorted({v["cur"] for v in c.values()} | set(EXTRA))


def main():
    dry = "--dry-run" in sys.argv
    cur = needed()
    main_doc, used = None, None
    for url in (MAIN, MIRROR):
        try:
            main_doc, used = get(url), url
            break
        except Exception as e:
            print("fx: could not read", url, "-", e)
    if not main_doc:
        print("fx: no main source, keeping the committed file")
        return 1
    rates = {k.upper(): float(v) for k, v in main_doc["gbp"].items()}
    try:
        chk = get(CHECK)["rates"]
    except Exception as e:
        print("fx: cross-check source unreachable, keeping the committed file:", e)
        return 1
    new, worst, dropped = {}, (0.0, ""), {}
    for c in cur:
        if c == "GBP":
            new[c] = 1.0
            continue
        if c not in rates or c not in chk:
            print("fx: missing", c, "in a source, keeping the committed file")
            return 1
        gap = abs(rates[c] / chk[c] - 1)
        if gap > worst[0]:
            worst = (gap, c)
        if gap > MAX_SOURCE_GAP:
            # Not shown at all rather than shown wrong: the site falls back to US dollars for that country.
            print(f"fx: sources differ by {gap:.1%} for {c} ({rates[c]} vs {chk[c]}), leaving {c} out (its countries show US$)")
            dropped[c] = f"{gap:.1%}"
            continue
        if not rates[c] > 0:
            print("fx: bad rate for", c)
            return 1
        new[c] = rates[c]
    try:
        old = json.load(open(OUT))
        if old.get("base") == "GBP":
            for c, v in new.items():
                if c in old["rates"] and abs(v / old["rates"][c] - 1) > MAX_MOVE:
                    print(f"fx: {c} moved more than {MAX_MOVE:.0%} ({old['rates'][c]} -> {v}), keeping the committed file")
                    return 1
    except Exception:
        pass
    doc = {
        "source": "fawazahmed0 currency API (CC0), cross-checked against open.er-api.com (check only, never shown)",
        "url": used,
        "date": main_doc.get("date"),
        "base": "GBP",
        "largest_gap_to_check_source": f"{worst[0]:.2%} ({worst[1]})",
        "note": "Units of each currency per 1 GBP. Refreshed by tools/update-fx.py. The build reads this file only.",
        "left_out_sources_disagree": dropped,
        "rates": new,
    }
    text = json.dumps(doc, indent=2) + "\n"
    if dry:
        print(text)
        return 0
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(OUT))
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.replace(tmp, OUT)
    print("fx: wrote", OUT, "for", doc["date"], "- largest gap to the check source", doc["largest_gap_to_check_source"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
