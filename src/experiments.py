from __future__ import annotations
import numpy as np

def coin_flips(n: int, p: float = 0.5, rng: np.random.Generator | None = None) -> np.ndarray:
    """Return boolean array : True = heads."""
    if rng is None:
        rng = np.random.default_rng()
    return rng.random(n) < p


def die_rolls (n: int, sides: int = 6, rng: np.random.Generator | None = None) -> np.ndarray:
    """ Return integer array of die rolls in [1, sides]"""
    if rng is None:
        rng = np.random.default_rng()
    return rng.integers(1, sides + 1, size=n)

def atleast_one_event(n_trials: int, n_steps: int, event_prob: float,
                      rng: np.random.Generator | None = None) -> np.ndarray:
    """
    Each trial has n_steps Bernoulli(event_prob). Returns boolean per trial:
    True if event happens at least once.
    """
    if rng is None:
        rng = np.random.default_rng()
    # shape: (n_trials, n_steps)
    events = rng.random((n_trials, n_steps)) < event_prob
    return events.any(axis=1)