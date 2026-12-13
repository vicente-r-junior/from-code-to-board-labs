# From Code to Board · Labs

The hands-on code behind the **From Code to Board** shorts (YouTube + TikTok).

Every week has one topic about AI agents in real companies, told in five short videos.
When a video says *"Here's mine"*, it means: I ran this myself. This repo is where that code lives, so you can run it too.

---

## Start here: what is a harness?

An AI agent is a model plus everything around it. That "everything around it" is the **harness**.

Think of a new employee. Talent matters, but so do the onboarding guide, the checklist, the access badge and the
manager who signs off. Take those away and even a great hire makes a mess. Agents are the same.

A harness has four parts:

```text
            ┌───────────────────────── the harness ─────────────────────────┐
            │                                                               │
 task ──▶   │  GUIDES ──▶  [ the model acts ]  ──▶ SENSORS ──▶ REVIEW ──▶   │ ──▶ shipped
            │  (what to do)        ▲                (did it work?) (who      │
            │                      │                               signs?)  │
            │                    KEYS  (what it is allowed to touch)        │
            └───────────────────────────────────────────────────────────────┘
```

| Part | The question it answers | Example |
|---|---|---|
| **Guides** | What should the agent do, and never do? | a rules file, a hook that blocks a dangerous command |
| **Sensors** | Did it actually work? | tests, a linter, a second model that checks the first |
| **Keys** | What can it touch? | no production keys, read-only access, isolated environments |
| **Review** | Who signs off before it ships? | a human, or an automatic gate based on risk |

Guides act **before** the agent works. Sensors check **after**. Keys and review limit the damage when both fail.

---

## The running case: a B2B collections agent

Instead of a new toy every week, there is one agent that grows: [`collections-agent/`](collections-agent/).
A B2B company has overdue invoices; the agent drafts the message and proposes a payment plan inside a policy.
Each week adds a layer, the way you would build it for a real client: harness, evals, tools and MCP, RAG, context…

## How this repo is organized

```text
collections-agent/            the agent that grows week by week (git tags: week-01, week-02…)
week-01-harness/              one folder per week
  README.md                   the week in one page: the idea, the five days, the sources
  day1-guardrail/             one folder per day (one short = one lab)
    README.md                 the idea · how to run it · what I saw (the code lives in collections-agent/)
```

Every lab follows the same three steps:

1. **The idea** in two lines.
2. **Run it**: copy-paste commands, a few minutes on a laptop.
3. **What I saw**: the real output when I ran it. Not a polished demo.

## Weeks

| Week | Topic | What you will learn | Status |
|---|---|---|---|
| 01 | [Harness](week-01-harness/) | the four parts above, one per day, on the collections agent | labs ready, runs in progress |

## What you need

- A laptop with `git`, Python 3.11+ and Node 20+.
- For some labs, a coding agent (Claude Code, Codex, OpenCode…). Each lab says which, and how to do the same in another one.
- No paid API unless the lab says so, with the expected cost.

## Safety

- Labs only touch toy projects inside this repo. Never real databases, clouds or production systems.
- No real keys or company data, ever.
- A local hook blocks secrets and large files on every commit. Turn it on once after cloning:
  `git config core.hooksPath .githooks`

## License

MIT. Use it, copy it, teach with it. See [LICENSE](LICENSE).
