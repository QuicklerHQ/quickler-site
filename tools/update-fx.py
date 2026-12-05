#!/usr/bin/env python3
"""Refresh src/_data/fxrates.json from the ECB daily reference rates.

Run by hand or from cron (the Eleventy build never touches the network; it
reads the committed file). Keeps the old file if the download or the checks
fail, so a bad day can never put a wrong price on the site.

    python3 tools/update-fx.py            # refresh
    python3 tools/update-fx.py --dry-run  # show, do not write
"""
import json, os, sys, tempfile, urllib.request
import xml.etree.ElementTree as ET

URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "src", "_data", "fxrates.json")
NEEDED = ["GBP", "SEK", "DKK", "PLN", "CZK", "HUF", "RON", "CHF", "NOK", "ISK", "TRY", "USD", "CAD", "AUD", "NZD", "SGD", "JPY", "INR", "ZAR", "ILS", "BRL", "MXN"]  # EUR is the base (1.0); AED and SAR are pegged to USD in tools/price.js
MAX_MOVE = 0.15  # refuse a jump bigger than 15% against the committed file


def main():
    dry = "--dry-run" in sys.argv
    try:
        with urllib.request.urlopen(URL, timeout=20) as r:
            root = ET.fromstring(r.read())
    except Exception as e:
        print("fx: download failed, keeping the committed file:", e)
        return 1
    ns = {"e": "http://www.ecb.int/vocabulary/2002-08-01/eurofxref"}
    day = root.find(".//e:Cube[@time]", ns)
    if day is None:
        print("fx: no dated Cube in the ECB file, keeping the committed file")
        return 1
    rates = {c.get("currency"): float(c.get("rate")) for c in day.findall("e:Cube", ns)}
    missing = [c for c in NEEDED if c not in rates]
    if missing:
        print("fx: ECB file lacks", missing, "- keeping the committed file")
        return 1
    new = {c: rates[c] for c in NEEDED}
    if any(not (0 < v < 100000) for v in new.values()):
        print("fx: implausible rate, keeping the committed file")
        return 1
    try:
        old = json.load(open(OUT))["rates"]
        for c, v in new.items():
            if c in old and abs(v / old[c] - 1) > MAX_MOVE:
                print(f"fx: {c} moved more than {MAX_MOVE:.0%} ({old[c]} -> {v}), keeping the committed file")
                return 1
    except Exception:
        pass
    doc = {
        "source": "ECB euro foreign exchange reference rates",
        "url": URL,
        "date": day.get("time"),
        "base": "EUR",
        "note": "Units of each currency per 1 EUR. Refreshed by tools/update-fx.py. The build reads this file only.",
        "rates": {"EUR": 1.0, **new},
    }
    text = json.dumps(doc, indent=2) + "\n"
    if dry:
        print(text)
        return 0
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(OUT))
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.replace(tmp, OUT)
    print("fx: wrote", OUT, "for", day.get("time"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
