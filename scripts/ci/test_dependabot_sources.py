"""Exercise Cargo-source repair and the conditional App-authenticated push."""

import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import unittest


class DependabotSourcesTests(unittest.TestCase):
    def test_push_only_when_sources_change(self):
        workflow = (
            Path(__file__).resolve().parents[2]
            / ".github/workflows/dependabot-cargo-sources.yml"
        ).read_text()
        repair, push = re.findall(r"        run: \|\n((?:          .*\n|\n)+)", workflow)
        self.assertNotIn("actions: write", workflow)
        self.assertNotIn("gh workflow run", workflow)
        self.assertEqual(workflow.count("if: steps.sync.outputs.changed == 'true'"), 2)
        for changed in (False, True):
            with self.subTest(changed=changed), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / "trusted/scripts").mkdir(parents=True)
                (root / "trusted/scripts/generate-cargo-sources.py").write_text("pass\n")
                (root / "update").mkdir()
                bindir = root / "bin"
                bindir.mkdir()
                git = bindir / "git"
                git.write_text(
                    "#!/bin/sh\n"
                    'printf "%s\\n" "$*" >> "$CALL_LOG"\n'
                    'if [ "$*" = "-C update ls-tree HEAD -- Cargo.lock flatpak/cargo-sources.json" ]; then\n'
                    "  printf '100644 blob fixture\\n100644 blob fixture\\n'\n"
                    "fi\n"
                    'if [ "$*" = "-C update diff --quiet -- flatpak/cargo-sources.json" ]; then\n'
                    '  exit "$SOURCE_CHANGED"\n'
                    "fi\n"
                )
                git.chmod(0o755)
                log = root / "calls"
                output = root / "output"
                env = {
                    **os.environ,
                    "PATH": f"{bindir}:{os.environ['PATH']}",
                    "SOURCE_CHANGED": str(int(changed)),
                    "CALL_LOG": str(log),
                    "GITHUB_OUTPUT": str(output),
                    "TARGET_BRANCH": "dependabot/cargo/libc-0.2.190",
                }
                subprocess.run(
                    ["bash", "-e", "-o", "pipefail", "-c", textwrap.dedent(repair)],
                    cwd=root, env=env, check=True,
                )
                self.assertEqual(output.exists(), changed)
                if changed:
                    self.assertEqual(output.read_text(), "changed=true\n")
                    subprocess.run(
                        ["bash", "-e", "-c", textwrap.dedent(push)],
                        cwd=root, env=env, check=True,
                    )
                calls = log.read_text()
                self.assertEqual(
                    "push origin HEAD:refs/heads/dependabot/cargo/libc-0.2.190" in calls,
                    changed,
                )


if __name__ == "__main__":
    unittest.main()
