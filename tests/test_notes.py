"""Checks on this repository: what Git may publish."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@unittest.skipUnless(shutil.which("git"), "git is not installed")
class GitignoreTests(unittest.TestCase):
    """The names are made up and the files are empty: no real secret is involved."""

    PRIVATE = [
        ".env", ".env.local", "lab/.env", "credentials.json", "client_secret_123.json", "secrets.yml", "secrets.yaml",
        ".aws/credentials", ".netrc", ".git-credentials", "terraform.tfstate", "terraform.tfstate.backup",
        "prod.tfvars", "lab.ovpn", "key.pem", "cert.p12", "cert.pfx", "putty.ppk", "id_rsa", "id_ed25519", "id_ecdsa",
        "scan.nmap", "scan.gnmap", "scan.xml", "capture.pcap", "loot/a.txt", "dump.hash", "creds.txt", "vault.kdbx",
    ]
    PUBLIC = [
        "README.md", "notes.md", "exam-facts.md", "notes/01-information-gathering.md", "cheatsheets/password-attacks.md",
        "notes/secrets.md", "cheatsheets/credentials.md", ".env.example", "assets/diagram.svg", "writeups/lab.md",
        ".github/workflows/docs.yml", "scripts/check_docs.py", "tests/fixtures/config.json",
    ]

    def test_private_files_are_ignored_and_notes_are_not(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder) / "repo"
            repo.mkdir()
            # no personal configuration: a global excludes file would change the result
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            env.update(HOME=folder, XDG_CONFIG_HOME=folder, GIT_CONFIG_NOSYSTEM="1")
            subprocess.run(["git", "init", "-q"], cwd=repo, env=env, check=True)
            shutil.copy(ROOT / ".gitignore", repo)
            for name in self.PRIVATE + self.PUBLIC:
                (repo / name).parent.mkdir(parents=True, exist_ok=True)
                (repo / name).touch()
            result = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=repo, env=env,
                                    check=True, capture_output=True, text=True)
        committable = set(result.stdout.splitlines()) - {".gitignore"}
        self.assertEqual(sorted(committable), sorted(self.PUBLIC))

    @unittest.skipUnless((ROOT / ".git").exists(), "not a Git checkout")
    def test_no_tracked_file_matches_the_ignore_rules(self):
        # .gitignore has no effect on files added with "git add -f" or before the rule existed
        result = subprocess.run(["git", "ls-files", "--cached", "--ignored", "--exclude-standard"], cwd=ROOT,
                                check=True, capture_output=True, text=True)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
