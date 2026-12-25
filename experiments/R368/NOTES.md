# R368 · When can a change serve as a duration?

[Protocol](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-323. Conditional calibration result. Base cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. [STO, changes 3 and 4](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) distinguish reference clock and history label. [D5-013](../../related/time-matters/directions/d5-subsystems/clock-agreement/README.md) distinguishes agreement tests and clock replacement. Those source statements motivate the question. The proof below uses no upstream calculation.

## F01 · One ordered record

A local reader watches a slider traverse a marked rail of length L>0 metres once, logging co-located trigger events in order. A mark at distance ℓ from the start has dimensionless label x=ℓ/L in [0,1]. Assume continuous, strictly monotone progress, all intermediate marks available ideally and a preserved direction of travel. There is a ruler here but no independent speed measurement. In the weaker version only event order is retained. The model excludes signals between separated clocks, pauses, periodic aliasing, stochastic failures and dynamical laws. A finite list of triggers forms a separate control below.

The target is a positive, continuous interval assignment D(a,b) in seconds for 0≤a<b≤1. We ask whether it is unique up to a common unit. Given order alone, any interior triple a<b<c can be carried to any other by an increasing piecewise-linear map of the interval fixing 0 and 1. In particular any proper interval strictly inside the domain can be mapped to either of its two halves, considered as ordered endpoint pairs. An interval function of endpoints invariant under **all active** order automorphisms would then take the same value d on each half and on the whole. Additivity forces d=2d, giving d=0. Thus no positive additive such rule exists. This tests a proposed order-only selection principle. Passive relabelling of a supplied duration makes a weaker demand.

## F02 · Changing labels versus changing probes

Take a positive continuous weight w(x) in seconds per unit travel fraction. Let y=f(x) preserve orientation, with f continuously differentiable, f(0)=0, f(1)=1 and f′>0. To carry the same clock along, transform the local weight by

    w_y(f(x)) = w_x(x)/f′(x).
    ∫[f(a),f(b)] w_y(y) dy = ∫[a,b] w_x(x) dx.

For y=(x+x²)/2 a constant w_x=T becomes w_y=2T/(1+2x), expressed at y=f(x). Substitution recovers T(b−a), even though this coordinate density varies. Assigning constant T directly to y instead gives T[f(b)−f(a)]. At x=1/2 this new instrument reads 3T/8 from the start versus T/2 originally. A nonlinear change of the displayed index can describe either operation. The physical comparison fixes the rail marks and compares readings at the same events. A common time-unit change multiplies both readings by one constant and preserves their ratio.

## F03 · What a local tick adds

Specify a transducer that assigns one second per calibrated number of counts. In the continuum idealization its encoder generates ρ(x)>0 counts per unit x. With κ>0 seconds per count, an increment has assigned duration

    dD = κρ(x) dx = w(x) dx,
    D(a,b) = F(b)−F(a),    F(x)=∫[0,x] w(u) du.

The count and conversion introduce an operational clock. Given continuous w>0, the integral is finite and strictly increasing, and the difference adds over adjacent intervals. Conversely let D(a,a)=0, impose additivity and let F(x)=D(0,x). Then F(b)=F(a)+D(a,b). Assuming F continuously differentiable with F′>0 recovers the formula with w=F′. Positive intervals alone allow a zero derivative at isolated points, for example F(x)=T x² at the start. Without differentiability this argument gives a monotone duration function but need not give a continuous density. If the slider stalls, the same x can stand for distinct ordered events. A single-valued function of that x then assigns zero to their separation. This is a failure of the clock variable outside the chosen class.

## F04 · Which additional calibration forces a single answer?

Use the physical markings of the same straight rail. Require that intervals of equal displacement receive equal duration wherever they occur, and fix D(0,1)=T>0 s. This homogeneity of assigned duration per displacement is an extra physical prescription. It would be justified for an encoder with uniform pitch, or for elapsed laboratory time if the motion is independently known to be uniform.

1. Write D(a,b)=H(b−a) in the physical coordinate.
2. Concatenate lengths s and t with s+t≤1. Then H(s+t)=H(s)+H(t).
3. Divide the rail into n equal parts. Their sum gives H(1/n)=T/n and hence H(k/n)=kT/n.
4. Positivity on nonzero intervals implies monotonicity. Bounding any real fraction between neighboring k/n and (k+1)/n and taking n→∞ fixes H(x)=Tx, including both endpoints.

For L=1 m, T=4 s a travel of 25 cm receives 1 s anywhere on this rail. Changing from metres to centimetres leaves x unchanged. Without T the shape is fixed up to time units. Without the displacement premise, additivity alone allows every clock in F03. Uniform motion already compares displacement with a clock if invoked as measured evidence. It cannot independently establish the first universal clock.

## F05 · Agreement at both ends can still fail inside

Keep the same events, markings, total duration T and even the initial and final rates per unit displacement. Compare two encoders with cumulative readings

    F₁(x) = Tx,
    F₂(x) = T[x + x²(1−x)²].

Their derivatives divided by T are 1 and 1+2x(1−x)(1−2x). Since x(1−x)≤1/4, the second is at least 1/2 everywhere. Both provide strictly increasing additive interval readings. Both start at zero and end at T with derivative T at both ends. At half travel they give 8T/16 and 9T/16. For T=4 s this is 2 s versus 2.25 s. Their difference cannot be removed by one offset and unit factor because the endpoints already coincide. A variable encoder pitch realizes the second cumulative count in the continuum model. Both records are covariant under F02 when the same probe is transported. Neither record determines the laboratory elapsed duration without a rate law.

The same challenge works at finitely many calibration positions xᵢ including 0 and 1. Let p(x)=∏ᵢ(x−xᵢ)². Then p and p′ vanish at every selected position. The compact interval gives M=max|p′| finite and positive. For 0<|δ|<1/M, T[x+δp(x)] has strictly positive slope and agrees with Tx in value and derivative at every chosen mark. At untested points p>0, so they differ. Dense agreement of continuous cumulative readings would eliminate this particular ambiguity. For a finite ordered record **without** intermediate events, the only observable gaps are the successive ones. With two endpoints a total duration fixes the sole gap. With n≥2 gaps there are n positive weights with one total constraint, hence n−1 unconstrained proportions.

**Outgoing branch.** Can a common dynamics supply a calibration under weaker assumptions? On a straight rail compare two coordinates known independently to obey d²ℓ/dt²=0 with nonzero speed. Determine the changes of time parameter preserving that law. Then remove the nonzero-speed premise and test whether a stationary trajectory still selects a rate. Connecting such a law to all physical clocks would require an independent argument about their mechanisms.

## Recording log · UTC

- 2026-12-25 02:36:20 · Read both frozen questions. Selected a monotone record as the restricted domain and checked the distinction between changing a label and replacing a transducer against the local clock-agreement source.
- 2026-12-25 02:37:18 · Chose the equal-displacement control and a polynomial witness preserving the endpoint readings and slopes. Extended the witness to finite mark sets.
- 2026-12-25 02:38:25 · First `.venv/bin/python -B experiments/R368/check.py` failed at line 9. Structural equality rejected expanded versus factored expressions for the integral of a constant. Changed to a simplified zero residual and strengthened the unequal-quarter control to the exact difference 9T/128. Replayed the same command. PASS R368 F01-F05: order control, transported tick, additivity, calibration, hidden drift. The symbolic checks test representatives. The order and uniqueness arguments use the interval proofs above.
