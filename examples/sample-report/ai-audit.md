# AI Audit

Period: 2026

Sources: chatgpt, claude, notes

Example report with made-up chats.

Most of the year went on writing, research and learning to trade. The same five jobs came back every month.

## The numbers

- 412 messages you typed
- 138 chats
- 121 active days
- 9 longest streak in days

Messages you typed, by month:

- 2026-01: 22
- 2026-02: 31
- 2026-03: 28
- 2026-04: 35
- 2026-05: 30
- 2026-06: 41
- 2026-07: 26
- 2026-08: 33
- 2026-09: 47
- 2026-10: 39
- 2026-11: 44
- 2026-12: 36

Example numbers. Your report uses counts from your own exports.

## What you came to AI for

- Writing and editing posts: 31% (Rewrites, hooks and thread outlines.)
- Research on coins and markets: 24% (Reading docs, comparing protocols, checking claims.)
- Learning trading basics: 19% (Risk, candles, support and resistance.)
- Building small bots: 15% (Prompts and skills for repeat jobs.)
- Admin and email: 11% (Replies, invoices, scheduling.)

## Audit 1: Automate List

### Rewrite a rough post in my voice (23 times)

- Evidence: 23 messages across 17 chats asking for a rewrite, a tighter hook or a shorter version.
- The one job: Take one rough post and return one rewrite in the saved voice, plus one alternative hook.
- Inputs: The rough post, pasted in.
- Output: The rewrite, the alternative hook, and one line on what changed.
- Must never: Post, schedule or invent numbers.
- Asks you before: Nothing. It only returns text.

Starter skill:

~~~~markdown
---
name: rewrite-post
description: Rewrite one rough post in my saved voice. Use when I paste a draft and ask for a rewrite.
---
# Rewrite post

1. Read the draft. Keep my capitalisation.
2. Return one rewrite in my voice and one alternative first line.
3. Add one line saying what changed.
4. Keep every number from the draft. If a number looks wrong, flag it.
5. Never post or schedule anything.
~~~~

### Summarise a project doc before research (14 times)

- Evidence: 14 chats starting with a pasted whitepaper or docs page.
- The one job: Turn one project doc into a one-page brief with the claims that need checking.
- Inputs: One doc or link text.
- Output: What it does, who uses it, how it makes money, and a list of claims to verify with the source line for each.
- Must never: Say whether to buy or sell anything.
- Asks you before: Nothing. It only writes the brief.

Starter skill:

~~~~markdown
---
name: project-brief
description: Turn one project doc into a one-page research brief. Use when I paste a whitepaper or docs page.
---
# Project brief

1. Read the doc.
2. Write: what it does, who uses it, how it makes money.
3. List each claim worth checking, with the line from the doc it came from.
4. Mark anything the doc does not say as not stated.
5. Do not give a buy or sell view.
~~~~

### Turn meeting notes into a to-do list (9 times)

- Evidence: 9 chats with pasted notes ending in 'what do I need to do'.
- The one job: Turn one set of notes into a to-do list with owners and dates.
- Inputs: Pasted notes.
- Output: Tasks, owner, due date if stated, and open questions.
- Must never: Send the list to anyone.
- Asks you before: Before sharing the list anywhere.

Starter skill:

~~~~markdown
---
name: notes-to-tasks
description: Turn pasted notes into a to-do list. Use when I paste notes and ask what needs doing.
---
# Notes to tasks

1. Read the notes.
2. List each task with its owner and due date, only if the notes say them.
3. List open questions separately.
4. Never send the list anywhere.
~~~~

## Audit 2: Skill Gap Audit

### Position sizing and risk (11 questions)

- Evidence: 11 questions like 'how much should I risk' and 'explain R multiples'.
- The gap: You asked for the same explanation in March, June and October, so it has not stuck yet.
1. Week 1: learn the formula on paper. Work out 10 examples by hand before asking AI.
2. Week 2: do 10 more examples, then ask a tutor bot to mark them and explain each miss.
3. Week 3: take 5 past trades or chart examples and write the stop and size before looking at the outcome.
4. Week 4: explain position sizing in your own words in under 200 words, and have the tutor find the gaps.
- Day 30 check: You can size a practice trade from a stop level without asking AI for the formula.

### Reading support and resistance (7 questions)

- Evidence: 7 questions asking where the levels are on a pasted chart.
- The gap: You asked AI to mark levels instead of marking them yourself first.
1. Week 1: mark levels on 5 charts before asking AI, then compare.
2. Week 2: write why each level matters in one line.
3. Week 3: review 5 old charts and see which levels held.
4. Week 4: mark levels on 3 new charts and have a tutor mark your reasoning.
- Day 30 check: Your levels match the tutor's on most of 3 new charts, and you can say why.

## Audit 3: Kill-or-Finish Ledger

| Project | Last seen | Verdict | Why | Next step or lesson |
| --- | --- | --- | --- | --- |
| Weekly research newsletter draft system | 2026-11-18 | Finish this month | Came up in 12 chats and was still being worked on in November. | Ship one issue using the saved brief skill. |
| Portfolio tracker spreadsheet | 2026-04-02 | Kill permanently | Started in March, last mentioned in April, replaced by an app in June. | Write one line on why it stopped, then delete the drafts. |
| Short video series | 2026-09-09 | Finish this month | Three scripts drafted, none recorded. | Record the first script this week. |

## Time and Money Leak Check

Repeated workflows:

- Reformatting research notes into a post (16 times): Save the format as a skill so the notes go in and the post comes out.
- Asking for the same email reply structure (9 times): Keep one reply template and paste it with the email.

Tools and subscriptions mentioned:

- Two AI subscriptions (6 mentions), overlaps with each other: Check which one you used in the last 30 days.
- Note-taking app and docs (4 mentions), overlaps with each other: Pick one place for notes.

Mentions come from your chats. Check your statements before cancelling anything.

## Your 90-day plan

Goal: Spend less time on repeat work and learn risk properly.

### Days 1 to 30: Automate the top repeat job

- Save the rewrite skill and use it for every draft.
- Run it by hand 5 times and fix the skill after each miss.

Done when: The rewrite skill gives a usable draft first time.

### Days 31 to 60: Close the risk gap

- Follow the 30-day risk drill plan.
- Finish the newsletter draft system.

Done when: You pass the day 30 check and one issue is out.

### Days 61 to 90: Cut the leaks

- Check the overlapping subscriptions and cancel one.
- Review the ledger and kill anything still quiet.

Done when: One subscription gone and the ledger has no undecided projects.

## Notes on this report

- All chats in this example are made up.
- Counts in a real report come from scripts/extract.py.

Built locally from redacted exports. Check every line before you share it.
