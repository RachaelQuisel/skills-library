---
name: what-now
version: 1.0.1
description: Recommends the single next skill to run based on what Rachael is currently working on. Use when she types "/what-now", "/whatnow", "what now", "what skill should I use", "which skill", "what's next", "what should I do next", or when she seems stuck mid-task without naming the next step. Invoke this whenever Rachael asks for skill guidance without naming one, even if she does not say the exact trigger phrase. Returns one skill name and the exact command to run it; says "no skill fits" when nothing matches.
---

# What Now

Rachael has more than 160 skills and does not remember all of them. Recommend the one skill she should run next, based on her current work.

## What happens

### 1. Read her current work

Read these four sources in order. Give the conversation the most weight.

1. **The conversation.** Read her last 10 to 15 messages. Give the most recent ones the most weight. Identify what she wants to do and what she has tried. Identify whether she is deciding, building, debugging or reviewing.
2. **The working directory.** Look for a plan file, `running-updates-and-questions.md` and recent file edits. Check whether she is inside a `~/Claude-Work/CLIENTS/<client>/` folder.
3. **Recent transcripts.** List files in `~/Claude-Work/CLIENTS/<client>/Transcripts/` from the last 24 hours. A new transcript usually means that a debrief or a build comes next.
4. **The XRAY task inbox.** Read her in-progress tasks from `tasks.xray.tech` through its API, which lets one program request data from another. The credentials are in `~/.config/xray/`. The task she changed most recently usually shows her current work.

Use all four sources. If none of them shows recent work, no skill fits. Say so and give one sentence of advice.

### 2. Pick the skill

- Use the skills list at the top of the session. It shows which skills are available now. The `~/.claude/skills/` folder can hold old or unreleased skills.
- Do not recommend `/what-now`.
- Copy the exact name from the list. Include any prefix, such as `client-docs:` or `superpowers:`.
- Prefer the skill whose description most specifically matches her work.
- If she has not defined the problem yet, prefer a process skill that she has not used. Examples are brainstorming, systematic-debugging and create-plan.
- Recommend one skill. A list would make her choose again.
- If two skills fit equally well, pick the more specific one. Name the other in one last line.
- If no description matches her work, say "no skill fits, here is what I'd do without one." Then give one sentence of advice.

### 3. Give the answer

Use this format, with no introduction:

```
Next: /<skill-name>

Why: <one sentence that connects her work to what the skill does. Name the file, client or decision you saw.>

Run: /<skill-name> <arguments from the conversation, or blank if none>
```

If a second skill is close, add one line: `Also consider /<other>.`

## Example

She pastes a 2,000-line transcript from a client call and says "okay now what."

```
Next: /write-soap-report

Why: You just pasted today's client call transcript, and this skill turns it into a report of what was decided and what is owed.

Run: /write-soap-report Example Client 2026-12-01

Also consider /client-doc-decisions if the call settled a decision that belongs in the client's documents.
```

## Limits

- Use plain English. Do not use metaphors, analogies or em dashes. Avoid absolute words such as "always," "never," "every" and "all."
- Do not recommend `/ultracode`, `/ship` or any workflow that uses several agents. You may name one as an option.
- If a skill charges credits, such as video generation or long voice recordings, state the cost.
- If she asks right after a correction or a visible mistake, prefer `/mistakes`.
- Do not explain how you chose.
- Do not run the recommended skill. She starts it.

## Done means

1. The answer names one skill with its exact command.
2. The reason names something specific from the conversation, folder, transcript or task inbox.
3. The command is ready to paste.
4. If nothing fits, the answer says "no skill fits" and gives one sentence of advice.
