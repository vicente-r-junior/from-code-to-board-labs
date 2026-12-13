# AGENTS.md — From Code to Board · Labs

Single contract for any coding agent working in this repo (Claude Code, Codex, OpenCode, Antigravity).
This file is itself a guide in the harness sense: short, specific, one line per real mistake.

## What this repo is
Public companion to the From Code to Board shorts. One folder per week (`week-NN-<topic>/`), one subfolder per day.
Each lab is the real hands-on behind a short: something the author ran himself, not a demo made to look good.

## Hard rules
1. **Public repo.** No secrets, no `.env`, no tokens, no personal data, no employer or client names or code.
2. **Everything in English** (code, READMEs, commits). Keep READMEs short and plain: B2-friendly sentences.
3. **Honest results.** "What I saw" sections describe what actually happened when the author ran it. Never invent output.
4. **Small and local.** Each lab runs on a laptop in minutes. No paid API calls unless the README says so, with the cost.
5. **Vendor-neutral.** Show the concept first; when a lab uses one agent, say how to do the same in another if possible.
6. **Toy targets only.** Labs act on toy projects inside the repo. Never on real databases, clouds or production systems.
7. **Every change updates the READMEs, in the same commit.** Add or change a lab → update its `README.md`, the week's
   `README.md` (the five-day table) and the root `README.md` (the weeks table and status). Write them to teach:
   plain words, one idea per paragraph, a diagram or table when it helps, commands that copy-paste and run.
8. **Commit author email is the GitHub noreply address** (set in the local git config). Never a personal email.

## Layout
```text
week-NN-<topic>/README.md        the week: concept map, the five days, sources
week-NN-<topic>/dayN-<slug>/     one lab: README.md (idea · run it · what I saw) + the minimum code
.githooks/pre-commit             blocks secrets and files > 2 MB (git config core.hooksPath .githooks)
```

## Sensors
- `.githooks/pre-commit`: secret patterns, sensitive filenames, big files. Run on every commit.
- Each lab with code ships its own check (a test or a script that exits non-zero on failure).
