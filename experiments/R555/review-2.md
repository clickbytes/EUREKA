# R555 second independent review · Session 75

Reviewed the replacement at `4d52bad`, focusing on whether a single physical phase parameter is fixed throughout one continuous gate and whether the induced probability measure is normalized correctly.

## Findings

The corrected AZ4 now fixes one `p=π/4` throughout the entire exposure `r∈[2/3,4/3]`. The phase is `pr`, not an independently varying phase or a second mass. Since `z'(1)=π/4≠0`, `z(r)=sin²(pr)` is nonconstant on a neighborhood with positive gate weight. The normalized measure is correctly

`dμ = A r⁻² z(r)² dw / d0`, where `d0=A∫r⁻²z²dw`.

Thus `μ` has total mass one when `d0>0`, and `d1/d0=Eμ[z]`, `d2/d0=Eμ[z²]`; the determinant is exactly `d0² Varμ(z)>0`. The factor A is necessary in the numerator and is correctly present in the replacement. The separate two-point witness is exact and also uses one fixed p; its determinant arithmetic checks.

The earlier changing-phase control and initial wrong determinant remain documented as failed controls in the run log. They must not be silently promoted to evidence; the current fixed-phase assertion repairs the actual AZ4 premise. One scope caution: a continuous exposure in r does not imply a continuous phase interval if the gate/profile itself is singular, but the selected uniform positive density and fixed nonzero p do give the required nonconstant distribution here.

## Checker

Command: `.venv/bin/python -B experiments/R555/check.py`

Full output:

```text
PASS frozen raw contrasts and exact rational coefficient control
PASS direct sin^2 double-angle identities for j=1..4
PASS preserved two-mass point claim: y/A = (1/3, 5/24, 1/9, 5/96) and raw determinant = A**2/1024
PASS one-mass continuous analytic phase: z'(1) = pi/4, hence weighted variance and determinant are strictly positive
PASS two-point exposure r=1±1/3: moments = (117/512, 279/2048, 765/8192) determinant = 729/262144
PASS unequal-profile exact negative control: determinant = -121*sqrt(2)/5184 - 61/3456 - sqrt(2*sqrt(2) + 4)/288 + 23*sqrt(sqrt(2) + 2)/1296
```

No mandatory correction found for the replacement's fixed-phase or A-normalization claims. This review verifies the stated algebra, not the physical gate calibration or clock law.
