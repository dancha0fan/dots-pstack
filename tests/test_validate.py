import shutil
import tempfile
import unittest
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import validate  # noqa: E402


class ValidateRepoTests(unittest.TestCase):
    def test_real_repo_passes(self) -> None:
        errors = validate.validate_repo(REPO_ROOT)
        self.assertEqual(errors, [])

    def test_catches_broken_reference_and_forbidden_primitive(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, copy_root)
            target = copy_root / "dots-pstack" / "references" / "workflows" / "tdd.md"
            target.write_text(
                target.read_text(encoding="utf-8") + "\nSee references/workflows/missing.md and invoke_subagent.\n",
                encoding="utf-8",
            )
            errors = validate.validate_repo(copy_root)
            joined = "\n".join(errors)
            self.assertIn("broken reference", joined)
            self.assertIn("invoke_subagent", joined)

    def test_notice_and_examples_can_mention_upstream_context(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, copy_root)
            notice = copy_root / "NOTICE.md"
            notice.write_text(
                notice.read_text(encoding="utf-8") + "\nRemoved invoke_subagent and ~/.cursor references.\n",
                encoding="utf-8",
            )
            errors = validate.validate_repo(copy_root)
            self.assertEqual(errors, [])

    def test_tilde_fence_containing_odd_backtick_line_is_valid(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, copy_root)
            doc = copy_root / "dots-pstack" / "references" / "workflows" / "tdd.md"
            doc.write_text(
                doc.read_text(encoding="utf-8")
                + "\n~~~markdown\n```python\n~~~\n",
                encoding="utf-8",
            )
            errors = validate.validate_repo(copy_root)
            self.assertEqual(errors, [])

    def test_h3_inside_code_block_in_principles_is_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, copy_root)
            princ = copy_root / "dots-pstack" / "references" / "principles.md"
            princ.write_text(
                princ.read_text(encoding="utf-8") + "\n```markdown\n### Example Heading\n```\n",
                encoding="utf-8",
            )
            errors = validate.validate_repo(copy_root)
            self.assertEqual(errors, [])

    def test_non_utf8_index_reports_clean_error_without_crashing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, copy_root)
            idx = copy_root / "dots-pstack" / "INDEX.md"
            idx.write_bytes(b"\xff\xfeinvalid")
            errors = validate.validate_repo(copy_root)
            joined = "\n".join(errors)
            self.assertIn("dots-pstack/INDEX.md: invalid UTF-8", joined)

    def test_linked_core_doc_outside_references_is_reachable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT, copy_root)
            extra = copy_root / "dots-pstack" / "NOTES.md"
            extra.write_text("# Notes\n\nExtra guide.\n", encoding="utf-8")
            idx = copy_root / "dots-pstack" / "INDEX.md"
            idx.write_text(
                idx.read_text(encoding="utf-8") + "\n- `NOTES.md` — extra notes.\n",
                encoding="utf-8",
            )
            errors = validate.validate_repo(copy_root)
            self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
