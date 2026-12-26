import json
import subprocess
import sys
import unittest
from pathlib import Path

from timeline import analyze, markdown

HERE = Path(__file__).resolve().parent
SAMPLE = HERE.parents[1] / "Notes" / "events.log.txt"


def run_cli(*args):
    return subprocess.run(
        [sys.executable, HERE / "timeline.py", *args],
        capture_output=True, text=True, encoding="utf-8"
    )


class TimelineTests(unittest.TestCase):
    def test_existing_sample(self):
        result = run_cli(SAMPLE, "--json", "--strict")
        self.assertEqual(result.returncode, 0)
        data = json.loads(result.stdout)
        self.assertEqual(data["sessions"], [
            {"line": 1, "start": "09:00", "stop": "09:04", "minutes": 4, "saves": 2}
        ])
        self.assertEqual(data["issues"], [])

    def test_empty(self):
        self.assertEqual(analyze([" ", ""]), {
            "events": {}, "sessions": [], "total_minutes": 0, "issues": []
        })

    def test_invalid_rows(self):
        for row in ["24:00 START", "09:60 SAVE", "9:00 START", "10:00 END", "09:20 SAVE x"]:
            with self.subTest(row=row):
                data = analyze(["", row])
                self.assertEqual(data["issues"], [{"line": 2, "reason": "invalid row"}])
                self.assertFalse(data["events"])

    def test_cross_hour_and_equal_times(self):
        data = analyze(["09:58 START", "10:03 SAVE", "10:03 STOP"])
        self.assertEqual(data["total_minutes"], 5)
        self.assertFalse(data["issues"])

    def test_duplicate_preserves_first_start(self):
        data = analyze(["12:00 START", "12:02 START", "12:03 STOP"])
        self.assertEqual(data["total_minutes"], 3)
        self.assertEqual(data["events"]["START"], 2)
        self.assertEqual(data["issues"], [{"line": 2, "reason": "duplicate START"}])

    def test_backwards_row_does_not_reset_clock(self):
        data = analyze(["12:00 START", "11:00 STOP", "11:45 SAVE", "12:10 STOP"])
        self.assertEqual(data["events"], {"START": 1, "STOP": 1})
        self.assertEqual(data["total_minutes"], 10)
        self.assertEqual([x["line"] for x in data["issues"]], [2, 3])

    def test_orphan_and_unfinished(self):
        data = analyze(["11:00 STOP", "11:20 START"])
        self.assertFalse(data["sessions"])
        self.assertEqual([x["reason"] for x in data["issues"]],
                         ["STOP without START", "missing STOP"])

    def test_published_report(self):
        example = HERE / "example.txt"
        data = analyze(example.read_text(encoding="utf-8").splitlines())
        self.assertEqual(data["total_minutes"], 9)
        self.assertEqual(len(data["issues"]), 5)
        expected = (HERE / "report.md").read_text(encoding="utf-8")
        self.assertEqual(markdown(data) + "\n", expected)
        for args, code in [((), 0), (("--strict",), 1)]:
            result = run_cli(example, *args)
            self.assertEqual(result.returncode, code)
            self.assertEqual(result.stdout, expected)

    def test_unreadable_input(self):
        result = run_cli(HERE)
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
