# R585 · Which finite square does a clock ratio see?

E-542 · [Protocol](PLAN.md) · [Run record](RUN-001.md) · [Checks](check.py) · [Transcript](results.txt) · [Challenge](review.md)

**For known unequal material shares, the two finite N12 extensions have disjoint nonzero single-field histories modulo an arbitrary log line, even after changing frequency and strength. Any finite schedule with positive level tolerances still admits shared reports at sufficiently weak nonzero strength.** With compact frequency and strength priors bounded away from zero there exist finite, positive-duration separating schedules in the idealized model. The number of rows and the required precision depend on the priors.

## CD1 · State the measured quantity

Use [STO S2](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L68) and [N12](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L159) under the [R546](../R546/NOTES.md) distinction at EUREKA da20c7f. Both rivals use one prescribed proper-time origin, the same material reference and constant mass coefficients. At the field-free ratio $R_*=(v/\Lambda)_*$ let the two reference fractions of mass due to v be $p,q\in[0,1]$. Assume $p\ne q$. For $r=(v/\Lambda)/R_*$, division by the field-free mass ratio gives $[1+p(r-1)]/[1+q(r-1)]$. These are fixed **reference** shares. Instantaneous fractions generally change. Giving a fractional shift in v this ratio interpretation holds $\Lambda$ fixed in the convention or postulates a law directly for r.

Use the regular solution of $u''+2u'/t+w^2u=0$ at the extrapolated matter origin, with angular frequency $w>0$ per proper time. Its dimensionless square driver, including the prescribed positive coupling, can be written

$$S(t)=A\left(\frac{\sin(wt)}{wt}\right)^2,\qquad A\ge0.$$

A is the extrapolated initial response strength. In the [R576](../R576/NOTES.md) late-epoch convention $a=2A(w/W)^2/(wt_c)^2$ at the same upper frequency W. Both strengths are dimensionless. No conversion to energy is presumed.

Let $F(z)=\ln(1+pz)-\ln(1+qz)$, and use $z_F(S)=S$ for the fractional driver and $z_L(S)=e^S-1$ for the log driver. The normalized positive raw ratio is $\exp(Y)$ with

$$Y(t)=b+ct+F(z(S(t))).$$

Here b is dimensionless and c is an inverse proper time. Both are free for each explanation. The two acquisition maps of a normalized nonnegative compact gate G are $G[Y]$ and $\ln G[e^Y]$. The latter retains the entire baseline inside its mean. A mass ratio as an exact clock observable requires calibration of other drivers and the actual instrument response. The two extensions are hypotheses.

## CD2 · The sign survives both orders at a common strength

Write $\Delta=p-q$. For $S\ge0$,

$$
 F(e^S-1)-F(S)=\Delta\int_S^{e^S-1}\frac{dz}{(1+pz)(1+qz)}.
$$

At every positive S the gap has sign $\Delta$. Moreover $dF(e^x-1)/dx$ is the difference of the two running shares $p e^x/(1-p+p e^x)$ and $q e^x/(1-q+q e^x)$, whose magnitudes are in $[0,1]$. Two useful absolute ceilings are

$$
 |F(e^S-1)-F(S)|\le
 \min\left\{|\Delta|(e^S-1-S),\ S-\ln(1+S)\right\}
 \le S^2/2.
$$

The second estimate integrates $x/(1+x)$ from zero to S. Both signed and absolute comparisons pass through each acquisition when the two histories and lines are shared. Indeed either map is order preserving and adding a constant translates the answer exactly. Strict order requires positive measure on the strict set. A positive-duration profile supported partly away from nodes has this property. A gate concentrated entirely on nodes loses strictness. Neither subtraction of two measurements with independently fitted baselines nor a change of the response sign per row is justified by this point ordering.

## CD3 · What survives independent fits?

Suppose a fractional record with $(A,w)$ agrees pointwise on an open interval with a log driver of $(B,\nu)$, each with its own nuisance line. All readings are real analytic on $t>0$ since both ratio denominators and numerators remain strictly positive. Equality extends to all positive t by the identity theorem for real analytic functions. Each nonlinear part tends to zero as $O(t^{-2})$ by the explicit regular envelope and the smooth transfer at zero. Thus their difference, an affine function, tends to zero. Both its slope and constant vanish. This limit is applied to the mathematical continuations of the two model formulas. It requires no measured future clocks.

For unequal shares F is injective on the nonnegative axis. Consequently

$$
 A\left(\frac{\sin(wt)}{wt}\right)^2
 =\exp\left[B\left(\frac{\sin(\nu t)}{\nu t}\right)^2\right]-1.
$$

A dark branch on one side forces both dark. At positive strengths the first positive zeros are $\pi/w$ and $\pi/\nu$, fixing the frequency. Put $h=(\sin(wt)/(wt))^2$. Near any node, h takes a continuum of arbitrarily small positive values. Equating $Ah=Bh+B^2h^2/2+O(h^3)$ first forces $A=B$, then $B^2=0$, a contradiction. This uses a common origin, fixed positive frequencies and a regular branch. There is no small-window, phase-turn or late-band restriction for this identity argument. Point records with an accumulation point inside the positive-time domain suffice.

### A finite schedule exists under compact priors

Fix any compact observing interval I of positive length inside $t>0$. Give each side a compact positive frequency interval and a compact positive strength interval. For each parameter pair let H be the difference of the two nonlinear point responses. Choose two distinct fixed times in I. Subtract the interpolating line through those two values of H and call the residual D. By the point argument every parameter pair has $\max_I|D|>0$. This maximum varies continuously on the compact joint parameter set by uniform continuity. Its minimum $d_*>0$ follows by attainment. At each pair a witness time with $|D|>d_*/2$ has that property throughout an open parameter neighborhood. Take a finite subcover and retain all its witness times and the original anchors. Merge duplicate times and order the rows.

At a witness, the affine-removing three-row contrast has coefficients $(-(1-r),-r,1)$ for anchors and witness, with r the relative position between anchors. Taking anchors at the endpoints of I gives coefficient norm two. For point rows every fitted line therefore leaves at least one absolute level difference above $d_*/4$. Use identical translated positive apertures with half-width small enough to stay disjoint, keep times positive and change each individual nonlinear response by at most $d_*/32$ throughout its aperture. This is possible uniformly on the compact parameter sets and a slightly enlarged time interval. For either order the recorded value differs by at most $d_*/32$ from the gate image of the trial line plus its nonlinear center value, by order and constant addition. That line image is affine in the centers at every slope, with one common offset for translated profiles. Each hypothesis costs at most $2d_*/32$ in a contrast. Their combined cost is at most $d_*/8$, strictly below $d_*/2$. Separation thus holds even at unrestricted fitted slopes. If the assigned hull must stay inside I, choose an interior closed interval of positive length for the anchors and witnesses first.

This compactness proof supplies neither an economical row count nor an instrument precision. At just two strictly ordered gates, either law at any finite fixed strength and frequency fits arbitrary levels by choosing a line. Arithmetic means use distinct centroids. For the other order the derivative of the second log integral minus the first with respect to c is a difference of tilted means bounded below by the support gap, so its range is all real numbers. Then set b from the first row. Finitely many rows alone do not authorize analytic continuation.

## CD4 · Closed error overlap before any nuisance refit

Take a finite collection of gates, including either order if both are recorded. Give each side a closed symmetric level box in the **raw log ratio** with radii $e_{i,F},e_{i,L}\ge0$. Use the same frequency, strength and line on both sides. Let $S_i^*$ bound S on the ith support. Their reported levels differ by at most

$$
 B_i=\min\{(S_i^*)^2/2,\ |\Delta|[e^{S_i^*}-1-S_i^*]\}.
$$

Thus $B_i\le e_{i,F}+e_{i,L}$ in every row guarantees a common data vector. For positive total radius choose the point dividing the two predictions in the fraction $e_{i,F}/(e_{i,F}+e_{i,L})$ measured from F. With both radii zero the two predictions must coincide for this criterion. The use of a Cartesian box permits these choices independently. Correlations can preclude the constructed vector. The result means an ambiguous report exists, with no assertion about every perturbation or a fitted likelihood.

Since $S_i^*\le A$, any $0<A\le\sqrt{2\min_i(e_{i,F}+e_{i,L})}$ suffices when the minimum is positive. For a late gate starting at $t_{i,-}>0$ use also $S_i^*\le A/(w t_{i,-})^2$. With $S_i^*\le1$ one may replace the second cost by $|\Delta|(S_i^*)^2$ since $e-2<1$ bounds the tail coefficient. For instance $S_i^*\le10^{-6}$ implies a raw log gap at most $5\times10^{-13}$, covered by two equal closed radii of $2.5\times10^{-13}$. No gate geometry can guarantee discrimination uniformly down to arbitrarily weak nonzero strength at a fixed positive noise floor. These are sufficient overlap bounds. Free drift or a changed trial frequency can yield further overlaps.

## CD5 · What external information would resolve an ambiguity?

Equal fractions make the raw ratio flat after removing drift in both models. Dark histories do the same. A zero-frequency regular field is constant and folds into the intercept. If the driver history is unrestricted, replacing S in a fractional input by $e^S-1$ reproduces the log input exactly for every gate. A different fixed origin or an arbitrary phase requires its own node analysis. The lever in CD3 is the assumed shape of the square and the known finite transfer.

One possible additional datum is a simultaneous calibrated measurement of a **nonzero** square S in common field units at a resolved time, with its coupling independently known, and an independent two-point calibration of the log clock line (for instance two verified zero-field states under the same affine drift). After subtracting that line, a point log ratio distinguishes the two responses by CD2 whenever the two closed intervals are disjoint including the calibration errors. A further clock measuring only the same ratio through the same calibrated S2 coefficients could recover the latent ratio more accurately but need not calibrate the driver itself. No such matched field observation, clock baseline or acquired row data are supplied here.
