from __future__ import annotations

import torch
from torch import nn


class Discriminator(nn.Module):
    """A minimal discriminator for course-unit-test experiments."""

    def __init__(self, input_dim: int = 32) -> None:
        super().__init__()
        self.input_dim = input_dim
        self.net = nn.Sequential(
            nn.Linear(input_dim, 32),
            nn.LeakyReLU(0.2),
            nn.Linear(32, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if x.dim() != 2:
            raise ValueError("Discriminator input must be a 2D tensor: [batch, input_dim].")
        if x.shape[1] != self.input_dim:
            raise ValueError(f"Expected input_dim={self.input_dim}, got {x.shape[1]}.")
        return self.net(x.float())
