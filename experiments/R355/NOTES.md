# R355 · Which events contribute to a clock average?

[Plan](PLAN.md) · [Exact controls](check.py) · E-310 · conditional E1. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 via [R308, F01](../R308/NOTES.md). Use flat spacetime (−+++), massive identical ideal clocks of mass m>0, stationary homogeneous gas, and no particle creation. Stars denote the gas number rest frame. The lab sees its motion along +x at βc, |β|<1, Γ=(1−β²)^(-1/2). No temperature law is needed.

## F01 · Particle four-momentum

Write g=(1−u²/c²)^(-1/2), q=u_x/c for rest-frame particle velocity u. Boost (ε*/c,p*)=(gmc,gm u) to

    ε = Γ g mc² (1+βq),   p_x = Γ g mc(q+β),   p_perp = gm u_perp.

Subtracting squares gives ε²−c²p²=m²c⁴. Dividing c²p by ε gives v_x/c=(q+β)/(1+βq), v_perp=u_perp/[Γ(1+βq)]. Forward, backward and transverse particles at the same g thus have energy factors Γg(1+β|u|/c), Γg(1−β|u|/c), Γg. A backward particle reverses at β=|u|/c. In every direction 1−v²/c²=(1−u²/c²)/[Γ²(1+βq)²]>0. At an interaction use incoming four-momenta, including both partners. For equal g with opening angle χ, expanding the squared sum gives

    E_pair,CM² = 2m²c⁴ [1+g²−(g²−1)cos χ].

Parallel, transverse and opposed pairs yield 4, 2(1+g²), 4g² in units m²c⁴. The boost cancels by the mass-shell identity applied to the sum. A threshold needs the rest energies of the products, and a collision rate also needs a cross section.

## F02 · Clock increment

Along each free segment dt=Γ(dt*+β dx*/c)=Γ(1+βq)dt*. Hence r=dτ/dt=1/[Γg(1+βq)]=mc²/ε. This dimensionless reading follows a particle. An accelerated wall clock or a temperature-sensitive transition needs its own trajectory or calibration.

## F03 · Simultaneous census

Let dΠ*=f* d³p*/n* be the normalized rest census. The scalar kinetic density on the mass shell gives f(p)=f*(p*). The longitudinal derivative at fixed transverse momentum is ∂p_x/∂p_x*=Γ(1+βq) since ∂ε*/∂p_x*=u_x. Therefore n_lab=Γ n* by ⟨q⟩*=0, and

    dΠ_lab=(1+βq)dΠ*.

This is the lab constant-time population in a uniform volume. For isotropic rest density h(g)dg, the conditional cosine μ along the boost has density (1+βsμ)/2 on [−1,1], s=√(1−g⁻²). At fixed g the lab energy y=ε/(mc²) thus has density y/[2|β|s(Γg)²] on Γg(1±|β|s), a point mass at Γg if βs=0. Integrate against h for the mixture. The momentum law follows from the same angular measure with uniform azimuth and F01, or from |p|=mc√(y²−1) and dy/d|p|=|p|/(m²c² y).

## F04 · Factorization

Multiplying F02 by F03 cancels the angular factor exactly. Thus R=⟨r⟩_lab=⟨1/g⟩*/Γ. At β=0 only internal motion remains. At g=1 only bulk dilation remains. For massive states R>0 and R≤1/Γ. A list of labels chosen once in the rest frame and followed for a short lab interval need not have F03 weights.

## F05 · Independent trace and flux controls

The kinetic trace from contracting each momentum with itself gives −T^μ_μ=∫(ε−p·v)f d³p=mc² n_lab R (J/m³). Its scalar character independently recovers F04. The [closed-box correction](../R308/NOTES.md) adds wall energy and integrated support stresses. A crossing counter instead weights by |v_x|. For equal opposite streams q=±3/5 and β=1/3, the census weights are 3/5,2/5 while the crossing weights are 7/9,2/9 since speeds are 7c/9,c/3. Replacing one measure with the other fails. Next test [R356](../R356/NOTES.md) asks what the census alone identifies.
