"""Inspect timestamp continuity before backtesting."""
from datetime import datetime, timezone


def analyze(text):
    first, *rows = text.strip().splitlines()
    step = int(first)
    if step <= 0 or not rows:
        raise ValueError("Need positive interval and timestamps")
    seen = set()
    gaps, duplicates, off_grid = [], [], []
    for line, row in enumerate(rows, 2):
        t = datetime.fromisoformat(row.replace("Z", "+00:00"))
        if t.tzinfo is None or t.microsecond:
            raise ValueError("Use whole seconds with explicit offset")
        t = t.astimezone(timezone.utc)
        if t in seen:
            duplicates.append(line)
        seen.add(t)
        if line == 2:
            origin = t
        if int((t - origin).total_seconds()) % step:
            off_grid.append(line)
    times = sorted(seen)
    aligned = [t for t in times if int((t - origin).total_seconds()) % step == 0]
    for a, b in zip(aligned, aligned[1:]):
        missing = int((b - a).total_seconds()) // step - 1
        if missing:
            gaps.append(dict(after=a.isoformat(), missing=missing))
    return dict(unique=len(times), duplicate_lines=duplicates,
                off_grid_lines=off_grid, gaps=gaps)

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
