# R96/T01–T02 · Sharp radiation-force moment bounds

## T01 · Independent N13 reconstruction from the first moment

Let \(\mu\in[-1,1]\), let \(w\) be any probability measure, and define
\(m=\mathbb E\mu\), \(h=\mathbb E[\mu|\mu|]\). For a point mass at x,
the target is \(F(x)=x|x|\). At fixed mean m, the attainable h values
are exactly the interval between the lower convex envelope and upper
concave envelope of F: arbitrary mixtures correspond to convex combinations
of graph points, and the one-dimensional hull edges are attained by one or
two atoms.

The upper envelope is
\[
U(m)=\begin{cases}-m^2,&-1\le m\le t,\\
c_*m+e_*,&t\le m\le1,\end{cases}
\quad t=1-\sqrt2,\quad c_*=2(\sqrt2-1),\quad e_*=3-2\sqrt2.
\]
For \(m\le t\), the negative branch \(-m^2\) is concave and is attained
by the point mass at m. The chord from \((t,-t^2)\) to \((1,1)\) has slope
\(-2t=c_*\) and is tangent at t; mixtures of atoms t and 1 attain it
for \(m\in[t,1]\). The lower envelope is \(L(m)=-U(-m)\), attained by
mirrored distributions. Hence the sharp conditional range is
\(h\in[L(m),U(m)]\). On \(|m|\le\sqrt2-1\), its midpoint is \(c_*m\)
and half-width is \(e_*\); outside this plateau the half-width decreases
to zero at \(m=\pm1\).

This gives an exact nonlinear-estimator minimax result. At m=0 the range is
\([-e_*,e_*]\), so every estimator based only on m has worst-case error
at least \(e_*\). Conversely, the linear estimate \(c_*m\) satisfies
\[
|h-c_*m|=|\mathbb E[F(\mu)-c_*\mu]|
\leq\max_{x\in[-1,1]}|x|x|-c_*x|=e_*.
\]
The extrema occur at x=1 and x=c*/2=\(\sqrt2-1\), with equal
absolute error \(e_*=3-2\sqrt2\approx0.1715728753\). Thus no nonlinear
function of m alone improves the global certificate. SIRA N13 reports
\(c=0.828427\) and bound 0.171573980, a slightly conservative rounded
and Bernstein-enclosed value; its exact analytic target is \(c_*\),\(e_*\).

## T02 · Sharp zero-flux hull at fixed second moment

Now constrain \(m=0\) and \(s=\mathbb E\mu^2\in[0,1]\). Split the positive
and negative half moments:
\(a=\mathbb E[\mu^2;\mu>0]\),
\(b=\mathbb E[\mu^2;\mu<0]\), so \(a+b=s\) and \(h=a-b\). Zero mean
means the positive and negative first-moment magnitudes both equal some q.
Because \(|\mu|\le1\), each half satisfies \(a\le q\) and \(b\le q\).
If \(a\ge b\), then \(a\le q\) and Cauchy on the negative half gives
\(q^2\le b\,w_-\le b(1-w_+)\le b\), but the sharp relation needed
includes total mass: Cauchy on both halves gives
\(q^2/a+q^2/b\le w_++w_-\le1\). Hence
\(q^2\le ab/(a+b)=ab/s\). Combining \(q\ge a\) with this yields
\(a^2\le ab/s\), or \(a\le b/s\). Since \(b=s-a\),
\(a\le s/(1+s)\), and therefore
\[
|h|\le h_{max}(s)=\frac{s(1-s)}{1+s}.
\]
The same argument with a and b exchanged covers \(b\ge a\). At s=0,
all mass is at zero and h=0; at s=1, \(|\mu|=1\) almost surely and
zero mean forces equal endpoint weights, again h=0.

The bound is attained for every \(s\in[0,1]\) by
\[
w(+1)=\frac{s}{1+s},\qquad w(-s)=\frac1{1+s},
\]
which has \(m=0\), \(\mathbb E\mu^2=s\), and \(h=s(1-s)/(1+s)\).
Its mirror attains the negative endpoint. At s=0 the +1 atom has zero weight and only the origin remains; at s=1 the distribution is half at each endpoint. All intermediate
values between the endpoints are attainable by mixing these two extremal
distributions at fixed s, so the sharp conditional hull is
\([-h_{max}(s),h_{max}(s)]\).

The global maximum solves \(h'_{max}(s)=0\), giving
\(s=\sqrt2-1\) and \(h_{max}=3-2\sqrt2=e_*\). Thus knowing both zero
flux and the second moment improves no global worst-case guarantee over
N13's unrestricted m1-only minimax error, although it gives a sharp
s-dependent conditional bound and forces zero force at s=0 or 1. Neither
zero flux nor scalar pressure alone determines the absorber force.

## Verification

`sharp_check.py` verifies hull tangency, chord/point-mass equality,
equioscillation and the global minimax bound using exact radicals. It checks
the Cauchy half-moment inequality, the attaining two-atom family, its mirror,
endpoint limits and the global maximum. It independently recomputes rational
examples and a 50-digit maximizer check. Source comparison uses SIRA N13
`research/notes/N13-no-scalar.md` and `research/n13_check.py` at the pinned
revision; upstream code is read only and was not run.
