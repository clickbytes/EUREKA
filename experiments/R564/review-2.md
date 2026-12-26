# R564 · Independent corrected-version review

Reviewer: bounded independent audit for session 75. Target revision: corrected records at `c6f0d9bb0c7d8c99b7c50c3cdbd0ed513d7d5622`, after the withdrawn draft `9cae43a010b31f0f96e6c6a4ba97a0279eac7d51`. Scope is the axis-crossing argument, sharp phase bound, gate representatives and directly named exact control. The original review remains as the record of the defects in the withdrawn version.

## Axis orientation and phase bound

For \(z=x'/\Omega\), with \(\Omega>0\), the state obeys
\[
x'=\Omega z,\qquad z'=-Qx/\Omega-3Hz.
\]
The nonzero state never reaches the origin by uniqueness. For a continuous lift of \(\theta=\arg(z+i x)\),
\[
\theta'=\frac{\Omega z^2+(Q/\Omega)x^2+3Hxz}{x^2+z^2}.
\]
At an axis this has an unambiguous positive sign: at \(x=0\), \(\theta'=\Omega>0\); at \(z=0\), \(\theta'=Q/\Omega>0\). These values hold for all allowed \(H\), including the damped case where the phase rate is negative away from the axes. Thus every crossing of any level \(k\pi/2\) is upward. A second visit to the same level would require a downward crossing somewhere between, which is impossible. Backtracking within an open quadrant is allowed and does not invalidate this crossing argument.

The non-cross term is a convex combination of \(\Omega\) and \(Q/\Omega\), hence at most \(\Omega\). Also \(|xz|/(x^2+z^2)\le1/2\). Therefore
\[
\theta'\le\Omega+\tfrac32|H|,\qquad \theta(b)-\theta(a)\le\Omega(b-a)+\tfrac32\int_a^b|H|\,dt.
\]
The uniform envelope is sharp: at \(Q=\Omega^2\), \(H>0\), and \(z=x\ne0\), the rate is exactly \(\Omega+3H/2\). The opposite axis-diagonal \(z=-x\) gives \(\Omega-3H/2\), confirming that no positive lower bound follows. The corrected notes preserve this distinction.

At a node \(x=0\), \((x^2)'=0\) and \((x^2)''=2\Omega^2z^2>0\); at a velocity zero \(z=0\), \((x^2)''=-2Qx^2<0\). Consecutive distinct stationary events therefore require a net upward axis-level crossing of at least \(\pi/2\). In the gate argument the two zeros of \((x^2)'\) are strictly inside the outer gate interval, so its phase advance is strictly less than the displayed closed-interval budget. The implication \(\Delta_I\le\pi/2\) consequently excludes the required pair, including at equality.

The cutoff is sharp as a universal duration bound. For \(H=0,Q=\Omega^2\), the four levels \(\sin^2(-\delta),0,1,\sin^2(\pi/2+\delta)\) have strict alternating differences and span \(\pi/2+2\delta\). As \(\delta\downarrow0\), admissible strict alternation occurs arbitrarily close above the \(\pi/2\) cutoff. At exact cutoff the span witness degenerates to a tie, consistent with exclusion. Finite positive gate widths can be chosen sufficiently small by continuity.

## Gate representatives

For a continuous point response on each closed gate and a normalized nonnegative exposure measure, its mean lies between the minimum and maximum on that gate. The intermediate value theorem supplies an epoch in the gate whose point response equals that mean. This applies even when the measure has no mass at the gate center. Since the four supports are strictly ordered, the selected epochs remain ordered. A shared monotone response preserves strict order (reversing it if decreasing); strict alternating adjacent signs give, by three applications of the mean-value theorem, alternating derivative signs and then two distinct interior derivative zeros. An unknown time-varying baseline or a non-monotone/unbounded signed error is outside this conclusion; the stated fixed calibration and signed-difference budgets are necessary scope conditions.

## Check and disposition

Command: `.venv/bin/python -B experiments/R564/check.py` — exit 0. Output: six PASS lines, covering the ODE-derived phase rate, sharp envelope control, static short-span witness, matter angle integral, closed-error tie and convex averaging. The script’s pointwise controls support the algebra; the crossing-orientation and gate-lifting steps above are independently reasoned here.

No mandatory correction found in the corrected R564 argument within this scope. Claims remain conditional on the specified homogeneous equation, positive continuous \(Q\), common proper-time frame, fixed monotone readout, ordered supports and stated error model. This review does not establish those premises physically.
