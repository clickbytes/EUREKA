# R157 · Reciprocal energy responses

## 1. Characterization and stability

Use the SEED homogeneous Hamiltonian H=Uf(z), z=pc/U, U>0, f(0)=1, f'(0)=0, f positive, f''>0 on the regular branch. Set β=v/c=f' and g=H_U at fixed p=f−zf'. Fixing v fixes z on this branch, hence H_U at fixed v=f. Their product P=fg has the direct identity

    P = f²−(z/2)(f²)'.

Postulating P=1 on a connected interval yields f²=1+Cz². Strict curvature and positive root imply C>0 and f''(0)=C if the interval reaches rest. If the branch extends to unbounded z, limiting speed c gives C=1. Thus m_i=U/(Cc²). On an interval of constant velocity the derivative at fixed velocity can depend on the chosen p(U), so this characterization needs invertibility. On a linear segment f=A+Bz with B≠0, holding v fixed alone permits arbitrary p(U); along constant z the selected derivative equals f. The normalized tangent continuation is not automatically a reciprocal model.

A stronger diagnostic follows by integrating the inhomogeneous equation. For 0<a<z on the regular branch,

    [f²(z)−1]/z² = [f²(a)−1]/a² − 2∫_a^z (P(s)−1)/s³ ds.

If |P−1|≤ε on [a,z], the difference of the two scaled quantities is bounded by ε(a⁻²−z⁻²). This bound is sharp for constant signed defect and compatible positive local branches. A measurement only at nonzero momenta cannot recover rest curvature without a bound extending to zero. A uniform ε bound alone does not make the integral converge as a→0. For an even smooth f=1+Cz²/2+Dz⁴+O(z⁶), P−1=−(2D+C²/4)z⁴+O(z⁶). The reciprocity defect probes the quartic coefficient independently of the Newtonian term.

For f=1+log cosh z, v/c=tanh z and P=f(f−z tanh z). It is strictly convex, has C=1 and limiting speed c, yet its quartic coefficient −1/12 differs from −1/8 for the root. Thus P−1=−z⁴/12+O(z⁶). A speed limit and Newtonian inertia do not supply reciprocity.

## 2. A route through momentum transport

If an independently justified closed-system center-of-energy law identifies v with c²p/H, then the Hamiltonian derivative gives f f'=z and the rest normalization implies f²=1+z². More generally, defining the dimensionless transport discrepancy J=fβ−z gives the exact derivative (f²−1−z²)'=2J. Hence the energy-shell discrepancy is 2∫₀ᶻ J(s)ds. This is a separate observable route with known normalization. In a Lorentz-covariant closed system with symmetric conserved stress-energy, the center of energy obeys that law. For an open or selected subsystem the derivation requires flux and source terms. The transport relation itself already carries the physical restriction.

Additivity and energy conservation alone specify a ledger and do not specify its momentum-dependent energy law. A standard Lorentz four-vector representation and the identification of its invariant rest norm with U recover the root directly. This is the ordinary covariant arm, not an independent derivation of the representation. For the logarithmic control the norm β²+g² and product fg are two different diagnostics.

## 3. Heating and internal process

Commuting the two derivatives gives H_pU=H_Up=−cz f''/U. Homogeneity strengthens this to U v_U=−p v_p. A force-free heating path that actually holds p fixed changes velocity by v_U dU. The time-matters first-order rate R=b+(1−b)D yields R_p=(1−b)v_U if D=g and b is constant across the tested momenta. It therefore supplies a conditional estimate b=1−R_p/v_U wherever v_U is nonzero. This estimate needs common calibration of p, U and normalized rate, and the same process coupling. Equality of R and g off rest selects b=0 under D=g. It is not a conclusion about arbitrary biological processes.

## 4. Maxwell and closed composites

For a symmetric conserved total stress-energy tensor T in a fixed inertial frame, define E=∫u dV, P=∫g_em dV plus all material momentum, X=∫x u dV/E. For a finite isolated system with zero boundary energy flux and no sources, differentiation gives E dX/dt=∫S dV=c²P. On a fixed finite volume the more general exact result is

    E Xdot = c² P − ∮(x−X) S·n dA + ∫(x−X) s dV

where S and P are total quantities, s is energy source density. Center-of-energy transport cannot be applied automatically to a cup or a field inside a supported box. The material and wall terms belong to the same conservation equations. The Hamiltonian group velocity must also coincide with the center velocity. With that independent identification, arm 2 gives the invariant shell and reciprocal heating law. R154 supplies weighted directional stress information, but does not establish that identification.

## 5. Microscopic process share

The pinned time-matters D1-044 family has a generator coupled through X with weight a and a direction-independent generator with weight b. On a G eigenvalue x its eigenphase is bx ± ω(k,θ+ax), so the positive-branch derivative at x=0 is b+aD. D1-061 rest return fixes |a+b|=1 and leaves a continuum. The normalized positive line a+b=1 produces D1-068. D1-059 restricts the generator to the binding coupling, selecting b=0 by premise. The D1-042 boost covariance condition also selects the ordinary coupling in that family. Without independent microscopic coupling or calibrated rate data no universal number b follows.

## 6. Follow-up without homogeneity

Remove the assumption H=Uf(pc/U). For a smooth strictly convex H on a common velocity interval define L(v,U)=pv−H with H_p=v. Then p=L_v, H_U at fixed p is g=−L_U, and the fixed-v energy derivative is g+v p_U=g−v g_v. Thus the product equals one exactly if

    g²−(v/2)∂_v(g²)=1.

On the connected positive branch this gives g²=1+A(U)v², with A having dimensions inverse velocity squared. Integrating in U gives the local complete family

    L(v,U)=L0(v)−∫_(U0)^U sqrt(1+A(u)v²) du.

Require L_vv>0, L(0,U)=−U, L_v(0,U)=0 and positive square root. Negative velocities may need their own branch if smoothness across rest is not assumed. Thus reciprocity alone leaves functions of internal state and velocity, unlike the homogeneous result.

A concrete counterexample uses A(U)=−1/c² and
    L=−U sqrt(1−v²/c²)+J v²/(2c²), J>0 an independent energy scale.
Then with γ=(1−v²/c²)^−1/2,
    p=γ U v/c²+J v/c²,
    H=γ U+J v²/(2c²),
    (∂H/∂U)_p=1/γ, (∂H/∂U)_v=γ,
    m_i=(U+J)/c².

It is positive, smoothly invertible for |v|<c, rest-normalized and has the usual asymptotic speed and ordinary internal response. Yet H v−c²p=J v(v²/(2c²)−1), nonzero away from rest. The standard closed-system center law excludes J. Independent acceleration work and momentum data or a center-of-energy transport check therefore distinguish the models. This is a mathematical countermodel to a proposed inference, with no established Lorentz-covariant apparatus for J. It leaves even the absolute mass relation undecided by heating reciprocity alone.

## 7. A second coupling obstruction

For the continuous Dirac control of time-matters set H=bx+sqrt((pc)²+[U0+(1−b)x]²), x an internal energy parameter in J, 0≤b≤1. At fixed p its response is R=b+(1−b)/γ; at fixed v it is T=b+(1−b)γ. Their product is

    RT=1+b(1−b)(γ+γ⁻¹−2).

Hence at nonzero v reciprocity selects either pure binding b=0 or pure uncoupled shift b=1. The latter has zero inertia change under x. Measuring the incremental inertia separately resolves these endpoints: c² dm_i/dx=1−b. This is a more specific operational proposal than an inference from clock ratios alone. At rest both responses are one for every b. Finite changes at fixed v retain the same affine response, whereas fixed-p finite energy increments use the exact square-root difference.

The two models in §6 and §7 expose different missing premises. The former retains the standard heating pair but changes absolute inertia. The latter varies the share of an internal increment that enters the moving dispersion. The symbols J and b have distinct dimensions and meanings.

## 8. Minimal reference curve

Let D(v,U)=Hv−c²p, now without scale homogeneity. At fixed velocity let K=p_U. In the reciprocal family K=−g_v=−A(U)v/g. The fixed-v heating slope is 1/g. Consequently a simultaneous momentum-transfer and energy-transfer measurement at any nonzero v yields

    A(U)=−K g/v.

If A(U) is independently known across the internal-state interval, then all momentum increments across U are determined. One absolute reference curve p(v,U0) determines the momentum at every state by integrating K. The energy follows from the rest anchor and Hamilton's velocity relation,

    H(v,U)=U+v p(v,U)−∫₀ᵛ p(w,U) dw.

An arbitrary admissible addition k(v) to p independent of U remains hidden without that curve. It shifts H by v k(v)−∫₀ᵛk(w)dw. Take k(0)=0 to respect the rest momentum. Thus one fixed-v transfer experiment, even with exact momentum differences at every U, cannot remove the J countermodel.

A sharper diagnostic uses the derivative of the center discrepancy:
    D_U|v = v g+(c²−v²) g_v = v(1+c² A(U))/g.
If an independent transport test gives D=0 for one full reference curve and calibrated heating/momentum responses yield A=−1/c² throughout, integration gives D=0 for all states. Conversely D identically zero forces A=−1/c² and then H_p=c²p/H, yielding H²=U²+c²p² from the rest anchor. This identifies the specific missing observation and explains why an incremental measurement alone cannot fix an absolute inertia offset.
