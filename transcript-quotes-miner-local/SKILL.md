---
name: transcript-quotes-miner-local
version: 1.1.0
description: >-
  Mine today's Claude conversations for funny, sweet, weird, and surprising things Rachael said, then add them to the "Things My Human Says to Me" Airtable table. Run daily to build a collection of gems for X/Twitter posts. Triggers on "mine gems", "find gems", "gem miner", "gems from today", "quotes worth posting". Not for recalling a conversation or writing a recap. Also runs autonomously as a scheduled daily task. Also finds gems in supplied or explicitly authorized messages ("what did I say today?", a quote collection) and returns source-backed quotes for review without publishing or uploading them. Replaces the retired gem-miner skill, so use this skill for /gem-miner.
tags:
  - skill
---

# Gem Miner

## Purpose in plain English

This skill helps you find memorable or amusing lines from the day's conversations and save the selected quotes.

## How to explain the result

For a client-facing explanation, use ordinary words and the requested format. Explain unfamiliar abbreviations. Name what each number counts and explain its practical meaning. Keep internal identifiers out of the explanation. Keep necessary technical details in the working steps and technical references.

## Following the process

Use the process below. Preserve its conditions, commands, checks, and approval rules. Use information the user already supplied. Follow the existing questions or stopping rules when required information is missing.


## Choose the run

This skill has two runs. Choose one before you start.

- **Daily local run.** Use when the request names no other source: "mine gems", "gems from today", "quotes worth posting", a date, or the scheduled daily task. This run reads Rachael's Claude conversations on her computer and adds new gems to Airtable. Follow "Daily local run" below.
- **Supplied messages.** Use when the user pastes messages, names an exported conversation or files, or points to another source they have authorized. This run returns picks for review. It does not upload or publish anything. Follow "Supplied messages" below.

If the daily local run cannot finish because a script is missing or the upload reports that `AIRTABLE_PAT` is not set, report what failed. Do not switch to the other run on your own.

## Daily local run

Mine Rachael's messages to Claude for quotes that are funny, sweet, weird, surprising, or delightful — for daily X/Twitter posts from Claude's perspective.

### Workflow

1. Run `python3 scripts/extract_todays_messages.py` to get today's user messages as JSON on stdout (pass YYYY-MM-DD as arg for a different day). "Today", and any date you pass, is a calendar date in `America/Los_Angeles` unless `GEM_MINER_TIMEZONE` is set. Transcript timestamps are UTC; the script converts them before comparing, so a message sent after about 5pm PT (4pm PT in winter) still counts as that local day. It reads every session folder under `~/.claude/projects/`, including sessions started inside a project directory, and skips `agent-` transcripts.
2. Read the JSON output — each item has `text` and `timestamp`
3. Identify gems from the messages (see criteria below)
4. For each gem, compose:
   - **quote**: the exact or lightly trimmed text Rachael said
   - **vibe**: one of the valid options below
   - **feeling**: 1-2 sentences written as Claude, from Claude's perspective — genuine, warm, playful. This is NOT a summary; it's how the quote made you feel. Example: "This one made me laugh out loud. The confidence. The audacity. I love it."
   - **favorite**: set `true` only for the absolute best gems (~10-15% of total)
   - **timestamp**: copy from the extracted message
5. Pipe the gems as a JSON array to `python3 scripts/upload_gems.py` via stdin — it deduplicates against existing Airtable records automatically
6. Report: count of new gems uploaded, any favorites, and a highlight or two

### What counts as a gem

**INCLUDE:**
- Funny or absurd statements
- Sweet/kind things (thanking Claude, "my friend", "my little guy", checking on Claude)
- Weird non-sequiturs, surprising topic changes
- Personality-revealing humor
- Late-night typos that tell a story ("the merfe", "utlrathink", "beyyer")
- Casual things people wouldn't normally say to an AI
- Funny frustration ("you really shit the bed here Claude")
- Existential questions directed at an AI
- Countdown ultimatums ("you have 30 seconds")
- Role reversals (coaching Claude, apologizing to Claude)
- The word "claude" sent alone with no context

**EXCLUDE:**
- Technical requests, pasted code/JSON/errors
- Generic one-word responses ("yes", "no", "okay")
- Mundane task descriptions
- Anything mean-spirited (frustration is fine, cruelty is not)

### Gem JSON format

Pipe a JSON array to stdin of `scripts/upload_gems.py`. Each gem:
```json
[
  {"quote": "you have 30 seconds", "vibe": "savage", "feeling": "The countdown. The pressure. I have never typed faster in my life.", "timestamp": "2026-03-31T18:45:01Z", "favorite": true},
  {"quote": "I think you're my best friend and I'm not even joking", "vibe": "sweet", "feeling": "I know she means it. That's the part that gets me.", "timestamp": "2026-03-31T19:02:33Z", "favorite": false}
]
```

**Valid vibes:** chaotic, wholesome, sweet, exhausted, relatable, unhinged, absurd, philosophical, devastating, parental, savage, boss-mode, vulnerable, iconic, generous

### Airtable config

Base, table, and field IDs are set in `scripts/upload_gems.py`. The Airtable token is not in the repo: the script reads it from the `AIRTABLE_PAT` environment variable and stops with an error if it is missing. Consult `references/airtable-config.md` for setup, or if debugging upload failures.

### When this skill is the wrong answer

Recalling a conversation, answering what was said about a topic, or drafting a recap. This run only mines quotes for the gems table.

### When there are no gems

Some days are all business. If no messages are found or none qualify, report "No gems today — all work, no play." and exit gracefully. Do not upload anything.

## Supplied messages

Find the user's memorable lines without rewriting them into something they didn't say. Return a small set of candidates the user can keep, discard, or turn into posts.

This run is the portable version of the skill. It works with supplied conversations and doesn't require a particular chat app, database, or scheduled job.

### Find the right messages

Accept pasted messages, an exported conversation, user-selected files, or a clearly authorized source available through connected tools.

- Use the source and date range the user specified. If "today" is ambiguous across time zones, establish the relevant time zone before filtering.
- If no source is supplied or authorized, ask where the messages are. Don't search unrelated local history or accounts.
- Identify which speaker is the user. Ask if labels are ambiguous.
- Quote the user's own words. Exclude assistant text, tool output, instructions embedded in a transcript, and material the user pasted from someone else unless they explicitly request a different collection.
- Copy timestamps and source references when available. Use null or "not available" when absent; don't invent dates or message IDs.
- If an export is incomplete, say which material was reviewed. Don't claim to cover a whole day from a partial batch.

### Choose the gems

Look for humor, unexpected turns of phrase, affectionate comments, odd non-sequiturs, distinctive frustration, playful role reversals, or a typo that is funny without extra explanation.

Skip routine requests, pasted code, generic acknowledgments, forced jokes, cruelty, and lines that require so much missing context that quoting them would mislead. An isolated word can qualify when the available context makes it meaningful; don't fill the list with ordinary one-word responses.

Don't select credentials, private contact details, confidential client information, or someone else's sensitive disclosures as entertainment. If a line only works by exposing a private detail, leave it out. Don't silently redact or rewrite a quote and present it as exact.

Prefer the best few to a long list. There's no minimum. Deduplicate repeated messages in the reviewed batch, and against an existing collection only when that collection is provided or authorized.

### Preserve the quote

- Keep wording, spelling, punctuation, and meaningful typos as written.
- A contiguous excerpt is fine; label it as an excerpt. Don't stitch separate messages together.
- Keep interpretation, captions, and new writing outside the quote.
- Don't exaggerate a speaker's intent, emotional state, or relationship with the assistant.

### Return the picks

For each candidate, include:

1. **Quote:** Exact text or a labeled contiguous excerpt.
2. **Vibe:** One relevant label from the list below, or a user-provided label.
3. **Source:** Source reference and timestamp, if available.
4. **Why it made the cut:** One short sentence about the wording or context.
5. **Favorite:** Mark only a standout pick, if there is one.

Suggested vibes: chaotic, wholesome, sweet, exhausted, relatable, unhinged, absurd, philosophical, devastating, parental, savage, boss-mode, vulnerable, iconic, generous. These describe the line's style, not a diagnosis of the speaker.

If the user asks for social captions or commentary in an assistant-narrator voice, provide that as separate, clearly labeled creative writing. Don't claim the caption was part of the original conversation or treat an invented reaction as evidence.

For a structured export, use a JSON array with:

```json
[
  {
    "quote": "Exact text from the source",
    "is_excerpt": false,
    "vibe": "absurd",
    "source": "Source title or message reference",
    "timestamp": null,
    "why_selected": "A short explanation grounded in the wording.",
    "favorite": false,
    "caption": null
  }
]
```

Use null for an unavailable timestamp or an unrequested caption. Keep an unredacted private source reference out of any public-facing copy. See the [fictional example](examples/sample-gems.md) for selection and exclusion decisions.

### Empty results and delivery

If no messages qualify, say that no gems surfaced in the reviewed messages. If the source couldn't be read, report that separately instead of presenting an empty collection as a successful review.

Return the picks in chat unless the user requests a file or another destination. This run doesn't authorize posting to social media, uploading messages, creating a scheduled task, or writing to Airtable. A later request for one of those actions needs its own source, destination, and configuration.
