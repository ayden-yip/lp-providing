# Project Lifecycle Skill

Use this skill when working inside this repository on any substantial task.

## Goal

Keep project work aligned with the repo lifecycle:

- update the active plan
- implement the smallest useful slice
- verify with repo entrypoints
- document durable decisions

## Workflow

1. Read `AGENTS.md`
2. Read `docs/plan/current.md`
3. Decide whether the task needs a plan update or ADR
4. Make the change
5. Run `make check`
6. Update docs if behavior or operating assumptions changed

## Notes

- Prefer repo entrypoints over ad hoc commands
- Preserve safe defaults for anything trading-related
- Keep handoffs explicit so another agent can continue without rediscovery
