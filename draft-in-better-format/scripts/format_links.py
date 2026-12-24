#!/usr/bin/env python3
"""
format_links.py

Format a list of items for a target medium.

Inputs:
  --medium   slack | markdown | email | plain
  --file     Path to a JSON array of items. If omitted, reads stdin.

Item shapes:
  {"url": "...", "label": "..."}   -> rendered as a link.
  {"text": "..."}                  -> rendered as a bullet.

Output:
  The formatted block on stdout.
"""
import argparse
import json
import sys


def render_link(item: dict, medium: str) -> str:
    url = item.get("url", "").strip()
    label = item.get("label", "").strip() or url
    if medium == "slack":
        return f"<{url}|{label}>"
    if medium == "markdown":
        return f"[{label}]({url})"
    if medium == "email":
        return f"{label}: {url}"
    return f"{label}: {url}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--medium", required=True, choices=["slack", "markdown", "email", "plain"])
    ap.add_argument("--file")
    args = ap.parse_args()

    if args.file:
        with open(args.file) as f:
            items = json.load(f)
    else:
        items = json.load(sys.stdin)

    if not isinstance(items, list):
        print("ERROR: input must be a JSON array of items.", file=sys.stderr)
        return 2

    lines = []
    for item in items:
        if "url" in item:
            line = render_link(item, args.medium)
        else:
            line = item.get("text", "")
        if args.medium in ("slack", "markdown", "email", "plain"):
            lines.append(f"- {line}" if args.medium != "slack" else f"• {line}")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
