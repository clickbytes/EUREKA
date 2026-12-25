# R421 · A finite device can keep the count, and its walls carry the trace

E-376 · conditional · [plan](PLAN.md) · [check](check.py) · [review](review.md) · [run](RUN-001.md). STO `27f8d868`. Not blind. Corrected after review; the corrected text was not reviewed again.

**Result.** A bounded isolated body cannot have zero trace everywhere. Its interior can. In an explicit example, a membrane holds the medium of [R417](../R417/NOTES.md), the oscillator inside keeps advancing, and the whole trace sits in the membrane. It equals the rest energy of the device, as STO's E6 says.

Flat space, c = 1, signature −+++. e is energy density, g momentum density, E total energy, and L = ∫(e − ΣT^ii)d³x the negative trace. "Isolated" means a symmetric conserved stress tensor and no surface terms at infinity.

## F01 · Surface term

For any region V at rest, momentum conservation and one integration by parts give

    d/dt ∫_V x·g = ∫_V ΣT^ii − ∮ x_j T^ij dS_i.

With no surface term this is E − L. In the frame of zero momentum L = E exactly for a static body and on average over one period. For other bounded motion it holds only as a long-time limit, with e ≥ 0 and energy flow no faster than light. This is E6; STO's `moving-calorimeter.md` already has the finite-time form.

The medium has e = 3P. In a torus cell the left side is zero and L = 0, so the surface term is 3PV = E. The torus example is therefore silent about isolated bodies, as R420 warned.

## F02 · No body without a trace

Let I = ∫r²e d³x, with e ≥ 0, finite E > 0 and zero total momentum. Energy conservation gives I′ = 2∫x·g, so I″ = 2(E − L). If the trace vanishes everywhere, I″ = 2E and

    I(t)/E = t² + bt + I₀/E.

The energy-weighted mean square radius grows without limit. **No bounded, static or periodic isolated body can be trace-free everywhere.** This is the known virial argument behind "there are no classical glueballs" (Coleman 1977; a virial form is in hep-th/0303195, seen as a search summary only). It is not new.

Here b = I′(0)/E. Premises used: flat space, classical symmetric conserved stress, finite second moment, no source. A net electric charge makes the second moment diverge; static and periodic bodies are then still excluded by F01. Gravity or a quantum trace anomaly is outside.

## F03 · Price of the wall

Take a static device with a trace-free interior of volume V, uniform pressure P and energy E_med = 3PV. Zero total stress requires wall tension that sums to 3PV. Assume that nothing acts outside the wall and that every wall tension is at most the wall energy density (dominant energy). Then

- any static wall has E_wall ≥ PV = E_med/3 (we do not know a wall that reaches this);
- a spherical wall has E_wall ≥ E_med/2. The check covers a thin wall; the [review](review.md) proves it for a thick one.

L comes from the wall alone and equals E_wall + 3PV = E_wall + E_med.

## F04 · An explicit device

Let N = J + ΣW, the shift charge plus the constant oscillator weights of R417, so 4CA³V = N. Both parts are fixed. Then E_med = a/R with a constant. We postulate that the field and the lines exist only inside, and that the membrane action does not contain the field. Free variation at the wall then asks for zero normal current, which φ = At satisfies, and the field never has to pass through X = 0. The constant σ is an outside scale, so the whole device is not scale-free even though its interior is. Close the sphere with a membrane of constant surface tension σ:

    E(R) = a/R + 4πσR²,      equilibrium: E_wall = E_med/2,      E″ > 0.

It meets the thin-wall limit of F03 exactly. The total trace is 3E_wall = E. The oscillator inside advances by ωAt, with A fixed by charge and radius.

The minimum is shown for changes of radius. At fixed volume a sphere has the least area, and energy ∝ (charge density)^(4/3) is least when uniform, so static changes of shape do not lower the energy either. The minimum is flat, not strict: moving the resting lines costs nothing. Moving disturbances were not studied, and [R407](../R407/NOTES.md) found that pressureless lines can clump. This is a static minimum, not a proof of stability.

At equilibrium, in units of ħc, E = (9/8) N A. The count is therefore proportional to the accumulated trace in one given device:

    ω∫A dt = (8ω/9N) ∫L dt.

## F05 · What it means for STO

| Statement | Verdict |
|---|---|
| The trace of a whole isolated device adds up to its rest energy × time (E6) | stands, also for this device |
| An isolated bounded clock can have zero trace everywhere | refuted under the premises above |
| Where the trace is zero, nothing can keep count | refuted for the interior, conditional on R417's assumed action and the ideal wall |
| The trace alone fixes how fast the clock runs | refuted for this model: at equal weight W a different ω gives the same E, N and trace, but another count |

So R420 does not contradict E6, and the point-matter theorem (P1 to P3) is untouched. O2 is different. Its text says "where T = 0 there is order but no duration carried by matter". That is a statement about places, and the interior is a conditional counterexample if counting swings is called duration. If duration is defined as accumulated trace, the sentence is true by definition. Limiting O2 to whole isolated devices would avoid the clash, but it would be a change of STO, and only the author can make it.

**Limits.** The wall is an ideal membrane, not a material. Reader and memory are left out; if they are part of the isolated device, F02 covers their trace as well. The R417 action is postulated. No prediction and no new effect.

**Next question.** Does any principle of STO fix ω/N, the number of swings per unit of trace? Without one, "duration is accumulated trace" remains a definition.
