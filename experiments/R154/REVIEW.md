# R154 independent review

## Scope

Reviewed `experiments/R154/proof.md` and `experiments/R154/check.py` for the moment identity, convention/sign consistency, toroidal initial data, pressure-history claims, and the proposed obstruction. This is a mathematical consistency review of the submitted derivation, not an independent Maxwell PDE derivation, empirical validation, or author acceptance.

## Findings

**Correction required before acceptance: Maxwell stress formula conflicts with the declared convention.** The proof declares \(\Pi=-T\), \(\operatorname{tr}\Pi=u\), and the momentum equation \(\partial_t g_i+\partial_j\Pi_{ij}=0\). For the standard Maxwell stress \(T_{ij}=\epsilon_0 E_iE_j+B_iB_j/\mu_0-u\delta_{ij}\), this convention gives \(\Pi_{ij}=u\delta_{ij}-\epsilon_0E_iE_j-B_iB_j/\mu_0\) and indeed \(\operatorname{tr}\Pi=u\). At \(B=0\), the integrated formula is therefore

\[
\int_V\Pi\,dV=U\,\mathbf1-\epsilon_0\int_V EE^T\,dV,
\]

not the proof’s \(U\mathbf1/2-\epsilon_0\int EE^T\). The printed formula has trace \(3U/2-2U=-U/2\), contradicting the earlier \(\operatorname{tr}\Pi=u\) (whose integrated trace is \(+U\)). The isotropic correction does not change the A-minus-C directional difference, so the proposed positive \(zz\) anisotropy witness can survive after correction. The absolute tensor formula and convention must nevertheless be made consistent, and the check should assert the trace/formula rather than only the factor-of-two moment identity.

**Correction required: initial torus energy is printed two ways, only one correct.** With \(dV=rH\,dr\,d\theta\,d\phi\) and \(|E|^2=f^2/H^2\), integration over \(\phi\) gives \(U=\pi\epsilon_0\int r f(r)^2/H\,dr\,d\theta\). The earlier expression \(\pi\epsilon_0\int f(r)^2/H\,dr\,d\theta\) omits the Jacobian factor \(r\); it is not equivalent to the following corrected expression in the proof. Remove or correct the first expression. The check currently establishes pointwise equality but does not check this integrated normalization.

## Claims checked and limitations

- The moment identity’s factor is consistent with the stated symmetric \(\Pi\), momentum balance, and zero-traction boundary term: \(I''_{ij}=2c^2\int\Pi_{ij}\,dV\). The check is an algebraic symmetrization check, not a derivation of the local PDE or boundary integration.
- The toroidal coordinate scale factors and volume factor yield equal initial pointwise energy for \(E_A=(f/H)e_\phi\) and \(E_C=(f/H)e_\theta\). Their divergence vanishes for axisymmetric fields as stated, and the azimuthal integral of their symmetric cross tensor is zero. The compact support away from coordinate degeneracies supports smooth zero extension.
- Under the corrected \(\Pi\) convention, the A-minus-C \(zz\) difference is \(+\epsilon_0\int E_{C,z}^2dV\), strictly positive for nonzero admissible \(f\); the omitted isotropic term cancels in the pair difference. Its finite-time persistence follows from continuity if the asserted smooth evolution exists.
- The full-pressure-history obstruction is sound conditional on the moment identity and equal zero traction: identical local \(p(x,t)\) gives identical \(u\) and \(I(t)\), hence identical integrated \(\Pi\). The torus construction only gives identical initial snapshots; it does not furnish equal later pressure histories. The text correctly avoids that stronger claim.
- The toroidal/poloidal sector statement and finite-propagation wall interval are plausible conditional Maxwell facts but are not proved by the symbolic check. The check excludes simulation and does not establish full evolution or support propagation.

## Review outcome

Return for the two explicit corrections above. No claim is made that the corrected derivation is empirically realized. Reproduction command reviewed: `.venv/bin/python experiments/R154/check.py` (passes its listed symbolic checks but currently misses both identified normalization/convention assertions).

## Adjudication of revised proof and check

Re-review of the revised files: both prior corrections are now addressed. The proof defines \(\Pi=uI-\epsilon_0EE^T-B_mB_m^T/\mu_0\), whose trace is \(u\), and the B=0 integrated formula uses \(UI\) as required. The torus energy now includes the Jacobian factor \(r\); its directional difference includes the corresponding \(2\pi r\) factor. The checker adds a trace identity for the isotropic coefficient. The previously noted mathematical errors are resolved.

The boundary identity also checks by direct integration by parts. Differentiating \(I'\) yields the symmetric volume term \(2c^2\int\Pi_{ij}\), minus the traction moment, minus \(\dot b_{ij}\), with \(b_{ij}=\oint x_ix_j S\cdot n\). In the stated empty-wall interval both boundary terms vanish, and \(p=u/3\) gives \(\int\Pi_{ij}=3(2c^2)^{-1}\,d^2\int x_ix_jp/dt^2\). The revised checker verifies the local product rules and runs successfully.

The sector argument is now explicit: in cylindrical coordinates the axisymmetric curl maps azimuthal fields to meridional fields and meridional fields to azimuthal fields; Maxwell evolution therefore preserves the two paired sectors by uniqueness. Their electric and magnetic components remain mutually orthogonal, so the two signs of \((A\pm C)/\sqrt2\) have identical pointwise energy throughout the claimed interval. The local stress cross term is nonzero initially, while its Cartesian integral vanishes under azimuthal integration; equivalently, equality of \(u\) and the empty-wall moment identity forces equality of the integrated tensors. I find this conditional argument coherent. It relies on smooth source-free Maxwell evolution, uniqueness, and finite propagation as stated; the SymPy checker does not independently prove those PDE facts or all-time support/sector assertions.

Updated outcome: the two earlier errors are corrected. The current proof/check are algebraically and structurally consistent within their declared Maxwell assumptions. Empirical realization remains unestablished. Reproduction command: `.venv/bin/python experiments/R154/check.py` (all four PASS lines).
