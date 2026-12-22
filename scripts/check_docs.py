#!/usr/bin/env python3
"""
Check the documentation of this repository. Standard library only. It reads the notes, it never
runs the commands written in them.

  python3 scripts/check_docs.py              local links, anchors, code blocks and SVG files (offline)
  python3 scripts/check_docs.py --external   web links (needs internet, sends no credentials)

Exit code: 0 if everything is fine, 1 if there are errors. A web page that does not exist (404, 410)
is an error. Anything that may be temporary or depend on who asks (timeout, 403, 503...) is a warning.
"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote
from urllib.request import Request, urlopen

# Folders that .gitignore keeps out of the repository
LOCAL_ONLY = {"loot", "recon", "results", "scans", "__pycache__"}

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$")
INLINE_CODE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")
LINKS = [
    re.compile(r"\]\(\s*<?((?:[^()\s<>]|\([^()\s]*\))+)>?(?:\s+[\"'(][^)]*)?\s*\)"),    # [text](target "title")
    re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*<?([^\s>]+)"),                              # [label]: target
    re.compile(r"(?:src|href)=[\"']([^\"']+)[\"']"),                                     # HTML
    re.compile(r"<(https?://[^\s>]+)>"),                                                 # <https://...>
]
HTML_ANCHOR = re.compile(r"<a\s+(?:id|name)=[\"']([^\"']+)[\"']")
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.IGNORECASE)


def slug(heading):
    """Anchor that GitHub gives to a heading."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)       # a link counts for its text
    text = re.sub(r"<[^>]+>|[*`]", "", text).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


class Page:
    """Links and anchors of a Markdown file. Whatever is inside code is ignored."""

    def __init__(self, path):
        self.links = []                     # (line number, target)
        self.headings = Counter()           # anchor without suffix -> how many headings have it
        self.anchors = set()
        self.unclosed_fence = None          # line number
        fence = ""
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            match = FENCE.match(line)
            if fence:
                # a block is closed by the same character, at least as many times, with nothing after it
                if match and match[1].startswith(fence) and not match[2].strip():
                    fence, self.unclosed_fence = "", None
                continue
            if match:
                fence, self.unclosed_fence = match[1], number
                continue
            heading = HEADING.match(line)
            if heading:
                name = slug(heading[1])
                count = self.headings[name]
                self.anchors.add(f"{name}-{count}" if count else name)
                self.headings[name] += 1
            text = INLINE_CODE.sub("", line)
            self.anchors.update(HTML_ANCHOR.findall(text))
            self.links += [(number, target) for pattern in LINKS for target in pattern.findall(text)]


def files(root, suffix):
    """Files with that suffix, without hidden and local-only folders."""
    for path in sorted(root.rglob(f"*{suffix}")):
        folders = path.relative_to(root).parts[:-1]
        if not any(name.startswith(".") or name in LOCAL_ONLY for name in folders):
            yield path


def exists_with_same_case(root, path):
    """On Windows and macOS a wrong capital letter goes unnoticed, on GitHub it breaks the link."""
    while path != root:
        if not path.parent.is_dir() or path.name not in {entry.name for entry in path.parent.iterdir()}:
            return False
        path = path.parent
    return True


def link_problem(root, pages, source, target):
    """What is wrong with a local link, or None."""
    file_part, _, anchor = target.partition("#")
    file_part = unquote(file_part)
    if file_part:
        base = root if file_part.startswith("/") else source.parent
        path = (base / file_part.lstrip("/")).resolve()
    else:
        path = source
    if path != root and root not in path.parents:
        return f"{target} is outside the repository"
    if not exists_with_same_case(root, path):
        return f"{target} does not exist"
    if anchor and path in pages:
        page, anchor = pages[path], unquote(anchor)
        if anchor not in page.anchors:
            return f"{target}: there is no heading #{anchor}"
        if page.headings[anchor] > 1:
            return f"{target} is ambiguous: {page.headings[anchor]} headings have that name"
    return None


def check_local(root):
    """Errors found without using the network, as (file, line or None, message)."""
    pages = {path: Page(path) for path in files(root, ".md")}
    for path, page in pages.items():
        if page.unclosed_fence:
            yield path, page.unclosed_fence, "code block never closed"
        for number, target in page.links:
            if not SCHEME.match(target):
                problem = link_problem(root, pages, path, target)
                if problem:
                    yield path, number, problem
    for path in files(root, ".svg"):
        try:
            tag = ET.parse(path).getroot().tag
        except ET.ParseError as exc:
            yield path, None, f"not valid XML: {exc}"
            continue
        if tag.rpartition("}")[2] != "svg":
            yield path, None, f"not an SVG: the root element is <{tag}>"


def ask(url, timeout=15):
    """("ok" | "error" | "warning", detail) for a web page, asked as an anonymous visitor."""
    try:
        with urlopen(Request(url, headers={"User-Agent": "check_docs"}), timeout=timeout) as answer:
            return "ok", str(answer.status)
    except HTTPError as exc:
        exc.close()                                      # it is also an open answer
        return "error" if exc.code in (404, 410) else "warning", f"HTTP {exc.code}"
    except (OSError, ValueError) as exc:                 # no network, timeout, malformed address
        return "warning", str(getattr(exc, "reason", exc))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check the documentation of this repository.")
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--external", action="store_true", help="check the web links instead of the local ones")
    args = parser.parse_args(argv)
    root = args.root.resolve()

    errors = 0
    if args.external:
        where = {}                                       # url -> first place where it is used
        for path in files(root, ".md"):
            for number, target in Page(path).links:
                if target.lower().startswith(("http://", "https://")):
                    where.setdefault(target.partition("#")[0], f"{path.relative_to(root)}:{number}")
        for url, place in where.items():
            outcome, detail = ask(url)
            errors += outcome == "error"
            if outcome != "ok":
                print(f"{outcome.upper()} {place}: {url} ({detail})")
        checked = f"{len(where)} web link{'' if len(where) == 1 else 's'}"
    else:
        for path, number, message in check_local(root):
            errors += 1
            print(f"ERROR {path.relative_to(root)}{f':{number}' if number else ''}: {message}")
        checked = "local links, anchors, code blocks and SVG files"
    print(f"Checked {checked}: {errors} error{'' if errors == 1 else 's'}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
