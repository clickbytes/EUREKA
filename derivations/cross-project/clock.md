# Root energy response and a conditional shared-rate example

## Scope and inputs

This note checks a supplied algebraic example. It does not propose a new clock law or empirical result. The root Hamiltonian uses the SEED homogeneous form and its explicit norm postulate. The differential comparison is the flat inertial receiver identity in the pinned STO moving-calorimeter note. The affine rate is an additional cross-model construction: time-matters D1-068 gives $R=b+aD$ for its first-order walk rates; this example selects $a+b=1$ and identifies $D$ with the Hamiltonian response $g$. D1-068 itself does not make that identification.

Pinned source revisions verified from `docs/pins.json`:

- SEED `04680c8c23ed664c83dd51f4ec4219f6e90e0322`, `docs/dispersion-control.md`.
- time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, `proofs/D1-068.md`.
- SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/moving-calorimeter.md`.

P022/F03 is a separate conditional model that imposes $\beta^2+R^2=1$; P071/F03 studies that same scaled response norm. They are checked separately by the B05 script and are not premises of the root-plus-share derivation below. P001/F03 supplies the log-cosh development control.

## Homogeneous energy differential

Let $H=Uf(z)$, $z=pc/U$, with $U>0$, $c>0$, $p$ in the chosen one-dimensional lab, and differentiable dimensionless $f$. Define

\[
\beta=f'(z),\qquad g=f-zf'.
\]

At fixed $U$,

\[
\frac{\partial H}{\partial p}=U f'(z)\frac{c}{U}=c\beta=v.
\]

At fixed $p$, $\partial z/\partial U=-z/U$, so

\[
\left.\frac{\partial H}{\partial U}\right|_p=f-zf'=g,
\qquad dH=v\,dp+g\,dU.
\]

For the positive root $f=\sqrt{1+z^2}$,

\[
H=\sqrt{U^2+(pc)^2}=E,\quad
\beta=\frac{pc}{E},\quad
g=\frac{U}{E}=\frac1\gamma=\sqrt{1-\beta^2}.
\]

Therefore this branch obeys the STO differential $dE=v\,dp+dU/\gamma$. The match is an exact identity conditional on the root Hamiltonian. SEED's norm is the physical input in its root derivation; a speed limit alone does not supply it.

## Root plus affine share

On the calibrated line $a+b=1$ of the general time-matters affine form, add the cross-model identification $D\mapsto g$. Write $k=1-b$. The supplied response is

\[
R=b+(1-b)g=b+kg,
\qquad 0\le b\le1.
\]

For $b<1$, the root branch gives

\[
g=\frac{R-b}{1-b}=\sqrt{1-\beta^2},\qquad
\beta^2+\left(\frac{R-b}{1-b}\right)^2=1,
\]

with the positive square root fixed by $g(0)=1$ and continuity. This equation is the SEED root norm written in terms of the base response $g$, after the affine readout is supplied. It is not the P022/F03 norm $\beta^2+R^2=1$.

Solving the affine relation for the share gives the direct diagnostic

\[
b=\frac{R-g}{1-g}
 =\frac{R-\sqrt{1-\beta^2}}{1-\sqrt{1-\beta^2}},
\qquad \beta\ne0.
\]

This requires a positive-branch estimate of $g$ from $\beta$, or an independent measurement of $g$. It does not identify a share from a rate alone without that base-response information.

## Degenerate and endpoint cases

- At $\beta=0$, the root has $g=1$ and $R=1$ for every $b$. The diagnostic is $0/0$; a rest rate does not identify the share.
- At $b=0$, $R=g=\sqrt{1-\beta^2}$, recovering the SEED root response.
- At $b=1$, the affine response is $R=1$, independent of $g$. This endpoint is allowed by the general time-matters share line. Away from rest, a calibrated nonzero $\beta$ and the root $g$ return $b=1$; at rest the share remains unidentified. The normalized expression with division by $1-b$ is not used at this endpoint.

The $b=1$ behavior differs from P022/F03 because that paper adds a norm directly on $R$. Under that distinct postulate $b=1$ forces $\beta=0$, incompatible with strict convexity on an interval. That conclusion does not transfer to the root-plus-share model here.

## Alternative dispersion and loss of the root norm

The P001/F03 control $f_L=1+\ln\cosh z$ satisfies $f_L(0)=1$, $f_L'(0)=0$, $f_L''=\operatorname{sech}^2z>0$, and $f_L'(z)\to1$ as $z\to+\infty$. Its response is

\[
\beta_L=\tanh z,\qquad
g_L=1+\ln\cosh z-z\tanh z.
\]

It does not satisfy the root norm. Exact expansion gives

\[
\beta_L^2+g_L^2-1=\frac{z^4}{12}-\frac{17z^6}{180}+O(z^8).
\]

The first mismatch is fourth order. This is a mathematical negative control, not an empirical alternative claim.

## Conditioning

For the share diagnostic $b=(R-g)/(1-g)$, treating $R$ and $g$ as inputs,

\[
\frac{\partial b}{\partial R}=\frac1{1-g},\qquad
\frac{\partial b}{\partial g}=\frac{R-1}{(1-g)^2}.
\]

On the root branch near rest, $g=\sqrt{1-\beta^2}=1-\beta^2/2+O(\beta^4)$. Thus $\partial b/\partial R\sim2/\beta^2$; the inversion is ill-conditioned as $\beta\to0$, matching the exact rest degeneracy. This is an algebraic conditioning statement, not an uncertainty or measurement-performance estimate.

## Reproduction

Run `.venv/bin/python experiments/B05/clock_check.py` from the repository root. The trace is exposed by `tools/analytical_clock.py::trace()`. The control also checks P022/F03 and P071/F03 as a distinct scaled-root model and verifies that its order-$z^2$ curvature differs from the $b$-independent SEED root when $b\ne0$.
