# R86/T03–T04 · Periodic transfer and radial moment null

**Conditional result.** For the frozen static flat-space ansatz
\((\nabla^2-\mu^2)\psi=-gT\), finite positive \(\mu\) filters each
Fourier component by \(g/(q^2+\mu^2)\). A uniform detector and the R85
weight therefore see different components of the coherent periodic source.
Two calibrated spherical exterior charges at distinct finite ranges do not
identify a general signed radial trace distribution: three distinct shells
admit a nonzero exact null perturbation. These statements assume the
stipulated mediator equation; they are not claims about measured clock
response or mechanically realizable stress histories.

## Pins, dimensions, and source

Frozen plan commit: `b132bd56c6965ad093bbafd939b9f774d796486a`;
`experiments/R86/PLAN.md` SHA-256
`caa1ce029499579dc97a7c4270d0efee048ba03aa019f6c8b5ccd5aa7062ba2f`.
The R85 coherent pair is the source record. Its time-averaged trace density
is \(T(X)=-36[1+\cos(2kX)]\), with \(k=4\), in the source normalization
of R85/T05. The physical density has mass dimension four; \(g\) has
dimension minus one, \(\mu,k\) dimension one, and \(\psi\) dimension one.
The response and detector contrasts below are dimensionally consistent.
Read-only upstream inputs are those listed by the R86 plan; no upstream
scripts or external data were used.

## T03 · Two exact routes for the periodic transfer

At \(\mu>0\), periodic Fourier eigenmodes have
\(\nabla^2 e^{iqX}=-q^2e^{iqX}\). Thus each coefficient satisfies
\(-(q^2+\mu^2)\psi_q=-gT_q\), or
\(\psi_q=gT_q/(q^2+\mu^2)\). Applied to the constant and \(2k\) modes,

\[
 \psi(X)=-\frac{36g}{\mu^2}
          -\frac{36g}{\mu^2+4k^2}\cos(2kX).
\]

Independently, substituting this ansatz in the one-dimensional periodic
Helmholtz equation gives \((\partial_X^2-\mu^2)\psi+gT=0\) coefficient
by coefficient: the constant terms cancel and the cosine terms cancel
because \(\partial_X^2\cos(2kX)=-4k^2\cos(2kX)\). The exact symbolic
checker verifies both routes.

Take normalized spatial average over one source period, \(\langle\cdot\rangle\).
For uniform detector \(W_0=1\),
\(\langle W_0\psi\rangle=-36g/\mu^2\). For the R85 ideal weight
\(W=1+\cos(2kX)\), with \(\langle W\rangle=1\),

\[
 \langle W\psi\rangle=-\frac{36g}{\mu^2}
                         -\frac{18g}{\mu^2+4k^2}.
\]

Shifting this weight by half the harmonic wavelength \(\pi/(2k)\) flips
the cosine sign and yields
\(-36g/\mu^2+18g/(\mu^2+4k^2)\). The shifted-minus-uniform and
weighted-minus-uniform responses are respectively opposite and equal in
magnitude, \(18g/(\mu^2+4k^2)\). If relative phase is randomized, the
source harmonic averages to zero and the spatially weighted mean response
equals the uniform response. This control removes the spatial contrast.

At \(\mu=0\), periodic Poisson solvability requires zero spatial mean of
the forcing \(gT\), violated here for \(g\ne0\). The formula's divergent constant
mode is not a periodic solution; adding a constant to a putative Poisson
solution cannot repair the incompatible mean. If the source mean were
zero, the Poisson solution would have an arbitrary additive constant until
a gauge/mean convention were fixed. For fixed \(\mu>0\), the \(k\to0\)
limit at a fixed spatial point merges the two components:
\(\psi\to-72g/\mu^2\). Taking \(\mu\to0\) after that diverges for \(g\ne0\). For nonzero \(k\) approaching zero with a changing full period, the normalized weighted average instead tends to \(-54g/\mu^2\). At \(k=0\) the weight is constant two and must be renormalized. A fixed finite periodic box only allows discrete harmonics. See [R207/F04](../R207/F04.md).

## T04 · Two finite-range charges leave a radial null family

For a signed spherical shell measure with integrated trace \(S_i\) at
radius \(r_i>0\), the exterior charge at range \(M>0\) is
\(Q_M=\sum_i S_i h_M(r_i)\), where
\(h_M(r)=\sinh(Mr)/(Mr)\). Choose radii \(r_1=1,r_2=2,r_3=3\) and
two calibrated ranges \(M_1=1,M_2=2\) in the chosen length units. Write
\(a_i=h_{M_1}(r_i)\), \(b_i=h_{M_2}(r_i)\), and set

\[
 (S_1,S_2,S_3)=c=(a_2b_3-a_3b_2,\ a_3b_1-a_1b_3,\ a_1b_2-a_2b_1).
\]

The dot products \(a\cdot c=b\cdot c=0\) by the cross-product
identity. The vector is nonzero (in particular \(c_1\ne0\)), so this is
a nonzero exact radial source with zero charge at both measured ranges.
Numerically, its shell weights are approximately
\((38.1832072457,-33.4533515617,4.72925671162)\). Adding any multiple
of this shell measure to a source leaves both calibrated charges unchanged
while changing the radial distribution. The result is a two-measurement
rank obstruction, not a reconstruction of radial structure.

At small range, \(h_M(r)=1+M^2r^2/6+M^4r^4/120+\cdots\), so
\(Q_M=M_0+M^2M_2/6+M^4M_4/120+\cdots\), where
\(M_n=\sum_iS_ir_i^n\). Near \(M=0\), the leading reading is the same
total signed trace \(M_0\); the first radial sensitivity is suppressed
by \(M^2\). Estimating moments from nearby small ranges is consequently
ill-conditioned even apart from the exact null for arbitrary profiles.

The shell construction imposes signed trace measures as source inputs. It
does not establish that the null perturbation is a mechanically admissible
full stress history. A nonnegative-density restriction would require a
positive baseline and a sufficiently small signed perturbation while
respecting the trace/stress relations. No such matter model is assumed
here.

The frozen target also supplies the total signed trace as known input. Add
the row \(h_0(r_i)=1\) to the two finite-range rows and use four shells at
\(r=1,2,3,4\). The resulting \(3\times4\) matrix has the nonzero null
vector of signed maximal minors. Explicitly, with columns
\((1,h_1(r_i),h_2(r_i))^T\), the weights are approximately
\((139.648478265,-219.652842047,89.4634761778,-9.45911239558)\).
The cofactor identity proves that their sum and both charges are zero
exactly. Thus even known total trace plus two finite-range charges does not
identify radial structure. To demonstrate compatibility with nonnegative
shell weights, start from baseline \((300,300,300,300)\) and add one tenth
of this null vector. Every perturbed weight remains positive, while total
and both charges remain unchanged. This is a mathematical source
construction only; mechanical stress admissibility remains open.

## Verification

Command: `.venv/bin/python experiments/R86/transfer_check.py`. It checks
the periodic equation and Fourier route symbolically, detector normalization,
phase shift, randomized-phase limit, \(k\to0\), and both exact shell
null identities. The numerical shell residual is recomputed at 60 decimal
digits; normalized residual is below \(10^{-60}\). Full output:

```text
PASS periodic ODE and Fourier routes; uniform, weighted, shifted detector means
mu=0: nonzero mean source violates periodic Poisson solvability; zero mode has no unique constant
T04 exact shell weights: ['38.1832072457', '-33.4533515617', '4.72925671162']
T04 60-digit max charge residual: 3.1861838e-58 normalized: 5.5143346e-61
PASS two calibrated ranges admit a nonzero three-shell radial null source
T04 known-total four-shell null weights: ['139.648478265', '-219.652842047', '89.4634761778', '-9.45911239558']
T04 60-digit max total/charge residual: 2.2303287e-57 normalized: 2.9947247e-61
T04 positive baseline/perturbation: total and two charges unchanged
PASS known total plus two ranges admit a nonzero four-shell null source
```
