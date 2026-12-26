# Independent review · R547

## Review scope

Reviewed the exact transformed square, baseline-shift relation, transfer of the R543 concealment result, and point-error interval. Checked the positive and negative witnesses against R543 and the local symbolic checker. This is conditional on the readout $Y=Y_0+k\ln(1+Cx^2/2)$ with fixed $C>0$, $k\ne0$, and common specified dynamics; it does not validate that readout physically.

## Findings

- **AR1 baseline and sign:** Exponentiation gives $q=e^{Y/k}=B(1+Cx^2/2)$ with $B=e^{Y_0/k}>0$, so $z_B=(2/C)(q/B-1)=x^2$. The real-field domain is $q/B\ge1$, equivalently $(Y-Y_0)/k\ge0$; this handles either sign of $k$. Changing $B$ gives the linked positive rescaling and additive shift stated in the notes. The derivative $dY/d(x^2)=kC/(2+Cx^2)$ has sign $\operatorname{sign}(k)$ and no singularity for $x^2\ge0$.
- **AR2–AR3 concealment transfer:** If $S+c_*=u^2$ and $B'=B(1-Cc_*/2)>0$, then $B'[1+(C/2)(B/B')(S+c_*)]=B[1+(C/2)S]$. The physical-sum constructions have $c_*\le0$: oscillatory amplitude $\rho\le A$; zero-frequency quadratic uses $B_1^2\le4AD_1$ (and at $D_1=0$ the linear coefficient also vanishes); exponential modes use opposite signs, with $A\ge-2\sqrt{B_1D_1}$. These signs make $B'$ positive. The explicit two-mode oscillator has $S=1+3\cos^2\omega t$, $c_*=-1$, $B'=3B/2$, and the displayed one-field square matches exactly.
- **Negative algebraic witness sign:** Using the dimensionless time $\tau=t/T$ and $Q=-T^{-2}$, R538's induced equation is $z_{,\tau\tau\tau}-4z_{,\tau}=0$, and $z=-e^{2\tau}/10$ satisfies it. With $C=1,B=10$, $q=10-e^{2\tau}/2$ stays positive on $0\le\tau\le1$, but its $e^{2\tau}$ coefficient is negative. Any real one-field square for $Q=-T^{-2}$ contributes a nonnegative $e^{2\tau}$ coefficient, and a positive candidate baseline only scales that coefficient by a positive factor. Thus no positive baseline can turn this record into a real one-field square plus offset. The sign and domain are correct.
- **AR4 point errors:** For either sign of $k$, the endpoint ordering via min/max of the two exponentials is correct, followed by a monotone transform in $q/B$. The candidate-baseline admissibility condition and the model-admissible asymmetric zero-field interval are correct. These pointwise intervals do not control derivatives or finite-gate conversions, as the notes caution.

## Corrections / issues

One notation correction is needed in the negative witness: the notes first write $e^{2t}$, then $e^{2t/T}$, while the checker uses dimensionless $\tau$. State consistently $\tau=t/T$, $Q=-T^{-2}$, and $z=-e^{2\tau}/10$; this keeps the exponent dimensionless and the induced equation dimensionally correct. The sign obstruction is otherwise correct. The nonzero $Y_0$ enters through the positive baseline $B=e^{Y_0/k}$ and should stay explicit in later use; it cannot be treated as an independent additive offset after exponentiation. The negative witness is an algebraic solution, not a physical sum-of-squares example, and R547 labels it accordingly.
