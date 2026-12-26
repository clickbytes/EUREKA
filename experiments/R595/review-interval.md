# Independent challenge · shared origin, signed tails and registration

[Protocol](PLAN.md) item 1 · [inversion](D2-01.md) · [arithmetic](shape_price.py). Reviewer clock77 wrote the separate P188 transfer and earlier D1-01 calibration challenge. I did not implement this profile projection or choose its five labels. The three historical markers and prior ink challenge were known. Internal analytical review after seeing the answer. No fresh acquisition, external referee decision, material interpretation or owner approval.

## Audit of the common origin

Let $U_i=V_w(x_i-d)$, $L_i=V_w(x_i+d)$ on a decreasing branch and $s=1/G>0$, $z=b/G$. The units are inverse fN for s and one for z. An attainable common zero is precisely
$$s(y_i-e)-U_i\le z\le s(y_i+e)-L_i\quad\text{for every }i.$$
These are closed intervals. Comparing every lower endpoint to every upper endpoint gives ordered rows $a_{ij}s\le U_i-L_j$ with $a_{ij}=y_i-y_j-2e$. The diagonal is automatic, leaving twenty off-diagonal rows. All ten forward coefficients are positive for the tested ordinates and all ten reverse coefficients negative. Eliminating the single s between each upper and lower bound leaves one hundred constraints in w. This directly rechecks the orientation of both support corners. All forward upper bounds admit a positive s on the monotone gate. A negative slope row supplies an upper limit on w in the final nonnegative-slack convention of the note. During my inverse-gain replay I initially transposed the lower and upper tests, giving the impossible zero-width-support interval from +37.005 to −65.551. Restoring the sign when multiplying by a negative lower-row denominator fixes that error. This was my failed route, not a result of the packet.

Take s at a limiting intersection and z the largest lower endpoint. If z fits the smallest upper endpoint then **one** common b and G suffice, because the unknown radii can each be chosen by continuity inside their prescribed intervals. There is no independent b for each pair. Since the inequalities in $(s,z,w)$ are affine, the feasible segment between two such witnesses remains feasible, with s and z mixed in these inverse coordinates. This proves sharpness under the Cartesian support premise only. A shared origin of the distance scale is a different constraint from the common force bias. A distribution of actual radii across an exposure needs a different forward map.

## Challenge to unrestricted signs

The draft gates monotonicity before applying the projection. For these five rows at e = 2 fN and $0\le d\le0.061$, a stronger result can be obtained without first assuming monotonicity of the **mixture**. Write $t_i$ for any allowed actual positions and $\Delta_{ij}K=K(t_i)-K(t_j)$, ordered by true radius. The kernel-drop ratio
$$\alpha_{ij}=\frac{\Delta_{ij}K_1}{\Delta_{ij}K_0}$$
is the mean of $R(t)=(-K'_1)/(-K'_0)=e^{-t}(1+t+t^2/2)$ weighted by $2/t^3>0$ from $t_i$ to $t_j$. Since $R'=-t^2e^{-t}/2<0$,
$$\alpha_{12}\ge R(3.561)>0.3097> B_1/B_0>0.2884>0.1806>R(4.439)\ge\alpha_{45},$$
where $B_1/B_0=0.28842860\ldots$. The first and last observed drops remain strictly positive after both output errors, for either registration rule. Hence $A_0+A_1\alpha_{12}$ and $A_0+A_1\alpha_{45}$ are positive. Their convex combination $A_0+A_1 B_1/B_0$ is positive. This excludes every $G\le0$ even when the two gains carry opposite signs. The argument does not infer a sign from one absolute level.

For any actual ordered radii, $\Delta_{ij}V_w=(\Delta_{ij}K_0/B_0)[1+w(L\alpha_{ij}-1)]$ with $L=B_0/B_1$. For consecutive intervals ij and jk the derivative of their ratio of drops in w is positive wherever the denominator survives, because its sign reduces to that of $\alpha_{ij}-\alpha_{jk}$. At the proposed guard values $w_-=-1.69$ and $w_+=1.02$ all drops are positive throughout the support. Indeed at the most hostile near end for $w_-$ the negative slope divided by its inverse-distance counterpart exceeds 0.129. At the far end for $w_+$ the normalized level exceeds 0.115 and the normalized negative slope exceeds 0.40. The other endpoints remain positive.

Suppose an unknown signed profile fits the levels outside this guard. For the ratios below the denominator stays positive from any candidate yielding the required drops to the corresponding guard, because it is affine in w at fixed actual radii. For $w<w_-$ the first-to-next drop ratio must be even smaller than at the **same radii** at $w_-$. Even taking the maximum over the widest radius box at the guard gives
$$
\frac{\Delta_{12}V_{w_-}}{\Delta_{25}V_{w_-}}
\le \frac{H_{12}}{S_{25}}<0.34038
<0.34240<\frac{D_{12}-4}{D_{25}+4}.
$$
For $w>w_+$ use the later break, where the model is even steeper in drop ratio than the boundary:
$$
\frac{\Delta_{13}V_{w_+}}{\Delta_{35}V_{w_+}}
\ge \frac{S_{13}}{H_{35}}>3.04520
>3.02320>\frac{D_{13}+4}{D_{35}-4}.
$$
Here 4 denotes 4 fN. Both strict contradictions cover the midpoint and alternate ink data at the declared 2 fN. Thus the intervals for these rows exclude even signed-law solutions with a turnover inside a gate, **for these inputs**. For other radii, laws or larger budgets this strengthening needs a new proof. A negative inverse coefficient still implies a repulsive tail eventually, despite local positive readings. Monotonicity of a mixture is not required in the guard comparison at the unknown candidate. Monotonicity **is** used in bounding the values at the guard.

## Numerical replay and image challenge

I checked [Westphal et al., Fig. 3b and supplementary p. 11](https://arxiv.org/pdf/2009.09546v2#page=3) and used the [R594 challenge's printed raster sums and counts](../R594/review-profile.md) for the alternative rule. These are weighted plot means sharing the same processing as the midpoint version. I did not obtain independent raw bins. For each signed intercept inequality above I used rational distances and evaluated the dimensionless exponential by enclosing $\exp(-t/16)$ with alternating partial sums through terms 36 and 37. Raising the positive endpoints to power 16 bounds $\exp(-t)$. At these radii the unnormalized K₁ interval width is below $10^{-58}$. I used its midpoint at 90 decimal digits and eliminated inverse gain, independently of profile.py, then ran the provided profile script. These checks are arithmetic replays. The displayed approximations are not interval endpoints for instrument uncertainty.

| Support µm | Midpoint raw interval | Ink raw interval | Active lower-bound b rows at upper w | Active upper-bound b rows there |
|---:|---|---|---|---|
|0|[−1.271820096, 0.450413907]|[−1.269006753, 0.452151191]|2|1, 5|
|50|[−1.622482771, 0.929456597]|[−1.623534240, 0.934907388]|3|1, 5|
|60|[−1.676353698, 0.997544203]|[−1.677369659, 1.002880541]|3|1, 5|
|61|[−1.681540851, 1.004313103]|[−1.682553309, 1.009637870]|3|1, 5|

The largest lower and smallest upper z endpoints at each unrounded raw upper limit agreed within $10^{-80}$ in the independent replay. At 50 µm I recover $G=39.88708543$ fN and $b=-17.68879268$ fN for the original rule. This is a witness for an extremal inverse problem, not an external instrument calibration. $A_1/A_0=45.68087$ there. The kernel includes inverse square in units of millimetres divided by 1 mm, so the two coefficients and nominal drop are in fN. A rate entered as inverse metres would need a factor of $10^{-3}$ to multiply that dimensionless distance. Moving the nominal anchor as part of the denominator would change the estimand.

At 60 µm the pure exponential corner gives $Q=S_{13}/H_{35}=3.0171281990$ for w = 1. The error price $[Q D_{35}-D_{13}]/[2(1+Q)]$ is 2.005950 fN at midpoints and 1.993032 fN with all five ink means. Replacing the fourth reading alone cannot remove the former inequality. At 50 µm adding 1/18 fN per level to the 2 fN price moves the midpoint upper limit to 0.952864288. Adding 5/9 fN gives a formal upper value of 1.162003731 before physical clipping. That extrapolated endpoint lies outside the sign guard. Use the affine test on $0\le w\le1$ only for the broadened attractive claim. The ordering and b feasibility checks in recover are conditional on monotonicity. The assertion tolerance is an arithmetic guard and does not provide experimental slack. Later code using bound outside the current input support must validate entry ordering, ordinate errors, profile sign, homogeneity and domain separately.

## Hidden common calibration rival

A more restrictive adversary than independent level gains already destroys the result when the optical scale is left nonlinear. Give the detector the positive input $u=K_0(t)$ after one known unit conversion. Consider the same smooth transfer at every distance:
$$R(u)=(u+\sqrt u)e^{-1/\sqrt u},\qquad u>0.$$
Its derivative is $R'(u)=e^{-t}(1+t+t^2/2)>0$ with $t=u^{-1/2}$. Then $R(K_0(t))=K_1(t)$ identically. Add one offset and an exterior positive gain to this output. Even a prescribed local value and a positive derivative at one nonzero input can be imposed by these two constants while retaining a transformed pure finite-range profile. Such a law violates a globally affine reader but obeys positivity of local gain at every level. For any positive pair mixture a convex combination of the identity and R furnishes the corresponding witness up to scale. This is an analytical rival only. It is not evidence that the measured cubic correction was wrong.

**Verdict.** Conditional pass for the published script's declared scope and the signed intervals, including a stronger sign exclusion at the primary five-level support. Absolute calibration, shared geometric covariance, material transfer, nonuniform masks and a joint error budget remain independent scientific inputs. No gravitational exclusion, new evaluation pass or transfer to a single preferred theory.
