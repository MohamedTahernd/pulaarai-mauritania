#!/usr/bin/env python3
"""Basic structural checks for PulaarAI language-record CSV files."""
import csv
import sys
from pathlib import Path

REQUIRED = {
    "record_id", "language_name", "variety", "script", "text_original",
    "source_type", "consent_status", "permitted_uses", "licence",
    "review_status", "reviewer_count"
}
ALLOWED_REVIEW = {"unreviewed", "one-reviewer", "double-reviewed", "adjudicated"}

def main(path: str) -> int:
    file_path = Path(path)
    if not file_path.exists():
        print(f"ERROR: file not found: {file_path}")
        return 2
    with file_path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = set(reader.fieldnames or [])
        missing = REQUIRED - headers
        if missing:
            print("ERROR: missing columns:", ", ".join(sorted(missing)))
            return 1
        seen = set()
        errors = []
        count = 0
        for line, row in enumerate(reader, start=2):
            count += 1
            rid = (row.get("record_id") or "").strip()
            if not rid:
                errors.append(f"line {line}: record_id is empty")
            elif rid in seen:
                errors.append(f"line {line}: duplicate record_id {rid}")
            seen.add(rid)
            if not (row.get("text_original") or "").strip():
                errors.append(f"line {line}: text_original is empty")
            review = (row.get("review_status") or "").strip()
            if review and review not in ALLOWED_REVIEW:
                errors.append(f"line {line}: invalid review_status {review!r}")
            try:
                reviewers = int((row.get("reviewer_count") or "0").strip())
                if reviewers < 0:
                    raise ValueError
            except ValueError:
                errors.append(f"line {line}: reviewer_count must be a non-negative integer")
        if errors:
            print("\n".join(errors))
            return 1
        print(f"OK: {count} record(s) checked in {file_path}")
        return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "templates/language_records.csv"))
