#!/usr/bin/env bash
set -euo pipefail

python3 -m compileall src tests
printf "Python checks passed.\n"
