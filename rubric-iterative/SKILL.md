---
name: rubric-iterative
version: 1.1.0
description: Build a plan or specification, create a task-specific grading rubric, grade the first draft honestly, and revise it before presenting the final result. Use when the user invokes `$rubric-iterative`, asks for the rubric workflow, requests an ultrathought self-correction loop, or wants a project-tracking table evaluated and improved.
---

# Rubric: iterative

Define what a good result must do. Grade a draft against those criteria, then improve it.

## How to explain the result

For a client-facing explanation, use ordinary words and the requested format. Explain unfamiliar abbreviations. Name what each number counts and explain its practical meaning. Keep internal identifiers out of the explanation. Keep necessary technical details in the working steps and technical references.

## Following the process

Use the process below. Preserve its conditions, commands, checks, and approval rules. Use information the user already supplied. Follow the existing questions or stopping rules when required information is missing.

Complete all six steps:

1. Read the relevant code and source material. Look up the topic when needed. Do not guess.
2. Produce a plan or specification.
3. Write a rubric, which is a list of grading criteria. Say specifically what makes this plan good or bad. Include only criteria that matter for this problem.
4. Grade the plan honestly and identify its weaknesses.
5. Revise the plan to fix those weaknesses.
6. Show the rubric, the original grade, the changes and the final plan.

## Project-tracking tables

Add the rules below to the rubric when you grade a Deliverables, Pain Points, Decisions Log, Outcomes or Tasks table. Also grade general qualities, such as whether the table is complete and easy to maintain.

### Scope deliverables correctly

- Treat a deliverable as a client-facing pain-point fix, including an interface, automation, schema change, integration, form, PDF template, or data migration that closes a documented pain point.
- Exclude vision documents, product requirements documents, discovery documents, demo scripts, build plans, migration field references, and internal dry-run test scripts. These explain how work was done rather than what the client received.
- Count a training or walkthrough video made for the client as a deliverable. Rachael decided this on 2026-12-03.
- Count schema or library tables when they enable a pain-point fix. Treat meta-tracking tables as deliverables.

### Count and deduplicate

- Count each artifact once regardless of file format. Treat multiple formats of the same content as one row.
- Detect overlapping interfaces that may represent the same workflow viewed differently. Merge them or cross-reference the overlap in Notes.
- Detect the same workflow represented at multiple layers, such as a form, PDF template, and integration. Either combine them into one pipeline row or keep them separate and document the bundle.

### Require operational fields

- `Go-Live Critical` (checkbox): lets people filter for work that must be ready by the launch date.
- `Needs Revision` (checkbox): distinguishes built-but-flagged work from In Build or Planned work.
- `Status` (single select): Shipped, In Build, Planned, or Deferred.
- `Type` and `Theme` (single select): support grouping and filtering.
- `Audience`: name a human rather than using All or Team.
- `Location`: provide an openable table ID, file path, repository URL, or interface name.
- `Pain Points Addressed` and `Decisions`: use text references at minimum and linked records when the project already links related tracking tables.

### Verify status accuracy

- Separate a documented status from a status checked in the live system. When a status comes from project documents, label it as documented. In Notes, flag the rows that still need a check.
- Identify discrepancies between source documents, record both claims, and mark the result uncertain.

### Use one level of detail

Choose one rule for the whole table: one row for each workflow, or one row for each separate item. Do not combine a large suite into one row while splitting a comparable workflow into many rows without a documented reason.

### Prefer linked relationships when established

- When the project already uses linked records between tracking tables, link the new tracking table as well.
- Interpret a `no-cross-table-links` rule as a ban on unnecessary links. It does not ban links that the project's tracking tables already use.
- Limit the grade to about 75% when a tracking table has no linked records. Limit it to about 85% when it has them.
- Ask for explicit approval before adding linked fields when authority or intent is uncertain.

### Require useful views

Configure or specify at least:

- Go-Live Critical Remaining: Status is not Shipped and Critical is true.
- Shipped by Theme: grouped and filtered appropriately.
- Needs Revision: filtered to flagged records.

If the available Airtable tooling cannot create views, say that someone must create them in the Airtable interface.
