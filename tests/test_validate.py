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


if __name__ == "__main__":
    unittest.main()
