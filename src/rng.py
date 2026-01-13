from __future__ import annotations
import numpy as np

def make_rng(seed: int | None = None) -> np.random.Generator:
    """Create a NumPy random number generator with an optional seed.

    Args:
        seed (int | None): Seed for the random number generator. If None, a random seed is used.

    Returns:
        np.random.Generator: A NumPy random number generator instance.
    """
    return np.random.default_rng(seed)