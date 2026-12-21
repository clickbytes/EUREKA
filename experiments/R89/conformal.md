# R89/T01–T03 · Variational trace source and universal matter scaling

## Action and frame conventions

Use the frozen four-dimensional classical action with signature \((-+++ )\):
\[
S=\int\sqrt{-g}\left[R/(2\kappa)-(\nabla\psi)^2/2-\mu^2\psi^2/2\right]d^4x+S_m[\tilde g,\chi],\quad \tilde g_{\mu\nu}=A(\psi)^2g_{\mu\nu},\quad A>0,\quad \alpha=d\ln A/d\psi.
\]
Define the Einstein-frame Hilbert tensor by
\(T^E_{\mu\nu}=-2(\sqrt{-g})^{-1}\delta S_m/\delta g^{\mu\nu}\), and the Jordan-frame tensor by varying \(\tilde g^{\mu\nu}\). At fixed \(\psi\), \(\delta\tilde g^{\mu\nu}=A^{-2}\delta g^{\mu\nu}\) and \(\sqrt{-\tilde g}=A^4\sqrt{-g}\). Thus
\[
T^E_{\mu\nu}=A^2T^J_{\mu\nu},\qquad T_E=A^4T_J.
\]
The algebraic conversion follows from metric variation; interpreting these as on-shell matter stresses additionally assumes the matter equations.

## Scalar equation, Ward identity and signs

At fixed \(g_{\mu\nu}\), \(\delta\tilde g_{\mu\nu}=2\alpha\tilde g_{\mu\nu}\delta\psi\), so \(\delta S_m/\delta\psi=\sqrt{-g}\alpha T_E\). Scalar action variation gives \(\Box\psi-\mu^2\psi\), hence
\[
\Box\psi-\mu^2\psi=-\alpha T_E.
\]
The diffeomorphism Ward identity on matter equations is \(\nabla_\mu T_E^{\mu\nu}=\alpha T_E\nabla^\nu\psi\). For canonical scalar stress \(T_\psi^{\mu\nu}=\nabla^\mu\psi\nabla^\nu\psi-g^{\mu\nu}[(\nabla\psi)^2/2+\mu^2\psi^2/2]\), one has \(\nabla_\mu T_\psi^{\mu\nu}=(\Box\psi-\mu^2\psi)\nabla^\nu\psi=-\alpha T_E\nabla^\nu\psi\). The exchange terms cancel and total matter plus scalar stress is conserved. \(T_E\) has mass dimension four, \(\alpha\) inverse mass, and both sides of the scalar equation dimension three.

For a point mass with constant Jordan rest mass, \(S_p=-m_J\int ds_J=-m_J\int A(\psi)ds_E\). Thus \(m_E=A m_J\), and its trace is negative for positive rest mass at signature \((-+++ )\). For \(\alpha>0\), the source \(-\alpha T_E\) on the right is positive. Constant \(A\) or \(\alpha=0\) removes exchange and scalar source. A classically conformally invariant sector with \(T_J=0\) has no scalar source even if \(\alpha\ne0\). Field-dependent \(\alpha(\psi)\) adds no derivative term to this first variation or Ward identity. Quantum trace anomalies are excluded.

## Universal scaling and ratio controls

For universal \(A\), point-probe masses scale as \(m_E=A m_J\). Dimensional transition frequencies formed solely from fixed Jordan matter parameters scale by the same local factor in Einstein proper-time units. Therefore \(\nu_i^E/\nu_j^E=\nu_i^J/\nu_j^J\): a common scale cancels in a dimensionless clock ratio. At the same event and velocity, the conformal contribution to massive-probe acceleration is composition independent because \(\nabla\ln m_E=\nabla\ln A\). Conformal rescaling preserves null curves as unparameterized paths; it does not preserve affine parameter or assert every optical observable is unchanged.

An explicit nonuniversal extension shows the extra premise required. If \(m_i=A m_{iJ}e^{\kappa_i\psi}\), and transition frequencies follow the same species factor, then \(\nabla\ln(\nu_i/\nu_j)=(\kappa_i-\kappa_j)\nabla\psi\). A ratio gradient requires unequal added \(\kappa_i\); it vanishes for equal coefficients or zero field gradient. No transition signal follows from the universal action alone.

## Pinned comparisons and status

This derives the variational trace coupling compared in STO TC1–TC2; \(m_E=A m_J\) is the action form of STO E2. STO E8 distinguishes optical geometry, so only null-path conformal invariance is claimed. Objectivity S1/S3 compare common and differential scale response. Time-matters D3-001 is the common-scale representation baseline, while D3-008 requires differences between matter exponents for ratio content. Pinned source statuses are unchanged. This calculation supplies no empirical support. The action and nonuniversal extension are conditional model choices.

## Verification

`conformal_check.py` checks frame trace conversion, scalar variation, Ward cancellation, point-mass sign, dimensions and universal/nonuniversal ratio controls. These are exact classical identities under the listed action and matter equations; they do not establish that nature uses this action or a clock realizes the extra coupling.
