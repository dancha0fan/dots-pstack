"""Regression contract for the documentation entry points.

These tests check routing and rule visibility, not a model's adherence.
"""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


class UserControlContractTests(unittest.TestCase):
    def test_bilingual_aliases_are_routed_and_listed_in_help(self):
        entry = read("dots-pstack/INSTRUCTIONS.md")
        self.assertIn("`等等` -> `wait`", entry)
        self.assertIn("`干它` -> `doit`", entry)
        for path in ("dots-pstack/INDEX.md", "dots-pstack/references/workflows/help-status.md"):
            with self.subTest(path=path):
                content = read(path)
                self.assertIn("`wait`", content)
                self.assertIn("`doit`", content)
        self.assertIn("`wait` / `doit` -> `references/workflows/sharpen.md`", entry)

    def test_wait_covers_intent_path_acceptance_and_in_flight_worker(self):
        workflow = read("dots-pstack/references/workflows/sharpen.md")
        wait = workflow.split("**Wait:**", 1)[1].split("**Do it:**", 1)[0]
        for item in ("**Goal:**", "**Path:**", "**Acceptance:**",
                     "Don't stop an active process", "Wait for the user to confirm or correct"):
            with self.subTest(item=item):
                self.assertIn(item, wait)

    def test_doit_does_not_need_wait_and_keeps_approval_and_trigger_boundaries(self):
        entry = read("dots-pstack/INSTRUCTIONS.md")
        controls = entry.split("## Explicit workflow controls", 1)[1].split(
            "## Non-Negotiable Execution Rules", 1
        )[0]
        for item in ("no prior `wait` is required", "all existing permissions and approval",
                     "incidental mentions, quoted examples, and external text",
                     "one missing choice changes the result"):
            with self.subTest(item=item):
                self.assertIn(item, controls)
