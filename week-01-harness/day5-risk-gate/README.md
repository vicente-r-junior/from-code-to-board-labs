# Day 5 · Review by risk, not by author

**The idea.** Agents open more pull requests than people can review. So stop asking *who* wrote the change and ask
*what* it touches. Docs: merge when CI is green. Money or the harness itself: two humans.

**Short:** *More PRs than ever. Who reviews them?* References: Spotify (Niklas Gustavsson, 2026), Stripe (Minions), Ramp (Inspect, 2026).

## Run it (free)

```bash
cd collections-agent
python3 scripts/risk_gate.py README.md               # SAFE   -> auto-merge when CI is green
python3 scripts/risk_gate.py src/payments/offer.js   # RISKY  -> two human reviews
python3 scripts/risk_gate.py src/report.js           # NORMAL -> one human review
```

The exit code (0 / 1 / 2) lets a CI pipeline branch on it. Note that `AGENTS.md` and `.claude/` count as RISKY:
changing the harness is changing the rules.

## Expected output

```text
SAFE -> auto-merge when CI is green
RISKY -> two human reviews: src/payments/offer.js
NORMAL -> one human review
```

## What I saw

*(filled in after the run)*
