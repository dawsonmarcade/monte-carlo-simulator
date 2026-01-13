from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt

def plot_convergence(running_est: np.ndarray, true_value: float | None = None,
                     title: str = "Convergence", ylabel: str = "Estimate") -> None:
    x = np.arange(1, len(running_est) + 1)
    plt.figure()
    plt.plot(x, running_est)
    if true_value is not None:
        plt.axhline(true_value, linestyle="--")
    plt.xlabel("Number of samples")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.show()

def plot_trials_vs_estimate(trial_sizes: list[int], estimates: list[float], true_value: float | None = None,
                            title: str = "Estimate vs Trials", ylabel: str = "Estimate") -> None:
    plt.figure()
    plt.plot(trial_sizes, estimates, marker="o")
    if true_value is not None:
        plt.axhline(true_value, linestyle="--")
    plt.xscale("log")
    plt.xlabel("Trials (log scale)")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.show()
