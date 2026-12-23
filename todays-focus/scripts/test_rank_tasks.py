import json
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import rank_tasks as r

TODAY = date(2026, 3, 20)


def task(**kw):
    return {"title": "Draft the report", "status": "Open", "url": "https://example.com/t/1", **kw}


def test_priority_reads_labels_and_numbers():
    assert [r.priority(v) for v in ("P0: Urgent", "P1: Top", 2, {"value": 3}, None, 0, "High", "none")] == [0, 1, 2, 3, 99, 99, 2, 99]


def test_urgency_by_due_date():
    got = [r.urgency(r.parse_date(d), TODAY) for d in ("2026-03-20", "2026-02-18", "2026-02-17", "2026-03-21", "2026-03-27", "2026-03-28", None)]
    assert got == [100, 100, 40, 70, 40, 10, 10]


def test_higher_priority_wins_when_dates_match():
    out = r.rank([task(title="B", priority="P2"), task(title="A", priority="P1", url="https://example.com/t/2")], TODAY, 480)
    assert [t["title"] for t in out["ranked"]] == ["A", "B"]
    assert [t["points"]["priority"] for t in out["ranked"]] == [80, 60]


def test_blocked_is_listed_apart_and_finished_is_dropped():
    out = r.rank([task(title="x", status="Blocked"), task(title="y", status="Done"), task(title="z", status={"name": "Canceled"})], TODAY, 480)
    assert out["ranked"] == [] and [t["title"] for t in out["blocked"]] == ["x"]


def test_mode_filters_by_effort():
    tasks = [task(title="Reply to Sam"), task(title="Build the form", url="https://example.com/t/2")]
    assert [t["title"] for t in r.rank(tasks, TODAY, 480, "quick")["ranked"]] == ["Reply to Sam"]
    assert [t["title"] for t in r.rank(tasks, TODAY, 480, "deep")["ranked"]] == ["Build the form"]


def test_unfinished_adds_twenty_points():
    a = r.rank([task()], TODAY, 480)["ranked"][0]["score"]
    b = r.rank([task()], TODAY, 480, unfinished=["https://example.com/t/1"])["ranked"][0]["score"]
    assert b == a + 20


def test_command_ranks_then_checks_links(tmp_path):
    link = "https://example.com/t/123"
    (tmp_path / "a.json").write_text(json.dumps({"tasks": [task(url=link)]}))
    script = str(Path(r.__file__))
    run = lambda *a: subprocess.run([sys.executable, script, *a], capture_output=True, text=True)
    out = run("rank", str(tmp_path), "--today", "2026-03-20")
    assert json.loads(out.stdout)["ranked"][0]["url"] == link
    plan = tmp_path / "plan.md"
    plan.write_text(f"- Source: x, {link}\n")
    assert run("check", str(tmp_path), str(plan)).returncode == 0
    plan.write_text("- Source: x, https://example.com/t/\n")
    assert run("check", str(tmp_path), str(plan)).returncode == 1
