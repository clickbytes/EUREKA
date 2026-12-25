# R363 · Does a hot body become trapped by changing frames?

E-318 · Conditional · E1 for the GR relations, E0 for a threshold based on boosted energy alone. [Plan](PLAN.md) · [check](check.py). EUREKA 3350df9 and STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Use signature (−+++), SI, Einstein gravity with zero cosmological constant. Assume spherical symmetry. F02–F03 specialize to a regular static perfect fluid. A physical box can violate those assumptions at its walls. No driving or instantaneous equilibrium is assumed during a heating pulse.

## F01 · Local stress

In an orthonormal fluid tetrad the contravariant stress tensor is diag(ε,P,P,P) with ε in J/m³ including rest energy. A radially boosted observer measures ε′ = Γ²(ε+β²P), radial stress Γ²(P+β²ε), and unchanged transverse stresses. Contracting gives −ε+3P in either frame. The trace of Einstein's equation yields the curvature scalar ℛ = 8πG(ε−3P)/c⁴. For an isotropic photon gas this is zero while the local Ricci component R₀₀ = 4πG(ε+3P)/c⁴ stays positive. Thus even a measured trace leaves gravitational information missing. Both curvature quantities have units m⁻².

## F02 · Mass of round spheres

Use area 4πr² to define r. For lapse exp(Φ) and radial metric coefficient (1−C)⁻¹ set C = 2Gm(r)/(rc²). The time component of the Einstein equations gives (rC)′ = 8πGr²ε/c⁴. With m(0) = 0,

$$
m(r)=\frac{4\pi }{c^2}\int_0^r \varepsilon (s)s^2\,ds.
$$

Here m is in kg. Integrating local energy over proper volume would instead insert (1−C)⁻¹ᐟ² and would count a different quantity. For smooth vacuum matching at R take P(R) = 0 and exterior mass M = m(R). A radiation cavity with positive surface pressure needs a confining layer. Include its stress and energy and match the geometry, or explicitly leave the exterior mass undetermined. Adding 3P to the integrand would double count a pressure effect imported from another equation.

## F03 · Hydrostatic gradient

Stress conservation gives P′ = −(ε+P)Φ′. The radial Einstein equation gives Φ′ = G(m+4πr³P/c²)/[r²c²(1−C)]. Eliminate Φ′ to obtain

$$
\frac{dP}{dr}=-\frac{G(\varepsilon +P)(m+4\pi r^3P/c^2)}{c^2 r^2(1-C)}.
$$

This is pressure per length. It is negative for positive interior density and pressure away from the center with C < 1. Near a regular center m ∼ 4πε(0)r³/(3c²) and P′ tends to zero linearly. For P ≪ ε, 4πr³P ≪ mc² and C ≪ 1, recover −Gmρ/r² with ρ = ε/c². If locally P = ε/3 and ε = aT⁴, substitution gives T′/T = −Φ′, hence T exp(Φ) constant in equilibrium. This redshifted temperature needs the equation of state. An anisotropic smooth layer adds 2(P_t−P_r)/r to the pressure equation with radial pressure P_r and tangential pressure P_t. The isotropic derivation is reviewed by [Chávez Nambo and Sarbach](https://arxiv.org/pdf/2010.02859).

## F04 · Compactness and a controlled obstruction

For a uniform ε > 0 sphere, write x = r/R and b = C(R). Then C = bx². Setting w = P/ε in F03 gives

$$
\frac{dw}{dx}=-\frac{b x (1+w)(1+3w)}{2(1-bx^2)},\qquad
w(x)=\frac{\sqrt{1-bx^2}-\sqrt{1-b}}{3\sqrt{1-b}-\sqrt{1-bx^2}}.
$$

Substitution and w(1) = 0 verify this interior solution. Its central value starts at b/4 and diverges as b approaches 8/9 from below. This ideal incompressible example is a check on static support. It is acausal as a compressible material model. The pressure singularity supplies neither a dynamical collapse threshold nor a material law for a hot cavity.

For scale, [Miller et al. (2021)](https://arxiv.org/abs/2105.06979) quote 2.08 ± 0.07 solar masses and infer an equatorial circumferential radius of 13.7 km with a 68% interval of 12.2–16.3 km for PSR J0740+6620. This rotating star illustrates the two inputs to a compactness estimate. Its radius inference depends on the X-ray pulse model. No uniform-density fit or inference of heating from these data is made here.

## F05 · A change of observer

For an isolated body at spatial infinity the rest-frame mass M of the timelike ADM four-momentum satisfies E²−c²p² = M²c⁴. A proxy 2GE/(Rc⁴) using the same areal R scales as Γ. For b = 1/2, Γ = 3 it gives 3/2 for the regular sphere of F04. Its invariant surface compactness stays 1/2. Under genuine heating between static endpoints the surface ratio changes by dC/C = dM/M − dR/R. Escape of energy, support and expansion can all matter.

For a dynamical sphere define the Misner–Sharp mass by g^{ab}∂ₐr∂ᵦr = 1−2Gm/(rc²). For future radial null normals normalized by l·n = −1 the product of expansions is −2(1−C)/r², since each expansion is twice the radial derivative along its normal divided by r. Both negative indicate future trapping. At C = 1 at least one vanishes. At C > 1 check their signs to distinguish future and past trapping. A global event horizon needs spacetime history. [Hayward, Gravitational Energy in Spherical Symmetry](https://arxiv.org/abs/gr-qc/9408002).

**Obstruction.** With g fixed, a boost changes neither the scalar g^{ab}∂ₐr∂ᵦr nor the signs of the future expansions. STO trace counting supplies no equation for m(r) from a clock mean. Actual collapse after heating requires matter and support laws, initial geometry, heat flux and evolution. The same zero radiation trace allows different positive m′ = 4πr²ε/c².
