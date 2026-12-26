# R555 and selected R563 arithmetic audit · session 75

## Scope and replay

Reviewed the final R555 AZ4 correction and the selected R563 fifth-level variance upper bound. Replayed the four authorized checks: `.venv/bin/python -B experiments/R550/check.py`, then the corresponding `R552/check.py`, `R555/check.py`, and `R563/check.py`. All four exited 0. R555 output confirms `z'(1)=π/4`, the two-point determinant `729/262144`, and retains the unequal-profile negative control. R563 output confirms the fifth contrast's `25/256` coefficient and the `96/175` fifth-reading difference.

## Fixed continuous gate in R555

The corrected witness fixes one frequency parameter `p=π/4` for the whole exposure `r∈[2/3,4/3]`; the phase is `pr`, so `z(r)=sin²(πr/4)`. Since `z'(1)=π/4>0` and the exposure density is positive near `r=1`, `z` is nonconstant on positive measure. The normalized measure

`dμ=A r⁻² z² dw/d0`, where `d0=A∫r⁻²z²dw>0`,

has mass one, and `d1/d0=Eμ[z]`, `d2/d0=Eμ[z²]`. Therefore `d0d2−d1²=d0² Varμ(z)>0`. The factor `A` is required and present; `A` and all `d_i` are dimensionless under the declared record convention. The dark case `d0=0` is correctly excluded from normalization and gives zero moments directly. The `π/4` two-point control is also correctly fixed throughout its exposure and gives `729A²/262144>0`. No remaining mathematical correction to AZ4's fixed-phase or normalizer claims.

## R563 fifth-level variance normalizer and signs

For the shifted contrasts, `d1=A∫r⁻²z³dw`, `d2=A∫r⁻²z⁴dw`, and `d3=A∫r⁻²z⁵dw`. Normalize the positive measure by `d1`, not by `d0`: `dν=A r⁻²z³dw/d1`. Then `d2/d1=Eν[z]`, `d3/d1=Eν[z²]`, so

`d1 d3−d2²=d1² Varν(z)≥0`.

On support radius `h`, `|z'|≤p` gives range at most `2ph`; Popoviciu gives `Varν(z)≤(ph)²`. Thus the stated upper bound `d1d3−d2²≤d1²(πh/2)²` follows for `p≤π/2`. At a dark gate `d1=0`, all three moments vanish and the inequality holds without dividing. Units are consistent: `d_k` have the same dimensionless reading units, both sides are squared-reading units, and `p,h,z` are dimensionless. If the record were rescaled, the right side must carry the same squared scale through `d1²`.

The fifth contrast row has `+25/256` multiplying `y5`; the two aligned records differ by `d3=227/448−29/64=3/56`, hence `y5(II)−y5(I)=(3/56)(256/25)=96/175>0`. The sign and scale are correct. For the shaped gate, the `r⁻²` factor cancels against the `r²` density, leaving a normalized measure; the arithmetic bounds remain in units of `A` and `A²` as appropriate.

## Mandatory corrections

No mandatory arithmetic, sign, or normalization correction found in the selected amendments. Keep the bound conditional on common normalized exposure, positive response weights, common origin, the stated phase band, and the shifted-contrast definitions. The exact checker does not itself establish the prose variance theorem or physical gate model; the short derivation above supplies the arithmetic review only.
