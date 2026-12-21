from __future__ import annotations

import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import security_scan  # noqa: E402


class SecurityScanTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = Path(tempfile.mkdtemp())
        self.root = self.temp / "content"
        self.root.mkdir()

    def tearDown(self) -> None:
        shutil.rmtree(self.temp)

    def test_clean_markdown_passes(self) -> None:
        (self.root / "note.md").write_text(
            "# 公开笔记\n\n这是一篇正常的 Markdown 文章，不含敏感信息。\n",
            encoding="utf-8",
        )
        self.assertEqual(security_scan.scan_tree(self.root), [])

    def test_fine_grained_github_pat_is_blocked(self) -> None:
        token = "github_" + "pat_" + ("A1" * 12)
        (self.root / "leak.md").write_text(f"token: {token}\n", encoding="utf-8")
        findings = security_scan.scan_tree(self.root)
        self.assertIn(
            ("leak.md", "github-fine-grained-pat"),
            [(finding.path, finding.rule) for finding in findings],
        )
        self.assertNotIn(token, security_scan.format_findings(findings))

    def test_classic_github_token_is_blocked(self) -> None:
        token = "gh" + "p_" + ("B2" * 12)
        (self.root / "leak.md").write_text(f"token: {token}\n", encoding="utf-8")
        findings = security_scan.scan_tree(self.root)
        self.assertIn(
            ("leak.md", "github-token"),
            [(finding.path, finding.rule) for finding in findings],
        )
        self.assertNotIn(token, security_scan.format_findings(findings))

    def test_sensitive_environment_file_is_blocked(self) -> None:
        (self.root / ".env").write_text("PUBLIC_SETTING=value\n", encoding="utf-8")
        findings = security_scan.scan_tree(self.root)
        self.assertIn(
            (".env", "sensitive-filename"),
            [(finding.path, finding.rule) for finding in findings],
        )

    @unittest.skipUnless(hasattr(os, "symlink"), "symlink unsupported")
    def test_symlink_is_blocked(self) -> None:
        outside = self.temp / "outside.md"
        outside.write_text("not part of the published tree\n", encoding="utf-8")
        os.symlink(outside, self.root / "escape.md")
        findings = security_scan.scan_tree(self.root)
        self.assertIn(
            ("escape.md", "symbolic-link"),
            [(finding.path, finding.rule) for finding in findings],
        )


if __name__ == "__main__":
    unittest.main()
