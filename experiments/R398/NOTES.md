# R398 · Recovering a clock with uncertain input gaps

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-353. Parents [R378](../R378/NOTES.md), [R387](../R387/NOTES.md). Base e4f793b. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. This is a deterministic clock-transfer control in a restricted observation class. The only history changed in the countercontrol is the assignment of detector readings at matched marks, with the input gaps chosen within the allowed interval.

**Question.** Three parallel tags are measured across one continuous radar session. The underlying shifts are stable but their actual values are uncertain. A small uncertainty can include rationally related gaps even when the design intended irrational gaps. Can a finite uniform displacement and a rate error still be obtained?

## F01 · Uncertain offsets as fixed preparation parameters

Use the null tags of [R387 F01–02](../R387/NOTES.md). The start is fixed, input positions x on [0,W] are in seconds, and h(x) is a continuous strictly increasing readout in nominal output seconds. Translated inputs correspond to stationary tag positions s a/2 and s b/2 in the first chart for a chosen signal speed s in m/s. A common measured second-chart track slope or an independent translation comparator is supplied. The following residual conditions in output seconds hold for the **true** a,b on every admissible subinterval.

    |h(x+a)−h(x)−A| ≤ ε       0≤x≤W−a,
    |h(x+b)−h(x)−B| ≤ ε       0≤x≤W−b.

Here A,B>0 denote reported target increments, not assumed equal to actual seconds in the input chart. Let 0<a₋≤a≤a₊ and 0<b₋≤b≤b₊. Put L=a+b, L_min=a₋+b₋, L_max=a₊+b₊. All increments and endpoints have compatible units using a declared nominal seconds conversion. The unknown gaps are constant on the run. Random jitter, uncertain origin, a different gap for each event or missing samples would change the constraints. The detector covers a continuum on a finite interval. A finite trigger list is weaker.

Use α=a/L. Differentiating with respect to a,b or cross multiplying gives the exact rectangle bounds

    α_lo = a₋/(a₋+b₊),     α_hi = a₊/(a₊+b₋).

For nominal a₀,b₀ and error radii δₐ,δ_b within their positive domains, write L₀=a₀+b₀, α₀=a₀/L₀. By direct subtraction

    α−α₀ = [(a−a₀)b₀−(b−b₀)a₀]/(L L₀),
    |α−α₀| ≤ (b₀δₐ+a₀δ_b)/(L_min L₀).

True arguments need not coincide with nominal comparison points. Replacing h(x+a) by h(x+a₀) and charging δₐ as an output error would implicitly assume a unit upper bound on the slope. The argument below follows the true itinerary instead. Changing units multiplies every input and its uncertainty by the same factor. Independently scaling the output also scales A,B,ε and any output error in seconds.

## F02 · A rational preparation inside the error box

For a fixed span L₀>0 and any open interval of allowed α values, choose an interior p/q in lowest terms, 0<p<q. With a=L₀p/q, b=L₀(q−p)/q put τ=L₀/q. A periodic distortion

    h(x)=x+λτ sin(2πx/τ)/(2π),     0<λ<1,

has h′=1+λ cos(2πx/τ)>0. It agrees exactly on both translations at target readings A=a,B=b. An affine detector h₁=x on the same true gaps agrees at every tested increment. At x=τ/4 their readings differ by λτ/(2π). Both agree at the origin and at every multiple of τ. For an independent rectangle of gaps with nonempty interior one can also choose any allowed rational α and an admissible corresponding L, since the continuous ratio map fills its entire interval. Zero-width or correlated preparations can defeat the premise of a free choice. If all allowed preparations obey a fixed irrational ratio exactly, the rational witness does not apply.

The target readings matter. If ε=0 and the overlap of F03 holds, exact comparison forces α=A/(A+B), even when a,b are uncertain. Thus exact irrationally related detector increments in this particular model exclude a rational preparation. The initial inference that any input uncertainty always conceals a rational alias fails this control. The obstruction with fixed, noisy targets requires a rational design within the actual tolerance on both channels. F04 gives one.

## F03 · Common overlap and a measured compatibility check

Assume W≥L_max so every allowed run contains a complete window of its actual length L. For any origin y with [y,y+L] observed define

    m=(A+B)/L,     F_y(x)=h(y+x)−h(y)−mx,
    δ=A−ma=A−(A+B)α = −B+mb.

The normalized circular position is θ=x/L on [0,1). The shift θ→{θ+α} uses either +a before wrap or −b after wrap. Both legs are observed throughout this **true** window. Exactly as in [R387](../R387/NOTES.md),

    F_y(L{θ+α})−F_y(Lθ)=δ+e(θ),     |e(θ)|≤ε.

Iteration gives |nδ|≤nε+2 sup |F_y| for arbitrary positive integers n. Boundedness yields |δ|≤ε. This argument also applies to periodic rotations. Thus an empty intersection

    I = [α_lo,α_hi] ∩ [(A−ε)/(A+B),(A+ε)/(A+B)]

rejects the joint assumptions. Use this tighter interval for subsequent bounds. This necessary condition alone does not ensure the full detector record is fitted. The nominal comparison slope m lies in [(A+B)/L_max,(A+B)/L_min], and the two-step traversal from 0 to L gives |F₀(L)|≤2ε. If W<L_max a true realization can have W<L. [R387 F05](../R387/NOTES.md) then allows even exact incommensurate shifts to hide a nonzero bump. A nonpositive lower gap or a missing measurement provides no uniform two-leg rotation guarantee.

## F04 · Uniform error in the whole history

Choose any coprime integers 0<p<q, q≥3. Let η=max_{α∈I}|α−p/q|, found at the endpoints. Put e=ε+max_{α∈I}|A−(A+B)α|≤2ε. For j=0,…,q−1 the orbit of the true normalized rotation differs from the rational residues by at most (q−1)η turns on the circle. The residues are a permutation of the q-grid. Every gap between visited positions is therefore at most D=min(1,1/q+2(q−1)η) turns, since a larger empty arc would contain a rational point farther from both edges than any allowed displacement. The physical gaps may be inexact without being distinct from all rational gaps. Repeated orbit points are harmless to this bound.

Starting at the origin gives |F₀(L{jα})|≤(q−1)e by accumulating only tested legs. Add L as an endpoint with error ≤2ε. For any x∈[0,L] bracket it by visited positions or endpoints and use monotonicity of h. Subtract the slope m times the bracketing gap at worst. Since mL=A+B, this proves a **common** residual bound

    |F₀(x)| ≤ E = max{(q−1)e,2ε}+(A+B)D.

The arithmetic uses the actual orbit as a proof device. The detector need not know which rational or irrational member was prepared. One can optimize p,q using the given interval alone. With exact zero errors and fixed irrational α, convergents drive this expression to zero. At fixed uncertainty increasing q without restraint increases the propagated-error term as well. If ε is small and the ratio interval still large from input timing uncertainty, the compatibility interval in F03 helps by limiting η.

For longer records write x=jL+r, 0≤r<L. Each complete shift L costs at most 2ε. The remaining shift uses [jL,jL+L] when it fits. If it does not, bracket both r's starting and ending marks inside the last full interval [W−L,W], comparing two affine residuals there. Hence the bound over [0,W] is

    E_all = E + 2⌊W/L_min⌋ε + E_tail,
    E_tail = 0 if W=L is known exactly, otherwise at most E.

A sharper alternative avoids paying a second E. First use the known residual at r starting at zero. Then move **that point** forward j times by L with the two primitive steps. All intermediate true labels stay within [0,x]. Thus one may always take

    E_all = E + 2⌊W/L_min⌋ε.

This works also when only the last translated subwindow is incomplete. If W=L exactly, E on its own already covers the endpoint. To compare with the nominal slope m₀=(A+B)/L₀, further add

    E_ref−E_all = W(A+B) max{|1/L_min−1/L₀|, |1/L_max−1/L₀|}.

This error is in output seconds. A constant change of the independent reference gain changes this nominal comparator and must be transported when changing time units.

**Numerical allowance.** Set L₀=1 s, α₀=(√5−1)/2, a₀=α₀L₀ and b₀=L₀−a₀. Both inputs have radius 10⁻⁸ s, W=(1+2×10⁻⁸) s and nominal targets A=a₀,B=b₀. Take ε=10⁻⁶ s uniformly on measured differences. Then |α−α₀|≤10⁻⁸/(1−2×10⁻⁸)<1.01×10⁻⁸, so e<1.011×10⁻⁶ s. For p/q=987/1597, |α₀−p/q|<1/(2q²) by [R387 F04](../R387/NOTES.md). Thus D<2/q+2(q−1)×1.01×10⁻⁸, ⌊W/L_min⌋=1. Hence

    E_ref < 1596×1.011×10⁻⁶ s + 2 s/1597
            + 3192×1.01×10⁻⁸ s + 2×10⁻⁶ s
            + (1+2×10⁻⁸)×2×10⁻⁸ s/(1−2×10⁻⁸)
          < 2.91 ms.

An admissible actual α is 6765/10946 with L=L₀. Since 6765²+6765·10946−10946²=−1, the ratio discrepancy is less than 1/(2×10946²), below either tolerance in seconds for L₀=1 s. The F02 periodic witness with τ=1 s/10946, λ=1/2 passes all these readings along with h₁=x to the stated tolerance. At one quarter of that period the two differ by 1 s/(4π×10946)>7 μs. This is a physical design allowance under ideal supplied constraints. No measured instrument performance is implied.

## F05 · When can we control rate?

A bounded displacement does not force uniform derivative accuracy. For the same rational period τ, choose any integer n≥1 and a subperiod d=τ/n. Construct a periodic continuous rate on [0,d] with value

    h′(x) = 1/2 + n max(0, 1−2n |x−d/2|/d).

The positive triangular excess has base d/n and height n, area d/2. Thus ∫₀ᵈh′ dx=d. Periodic continuation and integration from zero yield a continuously differentiable increasing calibration with exactly unit mean rate. Its shift by either gap is exact for actual targets a and b. Its deviation from x is at most d on any period by monotonicity and equality at the ends. Yet its maximum rate is n+1/2. Taking n large makes the displacement arbitrarily small and the peak slope unbounded without changing the translated comparisons. A derivative estimate needs a bandwidth or regularity restriction.

Assume now h is twice differentiable with |h″|≤K in output seconds per squared input second, including one-sided control at boundaries. Write |h(x)−h(0)−m₀x|≤E_ref throughout. For a point x, use whichever of x+d or x−d is inside [0,W] with 0<d≤W/2. The two endpoint errors cost at most 2E_ref, and the difference quotient of a function with K-Lipschitz derivative differs from its local derivative by at most Kd/2. Therefore

    |h′(x)−m₀| ≤ 2E_ref/d + Kd/2.

At K>0, E_ref>0 the best step for this bound is d=min(W/2,2√(E_ref/K)). If the interior optimum is available the bound is 2√(K E_ref) in output seconds per input second. When K=0 use the full endpoint displacement divided by W for the constant slope. Because the residual vanishes at zero the error is then at most E_ref/W. When E_ref=0 the derivative equals m₀ identically. A twice differentiable model with an independently supplied K is stronger than the bare increment data.

As an example impose K=1 s⁻¹ in matched seconds on the same design. With E_ref<0.00291 s the chosen interior step is shorter than 0.108 s and the rate error is at most 0.108. This example imports a detector regularity budget absent from the earlier ripple witness. One cannot read K off the interval estimate itself.

**Correction and next edge.** The first attempted orbit estimate used the nominal trajectory exactly, which required unknown h values at shifted arguments. Propagating the actual rotation and using the perturbed arc covering avoids that input. An explicit failure with event-wise jitter uses a nonlinear increasing bijection h(x)=x+λL₀ sin(2πx/L₀)/(2π) on the real line with 0<λ<1. Set the actual first gap at event x to h⁻¹(h(x)+A)−x and use B in the second. Both output comparisons now hold exactly. The true gap errors relative to A and B have magnitude at most λL₀/π by subtracting the endpoint perturbations. Positive tolerances can therefore admit event-dependent jitter even for irrational target ratios. The constant-rotation proof is unavailable in this altered experiment. Next specify a path-dependent delay budget, derive an order-preserving enclosure for the measured graph, and quantify what a finite mesh adds.

## UTC log

- 2026-12-25 02:54:36 · Reviewed the frozen timing question after R393/395/396. Separated constant unknown lengths from event-dependent errors. Retained the incorrect nominal substitution as a negative control and split compatibility from stability.
- 2026-12-25 02:56:58 · Initial root command `.venv/bin/python -B experiments/R398/check.py` failed at line 10 comparing an unreduced symbolic derivative to its rational form. Changed to a simplified zero difference. Tightened the scale wording under review to distinguish a nominal slope interval from a bound on instantaneous or realized average gain.
- 2026-12-25 02:57 UTC · Same command passed. PASS R398 F01-F05: input uncertainty, rational alias, wrapped drift, finite envelope, rate controls. The observation-domain, orbit and perturbation proofs are separate from these exact controls.
