#!/usr/bin/env python3
"""Zero-dependency structural and leak validator for dots-pstack."""

from __future__ import annotations

import argparse
from collections import deque
import re
import sys
from pathlib import Path

FENCE_RE = re.compile(r"^\s*(?:```|~~~)")
REF_PATH_RE = re.compile(r"(?<![A-Za-z0-9_./-])(references/[A-Za-z0-9_./-]+\.md)")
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


def check_markdown_file(path: Path, rel_label: str) -> list[str]:
    errors: list[str] = []
    raw = path.read_bytes()
    if not raw:
        return [f"{rel_label}: file is empty"]
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{rel_label}: UTF-8 BOM is not allowed")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return [f"{rel_label}: invalid UTF-8 ({exc})"]

    fence_count = sum(1 for line in text.splitlines() if FENCE_RE.match(line))
    if fence_count % 2 != 0:
        errors.append(f"{rel_label}: unclosed code fence (count={fence_count})")
    return errors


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

    # Check all markdown files in dots-pstack/ for encoding, fences, and forbidden runtime leaks
    core_md_files = sorted(core_dir.rglob("*.md"))
    core_rel_set = {p.relative_to(core_dir).as_posix() for p in core_md_files}

    for p in core_md_files:
        rel = p.relative_to(core_dir).as_posix()
        errors.extend(check_markdown_file(p, f"dots-pstack/{rel}"))
        text = p.read_text(encoding="utf-8", errors="replace")
        for label, pat in FORBIDDEN_RUNTIME_PATTERNS:
            if pat.search(text):
                errors.append(f"dots-pstack/{rel}: forbidden pattern ({label})")

    # Verify all 24 principles exist
    princ_text = (core_dir / "references" / "principles.md").read_text(encoding="utf-8")
    found_h3 = [m.group(1).strip() for line in princ_text.splitlines() if (m := H3_RE.match(line))]
    if tuple(found_h3) != EXPECTED_PRINCIPLES:
        errors.append(
            f"dots-pstack/references/principles.md: principles mismatch (found {len(found_h3)}, expected {len(EXPECTED_PRINCIPLES)})"
        )

    # BFS reachability from INSTRUCTIONS.md and INDEX.md
    visited: set[str] = {"INSTRUCTIONS.md", "INDEX.md"}
    queue: deque[str] = deque(["INSTRUCTIONS.md", "INDEX.md"])
    while queue:
        cur = queue.popleft()
        cur_text = (core_dir / cur).read_text(encoding="utf-8")
        for match in REF_PATH_RE.findall(cur_text):
            target = (core_dir / match).resolve()
            if not target.is_relative_to(core_dir.resolve()):
                errors.append(f"dots-pstack/{cur}: path escapes core root ({match})")
                continue
            if not target.is_file():
                errors.append(f"dots-pstack/{cur}: broken reference ({match})")
                continue
            norm = target.relative_to(core_dir.resolve()).as_posix()
            if norm not in visited:
                visited.add(norm)
                queue.append(norm)

    unreachable = sorted(core_rel_set - visited)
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
