#!/usr/bin/env bash
set -euo pipefail

[[ -f AGENTS.md ]]
[[ -f README.md ]]
[[ -f Makefile ]]
[[ -f pyproject.toml ]]
[[ -f defaults.env.example ]]
[[ -d src/pm_lp ]]
[[ -d docs/plan ]]
[[ -d docs/adr ]]
[[ -d docs/runbooks ]]
[[ -d tools ]]
[[ -d tests/smoke ]]
[[ -d .claude/skills/project-lifecycle ]]

grep -q "docs/plan/current.md" AGENTS.md
grep -q "make check" AGENTS.md
grep -q "Python scaffold" README.md
grep -q "Current Plan" docs/plan/current.md

printf "Repo layout test passed.\n"
