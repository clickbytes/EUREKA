# R330 · Independent review

2026-12-24. Reviewer read PLAN.md, the roadmap, R327 F01, F02 and F04, and derived F01 to F04 before opening the R330 notes. STO was not reopened; no outside source was opened. check.py was run: PASS R330.

**Result.** The algebra is right. The verdict rests on the wrong counterexample and one sentence in F05 is false: a zero-trace clock in flat space already exists under the frozen definition.

## Findings

### E1 · ERROR · the monotone light packet is missing (F03, F05)

R327 F01 says a clock need not be bounded or periodic. R327 W1 gives a finite Maxwell field, flat space, T = 0 everywhere, with N = (I/I_min - 1)^(1/2) = (t - t0)/L after t0. It meets that definition. So the frozen "failed" line of B3 ("a finite system with zero trace everywhere is a clock") is met without gravity, instability or tuning. R330 says "No flat-space counterexample exists under W1's premises" and proposes "every finite isolated clock contains something with T ≠ 0". R327 W1 refutes both. R327 U also already offers the packet's L as a unit reference.

Limits of the packet, to state with it: the flat metric is given; reading N needs the whole field; L comes from initial data.

Replacement for "No flat-space counterexample exists under W1's premises.":
> No bounded or periodic flat-space counterexample exists under W1's premises. A monotone one does: the spreading packet of R327 W1.

Replacement for the F03 table row "flat space, finite, no gravity":
> | flat space, finite, no gravity | 0 | initial data | monotone count only, no periodic ticks | R327 W1 |

Replacement for the candidate sentence:
> "In flat space without self-gravity, every finite isolated **bounded** clock contains something with T ≠ 0, and its time-averaged ∫(-T)d³x equals its mass."

"Bounded" is added after seeing the packet. It uses the single narrowing of R327 F04.

Replacement for the last sentence of the Summary's verdict:
> A finite spreading light packet has zero trace and meets R327's definition of a clock (W1), so readings M and U fail here as frozen. The light ring is a second case, with gravity. Only for bounded clocks in flat space without self-gravity does the claim hold, as a narrowed form.

### E2 · ERROR · "a few ticks" (F03, table and both gravity cases)

One e-fold of the instability is short compared with the orbit or the lowest mode. It is not short compared with the wave's own period.

- S³: mode n has ω = nc/R. One e-fold of δR holds n/(2√2 π) periods. This grows without limit with n.
- Light ring: a wave with angular number l has, in the eikonal limit (from memory), ω ≈ [(l + ½) - i(n + ½)]/(3√3 M). For n = 0 it makes (l + ½)/π cycles per amplitude e-fold. This is a damped oscillator with large Q. It needs no exponential fine tuning. It is the ringing of box B1, so it is not independent.

"Two orbits" is right for a ray used as an orbit counter. It also depends on the chosen ε/δ0. Replacement for "a few, unstably" in both rows:
> few orbits or e-folds, but arbitrarily many wave periods for short waves; limited by instability or damping

The S³ formula "0.23 ln(ε/δ0)" should say "for the lowest mode".

So the premise "unstable, finely tuned clocks count" is much weaker than F05 suggests. With E1 the failure does not need it at all.

### G1 · GAP · S³ is left out of the verdict

R327 defines matter with the vacuum term set apart. So the radiation in the static S³ is matter-free, and it is a second counterexample to M if unstable clocks count. It also has no redshift factor between static observers. The light ring counts Killing time. It counts a static observer's proper time only after that worldline and N(r0) are given from outside. Say this.

### W1 · WORDING · F02 heights

"So k is the same at different heights only up to aL/c²" is misleading. Identical boxes at different heights have the same k at their own lower mirrors. Replace with:
> So the box defines proper time only up to aL/c²: k depends on which point of the box the time is taken at.

The sag aL/c_s² is a fixed offset for a box at rest under fixed a. It matters when k is compared between different a. Add that.

### W2 · WORDING · "the walls give the length"

In the σ-shell, R³ = A/8πσ: the length depends on the light's content A as well as on the walls. Replace "the walls give the length" with "the walls, loaded by the light, give the length". Also in that family M = 12πσR², so M and k are independent only when σ may differ (F04).

### W3 · WORDING · F04

Right, and it can be said more plainly. Add:
> The identity holds for a box in which nothing ticks. Its time variable is the rest-frame t, which is already given. It does not produce or test a duration.

## Checked and OK

- Trace budget: ∫ΣT_ii d³x = ½I″ and ∫(-T)d³x = M - ½I″, sign correct, with I built from the total energy density. Period average and the bound |I′|max are correct.
- Shell: tension pR/2 gives wall ∫ΣT_ii = -E_light. "Walls carry everything" is exact when static and an average when vibrating.
- String model and its negative control.
- Light clock in motion (with contraction assumed, as stated) and the Rindler round trip.
- Static S³: Λ = κρ, R² = 3/2Λ, δ″ = (4Λ/3)δ. Photon ring: λ × period = 2π.
- Flat virial argument against periodic fields. E10 for T = 0: M = 6∫pN dV. The soliton clock is honestly marked as conjecture.
- Glueballs: they have trace through the anomaly, so they are matter, not counterexamples. From memory, mass gap unproved, as stated.

## Verdict per target under R327 F04

| Target | Review |
|---|---|
| F01 budget | accepted |
| F02 light clock | accepted with W1, W2 |
| F03 no walls | correct algebra; fix E1, E2 |
| F04 same number twice | accepted: an identity, no predictive content |
| F05 verdict | **B3 failed for M and U**, on R327's definition as written (monotone packet). If a clock must be bounded: **narrowed**, which spends the single retry; gravity and compact space stay as open escapes. D: nothing new. |

**Weakest step.** Whether a monotone count, read from the whole field against a given flat metric, should count as a clock. R327 F01 says yes. A second reviewer should decide this before any conclusion about STO.
