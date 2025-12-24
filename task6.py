"""Food selection using greedy heuristic and dynamic programming."""

from __future__ import annotations

from typing import Dict, List


items: Dict[str, Dict[str, int]] = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(menu: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    """
    Pick items by the best calories-to-cost ratio until the budget is exhausted.

    This heuristic is fast but not guaranteed to be optimal for all inputs.
    """
    if budget <= 0:
        return []

    ranked = sorted(
        menu.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True,
    )

    chosen: List[str] = []
    remaining = budget
    for name, info in ranked:
        if info["cost"] <= remaining:
            chosen.append(name)
            remaining -= info["cost"]
    return chosen


def dynamic_programming(menu: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    """
    Solve the 0/1 knapsack variant to maximize calories within the budget.

    Returns the list of item names that form an optimal solution.
    """
    if budget <= 0 or not menu:
        return []

    names = list(menu.keys())
    costs = [menu[name]["cost"] for name in names]
    calories = [menu[name]["calories"] for name in names]
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = costs[i - 1]
        cal = calories[i - 1]
        for money in range(budget + 1):
            dp[i][money] = dp[i - 1][money]
            if cost <= money:
                dp[i][money] = max(dp[i][money], dp[i - 1][money - cost] + cal)

    selected: List[str] = []
    money = budget
    for i in range(n, 0, -1):
        if dp[i][money] != dp[i - 1][money]:
            selected.append(names[i - 1])
            money -= costs[i - 1]

    selected.reverse()
    return selected


if __name__ == "__main__":
    budget_amount = 100
    print("Budget:", budget_amount)

    def describe(selection: List[str]) -> str:
        total_cost = sum(items[name]["cost"] for name in selection)
        total_calories = sum(items[name]["calories"] for name in selection)
        return f"{selection} | cost={total_cost}, calories={total_calories}"

    greedy_choice = greedy_algorithm(items, budget_amount)
    dp_choice = dynamic_programming(items, budget_amount)

    print("Greedy selection:", describe(greedy_choice))
    print("Dynamic programming selection:", describe(dp_choice))
