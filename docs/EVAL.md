# Checks before showing the report

Answer each check with pass or fail. Fix any failure in the report file, then rebuild.

## Privacy

1. Did `scripts/redact.py` run before any export was read?
2. Did `scripts/redact.py --scan` pass on the redacted files?
3. Are names, employers, addresses and other people's private details absent from the report?
4. Did the build finish without a private-detail error?

## Evidence

1. Does every number come from `stats.json` or a script count?
2. Does every audit item cite evidence: a count, the chats, or the months?
3. Are repeated tasks counted across differently worded requests, not only exact repeats?
4. Is every project on the ledger confirmed as stopped, shipped or moved, rather than guessed?
5. Are prices left out unless the chats state them?
6. Are undated messages, missing months or late-starting logs mentioned in the notes?

## Usefulness

1. Does each Automate List item have one job, inputs, output, what it must never do, and a starter skill?
2. Does every starter skill that sends, posts, pays or deletes ask the user first?
3. Does each Skill Gap topic have 4 weeks of drills where the user answers before AI marks it, and a day 30 check?
4. Does every ledger item have exactly one verdict, Finish this month or Kill permanently, with a reason?
5. Does the 90-day plan have 3 blocks, each with steps and a "done when" line?
6. Could the user start the first step this week without asking what it means?

## Writing

1. Is it plain British English?
2. Are there no em dashes, en dashes or arrows?
3. Would any line fit a random stranger? If so, rewrite it or cut it.
4. Are there no buy, sell or price views on trading or investing?
