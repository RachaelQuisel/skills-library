# Today's Focus

Use this skill to plan your day. It gathers your tasks, ranks them and gives each selected task a time on your calendar.

- **Trigger:** You ask for today's tasks, a daily plan, quick wins or deep focus time.
- **Inputs:** Open tasks from the task tools you have connected, events from your calendar and any tasks you paste in the chat.
- **What happens:** A script removes finished tasks and scores the tasks that are not blocked. It lists important blocked tasks separately. The assistant then fits the highest-scoring tasks into your free time.
- **Outputs:** A plan in `~/Desktop/todays-focus.md` and a short summary in the chat.

## Before you start

You do not need every tool below. The skill checks what you have each time it runs.

- **Tasks:** Connect a task tool, such as Linear or Asana. You can also paste a list of tasks in the chat.
- **Calendar:** Connect a calendar, such as Google Calendar. Without one, the skill still makes a plan. It treats the rest of your working day as free and says that it did not check your calendar.
- **More than one calendar account:** The skill uses the account you name. Otherwise it uses the account that matches your address in your task tool, or asks you.
- **XRAY team members:** Save a tasks.xray.tech API key in `~/.config/xray/tasks-api-key`. The key lets the skill read your tasks.

## Choose a mode

- **Full plan:** Say "plan my day." The plan can include any kind of task.
- **Quick wins:** Say "today quick wins." The plan leaves out tasks longer than 30 minutes.
- **Deep focus:** Say "deep focus." The plan leaves out tasks shorter than 60 minutes.

[SKILL.md](SKILL.md) has the full steps and the scoring. The script is [scripts/rank_tasks.py](scripts/rank_tasks.py). It needs Python 3 and no other packages.
