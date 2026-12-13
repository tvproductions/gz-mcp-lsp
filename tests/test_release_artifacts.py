"""Exercise the release manifest boundary with disposable candidate files."""

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "release_artifacts.py"
COMMIT = "a" * 40
TAG = "v0.2.0"
WHEEL = "gz_mcp_lsp-0.2.0-py3-none-any.whl"
SDIST = "gz_mcp_lsp-0.2.0.tar.gz"
MANIFEST = "release-manifest.json"


class ReleaseArtifactTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        for name in (WHEEL, SDIST):
            (self.directory / name).write_bytes(name.encode())
        result = self.run_command("create")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.digest = hashlib.sha256((self.directory / MANIFEST).read_bytes()).hexdigest()

    def run_command(self, action, *args, commit=COMMIT, tag=TAG):
        return subprocess.run(
            [sys.executable, str(SCRIPT), action, str(self.directory), commit, tag, *args],
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )

    def assert_rejected(self, result, message):
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(message, result.stderr)

    def test_unchanged_artifact_set_verifies(self):
        result = self.run_command("verify", self.digest)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_commit_mismatch_is_rejected(self):
        self.assert_rejected(self.run_command("verify", self.digest, commit="b" * 40), "differs")

    def test_tag_for_different_version_is_rejected(self):
        self.assert_rejected(self.run_command("verify", self.digest, tag="v0.2.1"), "file set")

    def test_one_changed_artifact_byte_is_rejected(self):
        path = self.directory / WHEEL
        path.write_bytes(b"!" + path.read_bytes()[1:])
        self.assert_rejected(self.run_command("verify", self.digest), "differs")

    def test_extra_file_is_rejected(self):
        (self.directory / "extra.txt").write_text("extra", encoding="utf-8")
        self.assert_rejected(self.run_command("verify", self.digest), "file set")

    def test_substituted_manifest_is_rejected(self):
        path = self.directory / MANIFEST
        path.write_bytes(path.read_bytes() + b" ")
        self.assert_rejected(self.run_command("verify", self.digest), "manifest digest")

    def test_matching_published_artifact_is_skipped_and_digest_mismatch_is_rejected(self):
        import json

        with tempfile.TemporaryDirectory() as temporary:
            records = Path(temporary) / "published.json"
            wheel_digest = hashlib.sha256((self.directory / WHEEL).read_bytes()).hexdigest()
            records.write_text(json.dumps({WHEEL: wheel_digest}), encoding="utf-8")
            result = self.run_command("missing", self.digest, str(records))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.splitlines(), [SDIST])
            records.write_text(json.dumps({WHEEL: "a" * 64}), encoding="utf-8")
            self.assert_rejected(
                self.run_command("missing", self.digest, str(records)), "published digest differs"
            )
