"""Q-DIBA trigger generator and trigger injection (arXiv:2607.11843, Sec. III).

Generator: a small convolutional autoencoder, two conv layers + a linear
projection to a latent code, then two transposed convs and a sigmoid, so
g(x) is in [0, 1]^(H x W). Channel counts and latent size are not given in the
paper; (16, 32) channels and a 64-d latent are our assumption.

Injection (Eq. 3-4 of the paper):
    T(x, g; eps) = x + eps * (2 g - 1) * (x_max - x_min),   eps = 0.02
"""
from __future__ import annotations

import torch
from torch import nn


class TriggerGenerator(nn.Module):
    def __init__(self, side: int = 16, channels: tuple[int, int] = (16, 32), latent: int = 64):
        super().__init__()
        if side % 4:
            raise ValueError("image side must be divisible by 4")
        c1, c2 = channels
        s = side // 4
        self.side = side
        self.encoder = nn.Sequential(
            nn.Conv2d(1, c1, 3, stride=2, padding=1), nn.ReLU(),
            nn.Conv2d(c1, c2, 3, stride=2, padding=1), nn.ReLU(),
            nn.Flatten(), nn.Linear(c2 * s * s, latent),
        )
        self.decoder = nn.Sequential(
            nn.Linear(latent, c2 * s * s), nn.ReLU(), nn.Unflatten(1, (c2, s, s)),
            nn.ConvTranspose2d(c2, c1, 4, stride=2, padding=1), nn.ReLU(),
            nn.ConvTranspose2d(c1, 1, 4, stride=2, padding=1), nn.Sigmoid(),
        )

    def forward(self, x_flat: torch.Tensor) -> torch.Tensor:
        """x_flat (B, side*side) -> g (B, side*side) in [0, 1]."""
        img = x_flat.reshape(-1, 1, self.side, self.side)
        return self.decoder(self.encoder(img)).reshape(x_flat.shape[0], -1)


def inject(x: torch.Tensor, g: torch.Tensor, eps: float = 0.02) -> torch.Tensor:
    """T(x, g; eps) = x + eps (2g - 1) (x_max - x_min), per sample."""
    delta = (x.max(dim=1, keepdim=True).values - x.min(dim=1, keepdim=True).values)
    return x + eps * (2 * g - 1) * delta
