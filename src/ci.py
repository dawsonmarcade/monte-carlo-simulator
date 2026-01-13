from __future__ import annotations
import numpy as np
from typing import Tuple

def normal_ci_for_proportion(phat: float, n: int, alpha: float = 0.05) -> Tuple[float, float]:
    """
    Normal approx CI for a proportion.
    Good for quick intuition; bootstrap is more robust.
    """
    if n <= 1:
        return (phat, phat)
    # 1.96 is fine for 95%; generalize roughly using inverse erf? keep simple & transparent
    z = 1.959963984540054  # ~N(0,1) 97.5% quantile
    se = (phat * (1 - phat) / n) ** 0.5
    return (max(0.0, phat - z * se), min(1.0, phat + z * se))

def bootstrap_ci_mean(samples: np.ndarray, n_boot: int = 2000, alpha: float = 0.05,
                      rng: np.random.Generator | None = None) -> Tuple[float, float]:
    """Percentile bootstrap CI for the mean."""
    if rng is None:
        rng = np.random.default_rng()
    samples = np.asarray(samples)
    n = len(samples)
    if n == 0:
        raise ValueError("Need at least one sample.")
    idx = rng.integers(0, n, size=(n_boot, n))
    boot_means = samples[idx].mean(axis=1)
    lower = float(np.quantile(boot_means, alpha / 2))
    upper = float(np.quantile(boot_means, 1 - alpha / 2))
    return lower, upper
