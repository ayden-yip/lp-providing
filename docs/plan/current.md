# Current Plan

## Objective

Stand up the initial AI-first Python scaffold for market-making and liquidity research development.

## Scope

- create repo operating instructions
- define planning and decision records structure
- add fast validation and smoke entrypoints
- prepare agent-compatible scaffolding
- add a first Python CLI for public Polymarket development workflows

## Milestones

- [x] Create base directories
- [x] Add AI-first repo documentation
- [x] Add Makefile and tool wrappers
- [x] Choose Python as the primary implementation language
- [ ] Add the first Python package, CLI commands, and tests

## Risks

- Live and authenticated Polymarket integration are not wired yet
- Trading-specific safeguards will need to be extended before live integration

## Open Questions

- What is the first executable milestone after the public-data CLI: simulator, data ingestion, quoting engine, or dashboard?
- When should authenticated wallet and trading flows be added?

## Next Slice

Add the first Python package with a useful CLI surface, then layer in Polymarket-specific clients, models, and strategy modules behind the repo entrypoints.

## Validation

- `make validate`
- `make smoke`
- `make python-check`
- `make test`
- `make check`
