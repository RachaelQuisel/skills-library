#!/usr/bin/env python3
"""
count_items.py

Count items in a JSON array. Optionally filter by key=value.

Inputs:
  --file   Path to a JSON file. If omitted, reads JSON from stdin.
  --where  Optional filter in the form key=value. Only items where the given
           top-level key equals the given string value are counted.

Output:
  A single integer on stdout.
"""
import argparse
import json
import sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    ap.add_argument("--where")
    args = ap.parse_args()

    if args.file:
        with open(args.file) as f:
            data = json.load(f)
    else:
        data = json.load(sys.stdin)

    if not isinstance(data, list):
        if isinstance(data, dict):
            for candidate in ("records", "items", "results", "data"):
                if isinstance(data.get(candidate), list):
                    data = data[candidate]
                    break
        if not isinstance(data, list):
            print("ERROR: expected a JSON array or object with 'records' / 'items' / 'results' / 'data'.", file=sys.stderr)
            return 2

    if args.where:
        if "=" not in args.where:
            print("ERROR: --where must be key=value.", file=sys.stderr)
            return 2
        k, v = args.where.split("=", 1)
        data = [x for x in data if str(x.get(k)) == v]

    print(len(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
