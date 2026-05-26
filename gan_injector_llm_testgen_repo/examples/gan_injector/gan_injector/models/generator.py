from __future__ import annotations

import torch
from torch import nn


class Generator(nn.Module):
    """A minimal generator for course-unit-test experiments."""

    def __init__(self, latent_dim: int = 16, output_dim: int = 32) -> None:
        super().__init__()
        self.latent_dim = latent_dim
        self.output_dim = output_dim
        self.net = nn.Sequential(
            nn.Linear(latent_dim, 64),
            nn.ReLU(),
            nn.Linear(64, output_dim),
            nn.Tanh(),
        )

    def forward(self, z: torch.Tensor) -> torch.Tensor:
        if z.dim() != 2:
            raise ValueError("Generator input must be a 2D tensor: [batch, latent_dim].")
        if z.shape[1] != self.latent_dim:
            raise ValueError(f"Expected latent_dim={self.latent_dim}, got {z.shape[1]}.")
        return self.net(z.float())
