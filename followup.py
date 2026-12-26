"""Print a sales follow-up queue from a local CSV file."""
import argparse
import csv
from datetime import date
from pathlib import Path


def queue(stream, today):
    rows = csv.DictReader(stream)
    required = {"name", "status", "follow_up"}
    if not required.issubset(rows.fieldnames or []):
        raise ValueError("Expected columns: name,status,follow_up")
    due = []
    for row in rows:
        status = (row["status"] or "").strip().lower()
        if status in {"won", "lost", "opted_out"}:
            continue
        name = (row["name"] or "").strip()
        if not name or status != "open":
            raise ValueError(f"Line {rows.line_num}: check name and status")
        try:
            deadline = date.fromisoformat((row["follow_up"] or "").strip())
        except ValueError:
            raise ValueError(f"Line {rows.line_num}: expected YYYY-MM-DD") from None
        if deadline <= today:
            due.append((deadline, name))
    return sorted(due)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as stream:
            leads = queue(stream, args.today)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(f"Follow-ups due: {len(leads)}")
    for deadline, name in leads:
        days = (args.today - deadline).days
        label = f"{days}d overdue" if days else "Due today"
        print(f"{label:16} {name}")


if __name__ == "__main__":
    main()
