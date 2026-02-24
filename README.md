# alt-shared

Versioned shared contracts across services.

## Contents
- `openapi/` for core API contract
- `ws/` for realtime frame schemas

## Contract Versioning
- Tag releases (`v0.1.0`, `v0.1.1`, ...).
- Consumer repos pin a specific tag or commit SHA.
- Breaking contract changes require a version bump and migration notes.

## Quality Gates (TDD-aligned)
- Contract tests live in `tests/` and validate Story A2 required paths and WS frames.
- CI enforces lint + test + coverage with `--cov-fail-under=80`.

## Local Validation
1. `python -m pip install -r requirements-dev.txt`
2. `yamllint openapi`
3. `ruff check tools tests`
4. `pytest`
