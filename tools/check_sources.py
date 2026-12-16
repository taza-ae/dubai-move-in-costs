#!/usr/bin/env python3
"""Monthly re-check: fetch each source that allows scripts and look for its 'check' phrases.
Sources marked manual (DEWA) are listed for a person to open in a browser; see MONTHLY-CHECK.md.
Exit code 1 if a phrase is missing, so a change is noticed."""
import html, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; dubai-move-in-costs source check; +https://github.com/taza-ae/dubai-move-in-costs)"


def text(url):
    url = re.sub(r"(web\.archive\.org/web/\d{14})/", r"\1id_/", url)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    raw = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
    raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
    return re.sub(r"\s+([).,])", r"\1", re.sub(r"\(\s+", "(", t))


def main():
    sources = json.load(open(os.path.join(ROOT, "records", "sources.json"), encoding="utf-8"))["sources"]
    bad = 0
    for sid, s in sources.items():
        if s.get("manual"):
            print(f"MANUAL  {sid}: open {s['url']} and look for: " + " | ".join(s["check"]))
            continue
        try:
            t = text(s["url"])
        except Exception as e:  # noqa: BLE001
            print(f"ERROR   {sid}: {e}"); bad += 1; continue
        miss = [c for c in s["check"] if re.sub(r"\s+", " ", c) not in t]
        print(("OK      " if not miss else "CHANGED ") + sid + ("" if not miss else ": missing " + " | ".join(miss)))
        bad += bool(miss)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
