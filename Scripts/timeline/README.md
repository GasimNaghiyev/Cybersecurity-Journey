# Session timeline

A Python command-line tool for a fictional application's daily log. It answers two questions. How much time can we account for in completed sessions? Which rows need a closer look?

[Source](timeline.py) · [Sample input](example.txt) · [Generated report](report.md) · [Tests](test_timeline.py)

## Run from the repository root

Use Python 3.9 or newer. No packages or network access are needed.

```sh
python3 Scripts/timeline/timeline.py Notes/events.log.txt
python3 Scripts/timeline/timeline.py Scripts/timeline/example.txt
python3 Scripts/timeline/timeline.py Scripts/timeline/example.txt --json
python3 -m unittest discover -s Scripts/timeline -v
```

The [original exercise](../../Notes/events.log.txt) gives one four-minute session with two saves. The second example introduces five data quality issues. The tests regenerate its Markdown output and compare it with the published report.

## Reading the evidence

In the second example, line 4 repeats START. Resetting the clock there would lose two minutes. The tool keeps the first start. Line 8 goes backwards in time, so that SAVE is excluded. The final session lacks a STOP and contributes no duration. The nine-minute total covers only the two closed intervals.

## Processing rules

Each nonblank UTF-8 line contains a 24-hour `HH:MM` time and one of `START`, `SAVE` or `STOP` separated by whitespace. Equal timestamps follow file order.

| Input | Effect |
| --- | --- |
| Malformed or earlier than the last accepted time | Flag and skip before counting |
| START while idle | Open a session |
| START while active | Flag the duplicate and keep the original start |
| SAVE or STOP while idle | Flag the event and remain idle |
| SAVE while active | Increment the session's save count |
| STOP while active | Record the interval and return to idle |
| End of file while active | Flag the start line and omit the unfinished interval |

Event counts include well-formed, chronological rows even when the sequence is inconsistent. Line numbers start at one and include blank lines.

Use `--json` for structured output. Add `--strict` to return exit code 1 after reporting issues. Normal completion returns 0. Argument and input errors return 2.

## Limits

Use one stream from one day. The format has no date, user identifier or time zone. Multiple users and midnight crossings would need a richer format. An issue may reflect missing records or a clock problem. The log alone cannot establish cause.
