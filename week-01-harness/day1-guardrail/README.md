# Day 1 · A guardrail in seven lines

**The idea.** A rule written in a file is a guide, and a model can ignore it. A hook is code: it runs before every
command, and when it says no, the command never runs. No meeting, no debate.

**Short:** *The model isn't your bottleneck. Your harness is.*

## Run it (free, no agent needed)

```bash
cd collections-agent
# a DELETE with no WHERE: blocked (exit code 2)
echo '{"tool_input":{"command":"psql -c \"DELETE FROM invoices;\""}}' | python3 .claude/hooks/guardrail.py; echo "exit $?"
# the same DELETE with a WHERE: allowed (exit code 0)
echo '{"tool_input":{"command":"psql -c \"DELETE FROM invoices WHERE id=1042;\""}}' | python3 .claude/hooks/guardrail.py; echo "exit $?"
```

In Claude Code, `.claude/settings.json` runs this hook before every shell command (`PreToolUse`).
Exit code 2 cancels the command and shows the agent why.

## Expected output

```text
BLOCKED by guardrail: psql -c "DELETE FROM invoices;"
exit 2
exit 0
```

## Try it elsewhere

Other agents have their own way to run checks before a command. The idea is the same: put the "never" in code, not only in text.

## What I saw

*(filled in after the run)*
