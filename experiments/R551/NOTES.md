# R551 · Four finite exposures exclude a single square over an entire frequency band

E-508 · 26 December 2026 · [Plan](PLAN.md) · [Run](RUN-001.md) · [Exact controls](check.py) · [Independent review](review.md)

**A separation survives arbitrary nonnegative exposure profiles, a frequency error of one percent in either direction and a free clock zero.** We exhibit a specific pair of independent modes on an expanding background. Both the generating record and the competing one-field fit can change their frequency and gate profile independently inside the stated ranges. The proof gives a conservative error budget. It uses no upper prior on the fitted field amplitude.

## AV1 · What is being compared?

Use [R545](../R545/NOTES.md) at EUREKA 93cf91a. T is a fixed positive time unit in the common proper frame. On the observed interval let $H=2/(3t)$ and $Q=(\lambda/T)^2$. Write $u=t/(\pi T)>0$ and

$$p_\lambda(u)=\begin{pmatrix}\sin(\pi\lambda u)\\ \cos(\pi\lambda u)\end{pmatrix},\qquad
y=b+\frac{A}{u^2}p_\lambda^T M p_\lambda.$$

The two entries of $p_\lambda/u$ satisfy $\ddot x+3H\dot x+Qx=0$ by differentiation, as the $1/t$ envelope removes the $2/t$ friction. This basis differs from the [R549](../R549/NOTES.md) basis by a common factor $\pi\lambda$, which can be absorbed in the free coefficients for $\lambda>0$. The reference clock and positive gain have already been calibrated. The real symmetric matrix M stores the coefficients of a positive sum of field squares. All entries, A, b and y are dimensionless. H and Q have units time$^{-1}$ and time$^{-2}$.

Fix an arbitrary $A>0$ to specify the **true** record, with $M_*= \operatorname{diag}(1,1/2)$ and any b. For the competing square allow a different b and $M=ll^T$ for any real two-vector l including zero. Absorb the competing amplitude into l, so choosing the same A imposes no amplitude restriction. The two components in the example are linearly independent modes over a strictly positive interval. Their summed readout is an extra conditional response hypothesis. Regularity at the Big Bang would remove the cosine branch. That boundary condition is excluded from this particular comparison.

## AV2 · Two independent uncertainties

For each hypothesis take one common $\lambda\in[99/100,101/100]$. Each of the four normalized nonnegative proper-time gates, expressed as a probability measure in u, is supported within $h=1/500$ of the corresponding entry of

$$v=(1,2,1/2,1/4).$$

A rectangular exposure with full duration $\pi T/250$ is one example. Let $\bar y_i$ be the gate average. A reported vector is within $A/100$ per reading of the true gated vector. Allow the same per-reading budget when fitting a competitor. A common reported vector would imply

$$|\bar y_i^{\rm fit}-\bar y_i^{\rm true}|\le A/50.$$

All comparisons use closed deterministic errors. Correlations within these budgets are allowed. A shared additive calibration constant is unconstrained on each side. The proper-time scale, support envelopes and known gain are separate model inputs.

At gate center v and reference frequency 1, use $P_0=p_1(v)p_1(v)^T$. For any positive semidefinite N the difference between the normalized responses is

$$\operatorname{tr}\!\left[N\left((v/u)^2 p_\lambda(u)p_\lambda(u)^T-P_0\right)\right].$$

The response separates into a radial error of magnitude at most $r_v\|N\|_{\rm op}$ and an angular error at most $d_v(\lambda_{\max}(N)-\lambda_{\min}(N))$, where

$$r_v=(v/(v-h))^2-1,\qquad d_v=\frac{22}{7}\left(v/100+101h/100\right).$$

Indeed $v>h$ and the inner edge maximizes the absolute radial change by convexity. The projector difference has eigenvalues $\pm|\sin(\pi(\lambda u-v))|$ from its trace and determinant. In its eigenbasis the diagonal difference of N is bounded by the eigenvalue gap. Use $\pi<22/7$ and the triangle inequality. These bounds hold at every instant, hence for any allowed average. No exposure centroid is assumed.

## AV3 · Bound the fitted amplitude from the four readings

Set $M=\left(\begin{smallmatrix} X&Z\\Z&W\end{smallmatrix}\right)$ and $S=X+W\ge0$. Since $\|M\|_{\rm op}\le S$ and its eigenvalue gap is at most S, a competing row moves by at most $(r_v+d_v)S$. The true matrix has norm 1 and gap $1/2$. Multiply each ideal reading difference by $v_i^2/A$. Writing $\Delta b=(b_{\rm fit}-b_{\rm true})/A$, the point response at the nominal frequency must satisfy

$$
\left|D\begin{pmatrix}\Delta b\\X-1\\Z\\W-1/2\end{pmatrix}\right|_i\le a_i S+c_i,\qquad
D=\begin{pmatrix}
1&0&0&1\\4&0&0&1\\1/4&1&0&0\\1/16&1/2&1&1/2
\end{pmatrix}.
$$

Use the following outward rational ceilings. The term $v_i^2/50$ already includes both error boxes.

| v | $1000a_i$ covering $1000(r_v+d_v)$ | $1000c_i$ covering $1000(r_v+d_v/2+v_i^2/50)$ |
|---|---:|---:|
| 1 | 42 | 43 |
| 2 | 72 | 117 |
| 1/2 | 31 | 25 |
| 1/4 | 31 | 25 |

The bottom three rows of $D^{-1}$ are

$$
L=\begin{pmatrix}1/12&-1/12&1&0\\-11/16&3/16&-1/2&1\\4/3&-1/3&0&0\end{pmatrix}.
$$

The first column of D is annihilated by L. The large and unknown zero costs nothing. Applying the entrywise absolute matrix $|L|$ gives

$$
\begin{pmatrix}|X-1|\\|Z|\\|W-1/2|\end{pmatrix}
\le\begin{pmatrix}81/2000\\711/8000\\2/25\end{pmatrix}S+
\begin{pmatrix}23/600\\89/1000\\289/3000\end{pmatrix}.
$$

Adding the first and last rows gives $S\le9808/5277<2$. The positive denominator in this step is $1-81/2000-2/25=1759/2000$. The bound comes from the readings, independent of the candidate's phase. The inverse used here is that of a fixed nominal matrix. The unknown exposures themselves were never inverted.

## AV4 · Strict exclusion

Substituting the loose $S<2$ gives $|X-1|<3/25$, $|W-1/2|<13/50$, $|Z|<27/100$. Thus

$$\boxed{XW-Z^2>(22/25)(6/25)-(27/100)^2=1383/10000>0.}$$

A single real square, including a field with either coefficient zero, requires determinant zero. This contradiction proves uniform exclusion for the entire band. It also gives a test for a given vector. If the measured readings lie within $A/100$ of some admissible true vector, the same error allowance cannot fit the stated single field. The construction specifies a set of possible readings without imposing a detection threshold for arbitrary amplitudes.

A one-field control at $\lambda=1$ with $l=(2,-1)$ gives $(X,Z,W)=(4,-2,1)$. It is compatible with its own exact gated readings by construction. The inverse check recovers it at zero width. The limit of vanishing width, frequency uncertainty and error recovers the R545 determinant of one half in the scaled basis. Coincident gates invalidate the nominal inverse. A static oscillator with a free zero can absorb the nonoscillating term of two squares by [R543](../R543/NOTES.md). A missing certificate under larger errors leaves feasibility open.

## AV5 · Scale, timing and physical limits

For the unscaled R545 example choose $A=1/\pi^2$ and $\lambda=1$. The budget per hypothesis here is $1/(100\pi^2)$, below the point-design budget $3/(64\pi^2)$ of R545. Smaller A scales the absolute tolerance down proportionally. Known sensitivity and a common proper-time scale with the stated timing bounds are essential. [R553](../R553/NOTES.md) examines a different finite clock law.

These centers span $7\pi T/4$. With the [R513 conversion](../R513/check.py) $T=\hbar/m$ at the nominal frequency, the two illustrative masses $7.4\times10^{-30}$ and $5.08\times10^{-29}$ eV require approximately **15.50 million and 2.26 million years**, respectively. The full admissible exposure widths are under 35,420 and 5,160 years. These are separate designs for the two central masses. One design here spans a two-percent frequency band. The full mass range is wider. The epochs start near the onset of oscillation in a prescribed matter background. Comparing local time records separated by decades requires a new conditioning analysis. No matching observed vector or measurement capability is assumed.
