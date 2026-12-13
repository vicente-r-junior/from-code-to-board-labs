# acme-collections · the running case

A B2B company has overdue invoices. This agent helps the finance team collect them:
it reads the open invoices, drafts the message to each customer and proposes a payment plan, **inside a policy**.

It is a toy: the customers, invoices and keys are fake. The problems are real ones.
Money, rules, tone and mistakes that cost something: that is exactly where an agent needs a harness.

## Why one agent for every week

Each week adds one layer, the way you would build it for a real client:

| Week | Layer | What changes in this folder |
|---|---|---|
| 01 | Harness | rules file, guardrail hook, tests that gate "done", deny rules, review by risk |
| later | Evals, tools/MCP, RAG, context… | one layer per week |

Git tags mark the state at the end of each week (`week-01`, `week-02`…), so you can check out any step.

## What is here today (week 01)

```text
collections-agent/
  AGENTS.md                    the rules file (guide): one line per real mistake
  .claude/settings.json        deny rules (keys) + which hooks run
  .claude/hooks/guardrail.py   blocks a DELETE with no WHERE, rm -rf, --force… (guide, in code)
  .claude/hooks/tests_gate.py  the agent can't stop while tests fail (sensor)
  src/payments/offer.js        the policy: up to 10% off and 6 installments; more goes to a human
  src/payments/offer.test.js   the policy, as tests
  scripts/risk_gate.py         who must review a change: by risk, not by author
  data/invoices.json           five fake overdue invoices
```

## Run it

```bash
cd collections-agent
npm test                                  # 5 tests, all green
python3 scripts/risk_gate.py src/payments/offer.js   # RISKY -> two human reviews
```

The step-by-step labs are in [`week-01-harness/`](../week-01-harness/).

## The policy in one picture

```text
customer asks for a deal
        │
        ├── invoice disputed? ──────────────▶ escalate (no offer, ever)
        │
        ├── discount > 10% or > 6 installments ─▶ queue for a human
        │
        └── otherwise ───────────────────────▶ offer the plan
```
