# R219/F04 · A common scalar-wave metric for multiple species

[Frozen plan](PLAN.md) · STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, S2, E2 and T2. [R177/F03](../R177/force.md) concerns point-particle actions. Here adopt the additional scalar-wave equation with the specified curvature convention, fixed shared real dimensionless coupling xi, positive reference masses M_i and smooth positive conformal factor Omega. The dimensionless common field weight is Omega^-1. Define K=c²/hbar² in inverse mass-squared length-squared units, and W=Box_g(Omega)/Omega in m^-2.

## Independent sign check of the conformal operator

With gtilde=Omega² g in four dimensions,

    Box_gtilde(Omega^-1 psi)=Omega^-3[Box_g psi-W psi]
    R_gtilde=Omega^-2[R_g-6W].

For the first identity use sqrt(|det gtilde|) = Omega^4 sqrt(|det g|) and inverse metric Omega^-2 g^-1. The derivative of Omega^-1 psi multiplied by Omega² is Omega grad psi - psi grad Omega. Taking the divergence cancels the crossed gradient terms. For the curvature identity consider the connection difference C^rho_(mu nu)=delta^rho_mu p_nu+delta^rho_nu p_mu-g_mu nu p^rho with p=d ln Omega. Contracting the Ricci connection difference in the convention of the plan gives Omega² R_gtilde=R_g-6 Box_g ln Omega-6 p·p, hence the displayed W. The direct symbolic control independently contracts Christoffel symbols of the four-dimensional conformally flat metric for affine, quadratic and exponential positive factors.

It follows that, for L_(xi,m)=Box_g-xi R_g-K m²,

    Omega³ Ltilde_(xi,M_i)(Omega^-1 psi_i)
      = [Box_g-xi R_g-K M_i² Omega²+(6xi-1)W] psi_i.

The sign of W in the last expression comes from the sum -W+6xi W.

## Exact multi-species criterion

Comparison as differential operators on all smooth test fields, with the multiplication and coordinate map stipulated above, is equivalent to

    m_i²=M_i² Omega²+B,
    B=(1-6xi)W/K,
    m_i²>0,
    Omega>0.

The M_i are the constant masses of the comparison operator. They are not the source masses where Omega=1 unless B vanishes there. If M_i were required to equal m_i at a point with Omega=1, then W=0 would be needed at that point for xi different from 1/6.

B has units kg² and is one common additive shift of mass squared. Every equation and the same W must hold pointwise on the intended domain. This is stronger than matching one mode. At xi=1/6 or W=0, B vanishes and every positive mass must be m_i=M_i Omega. If Omega is constant then W=0. A nonconstant Omega can also have W=0, for example an affine spacelike Omega on a positive subdomain of Minkowski space. In those branches a common metric requires the same mass/reference ratio for all species. For unequal masses and general xi, common curvature corrections can change mass ratios.

With at least one pair of unequal reference masses, subtraction fixes the conformal factor algebraically:

    Omega²=(m_i²-m_j²)/(M_i²-M_j²)>0.

Every other pairwise difference must agree, including equality of the masses for equal references. On an open neighborhood where this ratio is positive, take the unique positive square root and compute W from it using the prescribed original metric. The common residual must equal (1-6xi)W/K, tested on any one row. Together these conditions are sufficient, because all remaining mass-squared equations then follow by subtraction. A violation of the residual equation even with compatible pairwise differences rejects the common operator mapping. If all reference masses coincide, every source mass must be equal, and the remaining single scalar differential equation for a smooth positive Omega must hold. Existence of a positive solution for arbitrary boundary or initial data is not asserted.

Write s=B/Omega², with units kg². Then

    m_i/m_j=sqrt[(M_i²+s)/(M_j²+s)].

For distinct references this ratio varies precisely when s varies, because the ratio's derivative with respect to s is nonzero on the positive branch. A constant s gives constant positive mass ratios but generally changes the relation to the fixed reference masses. Point-particle action equality in the **same** metric Omega²g with the **same** reference masses requires m_i=M_i Omega and therefore B=0. Allowing different constant reference masses can absorb a constant s by choosing them to be sqrt(M_i²+s). For a nonconstant s with distinct reference masses, no common conformal metric can absorb the point-mass actions with any constant references (R177/F02). Exact wave-operator equivalence and exact point-action equivalence therefore differ in the nonzero curvature residual case.

## Positive nonuniversal witness for each xi unequal to 1/6

Take a flat background in coordinates measured in metres and let x be one Cartesian spatial coordinate. Choose a positive mass unit M in kg, L=hbar/(M c)>0 in m so K M²=L^-2, and

    Omega=exp(x/L),
    W=L^-2,
    D=1-6xi,
    Lambda=M sqrt(Omega²+D),
    v=M sqrt(4 Omega²+D).

Choose the two pure response rows (1,0) and (0,1), and reference masses M and 2M, respectively. Restrict to the open domain Omega²>max(0,-D). Both mass scales and reference masses are positive. Then B=D M² and the criterion holds identically for both species, including negative D. Their ratio satisfies

    d ln(v/Lambda)/dx = 3D Omega² / [L(Omega²+D)(4 Omega²+D)].

Here m_1 at x=0 is M sqrt(2-6xi), not the reference M. For xi>=1/3 the point x=0 is outside the domain.

In this witness L=hbar/(Mc) is the reduced Compton length of the first species. Omega and the mass shift vary on that length, so the leading ray limit of F02 is not available. The operator statement is exact, but it implies no leading-order difference between rays: at fixed M_i and Omega, B is of order hbar². The witness also works for any length L>0 with D replaced by D'=D [hbar/(McL)]², on Omega²>max(0,-D'). The log-ratio gradient is then 3D' Omega²/[L(Omega²+D')(4Omega²+D')].

It is nonzero for every xi except 1/6 on this domain. At xi=0, x=0, the log-ratio gradient is 3/(10L). At xi=1/3 and x=L ln 2, the log-ratio gradient is -4/(15L). At D=0 it vanishes and the wave mapping agrees with the point-action scaling. This is an existence witness with prescribed positive mass fields and geometry, not a sourced solution or a physical calibration of STO's two scales.

## Additional restriction from a third calibrated row

The two-scale assumption strengthens the multiple-species criterion. On a connected region with nonconstant s, choose two species with distinct fixed references; write A=M_1² and C=M_2². Their variable positive mass ratio ensures their two response rows in the (Lambda,v) basis are independent. If a third fixed row is not proportional to either, it is a linear combination with two nonzero constant coefficients alpha,beta, so

    m_3=alpha m_1+beta m_2
    m_3/Omega=alpha sqrt(A+s)+beta sqrt(C+s)
    2 alpha beta sqrt[(A+s)(C+s)]
      = M_3²-alpha² A-beta² C+(1-alpha²-beta²)s.

The coefficients of the row in this basis may be signed. The original stipulated row is still nonnegative and m_3>0. Because alpha beta is nonzero, sqrt[(A+s)(C+s)] must be an affine function u+w s. Squaring yields a polynomial identity on an interval of s values because s is continuous and nonconstant on a connected region. The coefficients give w²=1, 2uw=A+C and u²=AC. Hence (A+C)²=4AC, or (A-C)²=0, contradicting distinct references. This rules out that third row.

If the third row is proportional to the first, m_3=k m_1 with k>0. Then comparison gives (k²-1)s=M_3²-k² A. Nonconstant s forces k=1 and M_3=M_1, so it is an identical row and reference. The second row case is the same. Therefore with nonconstant ratios exact common scalar-wave equivalence with a single xi and fixed references permits at most two distinct calibrated response rows; additional species must be identical copies. Three pairwise nonproportional rows force constant mass ratios if the common operator mapping exists. For distinct references, constant ratios mean constant s. If all references are equal, the ratios are 1 for any s, constant or not. For distinct references this does not independently force s=0: a constant s merely has to obey the residual equation and compatible rows, which still restrict the allowed reference calibration. This conclusion requires the stipulated two-scale linear masses; a general collection of positive mass functions need only satisfy the initial common-shift criterion.

## Reproduction

Run .venv/bin/python experiments/R219/common.py. The control computes scalar curvature directly from Christoffel symbols in flat conformal coordinates, verifies the operator action on test fields, checks the positive and negative residual witnesses and the polynomial obstruction for a third row. It is an exact algebraic check of the stated conditional wave model.
