#!/usr/bin/env python3
"""Is a gTLD Trust Index phishing label still backed by its source?

Give it one or more domains. It reads gTLD Trust Index's public record for each and looks for the domain in
Phishing Army's current list. It never opens the domain itself. Python 3, no packages needed.

    python3 check_label.py example.com another.example
"""
import json, sys, time, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (label check)"}
LIST = "https://phishing.army/download/phishing_army_blocklist_extended.txt"


def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read().decode("utf-8", "replace")


def main(domains):
    listed = {l.strip().lower() for l in fetch(LIST).splitlines() if l.strip() and not l.startswith("#")}
    for d in (x.lower().strip(".") for x in domains):
        rec = json.loads(fetch(f"https://gtldti.com/api/v1/domains/{d}/intelligence"))
        reports = [r for r in (rec.get("abuse") or {}).get("recent", []) if r.get("source") == "phishing_army"]
        parts = d.split(".")
        in_list = any(".".join(parts[i:]) in listed for i in range(len(parts) - 1)) or any(x.endswith("." + d) for x in listed)
        if not reports:
            print(f"{d}: gTLD Trust Index shows no Phishing Army report")
        for r in reports:
            state = "resolved" if r.get("resolved") else "NOT resolved"
            verdict = "source still lists it" if in_list else "source does NOT list it now"
            print(f"{d}: reported {r['reportedAt'][:10]}, marked {state}; {verdict}")
        time.sleep(1.2)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
