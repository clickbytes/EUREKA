# R520 second independent review

Reviewed the frozen plan, final derivation, exact checker and outputs. This review independently derives the free-offset distance and checks the zero branches, counterexample, and short-spacing sharpness claim.

## Verdict

**No mandatory correction found.** The final derivation treats the offsets as free in each channel. Its raw-reading criterion is sharp for the declared model of known responses, one freely fitted common slope in each hypothesis, fixed positive harmonic amplitude, and independent closed per-reading error bounds.

## Offset and exact feasibility

For one channel, after subtracting the center signal, the three-point difference sequence can be written as \((ke-r,0,ke+r)\), where \(r=ko-b\tau\). Adding a free constant offsets the whole sequence. The best constant is the negative of its midrange, so the minimum possible sup norm is half the range. Since the two hypotheses each have error radius \(\epsilon\), their allowed reading intervals overlap exactly when this norm is at most \(2\epsilon\), equivalently when

\[
W_i=\max(2|r|,|ke|+|r|)\le4\epsilon.
\]

This confirms the factor of four and avoids the incorrect center-anchoring condition. For fixed \(W\ge K|e|\), the allowable \(\tau\) interval in channel \(i\) is centered at \(k_i o/b_i\) with radius \(\min(W/2,W-|k_i e|)/|b_i|\) when \(b_i\ne0\). Intersection of the two intervals gives \(D|o|\le yh_1+xh_2\). Expanding the two minima yields the four stated linear lower bounds on \(W\); taking their maximum with \(K|e|\) is exact.

## Branches and sharpness

- If exactly one \(b_i\) vanishes, its interval constraint is fixed and the other channel's nonzero slope component can center its odd part. The determinant inequality reduces to precisely the unadjustable-channel bound. If both components vanish, maximizing the independent channel range gives \(K\max(2|o|,|e|+|o|)\), the scalar R513 result.
- If \(k=0\), \(U=0\), or \(z\in(\pi/2)\mathbb Z\), a phase has zero range. If \(b\ne0\) and \(k\parallel b\), choosing \(\cos\psi=0\) leaves only an odd component parallel to \(b\), which the free slope absorbs. These are valid obstructions to uniform separation. A global sign change of either vector and a nonzero rescaling of \(b\) leave the criterion unchanged.
- For the R4 witness \(k=(1,0),b=(1,1),z=\pi/4\), the exact phase range is \(W_{\min}(\psi)=\frac U2\max(c,d,2(c+d)/3)\), with \(c=|\cos\psi|,d=|\sin\psi|\). In the sector \(c\ge d\), the maximum is \(c\) until \(d=c/2\), then \(2(c+d)/3\) through the symmetric point; the minimum is at the crossing \(c=2d\). The other sector is symmetric. Thus \(\min W=U/\sqrt5\) and \(\epsilon_{raw}=U/(4\sqrt5)\). R514's channel projection has \(G=|\det(b,k)|/(|b_1|+|b_2|)=1/2\), giving \(\epsilon_{proj}=UG\sin^2(\pi/4)/4=U/16\). Hence \(U/16<U/12<U/(4\sqrt5)\): at \(\epsilon=U/12\) the projected scalar test cannot guarantee separation while the raw test does. The comparison is strict and uses the free-offset threshold.
- For R5, the \(i=j=0\) candidate equals \(2G|o|=B d\), while \(K|e|=A c\), so \(W_{min}\ge\max(Ac,Bd)\). Its all-phase minimum is \(AB/\sqrt{A^2+B^2}\). At \(d=0\), the four candidates are bounded by \(K|e|=A\), giving the upper bound. With fixed \(G>0\), \(A/B=K|\tan z|/(2G)\to0\), so the lower and upper bounds have ratio tending to one and \(\min W\sim KU z^2\). Dividing by four gives the claimed \(KU z^2/4\) threshold, attained asymptotically at the pure even phase. The stated nonuniformity as \(G\to0\) is necessary.

`python -B experiments/R520/check.py` exits successfully with both PASS lines. No simulation or phase search was used.
