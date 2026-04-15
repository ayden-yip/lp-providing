# Tools

This directory holds small, stable entrypoints that agents should prefer over ad hoc shell commands.

Current tools:

- `validate_ai_repo.sh`: verifies the AI-first scaffold is intact
- `smoke.sh`: runs fast smoke tests
- `python_check.sh`: compiles Python sources
- `python_test.sh`: runs unit tests
- `run_pm.sh`: launches the Python CLI without requiring installation

As the project grows, add stack-specific wrappers here for:

- linting
- tests
- simulation
- local runs
- release checks
