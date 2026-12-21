# R114 proof · share ambiguity and calibration

## Premises and coordinates

Let $z=pc/U$ and $H=Uf(z)$, where $U,c>0$, $f(0)=1$, $f'(0)=0$, and $f$ is differentiable and strictly convex on the portion used. Write $\beta=f'(z)$ and $g=f-zf'$. On an invertible slope interval, the Legendre relation gives
\[
  g'(\beta)=-z,\qquad f(z(\beta))=g(\beta)+\beta z(\beta).
\]
The stipulated reading is $R(\beta)=b+(1-b)g(\beta)$ with constant $0\le b<1$. This is a conditional response model, not an operational universal clock law. All variables in these equations are dimensionless except $p,U,c$ in $z$; $H$ has energy units. The same rest normalization means $R(0)=g(0)=1$ and $z(0)=0$.

## T01 · Exact curve ambiguity

For every candidate $\tilde b<1$, define
\[
 g_{\tilde b}(\beta)=\frac{R(\beta)-\tilde b}{1-\tilde b},\qquad
 z_{\tilde b}(\beta)=-\frac{R'(\beta)}{1-\tilde b},\qquad
 f_{\tilde b}(z_{\tilde b}(\beta))=g_{\tilde b}(\beta)+\beta z_{\tilde b}(\beta).
\]
If $R(0)=1$, $R'(0)=0$, and $R''<0$ on the calibrated interval, then $g_{\tilde b}(0)=1$, $z_{\tilde b}(0)=0$, and
\[
 \frac{d z_{\tilde b}}{d\beta}=-\frac{R''}{1-\tilde b}>0,
 \qquad f_{\tilde b}''(z_{\tilde b})=-\frac{1-\tilde b}{R''}>0.
\]
Thus each such share defines a strictly convex normalized dispersion on the covered dual interval and reproduces the same exact $R$. The ambiguity is a scale change of the inferred $z$ together with a corresponding curvature change. A fixed Newtonian curvature $f''(0)$ would remove it through $R''(0)=-(1-b)/f''(0)$; rest-rate normalization alone does not.

## T02 · One point does not determine the share

Use the development controls $f_R(z)=\sqrt{1+z^2}$ and $f_L(z)=1+\ln\cosh z$. Both are even, have $f(0)=1$, $f'(0)=0$, $f''(0)=1$, are strictly convex, and have invertible slopes tending to $1$ at positive large $z$. Their responses are $g_R(1)=1/\sqrt2$ and $g_L(1)=1+\ln\cosh(1)-\tanh(1)$. Set
\[
 b_R=0,\qquad b_L=\frac{g_R(1)-g_L(1)}{1-g_L(1)}\simeq 0.1065.
\]
Then $b_R+(1-b_R)g_R(1)=b_L+(1-b_L)g_L(1)=1/\sqrt2$, at the same normalized momentum $z=1$. Their local speeds differ: $\beta_R=1/\sqrt2$ and $\beta_L=\tanh 1$. This is a collision of a rate reading indexed by momentum alone, not of the full $R(\beta)$ record. Both shares are admissible, both laws have the same rest normalization and rest curvature, and both limiting slopes are $1$. Thus this control only illustrates the scalar-reading ambiguity; the exact full-curve ambiguity is established by T01. The controls were selected after the premise and are not observations or blind predictions.

An independent ordinate anchor $g_*=g(\beta_*)$ at the same state is sufficient when $g_*\ne1$:
\[
 b=\frac{R_*-g_*}{1-g_*}.
\]
At $g_*=1$ (in particular rest), the denominator vanishes and $R_*=1$ for every share. Alternatively, an independently calibrated nonzero pair $(z_*,R'(\beta_*))$ suffices because $R'=-(1-b)z$, giving $b=1+R'/z_*$. A response value alone is not that derivative calibration. The estimate must lie in $[0,1)$; otherwise the anchor and stipulated model are incompatible.

## T03 · Error bounds and singular cases

Suppose the derivative/momentum anchor has absolute errors $|\widehat R'-R'|\le\epsilon_s$ and $|\hat z-z|\le\epsilon_z$, with $|z|\ge z_{\min}>\epsilon_z$ and $|R'|\le S$. For $\hat b=1+\widehat R'/\hat z$,
\[
 |\hat b-b|\le \frac{\epsilon_s}{z_{\min}-\epsilon_z}
 +\frac{S\epsilon_z}{z_{\min}(z_{\min}-\epsilon_z)}.
\]
The lower bound on $|z|$ is essential: this estimate diverges as the calibration approaches rest. If only a noisy response sample at an uncertain $\beta$ is available, a declared Lipschitz bound $|R'|\le L$ gives $|\Delta R|\le\epsilon_R+L\epsilon_\beta$, but does not bound share error because the exact one-point ambiguity remains. For a fixed independently known share and $1-b\ge k_{\min}>0$, a derivative error $\epsilon_s$ induces $|\Delta z|\le\epsilon_s/k_{\min}$; without a share lower-gap bound, the inverse is ill-conditioned as $b\to1$.

If the derivative is estimated from values at $\beta\pm h$, with each response reading error at most $e$ and a declared bound $|R'''|\le M$ on that cell, then the centered difference has
\[
 |\widehat R'-R'|\le e/h+Mh^2/6.
\]
The first term follows from the two endpoint errors divided by $2h$; the second is the standard Taylor remainder for the centered quotient. This gives $\epsilon_s=e/h+Mh^2/6$ in the share bound above. Neither $M$ nor the finite-difference calibration is supplied by point readings alone.

Rest is singular for share inference: $z=0$, $R=1$, and $R'=0$ for every $b$. At $b=1$ the response hides $g$ entirely; it is excluded by premise but is the limiting singular case. For exact data, an anchor outside $[0,1)$ or a record violating $R(0)=1$, $R'(0)=0$, or strict concavity on the declared interval is incompatible. For noisy records, incompatibility is established only if no value of $b\in[0,1)$ and no admissible dispersion falls within the declared error bars; a point estimate outside the interval by itself is not that test.

## T04 · Energy only on covered slopes

For any selected $b$, the data determine only the restricted reconstruction
\[
 z_b(\beta)=-\frac{R'(\beta)}{1-b},\qquad
 f_b(z_b(\beta))=\frac{R(\beta)-b-\beta R'(\beta)}{1-b},
 \quad \beta\in I_{\rm covered}.
\]
This gives $f_b$ only on $z_b(I_{\rm covered})$. An interval endpoint with missing slope coverage does not supply an asymptote, a global dispersion, or an energy law outside that image. A truncated interval, sampled curve with unbounded interpolation error, or noninvertible slope map blocks full Legendre reconstruction. For finite samples, concavity and a smooth interpolant are extra premises; the equations above apply to an exact curve or to a separately bounded reconstruction, not arbitrary pointwise data.

## T05 · More species

For species $i$ with unknown shares $b_i$, suppose all have the same underlying $g$ and $R_i=b_i+(1-b_i)g$. Multiple species do not fix the absolute share scale. For any admissible $s>0$, let $g_s=1+s(g-1)$ and $1-b_{i,s}=(1-b_i)/s$. Then every $R_i$ is unchanged, and $g_s$ remains normalized and strictly concave. The allowed $s$ interval is the one keeping all $b_{i,s}\in[0,1)$ and preserving any declared curvature constraints. A known share, independent $g$ anchor away from rest, or absolute curvature calibration can break this ambiguity. The time-matters D1-068 rank/minor result says common factorization across conditions requires equal process shares under its first-order family; it does not determine their common numerical value.

## Scope

The result is conditional on homogeneous one-dimensional dispersion, a differentiable invertible slope, a common rest normalization, and the stipulated affine-share response over the stated interval. No measured clock data, operational universal rate, universal relativistic law, or extrapolation outside covered slopes is established. Source repositories were read as pinned input only.
