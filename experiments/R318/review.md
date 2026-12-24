# R318 review (independent)

2026-12-24. Read: PLAN, STO bridges.md section 1 (derivations (a)-(d) done first), then NOTES, check.py, sources.md. `check.py` replayed: PASS R318. No full paper opened; nothing was searched on the web. Search for composition or independence in STO was a text search of README and docs, not a full reading.

## Derived before reading
- (a) Point mass, f = F(-beta.p), F' != 0: p^mu p^nu D_(mu beta_nu) = m beta.dm on the shell, so D_(mu beta_nu) = -(beta.d ln m) g, that is L_beta(m^2 g) = 0. m = 0: conformal Killing. Agrees.
- (b) r' = r^2 + 3r/z - 1 from the Bessel recurrences; also r' = -Cov(1/gamma, gamma) > 0. Agrees.
- (c) A thermal state is passive for the rest-frame generator only. Agrees.
- (d) None of the five changes selects F. Composition of independent systems does. NOTES does not say this.

## Findings

1. **WORDING, important (F02, 2b).** "A gas of fixed mass cannot" is true only for exact equilibrium with beta = b d/d(eta), the comoving homogeneous one. (i) A free gas keeps f = F0(a|p|). In the cold limit a Maxwellian therefore stays Maxwellian with T proportional to 1/a^2, to leading order in p^2/m^2. (ii) de Sitter is flat expanding space and has a timelike Killing vector inside the horizon (static patch), so an exact static equilibrium exists there with another beta. Fix: "A gas of fixed mass has no exact equilibrium comoving with the expansion (beta = b d/d(eta)). In the cold limit it stays Maxwellian with T ~ 1/a^2 to leading order. Special a(eta), such as de Sitter, have another, non-comoving timelike Killing vector."

2. **GAP (F02, drift).** The condition beta.d ln(m_a/m_b) = 0 needs one common beta, which holds only for species that exchange energy. It also needs species whose masses respond differently to v/Lambda. Composites with equal d ln m / d ln(v/Lambda) are not restricted; electron (1) and proton (0.048) are. Fix: "A drift of v/Lambda along beta forbids exact common equilibrium of species in contact whose masses respond differently to v/Lambda. A variation across beta does not by itself." Remark, not required: excited and ground atoms also have a drifting mass ratio.

3. **GAP (F02, carry-over).** "For ME this follows from D(T beta) = T D beta in the constant-mass frame" holds for one mass law only. With a non-universal variation no frame makes all masses constant and T_a is not conserved there. Fix: in a general frame D_mu(T^mu_nu beta^nu) = sum_a T_a^{mu nu} [D_(mu beta_nu) + g_mu_nu beta.d ln m_a]; for this to vanish for arbitrary states of each species, L_beta(m_a^2 g) = 0. Say that this is a classical identity, that "arbitrary states" is assumed, and that for quantum fields the massless case needs conformal coupling and no trace anomaly (a minimally coupled massless scalar is not covered). The quantum statement stays unproved, as NOTES says.

4. **GAP (F03/F05, G2).** The arbitrary-F obstruction is right for the five changes. But there is a known short selector that NOTES does not name: if two independent systems have the product state, and the joint state depends only on the additive total, then F12(E1+E2) = F1(E1) F2(E2), so F is exponential (measurable F). Complete passivity (PA, "copies") and molecular chaos are forms of the same premise. It is not one of the five changes, and no independence postulate was found in STO. P2 adds ticks over particles; it does not make states independent. Relabelling (change 4) gives at most exchangeability, and mixtures of product states keep F free. So "no" stands. Fix, add to F05: "The missing premise can be named: composition of independent systems (product state together with additive energy). With it the exponential follows. STO does not state it, and it is not a change of description; adopting it is an import." Without this, "heat is imported" hides that one premise would do the selecting.

5. **GAP, small (F04, slope test).** The law gamma sqrt(gamma^2-1) e^(-z gamma) holds for a census: each particle present at one box time, counted once, in three space dimensions, with no external potential. Sampling equal amounts of particles' proper time weights by 1/gamma and changes both the shape and r. Fix: add "take all particles present at one box time, one reading each" to the test and to the definition of r.

6. **WORDING (check.py).** The assert commented "one-speed state has <1/g^2>=r^2" tests only that the Juttner second moment differs from r^2; the one-speed state is not built. The shape test and the two-species inversion are round trips of their own input. Fix the comment to "Juttner differs from the one-speed state in <1/gamma^2>"; do not count these as independent evidence.

7. **OK.** Liouville condition, including the step from one mass shell to the cone (quadratic scaling). Unit invariance of beta and m^2 g. Light with T ~ 1/a. Static z = beta0 m sqrt(-g00).
8. **OK.** dr/dz = -Cov(1/gamma, gamma) = r(r+3/z) - 1 > 0, with <gamma> = r + 3/z; limits of r; cold-limit equipartition.
9. **OK.** Slope test formula (under finding 5).
10. **OK.** Moving-frame example: the lower moving energy carries the lower weight. Dropping the "flat clash" draft was right.
11. **OK.** Zeroth-law clock test is stated to be known physics, "not a new prediction". Keep that.
12. **OK.** Clock change, KMS for the modular flow, RG paragraph (effective-H remark is marked as not sourced).

## Verdicts

| target | verdict |
|---|---|
| F01 | accept |
| F02 | accept with fixes 1-3 |
| F03 | accept with fix 4 |
| F04 | accept, CONDITIONAL, with fix 5 |
| F05 | "no" accepted with fix 4; it is a statement about the five changes and the routes tested |

**Weakest step.** Carrying the stationarity condition from the free classical gas to the five state routes: it rests on demanding an exactly conserved generator and was not proved for quantum fields. Approximate (slow-change) equilibrium is not excluded anywhere.
