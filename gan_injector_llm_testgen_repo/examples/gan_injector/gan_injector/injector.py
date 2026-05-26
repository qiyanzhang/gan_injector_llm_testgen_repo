from __future__ import annotations

import torch


def inject_trigger(
    x: torch.Tensor,
    trigger_value: float = 1.0,
    epsilon: float = 0.3,
    mask: torch.Tensor | None = None,
) -> torch.Tensor:
    """Inject a bounded trigger into a tensor.

    The function is intentionally lightweight so that unit tests can run on CPU.
    """
    if epsilon < 0:
        raise ValueError("epsilon must be non-negative")
    if not torch.is_tensor(x):
        raise TypeError("x must be a torch.Tensor")
    if mask is None:
        mask = torch.zeros_like(x)
        if x.dim() >= 2:
            mask[..., -2:, -2:] = 1.0
        else:
            mask[...] = 1.0
    if mask.shape != x.shape:
        raise ValueError("mask shape must match x shape")
    perturbation = torch.clamp(trigger_value * mask, min=-epsilon, max=epsilon)
    return (x + perturbation).to(dtype=x.dtype)
