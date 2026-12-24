# R219 · Independent review

[Frozen plan](PLAN.md). The derivation below was made from the plan alone, before `operator.md`, `wkb.md` and `common.md` were opened. Exact controls: `.venv/bin/python experiments/R219/review_independent.py`. Premises are those of the plan: the scalar wave equation is new and conditional, the conformal identities are standard results (source not opened).

## Own derivation

Signature (-,+,+,+), x^0=ct, gt = Omega^2 g, Omega>0, q = Box Omega/Omega in m^-2.

- R[gt] = Omega^-2 (R - 6q).
- Box_gt (Omega^-1 psi) = Omega^-3 (Box - q) psi.
- With constant M in gt: Omega^3 Dt(psi/Omega) = D psi + [(m^2 - M^2 Omega^2) c^2/hbar^2 + (6 xi - 1) q] psi.
- Operator equality: m^2 = M^2 Omega^2 + (1 - 6 xi)(hbar^2/c^2) q, with a positive right side. With m = M Omega it holds iff (6 xi - 1) q = 0.
- For a weight Omega^w a first-order term 2(w+1) g(grad ln Omega, grad psi) remains, apart from the overall power of Omega. So w=-1 is forced for operator equality with nonconstant Omega.
- psi = A exp(iS/hbar), A>0: g(p,p) + m^2 c^2 = hbar^2 (Box A/A - xi R) and div(A^2 p) = 0, p = dS.
- Ray equation: p.grad p_mu = d_mu g(p,p)/2. It needs the correction and also its gradient to be small against the retained terms. eps sin(z/eps^2) is small with a large gradient.
- Current j = A^2 p. gt-current = Omega^-4 j for any psi; sqrt(-g) j is unchanged.
- Several species: m_i^2 - M_i^2 Omega^2 is one common shift. Positivity is needed for each species.

## Comparison

| Target | Verdict | Comment |
|---|---|---|
| F01 | Agree, proven | Transformations, sign of (6 xi - 1) q, units, exception q=0 (also in curved g) and positivity match. The four flat profiles match. |
| F02 | Agree; exact identities proven, ray limit conditional | Shell, transport, force with ln M, C^1 control of the correction, null and spacelike witnesses match. |
| F03 | Agree, proven | Current, Omega^-4 scaling, flux invariance, d ln(mA^2)/dtau = -div U and the negative-density superposition (j^0 = -mc) match. The exponential witness checks. |
| F04 | Agree, proven, with the qualifications C2-C4 | Criterion, pairwise reconstruction of Omega, witness values 3/(10L) and -4/(15L), and the third-row obstruction match. |
| F05 | Counterexample confirmed for the stipulated weight; qualification C1 | psi=(z/l)^2 exp[ik(x^1-x^0)] with mc/hbar = sqrt(2)/z solves the flat equation. The image leaves 2(6 xi - 1) z^3/l^5 times the plane factor. Maxwell invariance on the same background is correct. |

No algebraic or sign error was found in the three files. The authors' three scripts pass.

## Corrections

**C1. The F05 solution-level obstruction depends on the weight** (`operator.md`, F05, the display for D_gtilde psitilde and the sentence that the geometry "fails for the minimally coupled scalar solution"; the same applies to the F05 line of `RUN-001.md`). On this particular solution another weight does work at xi=0. Set psitilde = (z/l)^n exp[ik(x^1-x^0)] = Omega^(2-n) psi. Then

    Dt psitilde = (n^2 - 3n + 12 xi - 2) z^n / l^(n+2) x plane factor.

At xi=0 it vanishes for n = (3 +- sqrt(17))/2. So the massive wave does have a solution-by-solution image in the constant-mass minimal equation. What fails is the map psi -> Omega^-1 psi fixed by the plan, and, by the first-order term above, any power-weight operator identity. Proposed wording: "fails under the stipulated map psitilde = Omega^-1 psi". Do not read F05 as saying that no constant-mass solution can be associated with psi.

**C2. Meaning of the reference masses** (`common.md`, "Exact multi-species criterion" and the witness). M_i are the constant masses of the comparison operator. They are not the source masses where Omega=1 unless B vanishes there. In the witness m_1 = M sqrt(2 - 6 xi) at x=0, and for xi >= 1/3 the point x=0 is outside the domain. State this. If M_i were instead required to equal m_i at a point with Omega=1, then q=0 would be needed at that point for xi != 1/6.

**C3. Scale of the witness** (`common.md`, witness). L = hbar/(Mc) is the reduced Compton length of the first species. Omega and the mass shift vary on that length, so the leading ray limit of F02 is not available there. The exact operator statement stands. The paper should say that it implies no leading-order difference between rays: at fixed M_i and Omega, B is of order hbar^2. The witness can be stated for any L>0 with D replaced by D' = D (hbar/(McL))^2, on Omega^2 > max(0,-D'); the log-ratio gradient is 3 D' Omega^2/[L (Omega^2+D')(4 Omega^2+D')].

**C4. Equal references** (`common.md`, last paragraph of the third-row section). The argument that three pairwise nonproportional rows force constant ratios is correct. The following remark on s should be limited to distinct references: if all references are equal, the ratios are 1 for any s, constant or not. The third-row result also needs the stated connected region; the `RUN-001.md` summary should keep that condition.

**C5. Symbol reuse.** K means Box Omega/Omega in `operator.md`, c^2/hbar^2 in `common.md` and m0 c/2 in `wkb.md`. The first quantity is W in `common.md`. Use one symbol per meaning in the paper.

Minor: `wkb.md` assumes a future-directed p for U=p/M. A past-directed timelike branch gives the same force law with U=-p/M. It is excluded by choice, not by an obstruction.

## Limits of this review

The third-row proof was checked by hand; the script checks only its discriminant step. The paper P108, the registry and the atlas were not reviewed. No experiment, simulation or novelty claim.
