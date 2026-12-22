# R164 · Arm 3: finite-duration persistence of a fourth tilt coefficient

## Claim

Let a selected smooth tensor have compact spatial support inside `|x|≤R` in one rest frame. The total is static dust of energy `W`, and selected and complementary tensors satisfy DEC at every event. Use `x⁰=ct`, `f=S_n/c`, and signed tilt `β`. Known side terms are assumed subtracted; for support compactly inside the device they vanish. Define the cap energy

`A(β,s)=∫[u(s−βx/c,x)+β f(s−βx/c,x)]dV`.

If the fourth Taylor coefficient `C₄(s)=∂_β⁴A(0,s)/4!` is the same constant `J/8` for every center time in an interval of duration `T`, then

`|J| ≤ 280 W/[c⁴T⁴] · [ (4+4/√5)R⁴ + (13/40)cTR³ ]`.

Equivalently the long-window leading term is `91 WR³/(c³T³)` with an additional explicit `O(T⁻⁴)` term. This is a conservative outer bound from one time test function, not a sharp optimum. It retains the selected energy flux through the DEC term `13cTR³/40`.

## Derivation with flux retained

For `n≥1`, put `U_n(s)=∫xⁿu(s,x)dV`, `F_{n−1}(s)=∫x^{n−1}f(s,x)dV`, and `G_n(s)=∫xⁿg(s,x)dV`, where `g=∂ₜu+∇·S` is the local power density in W/m³. Expansion at zero tilt gives the coefficient

`a_n(s)=(-1)^n[U_n^(n)(s)/(n!cⁿ) + F_{n−1}^(n−1)(s)/((n−1)!c^(n−1))]`.

The moment balance, including the side term if present, is

`U_n' = G_n + ncF_{n−1} − ∮xⁿ S·n_out dA`.

Thus, after subtracting known side flux and writing `G_n^eff=G_n−∮xⁿS·n_out`, repeated differentiation cancels the entire `F` term:

`a_n(s)=(-1)^n (G_n^eff)^(n−1)(s)/(n!cⁿ)`.

This checks the factorial and sign. For `n=4`, `C₄=J/8` implies `(G₄^eff)'''=3Jc⁴`. Hence on the persistence interval, after shifting its origin to zero, `G₄^eff(s)=Jc⁴s³/2+q₂(s)` with `q₂` of degree at most two.

Use the cubic Legendre test `ψ(s)=P₃(2s/T−1)`, `P₃(z)=(5z³−3z)/2`. It annihilates `q₂`, and exact integration gives `∫₀ᵀψ(s)s³ds=T⁴/140`; therefore

`|∫₀ᵀψG₄^eff ds|=|J|c⁴T⁴/280`.

The moment balance also gives `G₄^eff=U₄'−4cF₃`. Joint DEC with static total implies `|u|≤w` and `|f|≤w/4`, so `|U₄|≤WR⁴` and `|F₃|≤WR³/4`. Integrating the first term by parts,

`|∫ψG₄^eff| ≤ WR⁴(|ψ(0)|+|ψ(T)|+∫|ψ'|ds) + cWR³∫|ψ|ds`.

Here `|ψ(0)|=|ψ(T)|=1`, `∫|ψ'|ds=2+4/√5`, and `∫|ψ|ds=13T/40`. Combining yields the claim. The dimensions are consistent: both sides of the tested moment equation have units J·m⁴; `J` is an energy and `c⁴T⁴` has units m⁴.

## Scope and limitation

The result concerns pointwise-in-center-time persistence of the fourth Taylor coefficient at `β=0` over a full interval. A value at one instant, a time average, or a coefficient inferred from finitely many nonzero tilts does not imply the cubic source-moment identity over that interval. Smoothness is needed for the tilt and time derivatives. Without the static-total DEC bounds (or replacement bounds on `U₄` and `F₃`) arbitrary rapid local exchange can make source derivatives large, so this argument gives no duration constraint. The Legendre witness is not claimed to optimize the numerical constants; it supplies a rigorous finite-duration outer bound while keeping nonzero flux.

## Exact control

Run `.venv/bin/python experiments/R164/duration.py`. It checks polynomial annihilation, the exact cubic response, and the total-variation and L1 constants of the time test. The DEC and moment-bound steps are analytical; there is no sampling or fitting.
