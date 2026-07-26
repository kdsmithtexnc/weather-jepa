"""Verify that PyTorch can execute and differentiate tensors on Apple MPS."""

from __future__ import annotations

import platform
import sys

import torch


def main() -> int:
    """Run a small forward and backward pass on the Apple MPS device."""
    print(f"Python executable: {sys.executable}")
    print(f"Python version: {platform.python_version()}")
    print(f"Machine architecture: {platform.machine()}")
    print(f"PyTorch version: {torch.__version__}")
    print(f"MPS built: {torch.backends.mps.is_built()}")
    print(f"MPS available: {torch.backends.mps.is_available()}")

    if not torch.backends.mps.is_built():
        print("ERROR: This PyTorch installation was not built with MPS support.")
        return 1

    if not torch.backends.mps.is_available():
        print("ERROR: Apple MPS is not available to this Python environment.")
        return 1

    device = torch.device("mps")

    x = torch.randn(
        64,
        64,
        device=device,
        requires_grad=True,
    )

    prediction = x @ x.transpose(0, 1)
    loss = prediction.square().mean()
    loss.backward()

    gradient = x.grad

    if gradient is None:
        print("ERROR: Backpropagation did not produce a gradient.")
        return 1

    if not bool(torch.isfinite(loss).item()):
        print("ERROR: The loss is not finite.")
        return 1

    if not bool(torch.isfinite(gradient).all().item()):
        print("ERROR: The gradient contains non-finite values.")
        return 1

    print(f"Selected device: {device}")
    print(f"Loss: {loss.detach().cpu().item():.6f}")
    print("Gradient finite: True")
    print("MPS smoke test: PASSED")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
