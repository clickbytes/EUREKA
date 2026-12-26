# Independent review · R553

Reviewed the revised R553 notes at EUREKA `850e1e7` against AX1–AX5 in the frozen plan at `fe588473b2f971c7ce58a85d24097c40fbf66efc`, including the session-specific support, frequency-band, and `A/50` premises recorded in `RUN-001.md`. Treat the `ab55abe` draft as withdrawn where superseded: its fixed-zero center obstruction is not the revised finite-gate, free-zero result. The revised argument relies on R551 at `f4b263e` as supplied in the notes; this review read its derivation, but did not independently execute an R551 checker.

## Findings

**Averaging convention.** For a nonnegative normalized gate, continuity of `q` on each closed support implies that `∫log(1+q)dw` lies between the minimum and maximum of `log(1+q)`. Thus it equals `log(1+q(ξ))` for some support point (or in the convex hull if the actual support is disconnected). This is an existence statement separately for each gate, each hypothesis, and each profile; it does not assert a shared representative time. If the instrument instead averages the scale ratio first, `∫(1+q)dw=1+∫qdw`, and the averaged `q` is between its extrema. Both are legitimate transfers to the R551 uniform enclosure, provided the instrument really implements one of these stated laws, profiles are nonnegative and normalized, and the same enclosing support is used. The two measured observables are not equal in general; a calibration protocol must select which one is reported.

**Arbitrary phase, gain, and free offset.** The true two-mode matrix `diag(1,1/2)` and unrestricted competitor `llᵀ` encode arbitrary real phase and amplitude, including either pure mode and zero. The competitor gain/scale is absorbed into `l`; the competitor baseline remains a free positive factor after exponentiation. Rescaling `l` by its square root is valid because that factor is positive. The R551 bound is said to admit an arbitrary real offset and unrestricted PSD competitor, which is exactly the required family. This conclusion is conditional on common known nonzero sensitivity `k`, a positive scale response, the specified shared oscillator dynamics, and one calibration constant per explanation. A gain that varies by gate or time is not covered.

**Two budgets and transfer inequality.** Each explanation may differ from the same reported reading by `εY`; triangle inequality gives at most `2εY` between their ideal gated readings. Dividing by signed `k` and exponentiating gives a multiplicative ratio bounded by `exp(2εY/|k|)`. The true normalized scale is at most `D=1+A/(1/4-h)^2`; hence the displayed absolute discrepancy bound `D(exp(2εY/|k|)-1)` follows. The proposed logarithmic tolerance makes this no greater than `A/50`, matching the per-reading R551 separation threshold. The simpler `|k|A/102` allowance at `A=1/2000` is consistent with the stated rational bounds. Equality and closed budgets matter: the transfer yields a discrepancy at most the quoted threshold, so exclusion depends on R551's strict determinant margin remaining strict under that closed bound.

The general AX4 prose should keep this dependency explicit: the common tolerance is not a stand-alone exclusion result. It transfers the particular R551 uniform separation certificate for its particular supports, frequency band, profile class, signal scale, and competitor family. Smaller/zero true signal scale, an unknown gain approaching zero, altered supports, or time-dependent calibration removes the uniform positive tolerance. A variable sensitivity or additional clock drivers also changes the model.

**Physical interpretation and scope.** The ODE reduction `x=y/t` is correct for `H=2/(3t)` on positive `t`; `u=t/(πT)` and the `1/u` envelope differ by constants that can be absorbed into free coefficients when `λ>0`. The stated common band is positive. However, the two-mode positive-square response, fixed other sensitivities, positive response magnitude, and independent initial mode coefficients are added hypotheses, not consequences of the pinned STO S2/N12 text. The proposed observations span very long intervals, as R551 notes; this is a serious operational limitation and no current measurement or empirical identification is established. Imposing regularity at the matter-era origin can remove the cosine branch from both generator and competitor and would change the comparison; the notes flag this correctly.

## Checker review

Command: `.venv/bin/python -B experiments/R553/check.py` (Python 3.12.16; SymPy 1.14.0, per the run record). Exit code 0. Full output:

```text
PASS ODE reduction: x=y/t gives y"+lambda^2/T^2 y=0
PASS center signatures at lambda=1: target [1/2,1/2,1,3/4], sine [0,0,1,1/2], cosine [1,1,0,1/2]
PASS pure-phase center obstruction at a fixed zero
PASS log map monotone for k>0; signed response must be specified
PASS AX1-AX4 common positive gate bracket and exact A/50 transfer
PASS AX5 positive and negative responses, free constant and node control
```

The checker exits successfully, but it does not independently verify the finite-support averaging theorem, arbitrary-phase/gain reduction, two-error triangle inequality, or R551 determinant enclosure. Its initial identity comparing a log expression to itself is only a simplification control. The revised controls do check some exact rational tolerance inequalities and both signs of `k`; they are not a full implementation of the separation proof. That proof is presented analytically and depends on R551. No failed controls are listed for this revised replay; the earlier draft's unresolved finite-support issue and weak center checks are preserved in `RUN-001.md` and should not be counted as evidence for the revised claim.

**Review disposition:** no mandatory algebraic flaw found in the transfer as stated under the R551 premises. The averaging instrument law and fixed calibrated gain must be explicit in any physical interpretation. Finite-gate exclusion is conditional on the cited R551 certificate; this review does not certify that source study independently or infer experimental feasibility. Scientific acceptance remains with the author.
