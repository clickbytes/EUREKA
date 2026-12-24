# R218 · Independent review

Reviewed [action.md](action.md), [reversal.md](reversal.md) and [inverse.md](inverse.md) against [PLAN.md](PLAN.md). The targets were derived from the plan before those three files were opened. The plan names R217, whose plan and derivations were read afterwards to compare the Hessian. [P107](../../papers/P107/paper.pdf) was not reviewed.

Verdict: F01 to F05 agree. No wrong equation, sign or branch was found. One scale statement in F04 needs a condition, and one sentence in F02 is imprecise. All results stay conditional on the stipulated action.

## Own derivation

Signature (-,+,+,+), x^0=ct, g(u,u)=-c², P=I+u u♭/c².

**F01.** L = -mc sqrt(-g(V,V)) + qA(V) gives d(mu_μ+qA_μ)/dτ = -c²∂_μ m + (metric term) + q∂_μA_ν u^ν. Hence a = -c²P grad ln m + (q/m)F♯u with F=dA. The requirement that a charge at rest obeys qE fixes F_i0=E_i/c, so A_0=-φ/c. Both terms are orthogonal to u. Under A → A+dχ the action changes by q[χ] at the endpoints and F is unchanged.

**F02.** For ±q with the same m, u and F, the half sum is -c²P grad ln m and the half difference is (q/m)F♯u. For unequal profiles the half sum keeps (q/2)(1/m₊-1/m₋)F♯u. The mass-weighted sum m₊a₊+m₋a₋ = -c²P grad(m₊+m₋) removes the field at unequal masses, but it needs both masses. Proportional profiles with a factor other than one still leak.

**F03.** At rest s_i=-c² grad ln m_i and d_i=q_iE/m_i. Then ∂_j d_i^p = (q_i/m_i)∂_jE^p + d_i^p s_ij/c². For E≠0, ∂_j ln(|d_2|/|d_1|) = ∂_j ln(m_1/m_2), independent of constant charges. With ln m_i=ln Λ+ln(a_i+b_i z), z=v/Λ, the even contrast is -c²(f_1-f_2)[Hess ln z+(1-f_1-f_2) grad ln z ⊗ grad ln z].

**F04.** y_i=d_i/q_i=E/m_i for charged rows. Neutral rows require d_i=0. If all charged y vanish then E=0. Otherwise all y_i=s_i n with s_i>0 and one unit vector n. The remaining condition is s_i(a_i+b_i z)Λ=|E| for all i with z>0. With A_i=s_ia_i and B_i=s_ib_i, every difference (ΔA,ΔB) from a reference must be (0,0) or have ΔAΔB<0, and all ratios -ΔA/ΔB must agree. All differences zero leaves z free. This is equivalent to the authors' linear test.

**F05.** For m_i=μ_iΩ and g̃=Ω²g the point actions are equal term by term. The force check is dŨ/dτ̃ + Γ̃ŨŨ = Ω⁻²[a+c²P grad ln Ω] with Ũ=u/Ω. In n dimensions sqrt(-g̃) g̃g̃F = Ω^(n-4) sqrt(-g) ggF, so n=4 is invariant. A source needs sqrt(-g)J fixed.

## Comparison

| Target | Result | Notes |
|---|---|---|
| F01 | Agree | Units, SI sign, rest branch, moving-probe force and gauge term are correct. |
| F02 | Agree | Both unequal-mass formulas, the 1/2 and 3/2 witness and ∂_xB_x=-QE/(m₀L) are correct. See correction 2. |
| F03 | Agree | The outer-product order, the sign of the mass-gradient term, the norm formula, the gain cancellation and its limits are correct. The R217 Hessian and the two or three fraction conditions match. |
| F04 | Agree | Zero field, neutral, all-neutral, pure, proportional, B_i=0 and endpoint branches are complete for exact data. See correction 1. |
| F05 | Agree | Conformal force, weights Ω⁰ for F, Ω⁻⁴ for J^μ and Ω⁻³ for proper charge density, and the sign ∇_μF^{μν}=-μ₀J^ν are correct. |

The reviewer's F04 decision agrees with `inverse.identify` on all 13824 cases of a rational two-row grid. The grid includes pure rows, proportional rows, neutral rows, zero signals and reversed orientation.

## Corrections

1. **inverse.md, "Sufficiency and scale ambiguity", last paragraph. Missing condition.** "If either the nonzero electric field magnitude or one mass is independently calibrated, the formula fixes the common scale." This fixes Λ and v only if z is also determined. When all charged rows are proportional, z is free. Calibrating |E| then fixes the charged masses but leaves a one-parameter family of (Λ,v). Witness: rows (1,2) and (2,4), unit charges, odd components (2,1), |E|=30. Both (Λ,z)=(5,1) and (3,2) reproduce the data. Suggested text: "If z is determined, calibrating |E| or one mass fixes Λ and v. If z is free, it fixes the charged masses only."
2. **reversal.md, F02, sentence "More weakly, ... equal mass jets". Imprecise.** State the orders. Equal values remove the field term in B. Equal values and first derivatives remove it in J(B), but J(B) is then only the mean Hessian of the two profiles. Equal second-order jets are needed to read J(B) as the Hessian of one common profile. To read B itself as one common log gradient, values and first derivatives must agree.
3. **Notation, not blocking.** B is the magnetic field in action.md, the even acceleration in reversal.md and a linear coefficient in inverse.md. A is the potential covector, an acceleration (A(q,m), A_{i,±}) and a coefficient (A_i). The repository rules ask for one physical meaning per shared symbol. Rename or declare the local meanings, especially in any combined paper.
4. **inverse.py, comment above the `mixed` cases.** It says the signals would demand zero or infinite z. The third case, `[axis, scale(axis,F(2))]`, demands z=-1/3. The assertion itself is correct.
5. **RUN-001.md, F04 bullet. Wording.** "y_i=d_i/q_i lie on one oriented ray" applies to charged rows only.

## Remarks on scope

- A universal profile is the same, for these test actions and source-free Maxwell fields, as a constant mass in Ω²g. So the even-channel "scalar signal" is defined relative to the prescribed metric g. The F02 and F03 interpretation needs g to be the metric of the laboratory clocks and rulers. The plan prescribes one metric, but this dependence is worth stating next to F05.
- The even means can restrict z when the charged odd rows leave it free, for example through neutral species with other rows. inverse.md's requirement of common gradients "at the same z" allows this.
- F04 is a test on exact vectors. It gives no tolerance rule for noisy data.
- action.py inserts the conformal connection formula. The review script computes the Christoffel symbols from Ω²η.

## Reproduction

```sh
.venv/bin/python experiments/R218/check.py
.venv/bin/python experiments/R218/review.py
.venv/bin/python experiments/R218/review_independent.py
```

All three passed on 2026-12-24 (check.py was run before this review file was added; the authors' files were not edited). The independent script has negative controls for the wrong sign of F_i0, proportional and unequal profiles, a truncated Hessian, a non-universal profile and five-dimensional conformal scaling. check.py does not call it.
