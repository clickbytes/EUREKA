# R488 · Primary sources on the very small coupling

E-443 · 2026-12-25 · Not blind. [Plan](PLAN.md), [check](check.py). Follows [R435](../R435/NOTES.md). No physics claim, no novelty claim. Not reviewed. M is the reduced Planck mass, f = M the decay constant.

## Verdict

**Partly answered.** Print contains general ways to get a suppression of 10⁻³⁸. None is built for this operator, and each has a price. Three points are settled by reading:

1. **Gauging Z₁₀ does not forbid the operator.** Σ_k cos(φ/M + 2πk/10 + α)|H_k|² is invariant for any coefficient and any phase α (checked). It is the model's own coupling.
2. **In Einstein gravity with a fixed radial mode, the printed wormhole action at f = M is 0.7 to 1.9**, not 87. With a dynamical radial mode it grows only like ln(M_Pl/f). These are extrapolations: at f = M the throat is below the Planck length.
3. **A printed enhancement does reach 87.** A Gauss-Bonnet term multiplies each wormhole by e^(−γ), with γ free (Kallosh et al.). γ ≳ 86 is enough for the Higgs operator. So the PLAN's failure condition is met in the weak sense: a known mechanism *can* give the number. It does not explain why γ is that large, and it acts only on topology change.

## Corrected numbers against R435

| Item | R435 | From print |
|---|---|---|
| Needed coefficient, ε = 264 MeV | 1.2×10⁻³⁸, S ≈ 87 | same (S = 87.3) |
| Wormhole action per unit charge, f = M | 0.96, from memory | 0.96 (Hebecker et al.); 1.92 (Alonso-Urbano; Kallosh et al. without throat term); 0.70 (Kallosh et al. with it) |
| Too large by | about 10³⁷ | 1×10³⁷ to 4×10³⁷ |
| f at which S = 87 | not given | M/90 to M/45, or M/125 with the throat term: 2×10¹⁶ to 5×10¹⁶ GeV |
| Gravity respects gauged discrete symmetry | from memory | stated by Banks-Dine and Babu et al. |
| Independent cos 10θ term | S ≳ 277 | Alvey-Escudero print S > 290 − ln(f/10¹⁶ GeV) for quintessence, the same order. With Gauss-Bonnet it needs γ ≳ 260 |

The factor 2 between the printed actions is a difference of conventions that we did not resolve.

**New point.** The string-theory estimate γ = 8π²/g² ≈ 163 (Kallosh et al., g²/4π = 1/26) is enough for the Higgs term but not for an independent charge-10 wormhole: 163 + 10 to 19 is below 277. This is our arithmetic. Alvey-Escudero also warn that the dilaton was left out and "could easily change the conclusions".

## Gauged discrete symmetries

- Banks-Dine, on Krauss-Wilczek: such symmetries "would be immune to violation by quantum gravitational effects like wormholes."
- Babu-Gogoladze-Wang: gravity effects "are believed to violate all global symmetries, while they respect all gauge symmetries". Their protection works because charges push the bad operators to high dimension.
- Di Luzio et al. (2102.00012): gauging Z_N "leads to an accidental U(1)PQ invariance", lowest violating operator S^N "in the scalar potential". Banerjee-Eby-Perez use the same device.
- **Here it does not work** (our inference). With φ the phase of a field Φ of charge 1, Φ Σ_k ω^(∓k)|H_k|² has dimension 3 and is allowed. Its coefficient must be ε²/f ≈ 3×10⁻²⁰ GeV.
- Banks-Seiberg argue that there are no global symmetries, discrete ones included. A gauged symmetry only restricts the Lagrangian to invariant terms.

## What the copy-model papers say about the small coupling

- Hook 2018: "We couple φ to the Higgs with a shift symmetry-breaking parameter ε²". ε is called a spurion and taken small. A text search found no "technically natural", "gravity" or "Planck".
- Brzeminski et al. 2020: "as long as ε is small the mass is parametrically smaller than expected". Their coupling is to heavy fermions, not the Higgs. No discussion of gravity found by text search.
- Di Luzio et al. (2102.01082), on Higgs portals, a different coupling: they "cannot be forbidden in terms of internal symmetries. Nevertheless, such small couplings may be technically natural" (separate Poincaré symmetries, broken by gravity, "presumably small being Planck suppressed").
- Banerjee et al. 2022: for axion-like particles Planck operators "may lead to an equally severe fine-tuning problem".

So in the two papers with the small coupling it is an input. It is stable against loops of the model itself (our reading, as usual for a spurion). Its size against gravity is not addressed.

## Constructions in print

| Construction | What it gives | Price or gap |
|---|---|---|
| Gauss-Bonnet term (Kallosh et al.) | e^(−γ), γ arbitrary; γ > 190 "not forbidden" | γ is put in; dilaton; does not touch other instantons |
| Smaller f | S = 87 at f ≈ M/90 to M/45 (fixed radial mode only) | changes the premise f = M; with a radial mode S is only logarithmic |
| Non-minimal or R² couplings (2310.14641, 2609.11010; Kallosh et al.) | enhanced action | aimed at small f with a radial mode; numbers at f = M not read |
| Extra dimension, φ as a Wilson line (Arkani-Hamed et al.; Choi) | non-local effects "suppressed by ∼ e^(−2πM₅R)"; M₅R ≳ 14 would give 87 (our estimate) | needs a small 5d gauge coupling for f = M; nobody builds ten copies with this Higgs coupling |
| Gauge symmetry making bad operators high-dimensional (Babu et al.) | protection of an accidental symmetry | fails here: the dangerous operator is the defining one |
| Clockwork | exponentially small couplings from order-one numbers | based on a global U(1); "fairly severe quality problem" (Banerjee et al.) |
| Supersymmetry, sequestering, discrete anomaly conditions | no construction for this operator found | not searched thoroughly |

A conjecture stands against all of these at f = M: the axion weak gravity conjecture asks for some instanton with S ≤ (π√6/4) M/f ≈ 1.9 (Hebecker et al., section 4.3). It is a conjecture, and it does not say that this instanton generates the Higgs operator.

## Sources

| Source | What was opened (PDF text, searched and read in passages) |
|---|---|
| Kallosh, Linde, Linde, Susskind, hep-th/9502069 | abstract, introduction, wormhole action and boundary terms, section 6 |
| Hebecker, Mikhail, Soler, 1807.00824 | wormhole solution, action eq. (12), inflation and WGC passages |
| Alonso, Urbano, 1706.07415 | solution, eq. (19), bounds on f |
| Alvey, Escudero, 2009.03917 | introduction, quality section, review, radial-mode results |
| Banks, Seiberg, 1011.5120 | introduction and conjectures |
| Banks, Dine, hep-th/9109045 | introduction |
| Babu, Gogoladze, Wang, hep-ph/0212339 | introduction, parts of anomaly section |
| Hook, 1802.10093 | introduction, examples, Higgs section |
| Brzeminski et al., 2012.02787 | introduction, model, start of cosmology |
| Di Luzio et al., 2102.00012 and 2102.01082 | quality section, conclusions; portal passages |
| Banerjee, Eby, Perez, 2210.05690 | introduction, quality and relaxion passages |
| Arkani-Hamed et al., hep-th/0301218; Choi, hep-ph/0308024 | locality passages |
| Giudice, McCullough, 1610.07962 | text search only |
| 2310.14641, 2609.11010 | abstract and introduction |
| Krauss-Wilczek 1989, Giddings-Strominger 1988, Ibanez-Ross | **not opened**; known through the papers above |

## Proposed wording of question 5

Keep it, narrowed:

> **5. Is there a controlled gravity-safe origin for a coupling of 10^-38 between a light scalar and N copies of the Higgs?**
> Ten Standard Model copies are permuted by a Z_10 that also shifts φ; copy k has ε² cos(φ/M + 2πk/10)|H_k|² with ε about 260 MeV and M the reduced Planck mass. Gauging Z_10 allows this operator with any coefficient. Einstein-gravity wormholes, extrapolated to decay constant M, give a suppression of only e^-0.7 to e^-1.9 where e^-87 is needed. A large Gauss-Bonnet term or an extra dimension could give it. Does either work in a controlled setting with decay constant M, without new instantons that the term does not suppress?

"Current answer": not established. Mechanisms exist in print as inputs, none built for this model. "Prepare first": the reading is done; decide whether the model is still of interest.

## Limits

- One pass, one worker, no review. Long papers were read in passages, not in full.
- "Not found" means not found by a few searches and text searches.
- At f = M no wormhole number is under control. Prefactors are ignored (they cannot plausibly supply 10⁻³⁷, but we did not compute them).
- The extra-dimension estimate and the dimension-3 operator argument are ours.
- Whether the drift survives f ≈ M/90 was not studied.
