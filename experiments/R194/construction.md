# R194 · Hiding order inside a window

Use the [frozen model](PLAN.md). All window boundaries below refer to proper time. Counts on a window are $\nu_0\int f(x)\,d\tau$ for a fixed calibrated frequency in Hz. No detector memory or rate-dependent response is assumed.

## F01 and F02 · Preserve every specified integral

On a grid of $n$ equal bins in $s=\tau/T$, compare $1+d\sin(2\pi ns)$ with $1+d\sin(4\pi ns)$, $0<d<1$. In each bin the second profile runs twice through the same cycle. Substitution on each half proves equality of the integrals of every continuous $f$ for both histories. Reversing time also preserves each bin integral here, but it does not change the number of cycles.

For any finite list of windows, adjoin zero and $T$ to their endpoints and sort the distinct times. Choose one gap of length $h>0$ between consecutive times. Every listed window contains the entire gap or none of its interior. In that gap use the fraction $v\in[0,1]$ of elapsed time and set

$$
\psi(v)=\exp\left(4-\frac{1}{v(1-v)}\right),\quad 0<v<1,\qquad \psi(0)=\psi(1)=0.
$$

Compare one copy of $c+d\psi(v)$ with two copies at twice the speed, $c,d>0$. All positive-order derivatives vanish at the joins. Each half contributes half the original integral by substitution. Elsewhere take the same constant $c$ in both histories. The resulting smooth profiles have the same endpoints. If arbitrary positive endpoint values are prescribed, put the replacement inside a smaller closed subinterval of the gap and use identical [smooth joins](../R190/smooth.md) outside it. With a positive slope cap and free equal endpoints one may take $2d\max|\psi'|\le Kh$. This last choice does not assert freedom for every pair of slope-constrained endpoints.

## F03 · Sharp error from one mean

Assume only positivity and $|x(t)-x(v)|\le K|t-v|$ in proper seconds, where $K\ge0$ has units $\mathrm{s}^{-1}$. On a bin $[a,a+h]$, $h>0$, set $\bar x=h^{-1}\int_0^h x(a+v)\,dv$. For $0\le t\le h$,

$$
|x(a+t)-\bar x|
\le\frac K h\int_0^h|t-v|\,dv
=\frac{K}{2h}\left[t^2+(h-t)^2\right].
$$

For each chosen $t$, the positive Lipschitz profile $x(a+v)=c+K|v-t|$ attains the bound. Its negative deviation at $t$ equals the bound in magnitude. Reversing the sign of the absolute-value term also works if $c>Kh$. Extend by constants outside the bin. This is sharp over the class with no additional fixed endpoint or amplitude constraints. The midpoint error is at most $Kh/4$, and the uniform error is at most $Kh/2$, attained at either edge by a linear ramp. If $K=0$ the profile is constant. A zero-length window supplies no mean, although the bound vanishes as $h\downarrow0$ for fixed $K$.

## F04 and F05 · Dense records

For normalized cumulative counts $A=N_A/\nu_{A0}$ and $B=N_B/\nu_{B0}$ in seconds, the responses $1,x$ give $A=\tau$ and $B'=x$. Exact paired samples on a dense set determine the continuous graph, even if the sample times are otherwise unlabelled. Its derivative recovers $x$, one-sided at endpoints. A common positive gain cancels in $dB/dA$ and known $T$ restores the scale from $A(T)$. Unknown relative gain scales the inferred value, and without the reference or time labels an increasing reparametrization can change the derivative.

For response $f(x)=1+(x-1)^2$, take $x_\pm=1\pm d\sin^2(\pi s)$ with $0<d<1$. Even paired cumulative readings coincide everywhere, since the local rates coincide. Selecting a known injective branch changes this inverse problem. These proper-time comparisons contain no conversion to a remote laboratory coordinate.
