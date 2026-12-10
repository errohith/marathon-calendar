"""Move races dropped from data/events.json into data/past.json.

Run by the archive-past-races workflow after each push that changes events.json.
Takes the previous events.json (path in argv[1]) and adds every event that is gone
from the current file and whose race day is today or earlier (Asia/Kolkata) to past.json.
"""
import json
import sys
from datetime import datetime, timedelta, timezone

today = (datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)).date().isoformat()


def events(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return []
    return [dict(e, region=r["name"]) for r in data.get("regions", []) for e in r.get("events", [])]


key = lambda e: (e.get("name", "").strip().lower(), e.get("date", ""))
prev, cur = events(sys.argv[1]), events("data/events.json")
cur_keys = {key(e) for e in cur}

with open("data/past.json", encoding="utf-8") as f:
    past = json.load(f)
have = {key(e) for e in past["events"]}

added = 0
for e in prev:
    if e.get("date") and e["date"] <= today and not e.get("dateNote") and key(e) not in cur_keys and key(e) not in have:
        past["events"].append({k: e.get(k, "") for k in ("name", "city", "region", "date", "link")})
        have.add(key(e))
        added += 1

past["events"].sort(key=lambda e: e["date"], reverse=True)
with open("data/past.json", "w", encoding="utf-8") as f:
    json.dump(past, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"archived {added} past race(s)")
