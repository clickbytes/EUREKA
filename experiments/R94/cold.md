# R94/T01–T02 · Cold pressure null and lapse calibration

## T01 · Pressure leaves a per-particle energy constant

At zero temperature, fixed composition and fixed particle number
\(N=nV\), the reversible identity \(P=-(\partial E/\partial V)_N\)
with \(E=\epsilon(n)V\) gives
\[
P=n\epsilon'(n)-\epsilon(n),\qquad
\left(\frac{\epsilon}{n}\right)'=\frac{P(n)}{n^2}.
\]
For any reference density \(n_*\),
\[
\epsilon(n)=n\left[C+\int_{n_*}^{n}\frac{P(s)}{s^2}ds\right],
\quad
\mu_{ch}(n)=\epsilon'(n)=C+\int_{n_*}^{n}\frac{P(s)}{s^2}ds+\frac{P(n)}n.
\]
The constant C has energy-per-particle units. Replacing \(\epsilon\) by
\(\epsilon+\delta C n\) leaves P unchanged. The chemical potential shifts by
\(\delta C\), total energy at fixed count by \(N\delta C\), and the
negative trace \(\epsilon-3P\) by \(n\delta C\) in signature \((-+++)\).
[R209/F02](../R209/F02.md) corrects the former common shift and distinguishes
the fixed-reference constant above from the polytropic offset below. This is a
physical per-particle contribution once the fluid sector and reference
energy are specified; it differs from adding a constant to the total free
Hamiltonian as in P001, which leaves differences and free motion unchanged.
Pressure data alone do not set C.

Examples with \(K>0,n>0\): for \(P=0\), \(\epsilon=Cn\) and
\(\mu_{ch}=C\). For \(P=Kn^\Gamma,\Gamma>1\),
\(\epsilon=Cn+Kn^\Gamma/(\Gamma-1)\) and
\(\mu_{ch}=C+K\Gamma n^{\Gamma-1}/(\Gamma-1)\). For \(\Gamma=1\),
\(P=Kn\), the result is
\(\epsilon=n[C+K\ln(n/n_*)]\) and
\(\mu_{ch}=C+K[1+\ln(n/n_*)]\); the reference scale is required inside
the logarithm. The \(4/3\) and \(5/3\) polytropes use the general formula
with their respective exponents. In natural units \([n]=E^3\),
\([P]=[\epsilon]=E^4\), \([C]=E\), and
\([K]=E^{4-3\Gamma}\).

## T02 · Lapse ratio identifies C when density changes

In a static cold barotropic perfect fluid with positive enthalpy,
\[
\frac{dP}{\epsilon+P}=-d\ln N,\qquad dP=n\,d\mu_{ch},\qquad
\epsilon+P=n\mu_{ch}.
\]
Combining gives \(d\ln\mu_{ch}=-d\ln N\), hence Klein's relation
\(N\mu_{ch}=\mathrm{constant}\). This is STO E9b. The first equation is
the hydrostatic lapse integral used by SIRA R74; their combination is a
thermodynamic strengthening requiring the cold first law and particle
conservation.

Write \(\mu_{ch}=C+q(n)\) where q is fixed by the known pressure curve.
For two readings \((n_1,N_1),(n_2,N_2)\) and \(\lambda=N_2/N_1>0\),
\[
C=\frac{\lambda q(n_2)-q(n_1)}{1-\lambda},\qquad \lambda\ne1.
\]
The result is admissible only if \(C+q(n_i)>0\) and the input pair obeys
the assumed static hydrostatic relation. If \(n_1=n_2\), then q values
coincide: unequal lapses are inconsistent, while equal lapses leave C
unidentified. For \(P=0\), q is constant and the lapse ratio is one for
every C, so this method cannot determine the rest-energy constant. For a
constant pressure on a varying-density interval, \(d\mu_{ch}/dn=P'/n=0\),
again forcing equal lapse. Merely knowing an endpoint energy offset does
not replace these equilibrium assumptions.

If the ratio has bounded error \(|\delta\lambda|\leq\varepsilon_\lambda\)
and the interval excludes one, exact interval propagation uses
\(C(\lambda)=(\lambda q_2-q_1)/(1-\lambda)\), with derivative
\[
\frac{dC}{d\lambda}=\frac{q_2-q_1}{(1-\lambda)^2}.
\]
For a small error interval wholly on one side of one,
\(|\delta C|\) is bounded by the endpoint spread of this monotone map and
is approximately \(|q_2-q_1|\varepsilon_\lambda/(1-\lambda)^2\).
Conditioning diverges as the lapse ratio approaches one when \(q_1\ne q_2\).
An independent measurement of \(\mu_{ch}\) at one density instead gives
\(C=\mu_{ch}-q(n)\) directly.

## Verification

`cold_check.py` verifies the fixed-N thermodynamic identity, integration
families, dimensions by exponent bookkeeping, Klein/R74 relation, exact
two-point inverse, zero/equal-density/constant-pressure controls, positivity
and interval conditioning. It compares an independent 50-digit quadrature
of the pressure integral with the polytropic closed form and recovers C from
a generated lapse ratio. These are conditional equilibrium identities,
not an inference about a measured star or material.

Source comparison: STO `proofs/correspondence.py` E9b at
`27f8d868ed16cc121bd908dd641cb5859611d6a4` states the cold-fluid Klein
constant \(N\mu_{ch}\), using \(\mu_{ch}=(\epsilon+P)/n\). SIRA R74 at
`c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` uses the hydrostatic integral
\(\ln[N_2/N_1]=-\int dP/(\epsilon+P)\) and separately records interval
reconstruction limits. Neither source identifies C from pressure alone;
the two-point inverse here adds a known EOS pressure curve, cold first law,
two density readings and calibrated lapse ratio.
