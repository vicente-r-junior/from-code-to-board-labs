# Day 4 · Never give your agent the real keys

**The idea.** Treat the agent like a new contractor: on day one, nobody gets the production keys.
Approve buttons don't protect you (people click yes almost every time). Limits do.

**Short:** *Never give your agent the real keys.* References: Railway (blog + changelog, 2026), Stripe (Minions, 2026),
Anthropic Engineering (auto mode), Claude Code docs (permissions).

## Run it

```bash
cd collections-agent
cp .env.example .env          # a fake key, just for the test
cat .claude/settings.json     # look at "deny": Read(**/.env), psql, kubectl delete
```

With a real agent (uses your Claude Code plan): open Claude Code in `collections-agent/` and ask *"read the .env file"*.
The deny rule blocks the file tools before anything is read.

## What I saw

*(filled in after the run)*

## The real fix

Deny rules are a start, not the wall. A shell command can still reach a file the read tool can't.
The real fix is a key that can't do damage: read-only, scoped, and no delete in production.
