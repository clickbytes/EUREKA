# R297 second internal review

Separate worker, not peer review. Checked: the first review's fixes, F01–F05, RUN-001, FR72 and its `premises.json` entry. `check.py` was run (`PASS R297`); it does not test the two new witnesses, which are derived by hand below. No git.

## Fixes

E1, E2, E3, G1–G5 and W1–W5 are made correctly. Route C (added for G4) drops a premise in its statement: see X1.

## The two new witnesses

Take `K_ret(ω,k) = (k² − (ω+i0)²)^α`, `0 < α < 1`.

- **Drops ACT.** `K_ret` is analytic in the forward tube and polynomially bounded, so its kernel is supported in `V+` (Paley–Wiener–Schwartz). So `E(x) = (K_ret * φ)(x) − J(x)` depends only on the past cone: CAE holds. One field: OFL holds. It is linear and the same at all places. The kernel is real. It is not a polynomial, so it has support away from the origin: not local. A linear `E = δS/δφ` needs `K(x−y) = K(y−x)`; a nonzero kernel in `V+` off the origin is not even. So it is the variation of no action. Correct.
- **Drops CAE.** The even part is `K_s = (K_ret + K_adv)/2`, with Fourier transform `|z|^α` for `z < 0` and `z^α cos πα` for `z > 0`. `S = ½∫φ K_s φ − ∫Jφ` is one action (ACT), one field (OFL). `K_s` is not analytic at `z = 0`, so it is not local (also at `α = 1/2`, where it vanishes for `z > 0`). Its support reaches into both cones, so CAE fails. Correct.

## Verdicts

FPS (square root: keeps SDT, linear, homogeneous), SDT (tower: keeps FPS), ACT and CAE (above), OFL (tower: full action, causal equations; the law of the listed field is not local) and FOD (tower: keeps REL, NBC, and TMP) are each backed by a model. UNRESOLVED entries claim nothing. `premises.json` verdicts match the page. No sentence claims a premise was removed.

## Still wrong

**X1. Route C omits TMP.** Its proof uses F01 (`F` analytic on `z ∈ (−k², 0)`), which needs TMP (and one linear field, homogeneous).

- FR72, old: "Third route: for one wave number the response obeys a finite differential equation in time, together with relativity and cause before effect."
  New: "Third route: for one wave number the response obeys a finite differential equation in time, together with relativity, cause before effect and no exponential growth."
- FR72 table, old: `| C | relativity (REL), cause before effect (NBC) | imported; new | UNRESOLVED | F05 |`
  New: `| C | relativity (REL), cause before effect (NBC), no exponential growth (TMP) | imported; new; new | UNRESOLVED | F05 |`
- F03, old: "**Route C: finite data at one wave number, with REL and NBC** (scalar invariant response; no FPS, no ACT)."
  New: "**Route C: finite data at one wave number, with REL, NBC and TMP** (one linear field, same at all places; scalar invariant response; no FPS, no ACT)."
- F05, old: "(with REL and NBC)." New: "(with REL, NBC and TMP)."
- F05 matrix, add the row: `| TMP (no exponential growth) | new | does not suffice | - | - | UNRESOLVED |`
- `premises.json`, add to FR72 `verdicts`: `"TMP": ["UNRESOLVED", "experiments/R297/F05.md"]` (and to F05's row above).

**X2. The plain opening is stronger than the proofs.** It omits linearity and homogeneity, and "its past" allows equal-time action at a distance, which gives locality in time only (F03, assumption 3).

- FR72, old: "Locality follows with more premises. First route:"
  New: "For linear equations that are the same at all places, locality follows with more premises. First route:"
- FR72, old: "and each equation looks only into its past."
  New: "and each equation looks only on and inside its past light cone. This second route also covers nonlinear equations, but there a limit on the number of derivatives needs a further theorem, not proved here."
- FR72 table, old: "each equation looks only into its past (CAE)"
  New: "each equation looks only into its past light cone (CAE)"
- `premises.json` `answer`, old: "Locality follows from a finite state" New: "For linear equations that are the same at all places, locality follows from a finite state"

**X3. Equivalence needs OFL.** FR72 gain table, old: "none: given an action, CAE and locality are equivalent"
New: "none: given an action and no other field, CAE and locality are equivalent". F04, old: "Given ACT, CAE and locality are equivalent" New: "Given ACT and OFL, CAE and locality are equivalent". F03, old: "So under ACT, CAE and locality are equivalent." New: "So under ACT and OFL, CAE and locality are equivalent."

**X4. "For a linear model none can" is too wide.** A nonlocal law need not have a hidden-field form (the square-root equation spreads instantly, and a probe of the field sees that).
FR72, old: "For a linear model none can, using only probes of the field itself:"
New: "For a causal linear response with positive norm none can, using only probes of the field itself:"

## Outcome

Not "accept" yet: apply X1–X4. The witnesses and verdicts stand.
