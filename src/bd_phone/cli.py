"""bd-phone check 01712345678 | bd-phone csv in.csv out.csv --column phone [--format national]"""
from __future__ import annotations

import argparse
import csv
import sys

from . import normalize, parse


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="bd-phone")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("numbers", nargs="+")
    f = sub.add_parser("csv")
    f.add_argument("input")
    f.add_argument("output")
    f.add_argument("--column", default="phone")
    f.add_argument("--format", default="e164", choices=["e164", "national", "international"])
    f.add_argument("--add-operator", action="store_true")
    a = p.parse_args(argv)

    if a.cmd == "check":
        for n in a.numbers:
            ph = parse(n)
            print(f"{n:>20}  ->  " + (f"{ph.e164}  {ph.operator}" if ph else "INVALID"))
        return 0

    with open(a.input, newline="", encoding="utf-8-sig") as src:
        r = csv.DictReader(src)
        fields = list(r.fieldnames or [])
        if a.column not in fields:
            print(f"Column {a.column!r} not found. Available: {', '.join(fields)}", file=sys.stderr)
            return 2
        extra = ["phone_valid"] + (["operator"] if a.add_operator else [])
        rows = list(r)
    valid = 0
    with open(a.output, "w", newline="", encoding="utf-8") as dst:
        w = csv.DictWriter(dst, fieldnames=fields + extra)
        w.writeheader()
        for row in rows:
            ph = parse(row[a.column])
            row["phone_valid"] = "yes" if ph else "no"
            if ph:
                valid += 1
                row[a.column] = normalize(ph.national, a.format)
            if a.add_operator:
                row["operator"] = ph.operator if ph else ""
            w.writerow(row)
    print(f"{valid}/{len(rows)} valid numbers", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
