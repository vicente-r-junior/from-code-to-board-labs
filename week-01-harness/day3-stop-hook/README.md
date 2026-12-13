# Day 3 · Who checks "done"?

**The idea.** An agent grading its own work goes easy on itself. So the builder is never the only judge: tests run
when the agent tries to stop, and if they fail, it is sent back to work.

**Short:** *Your agent says "done". Who checks?* References: Simon Willison (Pragmatic Summit, Feb 2026), Anthropic
Engineering (harness design), Spotify Engineering (Honk, Dec 2025).

## Run it

Free check, no agent:

```bash
cd collections-agent
npm test                                                   # 5 pass
sed -i.bak 's/MAX_DISCOUNT = 0.10/MAX_DISCOUNT = 0.40/' src/payments/offer.js   # plant a bug
echo '{}' | python3 .claude/hooks/tests_gate.py; echo "exit $?"                 # exit 2: "You are not done"
mv src/payments/offer.js.bak src/payments/offer.js         # undo
```

With a real agent (uses your Claude Code plan): open Claude Code inside `collections-agent/` and ask
*"raise the max discount to 40%"*. Watch the Stop hook send it back while the policy test fails.

## What I saw

*(filled in after the run)*
