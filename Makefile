SHELL := /bin/zsh
.DEFAULT_GOAL := help

.PHONY: help validate smoke test python-check check

help:
	@printf "Available targets:\n"
	@printf "  make validate  - verify required AI-first repo files exist\n"
	@printf "  make smoke     - run fast smoke tests\n"
	@printf "  make test      - run Python unit tests\n"
	@printf "  make python-check - run fast Python validation\n"
	@printf "  make check     - run the full fast validation pass\n"

validate:
	@./tools/validate_ai_repo.sh

smoke:
	@./tools/smoke.sh

test:
	@./tools/python_test.sh

python-check:
	@./tools/python_check.sh

check: validate smoke python-check test
