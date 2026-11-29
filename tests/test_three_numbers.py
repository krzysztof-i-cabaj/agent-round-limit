# ==============================================================================
# Title:        test_three_numbers.py
# Description:  Tests three_numbers.py on made-up transcripts in a temp folder.
#               Never touches real Claude Code data.
#
# Author:       KCB Kris
# Date:         2026-11-05
# Version:      1.0
#
# Usage:        python -m unittest discover tests
# ==============================================================================
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "three_numbers.py"


def tool_use(call_id, name, file_path=None):
    block = {"type": "tool_use", "id": call_id, "name": name, "input": {}}
    if file_path:
        block["input"]["file_path"] = file_path
    return {"message": {"role": "assistant", "content": [block]}}


def tool_result(call_id, is_error=False):
    return {"message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": call_id, "is_error": is_error}]}}


def write_session(folder, name, rows, raw_lines=()):
    project = pathlib.Path(folder) / "project-a"
    project.mkdir(exist_ok=True)
    lines = [json.dumps(row) for row in rows] + list(raw_lines)
    (project / name).write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(folder, *extra):
    return subprocess.run([sys.executable, str(SCRIPT), "--dir", str(folder), *extra],
                          capture_output=True, text=True, encoding="utf-8")


class ThreeNumbers(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = self.tmp.name

    def test_counts_steps_edits_and_failures(self):
        rows = [tool_use(f"e{i}", "Edit", "/work/notes.md") for i in range(6)]
        rows += [tool_use("r1", "Read", "/work/notes.md"), tool_use("b1", "Bash"), tool_result("b1", True)]
        write_session(self.dir, "aaaaaaaa-1.jsonl", rows)
        out = run(self.dir).stdout
        self.assertIn("sessions: 1 | steps per session: median 8, max 8", out)
        self.assertIn("revision loops (one file edited 5+ times in a session): 1 | record: 6", out)
        self.assertIn("tool failures: 1 of 8 steps (12.5%)", out)
        self.assertIn("notes.md", out)
        self.assertNotIn("/work/", out)

    def test_repeated_block_counts_once(self):
        write_session(self.dir, "bbbbbbbb-1.jsonl", [tool_use("same", "Edit", "/a.md"), tool_use("same", "Edit", "/a.md")])
        self.assertIn("max 1", run(self.dir).stdout)

    def test_edits_of_different_files_are_not_a_loop(self):
        write_session(self.dir, "cccccccc-1.jsonl", [tool_use(f"e{i}", "Edit", f"/f{i}.md") for i in range(6)])
        self.assertIn("in a session): 0 | record: 1", run(self.dir).stdout)

    def test_threshold_option(self):
        write_session(self.dir, "dddddddd-1.jsonl", [tool_use(f"e{i}", "Write", "/a.md") for i in range(3)])
        self.assertIn("edited 3+ times in a session): 1", run(self.dir, "--threshold", "3").stdout)

    def test_broken_lines_are_skipped(self):
        write_session(self.dir, "eeeeeeee-1.jsonl", [tool_use("e1", "Edit", "/a.md")], ["{broken", "plain text", "[1, 2]"])
        result = run(self.dir)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("max 1", result.stdout)

    def test_no_sessions_gives_a_clear_message(self):
        result = run(self.dir)
        self.assertEqual(result.returncode, 1)
        self.assertIn("No sessions found", result.stdout)
        self.assertEqual(result.stderr, "")

    def test_source_files_stay_unchanged(self):
        write_session(self.dir, "ffffffff-1.jsonl", [tool_use("e1", "Edit", "/a.md")])
        path = pathlib.Path(self.dir) / "project-a" / "ffffffff-1.jsonl"
        before = path.read_bytes()
        run(self.dir)
        self.assertEqual(path.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
