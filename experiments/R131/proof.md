# A05 · A finite transfer without an absolute momentum calibration

## F01 · Remove rest offsets first

Use two stable internal states of one receiver. In an inertial lab let $U_j=H_j(0)>0$, $M_j=m_j c^2>0$ (an inertia in energy units), and
$$
H_j=U_j-M_j+\sqrt{M_j^2+q^2},\qquad q=pc=s x.
$$
The setting x is dimensionless, s is an unknown positive energy common to the states, and a reversal changes the sign of q. All energies use one calibration. Take an independently established, strictly positive rest increment $Q=U_2-U_1$. The target is $\lambda=(M_2-M_1)/Q$, with no sign restriction. This model does not assume $U_j=M_j$. The offset Hamiltonian is the P070 family. SEED's norm supplies a route to a root function under stronger hypotheses. Its scale U cannot be silently replaced by M.

Measure each kinetic gap $K_j(x)=H_j(x)-H_j(0)$ with the appropriate same-state reference. Two rest readings or equivalent differential calibration are implicit. At $x\ne0$,
$$
K_j>0,\qquad K_j^2+2M_j K_j=s^2x^2.
$$
Squaring loses no branch under the stated positivity assumptions. At zero setting all gaps vanish regardless of inertia.

## F02 · What survives one matched setting?

Fix $x>0$, set $A=K_1(x)$, $C=K_2(x)$ and $W=s^2x^2$. Every $W>\max(A^2,C^2)$ gives a unique positive pair
$$
2M_1=W/A-A,\qquad 2M_2=W/C-C,
\qquad 2Q\lambda=(A-C)(1+W/(AC)).
$$
Conversely every solution has this form. In particular $A=C$ identifies $\lambda=0$ without either mass. Otherwise the sharp sign is that of $A-C$ and
$$
|\lambda|>\frac{|A^2-C^2|}{2Q\min(A,C)}.
$$
This is an open half-line in the specified direction. The finite end would require a zero inertia. The magnitude grows unboundedly. If the threshold already exceeds or equals one with positive sign, a full-inertia transfer $\lambda=1$ is ruled out without the extra setting. In general it is possible exactly for $A>C$ and $2QC>A^2-C^2$.

For example, take $A=2$, $C=1$, $Q=13/2$ in joules. With $W=24$ or $12$ square joules the inertia pairs are $(5,23/2)$ and $(2,11/2)$ J. The corresponding responses are 1 and $7/13$. The same positive rest energies $U_1=5$ J and $U_2=23/2$ J can be used in both. The first is a fully normalized root, the second is an affine increment with offsets. All paired kinetic and rest readings agree. The alternatives differ in the missing momentum calibration, not in the energy scale.

## F03 · Exactly one additional kinetic value suffices

Choose $r>1$ and measure $B=K_1(rx)$, maintaining the same gain. Eliminate $2M_1$ from the two quadratics:
$$
W=\frac{AB(B-A)}{r^2 A-B},\qquad
M_1=\frac{B^2-r^2 A^2}{2(r^2 A-B)}.
$$
The **entire positive image** is
$$
A,C>0,\qquad rA<B<r^2A,\qquad W>C^2.
$$
Indeed $B>A$ by monotonicity, so the denominator must be positive, and $M_1>0$ gives the lower inequality. Conversely these tests reconstruct positive masses and $s=\sqrt W/x$. Both quadratics hold and the positive branches give all readings back. The lower equality corresponds to zero $M_1$. The upper equality is approached at arbitrarily large $M_1$ with A fixed and increasing gain. The condition $W=C^2$ would give zero $M_2$. A repeated or reversed setting adds nothing. Swapping the two settings reduces a smaller nonzero magnitude to the stated order. With only A and C the F02 family shows minimality for generic records among additional scalar kinetic-gap samples. No claim concerns arbitrary encodings or a direct measurement of the target.

## F04 · An observable diagnostic and a model check

Define $D=r^2A-B>0$. Substituting F03 into F02 yields the inertia-free expression
$$
\boxed{\lambda=\frac{(A-C)\,[CD+B(B-A)]}{2QCD}.}
$$
This compares energy differences at the same **setting**, hence the same momentum by assumption. A distinct route to the full-transfer test uses $K_2(x)^2+2(M_1+Q)K_2(x)=W$. Subtract the first quadratic, multiply by D and substitute $2M_1 D=B^2-r^2 A^2$. The remaining zero condition is exactly the numerator above minus $2QCD$, up to sign. It tests an increment rule. Even $\lambda=1$ leaves the common additive rest-energy defect in A01 free.

A fourth reading $F=K_2(rx)$ must satisfy $r C<F<r^2C$ and
$$
AB(B-A)(r^2C-F)=CF(F-C)(r^2A-B).
$$
With both state-specific image tests this condition is sufficient for a common positive gain. An inconsistency rejects at least one of the model, gain, stability or measurement assumptions without identifying the culprit. For state-dependent gains the first state's pair still fixes its own scale while $M_2$ remains arbitrary positive with only C. The fourth gap then identifies $M_2$ separately. For unconstrained gain drift at every reading, any positive masses can be paired with independent gains via F01.

## F05 · Scale changes and a singular design

A common positive energy rescaling sends $A,B,C,Q$ to $t(A,B,C,Q)$ and W to $t^2 W$, leaving $\lambda$ invariant. Independent gain on Q instead rescales the inferred $\lambda$ inversely. An independent energy origin for each state cancels from each K but cannot supply Q. This narrow calibration statement echoes the common-versus-relative distinction in mass-confusion C-0001. It assumes no conformal or gravitational dynamics.

In dimensionless variables $y=B/A$ and $w=W/A^2=y(y-1)/(r^2-y)$,
$$
\frac{d\log w}{dy}=\frac1y+\frac1{y-1}+\frac1{r^2-y}.
$$
Thus the inverse scale is ill-conditioned near the upper boundary. The admissible y window has width $r(r-1)$ and collapses as the two settings coincide. This is separate from the exact nonidentifiability at one setting. At $A=C$ the response vanishes independently of w, so a divergent scale sensitivity alone is not a universal bound on response error.
