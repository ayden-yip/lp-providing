# Development Lifecycle

This runbook defines the expected path from idea to shipped change.

## 1. Intake

- restate the objective
- identify scope boundaries
- capture assumptions and risks in `docs/plan/current.md`

## 2. Design

- decide whether the change needs a short plan update or an ADR
- identify the smallest shippable slice
- define the validation path before implementation

## 3. Implementation

- prefer small, testable modules
- route common actions through `tools/` and `make`
- preserve dry-run and simulation paths for trading-related code

## 4. Verification

- run `make check`
- add or update smoke tests for newly introduced workflows
- document any residual risk explicitly

## 5. Review

- summarize changed behavior
- note open questions and follow-up work
- ensure docs match the code path that now exists

## 6. Release Readiness

- confirm environment defaults are safe
- confirm live-order or production flags default to off
- confirm rollback or disable paths are documented
