#!/usr/bin/env python3
"""R615: how many tasks a fair run of the method benchmark H1 needs.

Smallest useful improvement, fixed in PLAN.md before this computation:
from 50 % to 75 % of tasks correct, two-sided 5 % test, 80 % power.
Pure standard library. Exact binomial sums, no simulation.
"""
from fractions import Fraction
from math import comb, sqrt, ceil
from statistics import NormalDist
import sys

P1, P2, ALPHA, POWER, RULE = Fraction(1, 2), Fraction(3, 4), 0.05, 0.80, 20
za, zb = NormalDist().inv_cdf(1 - ALPHA / 2), NormalDist().inv_cdf(POWER)
ok = True


def check(name, cond, shown):
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'} {name}: {shown}")


def binom_tail(n, p, k):
    """P(X >= k), X ~ Bin(n, p), exact."""
    return sum(comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(k, n + 1))


# 1. Two independent groups, normal approximation (pooled under the null).
p1, p2 = float(P1), float(P2)
pb = (p1 + p2) / 2
n_ind = (za * sqrt(2 * pb * (1 - pb)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p2 - p1) ** 2
check("independent groups, tasks per arm", ceil(n_ind) == 58, f"{n_ind:.2f} -> {ceil(n_ind)}")

# 2. Paired design, the two arms independent within a task (McNemar, Connor 1987).
psi = p1 * (1 - p2) + p2 * (1 - p1)          # probability that a pair is discordant
delta = p2 - p1
n_pair = (za * sqrt(psi) + zb * sqrt(psi - delta**2)) ** 2 / delta**2
check("paired, independent arms, tasks", ceil(n_pair) == 61, f"{n_pair:.2f} -> {ceil(n_pair)}")

# 3. Paired design, most favourable case: the graph arm never loses a task the
#    direct arm wins. Then discordant pairs occur with probability 1/4 and all
#    point one way. Exact sign test: k one-sided discordant pairs have two-sided
#    p = 2 * (1/2)^k, so k >= 6 is needed for p <= 0.05.
k_min = next(k for k in range(1, 50) if 2 * Fraction(1, 2) ** k <= Fraction(1, 20))
check("discordant pairs needed for p <= 0.05", k_min == 6, k_min)
n_best = next(n for n in range(k_min, 400) if binom_tail(n, Fraction(1, 4), k_min) >= Fraction(4, 5))
check("paired, most favourable case, tasks (exact)", n_best == 31, n_best)
check("power one task short is below 80 %", binom_tail(n_best - 1, Fraction(1, 4), k_min) < Fraction(4, 5),
      f"{float(binom_tail(n_best - 1, Fraction(1, 4), k_min)):.4f}")

# 4. The rule of the plan.
least = min(ceil(n_ind), ceil(n_pair), n_best)
check("least count over the three designs exceeds the rule of 20", least > RULE, f"{least} > {RULE}")

# 5. What 20 paired tasks could detect in the most favourable case: power at 20.
pw20 = float(binom_tail(20, Fraction(1, 4), k_min))
check("power with 20 paired tasks, most favourable case, is below 50 %", pw20 < 0.5, f"{pw20:.4f}")

# Negative control: a much larger improvement (50 % to 95 %) would pass the rule.
n_big = next(n for n in range(k_min, 400) if binom_tail(n, Fraction(9, 20), k_min) >= Fraction(4, 5))
check("negative control: 50 % to 95 % needs at most 20 paired tasks", n_big <= RULE, n_big)

print("PASS R615" if ok else "FAIL R615")
sys.exit(0 if ok else 1)
