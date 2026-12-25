# R419 · A reversible register that counts for a bounded run

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-374. Base 9ae066d. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. Development proposal from the coordinator included a linear action–momentum coupling. [R364](../R364/NOTES.md), [R401](../R401/NOTES.md) and [R405](../R405/NOTES.md) provide the comparison class. This is one conditional, finite-duration mathematical register with a declared observer. It supplies no oscillator spectrum of actual matter.

**Answer.** A marked angular coordinate can accumulate distinguishable oscillator cycles over a bounded run under an autonomous Hamiltonian. This requires a prepared nonzero action, a calibrated readout, rate-error control and a known range avoiding wrap. Equally admissible starting actions or later readings can erase uniqueness. The canonical evolution is invertible. It provides no mechanism for retaining an irreversible sequence of earlier events.

## F01 · Add an internal pair without hiding a time parameter

Use four spacetime dimensions, signature −+++, x⁰=ct with coordinates in metres, a smooth dimensionless scalar φ and H=√[−g⁻¹(dφ,dφ)]>0 in m⁻¹. Use the fixed-metric field action C∫H⁴dV_g in ℏ units, C>0. Let dσ=H ds, ds=√[−g(dx,dx)] along a future massive line. All line variables and parameters are dimensionless. Observe a compact segment on which H stays positive. The marks at entry and exit, their order, and ordered channel labels are part of the apparatus. Counter readings use a chosen angular origin and positive orientation. Clock reparametrization transports these marks. A physically different start angle or gain changes the preparation. Ignore spin, self-gravity, contact forces, thermal excitation and unknown delays in this local control. The oscillator is a stipulated test object.

With phase momentum Π, the second-order line law of the plan has first-order form

    ∫ [Π dQ−(f+E₀)dσ],       E₀=(Π²+ω²Q²)/2,      f,ω>0.

Varying Π gives Π=Q′, with prime per unit σ. Let Q=√(2I/ω) sin θ and Π=√(2Iω) cos θ for I>0. Then E₀=ωI and Π dQ=I dθ+d(I sin θ cos θ). Discard the endpoint differential only with consistent endpoint conventions, for example the original boundary term retained and Q fixed at the endpoint in that representation. At I=0 both Cartesian amplitudes vanish and θ has no physical reading. Counting the nominal cycles of an unexcited oscillator would fail.

Add a register angle Y in ℝ/(2πℤ) and conjugate P∈ℝ. Write one action with canonical term I dθ+P dY and rate weight f+E where

    a(P)=1+gP+(gP)²/2=[1+(1+gP)²]/2,
    E=ω I a(P)+P²/2,       g>0.

This is an extra device law. In Cartesian variables it multiplies E₀ by a(P), so the canonical Π need not equal Q′ when P≠0. At P=0 the simple oscillator law is recovered on the actual orbit. The preliminary H_trial=ω I + g P I + P²/2 has minimum ω I−g²I²/2 at P=−gI. It is unbounded below as I increases. The added positive quadratic response in a(P) removes that obstruction. Our test chamber is the cylinder in Y,P with bounded conserved energy, rather than a hard reflecting register edge. A physical implementation would need a material model.

## F02 · Does writing the mark change the clock?

Use Hamilton's principle with initial data specified for the first-order equations. In deriving interior equations take compactly supported variations or fix the configuration boundary of each canonical pair with the chosen local angular lift. A posterior measurement of an exact conjugate momentum is outside the preparation model. The action is independent of the two angles, giving

    I′=P′=0,      θ′=ωa(P)>0,
    Y′=ωgI(1+gP)+P.

The angles advance linearly on every positive-duration lifted segment. Consequently E is constant. The term in θ′ proportional to P shows that recording motion and oscillator rate are coupled. The ideal writing branch P=0 has Y′=ωgI>0, θ′=ω and E=ωI. The register rate becomes zero at P=−ωgI/(1+ωg²I), while θ keeps advancing. Smaller P can produce a reversed reading even with strictly future trajectory motion. At g=0 the device obeys Y′=P, with no transfer of oscillator action into the register. If I=0 and P≠0 the register can advance without an operating oscillator.

Keep the canonical variables fixed in the scalar and worldline variation. The two canonical one-forms contain no H or g_ab. A variation of dσ weighs the line by f+E along the solution. Under a representative change g_ab→Ω²g_ab one has H→H/Ω and ds→Ω ds. Thus the whole line action is invariant. Along the body its local mass scale in kg is m=ℏ H(f+E)/c. On this positive-energy branch the acceleration in g is −(g⁻¹+u⊗u)d ln H with u=dx/ds, since f+E is constant on the line. In a constant H region this gives free straight motion. This calculation tests the response of the worldline, with the readout gain g distinct from the metric tensor.

For the scalar variation use n=−grad_g φ/H future and line distribution ρ_line defined by ∫ρ_line Ψ dV_g=∫Ψ ds. Then δH=n·dψ for δφ=ψ. The material contribution is

    δI_line=−∫(f+E)n·dψ ds,
    4C∇ₐ(X∂ᵃφ)+∇ₐ[(f+E)ρ_line nᵃ]=0,    X=H².

Here I_line denotes the dimensionless action, separate from the oscillator action I. The field equation has units m⁻⁴. For constant f+E and u=n the tested line contribution reduces to −(f+E)[ψ]_entry^exit. A through-going comoving path and a test function supported strictly in the interior give zero. A finite worldline beginning or ending inside the patch instead gives endpoint terms, and a tilted line can give a transverse distribution as in [R405](../R405/NOTES.md). An initial sum of the two inverse-metric projections in δ(H ds) failed the Weyl trace test. Recalculating gives δds=+u_a u_b δg^ab ds/2 while δH=−H n_a n_b δg^ab/2. Hence

    T_ab,line=(f+E)Hρ_line(u_a u_b−n_a n_b).

The trace vanishes and the two terms cancel pointwise on the aligned branch. This does not imply zero canonical oscillator energy or zero action per aligned segment. The bulk trace is independently zero as in [R402](../R402/NOTES.md). No self-field is evaluated by multiplying distributions.

For the explicit control take a flat chart, φ=At, A>0 m⁻¹, and a through-going marker at fixed position. Then dσ=A dt, n=u=(1,0,0,0), and X=A². The field current has zero divergence and the interior line variation vanishes exactly. This avoids inferring vacuum persistence for arbitrary moving probes. A detector interacting during reset would require a new variation.

## F03 · How long can a count be recovered?

Take an independently prepared I>0, known g and ω, Y_start=0 and known orientation. Assume marks are interpreted on one positive unwrapped register branch 0≤ΔY<2π. This is operationally a bounded-run prior. On P=0 the positive phase advance N in cycles and the register satisfy

    N=Δθ/(2π)=ωΔσ/(2π)=ΔY/(2πgI),
    0≤Δσ<2π/(ωgI).

With ω=g=1, I=1/10 the count advances by one when Y advances by π/5. For Δσ=9π the marked angular reading is 9π/10 and N=9/2 cycles. The oscillator at θ_start=0 has Q=0 and Π=√(1/5). At the end Q=0, Π=−√(1/5). Those oscillator endpoints alone admit 1/2, 3/2, 5/2, 7/2, 9/2 and further half-odd counts. With the register restriction and measured Y the continuous count is selected. Given known starting phase, the number of completed periods is its integer part. Reading direction, initial phase and the observation gate have to be physically defined. At Δσ=0 the count is zero. At an exact return of the register, untagged endpoints become ambiguous.

**Calibration allowance.** Let P have a constant unknown offset |P|≤p_* and let the measured unwrapped angle increment differ from the true lift by at most η in radians. Fix I exactly and use the nominal estimator N_est=ΔY_meas/(2πgI). From F02 subtract the true advance. The linear gP correction to θ and the one in Y/(gI) cancel:

    N_est−N = [Δσ/(2π)] [P/(gI)−ωg²P²/2] + error_Y/(2πgI),
    |N_est−N| ≤ [Σ/(2π)] [p_*/(gI)+ωg² p_*²/2] + η/(2πgI),

where 0≤Δσ≤Σ is an externally supplied protocol cap. To avoid a wrap throughout this run require the smallest Y′ to remain positive and the largest ΣY′ to stay strictly below 2π. Ensuring the measured modulo reading can be lifted also needs a noise margin near the branch cut or an independent wrap tag.

For the same g=ω=1,I=1/10 take Σ=10π, p_*=1/200 and η=π/50. One finds 0.0945≤Y′≤0.1055 and ΣY′≤1.055π<2π. The width of the one-sided error allowance is

    5 (1/20+1/80000)+1/10 = 5601/16000 < 1/2 cycle.

At a nominal displayed 9π/10 the estimate is 4.5, so every compatible count lies strictly between 4 and 5. This identifies four completed cycles with the chosen origin. The same uncertainty radius near an integer cannot generally tell on which side the final phase lies. The estimate assumes the rate law, gain, action and orientation are independently stable, with the single allowed conjugate bias. A finite bound on |P| excludes both the stalled and reversed branch for these parameters.

## F04 · Two ways a bounded readout fails

**Unknown preparation inside one run window.** Still set ω=g=1. Compare one oscillator with I=1, P=0 to another with P=√3−1 and I=(1−P)/(1+P)=2/√3−1>0. Both run for Δσ=2π from θ=Y=0. In the first θ′=1 and Y′=1. In the second (1+P)²=3 gives θ′=2 and Y′=1. Both register increments are a full turn, creating a wrap. To expose the same failure *inside* the unwrapped branch, take instead Δσ=π with θ_start=0. The first ends at angle π, the second at 2π. Both give Q_end=0, but the canonical momenta have different signs and magnitudes. The initial Q likewise vanishes in both. The unwrapped register reads π in both. The continuous advances are 1/2 and 1 cycles. The reported pair of Q endpoints and the unwrapped Y increments cannot distinguish them. A retained momentum channel or independently known starting action can break this ambiguity. The two histories also have different E. They are separate preparations that can be compared on the same aligned background since each has the endpoint-only scalar variation on an interior span.

**Identical internal preparation beyond the register range.** Keep ω=g=1, I=1/10, P=0. After Δσ=20π both angle variables return to their starting values modulo 2π. At Δσ=0 the entire internal state is also that same state. To avoid relying on zero duration compare 9π and 29π. Each has the same readout Q,Π,Y,I,P at both endpoints. Their actual oscillator counts differ by 10 cycles. These correspond to different elapsed segments with identical endpoint records. An independent gate label that distinguishes the segments changes the observation map. The ordered pair of observations alone has lost the winding number. This countercontrol survives perfect instantaneous resolution for both oscillator quadratures.

## F05 · Stored phase, energy and reset

The positive coefficient a(P)≥1/2 implies E≥ω I/2+P²/2≥0. At fixed finite E this bounds I≤2E/ω and |P|≤√(2E). Y is compact by construction and the Cartesian oscillator amplitude is finite. Thus the class chosen here has a bounded observable range at fixed energy. A continuous angle with arbitrary precision can represent arbitrarily fine differences. A stable number of discrete symbols would require a finite resolution law. With the stipulated angular uncertainty a sufficient count requires disjoint allowed readout arcs for every retained class on the whole gate range.

The map at fixed Δσ is a shear on the two angles with frozen I,P. The inverse subtracts both angular advances. A reversing map (θ,Y,I,P)→(−θ,−Y,I,P) reverses the canonical symplectic form and conjugates evolution at +Δσ to evolution at −Δσ. In Cartesian variables the oscillator sign flip here sends Q→−Q and Π→Π, one possible convention for an internal phase. Reversibility does not require that a chosen material pointer be even under the same map. It also does not grant experimental control of that inverse. The source branch uses dφ increasing, so negative parameter flow is an inverse on the internal phase space. Traversing the original material spacetime worldline backwards is no prescribed preparation.

No explicit σ dependence occurs in E. The phase register therefore stores an accumulated reading at constant internal energy in this trial. The register preserving one phase angle is not an entropy theorem. Mapping every admissible Y to the same origin at fixed I,P and oscillator state fails injectivity of Hamiltonian evolution on the closed state space. A reset requires a separate protocol, export of the old information to other degrees of freedom or restricting to a known starting record. Nothing in this two-pair calculation prices erasure, establishes irreversible records, supplies a universal material coupling, or selects a second in SI.

**Open branch.** Replace the ideal register by one with a specified barrier or environment. After fixing the work store and reset protocol, test whether the same event, gain and alignment conditions preserve the finite-run inequality and quantify its disturbance. A distinct comparison should couple this instrument to at least one independent phase standard of different matter composition before promoting any test of a common rate.

## UTC log

- 2026-12-25 03:07:08 · Read the frozen register protocol after the R407/R410 review pass. The initial Hamiltonian linear in P I and quadratic only in P was unbounded below at fixed P=−gI with I increasing. Replaced its multiplier by a globally positive one with the same slope at P=0. Retained the failed one-cycle ambiguity attempt that landed exactly at the register return before moving to the half-time comparison.
- 2026-12-25 03:09:05 · First root `.venv/bin/python -B experiments/R419/check.py` failed at line 27 in the test evaluating the modified multiplier at P=−gωI. The polynomial estimate in the check had omitted g² from its cubic term. Corrected that term to g⁴(ωI)³/2. The notes used the original square-completion identity. The independent reviewers also saw the earlier failure. Replayed the same command after correction. PASS R419 F01-F05: positive coupling, source weights, finite gate, branch ambiguity, reversibility. [Independent review](review.md) replay passed at 03:09:17 UTC. The interval-error proof, endpoint and reset restrictions remain hand arguments.
