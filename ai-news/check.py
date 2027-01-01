#!/usr/bin/env python3
"""Checks every issue and the alerts file. Run from the repo root: python3 ai-news/check.py"""
import json, pathlib, re, sys
D = pathlib.Path(__file__).parent / "data"
TOPICS = {"models", "tools", "chips", "cloud", "startups", "india", "policy"}
bad = []
def need(ok, msg):
    if not ok: bad.append(msg)
def text(x, keys, where):
    for k in keys: need(isinstance(x.get(k), str) and x[k].strip(), f"{where}: missing {k}")
    need(str(x.get("url", "")).startswith("https://"), f"{where}: url must start with https://")
def date(v, where): need(bool(re.fullmatch(r"\d{4}-\d\d-\d\d", str(v))), f"{where}: bad date {v!r}")
dates = json.loads((D / "index.json").read_text())["issues"]
need(len(dates) == len(set(dates)), "index.json: repeated date")
need({p.stem for p in D.glob("20*.json")} == set(dates), "index.json does not match the issue files")
issues = {d: json.loads((D / f"{d}.json").read_text()) for d in dates if (D / f"{d}.json").exists()}
keys = {f"{d}/{s['id']}" for d, i in issues.items() for s in i["stories"]}
for d, i in issues.items():
    need(i["date"] == d, f"{d}: date field is wrong"); need("updatedAt" in i, f"{d}: no updatedAt")
    ids = [s["id"] for s in i["stories"]]
    need(len(ids) == len(set(ids)), f"{d}: repeated story id")
    need(len({s["url"] for s in i["stories"]}) == len(ids), f"{d}: repeated story url")
    need(len(i["brief"]) == 5 and set(i["brief"]) <= set(ids), f"{d}: brief needs 5 valid ids")
    for s in i["stories"]:
        w = f"{d}/{s['id']}"
        need(bool(re.fullmatch(r"[a-z0-9-]+", s["id"])), f"{w}: bad id")
        text(s, ["title", "source", "summary", "why"], w); date(s.get("date"), w)
        need(s.get("topic") in TOPICS, f"{w}: bad topic"); need(s.get("importance") in {"high", "medium", "low"}, f"{w}: bad importance")
        need(isinstance(s.get("points"), list) and s["points"], f"{w}: no points"); need(isinstance(s.get("companies"), list), f"{w}: no companies list")
    for p in i.get("papers", []): text(p, ["title", "source", "summary", "why"], f"{d} paper"); date(p.get("date"), f"{d} paper")
    for t in i.get("tools", []): text(t, ["tool", "title", "source", "summary"], f"{d} tool"); date(t.get("date"), f"{d} tool")
    for j in i.get("jobs", []):
        text(j, ["title", "company", "location", "source"], f"{d} job"); date(j.get("checked"), f"{d} job")
        need(isinstance(j.get("area"), list) and j["area"], f"{d} job: no area"); need(isinstance(j.get("skills"), list), f"{d} job: no skills list")
        if j.get("posted"): date(j["posted"], f"{d} job")
    for k in i.get("weekly", []): need(k in keys, f"{d}: weekly story {k} not found")
al = json.loads((D / "alerts.json").read_text())["alerts"]
need(len({a["id"] for a in al}) == len(al), "alerts: repeated id")
for a in al: text(a, ["id", "title", "company", "summary"], "alert"); date(a.get("date"), "alert")
print("\n".join(bad) or f"OK: {len(dates)} issues, {len(keys)} stories, {len(al)} launches")
sys.exit(bool(bad))
