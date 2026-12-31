# AI Audit

Turn your AI chat history into a private year or month in review, then into a plan for what to automate, learn, finish or drop.

It reads ChatGPT and Claude data exports, Claude Code and Codex logs, Cursor chats, Grok or Grok Bot history saved as text, Gemini chats, and pasted notes. It redacts private details first, counts with local scripts, and builds a self-contained HTML page and a Markdown report on your own computer.

## What you get

- **The numbers:** messages you typed, chats, active days, longest streak, and messages by month.
- **What you came to AI for:** your main topics, with shares.
- **Audit 1, the Automate List:** tasks you asked for 5 or more times, each turned into a one-job bot spec and a starter skill you can save.
- **Audit 2, the Skill Gap Audit:** topics you kept asking AI to explain, each with a 30-day drill plan and a day 30 check.
- **Audit 3, the Kill-or-Finish Ledger:** projects you started and left, each marked Finish this month or Kill permanently, with the reason.
- **Time and Money Leak Check:** repeated manual workflows, and tools that overlap.
- **A 90-day plan:** three blocks of 30 days, each with a "done when" line.

See the [example report](examples/sample-report/ai-audit.md), built from made-up chats. Open [examples/sample-report/ai-audit.html](examples/sample-report/ai-audit.html) in a browser to see the page.

## Private by default

- Redaction runs before anything reads your chats. It replaces emails, phone numbers, card and account numbers, sort codes, IBANs, wallet addresses, API keys, passwords, seed phrases, postcodes and street addresses.
- The scripts use the Python standard library only and send nothing anywhere.
- The HTML report loads no fonts, scripts or images from the internet.
- `work/` holds your working files and is gitignored.

The AI you run this with still processes what it reads, as in any chat. Read [docs/PRIVACY.md](docs/PRIVACY.md).

## Quick start

You need Python 3.9 or newer for the scripts. The prompt also works without Python.

1. Get your exports. [docs/HOW-TO-USE.md](docs/HOW-TO-USE.md) explains where each app puts them.
2. Open this repository in Grok Bot, Claude Code, Cursor or Codex.
3. Say:

```text
Run AI Audit on my exports in work/raw for 2026.
```

4. Open `work/report/ai-audit.html`.

Using ChatGPT, Claude, Grok or Gemini in a web chat? Paste [prompts/standalone-prompt.md](prompts/standalone-prompt.md) and attach your redacted export.

## Run the scripts yourself

```sh
python3 scripts/redact.py path/to/exports --out work/redacted
python3 scripts/redact.py --scan work/redacted
python3 scripts/extract.py work/redacted --out work/data --period 2026
python3 scripts/build_report.py work/report.json --stats work/data/stats.json --out work/report
```

Build the example:

```sh
python3 scripts/build_report.py --sample --out examples/sample-report
```

## What is in the repository

- `SKILL.md`: the workflow, for Grok Bot, Claude Code, Codex and other skill loaders
- `.cursor/skills/ai-audit/SKILL.md`: the same workflow as a Cursor skill
- `AGENTS.md` and `CLAUDE.md`: instructions for coding agents
- `scripts/redact.py`: redacts private details and scans for leftovers
- `scripts/extract.py`: turns exports into one message list and counted stats
- `scripts/build_report.py`: checks the report file and builds the HTML page, Markdown report and starter skills
- `templates/report.html`: the offline report page
- `prompts/standalone-prompt.md`: copy-and-paste prompt for web chat
- `docs/`: how to use, report format, checks and privacy
- `examples/`: made-up exports for testing, and the example report

## Licence

MIT. See [LICENSE](LICENSE).

Credit: inspired by Peter Yang's chat review skill.
