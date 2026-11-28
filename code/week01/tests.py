"""Shape and causality tests for the Week 1 Transformer block.

Run with:
    python tests.py
"""

import torch

from transformer_block import TransformerBlock


def main() -> None:
    torch.manual_seed(7)

    B, T, d_model, n_heads = 2, 16, 128, 4
    d_ff = 4 * d_model

    block = TransformerBlock(d_model, n_heads, d_ff)
    x = torch.randn(B, T, d_model)

    y = block(x)
    assert y.shape == (B, T, d_model)
    assert torch.isfinite(y).all()

    # Causality test: changing future tokens must not change earlier outputs.
    block.eval()
    x_1 = torch.randn(1, T, d_model)
    x_2 = x_1.clone()
    x_2[:, 10:, :] += 10.0

    with torch.no_grad():
        y_1 = block(x_1)
        y_2 = block(x_2)

    # Outputs at positions 0..9 cannot depend on inputs at 10..T-1.
    assert torch.allclose(y_1[:, :10, :], y_2[:, :10, :], atol=1e-5)

    n_params = sum(p.numel() for p in block.parameters())
    print("Output shape:", tuple(y.shape))
    print("Block parameters:", n_params)
    print("Causality test passed")


if __name__ == "__main__":
    main()
