# R89/T04 · Scalar traction correction at a thin spherical shell

## Fixed-source scalar profile

Take a thin spherical shell of radius $a>0$ with integrated trace $S_0$, coupled to the canonical mediator by $\Box\psi-\mu^2\psi=-\alpha T$, in the static flat approximation. The R86-normalized exterior and regular interior solutions are
\[
\psi_+(r)=\frac{\alpha S_0\,\mathrm{sinhc}(x)}{4\pi}\frac{e^{-\mu r}}r,\qquad
\psi_-(r)=\frac{\alpha S_0e^{-x}}{4\pi x}\frac{\sinh(\mu r)}r,
\quad x=\mu a.
\]
Here $\mathrm{sinhc}(x)=\sinh(x)/x$, with its continuous value $1$ at $x=0$. The field is continuous at the shell. Integrating the radial equation through the surface gives
\[
[\psi']_{a}:=\psi'_+(a)-\psi'_-(a)=-\frac{\alpha S_0}{4\pi a^2}.
\]
This sign follows from the source convention $-\alpha T$ and agrees with the decaying exterior derivative. It has a finite $\mu\to0$ limit; the interior field tends to the constant $\alpha S_0/(4\pi a)$ and its derivative tends to zero.

## Radial stress jump and mechanical balance

For a static radial canonical scalar, the radial spatial stress is
\[
T^\psi_{rr}=\tfrac12(\psi')^2-\tfrac12\mu^2\psi^2.
\]
Since $\psi(a)$ is continuous, the mass term cancels in the jump. Define the symmetric limiting derivative $\bar\psi'=(\psi'_++\psi'_-)/2$. The distributionally matched traction correction is
\[
\Delta T^\psi_{rr}:=T^\psi_{rr}(a+)-T^\psi_{rr}(a-)
=\bar\psi'[\psi']_a,
\]
with
\[
\bar\psi'=\frac{\psi(a)}2\left[\mu(\coth x-1)-\frac2a\right],\qquad
\psi(a)=\frac{\alpha S_0e^{-x}\sinh x}{4\pi\mu a^2}.
\]
The apparent $\mu$ denominator is removable at $\mu=0$. In that limit $\Delta T^\psi_{rr}=\alpha^2S_0^2/(32\pi^2a^4)>0$ when $\alpha S_0\ne0$. At $\alpha=0$ or $S_0=0$ it vanishes. The jump is $O(\alpha^2)$, as expected since the field and its first derivative are $O(\alpha)$ for a fixed source.

Use the explicit normal-stress convention that radial equilibrium of a thin shell is
\[
p_{in}-p_{out}+T^\psi_{rr}(a-)-T^\psi_{rr}(a+)=\frac{2\sigma}{a}.
\]
Thus for prescribed pressure difference the required correction to the R87 Laplace tension is
\[
\delta\sigma=-\frac a2\Delta T^\psi_{rr}.
\]
The sign is fixed by putting interior minus exterior total radial stress on the pressure side. If instead pressure or shell energy is held fixed, the material must supply this tension change through its constitutive law; the scalar equation alone does not provide that law. This is the radial traction condition at leading nontrivial order, not a solved shell-material model.

## Matter exchange inside a nonzero-trace fluid

The action's matter exchange identity is $\nabla_\mu T_m^{\mu\nu}=\alpha T_m\nabla^\nu\psi$. In a flat static fluid at leading order this gives $dp/dr=\alpha T_m(r)\psi'(r)$. For a uniform nonzero trace $T_0$ across a region, $p(r)-p(0)=\alpha T_0[\psi(r)-\psi(0)]$ at leading order in the weak scalar response. A spatially varying shell-interior profile therefore requires a pressure gradient of order $\alpha^2$ when the shell trace is fixed. Radiation has $T_m=-\epsilon+3p=0$, so this source term vanishes exactly in the ideal conformal-fluid control. A constant field also gives zero gradient. Uniform pressure and nonzero trace cannot both be imposed as an exact static matter solution in a nonconstant scalar profile without extra support forces.

## Perturbative and verification limits

For fixed source, $\psi=O(\alpha)$, scalar stress and the traction/tension correction are $O(\alpha^2)$. The prescribed-source field is adequate for the leading field profile, but its positive field energy, interaction energy, pressure redistribution and mechanical work enter the closed preparation budget at $O(\alpha^2)$. The R87 matched-energy/matched-pressure labels need corresponding recalibration at that order. The radiation and $\alpha=0$ controls recover no exchange and no traction correction, respectively.

`traction_check.py` verifies continuity, the derivative jump, the average-derivative factorization, the massless limit, zero-coupling/source controls, and a 50-digit evaluation. Command: `python experiments/R89/traction_check.py`.

Correction record: the first pass omitted the shell form factor $\mathrm{sinhc}(x)$ from the exterior amplitude and the matching $x$ in the regular interior normalization. The boundary value retained these factors, but the displayed profiles were inconsistent. They are corrected above and the derivative jump is now checked directly from the profiles. The first sign pass also wrote the tension correction with the opposite sign while defining the jump as exterior minus interior; it is withdrawn. With the stated equilibrium convention, $\delta\sigma=-a[T^\psi_{rr}]_{out-in}/2$; the exact massless limit is positive for the stress jump and therefore gives a negative tension correction.
