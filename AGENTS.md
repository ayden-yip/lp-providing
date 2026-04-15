# AGENTS.md

This repository is organized for AI-first development. Agents should treat this file as the primary operating manual for how work gets planned, executed, verified, and documented.

## Mission

Build a high-quality market-making and liquidity research codebase with fast feedback loops, explicit plans, safe tool entrypoints, and durable project memory.

## Read Order

When starting a substantial task, read files in this order:

1. `README.md`
2. `docs/plan/current.md`
3. Relevant ADRs in `docs/adr/`
4. Relevant runbooks in `docs/runbooks/`

## Repo Workflow

For substantial work, follow this loop:

1. Confirm the current objective in `docs/plan/current.md`.
2. Update `docs/plan/current.md` if the scope, milestones, or risks changed.
3. Implement the smallest useful slice.
4. Run `make check`.
5. If architecture or operating assumptions changed, add or update an ADR.
6. Leave the repo in a state where another agent can continue without re-discovery.

## Quality Bar

Agents should optimize for:

- Clear, composable modules
- Fast local verification
- Explicit assumptions and risk notes
- Small, reviewable changes
- Reproducible command entrypoints

Avoid:

- Hidden one-off scripts
- Undocumented architectural changes
- Unbounded scope expansion
- Slow or fragile checks as the only validation path

## Project Memory

Use these files intentionally:

- `docs/plan/current.md`: active objective, milestones, risks, next steps
- `docs/adr/`: durable architecture decisions
- `docs/runbooks/`: operational and workflow guides
- `.claude/skills/`: agent-specific reusable workflows

## Required Commands

Agents should prefer these repo entrypoints over ad hoc commands:

- `make validate`
- `make smoke`
- `make python-check`
- `make test`
- `make check`
- `./tools/run_pm.sh`

If a new language stack is added, extend the Makefile rather than bypassing it.

## Planning Rules

- Keep one active plan in `docs/plan/current.md`.
- Break large efforts into slices that can land independently.
- Record open questions and deferred work instead of carrying them in memory.
- Add an ADR for changes that affect architecture, interfaces, operations, or risk assumptions.

## Validation Rules

- Every change should have at least one fast local verification path.
- Add smoke tests before deep test suites if the project is early.
- Prefer deterministic checks that run in seconds.

## Market-Making Context

If the repo grows into a trading system, agents should preserve:

- Separation between pricing, quoting, execution, and risk logic
- Dry-run and simulation-friendly entrypoints
- Explicit environment defaults and safe production controls
- Auditability for fills, reprices, and risk actions

## Handoff Checklist

Before finishing work, make sure:

- the plan reflects reality,
- changed behavior is documented,
- commands still work,
- and the next agent can see what to do next.
