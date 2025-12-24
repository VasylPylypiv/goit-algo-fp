# Simulating Two Dice Rolls (Task 7)

The `task7.py` program simulates 200,000 rolls of two dice using Monte Carlo, counts the sum frequencies, compares simulated probabilities to analytical ones, and builds the `dice_probabilities.png` chart.

## How it works
- Fixed `seed=42` for reproducibility.
- For each of 200,000 iterations, a sum of two dice is generated and frequencies are converted to probabilities.
- Analytical probabilities are set by the number of combinations out of 36.
- Plotting runs headless (`Agg` backend) and saves the chart to a file.

## Probability comparison

| Sum | Monte Carlo | Analytical | Delta |
| ---: | ----------: | ----------: | -----: |
| 2 | 2.79% | 2.78% | +0.01% |
| 3 | 5.54% | 5.56% | -0.01% |
| 4 | 8.35% | 8.33% | +0.01% |
| 5 | 11.12% | 11.11% | +0.01% |
| 6 | 13.91% | 13.89% | +0.02% |
| 7 | 16.50% | 16.67% | -0.17% |
| 8 | 13.94% | 13.89% | +0.05% |
| 9 | 11.17% | 11.11% | +0.06% |
| 10 | 8.28% | 8.33% | -0.06% |
| 11 | 5.62% | 5.56% | +0.06% |
| 12 | 2.79% | 2.78% | +0.01% |

The largest deviation is 0.17% (for sum 7), which matches the expected statistical noise for this sample size. This confirms the implementation is correct and Monte Carlo converges to the analytical distribution.
