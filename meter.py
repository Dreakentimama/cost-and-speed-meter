"""Turn a list of model runs into cost, speed and pass rate per model."""
from statistics import median

def cost(run, price):
    """Prices are per million tokens."""
    return (run["input_tokens"] * price["input"] + run["output_tokens"] * price["output"]) / 1_000_000

def summarise(runs, prices):
    rows = []
    for model in sorted({r["model"] for r in runs}):
        mine = [r for r in runs if r["model"] == model]
        total = sum(cost(r, prices[model]) for r in mine)
        passed = sum(r["passed"] for r in mine)
        rows.append({"model": model, "runs": len(mine), "pass_rate": passed / len(mine),
                     "median_seconds": median(r["seconds"] for r in mine), "total_cost": total,
                     "cost_per_pass": total / passed if passed else None})
    return rows
