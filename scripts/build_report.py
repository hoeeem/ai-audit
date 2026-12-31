#!/usr/bin/env python3
"""Check an AI Audit report file and build the private HTML page and Markdown report.

Standard library only. Python 3.9 or newer. Sends nothing anywhere.

  python3 scripts/build_report.py work/report.json --out work/ai-audit-report
  python3 scripts/build_report.py work/report.json --out work/ai-audit-report --stats work/ai-audit-data/stats.json
  python3 scripts/build_report.py --sample --out examples/sample-report

The HTML page is templates/report.html with only its report-data block replaced.
The Markdown report holds the same content for people who prefer text.

The build stops if the report still contains an email address, a key, a card
number or another detail that scripts/redact.py should have removed.
"""
import argparse
import datetime as dt
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from redact import scan_text  # noqa: E402

TEMPLATE = ROOT / "templates" / "report.html"
BLOCK = re.compile(r'(<script type="application/json" id="report-data">)(.*?)(</script>)', re.S)
EXTERNAL = re.compile(r'(?:src|href)\s*=\s*["\']\s*(?:https?:)?//|@import|url\(\s*["\']?\s*(?:https?:)?//', re.I)

LISTS = {
    "topics": ("title",),
    "automate": ("task", "job"),
    "skills": ("topic",),
    "ledger": ("project", "verdict"),
}
VERDICTS = ("finish this month", "kill permanently")


def check(d):
    err, warn = [], []
    if not isinstance(d, dict):
        return ["the report must be one JSON object"], warn
    meta = d.get("meta")
    if not isinstance(meta, dict) or not meta.get("period"):
        err.append('meta.period is required, for example "2026" or "November 2026"')
    for key, required in LISTS.items():
        items = d.get(key, [])
        if items is None:
            continue
        if not isinstance(items, list) or any(not isinstance(x, dict) for x in items):
            err.append('"%s" must be a list of objects' % key)
            continue
        for i, x in enumerate(items):
            for r in required:
                if not x.get(r):
                    err.append('"%s" item %d is missing "%s"' % (key, i + 1, r))
    for i, x in enumerate(d.get("ledger") or []):
        v = str(x.get("verdict", "")).strip().lower()
        if v and v not in VERDICTS:
            err.append('ledger item %d verdict must be "Finish this month" or "Kill permanently", not "%s"' % (i + 1, x.get("verdict")))
    for i, x in enumerate(d.get("automate") or []):
        if not x.get("skill"):
            warn.append('automate item %d ("%s") has no starter skill' % (i + 1, x.get("task")))
        if not x.get("never"):
            warn.append('automate item %d ("%s") does not say what the bot must never do' % (i + 1, x.get("task")))
    topics = d.get("topics") or []
    if topics:
        total = sum(float(t.get("share") or 0) for t in topics)
        if abs(total - 100) > 2:
            warn.append("topic shares add up to %s, not 100" % round(total, 1))
    plan = d.get("plan") or {}
    if not (plan.get("blocks") or []):
        warn.append("plan.blocks is empty, so the 90-day plan will not show")
    elif len(plan["blocks"]) != 3:
        warn.append("plan.blocks has %d blocks; the 90-day plan works best with 3 blocks of 30 days" % len(plan["blocks"]))
    if not d.get("automate") and not d.get("skills") and not d.get("ledger"):
        warn.append("none of the three audits has items")
    return err, warn


def fill_numbers(d, stats):
    n = d.setdefault("numbers", {})
    if not n.get("tiles"):
        tiles = [
            {"value": stats.get("messages_you_typed", 0), "label": "messages you typed"},
            {"value": stats.get("chats", 0), "label": "chats"},
            {"value": stats.get("active_days", 0), "label": "active days"},
            {"value": stats.get("longest_streak_days", 0), "label": "longest streak in days"},
        ]
        n["tiles"] = tiles
    if not n.get("by_month"):
        n["by_month"] = stats.get("by_month") or {}
    if not d.get("meta", {}).get("sources") and stats.get("by_source_chats"):
        d.setdefault("meta", {})["sources"] = list(stats["by_source_chats"].keys())
    return d


def md(d):
    meta = d.get("meta") or {}
    out = ["# " + (meta.get("title") or "AI Audit"), ""]
    if meta.get("period"):
        out += ["Period: " + meta["period"], ""]
    if meta.get("sources"):
        out += ["Sources: " + ", ".join(meta["sources"]), ""]
    if meta.get("sample"):
        out += ["Example report with made-up chats.", ""]
    if meta.get("summary"):
        out += [meta["summary"], ""]
    n = d.get("numbers") or {}
    if n.get("tiles"):
        out += ["## The numbers", ""]
        out += ["- %s %s" % (t.get("value"), t.get("label")) for t in n["tiles"]]
        if n.get("by_month"):
            out += ["", "Messages you typed, by month:", ""]
            out += ["- %s: %s" % kv for kv in n["by_month"].items()]
        if n.get("footnote"):
            out += ["", n["footnote"]]
        out.append("")
    if d.get("topics"):
        out += ["## What you came to AI for", ""]
        out += ["- %s: %s%%%s" % (t.get("title"), t.get("share"), (" (" + t["line"] + ")") if t.get("line") else "") for t in d["topics"]]
        out.append("")
    if d.get("automate"):
        out += ["## Audit 1: Automate List", ""]
        for a in d["automate"]:
            out += ["### %s%s" % (a.get("task"), (" (%s times)" % a["times"]) if a.get("times") else ""), ""]
            for k, label in (("evidence", "Evidence"), ("job", "The one job"), ("inputs", "Inputs"), ("output", "Output"),
                             ("never", "Must never"), ("approval", "Asks you before")):
                if a.get(k):
                    out.append("- %s: %s" % (label, a[k]))
            if a.get("skill"):
                out += ["", "Starter skill:", "", "~~~~markdown", a["skill"].rstrip(), "~~~~"]
            out.append("")
    if d.get("skills"):
        out += ["## Audit 2: Skill Gap Audit", ""]
        for k in d["skills"]:
            out += ["### %s%s" % (k.get("topic"), (" (%s questions)" % k["times"]) if k.get("times") else ""), ""]
            if k.get("evidence"):
                out.append("- Evidence: " + k["evidence"])
            if k.get("gap"):
                out.append("- The gap: " + k["gap"])
            for i, w in enumerate(k.get("weeks") or []):
                out.append("%d. %s" % (i + 1, w))
            if k.get("check"):
                out.append("- Day 30 check: " + k["check"])
            out.append("")
    if d.get("ledger"):
        out += ["## Audit 3: Kill-or-Finish Ledger", "", "| Project | Last seen | Verdict | Why | Next step or lesson |", "| --- | --- | --- | --- | --- |"]
        for r in d["ledger"]:
            cells = [r.get("project", ""), r.get("last_seen", ""), r.get("verdict", ""), r.get("why", ""), r.get("next", "")]
            out.append("| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in cells) + " |")
        out.append("")
    leaks = d.get("leaks") or {}
    if leaks.get("workflows") or leaks.get("tools"):
        out += ["## Time and Money Leak Check", ""]
        if leaks.get("workflows"):
            out += ["Repeated workflows:", ""]
            out += ["- %s (%s times): %s" % (w.get("workflow"), w.get("times", "?"), w.get("fix", "")) for w in leaks["workflows"]]
            out.append("")
        if leaks.get("tools"):
            out += ["Tools and subscriptions mentioned:", ""]
            out += ["- %s (%s mentions)%s: %s" % (t.get("tool"), t.get("mentions", "?"),
                                                   (", overlaps with " + t["overlap"]) if t.get("overlap") else "", t.get("action", "")) for t in leaks["tools"]]
            out.append("")
        if leaks.get("note"):
            out += [leaks["note"], ""]
    plan = d.get("plan") or {}
    if plan.get("blocks"):
        out += ["## Your 90-day plan", ""]
        if plan.get("goal"):
            out += ["Goal: " + plan["goal"], ""]
        for b in plan["blocks"]:
            out += ["### %s%s" % (b.get("when", ""), (": " + b["focus"]) if b.get("focus") else ""), ""]
            out += ["- " + s for s in b.get("steps") or []]
            if b.get("done_when"):
                out += ["", "Done when: " + b["done_when"]]
            out.append("")
    if d.get("notes"):
        out += ["## Notes on this report", ""] + ["- " + x for x in d["notes"]] + [""]
    out += ["Built locally from redacted exports. Check every line before you share it.", ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Build the AI Audit HTML page and Markdown report.")
    ap.add_argument("report", nargs="?")
    ap.add_argument("--out", required=True)
    ap.add_argument("--stats", help="stats.json from extract.py, used to fill the numbers")
    ap.add_argument("--sample", action="store_true", help="build the example report")
    ap.add_argument("--check", action="store_true", help="check the report file only")
    args = ap.parse_args()

    path = ROOT / "examples" / "sample-report.json" if args.sample else (pathlib.Path(args.report) if args.report else None)
    if path is None:
        ap.error("give a report file, or use --sample")
    d = json.loads(path.read_text(encoding="utf-8"))
    if args.stats:
        d = fill_numbers(d, json.loads(pathlib.Path(args.stats).read_text(encoding="utf-8")))
    d.setdefault("meta", {}).setdefault("generated", dt.date.today().isoformat())

    err, warn = check(d)
    blob = json.dumps(d, ensure_ascii=False)
    found = scan_text(blob)
    if found:
        err.append("private details still in the report: " + ", ".join("%s x%d" % kv for kv in sorted(found.items())))
    for w in warn:
        print("warning:", w)
    if err:
        for e in err:
            print("error:", e)
        return 1
    if args.check:
        print("report ok")
        return 0

    template = TEMPLATE.read_text(encoding="utf-8")
    if EXTERNAL.search(template):
        print("error: the template loads something from the internet")
        return 1
    safe = blob.replace("</", "<\\/")
    page = BLOCK.sub(lambda m: m.group(1) + "\n" + safe + "\n" + m.group(3), template, count=1)
    out = pathlib.Path(args.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    (out / "ai-audit.html").write_text(page, encoding="utf-8")
    (out / "ai-audit.md").write_text(md(d), encoding="utf-8")
    (out / "report.json").write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    skills = out / "skills"
    for a in d.get("automate") or []:
        if a.get("skill"):
            skills.mkdir(exist_ok=True)
            slug = re.sub(r"[^a-z0-9]+", "-", str(a.get("task", "skill")).lower()).strip("-")[:50] or "skill"
            (skills / (slug + ".md")).write_text(a["skill"].rstrip() + "\n", encoding="utf-8")
    print("wrote", out / "ai-audit.html")
    print("wrote", out / "ai-audit.md")
    if skills.exists():
        print("wrote starter skills in", skills)
    return 0


if __name__ == "__main__":
    sys.exit(main())
