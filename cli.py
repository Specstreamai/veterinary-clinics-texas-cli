#!/usr/bin/env python3
"""CLI for inspecting the 50 row sample of Veterinary Clinics in Texas, United States and querying SpecStream live."""

from __future__ import annotations

import argparse
import csv
import json
import urllib.parse
import urllib.request
from pathlib import Path

SAMPLE_CSV = Path(__file__).with_name("sample.csv")
SLICE_API = "https://api.specstream.ai/v1/data/lists/slices/search"


def main() -> None:
    parser = argparse.ArgumentParser(description="Veterinary Clinics in Texas, United States sample CLI")
    parser.add_argument("--limit", type=int, default=10, help="Rows to print from sample.csv")
    parser.add_argument("--search", default="", help="Filter local sample rows by keyword")
    parser.add_argument("--live-search", default="", help="Query SpecStream live slice search API")
    args = parser.parse_args()

    if args.live_search:
        qs = urllib.parse.urlencode({"family": "global-business-lists", "q": args.live_search, "limit": args.limit})
        with urllib.request.urlopen(f"{SLICE_API}?{qs}", timeout=15) as resp:
            print(json.dumps(json.loads(resp.read()), indent=2))
        return

    with SAMPLE_CSV.open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    needle = args.search.strip().lower()
    if needle:
        rows = [r for r in rows if needle in json.dumps(r).lower()]
    print(json.dumps(rows[: max(1, args.limit)], indent=2))


if __name__ == "__main__":
    main()
