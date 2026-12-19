#!/usr/bin/env python3
"""Fail if a public page leaks an identifier, an email or a tuning value.

Checks, on README.md, CHANGELOG.md, docs/ and the diagram SVGs:
  ids     17 to 20 digit numbers (Discord-style ids)                    everywhere
  emails  anything shaped like an email address                         everywhere
  values  a number followed by a time or rate unit (ms, s, sec, min,
          minute, h, hr, hour, day, week, %)                            current pages only
  links   every v2 CHANGELOG entry links a page under docs/

ISO dates (2026-12-11), versions (v2.9) and image width="100%" are allowed. The v1 archive is exempt from
the values rule only: it is published history and stays as it was.
Standard library only. Exit 0 = clean.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDS = re.compile(r"(?<![\w.-])\d{17,20}(?![\w-])")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")
VALUE = re.compile(r"(?<![\w.-])\d+(?:\.\d+)?\s*(?:ms|s|secs?|seconds?|mins?|minutes?|h|hrs?|hours?|days?|weeks?|%)(?![\w])", re.I)
ALLOW = (re.compile(r"\b\d{4}-\d{2}-\d{2}\b"), re.compile(r"\bv\d+(?:\.\d+)+\b"),
         re.compile(r'width="100%"'))

def files():
    yield ROOT / "README.md"
    yield ROOT / "CHANGELOG.md"
    yield from sorted((ROOT / "docs").rglob("*.md"))
    yield from sorted((ROOT / "assets" / "diagrams").glob("*.svg"))

def strip_allowed(line):
    for rx in ALLOW:
        line = rx.sub(" ", line)
    return line

problems = []
for f in files():
    rel = f.relative_to(ROOT).as_posix()
    archive = rel.startswith("docs/v1/") or rel.startswith("assets/diagrams/v1/")
    for n, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        line = strip_allowed(raw)
        for rx, what, skip in ((IDS, "id", False), (EMAIL, "email", False), (VALUE, "value", archive)):
            if skip:
                continue
            for m in rx.finditer(line):
                problems.append(f"{rel}:{n}: {what}: {m.group(0)!r}")

# Every v2 CHANGELOG entry links a doc. v2 entries are the dated ones above "## v1 history".
log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").split("## v1 history")[0]
for block in re.split(r"(?m)^## ", log)[1:]:
    head = block.splitlines()[0]
    if head.startswith("Unreleased"):
        continue
    if not re.search(r"\]\(docs/[^)]+\)", block):
        problems.append(f"CHANGELOG.md: entry '{head}' links no doc")

for p in problems:
    print(p)
print(f"leak check: {len(problems)} problem(s)")
sys.exit(1 if problems else 0)
