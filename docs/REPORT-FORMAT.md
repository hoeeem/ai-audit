# Report format

`scripts/build_report.py` reads one JSON file and builds the HTML page and the Markdown report. Leave a field empty or out to hide its section.

```json
{
  "meta": {
    "title": "AI Audit",
    "period": "2026",
    "sources": ["chatgpt", "claude"],
    "sample": false,
    "summary": "One or two plain sentences on what the period was about."
  },
  "numbers": {
    "tiles": [{"value": 412, "label": "messages you typed"}],
    "by_month": {"2026-01": 22},
    "footnote": "Optional note, for example when logs start late."
  },
  "topics": [{"title": "Writing and editing posts", "share": 31, "line": "Optional detail"}],
  "automate": [{
    "task": "Rewrite a rough post in my voice",
    "times": 23,
    "evidence": "23 messages across 17 chats.",
    "job": "The one job, in one sentence.",
    "inputs": "What goes in.",
    "output": "What comes out.",
    "never": "What the bot must never do.",
    "approval": "What it asks before doing.",
    "skill": "---\nname: rewrite-post\n..."
  }],
  "skills": [{
    "topic": "Position sizing and risk",
    "times": 11,
    "evidence": "11 questions across March, June and October.",
    "gap": "Why it looks unlearned.",
    "weeks": ["Week 1: ...", "Week 2: ...", "Week 3: ...", "Week 4: ..."],
    "check": "Day 30 check."
  }],
  "ledger": [{
    "project": "Portfolio tracker spreadsheet",
    "last_seen": "2026-04-02",
    "verdict": "Kill permanently",
    "why": "Reason from the evidence.",
    "next": "Next step, or the lesson."
  }],
  "leaks": {
    "workflows": [{"workflow": "Reformatting notes into a post", "times": 16, "fix": "Save the format as a skill."}],
    "tools": [{"tool": "Two AI subscriptions", "mentions": 6, "overlap": "each other", "action": "Check which one you used."}],
    "note": "Optional note."
  },
  "plan": {
    "goal": "Optional goal in the user's words.",
    "blocks": [{"when": "Days 1 to 30", "focus": "Automate the top repeat job", "steps": ["..."], "done_when": "..."}]
  },
  "notes": ["Anything the reader should know about the evidence."]
}
```

Rules:

- `meta.period` is required.
- `ledger` verdicts must be exactly `Finish this month` or `Kill permanently`.
- Topic shares should add up to 100.
- `plan.blocks` works best with 3 blocks.
- If `numbers` is empty and you pass `--stats work/data/stats.json`, the build fills the tiles, the months and the sources from the counted stats.
- The build stops if the report still holds an email address, a key or a card number.
