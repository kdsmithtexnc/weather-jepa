---
layout: default
title: Stage 0 Foundation Acceptance
description: Acceptance record for the Weather-JEPA repository and development foundation.
---

# RDR-0000: Stage 0 Foundation Acceptance

## Status

Accepted.

## Decision

Weather-JEPA Stage 0 is accepted as the repository and development foundation
for subsequent research work.

## Accepted capabilities

- Python 3.12 package using the `src` layout;
- editable installation through `pyproject.toml`;
- native Apple-silicon development environment;
- PyTorch MPS forward and backward execution;
- Ruff formatting and linting;
- strict mypy checking;
- unit and integration testing;
- dependency consistency checking;
- GitHub Actions continuous integration;
- local pre-commit and pre-push quality gates;
- documented reference development environment.

## Verification

The following commands pass on the reference M2 Mac Studio:

```bash
python -m pip check
python -m ruff format --check .
python -m ruff check .
python -m mypy src tests
python -m pytest -vv
python scripts/check_mps.py
```

GitHub Actions performs the portable installation and quality checks on Linux.
The MPS integration test is expected to skip on non-Apple runners and pass on
the reference Mac Studio.

## Known platform constraint

A dot-prefixed `.venv/` directory caused macOS to mark the editable-install
`.pth` file as hidden. Python consequently skipped the source-path entry.
Weather-JEPA therefore uses `venv/` for the reference macOS development
environment.

## Consequences

Stage 1 research specification may begin. No ERA5 acquisition or model training
should begin until the initial research protocol defines hypotheses, controls,
metrics, splits, compute limits, and stopping criteria.
