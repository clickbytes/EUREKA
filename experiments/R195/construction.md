# R195/F03 · Reciprocal moment and sharp durations

Use the [frozen point model](PLAN.md) and proper-time weights $dP=d\tau/\tau_{\rm total}$. Let $H=\langle 1/z\rangle_P$, $\mu=\langle z\rangle_P$, $V=\langle(z-\mu)^2\rangle_P$. All are dimensionless. At fixed laboratory energy $E$ the mass standard is $E/c^2$, hence $z=1/\gamma$ and $r=1/H$.

If $V=0$, the only positive-duration support is $z=\mu$ and $r=\mu$. This includes the singleton band and feasible edge means. Otherwise $a<\mu<b$ and $0<V\le(\mu-a)(b-\mu)$. Put

$$
z_+=\mu+\frac{V}{\mu-a},\qquad
z_-=\mu-\frac{V}{b-\mu}.
$$

## Bounding polynomials

For positive $e,t$ the following identity has a polynomial of degree two on the left alongside the reciprocal.

$$
\frac1z-\frac{z^2-(e+2t)z+2et+t^2}{et^2}
=\frac{(e-z)(z-t)^2}{et^2z}.
$$

The polynomial bounds $1/z$ from above for $(e,t)=(a,z_+)$ and from below for $(b,z_-)$. Its expectation uses only $1,\mu,\mu^2+V$. Each bound is exact on its two contact points. For either ordered pair $(l,h)=(a,z_+)$ or $(z_-,b)$ take proper-time weights

$$
(w_l,w_h)=\frac{(h-\mu,\mu-l)}{h-l}.
$$

These weights give mean $\mu$ and variance $(\mu-l)(h-\mu)=V$. Since $1/z=(l+h-z)/(lh)$ on the pair, averaging the two contact laws yields

$$
\frac{z_-+b-\mu}{z_-b}\le H\le\frac{a+z_+-\mu}{az_+},
\qquad
\frac{az_+}{a+z_+-\mu}\le r\le\frac{z_-b}{z_-+b-\mu}.
$$

The pointwise residual has strict sign off the contacts, so an extremal law uses only those two points. For maximal variance both pairs are $(a,b)$. No continuous crossing is required by this segment model.

## All intermediate values

Mix the two proper-time laws in a fraction chosen to give the desired reciprocal $H=1/r$. Their first two moments agree. If the two bounds coincide no mixing is needed. A mass value $z_j$ with proper-time share $w_j$ gets laboratory time $T_{\rm lab} r w_j/z_j$. These times sum to $T_{\rm lab}$. Choose speed $c\sqrt{1-z_j^2}$ on each segment and allow the prescribed external changes. This realizes every allowed duration using at most four segments. The point contribution obeys $q=I/(E T_{\rm lab})=r\mu$.

At $a=1/4$, $b=1$, $\mu=5/8$, $V=1/16$, the ordered pairs and fractions are

| Support | Proper fractions | Lab fractions | $H$ | $r$ |
|---|---|---|---|---|
| $(1/4,19/24)$ | $(4,9)/13$ | $(38,27)/65$ | $40/19$ | $19/40$ |
| $(11/24,1)$ | $(9,4)/13$ | $(54,11)/65$ | $20/11$ | $11/20$ |
