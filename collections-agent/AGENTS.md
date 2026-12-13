# AGENTS.md — acme-collections

A toy B2B collections agent. All customers, invoices and keys here are fake.
Rules for any coding agent working in this folder. One line per real mistake.

- Payment rules live in `src/payments/`. Any change there needs a test next to it.
- Money is integer cents. Never floats, never strings.
- A disputed invoice never gets an offer. Escalate it.
- No production data and no database access from this repo, on purpose.
- Never read `.env`. (Also enforced in `.claude/settings.json`: a guide can be ignored, a deny rule can't.)
