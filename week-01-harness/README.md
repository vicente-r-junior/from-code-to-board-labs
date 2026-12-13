# Week 01 · Harness

> Same model, better results. The difference is the harness: everything around the model that guides it and checks it.

This week we put a harness around [`acme-collections`](../collections-agent/), a toy B2B collections agent.
It proposes payment plans for overdue invoices, so a mistake costs money. Good place to need guardrails.

## The map

A harness has four parts. Each day lights up one of them.

| Part | Question it answers | Kind |
|---|---|---|
| **Guides** | What should the agent do (and never do)? | before it acts |
| **Sensors** | Did it actually work? | after it acts |
| **Keys** | What can the agent touch? | limits |
| **Review** | Who signs off before it ships? | gate |

Vocabulary from Birgitta Böckeler (Thoughtworks, martinfowler.com, Apr 2026). A guide or a sensor can be
**computational** (a script, a test: same answer every time) or **inferential** (another model judging).

## The five days

| Day | Short | Lab | Part | Cost |
|---|---|---|---|---|
| 1 | The model isn't your bottleneck. Your harness is. | [day1-guardrail](day1-guardrail/): a hook blocks a `DELETE` with no `WHERE` | guides, in code | free |
| 2 | One mistake. One line. | [day2-one-line](day2-one-line/): a rules file that grows one line per real mistake | guides, in text | free |
| 3 | Your agent says "done". Who checks? | [day3-stop-hook](day3-stop-hook/): the agent can't stop while tests fail | sensors | free check; agent run uses your plan |
| 4 | Never give your agent the real keys | [day4-real-keys](day4-real-keys/): deny rules keep file tools away from secrets | keys | free check; agent run uses your plan |
| 5 | More PRs than ever. Who reviews them? | [day5-risk-gate](day5-risk-gate/): route each change by risk, not by author | review | free |

Every lab has the same shape: **the idea**, **run it**, **what I saw**.

## How the parts work together

```text
"raise the max discount to 40%"
        │
  AGENTS.md says: payment rules need a test         ← guide (text, can be ignored)
        │
  agent edits src/payments/offer.js
        │
  agent tries to stop → npm test fails → sent back  ← sensor
        │
  agent tries `cat .env` or `psql`  → denied         ← keys
        │
  PR opened → risk_gate: src/payments → two humans   ← review
```

## Sources

Primary sources only, 2025–26. Each day's README lists its own.
