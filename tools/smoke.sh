#!/usr/bin/env bash
set -euo pipefail

./tests/smoke/repo_layout_test.sh
./tools/run_pm.sh doctor >/dev/null
printf "Smoke checks passed.\n"
