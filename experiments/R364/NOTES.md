# R364 · Can a measured discrepancy distinguish STO?

2026-12-25 · [Protocol](PLAN.md) · [Initial balance](../R354/RUN-001.md). SI, metric −+++. All rates are dimensionless. Temperature is T₀, trace is 𝒯. The distinction matters especially in the radiation limit.

## F01 · Premise audit

Read [the STO postulate table](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-postulates) at 27f8d868ed16cc121bd908dd641cb5859611d6a4. Retain the source's restrictions. These are conditional comparisons. A failure below tests the entire named model and its measurement assumptions.

| Postulate | Quantity and application | Independent content and possible failure |
|---|---|---|
| O1 | Causal cones and scale breaking. In 4D free classical Maxwell theory 𝒯=0. Massive gas has −𝒯=ε−3P. | Shared stress identities. A measured free-field trace requires checking interactions, anomaly, media and walls. The selection rule alone sets no numerical residual. |
| O2 | Duration via accumulated scale breaking. With d⁴x=c dt d³x, point matter gives ∫(−𝒯)d⁴x/c=Σ mc²τ, in J s. | Classical identity plus a reading of duration (E2). Compare independently inferred kinetic stress and clocks over the same world tube. A discrepancy challenges that description. Extension to arbitrary quantum states is open. |
| O3 | Mass contributions and quantum running break scale symmetry. A trace anomaly can survive small bare masses. | The one-scale argument supplies no hot-plasma equation of state. A quantitative test needs a specified renormalized model for ε−3P and a controlled plasma. |
| O4 | λ_H and its running vanish at the Planck scale in the proposed boundary condition. | Thermal motion of a particle does not set that boundary. Inconsistent extrapolated couplings would challenge it given a particle spectrum, scale convention, thresholds and uncertainties. |
| O5 | Λ=κ⟨𝒯⟩/4 uses a spacetime average with global sequestering. | A local box gives no such average. A test requires a defined history and fixed flux prescription. The local variant admits an extra constant. See [R353](../R353/NOTES.md). |
| O6 | For m_i=a_iΛ_QCD+b_i v_H, d ln(m_A/m_B)=(f_A−f_B)d ln(v_H/Λ_QCD), f_i=b_i v_H/m_i. | Conditional two-origin relation. Multiple calibrated mass ratios must share the same scale change. Incompatible normalized drifts would refute that restricted model. No specified temperature dependence of either scale. Equal fractions give no sensitivity. |

In particular the O6 two-scale model would impose a common drift on three species with known fractions. For d_AB=d ln(m_A/m_B), the cross product (f_A−f_C)d_AB−(f_A−f_B)d_AC must vanish. This follows by eliminating the one input and is already implicit in S2. Converting a transition into a mass ratio requires its own sensitivities. Assigning d ln(v_H/Λ_QCD) from the heat pulse would add a premise.

## F02 · Where the two calculations meet

Let J be the number current of stable identical massive particles in an inertial homogeneous cell. Let n be its proper density. In its rest frame let r=⟨1/γ⟩. The kinetic trace gives −𝒯=nmc²r, and a laboratory census gives n_L=Γn. Hence the trace per laboratory particle in mc² units is r/Γ. The clock calculation gives the same answer [R355](../R355/NOTES.md). Both use the same worldlines and Lorentz measure. The measured pressure must refer to the gas alone. At equilibrium the Jüttner relation r=K₁(z)/K₂(z) with z=mc²/(k_BT₀) enters from [R318](../R318/NOTES.md), independently of O2. A change of thermometer calibration is degenerate with a change of state.

## F03 · Two distinct residuals

1. D_trace = Γ R − (ε−3P)/(nmc²). R is the mean laboratory clock increment per unit laboratory time. Independently determine the boost from the particle current and the rest energy density and pressure from calorimetry and stress, excluding support. Computing both sides from the same reconstructed tracks makes this an identity check. A nonthermal isotropic gas still has D_trace=0.
2. D_eq = Γ R − r(z). Determine T₀ independently by a calibrated bath. A residual may reject Jüttner sampling even if the trace test passes. Both residuals vanish in the shared equilibrium model. The fixed-scale STO reading adds zero differential signal. Outside that model it gives no specified alternative value.

For x=(R,β,T₀), with fixed m, the gradient of D_eq is (Γ, RβΓ³, zr′(z)/T₀), where r′=r(r+3/z)−1. Use σ²=gᵀCov(x)g including correlations. More stably, use rapidity η with β=tanh η and derivative R sinh η. For a prespecified shift δ the illustrative three-standard-deviation design needs σ<|δ|/3 with biases controlled separately. There is no finite resolving threshold between identical predictions. Repeated significant departures after independent calibration would reject the shared assumptions. No differential E4 falsifier is available here.

## F04 · Experimental anchors and prior work

- [Botermann et al. 2014](https://pubmed.ncbi.nlm.nih.gov/25279611/) report a stored lithium ion test at β=0.338 with γ√(1−β²)=1 within ±2.3×10⁻⁹. This checks the cold bulk factor. The quoted uncertainty cannot be transferred to a hot ensemble.
- [Cubero et al.](https://arxiv.org/abs/0705.3328) study moving statistical thermometry in a confined 1D example. [Cubero and Dunkel](https://arxiv.org/abs/0902.4785) discuss dependence on the time parameter. [Baryon number generation, appendix C](https://content.wolfram.com/sw-publications/2020/07/baryon-number-generation-early-universe.pdf#page=47) treats thermal decay time dilation. [Zenitani](https://arxiv.org/abs/1504.03910) addresses boosted Maxwell sampling. These antecedents rule out treating mean thermal slowing as a discovery. Scope of search: abstracts and targeted passages, no priority claim.
- [NIST on strontium](https://www.nist.gov/news-events/news/2015/04/getting-better-all-time-jila-strontium-atomic-clock-sets-new-records) describes a blackbody electric-field shift. Include external field, collisional and environmental shifts in a clock budget separately from motion.
- [ALICE direct photons](https://arxiv.org/abs/1210.5958) probe expanding heavy-ion matter. The 2012 report gives a spectral slope of 304 ± 51 MeV (systematic and statistical, 0–40% central). Flow and emission history enter the spectrum. [MOJAVE XXII](https://arxiv.org/abs/2502.14516) measures jet brightness temperatures. Opacity, beaming and nonthermal emission prevent a direct substitution for T₀. Neither observation combines an independent particle clock census with complete box stresses.

## F05 · Smallest experimental comparison

Prepare two velocity classes of a long-lived clock species with equal populations in the number frame, opposite directions in the number frame and controlled speed u there. Reconstruct the census on a single lab time slice using weights (1±βu/c)/2. The original equal-lab-weight proposal fails by a factor 1/(1−β²u²/c²), as found on review. Prefer counting all particles in a gated volume to counting crossings. With proper decay rate λ₀, initial loss per survivor in a narrow gate approaches λ₀R. Track the initial cohort, correcting for departures and excluding new entrants. Use multiple widths extrapolated to zero, subtract nondecay loss, and measure acceptance versus speed. Finite survival reweights the mixture, so a single fitted lifetime gives a different statistic. The two-class control tests sampling without a thermal premise. A thermal extension needs independent equilibrium and pressure diagnostics. Background, acceleration regions, velocity spread, loss, synchronization and polar acceptance can all mimic residuals.

**Decision.** Under the shared conditions the trace and clock balance are E1. The duration interpretation is E2 in the project's descriptive sense, with prior STO provenance. Interpreting a single mean as proof of equilibrium is E0. No result here establishes E3, E4 or E5. An added response law or independent stress measurement would change what is testable.
