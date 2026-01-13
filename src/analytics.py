from __future__ import annotations
import math

def prob_at_least_one(p_event: float, n_steps: int) -> float:
    """Analytical: 1 - (1-p)^n"""
    return 1.0 - (1.0 - p_event) ** n_steps

def expected_value_fair_die(sides: int = 6) -> float:
    return (sides + 1) / 2
