"""Integration tests for Apple Metal Performance Shaders."""

from __future__ import annotations

import pytest
import torch


def test_mps_forward_and_backward_pass() -> None:
    """MPS performs a finite forward and backward tensor operation."""
    if not torch.backends.mps.is_available():
        pytest.skip("Apple MPS is not available on this system.")

    device = torch.device("mps")

    x = torch.randn(
        32,
        32,
        device=device,
        requires_grad=True,
    )

    loss = (x @ x.transpose(0, 1)).square().mean()
    loss.backward()

    assert torch.isfinite(loss).item()
    assert x.grad is not None
    assert torch.isfinite(x.grad).all().item()
