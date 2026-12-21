# R99/T01–T02 · Reset recoil and isolated invariant mass

## T01 · Sharp recoil partition bounds with external reset

For a target reset to the same rest mass M before each absorption, one photon
of energy \(e\ge0\) leaves recoil kinetic energy
\[
K(e)=Mc^2+e-\sqrt{M^2c^4+2Mc^2e}.
\]
The square root is the final invariant energy of the target-plus-photon
composite; subtracting it from initial rest energy plus incident energy
gives center-of-mass kinetic recoil. Direct differentiation gives
\[
K(0)=0,\quad K'(e)=1-\frac{Mc^2}{\sqrt{M^2c^4+2Mc^2e}},\quad
K''(e)=\frac{(Mc^2)^2}{(M^2c^4+2Mc^2e)^{3/2}}>0.
\]
For n reset events with \(e_i\ge0\), \(\sum e_i=L\), strict convexity
and Jensen imply the sharp minimum
\(nK(L/n)\), attained only by equal partition. With no per-event cap,
the sharp maximum is \(K(L)+(n-1)K(0)=K(L)\), attained by concentrating
all energy into one event (permutations included); this follows from
convexity on the simplex, whose vertices are the extreme allocations.
These are sums of target recoil energies only: each reset transfers
energy/momentum to an external support, so they are not one isolated
history's conserved final energy.

If each event also obeys \(e_i\le B\) and \(0\le L\le nB\), write
\(q=\lfloor L/B\rfloor\), \(r=L-qB\in[0,B)\). The sharp maximum is
\(qK(B)+K(r)+(n-q-1)K(0)=qK(B)+K(r)\), attained by q saturated events,
one remainder event if r>0, and zeros otherwise. The minimum remains
\(nK(L/n)\), since the equal allocation is feasible. At \(L=nB\), the
maximum/minimum coincide. The cap is an additional protocol constraint.

## T02 · Isolated absorption and sharp invariant interval

For an initially resting target of rest mass M that absorbs total incoming
radiation energy L and net vector momentum \(\mathbf P\), conservation
gives total final energy \(Mc^2+L\), momentum \(\mathbf P\), and invariant
mass
\[
M_f=\frac{\sqrt{(Mc^2+L)^2-c^2|\mathbf P|^2}}{c^2}.
\]
Nonnegative massless radiation measures obey \(|\mathbf P|\le L/c\).
Without further angular data this gives the sharp interval
\[
\sqrt{M^2+2ML/c^2}\le M_f\le M+L/c^2.
\]
The lower endpoint is attained by collinear photons, the upper by zero
net momentum (opposite balanced beams). For L=0 both endpoints reduce to M.

For an axial angular probability measure with direction cosine \(\mu\),
write \(m_1=\mathbb E\mu\), \(s=m_2=\mathbb E\mu^2\). Then
\(P_z=Lm_1/c\) and Cauchy gives \(m_1^2\le s\le1\). At calibrated s,
\[
\frac{\sqrt{(Mc^2+L)^2-L^2s}}{c^2}\le M_f\le M+L/c^2.
\]
Both endpoints are sharp for every \(s\in[0,1]\). The upper endpoint uses
equal energy at \(\mu=+\sqrt{s}\) and \(-\sqrt{s}\). The lower uses a
single axial ring at \(\mu=+\sqrt{s}\) (or its mirror), so \(|m_1|=\sqrt{s}\).
Mixtures of these distributions preserve \(m_2=s\) and attain every
intermediate flux moment. For \(s=0\), all directions are transverse and
the flux vanishes; for \(s=1\), the support is at \(\mu=\pm1\), with
balanced and one-sided endpoint cases as above.

All these axial distributions have the same energy density and scalar
isotropic average pressure \(E/3\) for a trace-free massless field, and
the same normal stress \(Es\); their flux \(Em_1\), net momentum and
absorber recoil can differ. This is the sector separation emphasized by
R96/MATTER PSS. Only the complete incident four-momentum fixes the isolated
final invariant mass. Do not combine reset recoil sums with this isolated
invariant interval.

## Verification

`partition_check.py` checks strict convexity, sharp Jensen/extreme-point
allocations with and without a cap, Lorentz-invariant mass bounds, axial
moment realizability and exact rational controls, plus 50-digit numerical
values for a finite-cap partition and fixed-s angular states. These are
four-momentum identities; no detector dynamics or microscopic absorption
selection rule is added.
