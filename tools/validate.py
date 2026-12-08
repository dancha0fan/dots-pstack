#!/usr/bin/env python3
"""Zero-dependency structural and leak validator for dots-pstack."""

from __future__ import annotations

import argparse
from collections import deque
import re
import sys
from pathlib import Path

FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
REF_PATH_RE = re.compile(r"(?<![A-Za-z0-9_./-])(references/[A-Za-z0-9_./-]+\.md)")
LOCAL_MD_RE = re.compile(r"(?<![A-Za-z0-9_./:-])([A-Za-z0-9_./-]+\.md)")
H3_RE = re.compile(r"^###\s+(.+?)\s*$")

MAX_INSTRUCTIONS_BYTES = 8192

EXPECTED_PRINCIPLES: tuple[str, ...] = (
    "Laziness Protocol",
    "Foundational Thinking",
    "Redesign from First Principles",
    "Attack the Premise",
    "Subtract Before You Add",
    "Minimize Reader Load",
    "Outcome-Oriented Execution",
    "Experience First",
    "Exhaust the Design Space",
    "Build the Lever",
    "Model the Domain",
    "Boundary Discipline",
    "Type System Discipline",
    "Make Operations Idempotent",
    "Migrate Callers Then Delete Legacy APIs",
    "Separate Before Serializing Shared State",
    "Prove It Works",
    "Fix Root Causes",
    "Sequence Work into Verifiable Units",
    "Test Behavior, Not Implementation",
    "Explain the Number",
    "Guard the Context Window",
    "Never Block on the Human",
    "Encode Lessons in Structure",
)

FORBIDDEN_RUNTIME_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Gemini invoke_subagent primitive", re.compile(r"\binvoke_subagent\b")),
    ("Gemini execute_bash primitive", re.compile(r"\bexecute_bash\b")),
    ("Gemini get_skill_resources primitive", re.compile(r"\bget_skill_resources\b")),
    ("Gemini skills:save_skill primitive", re.compile(r"\bskills:save_skill\b")),
    ("Gemini planner path", re.compile(r"artifacts/planner/task\.md")),
    ("Cursor ~/.cursor path", re.compile(r"~/\.cursor")),
    ("Cursor /deslop command", re.compile(r"(?<![A-Za-z0-9_-])/deslop\b")),
    ("Private domain leak", re.compile(r"chaofanlab\.cc", re.I)),
    ("Private repo leak", re.compile(r"dancha0fan/mind-vault", re.I)),
    ("Private local path leak", re.compile(r"D:\\\\work|D:\\work", re.I)),
)


def scan_fenced_lines(text: str) -> tuple[list[tuple[str, bool]], int | None]:
    """Return ([(line, inside_fence), ...], unclosed_fence_start_line_or_None)."""
    results: list[tuple[str, bool]] = []
    open_char: str | None = None
    open_len = 0
    open_line: int | None = None

    for line_no, line in enumerate(text.splitlines(), start=1):
        m = FENCE_OPEN_RE.match(line)
        if open_char is None:
            if m:
                marker, info = m.group(1), m.group(2)
                if marker[0] == "`" and "`" in info:
                    results.append((line, False))
                    continue
                open_char = marker[0]
                open_len = len(marker)
                open_line = line_no
                results.append((line, True))
                continue
            results.append((line, False))
        else:
            if m and m.group(1)[0] == open_char and len(m.group(1)) >= open_len and not m.group(2).strip():
                results.append((line, True))
                open_char = None
                open_len = 0
                open_line = None
                continue
            results.append((line, True))

    return results, open_line


def check_markdown_file(path: Path, rel_label: str) -> tuple[str | None, list[str]]:
    errors: list[str] = []
    raw = path.read_bytes()
    if not raw:
        return None, [f"{rel_label}: file is empty"]
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{rel_label}: UTF-8 BOM is not allowed")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return None, [f"{rel_label}: invalid UTF-8 ({exc})"]

    _, unclosed_line = scan_fenced_lines(text)
    if unclosed_line is not None:
        errors.append(f"{rel_label}: unclosed code fence opened at line {unclosed_line}")
    return text, errors


def validate_repo(root: Path) -> list[str]:
    errors: list[str] = []
    core_dir = root / "dots-pstack"

    for required in (
        root / "LICENSE",
        root / "NOTICE.md",
        root / "README.md",
        root / "README.en.md",
        root / "INSTALL.md",
        root / "AGENTS.md",
        root / "ACCEPTANCE.md",
        core_dir / "INSTRUCTIONS.md",
        core_dir / "INDEX.md",
        core_dir / "references" / "principles.md",
        core_dir / "references" / "dots-tools.md",
    ):
        if not required.is_file():
            errors.append(f"Missing required file: {required.relative_to(root).as_posix()}")

    if errors:
        return errors

    instructions_bytes = (core_dir / "INSTRUCTIONS.md").stat().st_size
    if instructions_bytes > MAX_INSTRUCTIONS_BYTES:
        errors.append(
            f"dots-pstack/INSTRUCTIONS.md exceeds {MAX_INSTRUCTIONS_BYTES} bytes ({instructions_bytes})"
        )

    core_md_files = sorted(core_dir.rglob("*.md"))
    core_rel_set = {p.relative_to(core_dir).as_posix() for p in core_md_files}
    decoded_texts: dict[str, str] = {}

    for p in core_md_files:
        rel = p.relative_to(core_dir).as_posix()
        text, file_errs = check_markdown_file(p, f"dots-pstack/{rel}")
        errors.extend(file_errs)
        if text is None:
            continue
        decoded_texts[rel] = text
        for label, pat in FORBIDDEN_RUNTIME_PATTERNS:
            if pat.search(text):
                errors.append(f"dots-pstack/{rel}: forbidden pattern ({label})")

    # Verify all 24 principles exist outside fenced code blocks
    princ_text = decoded_texts.get("references/principles.md")
    if princ_text is not None:
        fenced_lines, _ = scan_fenced_lines(princ_text)
        found_h3 = [
            m.group(1).strip()
            for line, in_fence in fenced_lines
            if not in_fence and (m := H3_RE.match(line))
        ]
        if tuple(found_h3) != EXPECTED_PRINCIPLES:
            errors.append(
                f"dots-pstack/references/principles.md: principles mismatch (found {len(found_h3)}, expected {len(EXPECTED_PRINCIPLES)})"
            )

    # BFS reachability from INSTRUCTIONS.md and INDEX.md
    visited: set[str] = {k for k in ("INSTRUCTIONS.md", "INDEX.md") if k in decoded_texts}
    queue: deque[str] = deque(sorted(visited))
    core_resolved = core_dir.resolve()

    while queue:
        cur = queue.popleft()
        cur_text = decoded_texts.get(cur, "")
        for match in REF_PATH_RE.findall(cur_text):
            target = (core_dir / match).resolve()
            if not target.is_relative_to(core_resolved):
                errors.append(f"dots-pstack/{cur}: path escapes core root ({match})")
                continue
            if not target.is_file():
                errors.append(f"dots-pstack/{cur}: broken reference ({match})")
                continue
            norm = target.relative_to(core_resolved).as_posix()
            if norm not in visited and norm in decoded_texts:
                visited.add(norm)
                queue.append(norm)

        # Also traverse relative .md links/mentions that resolve to existing files in dots-pstack/
        cur_parent = (core_dir / cur).parent
        for cand in LOCAL_MD_RE.findall(cur_text):
            for base in (core_dir, cur_parent):
                target = (base / cand).resolve()
                if target.is_relative_to(core_resolved) and target.is_file():
                    norm = target.relative_to(core_resolved).as_posix()
                    if norm not in visited and norm in decoded_texts:
                        visited.add(norm)
                        queue.append(norm)

    unreachable = sorted(rel for rel in core_rel_set if rel in decoded_texts and rel not in visited)
    if unreachable:
        errors.append(f"Unreachable files in dots-pstack/: {', '.join(unreachable)}")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate dots-pstack repository structure.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = parser.parse_args(argv)
    errs = validate_repo(Path(args.root).resolve())
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print("OK: dots-pstack validation passed (0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
