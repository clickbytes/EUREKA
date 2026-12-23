# R190/F03 · Same endpoints and duration, different counts

Use the [independent transition laws](RUN-001.md) with $x=\theta/\theta_0$, $x(0)=x_i$, $x(T)=x_f$ and $T>0$ seconds of proper time. Fix any $x_i,x_f\in[l,u]$ with $0<l<u<\infty$. No monotonicity or rate bound is imposed. The raw counts are real integrated cycles,

$$
N_j=\int_0^T\nu_j(x(\tau))\,d\tau,
\qquad \nu_j(x)=\nu_{j0}x^{k_j}>0.
$$

## Move time between the two edges

Define a smooth step on the unit interval by

$$
g(s)=
\begin{cases}
e^{-1/s},&s>0,\\
0,&s\le 0,
\end{cases}
\qquad
\psi(s)=\frac{g(s)}{g(s)+g(1-s)}.
$$

A ramp from $v$ to $w$ takes time $T/6$ and follows $v+(w-v)\psi(s)$, where $s$ is elapsed ramp time divided by $T/6$. The ramp stays between its endpoint values. All positive-order derivatives vanish at both ends, so joins with constant segments are smooth.

For $0<t<T/2$ use three ramps and two dwells in the following order.

$$
x_i\longrightarrow l
\quad[\text{hold }l\text{ for }t]\quad
l\longrightarrow u
\quad[\text{hold }u\text{ for }T/2-t]\quad
u\longrightarrow x_f .
$$

Total duration is $3T/6+T/2=T$. This also works for equal endpoints and for an outer ramp of zero amplitude. The three ramps contribute the same count $F_j$ for every $t$, because the response depends only on the current $x$. Thus

$$
N_j(t)=F_j+t\nu_j(l)+(T/2-t)\nu_j(u),
$$

$$
N_j(3T/8)-N_j(T/8)=\frac{T}{4}\,[\nu_j(l)-\nu_j(u)].
$$

The two counts differ for every $k_j\ne0$. Negative powers remain finite and strictly decreasing on the positive band. When $k_j=0$, every history gives $N_j=T\nu_{j0}$.

## Why the ratio changes strictly

Write $a=k_A-k_B$, $b=k_C-k_B$ and distinguish the instantaneous raw ratio $r$ from the raw count ratio $R$ and its calibrated value $X$.

$$
r(x)=\frac{\nu_A(x)}{\nu_B(x)}=\frac{\nu_{A0}}{\nu_{B0}}x^a,
\qquad R(t)=\frac{N_A(t)}{N_B(t)},
\qquad X(t)=\frac{\nu_{B0}}{\nu_{A0}}R(t).
$$

For $a\ne0$, $R$ is a mean of $r$ with strictly positive weight $\nu_B\,d\tau/N_B$. Both dwells have positive duration, so $R$ lies strictly between $r(l)$ and $r(u)$. Differentiate the two affine counts with respect to the dwell parameter $t$.

$$
N_B\frac{dR}{dt}
=\nu_B(l)\,[r(l)-R]-\nu_B(u)\,[r(u)-R].
$$

Both terms are negative for $a>0$ and positive for $a<0$. Hence the two histories give distinct $R$ and $X$. For $a=0$, $X=1$ throughout, even when both counts change. Replacing A by C gives the same test with exponent $b$. If $l=u$, the sole compatible history is constant and all counts and ratios are fixed.
