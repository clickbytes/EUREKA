# R115 proof · matched exterior mass and interior clocks

## Conventions and model boundary

Use a static weak-field metric with signature $(-,+,+,+)$ and write
$g_{00}=-(1+2U)$, where $U$ is dimensionless. Restoring SI units, the
linearized active source is $\rho+3p/c^2$. The interior is a uniform sphere
of radius $a$ and energy $E_i$, supported by a force-balanced thin shell of
energy $E_s$ and tension $pa/2$. Compare two prescribed source states with
the same $a,E_i,E_s$ and total energy $E=E_i+E_s$, but pressure difference
$\Delta p$. These are static development controls. Actual preparation and
support energy changes are not established here.

Each probe is stipulated to use the same calibrated transition. For a static
clock at radius $r$, its frequency transferred to a common exterior static
reference is $\nu_\infty=N(r)\nu_{\rm local}$, with lapse
$N=\sqrt{-g_{00}}=1+U+O(U^2)$. Define
$R_{12}=\nu_{\infty,1}/\nu_{\infty,2}$. Transfer paths and endpoint convention
are held fixed between source states. A common additive potential offset
cancels from $\ln R_{12}$. No uncalibrated local matter or scalar response is
silently treated as a frequency ratio.

## F01 · interior differential redshift

The linearized static source for $U$ is $\rho+3p/c^2$. The pressure shift in
the uniform volume changes the active density by $3\Delta p/c^2$; shell
tension changes by the amount needed to cancel its integrated active source.
Solving the spherical Poisson equation with the matched exterior boundary
condition gives, for $0\le r\le a$,
\[
 \Delta U(r)=\frac{2\pi G\Delta p}{c^4}(r^2-a^2),
 \qquad \Delta U(r\ge a)=0.
\]
The boundary value is zero because the total exterior mass is unchanged.
The transferred same-transition frequency ratio obeys
\[
 \boxed{\Delta\ln R_{12}=
 \frac{2\pi G\Delta p}{c^4}(r_1^2-r_2^2)}.
\]
Here $\Delta$ means the log ratio in pressure state 2 minus that in state 1,
and $\Delta p=p_2-p_1$. Thus positive $\Delta p$ lowers the central lapse
relative to the surface; the sign reverses on interchanging radii. Dimensions
are consistent: $G\Delta p(r_1^2-r_2^2)/c^4$ is dimensionless. The result is
first order in the weak metric and assumes the stipulated fixed source
geometry.

## F02 · two-radius pressure inverse

For known distinct interior radii and a calibrated common transfer convention,
the pressure contrast is
\[
 \boxed{\widehat{\Delta p}=\frac{c^4\,\Delta\ln R_{12}}
 {2\pi G(r_1^2-r_2^2)}}.
\]
This inverse exists only for $r_1^2\ne r_2^2$. It uses two independently
calibrated penetrating probes of one transition. A potential offset shared by
both probes cancels exactly. A metric-only exterior pair has zero pressure
contrast because $\Delta U=0$ outside the support; this does not exclude a
conditional scalar exterior contribution, and exterior metric equality cannot
infer the interior pressure split.

## F03 · deterministic error, cap and baseline

Let $\epsilon$ bound the error on the final double difference in $\ln R_{12}$:
the radial log-ratio difference between the two pressure states. Then
\[
 |\widehat{\Delta p}-\Delta p|\le
 \frac{c^4\epsilon}{2\pi G|r_1^2-r_2^2|}.
\]
For nonnegative endpoint pressures and the P040 dominant-energy caps,
\[
 p_{\max}=\min(E_i/V,2E_s/(3V)),\quad V=4\pi a^3/3,
 \qquad |\Delta p|\le p_{\max}.
\]
The largest allowed log-ratio signal is therefore
$2\pi Gp_{\max}|r_1^2-r_2^2|/c^4$; the possible observations under that cap and under zero are disjoint iff this exceeds $2\epsilon$. An individual observed magnitude above $\epsilon$ excludes zero. For a permitted sensor
interval $r_{\min}\le r\le r_{\max}<a$, the largest squared-radius baseline
is attained at the two interval endpoints. If the full interior is available,
the ideal supremum is approached by a central and near-surface pair, but the
shell boundary itself is not counted as a penetrating interior probe. The
error bound diverges as radii coincide, as required by the inverse
degeneracy.

## F04 · conditional scalar and nuisance identifiability

The ordinary metric contrast has known radial shape
$x_j=(r_j^2-r_0^2)/(r_1^2-r_0^2)$. A separately calibrated, non-universal
transition response may be parameterized by
$s_{kj}=\Delta K_k[\psi(r_j)-\psi(r_0)]/\psi_0$, following the conditional
sensitivity premise in P040/P042. The generic readout model
\[
 z_{kj}=b+\beta x_j+\gamma s_{kj}
\]
keeps a common nuisance offset $b$ separate from metric amplitude $\beta$
and conditional scalar amplitude $\gamma$. The scalar term is a conditional
fit template, not an observed effect. Under the universal conformal scaling
premise with fixed Jordan parameters, dimensional frequencies scale together
and local transition ratios are unchanged; that universal scaling alone does
not supply $\gamma$ or identify a local frequency ratio.

For example, use the same calibrated transition at $r_0$ and $r_1$ with
$x=(0,1)$ and zero differential scalar sensitivity, then a second calibrated
transition at $r_1$ with $x=1$ and normalized $s=1$. The design rows
$(x,s,1)$ are $(0,0,1),(1,0,1),(1,1,1)$, with determinant $1$, so $b,\beta,\gamma$
are identifiable in this stipulated model. If all $s_{kj}=q x_j$, the columns
for $\beta$ and $\gamma$ are collinear and only $\beta+q\gamma$ is measured.
This is an exact nuisance degeneracy, not evidence for either contribution.

## F05 · null controls, limits and scope

The controls are: $\Delta p=0$ gives zero differential redshift; $r_1=r_2$
gives zero metric signal and no pressure inverse; equal exterior mass gives
equal metric-only exterior readings (a conditional scalar exterior signal is
not excluded); a common additive metric potential offset cancels; exchanging
the two radii reverses the sign. The full-rank three-channel construction in
F04 is the minimum algebraic design for two amplitudes plus one common offset.
All clocks are static, share the stated transfer convention, and have
independently calibrated readout gains. Backreaction of material preparation,
pressure-dependent transition shifts, finite sensor size, transfer-path
changes, and support stresses beyond the prescribed leading-order source
remain outside this proof. No universal conformal effect, scalar signal,
material feasibility, or empirical clock result is inferred.

## References and source pins

P040 rev. 1 (registry parent commit `057704ba370040f5301b622c9b998c1315b579b7`),
P042 rev. 1 and P041 rev. 1 (`b5f6f3b526c8d865e839c0338f4b187c45e46ba7`),
P038 rev. 1 (`8a330d9dd91af27867f5c89074acfec4964610ab`). External reading
context: SPECIAL-THEORY-OF-OBJECTIVITY pin
`27f8d868ed16cc121bd908dd641cb5859611d6a4` (E6 material sensitivity context),
and SIRA pin `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` (inverse methodology).
These are pinned contextual inputs, not new empirical evidence. Reproduction:
`.venv/bin/python experiments/R115/check.py` from repository root.
