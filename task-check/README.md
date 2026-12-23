# Task Check

Use this skill to see your active work in the XRAY Task Inbox. It lists tasks assigned to you and tasks you sent to other people.

- **Trigger:** You ask for "my tasks," "task check," "overdue" or "blocked tasks."
- **Inputs:** Your tasks from tasks.xray.tech.
- **What happens:** The assistant removes finished, cancelled and repeated tasks. It sorts the rest by priority and then by due date. It marks tasks that are blocked, overdue or due within 7 days.
- **Outputs:** A table in the chat and the same table in `~/Desktop/tasks.md`.

## Before you start

Create an API key at tasks.xray.tech > Settings > API Keys. The key lets the skill read your tasks. Save it in `~/.config/xray/tasks-api-key`.

[SKILL.md](SKILL.md) has the full steps.
