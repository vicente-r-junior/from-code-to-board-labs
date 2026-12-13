# Day 2 · One mistake, one line

**The idea.** When the agent makes the same mistake twice, stop fixing it in the chat. Write one line in its rules
file, once. Every line in a good rules file is an old mistake.

**Short:** *One mistake. One line.* Reference: Mitchell Hashimoto (Pragmatic Engineer podcast, Feb 2026).

## Run it

1. Open [`collections-agent/AGENTS.md`](../../collections-agent/AGENTS.md). Read the five lines: each one is a mistake that happened.
2. Think of the last mistake your own agent made. Add one line to your project's `AGENTS.md` (or `CLAUDE.md`).
3. Review that file like code: it is team knowledge.

`AGENTS.md` is read by many agents (Codex, OpenCode, Cursor and others); Claude Code reads `CLAUDE.md`, which here just points to it.

## What I saw

My agent started a local server on a port I always use. One line in its rules, "never use port 8000". It never happened again.

## The catch

A rules file is a guide, and a guide can be ignored. Pair the important lines with a sensor (day 3) or a hard rule (day 4).
