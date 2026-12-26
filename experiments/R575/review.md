# Independent review · R575 (reviewed at c8ca146)

## Verdict

The four-reading disk construction is valid under the stated common instrument law, ordered positive supports, unrestricted fitted affine slope, continuous frequency interval, and R574's response bound. The signed-face/winding argument is a sound topological existence proof; the checker only checks its local algebra and strict constants, not the winding theorem or gate-integral hypotheses. The disk is a sufficient conditional fit result, not a universal conclusion for other transfer laws.

## Units and late-turn response

The clock field (f_\omega) has units (T^2); with (W=\omega_+\) (inverse time), (g=W^2f_\omega), (v=W(t-t_c)), and (a=B/W^2) are dimensionless. Contrast coordinates formed from divided differences in (v) have calibrated reading units, as does (w_*=\mathcal D(Y)); therefore (aV) and (\|w_*\|) have matching units. (b) is a reading and (c) a reading per unit (v). The quotient removes exactly the two columns (1,v), provided the actual exposure means/translation centers used by the quotient match the acquisition law.

For (\omega\in J=[W-2\pi/t_c,W]), the R574 carrier gives a normalized curvature/jerk pair within (L^1) distance (<1/20) of (e(\omega)=(\cos 2\omega t_c,-\sin2\omega t_c)), uniformly on the complete supported span. (J)'s width makes (e) perform one full (4\pi) argument traversal. The bound is preserved by fixed positive translated-shape tilts at each trial slope. It does not cover arbitrary row-dependent profiles in the nonlinear log-of-average branch.

## Exact slope elimination

For each candidate ((a,\omega)), set (P_j(c)=\ln\int e^{cv}(1+ag_\omega(v))dw_j(v)). Then (P'_j(c)) is a mean of (v) under a strictly positive tilted measure supported on gate (j). If the supports are strictly separated, (P'_2-P'_1\ge\inf I_2-\sup I_1>0). Also (P_2-P_1\to\pm\infty) as (c\to\pm\infty), because the second support lies wholly to the right of the first. Thus matching the first two readings gives one finite unique (c(a,\omega)), continuously in the candidate parameters; (b) then follows from row one. For translated shapes, the same fact is the common tilted convolution (g_{\omega,c}), with the tilt evaluated at that trial's fitted slope. It is not legitimate to project using a slope chosen before the nonlinear row map.

This argument needs positive measures with separated compact supports and no slope cap. If the first two supports approach each other, the slope needed for matching can diverge; if they touch, the strict inverse bound is lost. A prescribed slope bound or prior is a changed comparison class and can invalidate the theorem.

## Signed faces, winding, and dark branch

Write (w=\|w_*\|\ell\), (U=a\ell\cdot V-w\), (D=n\cdot V). On (a=0), (U=-w<0); on (a=a_0), (U\ge a_0(\sqrt{99}/10-1/20)-w>0) when (w\le(47/50)a_0). On the two angle faces, (D\) has the prescribed opposite signs because (1/10-1/20>0). These strict face signs keep the boundary image away from zero under homotopy to the signed coordinate map of a rectangle. That map winds once around zero. If ((U,D)) had no zero in the rectangle, contraction through the rectangle would extend its nonzero boundary map to a disk and force winding zero, a contradiction. Continuity suffices; no monotone fitted path or differentiability of the slope is needed. A zero cannot lie on (a=0) when (w>0), so the recovered fit has (a>0).

For (w_*=0), (a=0) leaves an affine record, which is exactly in the quotient kernel; fit (b,c) in the two independent affine columns. This is the dark branch, and it makes no claim to identify a positive amplitude or frequency. The non-dark proof is distinct and uses the strict disk radius. The (a=0) extension of (V) is needed so the angular-face signs remain strict all along that face.

The norm bound in BT3 must be read as the R574 (L^1) bound, which indeed implies (\|V-e\|_2<1/20). If one had only two separate coordinate errors (<1/20), the Euclidean bound would instead be (\sqrt2/20), and these face constants would need revisiting. The cited R574 text supplies the stronger summed bound.

## Strength cap and minimality

The construction is conditional on a strength interval (0\le a\le a_0\), with (a_0\le10^{-3}), continuous access to the full frequency turn, one known calibrated sign, and an unconstrained common slope. It covers the quotient disk (\|w_*\|\le0.94a_0), not all possible four-vectors or all records. The cap is sufficient for the R574 perturbation estimate and the rectangle margins; no claim that this numerical cap is necessary/minimal follows. The statement that four rows are minimal is only relative to the tested one-mode/affine comparison and rejection target: three readings leave a one-dimensional quotient and cannot provide this two-coordinate rejection, while extra physical priors, bounded drift, different instrument maps, or a different target change that comparison. It is not a general sample-count theorem.

## Pins and replay

R575 cites R574 at 1a396ba, its parent and the requested R574 review head; its run record says EUREKA through 1a396ba. R574's R572 ancestry is consistently 29c168b. STO pin 27f8d868ed16cc121bd908dd641cb5859611d6a4 is repeated consistently. No stale pin found in these records. The upstream signed-transfer caveat in the R574 review also limits this fit whenever that broader nonlinear signed law is invoked.

Replay: `.venv/bin/python -B experiments/R575/check.py` — PASS (all four printed controls). It verifies affine annihilation, a two-point tilt identity, constants, and a finite rank example; the full existence result additionally depends on the continuous-map/winding argument and strict ordered-support conditions. No simulations or external inputs were used.
