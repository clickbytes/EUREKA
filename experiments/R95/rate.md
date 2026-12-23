# R95/T03–T04 · Warm equilibrium and anisotropic lapse obstruction

## T03 · Warm Gibbs–Duhem, Tolman–Klein and hydrostatics

For a one-species fluid described by Helmholtz free density \(F(n,T)\),
use \(P=nF_n-F\), \(s=-F_T\), \(\epsilon=F+Ts\), and
\(\mu_{ch}=F_n\). These definitions imply the local identities
\[
dP=s\,dT+n\,d\mu_{ch},\qquad \epsilon+P=Ts+n\mu_{ch}.
\]
For a static perfect fluid in full thermal and chemical equilibrium,
Tolman and Klein give \(TN=\text{const}\) and
\(\mu_{ch}N=\text{const}\). Therefore
\(dT=-T d\ln N\), \(d\mu_{ch}=-\mu_{ch}d\ln N\), and
\[
dP=-(Ts+n\mu_{ch})d\ln N=-(\epsilon+P)d\ln N.
\]
This recovers the SIRA R74 hydrostatic lapse integral. Conversely, if
hydrostatics and Tolman hold, Gibbs–Duhem plus the Euler identity give
\(n d\mu_{ch}=-n\mu_{ch}d\ln N\); for \(n>0\), Klein follows.
If hydrostatics and Klein hold, then
\(s dT=-Ts d\ln N\); Tolman follows only where \(s\ne0\). Where $s=0$, the algebraic implication loses its coefficient. On a zero-entropy interval it alone gives no gradient constraint. At an isolated zero, smooth continuation may still fix the gradient. Zero temperature by itself does not cause this loss if $s\ne0$. Positive temperature is needed for lapse recovery by a temperature ratio. See [R209/F03](../R209/F03.md). If full equilibrium is established, two local temperature
readings give \(N_2/N_1=T_1/T_2\), but temperature is not inferred from
pressure alone.

STO E9b is specifically the cold one-species result
\(N\mu_{ch}=\mathrm{const}\), with
\(\mu_{ch}=(\epsilon+P)/n\). SIRA R74's stated matter route is
\(\ln(N_2/N_1)=-\int dP/(\epsilon+P)\), with interval bounds and a
comparison to a separate gravity route. Its note explicitly says calling
that matter-derived potential a clock rate uses the equivalence principle;
its engine-sector caution allows matter/free-fall and clock response to
differ. The equilibrium identities here do not erase that source-status
distinction or turn a table into independent clock data.

## T04 · Anisotropic stress breaks the pressure-only lapse path

For a static spherical stress tensor with energy density \(\epsilon\),
radial pressure \(p_r\), and tangential pressure \(p_t\), conservation gives
\[
p_r'=-(\epsilon+p_r)\frac{N'}N+\frac{2(p_t-p_r)}r.
\]
Where \(w=\epsilon+p_r>0\), the true lapse gradient is
\[
\frac{N'}N=-\frac{p_r'}w+\frac{2\Delta}{r w},\qquad \Delta=p_t-p_r.
\]
The isotropic pressure path misses the second term. Across \([r_1,r_2]\),
\[
\ln\frac{N(r_2)}{N(r_1)}+
\int_{r_1}^{r_2}\frac{p_r'}w dr
=\int_{r_1}^{r_2}\frac{2\Delta}{r w}dr.
\]
If \(|\Delta(r)|\leq D(r)\) and \(w(r)\geq w_{min}>0\), then the
absolute lapse-log error of the isotropic reconstruction obeys
\[
|\delta\ln N|\leq\frac{2}{w_{min}}\int_{r_1}^{r_2}\frac{D(r)}rdr.
\]
Regularity at the center requires \(\Delta=O(r^2)\); this makes the bound
integrable from \(r_1=0\). If \(D(r)\leq D_0r^2\) on \([0,R]\), then
\(|\delta\ln N|\leq D_0R^2/w_{min}\). If enthalpy approaches zero, this
bound provides no finite guarantee.

An explicit conservation-level witness fixes \(\epsilon=1\),
\(p_r=P_0>0\), and sets either \(p_t=P_0\) or
\(p_t=P_0+\lambda r^2\) with \(\lambda\ne0\). The first has constant
lapse; the second has \(N'/N=2\lambda r/(1+P_0)\), hence
\(\ln[N(R)/N(0)]=\lambda R^2/(1+P_0)\). Both share the same \(\epsilon\)
and radial-pressure profile, and the anisotropy is center regular. With
\(D_0=|\lambda|\), the conservative bound is attained. These are solutions
of stress conservation in prescribed static geometry, not claimed solutions
of all Einstein equations. An independent lapse/metric measurement or a
bound on anisotropy is needed to recover lapse from \(p_r,\epsilon\) alone.

SIRA R74's anisotropy study reports that the pressure-derived matter rate
is more sensitive to anisotropy than its mass route; it flags a surface
anisotropy of 0.2 in its reported control. That is a numerical diagnostic
under its sampled Earth profile, not a universal bound. The term above
shows structurally why a perfect-fluid path identity cannot be applied
unchanged to anisotropic stress.

## Verification

`rate_check.py` verifies the warm identities, hydrostatic implication
directions and anisotropic conservation rearrangement symbolically. It
integrates independent 50-digit thermal/lapse controls and the regular
anisotropic witness, checking the conservative bound and center limit.
Source comparisons use STO E9b at pin
`27f8d868ed16cc121bd908dd641cb5859611d6a4` and SIRA R74 at pin
`c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f`. No upstream scripts or
empirical inputs are used.
