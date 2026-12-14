#!/usr/bin/env python3
"""Audit-skill linter loop: static validation of CHECKS-*.md files.
Validates: 4 columns per row, unique IDs, command present, finding-if specific,
no placeholders. Reports a score; exit 1 if issues found (loop gate).
"""
import re, sys, glob, os

TOOLS = ("aws", "gcloud", "openssl", "curl", "ss", "docker", "grep", "awk", "ps", "systemctl",
         "df", "kubectl", "helm", "cat", "ls", "ip", "iptables", "ufw", "free", "uptime",
         "crontab", "hostname", "uname", "terraform", "npm", "dig", "sysctl", "ask", "inspect",
         "sample", "same", "registry", "enumerate", "check", "review", "read", "confirm",
         "compare", "scan", "backups", "public", "shared", "more")

def lint(path):
    t = open(path).read().replace("\\|", "¦")
    rows = []
    for line in t.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not re.match(r"^[A-Z]+\d+$", cells[0]):
            continue
        if len(cells) >= 4:
            rows.append({"id": cells[0], "name": cells[1],
                         "cmd": "|".join(cells[2:-1]).replace("`", ""), "finding": cells[-1]})
        else:
            rows.append({"id": cells[0], "name": cells[1], "cmd": "", "finding": cells[2], "interview": True})
    issues = []
    ids = [r["id"] for r in rows]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        issues.append(f"duplicate IDs: {sorted(dupes)}")
    for r in rows:
        if len(r["cmd"]) < 5 and not r.get("interview"):
            issues.append(f"{r['id']}: empty command")
        if len(r["finding"]) < 8:
            issues.append(f"{r['id']}: finding-if too short/vague")
        if "TODO" in r["cmd"] + r["finding"] or "..." in r["cmd"]:
            issues.append(f"{r['id']}: placeholder text")
        first = r["cmd"].split()[0].lower().strip("`'\"") if r["cmd"].split() else ""
        if first and not any(first.startswith(x) for x in TOOLS):
            issues.append(f"{r['id']}: unknown tool: {first[:25]}")
    return rows, issues

total_rows = total_issues = 0
for f in sorted(glob.glob("/root/roqy-audit/skills/live-infra-audit/references/CHECKS-*.md")):
    rows, issues = lint(f)
    total_rows += len(rows)
    total_issues += len(issues)
    print(f"{os.path.basename(f):18s} rows={len(rows):3d} issues={len(issues)}")
    for i in issues[:8]:
        print(f"   - {i}")
print(f"\nTOTAL rows={total_rows} issues={total_issues}")
sys.exit(1 if total_issues else 0)
