"""Reconstruct START/SAVE/STOP sessions from a single day's event log."""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROW = re.compile(r"([01][0-9]|2[0-3]):([0-5][0-9])\s+(START|SAVE|STOP)")


def minutes(clock):
    hour, minute = map(int, clock.split(":"))
    return hour * 60 + minute


def analyze(lines):
    counts = Counter()
    sessions = []
    issues = []
    active = None
    previous = None

    for number, line in enumerate(lines, 1):
        row = line.strip()
        if not row:
            continue
        match = ROW.fullmatch(row)
        if not match:
            issues.append({"line": number, "reason": "invalid row"})
            continue

        hour, minute, event = match.groups()
        clock = f"{hour}:{minute}"
        if previous is not None and clock < previous:
            issues.append({"line": number, "reason": "time moved backwards"})
            continue
        previous = clock
        counts[event] += 1

        if event == "START":
            if active is not None:
                issues.append({"line": number, "reason": "duplicate START"})
            else:
                active = {"line": number, "start": clock, "saves": 0}
        elif active is None:
            issues.append({"line": number, "reason": f"{event} without START"})
        elif event == "SAVE":
            active["saves"] += 1
        else:
            duration = minutes(clock) - minutes(active["start"])
            sessions.append({**active, "stop": clock, "minutes": duration})
            active = None

    if active is not None:
        issues.append({"line": active["line"], "reason": "missing STOP"})
    return {
        "events": dict(sorted(counts.items())),
        "sessions": sessions,
        "total_minutes": sum(s["minutes"] for s in sessions),
        "issues": issues,
    }


def markdown(report):
    counts = ", ".join(f"{k} × {v}" for k, v in report["events"].items())
    rows = [
        "# Session timeline",
        "",
        f'**{len(report["sessions"])} sessions closed** · '
        f'{report["total_minutes"]} min · {len(report["issues"])} issues found',
        "",
        f'Event counts (including sequence errors) — {counts or "none"}',
        "",
        "| Start line | Start | Stop | Minutes | Saves |",
        "| ---: | --- | --- | ---: | ---: |",
    ]
    for session in report["sessions"]:
        rows.append("| {line} | {start} | {stop} | {minutes} | {saves} |".format(**session))
    rows.extend(["", "## Issues", ""])
    for issue in report["issues"]:
        rows.append("- Line {line} — {reason}".format(**issue))
    if not report["issues"]:
        rows.append("No issues found.")
    return "\n".join(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("--json", action="store_true", help="emit JSON instead of Markdown")
    parser.add_argument("--strict", action="store_true", help="exit 1 for any reported issue")
    args = parser.parse_args(argv)
    try:
        with args.log.open(encoding="utf-8") as source:
            report = analyze(source)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2) if args.json else markdown(report))
    return int(args.strict and bool(report["issues"]))


if __name__ == "__main__":
    sys.exit(main())
