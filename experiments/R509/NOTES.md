# R509: R507 with a baryon density that follows the electron mass

E-464, 2026-12-26. [Plan](PLAN.md), [driver](scan.py) (R507's `bbn.py` unchanged), [analysis](analyze.py), [stored runs](results.json), [check](check.py) (`python3 experiments/R509/check.py`, pure Python, ends `PASS R509`). Baseline runs are R507's, pinned by SHA-256 in results.json. Not blind. No new physics or novelty claim. Not independently reviewed. Conditional on the R507 lattice plus EFT response, as before.

Omega_b h^2 = 0.02230 (m_e,rec/m_e)^s, s = 0.6 or 1.0; m_e,rec/m_e = 1 + f d, f = 0.58 or 0.96 (quadratic field, applied to every C as a range, not solved per C), f = 1 (constant shift).

## Verdict

**The plan's fail conditions are met, narrowly. With LBT helium nothing changes in any pass list.**

1. **Frozen 1 %.** One cell passes with PDG helium: c = 0, C = 0.92, KSW, input 1.71 MeV, NACRE II, He responses zero or from eqs. 5.1, 5.2.

| s, f | s f | pull He (PDG) | pull D/H | passes |
|---|---|---|---|---|
| fixed density | 0 | -1.81 | +2.22 | no |
| 0.6, 0.58 | 0.35 | -1.80 | +2.06 | no |
| 0.6, 0.96 | 0.58 | -1.79 | +1.96 (direct run +1.93) | at the threshold |
| 1.0, 0.58 | 0.58 | -1.79 | +1.95 | at the threshold |
| 1.0, 0.96 | 0.96 | -1.78 | +1.78 | yes |

No other 1 % cell passes: not Weinberg, not c = 2/7, not C = 1.16, not PRIMAT, not inputs 1.87 to 2.49, nothing with LBT (closest: largest pull 3.4 KSW, 5.4 Weinberg at s f = 0.96).

2. **0.5 % table.** One list changes: c = 0, C = 0.58, Weinberg, PDG, PRIMAT gains input 2.49 (inputs 1.71 to 2.05 before, all four for s f >= 0.58). It is a threshold case: helium pull -1.965 at fixed density, -1.951 at s f = 0.96. All LBT lists and all other PDG lists are unchanged.

## Constant shift: allowed range of v, per cent (95 %, joint, He responses zero, s = 1.0; fixed density in brackets)

| Scenario | rates | helium | any input | all inputs |
|---|---|---|---|---|
| W | PRIMAT | LBT | -.24 +.70 (-.19 +.68) | -.15 +.37 (-.15 +.36) |
| W | NACRE II | LBT | -.31 +.68 (-.30 +.66) | -.16 +.36 (-.16 +.35) |
| W | PRIMAT | PDG | -.28 +.93 (-.21 +.76) | -.23 +.77 (-.18 +.71) |
| W | NACRE II | PDG | -.80 +1.20 (-.79 +1.02) | -.41 +.76 (-.41 +.75) |
| KSW | PRIMAT | LBT | -.41 +1.00 (-.29 +.97) | -.18 +.43 (-.18 +.43) |
| KSW | NACRE II | LBT | -.44 +.97 (-.43 +.95) | -.19 +.42 (-.19 +.42) |
| KSW | PRIMAT | PDG | -.48 +1.20 (-.35 +1.01) | -.42 +.92 (-.28 +.91) |
| KSW | NACRE II | PDG | -1.15 +1.20 (-1.12 +1.20) | -.49 +.91 (-.48 +.90) |

+-1.20 is the scan edge. s = 0.6 lies between (results.json, also D/H and helium alone). Deuterium-limited edges widen by up to 0.19 (joint, some reaching the scan edge); helium-limited edges move by at most 0.03. With He responses from eqs. 5.1, 5.2 edges differ by at most 0.044.

## How it was run

- 468 runs, 12 processes, about 11 minutes. `R498_WORK=<dir> python3 scan.py; python3 analyze.py`.
- Direct runs at s f = 0.96 (quadratic, all cells) and s = 1.0 (constant); other values linear in ln Omega_b h^2 from R507's fixed-density runs.
- 84 direct runs test the interpolation: differences at most 0.00001 in Yp and 0.006e-5 in D/H, of either sign (solver noise by appearance, not traced). That is about 0.05 to 0.1 combined error in D/H, so the two "at the threshold" rows cannot be decided by this network: a direct run at s f = 0.60 gives +1.97 (fail) against +1.93 at 0.576.

## Limits

- R507's limits apply. Central response, |a_s|^2 only; softer assumptions were not combined with the moving density. No second network. The slope is taken from published fits, not a CMB fit of this model; for c = 2/7 the changed G_N and proton mass at recombination are not treated.
- D/H theory error is unchanged (it already contains a baryon density error).
