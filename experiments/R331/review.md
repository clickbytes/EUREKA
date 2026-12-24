# R331 · Independent review

2026-12-24. Reviewer of [NOTES](NOTES.md) against [PLAN](PLAN.md) and [R327 F04](../R327/NOTES.md).

**Order of work.** I derived from the order, the plan and R327 before opening the R331 notes. The order named the points to check, so the derivation was not blind. I opened arXiv:1503.04935 and viewed Fig. 3. `check.py` prints `PASS R331`. I did not reopen D'Onofrio et al. or rows E11, F3, T5.

## Derived independently (agrees with the notes)

- Traceless source, Λ = 0, flat FRW: R = 0, a ∝ η ∝ √t, t2/t1 = (a2/a1)² = (T1/T2)² for constant particle content. t ∝ M/T².
- Matter alone counts η. Proper time enters through M (Einstein's equations).
- Trace integral per comoving volume: running part ∝ √t, mass part ∝ t^{3/2}, conserved massive particles ∝ t.
- Compensator: in FRW only aφ_c enters the gravity action (signs checked). The duration ratios are kept.

## Findings

### E1 · ERROR (F02). The dominant part of Fig. 3 is a vacuum term, not plasma trace

The notes say that most of the excess "belongs to the other two terms, which involve the Higgs mass parameter and condensate", and call the plasma trace positive.

Δ3 is the zero-temperature vacuum term (paper sec. 6, eq. 6.6). Its leading piece, the first term of eq. 6.7, is ν⁴/(λT⁴). This is 4ρ_v/T⁴ for the symmetric-phase vacuum energy ρ_v = ν⁴/(4λ), measured from today's vacuum. With m_H = 125 GeV and v = 246 GeV (from memory): 0.72, 0.30, 0.06 at 160, 200, 300 GeV. This matches the Δ3 curve.

R327 F01 sets the vacuum term apart from matter. The matter trace is then Δ - Δ3, by eye:

| T / GeV | 160 | 200 | 300 |
|---|---|---|---|
| Δ | 0.70 | 0.32 | 0.11 |
| Δ - ν⁴/(λT⁴) | about -0.02 | about 0.02 | about 0.05 |

The curve Δ2 (mass parameter and condensate) is **negative**, as expected for a negative mass squared. Near the crossover the matter trace is consistent with zero at this reading precision. Its sign there is not established. The split between Δ2 and Δ3 also depends a little on the renormalization scale.

Replacement for the first bullet and the summary phrase "a small positive trace":

> Δ3 is a vacuum term, about ν⁴/(λT⁴). It is most of Δ below 200 GeV. R327 sets vacuum terms apart. The remaining matter trace Δ1 + Δ2 is of order 0.1 or less in size. Δ2 is negative. By eye the matter trace may change sign between 160 and 200 GeV; this is not established.

Consequences:
- The "size against energy" estimate (2 %, 0.3 %) applies to the total including vacuum energy, not to matter.
- The growth table needs a row: vacuum term, W ∝ ∫a³dt ∝ t^{5/2}.
- "It is monotonic" holds only if the integrand keeps one sign. It is not established for the matter trace.
- "Does not count proper time" **survives**: no part grows like t.

### G1 · GAP (F05). The B4 row of R327 F04 does not decide the case

- The three columns are not tied to D, M or U. Survives/Narrowed/Failed are defined per reading only for B1.
- "Narrowed" (trace nonzero, does not count) and "Failed" (duration has a fact while the trace vanishes) are not exclusive. A trace that does not count and vanishes at one temperature meets both.
- It was not frozen whether an idealised traceless universe may be used in this box.

Replacement for the line after the F05 table:

> B4 does not survive: the trace integral does not count proper time. Whether the box is "narrowed" or "failed" is not fully decided by the frozen table. With exactly traceless matter it is "failed" (this rests on admitting the idealisation). For the real plasma the trace is nonzero apart from possible isolated temperatures, and the row reads "narrowed".

### G2 · GAP (F05). The candidate narrowed sentence cannot be refuted

If all sectors are locally scale invariant and there is no compensator, g and Ω²g are the same physical state. A "definite duration ratio" then cannot exist. The named refuter is impossible by logic. K1 requires a sentence that is not a definition and names something that could refute it. Replacement:

> No narrowed sentence is proposed here. The obvious one (duration ratios need broken local scale invariance) follows from the meaning of the words, so it does not pass K1 as written.

### G3 · GAP (F03). Gravitational processes are not treated

The search covers Standard Model processes only. A small primordial black hole, if present and with negligible accretion, would ring and radiate at rates set by GM, nearly constant in proper time. It has T = 0, so it bears on reading M more than a heavy relic does. Graviton emission (rate of order T³/M², memory) is not constant. Add a table row:

> primordial black hole (if present; not a Standard Model process) | GM | yes while accretion is negligible | vacuum object, see B1

The statement "no Standard Model process with a constant rate was found" is correctly limited. The heavy-particle row is right; add "at rest, thermal corrections small".

### W1 · WORDING (F01, F03). Treat N² like (M/T)²

F01 gives t ∝ N². So N² is linear in t by the same gravity law. F03 calls (M/T)² "the one reading that is linear in t". Replace with:

> Readings linear in t include (M/T)², (ν/T)² and N². Each is a monotonic variable re-labelled using the Friedmann law.

This also shows why the M verdict is weak: under the R327 clock definition any monotonic variable with a known law can be re-labelled into a "clock". Say so under "Weakest step". Also, in the F01 table, write "any **instantaneous** matter-only ratio", since the cumulative count N does record expansion.

### W2 · WORDING (check.py)

Check 5 tests only powers of t. It has no vacuum row and no signs. The last assert of check 3 is an identity for the field energy and does not test the Friedmann constraint.

### OK

- F01 exact ratios with zero trace; limits (curvature anomaly, homogeneity) are listed.
- Compensator statement: correct. "Only aφ_c enters" refers to the gravity action; the traceless matter does not see a at all.
- What is observable from inside: correct that T/M needs a process involving gravity, and ν/T does not.
- Δ values at 160, 200, 300 GeV and Δ1 of about 0.08: confirmed by eye.
- F04: M is not matter; consistent with R327. Add that ν also sets the vacuum term of E1.

## Verdict per target

| Target | Verdict |
|---|---|
| F01 | accept |
| F02 | revise: E1. Main conclusion (no proper-time count) stands |
| F03 | accept with G3 and W1 |
| F04 | accept |
| F05 | D fails: agree (idealised model; R327 W4 already said this). M, U fail weakly: agree only as "weak, depends on the clock definition". "Real plasma is narrowed": agree with G1. Candidate sentence: reject (G2) |

**Weakest step.** Reading M, which turns on what counts as a clock. In F02, the sign of the matter trace near the crossover, read as a small difference of curves by eye.
