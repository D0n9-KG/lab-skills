#!/usr/bin/env python3
"""Report lab-governance problems in a research project. Read-only.

Run from the project root. It never changes or deletes a file.
Exit code 1 when it reports something, 0 when clean.
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path.cwd()
SKIP = {".git", "node_modules", ".venv", "venv", "__pycache__", ".claude"}
ORPHAN_DAYS = 7
problems = []


def report(kind, path, why):
    problems.append(f"[{kind}] {path}: {why}")


def read(path):
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def markdown_files():
    out = {}
    for p in ROOT.rglob("*.md"):
        rel = p.relative_to(ROOT)
        if not any(part in SKIP for part in rel.parts):
            out[rel.as_posix()] = read(p)
    return out


def glob_regex(glob):
    out, i = "", 0
    while i < len(glob):
        if glob.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif glob.startswith("**", i):
            out, i = out + ".*", i + 2
        elif glob[i] == "*":
            out, i = out + "[^/]*", i + 1
        else:
            out, i = out + re.escape(glob[i]), i + 1
    return re.compile(out + r"\Z")


def file_map():
    text = read(ROOT / "docs/agents/research.md")
    m = re.search(r"^## File map\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        return None
    return [glob_regex(g) for g in re.findall(r"`([^`<>]+)`", m.group(1))]


def entry_date(rel):
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)-", Path(rel).name)
    return date(*map(int, m.groups())) if m else None


def check_file_map(files):
    patterns = file_map()
    if patterns is None:
        report("setup", "docs/agents/research.md", "no '## File map' section; run /setup-lab")
        return
    for rel in sorted(files):
        if not any(p.match(rel) for p in patterns):
            report("file-map", rel, "markdown file outside the file map")


def check_orphans(files):
    entries = [r for r in files if re.match(r"lab/notebook/[^/]+\.md\Z", r)]
    for rel in entries:
        when = entry_date(rel)
        if when is None:
            report("notebook", rel, "name must start with YYYY-MM-DD-")
            continue
        if (date.today() - when).days < ORPHAN_DAYS:
            continue
        stem = Path(rel).stem
        if not any(stem in text for other, text in files.items() if other != rel):
            report("orphan", rel, f"older than {ORPHAN_DAYS} days and cited by nothing")


def check_efforts(files):
    scratch = ROOT / ".scratch"
    if not scratch.is_dir():
        return
    for effort in sorted(p for p in scratch.iterdir() if p.is_dir() and p.name != "_archive"):
        name = f".scratch/{effort.name}"
        protocol = read(effort / "protocol.md")
        if protocol and not re.search(r"status\W+(draft|approved)", protocol, re.I):
            report("protocol", f"{name}/protocol.md", "no Status line (draft or approved)")
        issues = effort / "issues"
        tickets = sorted(issues.glob("*.md")) if issues.is_dir() else []
        done = [t for t in tickets if re.search(r"status\W+(resolved|done|closed)", read(t), re.I)]
        if tickets and len(done) == len(tickets):
            report("effort", name, "every task is resolved but the effort is not archived")


def check_links(files):
    for rel, text in files.items():
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                continue
            if not (ROOT / rel).parent.joinpath(target).resolve().exists():
                report("link", rel, f"points to {target}, which does not exist")


def last_status(section):
    lines = re.findall(r"^- \d{4}-\d\d-\d\d (\w+):(.*)$", section, re.M)
    return lines[-1] if lines else (None, "")


def ledger(files):
    text = files.get("lab/claims.md", "")
    parts = re.split(r"^## (C\d+):", text, flags=re.M)[1:]
    return {parts[i]: parts[i + 1] for i in range(0, len(parts), 2)}


def check_claims(files):
    for cid, body in ledger(files).items():
        where = f"lab/claims.md {cid}"
        status, note = last_status(body)
        if status is None:
            report("claim", where, "no dated status line")
        elif status in ("supported", "refuted"):
            if "ratified" not in note.lower():
                report("claim", where, f"{status} without the user's ratification")
            evidence = re.search(r"\*\*Evidence\*\*:(.*?)(?=\n\*\*|\n###|\Z)", body, re.S)
            if not evidence or not re.search(r"\d{4}-\d\d-\d\d-", evidence.group(1)):
                report("claim", where, f"{status} with no notebook entry as evidence")


def check_status(files):
    dates = [entry_date(r) for r in files if r.startswith("lab/notebook/")]
    dates = [d for d in dates if d]
    text = files.get("lab/STATUS.md")
    if text is None:
        if dates:
            report("status", "lab/STATUS.md", "missing while the notebook has entries")
        return
    m = re.search(r"\*\*As of\*\*:\s*(\d{4})-(\d\d)-(\d\d)", text)
    if not m:
        report("status", "lab/STATUS.md", "no '**As of**: YYYY-MM-DD' line")
    elif dates and max(dates) > date(*map(int, m.groups())):
        report("status", "lab/STATUS.md", "older than the newest notebook entry")
    for cid, body in ledger(files).items():
        status, _ = last_status(body)
        found = re.search(rf"\b{cid}\b\W+(\w+)", text)
        if not found:
            report("status", "lab/STATUS.md", f"{cid} is in the ledger but not in STATUS")
        elif status and found.group(1) != status:
            report("status", "lab/STATUS.md", f"{cid} is {found.group(1)} here, {status} in the ledger")


def main():
    files = markdown_files()
    for check in (check_file_map, check_orphans, check_efforts, check_links, check_claims, check_status):
        check(files)
    print("\n".join(problems) if problems else "lab-lint: no problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
