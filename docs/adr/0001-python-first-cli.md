# ADR 0001: Python-First CLI Foundation

## Status

Accepted

## Context

The project needs a fast path from repo scaffold to useful development tooling for Polymarket research and market-making. We want a stack that is easy for agents to extend, easy to test locally, and does not depend on immediate third-party package installation.

## Decision

Use Python as the primary implementation language for the initial project layer and build the first `pm` CLI with standard-library dependencies only.

This first layer should provide:

- repo-native command entrypoints
- public Polymarket inspection commands
- offline quote-planning helpers
- unit-testable modules for config, HTTP access, and quote logic

## Consequences

Positive:

- immediate local productivity with no package installation requirement
- simple testing through `unittest`
- easy extension toward authenticated clients, simulators, and strategy modules

Tradeoffs:

- CLI ergonomics are more basic than a Typer-based implementation
- richer formatting, typing, and HTTP ergonomics may be added later once dependency policy is clearer
