# Session 15 · How long can exchange imitate inertia?

2026-12-22 · [P097](../papers/P097/paper.pdf) · [P098](../papers/P098/paper.pdf) · [evidence](EVIDENCE.md) · [next five](../docs/NEXT-FIVE.md)

## Main result

An open part of a closed device can mimic both energy and momentum of the proposed compensated model. The same apparent response can persist only over a limited combination of times and speeds. Write b for the upper end of an open interval of speed ratios, T for the duration of a continuous observation window and R for the supporting radius. With one uninterrupted rest history and the assumptions below,

    b + cT/(2R) ≥ 1  ⇒  B=J=0.

For b+cT/(2R)<1 we give smooth countermodels for every direction with sufficiently large energy budgets. These are mathematical partitions of a static total. No microscopic material law or experimental validation is claimed. [Proof](../experiments/R165/aperture.md) · [construction](../experiments/R164/short.md).

## Five routes through the session

~~~mermaid
flowchart TD
    A["Signed impulse and timing"] --> B["R160 coupled timing error"]
    C["Phase and energy response"] --> D["R169 fixed-p anchor"]
    E["Stress and boost"] --> F["R161 two shells"]
    G["Four speeds and readout drift"] --> H["R161 minimax design"]
    I["Stationary or evolving source?"] --> J["R163 source moments"]
    F --> K["R162 joint windows · P097"]
    J --> L["R164 and R165 duration · P098"]
    K --> L
    L --> M["R166 finite time weights"]
    L --> N["R167 critical aperture"]
    N --> O["R168 spatial and rate budgets"]
    M --> O
    B --> O
    H --> O
    D --> P["Next: calibrate phase and raw transfer together"]
    O --> P
~~~

## What is compared

The selected component and its complement are smooth symmetric tensors, each satisfying the dominant energy condition. They sum to static dust of known energy W in a ball of radius R. Opposite local exchange is freely assigned. All channels use the same material coordinates and matched histories. E′ and p′ are measured energy and longitudinal momentum, β=v/c is signed, r=√(1−β²), X is the axial position. On the slice at rest time s−βX/c,

    A=(E′−vp′)/r = ∫(u+β S_n/c) dV.

The proposed paired response is H(s)+(B−Jβ²/2)/r. A baseline common to all normalized readings may depend on the center time. In R159 the baseline is M, all M,B,J are energies and compensation means B=J. Neither a cap momentum nor a derivative of energy automatically defines the canonical momentum or a clock.

## Derivation and falsifiers

1. **Stationarity and time.** On stationary matched preparations, pairing opposite velocities gives A_even=U. With the R159 rest anchor H = M and U = M + B, matching the paired scalar requires (1−r)[B−(1+r)J/2] = 0. Two distinct nonzero magnitudes then force B = J = 0. The earlier summary omitted the anchor. A free H permits a [two-speed counterexample](../experiments/R201/F04.md). With local exchange, the difference A−U is the oriented power supplied between the two slices minus side power. The [two-shell example](../experiments/R161/shell.md) cancels every horizontal integrated tensor change yet retains the apparent compensated channels at one center time. Repeated static integral checks alone miss it.
2. **The threshold.** At the outer tilt b, shear the time argument and differentiate. Constancy of each Taylor coefficient d_k of positive order makes a corresponding spatial moment a polynomial in center time of degree at most k. Chebyshev projections in both space and time bound |d_k|[cT/(2R)]^k by a sequence decaying faster than every power for a fixed smooth history. The prescribed response has a singularity at distance 1−b. Even B=J/2 retains a singular first derivative. Matching all orders reaches a contradiction at and above the threshold. This argument continues only the explicit candidate.
3. **Finite observations.** [Weighted integrals](../experiments/R166/weights.md) suffice above the threshold at positive precision for each fixed nonzero candidate and finite W. A [uniform instantaneous counterexample](../experiments/R166/samples.md) matches any finite list of planes in the stated example. At equality the [joint sequence bound](../experiments/R167/critical.md) still gives a finite test for B≠J/2. For B=J/2, sufficiently small amplitude and one axis, both channels can [approach the target uniformly](../experiments/R167/closure.md) if the static profile may change. A [fast spatial tail constraint](../experiments/R168/tail.md) restores positive separation.
4. **Recoverable source.** Exact signed readings at all centers and an open boost set determine a compact departure in the effective local power via a [Fourier slice identity](../experiments/R163/recovery.md). Spatially odd power disappears in reversal averages. High spatial frequencies make inversion unstable. Even full energy and momentum records leave [conserved local perturbations](../experiments/R163/kernel.md) invisible.
5. **Anchoring the process.** In the stricter canonical family with absolute compensation and known U₁,U₂, write j=J₂−J₁, Q=U₂−U₁>0, 0≤j≤Q. At a common nonzero signed velocity v, measure Y = ΔH−vΔp with H here the canonical energy and no unknown exchange correction. One such transfer gives j=2(Y−rQ)/(1−r)². In a separate trial at an independently known common nonzero momentum, the beat decreases strictly with J₁ at fixed j. One compatible, unwrapped beat fixes J₁ in [0,U₁). See the [inverse sensitivities and excluded endpoint](../experiments/R202/F03.md). Two fixed-momentum beats alone can give [two exact preimages](../experiments/R169/anchor.md). A calibrated phase generator and reference are essential. R164 illustrates a gap of 513/700 J at fixed momentum versus 81/100 J in the matched-speed channel.

## A designed record with speed error

Measure at nominal magnitudes 4/5 and 12/13, each with its opposite sign. Take T=2R/c and candidate B=J=3W/10, M=W/5. For exact speeds the contrast of mean normalized readings is 35W/325 against a shared-history upper bound of 28W/325. The two individual shifts both pass their separate bounds. The measured contrast is more informative than two separate exclusions.

Now allow fixed true magnitudes within 0.001 of each nominal value y, with signs paired. When the same y enters both numerator and denominator, the actual record is

    A_nom=√(1+h²) A + h G,     h=(β−y)/(r r_nom),

where G is c times longitudinal cap momentum before the boost. Keep the two occurrences correlated. An independent bound on integrated absolute power, including sides, of at most W over the observation interval expanded by (12/13+0.001)R/c on both ends controls total variation. With 300 common midpoint times, four signed settings and additional normalized errors ≤0.001 W per reading, the two predicted contrast sets have a gap greater than 17W/30000. This is a sufficient count. The power budget is an added input. Without it the discrete guarantee need not hold. [Calculation](../experiments/R168/speed.md) · [variation](../experiments/R168/rate.md).

## Replication, review and limits

Run `bash experiments/R160/audit/replay.sh` from the root with pinned inputs. The analytical check runs all ten new study scripts. Tests cover exact algebra, reference examples and selected counterexamples. The spacetime support, compactness, orthogonality and inversion proofs are separate. See the run logs for draft corrections and independent agent challenges. Both articles are working papers. Selective literature records are in [P097](../papers/P097/README.md) and [P098](../papers/P098/README.md). No measurement, hardware feasibility, priority or external peer review is claimed.

The [local graph](../integrations/feedback/session-15.seed-g.json) compares SEED's conditional root response with the SPECIAL-THEORY-OF-OBJECTIVITY moving calorimeter. The [clock comparison](../experiments/R160/clock.md) distinguishes time-matters' first-order response from a coupled energy derivative. All source labs remain read-only. Source status and pins are in [baseline.txt](../experiments/R160/audit/baseline.txt). The [archived queue](../docs/session-14-priorities.json) preserves the incoming questions.
