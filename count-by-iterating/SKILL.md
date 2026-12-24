---
name: count-by-iterating
version: 1.0.1
description: Apply before stating any count in a message to the user. Use when summarizing how many artifacts, records, files, tasks, matching rows, or items are in a list. Also use when a count drives a decision (how many records need cleanup, how many files to process, how many duplicates to remove).
---

# Count by Iterating

## Rule

Count the items in the list before you state a number. Do not use memory or an estimate.

## Trigger

You are about to state a count to the user, or a count will affect a decision.

## Inputs

- A list in JSON, a text format for structured data. Send it to the script as input, or name a file with `--file`.
- An optional filter, `--where key=value`. The script then counts only the items with that exact value.

## What happens

1. Run the script on the list:

```
cat artifacts.json | python3 ~/.claude/skills/count-by-iterating/scripts/count_items.py
```

To count only some items, add a filter:

```
python3 ~/.claude/skills/count-by-iterating/scripts/count_items.py \
  --file artifacts.json --where owner=mine
```

2. Use the printed number in your reply. Copy it from the output each time you state it.

## Outputs

- One whole number.
- Exit code 0 when the count succeeds.

## Why

A remembered count can be wrong by one. If you report 15 records and there are 16, someone can miss a record.

## Example

A tool returns a list of project files. Do not write "about 21 files." Send the list to `count_items.py`. If the script prints `22`, use `22`.
