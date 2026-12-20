"""
AI Hallucination Benchmark - analysis script.

Usage:
  python analyze.py --init      # creates responses.csv from questions_v2.csv
  (fill tool_a_response, tool_b_response, then grade a_correct / b_correct = 1 or 0)
  python analyze.py             # runs the statistics, writes results.png and summary.txt
"""
import sys, math
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

TOOL_A = "ChatGPT"
TOOL_B = "Gemini"

def wilson(k, n, conf=0.95):
    """Wilson score interval for a proportion."""
    z = stats.norm.ppf(1 - (1 - conf) / 2)
    p = k / n
    denom = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)

def two_prop_ztest(k1, n1, k2, n2):
    """Pooled two-proportion z-test (two-sided), H0: p1 = p2."""
    p1, p2 = k1 / n1, k2 / n2
    p = (k1 + k2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se if se > 0 else 0.0
    return z, 2 * (1 - stats.norm.cdf(abs(z)))

def main():
    if "--init" in sys.argv:
        q = pd.read_csv("questions_v2.csv")
        for c in ["tool_a_response", "tool_b_response", "a_correct", "b_correct", "grader_notes"]:
            q[c] = ""
        q.to_csv("responses.csv", index=False)
        print("responses.csv created. Fill it in, then run: python analyze.py")
        return

    df = pd.read_csv("responses.csv")
    df = df.dropna(subset=["a_correct", "b_correct"])
    n = len(df)
    a_err = int((df.a_correct == 0).sum())
    b_err = int((df.b_correct == 0).sum())
    out = []
    out.append(f"Questions graded: {n}\n")

    # Error proportions (hallucination rate) with Wilson 95% CIs
    res = {}
    for name, k in [(TOOL_A, a_err), (TOOL_B, b_err)]:
        lo, hi = wilson(k, n)
        res[name] = (k / n, lo, hi)
        out.append(f"{name}: errors={k}/{n}  p={k/n:.3f}  95% Wilson CI=({lo:.3f}, {hi:.3f})")

    # Two-proportion z-test (the test required by the brief)
    z, p = two_prop_ztest(a_err, n, b_err, n)
    diff = a_err / n - b_err / n
    se = math.sqrt((a_err/n)*(1-a_err/n)/n + (b_err/n)*(1-b_err/n)/n)
    out.append(f"\nTwo-proportion z-test: z={z:.3f}, p-value={p:.4f}")
    out.append(f"Difference in error rate (A-B) = {diff:.3f}, 95% CI=({diff-1.96*se:.3f}, {diff+1.96*se:.3f})")
    out.append("Decision at alpha=0.05: " + ("reject H0 (rates differ)" if p < 0.05 else "fail to reject H0 (no significant difference)"))

    # Check z-test conditions
    if min(a_err, b_err, n - a_err, n - b_err) < 10:
        out.append("WARNING: some cell counts < 10, normal approximation is weak. Use Fisher's exact test result below.")
    table = [[a_err, n - a_err], [b_err, n - b_err]]
    odds, p_f = stats.fisher_exact(table)
    out.append(f"Fisher exact test p-value={p_f:.4f}")

    # Bonus: same 100 questions were given to both tools => paired data => McNemar
    a_only = int(((df.a_correct == 0) & (df.b_correct == 1)).sum())
    b_only = int(((df.a_correct == 1) & (df.b_correct == 0)).sum())
    if a_only + b_only > 0:
        p_m = stats.binomtest(a_only, a_only + b_only, 0.5).pvalue
        out.append(f"\nMcNemar exact test (paired): A-wrong-only={a_only}, B-wrong-only={b_only}, p={p_m:.4f}")

    # Per-category breakdown
    out.append("\nError rate by category:")
    cat = df.groupby("category").agg(
        n=("id", "count"),
        a_err=("a_correct", lambda s: int((s == 0).sum())),
        b_err=("b_correct", lambda s: int((s == 0).sum())))
    out.append(cat.to_string())

    text = "\n".join(out)
    print(text)
    open("summary.txt", "w").write(text)

    # Chart with error bars
    names = list(res)
    ps = [res[x][0] for x in names]
    err = [[max(0.0, res[x][0] - res[x][1]) for x in names], [res[x][2] - res[x][0] for x in names]]
    plt.figure(figsize=(5, 4))
    plt.bar(names, ps, yerr=err, capsize=8, color=["#4C72B0", "#DD8452"])
    plt.ylabel("Error proportion (hallucination rate)")
    plt.title(f"Factual error rate, n={n} (95% Wilson CI)")
    plt.tight_layout()
    plt.savefig("results.png", dpi=150)

if __name__ == "__main__":
    main()
