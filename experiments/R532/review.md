# R532 independent review

Reviewed the frozen plan, AD1–AD5 derivations, checker, results and run record. Replayed `.venv/bin/python -B experiments/R532/check.py`; all PASS lines returned with exit status 0.

## Verdict

**No mandatory correction found.** The positive-profile inverse, power-zero branches, regularity distinctions and finite-sample counterexample are correct within the stated one-field pointwise premise.

## Checks

- When P(u)>0, u′ cannot vanish, so its sign is constant on a connected interval. The signed integral χ(u)=∫du/√P has derivative dχ/dx=sign(u′); it is strictly invertible and leaves only a canonical-coordinate translation/reflection once a branch is fixed. With continuous P>0, χ and its inverse are C¹; stronger smoothness is not automatic. The notes state that distinction.
- For P=C|u−u₀|ᵖ, the distance integral is C⁻¹ᐟ²∫δ⁻ᵖᐟ²dδ. It converges precisely for 0<p<2. Integrating gives exponent q=2/(2−p) and coefficient ((2−p)√C/2)^q as written. For p=2 the solution is exponential near zero; for p>2 the integral diverges by a power. A positive branch therefore cannot reach zero at finite x for p≥2; the constant u₀ solution remains.
- For 0<p<2, q>1 makes the one-sided branches C¹ at a finite zero and allows independent sign choices on each side plus arbitrary plateau width. The second derivative scales as |x−x₀|^(q−2): it diverges for p<1, has finite nonzero curvature for p=1, and tends to zero for 1<p<2. Thus the stated C² exclusions and remaining branch/waiting freedoms follow. For p=1, same σ on both sides gives the matched-curvature turn; crossing flips curvature and fails C².
- In AD5, the finite-node product is nonnegative, vanishes at every sampled uⱼ and is strictly positive on an open subset of [0,1]. Therefore Pλ agrees at all nodes but its positive width integrand is strictly smaller on that subset. The separate x(t)=vt example correctly distinguishes field-space width from elapsed time.

The checker’s symbolic controls are consistent with the written proof; the p<1 blowup and strict integral inequality are proof steps rather than a numerical search. No physical law or trajectory is inferred from sampled data.
