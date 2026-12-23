---
name: todays-focus
version: "2.2.0"
description: Build a prioritized, time-blocked daily task list from the user's connected task tools and calendar, such as Linear, tasks.xray.tech and Google Calendar, then write it to ~/Desktop/todays-focus.md. Use whenever the user asks about today's tasks, what to work on, planning the day, daily priorities, quick wins, or deep focus time. Trigger phrases include "what tasks for today," "plan my day," "today's tasks," "today quick wins," "what should I work on today," "deep focus," "today's focus," or any request to create a daily task plan. Also trigger when the user mentions prioritizing tasks, time-blocking, or asks "what's on my plate."
---

# Today's Focus

Gather tasks from the task tools the user has connected. Score them and fit them into the free time on the user's calendar. Write the plan to `~/Desktop/todays-focus.md`. If there is no `~/Desktop` folder, write `todays-focus.md` in the current folder and use that path in every step below.

Find the user's accounts, time zone, working hours and tasks each time the skill runs. Do not assume a person, company, email address or project. No single source is required.

## Three modes

The user's words select the mode. Use **full plan** when no other mode matches.

| Mode | Trigger phrases | Behavior |
|---|---|---|
| **Full plan** | "plan my day," "what tasks for today," "today's tasks," "today's focus" | All categories, full scoring, time-blocked output |
| **Quick wins** | "today quick wins," "what can I knock out," "short tasks" | Keep tasks of 30 minutes or less |
| **Deep focus** | "deep focus," "what needs deep work," "focus time" | Keep tasks of 60 minutes or more |

## Workflow

### Step 1: Gather tasks

**1a. Find the sources.**

Check which of these are available in the session:

- Tasks the user pasted or named in the chat. Use these first.
- Any connected task tool that can list the user's open tasks, such as Linear, Asana, Jira, ClickUp, monday.com or Todoist.
- tasks.xray.tech, if the file `~/.config/xray/tasks-api-key` exists.
- Any connected calendar, such as Google Calendar or Outlook.

Use every task source that is available. Skip the others and list them in Step 7 only if the user asked for them or if they returned an error. If there is no task source at all, ask the user to paste their tasks.

**1b. Pull the open tasks assigned to the user.**

Get every page of results. Remove tasks that are done, completed or canceled. Remove duplicates by task ID within each source. Keep the title, description, status, priority, project, due date, estimate and link.

Save each source as its own JSON file in `/tmp/todays-focus`. Empty the folder first with `mkdir -p /tmp/todays-focus && rm -f /tmp/todays-focus/*.json`.

For tasks.xray.tech, save the response directly:

```bash
curl -s -w "%{http_code}\n" https://tasks.xray.tech/api/tasks/mine -H "X-Api-Key: $(cat ~/.config/xray/tasks-api-key)" -o /tmp/todays-focus/tasks.xray.tech.json
```

For Linear:

1. Call the connector's `GetCurrentUser` tool to get the user's ID.
2. Call its `ListIssues` tool with `view` set to `{"type": "User", "userId": "<the user's ID>", "facet": "assigned"}`.
3. If the response says that more issues exist, request the next page with `skip`.

For any other source, use its connector's tool for listing the current user's open tasks.

For Linear, other connectors and pasted tasks, write a file named after the source, such as `Linear.json`. If a source returns no tasks, do not write a file. Use this shape, and use `null` for anything the source does not give:

```json
[{"title": "", "status": "", "priority": null, "due": "YYYY-MM-DD", "project": "", "effort_min": null, "url": "", "description": "", "blocked": false}]
```

- Copy `url` in full.
- Keep the source's own priority value, such as `"P1"`, `"High"` or `2`. A lower number must mean more urgent.
- Set `blocked` to `true` if the source or the user says the task is blocked.

**1c. Pull today's calendar events.**

Request the events on the primary calendar from now until the end of today, in the calendar's own time zone. Google Calendar connectors have a tool whose name ends in `list_events`. Set `startTime` and `endTime` as local times, such as `2026-04-30T10:00:00`.

If more than one calendar account is connected:

1. Use the account the user names.
2. Otherwise, compare each account's address with the user's address in the task tools. Use the account that matches.
3. If no single account matches, ask the user which one to use.

Read each address from the connector's label. If there is no label, call the connector's `list_calendars` tool. Do not read events from the other accounts. Write the account you used in the file.

**1d. Find free time.**

Find the gaps of 15 minutes or more between now and the end of the user's working day. Use the end time the user gives. Otherwise use the working hours the calendar returns. If neither exists, use 6:00 PM and say so in the reply. If it is already later than that, ask the user how much time they have.

If you add a break, such as lunch, subtract it from the free time. Free hours are the total length of the gaps minus the breaks. Use this one number everywhere in the file and in the reply.

**If the calendar is not connected or returns an error:**

- Do not stop, and do not guess at meetings.
- Treat the time from now until the end of the working day as one free block.
- Write "Calendar not checked" in the file and in the reply.

### Step 2: Rank the tasks

Run the script in this skill's folder. Do not score tasks yourself.

```bash
python3 <this skill's folder>/scripts/rank_tasks.py rank /tmp/todays-focus --mode full --longest-slot <minutes>
```

- `--mode`: `full`, `quick` or `deep`.
- `--longest-slot`: the longest free slot from Step 1d, in minutes.
- `--unfinished <link>`: a task left over from an earlier plan. Repeat it for each task.

The script removes finished and duplicate tasks, puts blocked tasks in their own list and sorts the rest by score. If two scores are equal, the higher priority comes first, then the earlier due date.

### Step 3: Know what the scores mean

| Factor | Weight | Points |
|---|---|---|
| Urgency | 35% | Due today or overdue by 30 days or less=100, tomorrow=70, within 7 days=40, overdue by more than 30 days=40, later or no date=10 |
| Impact | 25% | 50, unless the task data has an `impact` number from 0 to 100 |
| Effort fit | 25% | Fits the longest free slot=100, does not fit=30 |
| Priority | 15% | Priority 0=100, 1=80, 2=60, 3=40, 4 or missing=20 |

An unfinished task from an earlier plan gets 20 more points.

If a task has no estimate, the script uses its title: a short action such as "reply" or "send" is 15 minutes, a large one such as "build" or "design" is 120, and anything else is 60. It marks these with `effort_inferred`. Write "estimated" beside them in the plan.

### Step 4: Use the categories

Use the `category` the script returns for each task, with its icon. Do not change it.

| Category | Criteria | Icon |
|---|---|---|
| **Deadline-driven** | Due within 2 days, or overdue by 30 days or less | 🔴 |
| **Quick win** | 30 minutes or less | ⚡ |
| **Deep work** | 60 minutes or more | 🧠 |
| **Long-term** | Everything else | 🌱 |

### Step 5: Select top N and time-block

Default to 3 tasks. If the user asks for a number from 2 to 5, use that number.

Take tasks from the top of the `ranked` list, in order. Skip a task only in these cases:

- It is about an event whose date has passed. List it under "Not scheduled today" with the note "check whether this is still needed."
- The user asked to leave it out.

Do not schedule a blocked task unless the user asks for it. List the top blocked tasks under "Not scheduled today" with the word "Blocked."

For each selected task, assign it to a specific free slot from Step 1d:

- Deep work takes the longest uninterrupted slot.
- Quick wins fit into gaps between meetings.
- If a task does not fit any remaining slot, add this note: "⚠️ may need to defer or move a meeting."

**Calendar math:**

- Use the free hours from Step 1d, with breaks already subtracted.
- Sum effort estimates of selected tasks.
- If tasks exceed free time, reduce the count and say so: "You have X hours free today. I selected Y tasks totaling Z hours."
- If less than 2 hours are free, suggest fewer tasks and say why.

### Step 6: Write the file

Write to `~/Desktop/todays-focus.md`. Overwrite if it exists.

- **Links:** Copy each task's `url` from the script's output in full, in every section. If a task has no link, write "no link."
- **Due dates:** Copy the date from the task. If there is no date, write "none."
- **Done looks like:** Use only the task's title and description. Do not add people to notify, numbers or requirements that the task does not state. If the description does not say what finished means, restate the title as a finished result and add "(from the title)."

```markdown
# Today's Focus: [Day of week, Month Day, Year]

Mode: [full plan | quick wins | deep focus]
Task count: [N]
Total hours: [Z]
Free hours today: [X]

## Overview

[1 or 2 sentences on anything the lines above do not show, such as unfinished tasks from an earlier day.]

## Tasks

### 1. 🔴 [Title] ([effort estimate])

- Time block: [start] to [end]
- Project: [name]
- Due: [date or none]
- Source: [source], [url]
- Done looks like: [1 sentence].

### 2. ⚡ [Title] ([effort estimate])

- Time block: [start] to [end]
- Project: [name]
- Due: [date or none]
- Source: [source], [url]
- Done looks like: [1 sentence].

### 3. 🧠 [Title] ([effort estimate])

- Time block: [start] to [end]
- Project: [name]
- Due: [date or none]
- Source: [source], [url]
- Done looks like: [1 sentence].

## Not scheduled today

[The next highest-scoring tasks. 2 to 4 bullets, one line each.]

## Today's calendar

Calendar: [account address]

[One line per event: title, start to end, duration. If the calendar was not available, write "Calendar not checked."]
```

**Check the file before you reply:**

```bash
python3 <this skill's folder>/scripts/rank_tasks.py check /tmp/todays-focus ~/Desktop/todays-focus.md
```

The command prints each link that does not match a task exactly. Correct each one and run it again until it prints "0 wrong." Then compare the due dates, the free hours and each "Done looks like" line with the script's output.

### Step 7: Respond in chat

Reply with:

1. A one-line summary: "Today's Focus is at `~/Desktop/todays-focus.md`. It has [N] tasks and [Z] hours of work for [X] free hours."
2. Any task that did not fit into free time.
3. Any unfinished tasks from an earlier day.
4. The sources you used, and a note for each source that returned an error. Say so if no calendar was checked.

Keep the reply short.

## Guidelines

**Tool calls:**

- Request only the fields listed in Step 1b when the tool lets you choose fields.
- Use fewer than 12 tool calls in total.

**When there are few tasks:**

- If no source returns a task, do not invent one. Say: "No open tasks found in [the sources you checked]. Here is what I built from your calendar and the context you shared."
- If the user pastes notes in the chat, use those notes first.

**Unfinished tasks from an earlier day (optional):**

- If `~/Desktop/todays-focus.md` already exists from a previous day, read it before overwriting.
- Find the items that are not marked done.
- Pass each unfinished task's link to the script with `--unfinished`.
- If the file does not exist, skip this step.

## Not included yet

- Gmail scan for actionable emails.
- Slack scan for recent DMs and mentions.
- Task-completion tracking that updates the file in place.
- Weekly review mode.
