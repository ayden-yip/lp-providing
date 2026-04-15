#!/usr/bin/env bash
set -euo pipefail

required_files=(
  "AGENTS.md"
  "README.md"
  "Makefile"
  "pyproject.toml"
  "defaults.env.example"
  "docs/plan/current.md"
  "docs/adr/README.md"
  "docs/runbooks/development-lifecycle.md"
  "tools/README.md"
  "tools/smoke.sh"
  "tools/python_check.sh"
  "tools/python_test.sh"
  "tools/run_pm.sh"
  "src/pm_lp/cli.py"
  "src/pm_lp/config.py"
  "src/pm_lp/polymarket.py"
  "src/pm_lp/quote.py"
  "tests/cli_test.py"
  "tests/config_test.py"
  "tests/quote_test.py"
  "tests/smoke/repo_layout_test.sh"
  ".claude/skills/project-lifecycle/SKILL.md"
)

missing=0

for path in "${required_files[@]}"; do
  if [[ ! -e "$path" ]]; then
    printf "Missing required path: %s\n" "$path" >&2
    missing=1
  fi
done

if [[ "$missing" -ne 0 ]]; then
  exit 1
fi

printf "AI-first repo scaffold looks complete.\n"
