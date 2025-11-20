# File: app/diff_parser.py

"""
A simple unified-diff parser that extracts file-level hunks and line numbers.
Always creates fully valid Change objects.
"""

import re
from typing import List, Optional
from app.schemas import Change

HUNK_HEADER_RE = re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(.*)$')

def parse_diff(diff_text: str, max_lines_per_file: int = 1000) -> List[Change]:
    changes: List[Change] = []
    current_file = None
    new_line_no = None
    old_line_no = None

    for raw_line in diff_text.splitlines():
        # file header lines
        if raw_line.startswith('+++ b/'):
            current_file = raw_line[6:].strip()
            # reset counters
            new_line_no = None
            old_line_no = None
            continue
        if raw_line.startswith('--- a/'):
            # old file path (ignored)
            continue

        # hunk header
        m = HUNK_HEADER_RE.match(raw_line)
        if m:
            old_line_no = int(m.group(1))
            new_line_no = int(m.group(3))
            hunk_context = (m.group(5) or '').strip()
            # store header line as context
            changes.append(Change(
                file=current_file or "<unknown>",
                old_line=None,
                new_line=None,
                type='hunk',
                code='',
                hunk_header=hunk_context
            ))
            continue

        # Added line
        if raw_line.startswith('+') and not raw_line.startswith('+++'):
            changes.append(Change(
                file=current_file or "<unknown>",
                old_line=None,
                new_line=new_line_no,
                type='+',
                code=raw_line[1:],
                hunk_header=None
            ))
            if new_line_no is not None:
                new_line_no += 1
            continue

        # Removed line
        if raw_line.startswith('-') and not raw_line.startswith('---'):
            changes.append(Change(
                file=current_file or "<unknown>",
                old_line=old_line_no,
                new_line=None,
                type='-',
                code=raw_line[1:],
                hunk_header=None
            ))
            if old_line_no is not None:
                old_line_no += 1
            continue

        # Context (unchanged) line
        if raw_line.startswith(' '):
            changes.append(Change(
                file=current_file or "<unknown>",
                old_line=old_line_no,
                new_line=new_line_no,
                type=' ',
                code=raw_line[1:],
                hunk_header=None
            ))
            if old_line_no is not None:
                old_line_no += 1
            if new_line_no is not None:
                new_line_no += 1
            continue
        # Ignore other lines (e.g., index, diff --git headers, etc.)

    # Optional: truncate if too many lines (basic sanity guard)
    if len(changes) > max_lines_per_file:
        changes = changes[:max_lines_per_file]

    return changes
