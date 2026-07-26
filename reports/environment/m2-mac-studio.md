# Weather-JEPA Reference Development Environment

Generated: 2026-07-26T20:44:11.206963+00:00

## Hardware and operating system

```text
ProductName:		macOS
ProductVersion:		26.5.2
BuildVersion:		25F84

Architecture: arm64
Processor: Apple M2
Unified memory: 32 GB
```

## Python environment

| Component | Version |
|---|---:|
| Python | 3.12.13 |
| PyTorch | 2.13.0 |
| NumPy | 2.5.1 |
| Xarray | 2026.7.0 |
| Zarr | 3.2.1 |
| Dask | 2026.7.1 |
| Pandas | 3.0.5 |
| Pydantic | 2.13.4 |

## Apple acceleration

| Check | Result |
|---|---:|
| PyTorch built with MPS | True |
| MPS available | True |
| MPS integration test | Passed |

## Verified commands

```bash
python -m pip check
python -m ruff format --check .
python -m ruff check .
python -m mypy src tests
python -m pytest -vv
python scripts/check_mps.py
```

## Notes

The reference development virtual environment uses the non-hidden
`venv/` directory. A dot-prefixed `.venv/` directory was avoided
because macOS marked the editable-install `.pth` file as hidden,
preventing Python from processing the Weather-JEPA source path.
