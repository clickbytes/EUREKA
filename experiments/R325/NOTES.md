# R325 · A small closed curvature and the time that remains

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). The global closure (O5) is not adopted by the STO author; everything is conditional on it. Homogeneous universe only. No novelty claim. Reserved: E-280.

**Plain summary.** In a universe assumed the same everywhere, if the global closure holds and space is only slightly closed, the universe cannot reach an allowed end soon. The closure limits an average over the whole history: the square of da/dt (in units of H0, weighted by a) cannot exceed the small curvature. Today's value is far above that, so a very long slow stage must follow. If the closed curvature is at most 0.001, the remaining time is at least about 2900 billion years. The data do not show that space is closed. If it is flat or open, the premises fail; this does not mean that the time is infinite. No finite record can test the time bound.

## Premises

- R321 P1-P4: global closure, finite 4-volume, homogeneous FRW, continuous a³H, -[a³H] >= 0 over the ends. Closed space, k = eps H0², eps = -Omega_K > 0.
- Past: flat LCDM, Omega_m = 0.315, Omega_r = 9.2e-5, taken as measured (a proxy; the curvature term in the past E(a) is neglected, and a fading energy would change c and tau slightly). a³H -> 0 at the bang.
- a0 = 1, s = H0 t, a' = da/ds.

## F01 · Inequality (holds)

R321: eps ∫all a ds = ∫all a a'² ds - [a² a']. The end term helps, so

  **∫all a (eps - a'²) ds >= 0.**

So the a-weighted mean of a'² over the whole history is at most eps. Dropping a'² >= 0 in the future and keeping the past:

  eps ∫all a ds >= ∫past a a'² ds = ∫0^1 a² E da =: c = 0.48325, so **∫all a dt >= c/(eps H0)**.

## F02 · Time and size (holds)

Split at today. tau = H0 ∫past a dt = ∫0^1 da/E(a) = 0.52723, and c' = c - eps tau.

  **∫fut a (eps - a'²) ds >= c'**   (exact; this keeps the whole future part).

Consequences, for c' > 0, T the remaining proper time in units 1/H0, a_m the future supremum of a (it need not be attained):

1. a_m T >= c'/eps. No premise on the future rate.
2. a_m alone: only a_m >= 1. A universe hovering near a = 1 long enough satisfies the average. No premise-free size bound beyond the trivial one.
3. **T alone needs no rate premise.** Cauchy-Schwarz: ∫fut a a'² ds = (4/9)∫((a^{3/2})')² ds >= (4/9) V²/T, with V >= a_m^{3/2} - 1 (V >= 2 a_m^{3/2} - 1 if it ends in a crunch). So eps a_m T >= c' + 4V²/(9T). Large a_m costs speed, small a_m costs time.
4. **Sharp form.** With y = a^{3/2} the functional ∫(eps y^{2/3} - 4y'²/9) ds is concave, so its stationary path is the maximum. That path is a cycloid, a = (a_m/2)(1 - cos eta), ds = a d eta/sqrt(eps), starting at a = 1: cos eta0 = 1 - 2/a_m. It ends at eta = pi (any allowed end) or 2 pi (crunch). The minimum T solves

  sqrt(eps) (a_m²/2) [eta/2 + sin 2eta/4 - sin eta] from eta0 to eta_end = c',
  T >= (a_m/(2 sqrt(eps))) [eta - sin eta] from eta0 to eta_end.

  As eps -> 0 the least time behaves as **T_min ~ sqrt(pi c) eps^(-3/4)/H0** (any end), sqrt(2 pi c) eps^(-3/4)/H0 (crunch). At finite eps T_min is lower (by 9 % at eps = 0.001, any end); use the table. The a_m of this path is the optimiser, not a bound on the size.

The infimum is over continuous a(t); the path does not match today's speed, but a short turn costs arbitrarily little in this relaxation. So it is a lower bound, sharp kinematically, not a solution of given matter.

### The rate premise asked for in the task

H <= H0 does **not** follow from rho + p >= 0 with k > 0: closed de Sitter has H² = H0²(1 + eps - eps/a²) > H0² for a > 1. What follows, during uninterrupted expansion from today, is H² <= H0²(1 + eps) (rho does not increase). After a contraction and a bounce rho can be larger, so this is a premise. With H <= h H0 for all the future: T >= ln(1 + h c'/eps)/h. It is correct but far weaker (90 against 2900 Gyr at eps = 0.001), because it ignores that such fast growth is charged by the a'² term. It is not needed.

## F03 · Numbers

Curvature rows are from the R321 table (opened there). H0 = 67.4 (1/H0 = 14.507 Gyr) and Omega_m = 0.315 are not re-opened here. Upper limits on eps are Gaussian arithmetic of ours, not published limits. "95 %" is one-sided: eps = 1.645 sigma - mu. "Closed-only" is the 95 % limit of the Gaussian cut to closed space. T is the sharp any-end bound.

| Data | eps (95 %) | T >= Gyr | eps (3 sigma) | T >= Gyr | eps (closed-only 95 %) | T >= Gyr |
|---|---|---|---|---|---|---|
| Planck+lensing | 0.0213 | 238 | 0.0301 | 176 | 0.0215 | 237 |
| Planck+lensing+BAO | 0.0024 | 1441 | 0.0050 | 805 | 0.0033 | 1128 |
| DESI DR2+CMB, LCDM+K | none (open) | - | 0.0010 | 2904 | 0.0011 | 2641 |
| w0wa, Pantheon+ | 0.0010 | 2820 | 0.0028 | 1285 | 0.0019 | 1731 |
| w0wa, Union3 | 0.0015 | 2069 | 0.0033 | 1126 | 0.0022 | 1567 |
| w0wa, DESY5 | 0.0013 | 2310 | 0.0031 | 1184 | 0.0021 | 1631 |

Round eps: 0.01 gives 454 Gyr (crunch 677); 0.001 gives 2904 Gyr (crunch 4180), and ∫fut a dt >= 7.0e3 Gyr; 0.0001 gives 17000 Gyr (crunch 24500). The limit at a given eps is a statement "if eps is at most this". Data that exclude closed space at some level give no bound of their own; they disfavour the premise set. The w0wa rows use a past that is not the flat LCDM proxy, and the CPL fits are not fits of the closure model (R321). The DESI+CMB LCDM rows condition on closed space although that fit puts only about 2 % of its Gaussian weight there.

## F04 · Without the closure

No lower limit follows from these premises. With rho + p >= 0 alone, the expansion may slow hard (Hdot can be very negative) and a fading field with a negative potential can bring a crunch soon; there is no average to satisfy. A chosen dark-energy model can of course give its own limit (constant Lambda: no end). The closure adds one global condition that charges fast expansion or contraction against curvature. No explicit short-lived model was built or solved here.

## F05 · Verdict

**Not testable by a finite record.** The bound concerns time that has not passed. Observing for any finite time cannot show that the universe ends before 10³ Gyr unless it ends, and nothing predicts when the deficit must be made up. What data can do is move eps, which moves the bound; a secure open curvature removes the premises (R321), not the bound alone.

**Relation to Kaloper and Padilla.** Their discussion after eq. (47) says a large old universe requires k = 1. This note reads the same identity the other way: small closed k requires a large a·T, and long life. In substance it is a quantitative form of their "large and old", with the end term's sign fixed. We made no literature search beyond what R321 opened.

**Next question (not examined).** R321 opened Kaloper-Padilla "The End" (1409.7073), where a linear potential brings collapse. Under the present premises and a small eps, such a collapse cannot come before the times above, which would restrict the slope. Whether that paper's premises match was not checked. "Not testable" refers to the time bound, not to every chosen potential.

## Weakest step

Homogeneity, applied over thousands of billions of years with collapse and black holes (R324 gives only the sign, not this bound, and was not extended). Next: the end condition and finite volume, which concern unknown physics. The numbers also rest on a LCDM proxy for the past.

## Failed or dropped

- A bound using H <= H0: premise not derivable; kept above as the weak form.
- A premise-free lower limit on a_max alone: does not exist in this relaxation.

## Corrections

2026-12-24, after [review.md](review.md), fixes 1-7.

1. The small-eps expressions were written as "T >="; they are asymptotes above the sharp bound at finite eps, not bounds.
2. The formula for tau read ∫0^1 a da/E; it is ∫0^1 da/E. Value and code were right.
3. Plain summary replaced: squared speed, homogeneity, flat or open case.
4. Stated the meaning of the DESI LCDM eps limits and the status of the CPL fits.
5. a_m is a supremum.
6. check.py: duplicate tau line removed; the de Sitter assert is labelled as arithmetic only. Concavity and optimality remain argued, not computed.
7. Recorded the linear-potential collapse as the next question.
