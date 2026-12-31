# Privacy

AI Audit is built to keep your chat history on your own computer.

## What the scripts do

- `scripts/redact.py` reads your exports and writes redacted copies to the folder you choose. It replaces emails, phone numbers, card and account numbers, sort codes, IBANs, UK National Insurance numbers, wallet addresses, API keys and tokens, private keys, passwords, seed phrases, UK postcodes and street addresses. Names are replaced only if you list them with `--names`.
- `scripts/extract.py` reads the redacted copies and writes a message list, a chat list and counts.
- `scripts/build_report.py` builds the HTML page, the Markdown report and the starter skills.

The scripts use only the Python standard library. They make no network requests.

## What the report does

The HTML report is one file. It loads no fonts, scripts, images or styles from the internet, so opening it does not contact any server.

## What an AI does

When an AI runs AI Audit, it reads the redacted files, as in any chat, under that product's privacy terms. Use redacted files only.

## What redaction cannot catch

Patterns cannot reliably find every name, nickname, employer, or address written in an unusual way. Skim the redacted files before sharing anything, and check the report before you share it.

## Removing your data

Delete the `work/` folder and any copies of your exports you made.
