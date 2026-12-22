"""Tests for scripts/check_docs.py. Everything is made up and local: the "web" is a server on 127.0.0.1."""

import contextlib
import http.server
import io
import os
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError

from scripts import check_docs


class DocsTestCase(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def check(self, *args):
        """(exit code, output) of the command."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_docs.main([*args, str(self.root)])
        return code, out.getvalue()

    def assert_clean(self):
        code, out = self.check()
        self.assertEqual((code, out.count("ERROR")), (0, 0), out)

    def assert_problem(self, *expected):
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertEqual(out.count("ERROR"), 1, out)
        for text in expected:
            self.assertIn(text, out)


class LocalLinkTests(DocsTestCase):
    def test_valid_links(self):
        self.write("docs/other page.md", "# Other\n")
        self.write("docs/image.svg", '<svg xmlns="http://www.w3.org/2000/svg"/>')
        self.write("README.md", "\n".join([
            "# Title", "## 1. Map it — what is *alive*? `nmap -sn`", "[top](#title)",
            "[section](#1-map-it--what-is-alive-nmap--sn)", "[page](docs/other%20page.md#other)", "[folder](docs/)",
            "[from the root](/docs/image.svg)", '<img src="docs/image.svg" alt="x">', "[![nested](docs/image.svg)](docs)",
            "[reference][r]", "", '[r]: docs/image.svg "title"', "[^1]: a footnote is not a link",
            '<a id="custom"></a>', "[custom](#custom)", "[mail](mailto:someone@example.com)"]))
        self.write("docs/up.md", "[up](../README.md#title)")
        self.assert_clean()

    def test_missing_file(self):
        self.write("README.md", "# Title\n\ntext [x](missing.md) text")
        self.assert_problem("README.md:3", "missing.md")

    def test_missing_image(self):
        self.write("README.md", '<img src="missing.png">')
        self.assert_problem("README.md:1", "missing.png")

    def test_missing_anchor(self):
        self.write("other.md", "# Real heading\n")
        self.write("README.md", "[x](other.md#wrong-heading)")
        self.assert_problem("README.md:1", "wrong-heading")

    def test_wrong_case_is_an_error(self):
        # it would work on Windows and macOS, and break on GitHub
        self.write("Page.md", "# Page\n")
        self.write("README.md", "[x](page.md)")
        self.assert_problem("page.md")

    def test_link_outside_the_repository(self):
        self.write("README.md", "[x](../secret.md)")
        self.assert_problem("outside the repository")

    def test_repeated_headings(self):
        self.write("README.md", "## Setup\n## Setup\n[second](#setup-1)\n")
        self.assert_clean()
        self.write("README.md", "## Setup\n## Setup\n[which one?](#setup)\n")
        self.assert_problem("README.md:3", "2 headings")

    def test_code_is_ignored(self):
        self.write("README.md", "\n".join([
            "```bash", "# not a heading", "[x](missing.md)", "```", "~~~~", "```", "[x](missing.md)", "~~~~",
            "inline `[x](missing.md)` code"]))
        self.assert_clean()
        self.write("README.md", "```\n# In code\n```\n[x](#in-code)")
        self.assert_problem("in-code")

    def test_unclosed_code_block(self):
        self.write("README.md", "text\n```bash\nls\n")
        self.assert_problem("README.md:2", "never closed")

    def test_local_only_folders_are_skipped(self):
        for folder in ("loot", "scans", ".venv/lib"):
            self.write(f"{folder}/raw.md", "[x](missing.md)")
        self.assert_clean()


class SvgTests(DocsTestCase):
    def test_broken_svg(self):
        self.write("assets/x.svg", '<svg xmlns="http://www.w3.org/2000/svg"><rect></svg>')
        self.assert_problem("assets/x.svg", "not valid XML")

    def test_xml_that_is_not_svg(self):
        self.write("assets/x.svg", "<html/>")
        self.assert_problem("assets/x.svg", "not an SVG")


class ExternalLinkTests(DocsTestCase):
    @classmethod
    def setUpClass(cls):
        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response({"/ok": 200, "/missing": 404, "/gone": 410, "/busy": 503, "/login": 403}[self.path])
                self.end_headers()

            def log_message(self, *_args):
                pass

        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.addClassCleanup(cls.server.server_close)
        cls.addClassCleanup(cls.server.shutdown)

    def setUp(self):
        super().setUp()
        environment = mock.patch.dict(os.environ, {"no_proxy": "*", "NO_PROXY": "*"})
        environment.start()
        self.addCleanup(environment.stop)

    def test_page_that_answers(self):
        self.write("README.md", f"[x]({self.url}/ok) and <{self.url}/ok>")
        code, out = self.check("--external")
        self.assertEqual((code, "ERROR" in out, "WARNING" in out), (0, False, False), out)
        self.assertIn("1 web link", out)

    def test_page_that_does_not_exist(self):
        for page in ("missing", "gone"):
            with self.subTest(page=page):
                self.write("README.md", f"# T\n[x]({self.url}/{page})")
                code, out = self.check("--external")
                self.assertEqual(code, 1, out)
                self.assertIn("ERROR README.md:2", out)

    def test_temporary_problems_are_only_warnings(self):
        closed = "http://127.0.0.1:1/x"
        self.write("README.md", f"[a]({self.url}/busy) [b]({self.url}/login) [c]({closed})")
        code, out = self.check("--external")
        self.assertEqual((code, out.count("WARNING"), out.count("ERROR")), (0, 3, 0), out)

    def test_error_answers_are_closed(self):
        body = io.BytesIO(b"not found")
        error = HTTPError("http://x.test", 404, "Not Found", {}, body)
        with mock.patch("scripts.check_docs.urlopen", side_effect=error):
            self.assertEqual(check_docs.ask("http://x.test"), ("error", "HTTP 404"))
        self.assertTrue(body.closed)

    def test_local_check_never_uses_the_network(self):
        self.write("README.md", f"[x]({self.url}/missing)")
        with mock.patch("scripts.check_docs.urlopen", side_effect=AssertionError("no network")):
            self.assert_clean()


if __name__ == "__main__":
    unittest.main()
