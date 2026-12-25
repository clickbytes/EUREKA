# R502: the corrected paper, our inputs against the corrected bounds

E-457, 2026-12-25. [Plan](PLAN.md), check: `python3 experiments/R503/check.py`. Not blind. No new physics claim.

**Verdict: fail test triggered.** Our inputs do not give the corrected bounds within 30 %. No claim about other papers is made from this route; R503 rests on its own curves.

| 2 sigma bound on dv/v | ours | corrected (arXiv:2503.15162, eq. 2 and following text) |
|---|---|---|
| Helium | -1.14 % to +0.58 % | -0.7 % to +0.4 % |
| D/H | -0.197 % to -0.058 % | -0.07 % to -0.02 % |

The signs and the narrowing from the old deuterium bound agree. Widths differ by about 1.6 (helium) and 2.8 (deuterium).

Inputs used (PRyMordial, PRIMAT): Q slope 1.87 MeV, m_e, G_F, B_D +5.78 per ln v in all reverse rates, n + p forward as (1 + 5.78 d)^2.5 (1 + 7.69 d)^2, other rates v^0.25; observed Yp 0.245(3), D/H 2.547(25)e-5, no theory error. Helium slope +2.84, D/H -28. The R500 network gives +2.8 and -27 with nearly the same inputs.

Inputs that differ or are unknown: their lattice fits for the nucleon mass and g_A(v) were not implemented; their pionless n + p formula was replaced by the power law above; their non-linear B_D fit by a linear one; the observed values are assumed. The erratum (JHEP01(2025)033) was not opened, so any other correction in it is unknown. The lower helium limit relies on a linear slope outside the run grid.
