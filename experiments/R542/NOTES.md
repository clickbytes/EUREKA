# R542 · Three exact cadences remove aliases, finite precision brings them back

E-499 · [plan](PLAN.md) · [run](RUN-001.md) · [checker](check.py) · [review](review.md)

Use the corrected [R539](../R539/NOTES.md) at 4397c58. Take three groups of five equally spaced gated readings of the **same** undamped homogeneous oscillator, with proper spacings $T_i>0$ whose pairwise ratios are irrational. Each group starts at the same epoch. All gates have a common width $\delta$ and known rectangular averaging. Assume exactly timed centers, fixed response, no other drivers and at least one nonconstant group. The frequency is positive. Amplitude, initial phase and constant clock calibration are unknown and common within a hypothesis.

**Under these assumptions there is at most one compatible frequency.** This is an exact-data statement. It does not give a stable estimate without additional information.

## AM1–AM2 · Two signs

For each nonconstant group, the five readings determine $c_i=\cos(2\omega T_i)$ by R539. Equal cosines for another frequency $\nu$ require

$$(\nu-\omega)T_i\in\pi\mathbb Z\quad\text{or}\quad(\nu+\omega)T_i\in\pi\mathbb Z.$$

If all three groups are nonconstant, two must use the same sign. A common nonzero factor would give a rational spacing ratio. The sum cannot vanish for positive frequencies. Thus the difference is zero. This argument uses only the individual cosines. No absolute calibration or preferred phase is needed.

## AM3 · Constant and alternating cases

A nonconstant group forbids zero amplitude or zero common transfer under either candidate. A constant group then requires $2\omega T_i/\pi$ to be an integer. Indeed the consecutive differences are proportional to $\sin(\omega T_i)\sin(x+(2j+1)\omega T_i)$, with x the unknown common phase. Vanishing of two consecutive differences either kills the first factor or requires $2\omega T_i$ to be a multiple of $\pi$. Odd multiples need $\cos x=0$ to hide the alternating component. Otherwise the two parity levels are distinct, and R539 recovers cosine $-1$.

Two constant groups would force a rational ratio. For a single constant group, both frequencies must be integer multiples of $\pi/(2T_i)$. A different frequency would then give a nonzero rational multiple of $\pi/T_i$ for both the sum and difference, contradicting the sign rule at any nonconstant group. Even two groups suffice in this special branch. All-constant data without a nonzero response premise can instead be fitted by zero amplitude at every frequency.

## AM4 · Why two irrationally related spacings can fail

Measure time in one fixed unit. Set $T_1=\sqrt2$, $T_2=1$, $\delta=1/2$ and take

$$\omega=\frac{\pi}{2}(1-1/\sqrt2),\qquad \nu=\frac{\pi}{2}(1+1/\sqrt2).$$

The difference times $T_1$ and the sum times $T_2$ both equal $\pi$. Use common phase zero. For each frequency f separately set $U_f=2/\operatorname{sinc}(f\delta)>0$ and constant $y_{*,f}=A-U_f/2$. Every reported value is $A+\cos(2fjT_i)$. These records coincide for both spacings at all integer indices. A third spacing $\sqrt3$ distinguishes them. Both amplitudes and variations can be reduced by the same positive factor. This is a joint counterexample even when the gates retain the same widths and the groups share the same initial clock sample.

## AM5 · Finite clocks

If centers are integer multiples of one tick h from the common start, every $\omega+k\pi/h$ repeats the same phases. With gates of width h and nonzero original transfer all these transfers are nonzero. Unknown amplitude, phase and offset can absorb their magnitude, sign and mean. Known amplitude caps or different exposure widths can change the conclusion.

Even ideal irrational timing has arbitrarily distant approximate aliases on a finite record with no upper amplitude or frequency bound. Take $\nu=\omega+k\pi/T_1$. For any integer n, put the fractional parts of $j(T_2/T_1,T_3/T_1,\delta/T_1)$ for $0\le j\le n^3$ into $n^3$ equal cubes. Two share a cube, giving a positive index difference k whose three coordinates are within $1/n$ of integers. These k cannot remain bounded as n grows since $T_2/T_1$ is irrational. Nonzero original transfer ensures that the new sinc numerator stays nonzero for sufficiently large n, up to a sign. Adjust the common amplitude, phase and offset to retain the original mean and signed coefficient. At the largest index four, the phase mismatch modulo $2\pi$ is at most $8\pi/n$. The absolute reading error is at most this times the absolute gated coefficient. A zero-width point reading needs no transfer adjustment.

Thus finite noise and finite timing require a stated frequency or response prior for global identification in this model. The [R541](../R541/NOTES.md) two-frequency precision test is a narrower question.
