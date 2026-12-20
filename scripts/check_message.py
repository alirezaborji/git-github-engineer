#!/usr/bin/env python3
"""Check proposed messages without echoing private content."""
import argparse
from pathlib import Path
import re
import sys

SUBJECT = re.compile(
    r"(feat|fix|refactor|docs|style|build|chore)"
    r"(?:\([a-z0-9][a-z0-9._/-]*\))?: ([a-z]+) (\S.*)"
)
CREDIT = re.compile(
    r"co[- ]?authored[- ]?by\s*:|generated\s+(?:with|by)|"
    r"\b(?:claude|anthropic|chatgpt|copilot|codex|openai|ai assistant)\b|"
    r"\b(?:written|assisted|powered|created|authored) by\b",
    re.I,
)


def check(text, pr=False):
    if not text.strip() or any(not c.isprintable() and c != '\n' for c in text):
        return 'Empty message or unsupported control characters'
    if CREDIT.search(text):
        return 'Remove attribution from the entire message'
    if pr:
        return None
    lines = text.rstrip('\n').split('\n')
    title = lines[0]
    match = SUBJECT.fullmatch(title)
    if not match or title != title.lower() or title != title.strip() or '  ' in title:
        return 'Expected lowercase type(scope): imperative description'
    if len(title) >= 72 or title.endswith('.'):
        return 'Keep the subject below 72 characters without a final period'
    verb, detail = match.groups()[1:]
    if (verb in {'added', 'adds', 'adding', 'fixed', 'fixes', 'fixing', 'updated',
                 'updates', 'updating', 'changed', 'changes', 'changing'}
            or (verb, detail) in {('update', 'code'), ('fix', 'stuff'), ('new', 'stuff')}):
        return 'Use a concrete imperative verb and outcome'
    if len(lines) > 1 and lines[1] != '':
        return 'Insert a blank line before the body'
    return None


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pr', action='store_true', help='check PR text for attribution only')
    parser.add_argument('file', type=Path)
    args = parser.parse_args()
    try:
        sys.exit(check(args.file.read_text(encoding='utf-8'), args.pr))
    except (OSError, UnicodeError):
        sys.exit('Cannot read UTF-8 message file')
