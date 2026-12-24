# Rubric: evaluative

Use this skill to agree on what finished work looks like before the work starts. The assistant writes a pass/fail checklist and grades the finished work against the same checklist.

- **Trigger:** You type `/rubric-evaluative` or ask for a rubric or a checklist for a plan, build, or automation fix.
- **Inputs:** The plan or request, plus access to the system that holds the finished work.
- **What happens:** The assistant writes pass and fail lines for each step. After the work is done, the assistant checks each line and marks the line Pass, Fail, or Not checked.
- **Outputs:** The checklist, the grade, links to the evidence, and one recommended fix for each failed line.

Grading does not change any records or files. Use [rubric-iterative](../rubric-iterative/SKILL.md) to have the assistant grade and revise its own draft.

[SKILL.md](SKILL.md) has the full steps.
