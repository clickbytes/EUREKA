# R228 independent review

2026-12-24 · [Plan](PLAN.md) · [Case FR09](../../reconstruction/FR09.md) · [checks](review_independent.py). The targets were derived from the plan before the author's notes were read. The coordinator's brief had already stated the form of the F01 counterexample, so that point is not blind. Replay: `.venv/bin/python experiments/R228/review_independent.py`.

**Result.** The run outcome CONDITIONAL stands. The mathematics of F01 and F02 and the coupling `κ=8πG/c⁴` are correct. Two verdicts in the premise table are not established (no fixed background, locality), and two statements are wrong (E2, E3).

## The attacked points

**(a) F01 linear family.** Confirmed. `E=αB+γ(∂∂−η□)h`, `γ=β−α`, is symmetric, Lorentz covariant, second order and identically divergence-free. The solution `h=η□g−2(α/γ+2)∂∂g` is correct and has curvature. At `γ=−α/2` every `h=φη` solves `E=0`. There is no contradiction with Lovelock: for `γ≠0` the operator is not gauge invariant, so it is not the linearization of a tensor built from `g` alone.

**The family does not extend.** Put `g=η+h` and ask for `∇^μE_μν≡0` at second order:

$$\partial^\mu E^{(2)}_{\mu\nu}=h^{\mu\lambda}\partial_\lambda E^{(1)}_{\mu\nu}+\Gamma^{(1)\rho}{}_{\mu}{}^{\mu}E^{(1)}_{\rho\nu}+\Gamma^{(1)\rho}{}_{\mu\nu}E^{(1)\mu}{}_{\rho}.$$

`E^(2)` was taken as any symmetric, local, constant-coefficient Lorentz-covariant term quadratic in `h` with two derivatives (210 index contractions, rank 28 in the divergence). Parity-odd terms cannot cancel a parity-even right side. The equation is solvable for `γ=0` and has no solution for `γ≠0` (exact rank test modulo `2^31−1`; samples `(α,γ)=(0,1),(1,±1),(2,−1)`, and solvable pairs form a linear space containing `(1,0)`). So the countermodel to "no fixed background" satisfies the fourth premise of F02 only at linear order. A `Λ` term changes only the one-derivative part and does not remove the obstruction.

**(b) F04 and STO** (`27f8d86`, read only).

- C1 assumes Einstein gravity: confirmed. `c1_mean_curvature_vanishes` in `proofs/closure.py` starts from the trace of `G=(T−T̄g/4)/M²`. The Kaloper–Padilla paper itself was not opened here.
- Freezing `v/Λ_QCD` alone allows Brans–Dicke: correct. STO does not claim the opposite: `theory.md` says general relativity freezes `G`, `Λ` and every mass ratio, and E7(ii) names both ratios. Only the clause "all clock ratios are constant exactly when `v/Λ_QCD` is frozen" concerns one ratio.
- Stationary points: correct for one species with `H≠0`. For several species see G2.
- L16 docstring: not false. "`V'=−f n m0` balanced" is the right condition and can hold with constant `n` (static case). With `H≠0` it forces `f=0`, so it is incomplete for cosmology. A related weakness: "continuity holds exactly when the field equation holds" fails at `φ'=0`, because `cont=φ'·kg` vanishes for any `kg`. The code tests the frozen case only at `f=0`.

**(c) Split verdict on the identity.** The proof inside `aR_μν+(bR+c)g_μν` is complete, given a solution with non-constant trace of `T`. UNRESOLVED for general `E` is right.

**(d) Other theories.**

- Trace-free with `∇T=0`: not a different classical theory. It is Einstein with `Λ` as initial data. It changes the source law as well as the identity.
- Rastall: the same equations as Einstein with `T'`. It differs only if `T` is identified independently. It drops matter conservation as well as the identity, so it needs matter without an invariant action.
- `G+F[g]g` with constant functional: the local equations are Einstein's. See G1.

**(e) Numbers.** Checked in the PDF text of the sources, all agree: Cassini `γ−1`, `β−1` and `ω>40000` (arXiv:1403.7377); speed interval (1710.05834); `κ_D` and `α0²<2×10⁻⁵` (1205.1450); `38.6 μm` (2002.11761); Bayes factors (1811.00364). Curiel's Theorem 1 (1601.03032) was opened for its hypotheses.

**(f) Weak field.** `∇²Φ=κc⁴ρ/2−Λc²` and `κ=8πG/c⁴` are correct. See E2 for `Ψ`.

## Findings

### ERROR

- **E1. "No fixed background: NEEDED"** (case page, F05 matrix). The only countermodel violates the full identity `∇E≡0` at second order. Under the plan's rule the verdict is UNRESOLVED. The second-order result points toward redundancy near flat space; it is not a proof. NEEDED stays valid for the linear question of F01.
- **E2. F05: "The `ij` equations give `Ψ=Φ`".** False for `Λ≠0`. Outside matter `Φ=−Λc²r²/6` and `Ψ=+Λc²r²/12` (exact de Sitter in isotropic radius). Say `Ψ=Φ` for `Λ=0`.
- **E3. F03 §3, compact fifth direction.** Without stabilization the zero mode is a massless scalar. Pure five-dimensional gravity on a circle then gives Brans–Dicke with `ω=0`, `γ=1/2`, at every range and every size `L` (standard Kaluza–Klein result, source not opened). The observable is not only a short-range correction. F05's "every exit with a continuous parameter has a limit that reproduces these" fails here unless a stabilization is added and named.

### GAP

- **G1. Locality.** `G+F[g]g` has the form `G+Λg=κT` with constant `Λ`, so it does not break the target of the matrix. It breaks only "`Λ` independent of history". A countermodel needs changed local equations, for example a transverse `□⁻¹R` term (not checked). "Second order" is undefined for such a term, so the two premises are not cleanly separate. F03 §5 also gives no observable, which the plan asks for.
- **G2. Frozen sector, several species.** Expanding dust forces only `V'=0` and `Σ n_i0 m_i'=0`, because all species dilute as `a⁻³`. "`m'=0` for every species" needs an added premise: every matter content, or separately placed bodies.
- **G3. Metric only.** Brans–Dicke does not satisfy `∇E≡0` identically: the metric equation is conserved only on the scalar equation. Restate that premise as "identically on the equations of the other fields". Then the countermodel is sound. The same applies to the two-scalar model.
- **G4. Unlisted premises.** The case page omits "`E=κT` with `T` the matter stress tensor" and `a≠0`. With `a=0` the theorem allows `bg=κT`, so the two-sentence answer needs `a≠0`. F03's "each entry drops one premise" is not true of §4.
- **G5. Untested claims.** `F04.py` does not check the two-scalar cancellation, which carries the COUNTEREXAMPLE outcome. `F05.py` does not check the `ij` equations. Both are checked in the review script.
- **G6. Evidence for "identity NEEDED without conservation".** Massive gravity also has a fixed background. A countermodel keeping the other premises is `R_μν=κT_μν` with non-conserved `T`.

### WORDING

- W1. F02: "For `λ=−¼` the trace forces `T=0`" means the trace of `T`.
- W2. Case page: "both ratios, not only `v/Λ_QCD` of E7" reads as if STO froze one. STO's `correspondence.md` §2 does say that gravity "then carries one extra scalar" with both ratios constant; that sentence is unclear in the input.
- W3. F04: the compensator kinetic term `+(∇χ)²/2` has the ghost sign in `(−,+,+,+)`. It is harmless because `χ` is pure gauge, but should be said.
- W4. F04 two-scalar model: matter stress is not conserved by itself, since `v` depends on `χ`. Only the total is.
- W5. F05: the Bayes factors assume the source position fixed to NGC 4993.
- W6. F05 says FR08 had no result. `reconstruction/FR08.md` now exists; update or date the remark.

## Verdict per premise (case page table)

| premise | author | review |
|---|---|---|
| metric only | NEEDED | agree, after G3 |
| no fixed background | NEEDED (linear) | **UNRESOLVED** for the listed premises (E1) |
| at most second derivatives | NEEDED | agree |
| locality | NEEDED | **UNRESOLVED** as argued (G1) |
| `D=4` | NEEDED | agree; fix the compactification text (E3) |
| symmetric left side | REDUNDANT | agree (imported theorem) |
| action | REDUNDANT (4D theorem) | agree (imported theorem) |
| identical divergence-freeness | split | agree; change the evidence (G6) |
| matter conservation | REDUNDANT | agree |
| equal coupling | REDUNDANT | agree, given total conservation and a species-blind left side |
| minimal coupling, connection | UNRESOLVED | agree |

## Second round · 2026-12-24

Scope: only the analytic second-order obstruction added to [F01](F01.md). The other first-round findings were not rechecked.

**Verdict: the proof is correct.**

- Connection terms. The second-order part of $g^{\mu\lambda}\nabla_\lambda E_{\mu\nu}=0$ gives the displayed formula, with the signs as written. With $\partial^\mu E^{(1)}_{\mu\nu}=0$ the right side equals pointwise
$$\partial_\lambda\Big(h^{\mu\lambda}E^{(1)}_{\mu\nu}-\tfrac12h\,E^{(1)\lambda}{}_\nu\Big)+\tfrac12\,\partial_\nu h^{\rho\mu}E^{(1)}_{\rho\mu}.$$
  Checked exactly in momentum space with a generic transverse $E^{(1)}$.
- Boundary terms. $h$ has compact support. $E^{(2)}$ is local, quadratic in $h$ and its derivatives, so it vanishes outside that support. All boundary terms drop. A nonlocal $E^{(2)}$ is not covered.
- Test fields. $\gamma\int h\,\partial_\nu(\partial\partial h)=3\gamma\int a\,\partial_\nu\Box^2b$ is right for $h_{\mu\nu}=\eta_{\mu\nu}a+\partial_\mu\partial_\nu b$.
- A $\Lambda g_{\mu\nu}$ term in $E^{(1)}$ is self-adjoint and does not change the condition.

**It is exactly self-adjointness of $E^{(1)}$.** Write $B(q,h)=\int q^{\rho\mu}E^{(1)}_{\rho\mu}[h]$ and $B_a$ for its antisymmetric part. The condition is $B(\partial_\nu h,h)=0$ for all compact $h$. Replace $h$ by $h_1+h_2$ and use translation invariance, $B(\partial q,h)=-B(q,\partial h)$. This gives $B(\partial_\nu h_1,h_2)-B(h_2,\partial_\nu h_1)=0$, so $B_a(\partial_\nu h_1,h_2)=0$ for all $h_1,h_2$. With constant coefficients this forces $E^{(1)\dagger}=E^{(1)}$. The converse holds because the symmetric part of $B(\partial h,h)$ is a total derivative. So: an identity $\nabla^\mu E_{\mu\nu}\equiv0$ at second order requires a self-adjoint linear operator. No special test fields are needed.

| Class | Finding |
|---|---|
| ERROR | none |
| GAP | none in the proof. `F01.py` checks only the asymmetry of $E^{(1)}$ (item 5b), not the reduction of the connection terms; that step rests on the written argument and on this review. |
| WORDING | The boxed integral condition omits the factor $\tfrac12$ (harmless). State that $E^{(2)}$ local means compact support is inherited. "has not itself been reviewed" is now out of date. The equivalence with self-adjointness can replace the test-field step. |

The effect on the premise "no fixed background" is as F01 says: the linear countermodel has no second-order completion about flat space with $E[\eta]=0$. That does not prove the premise redundant.
