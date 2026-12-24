# R339 · What the closure forces on us now

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global closure is not adopted by the STO author; everything is conditional on it. No novelty claim. Reserved: E-294.

**Plain summary.** If the universe is closed, uniform, expands once and collapses once, holds at least today's dust with nothing of negative rho+p beside it, and meets the closure (for the lifetime: with uncut or very deep cuts), then its largest size is at least 0.5159 Omega_m/eps and its whole life at least 0.912 Omega_m eps^(-3/2) Hubble times. Both constants are the best possible when today's H0 is not imposed (or as eps -> 0): the extreme case is the closed dust universe with a negative constant that STO H3 quotes. At the turnaround the matter density is at most 1.94 times the curvature term. The closure puts no limit on what a telescope measures today, apart from the sign of the curvature. Two reviews are applied (see Corrections in [RUN-001.md](RUN-001.md)); the changed text was not reviewed again.

## Premises

- GR, closed homogeneous isotropic space, one expansion and one collapse (one maximum a1).
- Total rho + p >= that of conserved dust: in units 8 pi G = 1, H0 = 1, a = 1 today, **rho + p >= 3 m/a^3**, m = Omega_m > 0. This holds for dust plus any other matter with rho + p >= 0 (radiation, a canonical scalar, Lambda). No other condition on the matter, no w window.
- The closure: J = ∫ a (eps - a'^2) dt + [a^2 a'] = 0 ([R334](../R334/NOTES.md) F01), eps = -Omega_K > 0. Ends convergent, or cut while expanding before a1 and while contracting after it. The general form of F01 uses cuts below a1/2; F03 needs uncut or very deep cuts.

Write v = abs(a'), f = v^2 + eps = a^2 rho/3, kappa = eps a1/m.

## F01 · The best constant (proved here; kappa* enclosed by interval arithmetic)

**The slowest history.** On each half d(f/a^2)/da = -(rho + p)/a <= -3m/a^4, and f(a1) = eps. So

  f >= f*(a) = m/a + L a^2, L = eps/a1^2 - m/a1^3, v >= v* = sqrt(f* - eps).

f = f* is closed dust with a constant L (negative if kappa < 1). If kappa < 3/2, then v* > 0 for all a < a1. (If kappa >= 3/2 there is nothing to prove.)

**The closure prefers the slowest.** Each half of J is ∫_{a_c}^{a1} a (eps/v - v) da - a_c^2 v(a_c). Both terms fall as v grows. So J_half <= J*_half(a_c), the same expression for v*. Also dJ*/da_c = -(a_c/v*) (m/(2 a_c) + 2 L a_c^2). For kappa < 1 it changes sign at most once, from minus to plus, and J*_half(a1) = 0. So J*_half(a_c) <= max(J*_half(0), 0). For kappa < kappa* a kept region with a_c < a1 therefore has J < 0, for any cuts, equal or not.

**Scaling.** With a = a1 x: v*^2 = (m/a1) w(x), w = 1/x - kappa + (kappa - 1) x^2, and J*_half(0) = sqrt(m) a1^(3/2) I(kappa), I = ∫0^1 x (kappa - w)/sqrt(w) dx. w falls with kappa, so I rises strictly. It has one zero,

  **kappa\* = 0.5159949...**, enclosed in (0.51599, 0.51600).

Closure gives 0 = J <= 2 sqrt(m) a1^(3/2) I(kappa), hence

  **a1 >= kappa\* Omega_m/eps.**

**Best possible.** The dust-and-constant history with kappa = kappa* meets all the premises with equality. It does not match today's H0. Matched histories come as close as wanted when eps -> 0: add an extra component on a <= 1 in the expansion that falls away just after today. It changes J by a bounded amount, while the scale of J grows like a1^(3/2). So kappa -> kappa*. At finite eps the matched constant is slightly above kappa*; it was not computed.

**The simple general form** (any m, eps; a weaker constant). Suppose eps <= m/(4 a1). In the band v^2 <= eps one has a'' <= -m/a^2, so the gain is at most (4/3) eps^(3/2) a1^3/m <= (1/6) sqrt(m) a1^(3/2). Below a1/2 one has v^2 >= (3/4) m/a >= 4 eps. Counting the end terms a_c^2 v(a_c), the debt is at least (1/4) sqrt(m) a1^(3/2) for any cuts below a1/2. The debt is larger, so a1 > m/(4 eps). This replaces the numbers in [R335](../R335/NOTES.md) F04 (there Omega_m >= 0.29 and eps <= 0.0031).

## F02 · At the turnaround (proved here)

Matter density over curvature term (3 eps/a1^2) is m/(eps a1) = 1/kappa:

  **rho_m / rho_curv <= 1/kappa\* = 1.938004... < 1.93803.**

The total density there equals the curvature term. So everything besides matter is at least -0.93801 of it. Equality is STO H3 (matter 1.938, abs(Lambda)/3 = 0.938 k/a1^2), which H3 quotes from Avelino 2014 as numerical. It is an upper limit only; matter may be negligible there.

## F03 · The least lifetime (proved here for uncut ends; constant enclosed by interval arithmetic)

Let T be the whole time from bang to collapse, in 1/H0.

  **T >= K Omega_m eps^(-3/2), K = 0.912846..., enclosed in (0.9128, 0.9129).**

K is the lifetime of the extreme history of F01, so it is best possible in the same sense.

**Proof.** J = 0 gives ∫(both halves) a (eps/v - v) da = B >= 0, the end terms. Hence for any lambda >= 0, T >= ∫(both) h da, with h = min over v >= v* of [1/v - lambda a (eps/v - v)].

- kappa <= 3/4. Take lambda = 1/(eps a1). The bracket is (1 - a/a1)/v + lambda a v. It rises with v when v^2 + eps >= eps a1/a. That holds at v*, since a f* = m + L a^3 falls to eps a1 at a1. So h is the value at v*, and T >= F(kappa) m eps^(-3/2), F = 2 kappa^(3/2) ∫0^1 (1 - x)/sqrt(w) dx + 2 sqrt(kappa) ∫0^1 x sqrt(w) dx. The first term rises with kappa. In the second, d(kappa w)/dkappa = (1 - x)(1 + x + x^2 - 2 kappa x (1 + x))/x >= 0 for kappa <= 3/4. So F rises, and F(kappa) >= F(kappa*) = K. At kappa*, J* = 0, so F is the lifetime itself.
- kappa > 3/4. Drop v >= v*. Take lambda = 1/(1.3 eps a1). The minimum over all v > 0 is 2 sqrt(lambda a (1 - lambda eps a)). Integrating, T >= 1.68554 a1/sqrt(eps) >= 1.26 m eps^(-3/2) > K m eps^(-3/2).

Cuts: F03 is proved for uncut, convergent ends. With cuts near the Planck density the loss is of order a_c^(3/2)/sqrt(m) and negligible. For shallow cuts the bound on the kept time fails: dust plus constant with kappa = 0.70 cut at 0.81 a1 meets J = 0 with 0.793 m eps^(-3/2) (review 1; checked).

**Age so far.** v >= v* gives at most ∫0^1 da/v* <= 1.25 Hubble times (values below). So the remaining time is at least T_min - 1.25.

**Numbers** (H0 = 67.4, 1/H0 = 14.507 Gyr, not re-opened; illustrations).

| eps | Omega_m | a1 at least | remaining time at least |
|---|---|---|---|
| 0.0031 | 0.29 | 48 | 22 000 Gyr |
| 0.001 | 0.315 | 163 | 132 000 Gyr |
| 0.0001 | 0.315 | 1625 | 4.2 million Gyr |

**Compared.** [R325](../R325/NOTES.md) gave about 2900 Gyr at eps = 0.001 (4180 to a collapse), with eps^(-3/4). [R334](../R334/NOTES.md) kept 2790. The new bound is far stronger and rises like eps^(-3/2), because it uses rho + p >= matter. That premise is extra: R325 allows a future that brakes and re-accelerates freely. A phantom component would remove the new bound.

## Relation to Kaloper and Padilla, "The End" (1409.7073v3)

They take closed space, a linear potential, the global constraint <tau> = 0 and cuts at Planck densities, and say collapse is imminent: a turnover near 1/H_age (their eq. 15). Their matter and canonical scalar obey rho + p >= 0, so **no matter or field premise differs**. What differs: they give no size for Omega_k (only its sign), and they meet the constraint by an order-of-magnitude estimate (eq. 17). Our bound adds a measured input, |Omega_K| <= 0.0031. With it, and uniform space with one turn, T is at least about 22 000 Gyr, so an imminent collapse does not fit. With curvature of order one there is no conflict from this bound. This is not a refutation of their mechanism. [R335](../R335/NOTES.md) already excludes the straight line within its w window.

## F04 · Today

**No limit from the closure on a present measurement, apart from the sign of the curvature** (shown at the level of a fluid with the premise above).

Take any past to today with rho + p >= 3m/a^3, a convergent or cut bang end, an extra part today above 1.5 m/a1^3 in density over 3 (true for the observed one), any eps > 0 with kappa* m/eps > 1, any H0. Continue it so: just after today the part above the constant L of F01 decays no faster than a^-6 (w <= 1); in the contraction it is held constant (w = -1); a1 is near kappa m/eps. At kappa = kappa*, J <= 0, because the measured past is at least as fast as v*. As kappa -> 3/2, J -> +infinity (the history hovers at the static point). J is continuous, so some kappa in between gives J = 0. This is an argument by continuity; the small shift of L from the decaying part is not worked out.

| Quantity | Limit from the closure | Reason |
|---|---|---|
| Omega_K | only its sign, closed ([R321](../R321/NOTES.md)) | any small eps is met by a large a1 |
| w0, wa | none | the past enters J as one finite number, which the future can repay |
| change of w today | none | the same; the continuation puts no condition on the value or slope of w at a = 1 before the change |
| Omega_m, H0 | none | they enter the bounds on the future, not the reverse |

Weakness: the continuation is made for the purpose. It needs a change after today, or a potential built for it. The change need not be sharp; a fall with w <= 1 should suffice (not proved here). With one canonical scalar this is not proved. A moving field leads to a logarithmic divergence at the collapse, so a cut or a shaped potential is needed. A field exactly at rest for the whole past (with unique solutions) never leaves rest, and then the closure fails; a very slow field is allowed, and data cannot tell the two apart. A chosen potential can still be limited by data ([R335](../R335/NOTES.md) excludes the straight line).

**Dark energy must still fade** (rederived here; needs only a turnaround). At a1 everything beside dust is eps/a1^2 - m/a1^3, largest at a1 = 3m/(2 eps), where it is 4 eps^3/(27 m^2). So at the turnaround it is at most about 5.3e-8 of today's critical density (eps = 0.0031, m = 0.29). No latest size for the fall is known. At fluid level a fall at any large size might be balanced by a fast collapse (sketch of review 2, not proved). So no limit on present w follows.

The premise rho + p >= 0 is not forced by the closure. A measured w < -1 would hit the premise, not the closure.

**What would refute the global form:** a secure measurement that space is open (Omega_K > 0), read as the curvature of the whole space. Flat or open space in a finite history gives J < 0 for any matter, also when the space is compact ([R321](../R321/NOTES.md) F01, with its end condition). This rests on the finite-history premise: an open dust universe that expands for ever has an average of R that tends to 0, and only that premise excludes it. Flat data never refute, they only raise the bounds. The observed patch cannot fix the sign when |Omega_K| is near its local fluctuations (about 1e-5 to 1e-4; Waterhouse and Zibin 2008, Vardanyan et al. 2009, seen as search summaries only). A collapse is not observable in advance, and no finite record tests the size or time bounds.

## F05 · Gate K2 (the coordinator's answer, wording of review 2)

**K2: no. Within GR, a homogeneous closed bang-to-crunch history and rho + p >= 0, the closure demands a very large and long-lived universe and that dark energy fades before the turnaround, but it limits nothing measurable today except the sign of the curvature, and that only if the observed curvature is that of the whole space.**

The fade follows from recollapse alone; the closure is not needed for it. The last part is at fluid level.

## Weakest step

F04: the continuation is at fluid level, not a potential in the R333 class. In F01 to F03 the premise that carries the result is homogeneity over at least about 1500 Hubble times, through collapse and black holes; it is not fair there. kappa* and K are enclosed by interval arithmetic (check.py); the other digits are quadratures.

## Failed or dropped

- Time bound from rho + p >= 0 alone: it gives only an upper bound on the time between two sizes, since it bounds v from below. The lower bound needs the closure.
- The first time bound, T >= (pi kappa*/2) m eps^(-3/2) from J alone (K = 0.81, or 0.87 with the best multiplier), is correct but not sharp. It was replaced.
