#!/usr/bin/env python3
"""Rank open tasks for a daily plan, and check the links in the finished plan.

rank_tasks.py rank DATA_DIR [--mode full|quick|deep] [--longest-slot MINUTES]
rank_tasks.py check DATA_DIR PLAN_FILE

DATA_DIR holds one JSON file per task source. Each file is a list of tasks, or an
object with a "tasks" list. Only the Python standard library is used.
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

FINISHED = {"done", "completed", "complete", "closed", "canceled", "cancelled", "archived", "duplicate"}
WORDS = {"urgent": 1, "highest": 1, "critical": 1, "high": 2, "medium": 3, "normal": 3, "low": 4, "lowest": 4}
PRIORITY_POINTS = {0: 100, 1: 80, 2: 60, 3: 40}
SHORT = r"(reply|respond|send|email|call|confirm|fix typo|ask|pay|book|watch for|check)\b"
LARGE = r"\b(build|design|migrate|implement|develop|overhaul)\b"


def text(value):
    if isinstance(value, dict):
        value = next((value[k] for k in ("name", "value", "title") if value.get(k) is not None), "")
    return "" if value is None else str(value)


def first(task, *keys):
    return next((task[k] for k in keys if task.get(k) not in (None, "")), None)


def parse_date(value):
    try:
        return date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def priority(value):
    label = text(value).strip().lower()
    match = re.match(r"p?(\d+)", label)
    if match:
        number = int(match.group(1))
        return 99 if number == 0 and not label.startswith("p") else number
    return next((n for word, n in WORDS.items() if label.startswith(word)), 99)


def urgency(due, today):
    if due is None:
        return 10
    days = (due - today).days
    if days < -30:
        return 40
    if days <= 0:
        return 100
    return 70 if days == 1 else 40 if days <= 7 else 10


def effort(task):
    minutes, hours = first(task, "effort_min"), first(task, "hoursEstimated")
    if minutes or hours:
        return int(float(minutes) if minutes else float(hours) * 60), False
    title = text(task.get("title")).lower()
    return (15 if re.match(SHORT, title) else 120 if re.search(LARGE, title) else 60), True


def category(due, today, minutes):
    if due and -30 <= (due - today).days <= 2:
        return "deadline-driven"
    return "quick win" if minutes <= 30 else "deep work" if minutes >= 60 else "long-term"


def rank(tasks, today, longest_slot, mode="full", unfinished=()):
    ranked, blocked, seen = [], [], set()
    for task in tasks:
        status = text(task.get("status")).lower()
        url = first(task, "linkToTaskInterface", "url")
        key = url or task.get("id") or text(task.get("title"))
        if status in FINISHED or task.get("isArchived") or key in seen:
            continue
        seen.add(key)
        due, level = parse_date(first(task, "dueDate", "due")), priority(task.get("priority"))
        minutes, inferred = effort(task)
        points = {
            "urgency": urgency(due, today),
            "impact": int(task.get("impact") or 50),
            "effort_fit": 100 if minutes <= longest_slot else 30,
            "priority": PRIORITY_POINTS.get(level, 20),
        }
        score = points["urgency"] * 0.35 + points["impact"] * 0.25 + points["effort_fit"] * 0.25 + points["priority"] * 0.15
        row = {
            "title": text(task.get("title")),
            "url": url,
            "source": task.get("source"),
            "project": text(first(task, "projectName", "project")) or None,
            "status": text(task.get("status")) or None,
            "due": due.isoformat() if due else None,
            "days_overdue": max(0, (today - due).days) if due else 0,
            "priority": level,
            "effort_min": minutes,
            "effort_inferred": inferred,
            "category": category(due, today, minutes),
            "score": round(score + (20 if url in unfinished else 0), 1),
            "points": points,
            "description": text(task.get("description"))[:800] or None,
        }
        if "blocked" in status or task.get("blocked"):
            blocked.append(row)
        elif not (mode == "quick" and minutes > 30 or mode == "deep" and minutes < 60):
            ranked.append(row)
    order = lambda t: (-t["score"], t["priority"], t["due"] or "9999")
    return {"ranked": sorted(ranked, key=order), "blocked": sorted(blocked, key=lambda t: (t["priority"], t["due"] or "9999"))}


def load(folder):
    tasks = []
    for path in sorted(Path(folder).glob("*.json")):
        data = json.loads(path.read_text())
        items = data["tasks"] if isinstance(data, dict) else data
        tasks += [{"source": path.stem, **item} for item in items]
    return tasks


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("rank")
    p.add_argument("data")
    p.add_argument("--mode", choices=["full", "quick", "deep"], default="full")
    p.add_argument("--longest-slot", type=int, default=480, help="longest free slot today, in minutes")
    p.add_argument("--unfinished", action="append", default=[], help="link of a task left over from an earlier plan")
    p.add_argument("--today", type=date.fromisoformat, default=date.today())
    p.add_argument("--limit", type=int, default=12)
    p = commands.add_parser("check")
    p.add_argument("data")
    p.add_argument("plan")
    args = parser.parse_args()
    tasks = load(args.data)
    if args.command == "rank":
        out = rank(tasks, args.today, args.longest_slot, args.mode, args.unfinished)
        print(json.dumps({"open": len(out["ranked"]), "blocked_count": len(out["blocked"]),
                          "ranked": out["ranked"][:args.limit], "blocked": out["blocked"][:3]}, indent=1, ensure_ascii=False))
        return 0
    known = {first(t, "linkToTaskInterface", "url") for t in tasks}
    links = [u.rstrip(".,;") for u in re.findall(r"https?://[^\s)>\]]+", Path(args.plan).read_text())]
    wrong = [u for u in links if u not in known]
    print(f"{len(links)} links checked, {len(wrong)} wrong", *wrong, sep="\n")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
