"""Checks on this repository: what Git may publish, where exam facts are stated and the write-up index."""

import os
import re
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


class PublishedProjectsTests(unittest.TestCase):
    """EN-06: my tools are public, so a note must link them instead of calling them unpublished."""

    def test_no_note_calls_a_project_unpublished(self):
        for path in sorted(ROOT.rglob("*.md")):
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                self.assertNotRegex(path.read_text("utf-8"), r"(?i)\(not published yet\)|is not published yet")


class ExamFactsTests(unittest.TestCase):
    """Exam numbers live in exam-facts.md only, each with its source."""

    NUMBERS = re.compile(r"\b48[ -]?h(our)?|\b\d+ questions\b|\b70 ?%|\((35|25|15) ?%\)|\|\s*(35|25|15) ?%|open[ -]book",
                         re.IGNORECASE)

    def test_numbers_are_stated_in_one_page_only(self):
        found = [f"{path.relative_to(ROOT)}:{number}: {line.strip()[:80]}"
                 for path in sorted(ROOT.rglob("*.md")) if path.name != "exam-facts.md"
                 for number, line in enumerate(path.read_text("utf-8").splitlines(), 1) if self.NUMBERS.search(line)]
        self.assertEqual(found, [])

    def test_every_fact_has_a_source_and_a_date(self):
        text = (ROOT / "exam-facts.md").read_text("utf-8")
        self.assertRegex(text, r"Last checked: \d{4}-\d{2}-\d{2}")
        rows = [line for line in text.splitlines() if line.startswith("| ") and not line.startswith("| Fact")]
        self.assertGreaterEqual(len(rows), 7)
        for row in rows:
            with self.subTest(row=row[:60]):
                self.assertRegex(row, r"\]\(https://ine\.com/")


class WriteupIndexTests(unittest.TestCase):
    """The index must say what is really in the folder: no promised write-ups, no forgotten ones."""

    def test_index_matches_the_folder(self):
        folder = ROOT / "writeups"
        published = {path.name for path in folder.glob("*.md")} - {"README.md", "TEMPLATE.md"}
        index = (folder / "README.md").read_text("utf-8")
        linked = set(re.findall(r"\]\(([\w.-]+\.md)\)", index)) - {"TEMPLATE.md"}
        self.assertEqual(linked, published)
        self.assertEqual("No write-ups published yet" in index, not published)


if __name__ == "__main__":
    unittest.main()
