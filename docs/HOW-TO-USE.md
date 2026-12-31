# How to use AI Audit

AI Audit works with a coding agent that can read files and run Python, or with a web chat and the copy-and-paste prompt.

## Get your chat history

| Source | What to use | Notes |
| --- | --- | --- |
| ChatGPT | The data export zip, or the `conversations.json` inside it | Request the export from ChatGPT's data controls. The email can take a while to arrive. |
| Claude | The data export zip, or the `conversations.json` inside it | Request the export from Claude's privacy settings. |
| Claude Code | `~/.claude/projects/` | Claude Code deletes old chats after a set period, 30 days by default, so older months may be missing. |
| Codex | `~/.codex/sessions/` | Local logs from Codex. |
| Cursor | Chats saved or exported as JSON or Markdown, or copied into a text file | Label speakers with `You:` and `Assistant:` if you paste them. |
| Grok and Grok Bot | Chats saved or copied into a text or Markdown file | Label speakers with `You:` and `Grok:`. |
| Gemini | Chats copied into a text file, or a Google Takeout export converted to text | Label speakers with `You:` and `Gemini:`. |
| Notes | Any plain text or Markdown file | Each paragraph is treated as something you wrote. |

Put everything in one folder, for example `work/raw/`. Zip files can stay zipped.

For pasted text, put the speaker at the start of a line:

```text
You: explain position sizing
Grok: Position sizing is...
```

## Grok Bot

1. Put this repository, or the `SKILL.md` and `scripts/` folder, where your bot can read them.
2. Say: `Run AI Audit on my exports in work/raw for 2026.`
3. Check the redaction totals, then let it build the report.

## Claude Code

1. Open this repository in Claude Code. It reads [CLAUDE.md](../CLAUDE.md).
2. Say: `Run AI Audit on my exports in work/raw for 2026.`

To use it from any folder, copy `SKILL.md` into `~/.claude/skills/ai-audit/` together with `scripts/`, `templates/` and `docs/`.

## Cursor

1. Open this repository in Cursor. It reads [AGENTS.md](../AGENTS.md) and the skill in `.cursor/skills/ai-audit/`.
2. Say: `Run AI Audit on my exports in work/raw for 2026.`

## Codex

1. Open this repository in Codex. It reads [AGENTS.md](../AGENTS.md).
2. Say: `Run AI Audit on my exports in work/raw for 2026.`

## ChatGPT, Claude, Grok, Gemini and other web chats

1. Redact first. If you can run Python, run `python3 scripts/redact.py` and attach the redacted files. If you cannot, remove emails, phone numbers, account and card numbers, addresses and keys yourself before uploading.
2. Paste the prompt from [prompts/standalone-prompt.md](../prompts/standalone-prompt.md).
3. Attach the redacted export or paste your notes.
4. Ask for the Markdown report, and save it yourself.

A web chat processes what you upload under that product's own terms.

## Without an AI

The scripts still redact and count on their own:

```sh
python3 scripts/redact.py work/raw --out work/redacted
python3 scripts/extract.py work/redacted --out work/data --period 2026
```

`work/data/stats.json` shows your counts, repeated requests, explanation requests and project candidates. The audits need an AI or your own judgement.
