from __future__ import annotations
import numpy as np

def estimate_probability(samples: np.ndarray) -> float:
    """samples is boolean or 0/1. Returns mean."""
    return float(np.mean(samples))

def estimate_expected_value(samples: np.ndarray) -> float:
    return float(np.mean(samples))

def running_mean(samples: np.ndarray) -> np.ndarray:
    """Running mean for convergence plots."""
    samples = samples.astype(float)
    return np.cumsum(samples) / np.arange(1, len(samples) + 1)
