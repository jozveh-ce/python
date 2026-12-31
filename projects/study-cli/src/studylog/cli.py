"""Command-line interface for local CSV summaries."""

import argparse
import csv
import json
import sys
from pathlib import Path

from .core import summarize


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="studylog", description="جمع مطالعه به تفکیک درس")
    parser.add_argument("file", type=Path, help="UTF-8 CSV: subject,minutes")
    parser.add_argument("--minimum", type=int, default=0, help="حداقل مجموع دقایق هر درس")
    parser.add_argument("--json", action="store_true", help="گزارش ساخت‌یافته")
    args = parser.parse_args(argv)
    if args.minimum < 0:
        parser.error("حداقل نباید منفی باشد")
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as stream:
            rows = summarize(stream, args.minimum)
    except (OSError, ValueError, csv.Error) as error:
        print(f"خطا: {error}", file=sys.stderr)
        return 1
    if args.json:
        data = [{"subject": name, "minutes": minutes} for name, minutes in rows]
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        for name, minutes in rows:
            print(f"{name}: {minutes}")
    return 0
