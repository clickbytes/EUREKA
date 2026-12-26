# R561 · Profile uncertainty around the all-frequency gate conjecture

Executed the committed plan at EUREKA `f8aee60aead5e69567b57982bde467b45ae1ccef`, branch `research/R549-four-gates`. The protocol is `PLAN.md` (E-518). No other repository files were changed. The relevant predecessor definitions are R554@`f8aee60` (contrast definitions and positive regular point model), R555 (common relative gate law), R558 (moment interpretation), and the R559 plan at this same commit. Read-only physical context is STO `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. R559 has no execution record at this checkout; its target is therefore treated as a conjecture, not a result.

## Premises, symbols and scope

Use the conditional regular matter-era response at proper times `jT`, `j=1,...,4`, with `T>0`, `p=ωT>0`, one common additive zero `b`, and dimensionless readings and calibrated amplitudes. For point gates, `y_j=b+A sin²(jp)/j²`, `A>0`. For the common finite gate law from R555, let `r=t/(jT)` have a normalized nonnegative law `w` supported on `[1−h,1+h]`, `0≤h<1`; then

`y_j=b+A ∫ sin²(jpr)/(j²r²) dw(r)`.

The R554 raw contrasts are `d0=y1−y2`, `d1=3d0/2−9(y1−y3)/16`, and `d2=(y1−y4)/4−5d0/4+2d1`. For a point gate, direct double/triple/quadruple-angle identities give `d_k=A z^(k+2)`, `z=sin²p`, `k=0,1,2`; hence `d1/d0=z` only when `d0>0`. For a common profile, R555 instead gives `d_k=A∫r⁻² sin^(4+2k)(pr)dw`; normalizing by `d0` makes `d1/d0` the mean of `sin²(pr)` under the positive measure proportional to `r⁻²sin⁴(pr)dw`. Zero `d0` is a dark/zero-response branch and cannot be normalized.

The R561 plan’s density `r²/Z dr` is a known positive reference gate. It induces the weighted phase measure above after multiplication by `r⁻²sin⁴(pr)`. Thus its mean depends on p and the interval endpoints; it is not the unweighted mean of `sin²x`. A threshold statement about reaching `z=3/4` needs an explicit map from the gate interval to phase and control of the weighting. The conjecture “reaches `z=3/4` ⇒ mean > 1/2” is not established by the trigonometric identity alone.

## Five planned targets

**BF1 — common reference gate and contrasts (completed).** The four linear contrasts annihilate `b`. For the kernel, `sin²(jpr)/(j²r²)=[1−cos(2jpr)]/(2j²r²)` exactly. Applying the contrast coefficients to this identity yields the common-profile moments stated above. No sign or normalization division is used at a dark branch.

**BF2 — independent density perturbations (incomplete).** If gate j has its own normalized density `w_j`, then the four readings contain four separate integrals. The common positive measure in BF1 disappears, so the moments are no longer moments of one variable under one measure. A sufficient local error statement is available: if `w_j=(1+ε_j)w_0` with `∫ε_j dw_0=0` and `|ε_j|≤ρ<1`, then for any bounded gate kernel `g_j`, `|∫g_j dw_j−∫g_j dw_0|≤ρ∫|g_j|dw_0`. The induced contrast perturbations obey `|δd_k|≤ρ Σ_j |c_{kj}| ∫|g_j|dw_0`, with `c_k` the exact contrast row. This is an absolute bound, not a relative bound on `d0`; near nodes `d0` can approach zero and no uniform ratio/mean margin follows. No deterministic R561 allowance for independent profiles was frozen, and no strictly positive universal margin was proved. Target incomplete.

**BF3 — eliminate amplitude and zero (incomplete).** `b` cancels exactly in the contrasts. For common-profile records with `d0>0`, a global positive amplitude also cancels from `d1/d0`. For independent profiles, the contrasts are not a shared moment sequence; amplitude cancellation does not recover the mean interpretation. A lower bound on `d0` or a separately proved contrast gap is needed to turn absolute profile bounds into a stable amplitude-free ratio. Neither is supplied for all p>0. Target incomplete.

**BF4 — mismatch robustness or counterexample (incomplete, with a limited obstruction).** The exact control in `check.py` verifies the R554 positive two-node determinant `1/1024` for moments `(1/8,1/16,5/128)`. This confirms that positive multi-phase records can have nonzero variance; it does not challenge the single-response implication. The design interval `[-π/4,π/3]` has exact integral of `f(x)=sin⁴x(sin²x−1/2)` equal to `7π/96−5/48−9√3/128`. This is a useful exact sign control for a *uniform phase-coordinate* integral, but it does not represent the R561 `r²/Z` density after the additional `r⁻²sin⁴(pr)` weighting. Consequently it is not a counterexample to the frozen conjecture. The requested interval-wide proof or valid positive witness remains unresolved. Target incomplete.

**BF5 — gain, shape uncertainty and varying exposure coordinates (incomplete).** A common exactly constant positive gain rescales all `d_k` and cancels in `d1/d0`; a common additive zero cancels before normalization. Independent gate shapes do not share that cancellation structure. Changing exposure coordinates also changes phase and envelope together. High-frequency aliases make bounds based only on a small phase displacement nonuniform in p unless a frequency domain or derivative budget is declared. The plan declares p>0 without an upper bound and does not specify a perturbation metric/size for the independent profiles. No high-frequency uniform robustness result follows. Target incomplete.

## Derivation and limitations

For `q_j(r)=sin²(jpr)/(j²r²)`, the trigonometric identity gives the raw gate average directly. The contrast rows are `(1,−1,0,0)`, `(15,−24,9,0)/16`, `(14,−28,18,−4)/16`. Substitution for a single point phase reduces by angle identities to `(Az²,Az³,Az⁴)`. With a shared w, linearity permits each contrast to pass under the same integral, giving `A∫r⁻²(sin⁴(pr),sin⁶(pr),sin⁸(pr))dw`. With four independent `w_j`, each row instead becomes `AΣ_j c_kj∫q_j dw_j`; there is no common integral to factor. This is the precise obstruction to transferring the ideal mean theorem without additional profile bounds.

The local perturbation inequality in BF2 follows from `dw_j=(1+ε_j)dw_0` and the triangle inequality. It is valid for normalized densities with a bounded relative Radon–Nikodym perturbation. It gives no uniform exclusion because the normalization denominator `d0` can be arbitrarily small at dark phases. No claim is made that the independent-profile perturbation can attain a particular sign or defeat a specified positive margin; that needs a separate exact witness or a uniform lower bound.

These are mathematical statements conditional on the regular response, common zero, positive calibration and declared gate laws. They do not establish that a physical clock follows this response, that the matter-era origin is realized, or that a clock has the proposed density. No data, fitting, simulation, external research, physical acceptance, or novelty claim is involved. Exact checks cover only the coded identities and rational control, not arbitrary TeX or the universal conjecture.

## Reproduction

From the repository root, using Python 3.12.16 and SymPy 1.14.0:

```sh
.venv/bin/python -B experiments/R561/check.py
```

Full output and the execution record are in [RUN-001.md](RUN-001.md); the complete captured result is [results.txt](results.txt).
