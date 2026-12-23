# R85 T01 · Curvature inversion audit

Status: completed algebraic audit. P037/F01 agrees with direct variation of the stated action. Local scalar compatibility is a necessary condition on the full tensor equations.

## Conventions and inputs

Four dimensions, signature $(-,+,+,+)$, $X=(\nabla\phi)^2$, and action density $R/(2\kappa)-X/2-V-\xi R\phi^2/2$. Here $[\phi]=1$, $[X]=[V]=4$, $[R]=2$, $[\kappa]=-2$. The scalar equation from this action is $\Box\phi-V'-\xi R\phi=0$. The metric equation is
\[
F G_{\mu\nu}=T^{\rm can}_{\mu\nu}+\xi(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)\phi^2,
\qquad F=\kappa^{-1}-\xi\phi^2.
\]
The undivided trace, with $Y=\Box\phi$, is
\[
-F R=(6\xi-1)X+6\xi\phi Y-4V. \tag{C1}
\]
This follows from $T^{\rm can\,\mu}{}_\mu=-X-4V$, $\Box(\phi^2)=2\phi Y+2X$, and the trace $G^\mu{}_\mu=-R$ on the geometric side. Together with the scalar equation, multiply the trace by $\kappa$ to get the system with dimensionless determinant
\[
\begin{pmatrix}\kappa F&6\kappa\xi\phi\\-\xi\phi&1\end{pmatrix}
\binom RY=\binom{-\kappa[(6\xi-1)X-4V]}{V'},
\quad \Delta=\kappa F+6\kappa\xi^2\phi^2=1+\kappa\xi(6\xi-1)\phi^2. \tag{C2}
\]
Dimensions are $[R]=2$, $[Y]=3$, and the matrix entries have dimensions $(0,-1;1,0)$, so $\Delta$ is dimensionless. Rank is two with one unique pair when $\Delta\ne0$. At $\Delta=0$, rank is one and compatibility requires the right side to obey the same row dependence; otherwise the local record is incompatible. If compatible, the local trace/scalar pair is underdetermined. In particular $\phi=0$ and $\xi=0$ are regular.

## P037/F01 comparison and critical sets

Substituting the scalar equation into C1 gives
\[
\Delta R=-\kappa[(6\xi-1)X+6\xi\phi V'-4V]. \tag{C3}
\]
P037/F01 states $T=(6\xi-1)[X+\xi R\phi^2]+6\xi\phi V'-4V$, which gives exactly $\Delta=D_{37}=1+\kappa\xi(6\xi-1)\phi^2$. The concern in the initial draft omitted $F$ from the left side of C1 and incorrectly concluded a mismatch; that attempted result is withdrawn. This correction was made after independently checking the undivided metric equation. F01 is consistent with the stated action.

Before dividing, F itself is not the scalar inversion denominator: $\Delta=\kappa F+6\kappa\xi^2\phi^2$. At $F=0$, $\Delta=6\kappa\xi^2\phi^2>0$ for reachable $F=0$, so scalar trace inversion is regular. $\Delta$ can vanish only for $0<\xi<1/6$ and $\phi^2=-[\kappa\xi(6\xi-1)]^{-1}$. On that surface, the two-equation matrix has rank one; compatibility is the exact row-dependence condition and, if met, $(R,Y)$ is underdetermined. For example $\xi=1/12$ gives $\phi^2=24/\kappa$. Finite perturbations across $\Delta=0$ show a pole when the projected right side is nonzero and nonunique behavior on the compatible surface; the undivided system controls the classification.

At $F=0$, the full undivided metric equation requires its right hand tensor to vanish componentwise. The trace alone supplies no such guarantee; no division by $F$ is valid. The local scalar trace system remains regular. This local result leaves tensor compatibility, stability, and global existence open.

## Controls and reproduction

`curvature_check.py` uses exact SymPy arithmetic. It checks the matrix determinant, agreement with F01, the C3/F zero distinction, and the critical-surface value. It includes $\xi=0,1/6,1/12,1/3$, $\phi=0$, quadratic/quartic potential examples and reachable $F=0$. The quadratic and quartic tests confirm the stated mass dimensions; they do not establish global field solutions. Command: `python experiments/R85/curvature_check.py`.

Correction record: an earlier draft omitted $F$ from the geometric side of the trace and reported a false F01 discrepancy. That error was corrected before the evidence was finalized; the false claim is retained here so it is not mistaken for a valid result. Source pins: EUREKA baseline `ab592546842e8b77a407c1612b2b73b24e99d92d`, P037 registry at that baseline; SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4` (`proofs/trace.py`); objectivity `fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d`.

## T02 · Covariant conservation audit

Use the Hilbert tensor from the same action, before moving the curvature coupling:
\[
T^{H}_{\mu\nu}=T^{can}_{\mu\nu}+\xi\{G_{\mu\nu}\phi^2+(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)\phi^2\}.
\]
Set the scalar residual $\mathcal E=\Box\phi-V'-\xi R\phi$. Direct differentiation gives $\nabla^\mu T^{can}_{\mu\nu}=(\Box\phi-V')\nabla_\nu\phi$. For $f=\phi^2$, the commutator is $\nabla^\mu(g_{\mu\nu}\Box f-\nabla_\mu\nabla_\nu f)=-R_{\nu\lambda}\nabla^\lambda f$. The divergence of $\xi fG_{\mu\nu}$ is $\xi G_{\mu\nu}\nabla^\mu f$ by contracted Bianchi. Combining terms gives
\[
\nabla^\mu T^H_{\mu\nu}=\mathcal E\nabla_\nu\phi.
\]
Thus the full Hilbert tensor is conserved on shell, including nonzero $R$ and nonconstant $\phi$.

When $\xi\phi^2G_{\mu\nu}$ is moved to the geometric side, the source is $S_{\mu\nu}=T^{can}_{\mu\nu}+\xi(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)\phi^2$ and the coefficient is $F=\kappa^{-1}-\xi\phi^2$. Its divergence is
\[
\nabla^\mu S_{\mu\nu}=\mathcal E\nabla_\nu\phi-\xi G_{\mu\nu}\nabla^\mu(\phi^2),\qquad
\nabla^\mu(FG_{\mu\nu})=G_{\mu\nu}\nabla^\mu F=-\xi G_{\mu\nu}\nabla^\mu(\phi^2).
\]
The derivative of the effective coefficient is essential. The reduced source alone is not covariantly conserved in general, even on shell. It can enter the balance equation only together with the variable-coefficient geometric term. Dropping $\xi\phi^2G_{\mu\nu}$ and then asserting source conservation is a failing truncated control.

For flat FLRW $ds^2=-dt^2+a(t)^2d\mathbf x^2$, homogeneous $\phi$, and $a=e^{Ht}$, $R=12H^2$ and $\Box\phi=-\ddot\phi-3H\dot\phi$. Take $V=0$, $\xi=1/6$, and $\phi=e^{-3Ht}$ as a deliberately rejected profile: its scalar residual is $-2H^2\phi$, so it is off shell for $H\ne0$. Valid explicit profiles are $\phi=e^{st}$ with $s^2+3Hs+2H^2=0$, hence $s=-H$ or $s=-2H$; direct substitution gives $\mathcal E=0$. At $H=0$ these reduce to constants, as required by the flat massless equation. Minimal coupling ($\xi=0$) and conformal coupling ($\xi=1/6$) both obey the covariant identity; a constant field has divergence zero but can hide an off-shell residual because $\nabla_\nu\phi=0$. An off-shell profile with nonzero gradient exposes the failure. The FLRW specialization follows from the same covariant commutator and Bianchi identities; no independent component computation is claimed in this paragraph.

Correction to the preceding draft: the first offered $e^{-3Ht}$ profile was not a solution and is explicitly withdrawn. The replacement $e^{-Ht}$ or $e^{-2Ht}$ satisfies the scalar equation. The independent coordinate-level FLRW check is implemented and passes in `curvature_check.py`; it verifies the divergence identity for a general homogeneous profile at conformal coupling.
