"""Minimal causal multi-head self-attention.

Week 1 baseline implementation for the LLM study book.
This module is intentionally explicit: every reshape and mask step is
visible so that it can be compared with the tensor-shape tables in the
chapter.

It is a pedagogical baseline, not a production-optimized kernel.
"""

import torch
import torch.nn as nn


class CausalSelfAttention(nn.Module):
    """Multi-head self-attention with a causal mask."""

    def __init__(self, d_model: int, n_heads: int, bias: bool = True):
        super().__init__()
        if d_model % n_heads != 0:
            raise ValueError("d_model must be divisible by n_heads")

        self.d_model = d_model
        self.n_heads = n_heads
        self.head_dim = d_model // n_heads

        self.qkv = nn.Linear(d_model, 3 * d_model, bias=bias)
        self.out_proj = nn.Linear(d_model, d_model, bias=bias)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (B, T, d_model)
        B, T, C = x.shape

        qkv = self.qkv(x)  # (B, T, 3 * d_model)
        qkv = qkv.view(B, T, 3, self.n_heads, self.head_dim)
        qkv = qkv.permute(2, 0, 3, 1, 4)
        q, k, v = qkv.unbind(dim=0)
        # q, k, v: (B, H, T, head_dim)

        scores = q @ k.transpose(-2, -1)
        scores = scores * (self.head_dim ** -0.5)
        # scores: (B, H, T, T)

        # True means that the position is in the future and must be masked.
        future_mask = torch.triu(
            torch.ones(T, T, device=x.device, dtype=torch.bool),
            diagonal=1,
        )
        scores = scores.masked_fill(future_mask, float("-inf"))

        weights = torch.softmax(scores, dim=-1)
        y = weights @ v  # (B, H, T, head_dim)

        y = y.transpose(1, 2).contiguous()
        y = y.view(B, T, self.d_model)
        return self.out_proj(y)
