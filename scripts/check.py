#!/usr/bin/env python3
"""Mind Meshwork local check.

Run it from anywhere in your copy:  python3 scripts/check.py

It looks for secrets and risky personal data, and for filings with a missing
header or a badly formed name. It catches common patterns only. Passing it does
not mean a file is safe, and it cannot tell whether your repo is private.

It prints the file, line and rule for each finding, never the matching text.
Exit code 1 means something must be fixed before you commit.
"""
import os
import re
import subprocess
import sys

from check_lifecycle import check_records

# Fail: these should never be committed.
BLOCK = [
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("API key", re.compile(r"\b(sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|xox[abpr]-[A-Za-z0-9-]{10,})\b")),
    ("JSON web token", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("password value", re.compile(r"""(?i)\b(password|passwd|passcode|secret|api[_ -]?key)\s*[:=]\s*(?:"(?![$<])(?:[^"\\\n]|\\.){4,}"|'(?![$<])[^'\n]{4,}'|(?![$<]|//)[^\s"'#]{6,})\s*(?:(?:#|//).*)?$""")),
]
# Warn: often personal data. Check and remove if real.
WARN = [
    ("long number (card or account?)", re.compile(r"(?<![\w.-])(?:\d[ -]?){12,19}(?![\w.-])")),
    ("US social security number format", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("phone number", re.compile(r"(?<!\d)(?:\+\d{1,3}[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?!\d)")),
]
SECRET_FILES = re.compile(r"(^|/)(\.env(\..*)?|.*\.(pem|key|p12|pfx|kdbx)|id_(rsa|ed25519)[^/]*)$")
NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md$")
HEADER = ("- item_id:", "- source:", "- filed_at:")
FILING_DIRS = ("activity/inbox/", "proposals/", "memory/entries/", "handoff/")
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
SKIP_FILES = {"LICENSE", "scripts/check.py"}
TEXT_TYPES = (".md", ".txt", ".json", ".yml", ".yaml", ".csv", ".sh", ".py", ".toml", ".ini", ".cfg")


def git_files(root):
    """Files git would commit (tracked or untracked, not ignored), or None."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-co", "--exclude-standard", "-z"],
            cwd=root, capture_output=True, check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    names = [n.decode("utf-8", "surrogateescape") for n in out.split(b"\0") if n]
    return [n for n in names if os.path.isfile(os.path.join(root, n)) or os.path.islink(os.path.join(root, n))]


def files(root):
    listed = git_files(root)
    if listed is not None:
        yield from listed
        return
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for name in list(dirs):
            if os.path.islink(os.path.join(d, name)):
                yield os.path.relpath(os.path.join(d, name), root).replace(os.sep, "/")
                dirs.remove(name)
        for n in names:
            p = os.path.relpath(os.path.join(d, n), root).replace(os.sep, "/")
            yield p


def safe_file(root, relative):
    """Do not follow links to data outside (or inside) the repo."""
    path = root
    for part in relative.split("/"):
        if part in ("", ".", ".."):
            return False
        path = os.path.join(path, part)
        if os.path.islink(path):
            return False
    return os.path.isfile(path)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fails, warns = [], []
    lifecycle_documents = {}
    for p in sorted(files(root)):
        if not safe_file(root, p):
            fails.append((p, 0, "unsafe path or symbolic link; not read"))
            continue
        if SECRET_FILES.search(p):
            fails.append((p, 0, "secret file type; remove it and rotate the secret"))
            continue
        if p in SKIP_FILES or not p.endswith(TEXT_TYPES):
            continue
        try:
            text = open(os.path.join(root, p), encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            warns.append((p, 0, "could not read as text"))
            continue
        if p.startswith("handoff/") and p.endswith(".md"):
            lifecycle_documents[p] = text
        for i, line in enumerate(text.splitlines(), 1):
            for rule, rx in BLOCK:
                if rx.search(line):
                    fails.append((p, i, rule))
            for rule, rx in WARN:
                if rx.search(line):
                    warns.append((p, i, rule))
        name = p.rsplit("/", 1)[-1]
        if p.startswith(FILING_DIRS) and p.endswith(".md") and name != "README.md":
            if not NAME.match(name):
                warns.append((p, 0, "name should be YYYY-MM-DD-<topic>.md in lower case, as the folder's README says"))
            head = text.lstrip()[:600]
            missing = [h for h in HEADER if h not in head]
            if missing:
                fails.append((p, 1, "header missing " + ", ".join(h[2:-1] for h in missing)))
    fails.extend(check_records(lifecycle_documents))
    for p, i, rule in fails:
        print(f"FIX   {p}:{i}  {rule}")
    for p, i, rule in warns:
        print(f"CHECK {p}:{i}  {rule}")
    print(f"\n{len(fails)} to fix, {len(warns)} to check.")
    print("Reminder: checks are structural only; verify privacy, pins, identity, authorization and actual delivery independently.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
