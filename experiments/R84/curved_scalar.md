# R84 · T01–T02 curved nonminimal scalar

## Scope and pinned source status

Natural units, signature −+++, four spacetime dimensions, and curvature convention for which the Einstein-Hilbert action is `+(2κ)⁻¹∫√−g R` and variation gives `G_ab=κT_ab`. Assume smooth φ, differentiable V, constant real ξ, and no quantum anomaly. The action is

`S = ∫√−g [R/(2κ) − (∇φ)²/2 − V(φ) − ξRφ²/2]`.

This task derives consequences of that action; it does not assert that it is the unique matter model. Pinned STO at `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `proofs/trace.py` (SHA-256 `4c9bca2a7b63b38210cee5b367d4c600613c293aa8e9b270ee013b24526b6ab0`), proves the flat-space T2 trace for its stated improvement convention, including `T=(6ξ−1)(∂φ)²+(6ξ−2)m²φ²` on `□φ=m²φ`. R83 T01–T02 records the flat conformal specialization and periodic-mode controls. Those pinned results do not themselves prove the curved extension or effective gravitational coefficient below.

## T01 · Curved on-shell Hilbert trace

Define `X = ∇_aφ ∇^aφ`. Varying the full scalar action with respect to the metric gives

`T_ab = ∇_aφ∇_bφ − g_ab[X/2+V] + ξ[G_ab φ² + g_ab □(φ²) − ∇_a∇_b(φ²)]`.

The scalar equation is `□φ − V'(φ) − ξRφ=0`. The trace before using that equation is `T = −X−4V + ξ[−Rφ²+3□(φ²)]`. Since `□(φ²)=2X+2φ□φ`, substitution gives the full on-shell result

`T_on = (6ξ−1)X − 4V + 6ξφV' + ξ(6ξ−1)Rφ²`.

For `V=m²φ²/2`, this becomes `(6ξ−1)X +(6ξ−2)m²φ² + ξ(6ξ−1)Rφ²`, which reduces exactly to the pinned STO flat T2 formula at `R=0`. At `ξ=0`, `T_on=−X−4V`; at `ξ=1/6`, `T_on=−4V+φV'`. Thus a massless conformal scalar with quartic `V=λφ⁴/4` has vanishing classical on-shell trace, while a massive quadratic potential gives `−m²φ²`. Curvature does not add a trace term at conformal coupling. A generic potential at `ξ=1/6` need not be traceless.

## T02 · Effective Einstein coefficient and its zero

Write `T_ab=T_ab^(0)+ξ[G_abφ²+g_ab□(φ²)−∇_a∇_b(φ²)]`, where `T^(0)` is the canonical scalar tensor. Einstein's equation is therefore equivalent, without dividing by a field-dependent quantity, to

`F(φ) G_ab = T_ab^(0) + ξ[g_ab□(φ²)−∇_a∇_b(φ²)]`,

with `F(φ)=κ⁻¹−ξφ²`. Equivalently, `κ_eff(φ)=1/F(φ)` only on the domain `F≠0`. In conventions where `M_Pl²=κ⁻¹`, the coefficient is `M_Pl²−ξφ²`. In natural units `[φ]=mass`, `[κ]=mass⁻²`, so `F` has dimension mass² and `κ_eff` mass⁻².

At `F=0` (possible for ξ>0 and `φ²=(κξ)⁻¹`; impossible for ξ≤0 and κ>0 except no finite φ when ξ=0), the division defining `κ_eff` is invalid. The undivided tensor equation requires its entire right-hand side to vanish there. Its trace gives the necessary compatibility condition `−X−4V+3ξ□(φ²)=0`; that condition alone is not sufficient for the tensor equation. The vanishing coefficient does not, by itself, prove a singular solution or a physical instability. For `F<0`, the algebraic coefficient has the opposite sign, but stability and admissibility require further dynamical analysis.

This is a rearrangement of Einstein's equation for the declared action, not an independent field law. No new source status is claimed.

## Check

Run `.venv/bin/python experiments/R84/curved_scalar_check.py`. It symbolically compares the curved trace with the direct variation trace after the scalar equation, checks the flat T2 and ξ=0/1⁄6 limits, verifies the trace of the rearranged Einstein equation, and confirms the zero-coefficient compatibility limitation and dimensions are represented symbolically. The script does not prove the tensor variation or physical stability.

## Check development note

The first control draft compared the on-shell trace of the full stress tensor directly to the trace of the rearranged right-hand side. That dropped the moved term `ξRφ²` and failed symbolically. The assertion was corrected to compare the right-hand-side trace with `T_on+ξRφ²`, consistent with moving `ξφ²G_ab` to the left. The final script exits 0.
