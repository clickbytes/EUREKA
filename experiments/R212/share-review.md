# Independent review · unmeasured intersection with fixed calibration

## Scope

This review assumes the fixed calibration has already projected windows 1, 2, and 3 to independent, closed, positive finite ratio intervals \([L_i,H_i]\). The fourth window (the shared intersection) is unmeasured. Write its positive corrected ratio as \(h\). This is a feasibility statement inside the stipulated two-channel additive action model, not an empirical claim about clock response. The calibration and projection must be supplied by the surrounding model; the proof below adds no response law.

Let \(r=A_4/A_3\in(0,1)\). Let \(a\le b\) be the constituent ratios for exclusive pieces 1 and 2, and let \(u\) be the union ratio. The claim is
\[
\max\!\left(rb,\frac{(1+r)ab}{a+b}\right)<u<b+ra.
\]
I find this claim correct, with strict endpoints essential. Existentially varying \(a,b,u\) over the three projected boxes gives
\[
\boxed{\quad \max\!\left(0,\frac{L_3-\max(H_1,H_2)}{\min(H_1,H_2)}\right)<r<\min\!\left(1,\frac{H_3}{L_1}\right)+\min\!\left(1,\frac{H_3}{L_2}\right)-1\quad}
\]
provided the right endpoint is strictly greater than the left. Otherwise no feasible \(r\) exists. The displayed range already imposes \(0<r<1\); when its right endpoint is at most the left endpoint it is empty.

## Derivation for fixed \(a,b,r\)

Normalize \(A_3=1\), so \(A_4=r\). Additivity gives \(A_1+A_2=1+r\). Since both exclusive A-actions are positive, write \(A_1=s\), \(A_2=1+r-s\), where \(r<s<1\). The corresponding B-actions are \(B_1=as\), \(B_2=b(1+r-s)\), \(B_3=u\), and \(B_4=rh\). Positive exclusive B-actions require \(rh<as\) and \(rh<b(1+r-s)\). Additivity gives
\[
 u=as+b(1+r-s)-rh.
\]
For any fixed \(s\), the allowable \(rh\) is the open interval \((0,\min(as,b(1+r-s)))\). Thus the attainable \(u\) is the open interval
\[
 \max(as,b(1+r-s))<u<as+b(1+r-s).
\]
As \(s\) ranges over \((r,1)\), the upper endpoint has supremum \(b+ra\), because \(a\le b\). The lower boundary is the infimum over \(s\in(r,1)\) of \(\max(as,b(1+r-s))\). The two affine terms cross at \(s_*=b(1+r)/(a+b)\). If \(s_*<1\), the minimum is \((1+r)ab/(a+b)\); if \(s_*\ge1\), it is \(rb\). Also \(s_*>r\) since \(b>ra\). Therefore the lower boundary is \(\max(rb,(1+r)ab/(a+b))\). Continuity and the open constraints show every point strictly between the two displayed boundaries is attained, and neither boundary is attained. This proves necessity and sufficiency, including when the two lower-bound branches meet.

## Varying the projected intervals

For each choice of \(a,b\), the open feasible interval in \(u\) intersects \([L_3,H_3]\) exactly when its upper endpoint exceeds \(L_3\) and its lower endpoint is below \(H_3\). The largest possible upper endpoint over the two independent constituent boxes is
\[
\max(H_1,H_2)+r\min(H_1,H_2),
\]
so the first condition is precisely \(r>(L_3-\max(H_1,H_2))/\min(H_1,H_2)\), together with \(r>0\).

The lower boundary is increasing in each constituent ratio. Its minimum over the boxes is therefore obtained at the two lower endpoints, assigned in ascending order. The condition that this minimum be below \(H_3\) is equivalent to the two inequalities \(r\max(L_1,L_2)<H_3\) and \((1+r)L_1L_2/(L_1+L_2)<H_3\). For \(0<r<1\), their conjunction is
\[
r<\min(1,H_3/L_1)+\min(1,H_3/L_2)-1.
\]
To see the equivalence, if \(H_3\ge\min(L_1,L_2)\), the right side is \(\min(1,H_3/\max(L_1,L_2))\), and the harmonic inequality is weaker. If \(H_3<\min(L_1,L_2)\), the right side is \(H_3/L_1+H_3/L_2-1\), which is the harmonic inequality and is stricter than the \(r\max(L_i)<H_3\) inequality. All these conditions are strict because the fixed-parameter feasible interval is open. The choices maximizing the upper endpoint and minimizing the lower boundary may differ. To justify combining their extrema, parameterize the full feasible set by the connected base \(a\in[L_1,H_1], b\in[L_2,H_2], s\in(r,1)\) and a normalized positive shared B-action fraction \(t\in(0,1)\), setting \(rh=t\min(as,b(1+r-s))\). This is a continuous image of a connected product, so the attainable \(u\) values form an interval. Their infimum is the minimum lower boundary, and their supremum is the maximum upper boundary. Hence the two strict endpoint tests are jointly sufficient even if their extremizing \(a,b\) differ. The exact controls below compare the projected endpoints and include interior witnesses.

## Exact controls

`share-review.py` uses rational arithmetic to construct positive actions for an interior point and verifies both channel addition identities. It compares the claimed open interval, including endpoint flags, with the independent Fourier–Motzkin projection `projected_share` in `experiments/R212/overlap.py` on exact rational boxes. Controls include an empty range where strict thresholds meet and a nonempty range `(0,7/8)`.

Reproduce with:

```sh
python experiments/R212/share-review.py
```

During drafting, one witness-search predicate was initially written with the wrong comparison, and one provisional expected projected interval did not match the endpoint formula. Both assertions failed; the predicate and example were corrected, then the final script passed against `projected_share`. This is an exact algebraic check of the stated identities and controls, not evidence that the physical premises or projected intervals hold in nature.
