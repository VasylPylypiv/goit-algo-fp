"""Monte Carlo simulation of two-dice sums with a probability comparison."""

from __future__ import annotations

import os
import random
from collections import Counter
from typing import Dict, List, Tuple

os.environ.setdefault("MPLCONFIGDIR", ".matplotlib_cache")
os.environ.setdefault("XDG_CACHE_HOME", ".cache")
os.makedirs(os.environ["MPLCONFIGDIR"], exist_ok=True)
os.makedirs(os.environ["XDG_CACHE_HOME"], exist_ok=True)

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


THEORETICAL_PROBABILITIES: Dict[int, float] = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}


def roll_two_dice() -> int:
    """Return the sum of two six-sided dice."""
    return random.randint(1, 6) + random.randint(1, 6)


def simulate_rolls(num_rolls: int, seed: int | None = None) -> Tuple[Counter[int], Dict[int, float]]:
    """Run the Monte Carlo experiment and return counts and probabilities."""
    if seed is not None:
        random.seed(seed)

    counts: Counter[int] = Counter()
    for _ in range(num_rolls):
        counts[roll_two_dice()] += 1

    probabilities = {s: counts[s] / num_rolls for s in range(2, 13)}
    return counts, probabilities


def plot_probabilities(
    simulated: Dict[int, float],
    theoretical: Dict[int, float],
    filename: str = "dice_probabilities.png",
) -> str:
    """Render a grouped bar chart for simulated vs. theoretical probabilities and save it."""
    sums: List[int] = list(range(2, 13))
    sim_values = [simulated[s] * 100 for s in sums]
    theory_values = [theoretical[s] * 100 for s in sums]

    x = range(len(sums))
    width = 0.4

    plt.figure(figsize=(9, 5))
    plt.title("Dice sum probabilities (Monte Carlo vs Analytical)")
    plt.bar([i - width / 2 for i in x], sim_values, width=width, label="Monte Carlo", color="#4C78A8")
    plt.bar([i + width / 2 for i in x], theory_values, width=width, label="Analytical", color="#F58518")
    plt.xticks(ticks=x, labels=[str(s) for s in sums])
    plt.ylabel("Probability, %")
    plt.xlabel("Sum of two dice")
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
    return filename


def print_table(
    num_rolls: int,
    counts: Counter[int],
    simulated: Dict[int, float],
    theoretical: Dict[int, float],
) -> None:
    """Pretty-print the comparison table."""
    header = f"{'Sum':>4} | {'Count':>10} | {'Monte Carlo':>12} | {'Analytical':>12} | {'Delta':>9}"
    divider = "-" * len(header)
    print(f"Number of rolls: {num_rolls}")
    print(header)
    print(divider)
    for s in range(2, 13):
        sim_prob = simulated[s] * 100
        theory_prob = theoretical[s] * 100
        diff = sim_prob - theory_prob
        print(f"{s:4d} | {counts[s]:10d} | {sim_prob:11.2f}% | {theory_prob:11.2f}% | {diff:8.2f}%")


if __name__ == "__main__":
    rolls = 200_000
    counts_result, simulated_probs = simulate_rolls(rolls, seed=42)

    print_table(rolls, counts_result, simulated_probs, THEORETICAL_PROBABILITIES)
    saved_chart = plot_probabilities(simulated_probs, THEORETICAL_PROBABILITIES)
    print(f"Chart saved to: {saved_chart}")
