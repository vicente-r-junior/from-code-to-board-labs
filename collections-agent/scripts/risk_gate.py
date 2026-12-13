#!/usr/bin/env python3
"""Review by risk, not by author.

Reads the files a change touches and says who must review it:
  RISKY  -> touches money or the harness itself: two humans
  SAFE   -> docs only: auto-merge when CI is green
  NORMAL -> anything else: one human
Usage: python3 scripts/risk_gate.py [file ...]   (no args = files changed vs main)
Exit code: 0 SAFE, 1 NORMAL, 2 RISKY (so CI can branch on it).
"""
import fnmatch, subprocess, sys

RISKY = ["src/payments/*", "*migrations/*", "AGENTS.md", ".claude/settings.json", ".claude/hooks/*"]
SAFE = ["*.md", "docs/*"]

files = sys.argv[1:] or subprocess.run(["git", "diff", "--name-only", "main...HEAD"],
                                       capture_output=True, text=True).stdout.split()
hit = lambda f, pats: any(fnmatch.fnmatch(f, p) for p in pats)
risky = [f for f in files if hit(f, RISKY)]
if risky:
    print("RISKY -> two human reviews:", ", ".join(risky)); sys.exit(2)
if files and all(hit(f, SAFE) for f in files):
    print("SAFE -> auto-merge when CI is green"); sys.exit(0)
print("NORMAL -> one human review"); sys.exit(1)
