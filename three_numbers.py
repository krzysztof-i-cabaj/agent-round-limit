#!/usr/bin/env python3
# ==============================================================================
# Title:        three_numbers.py
# Description:  Counts three numbers per Claude Code session: steps, edits of one
#               file, tool failures. Read-only: reads local .jsonl transcripts,
#               changes nothing and sends nothing anywhere.
#
# Author:       KCB Kris
# Date:         2026-11-05
# Version:      1.0
#
# Requirements: Python 3.8+, no extra packages
# Usage:        python three_numbers.py
#               python three_numbers.py --top 5 --threshold 3
#               python three_numbers.py --dir /path/to/projects
# ==============================================================================
"""What the numbers mean is explained in README.md."""
import argparse
import collections
import glob
import json
import os
import statistics
import sys

EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
DEFAULT_DIR = os.path.join("~", ".claude", "projects")


def read_rows(path):
    """Yield JSON objects from a transcript; skip anything that is not valid JSON."""
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                yield row


def content_items(row):
    """Return the content blocks of one message."""
    message = row.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, list):
        return []
    return [item for item in content if isinstance(item, dict)]


def session_stats(path, threshold):
    """Count steps, edits per file and tool failures in one session."""
    calls, failed = {}, set()
    for number, row in enumerate(read_rows(path)):
        for position, item in enumerate(content_items(row)):
            if item.get("type") == "tool_use":
                calls[item.get("id") or (number, position)] = item
            elif item.get("type") == "tool_result" and item.get("is_error"):
                failed.add(item.get("tool_use_id") or (number, position))

    edits = collections.Counter()
    for call in calls.values():
        if call.get("name") in EDIT_TOOLS:
            tool_input = call.get("input") or {}
            edits[tool_input.get("file_path") or tool_input.get("notebook_path") or "?"] += 1

    top_file, top_edits = edits.most_common(1)[0] if edits else ("-", 0)
    return {
        "session": os.path.basename(path)[:8],
        "steps": len(calls),
        "top_edits": top_edits,
        "top_file": os.path.basename(top_file.replace("\\", "/")),
        "loops": sum(1 for count in edits.values() if count >= threshold),
        "failures": len(failed),
    }


def main():
    parser = argparse.ArgumentParser(description="Three numbers per Claude Code session (read-only).")
    parser.add_argument("--dir", default=DEFAULT_DIR, help="folder with project transcripts (default: %(default)s)")
    parser.add_argument("--top", type=int, default=15, help="sessions to list (default: %(default)s)")
    parser.add_argument("--threshold", type=int, default=5,
                        help="edits of one file that count as a revision loop (default: %(default)s)")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")      # odd file names must not stop the report

    pattern = os.path.join(os.path.expanduser(args.dir), "*", "*.jsonl")
    sessions = [session_stats(path, args.threshold) for path in glob.glob(pattern)]
    sessions = [session for session in sessions if session["steps"]]
    if not sessions:
        print(f"No sessions found in {args.dir}. Is Claude Code installed and used on this computer?")
        return 1

    print("session   steps  max edits of 1 file  failures  file")
    for session in sorted(sessions, key=lambda item: -item["steps"])[:args.top]:
        print(f"{session['session']:8}  {session['steps']:5}  {session['top_edits']:19}  "
              f"{session['failures']:8}  {session['top_file']}")

    steps = [session["steps"] for session in sessions]
    failures = sum(session["failures"] for session in sessions)
    print(f"\nsessions: {len(sessions)} | steps per session: median {statistics.median(steps):g}, max {max(steps)}")
    print(f"revision loops (one file edited {args.threshold}+ times in a session): "
          f"{sum(session['loops'] for session in sessions)} | record: {max(session['top_edits'] for session in sessions)}")
    print(f"tool failures: {failures} of {sum(steps)} steps ({100 * failures / sum(steps):.1f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
