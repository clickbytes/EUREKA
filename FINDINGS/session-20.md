# Session 20 · Findings review

[Review report](sto-v0.3.1/findings.pdf) · [Review index](REVIEW.md) · [Baseline audit](../experiments/R201/audit/baseline-review.md) · [Evidence ledger](EVIDENCE.md)

The audit reviewed 50 linked formula targets in 10 bounded batches. The review index contains 166 evidence IDs. 62 entries link a conditional reviewed statement and 104 await mathematical adjudication in this campaign. Some evidence IDs contain additional claims beyond the reviewed portion. Each evidence ID has a result, a plan and a check script. The original structural audit covered 156 entries, 810 local links and 101 recognized commit references.

## Reviewed work

| Study | Evidence | Scope |
|---|---|---|
| [R201](../experiments/R201/RUN-001.md) | E-157 | Compactness, stress directions, phase settings, rest anchor and continuous histories |
| [R202](../experiments/R202/RUN-001.md) | E-158 | TOV integral lower bound, SI Maxwell energy, transfer calibration, entropy and shape |
| [R203](../experiments/R203/RUN-001.md) | E-159 | Foundational energy laws, reconstruction, ideal clocks and absolute continuity |
| [R204](../experiments/R204/RUN-001.md) | E-160 | Kinematic endpoint bounds, positive work, centered second moment and calibration |
| [R205](../experiments/R205/RUN-001.md) | E-161 | Lattice map slope, outward pressure bounds, scale inverse, stellar model and graph moments |
| [R206](../experiments/R206/RUN-001.md) | E-162 | Force, phase conventions, four-volume weights and scalar normalization |
| [R207](../experiments/R207/RUN-001.md) | E-163 | Trace limits, spectral supports and matched finite-range configurations |
| [R208](../experiments/R208/RUN-001.md) | E-164 | Radial inverse, source energy, rotating phase and pure-share branches |
| [R209](../experiments/R209/RUN-001.md) | E-165 | Inverse dispersion, cold/warm pressure nulls and radiation scan uncertainty |
| [R210](../experiments/R210/RUN-001.md) | E-166 | Photon marginals, recoil, ordered emission and moment reconstruction |

## Selected corrected statements

- For the original R70 regular static isotropic TOV model, a global finite ratio cap W = sup P/ε alone supplies m ≥ m_N / √(1+16W+3W²) under the no-horizon condition and regular-centre premises. The pressure-based upper bound m ≤ m_N also holds. This is a new conditional integral bound, with sharpness open. [R202/F01](../experiments/R202/F01.md) · [P023](../papers/P023/paper.pdf)
- In R199's earlier clock comparison the unknown fixed positive calibration had an attained or unattained threshold depending on the active strict bound. A related continuity question in R195 and R196 now has separate open-interval and supremum proofs. [R201/F05](../experiments/R201/F05.md)
- An acceleration cap almost everywhere alone does not imply the reachable envelope. The corrected model requires absolute continuity of proper velocity in laboratory time. A singular continuous ramp supplies a counterexample to the abbreviated assumption. [R203/F05](../experiments/R203/F05.md)
- The radial inverse now uses the correct global amplitude, and minimal independent-box contrasts have jointly attainable ratio bounds where their denominator interval excludes zero. Additional readings and coefficient restrictions can narrow that range. [R208/F01](../experiments/R208/F01.md)
- The five-point angular scan enclosure accounts for measurement errors in both estimated centers. Shared error cancels in their separation. The corrected width is min(1,2Lh+7ε/(2h²)) in its stated domain, with an explicit uniform-density control. [R209/F05](../experiments/R209/F05.md)

## Reproduction and history

The revised paper registries and sources remain in Git with their earlier revisions. Each batch contains exact controls and review records. Historical numerical results retained their original protocols and were not repeated as new research. The current report summarizes selected results, and the index specifies their mathematical scope. [Verification](sto-v0.3.1/verification.md)

Run from the root with the documented analytical environment.

~~~sh
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

The conditional mathematical findings remain subject to their physical assumptions. Scientific acceptance, novelty and observational tests require their own investigation.
