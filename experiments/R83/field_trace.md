# R83/T01–T02 · Massive scalar trace and harmonic averages

**Status:** exact classical field identities and periodic-mode controls. No operational clock or isolated matter body is inferred from a field average.

## Source conventions

Pinned STO `proofs/trace.py` at `27f8d868ed16cc121bd908dd641cb5859611d6a4`, SHA-256 `4c9bca2a7b63b38210cee5b367d4c600613c293aa8e9b270ee013b24526b6ab0` ([R207/F01](../R207/F01.md) corrects the former mismatched prefix a8b6c4df5f07c0f7). It sets signature −+++, natural units and flat spacetime. The T2 implementation uses the improved tensor term (+\xi(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\phi^2), with equation of motion (\Box\phi=m^2\phi), and gives the on-shell trace
\[
T=(6\xi-1)(\partial\phi)^2+(6\xi-2)m^2\phi^2.
\]
At ξ=1/6, this reduces to (T=-m^2\phi^2). The pinned statement “vanishes when and only when the mass does” is a statement about an identity for a nontrivial field: at individual field nodes, (T=0) even for (m>0). Objectivity `proofs/scale.py` S1–S3 distinguishes common scale changes from composition-dependent ratios and gives the matter acceleration relation; it does not identify a scalar-field integral with an operational clock. STO E6/moving-calorimeter and R69 boundary notes concern finite-system stress integrals; the periodic field below is a separate idealized model.

## T01 · Pointwise zeros versus an identically traceless field

For (m>0) and conformal improvement ξ=1/6, (T(x)=-m^2\phi(x)^2\le0). A zero of φ at a particular event forces (T=0) at that event, but does not make the trace vanish as a field identity. For example, the homogeneous massive solution (\phi(t)=\Phi\cos(mt)), Φ≠0, solves □φ=m²φ. Its trace is −m²Φ²cos²(mt): zero at (mt=\pi/2+n\pi), negative at (mt=n\pi), and not identically zero. Its full-period mean is −m²Φ²/2. For the zero field or (m=0) the conformal trace is identically zero. Thus “matter without rest mass has no trace” is too broad if it is read as applying to every massless nonconformal matter theory; the stated T2 result specifically depends on conformal improvement and the massive scalar equation.

## T02 · Rest and traveling periodic modes

Use a real solution in a periodic spatial cell and time period,
\[
\phi(t,x)=\Phi\cos(\omega t-kx),\quad \omega^2=k^2+m^2,
\]
with $m\ge0$, $\Phi\ne0$ and $\omega>0$. Period averaging gives (\langle\cos^2\rangle=\langle\sin^2\rangle=1/2). At ξ=1/6,
\[
\langle T\rangle=-m^2\Phi^2/2.
\]
The improvement contribution to the spatially integrated energy is a spatial divergence, so it vanishes on the periodic cell. Therefore
\[
\langle E\rangle/V=\frac{\Phi^2}{4}(\omega^2+k^2+m^2)=\Phi^2\omega^2/2,
\quad \langle P_x\rangle/V=\Phi^2\omega k/2.
\]
The trace-to-lab-energy ratio is (\langle T\rangle/(\langle E\rangle/V)=-m^2/\omega^2). Declare the cell-integrated, conserved four-momentum before taking its Minkowski norm: (E_{\rm inv}/V=\sqrt{(E/V)^2-(P_x/V)^2}=\Phi^2\omega m/2), using ω²−k²=m². The trace-to-invariant-energy ratio is −m/ω. For the rest mode (k=0,\omega=m), both ratios are −1. For (k\ne0), they differ. For (m=0,k>0), the conformal trace vanishes and the four-momentum is null, so the trace-to-invariant-energy ratio is 0/0 and undefined; the formula -m/ω tends to zero as m→0⁺ at fixed nonzero k. For zero amplitude or zero frequency neither ratio exists. The trace-to-lab-energy ratio is zero. Ratios are dimensionless; (T), E/V and P/V all have natural-unit mass dimension four.

This four-momentum norm belongs to the declared periodic averaged model with cancelling boundary fluxes. A periodic cell is not a localized isolated lump, and no claim that its field is a bound clock or a material object follows. A fully localized system would require its walls, sources and boundary stresses in the total four-momentum, as in the scope statement of STO E6.

As a 50-digit numerical control, set (m=3,k=4,\omega=5,\Phi=2). Then ⟨T⟩=−18, E/V=50, P/V=40, (E_{inv}/V=30), giving ratios −18/50=−0.36 and −18/30=−0.6, respectively. Independent quadrature over one period confirms the trace mean.

## Reproduction and preserved failed check

Run `.venv/bin/python experiments/R83/field_trace_check.py`. It checks the conformal trace identity, pointwise node witness, exact periodic-mode ratios and a 50-digit quadrature. Successful output:

```text
PASS conformal massive trace is -m^2 phi^2; zeros are pointwise only
PASS periodic rest/traveling trace, lab energy, and invariant four-momentum ratios
m,k,omega, <T>, <E>, <P>, invariant E, T/E, T/E_inv = 3.0 4.0 5.0 -18.0 50.0 40.0 30.0 -0.36 -0.6
```

The first draft assertion substituted the on-shell relation into one expression but compared it against an unsimplified ω expression; SymPy correctly left a residual proportional to ω²−k²−m². Rewriting the assertion against the explicitly substituted (m^2(k^2+m^2)) form resolved this symbolic bookkeeping issue. Current run exits 0. No upstream files were modified.
