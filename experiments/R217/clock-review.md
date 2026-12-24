# R217/F04–F05 · Independent endpoint and calibration review

Reviewed [clock derivation](clock.md) against frozen protocol cf6864148e13ad9b7e909998f624f950d072827f, [R199/F01](../R199/RUN-001.md#f01--remove-the-actions-before-taking-ratios), [R215](../R215/RUN-001.md) and STO S2–S4 at 27f8d868ed16cc121bd908dd641cb5859611d6a4. Scope is instantaneous co-located mass-proportional rates with positive fixed species gains and positive common event factors, and prescribed smooth positive mass fields. No rate law for an arbitrary transition, no integration over unknown windows and no upstream modification.

## Finite-point inversion and sufficiency

For fixed nonnegative nonzero row C_s=(a_s,b_s), write q_s(z)=a_s+b_s z. With z>0 all q_s are strictly positive. The observed double ratio between events P and Q, using reference species j, is

```text
D_s = q_s(z_Q) q_j(z_P) / [q_s(z_P) q_j(z_Q)].
D_s-1 = (b_s a_j-a_s b_j)(z_Q-z_P) / [q_s(z_P) q_j(z_Q)].
```

The numerator follows by expanding the two cross products. For pairwise independent rows i,j,k, set d_s=b_s a_j-a_s b_j. If both D_i,D_k differ from one, then

```text
R = (d_k/d_i) (D_i-1)/(D_k-1) = q_k(z_P)/q_i(z_P)
z_P = (a_k-R a_i)/(R b_i-b_k)
r_Q = D_i q_i(z_P)/q_j(z_P)
z_Q = (a_i-r_Q a_j)/(r_Q b_j-b_i).
```

All signs are correct even when d_i,d_k have opposite signs. A finite accepted solution must have both z values strictly positive, finite, and both observed D values reproduced. If a candidate denominator vanishes while the corresponding numerator also vanishes, the two rows in that inverse would be proportional. This is ruled out by the pairwise independence premise. A zero denominator therefore excludes a finite positive solution. Endpoint zero or infinity is excluded even when the ratio itself stays finite. For positive z, every q_s is positive and the coefficient gains needed to match the original full rate table can be constructed. Choose arbitrary positive common factors h_P,h_Q with

```text
h_Q/h_P = [R_j(Q)/R_j(P)] q_j(z_P)/q_j(z_Q)
k_s = R_s(P)/[h_P q_s(z_P)].
```

The factor h includes the unknown Lambda in kg, and any dimensionless common event factor. These choices reproduce the P rates directly and the Q rates by the double-ratio identities, including the reference. This establishes sufficiency for the original rate table within the exact model. It does not infer a field evolution between endpoints. A smooth positive interpolation of z and Lambda between two distinct spatial events is always possible if the two endpoint values are accepted, absent additional field equations or constraints.

If D_i=D_k=1 the data force z_P=z_Q but leave this common value arbitrary. If just one D equals one, reject. If one pair is proportional, the double ratio for that pair must be one and there is no informative second independent contrast. In the chosen reference notation this means D_i=1 if i and j are proportional, D_k=1 if k and j are proportional, or D_i=D_k if i and k are proportional. One nonproportional pair with unknown relative gain has a one-dimensional ambiguity when there is an interior positive solution. This follows by perturbing z_P within a sufficiently small interval and applying the continuous inverse to r_Q=D_i q_i(z_P)/q_j(z_P); both endpoints remain positive and finite. For a known relative gain one independent pair determines z already. A species-specific gain varying between the events changes the double-ratio equations. A common factor may vary freely.

### Pure-row control with negative determinants

Take reference j=(0,1), i=(1,0), k=(2,3), z_P=3/2 and z_Q=3/4. Direct q evaluation gives d_i=-1, d_k=-2, D_i=2 and D_k=17/13. The inverse gives R=13/2, z_P=3/2, r_Q=4/3 and z_Q=3/4. The example uses arbitrary positive species gains and unequal common event factors in the executable control. Reversal of the events gives the reversed endpoints. It specifically checks the reference whose response vanishes in the zero-scale limit.

## Relation to R199

R199 applies to matched integrated count columns with pure first and second rows (Lambda and v actions) and mixed third row. The unknown fixed calibration yields C=alpha A+beta B with strictly positive alpha,beta, so exact columns admit one common positive calibration line in (B/A,C/A). Its two-column result does not by itself identify instantaneous rates or the history within a window. Our endpoint model with j=(1,0), i=(0,1), k=(1,1) reduces to the same positivity condition expressed through changes:

```text
D_p=z_Q/z_P,
D_m=(1+z_Q)/(1+z_P),
z_P=(D_m-1)/(D_p-D_m),
z_Q=D_p z_P.
```

At D_p unequal to one, a positive finite solution exists exactly when D_m is strictly between 1 and D_p. Equality D_m=1 would require a zero pure contribution or stationary ratio; equality D_m=D_p would require the other pure contribution to vanish. Neither is allowed in the nonstationary model. If D_p=1, only D_m=1 is admitted and the ratio remains unknown. This is equivalent to positive intercept and slope in R199 under its stated pure/mixed row assumptions. The general known nonproportional three-row version here extends that exact two-column algebra. R199's integrated uncertainty certificate, variable action interpretation and interval endpoints cannot be carried over without corresponding observation premises. The known rows and constant gains are essential for the endpoint identification in F04.

## Reparameterization and what a fixed row means

F05 employs B=[[1,-epsilon],[0,1]], so C'=C B^-1=(a,b+epsilon a). For epsilon>0 and z<1/epsilon each scale stays positive and each row remains nonnegative and nonzero. Every mass equality follows exactly. Differentiating delta'=delta-ln(1-epsilon z) gives

```text
q'=q/(1-epsilon z)
H'=H/(1-epsilon z)+epsilon z q q^T/(1-epsilon z)^2.
f_s'=f_s+epsilon z(1-f_s).
```

The Hessian term sign is positive for this transformation. For all fractions in [0,1], f_s' is a convex combination of f_s and one, since epsilon z lies strictly in (0,1). These bounds establish positivity including the pure branches. Substitution gives identical first and second log mass-ratio derivatives, even though the recovered q,H change. The kinetic action, forces and stipulated mass-proportional rates agree because each full mass function agrees. This holds pointwise on the admissible neighborhood; the singular surface epsilon z=1 is excluded. No distinct physical theory or genuine symmetry of STO follows without allowing its physical scale definitions and response coefficients to transform.

A fixed pure-v row (0,b) remains numerically fixed for this transformation, so one such known row leaves this obstruction even if its gain and absolute mass are independently known. For a fixed pure-Lambda row, use the lower triangular transformation v'=v-epsilon Lambda instead, requiring z>epsilon. Two fixed independent coefficient rows eliminate this constant linear reparameterization **when both masses are held pointwise fixed**, because the two equations C B^-1=C force B=I. This argument alone does not remove alternative endpoint reconstructions under unknown relative gains and observations of only two species, where absolute masses need not be held fixed. The F04 calibrated-row endpoint result supplies the additional third contrast. If absolute masses for two independent calibrated rows are measured, direct inversion of the fixed 2x2 matrix determines both scales.

The independent algebraic and exact witness controls pass via `.venv/bin/python experiments/R217/clock_review.py`.
