# Week 01 · Harness

> Same model, better results. The difference is the harness: everything around the model that guides it and checks it.

**Status:** outline only. Topics are being confirmed; no code yet.

## The map

A harness has four parts. Each day of the week lights up one of them.

| Part | Question it answers | Kind |
|---|---|---|
| **Guides** | What should the agent do (and never do)? | before it acts (feedforward) |
| **Sensors** | Did it actually work? | after it acts (feedback) |
| **Keys** | What can the agent touch? | limits |
| **Review** | Who signs off before it ships? | gate |

Vocabulary from Birgitta Böckeler (Thoughtworks, martinfowler.com, Apr 2026): guides and sensors, computational
(a script, a test) or inferential (another model).

## The five days (planned)

| Day | Short | Lab | Part |
|---|---|---|---|
| 1 | The model isn't your bottleneck. Your harness is. | `day1-guardrail/`: a hook that blocks a `DELETE` with no `WHERE` | guides (computational) |
| 2 | One mistake. One line. | `day2-one-line/`: a rules file that grows one line per real mistake | guides |
| 3 | Your agent says "done". Who checks? | `day3-stop-hook/`: the agent can't finish while tests fail | sensors |
| 4 | Never give your agent the real keys | `day4-real-keys/`: deny rules so file tools can't read secrets | keys |
| 5 | More PRs than ever. Who reviews them? | `day5-risk-gate/`: route each change by risk, not by author | review |

Each lab folder will have: the idea in two lines, how to run it, and what I saw when I ran it.

## Case study (planned)

One real company's public harness, mapped onto the four parts. Candidate and sources to be confirmed.

## Sources

Listed per day once the topics are final. Only primary sources (talks, engineering blogs, papers), 2025–26.
