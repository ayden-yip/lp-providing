# pm_lp

AI-first Python scaffold for a market-making and liquidity research repository.

This repo is set up so humans and coding agents can move through the full development lifecycle with less ambiguity:

- plan work in `docs/plan/`
- capture durable decisions in `docs/adr/`
- keep operational knowledge in `docs/runbooks/`
- use stable tool entrypoints from `tools/`
- run fast checks through `make`

## Quick Start

```sh
cp defaults.env.example .env
make check
./tools/run_pm.sh doctor
```

## Layout

- `AGENTS.md`: repo operating manual for AI agents
- `docs/plan/`: active plan and planning conventions
- `docs/adr/`: architecture decision records
- `docs/runbooks/`: development and operations guides
- `tools/`: small shell entrypoints for checks and repo tasks
- `src/pm_lp/`: Python package and CLI
- `tests/smoke/`: fast repo-level smoke tests
- `.claude/skills/`: optional Claude-compatible agent workflows

## Lifecycle

The intended workflow is:

1. Define or refine the active plan in `docs/plan/current.md`
2. Implement the smallest useful slice
3. Run `make check`
4. Record durable decisions in `docs/adr/` when needed
5. Update runbooks when operating procedures change

## Commands

```sh
make validate      # Verify required scaffold files
make smoke         # Run smoke tests
make python-check  # Compile Python sources
make test          # Run unit tests
make check         # Full fast local validation pass
./tools/run_pm.sh  # Run the CLI
```

## Next Step

The scaffold now uses a Python-first layout with only standard-library dependencies so development can start immediately. The next step is to add real Polymarket integration and strategy modules on top of the initial public-data CLI.
