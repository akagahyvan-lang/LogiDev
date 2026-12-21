#!/usr/bin/env python3
"""Check local references and inline JavaScript syntax in static HTML pages."""

from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SCRIPT_RE = re.compile(r"<script\b([^>]*)>(.*?)</script\s*>", re.IGNORECASE | re.DOTALL)


class HTMLReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for attribute in ("href", "src"):
            value = attrs.get(attribute)
            if value:
                self.references.append(value)


def check_local_references(path, html):
    parser = HTMLReferences()
    parser.feed(html)
    failures = []

    for reference in parser.references:
        parsed = urlsplit(reference)
        if parsed.scheme or reference.startswith("//"):
            continue
        target = unquote(parsed.path)
        if not target:
            continue

        candidate = (ROOT / target.lstrip("/")) if target.startswith("/") else path.parent / target
        candidate = candidate.resolve()
        if ROOT not in candidate.parents and candidate != ROOT:
            failures.append(f"{path.relative_to(ROOT)}: reference outside repository: {reference}")
        elif not candidate.is_file():
            failures.append(f"{path.relative_to(ROOT)}: missing local resource: {reference}")

    return failures


def check_inline_scripts(path, html):
    failures = []
    for index, match in enumerate(SCRIPT_RE.finditer(html), start=1):
        attributes, script = match.groups()
        if not script.strip() or re.search(r"\bsrc\s*=", attributes, re.IGNORECASE):
            continue
        result = subprocess.run(
            ["node", "--check", "-"],
            input=script,
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            details = (result.stderr or result.stdout).strip()
            failures.append(f"{path.relative_to(ROOT)}: inline script {index} is invalid:\n{details}")
    return failures


def main():
    pages = sorted(ROOT.glob("*.html"))
    if not pages:
        print("No HTML pages found.", file=sys.stderr)
        return 1

    try:
        subprocess.run(["node", "--version"], check=True, capture_output=True, text=True)
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("Node.js is required to validate inline JavaScript.", file=sys.stderr)
        return 1

    failures = []
    for path in pages:
        html = path.read_text(encoding="utf-8")
        failures.extend(check_local_references(path, html))
        failures.extend(check_inline_scripts(path, html))

    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1

    print(f"Validated {len(pages)} HTML pages: local resources and inline JavaScript are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
