# R325 review (independent; derived before reading NOTES.md and check.py)

**Result: the bounds and the table are correct. Fixes 1-3 are needed; 4-7 are advised.**

## Reproduced

- k∫a dt = ∫a³H² dt - [a³H] and -[a³H] >= 0 give ∫a (eps - a'²) ds >= 0.
- y = a^{3/2}: a a'² = (4/9) y'². The functional is concave. The first integral a'² = eps (a_m - a)/a is the cycloid. Free end: y' = 0 (eta = pi); zero end: y = 0 (eta = 2 pi). Every allowed end lies in the free-end class. The maximum grows with the duration (one can wait at the maximum), so the least duration is well defined.
- Dropping the initial slope a' = 1 enlarges the class of paths. The least time can only fall, so the bound stays valid.
- c = 0.48325, tau = 0.52723, 1/H0 = 14.507 Gyr. A separate first-integral quadrature gives 454 / 2904 / 17207 Gyr (crunch 677 / 4180 / 24500) at eps = 0.01 / 0.001 / 0.0001.
- T / [sqrt(pi c) eps^{-3/4}] = 0.804, 0.914, 0.963, 0.993, 0.999 for eps = 1e-2, 1e-3, 1e-4, 1e-6, 1e-8. The crunch ratios tend to 1 likewise.
- One-sided 95 % (eps = 1.645 sigma - mu), 3 sigma and the truncated-Gaussian cut match the R321 data and the replay (PASS). The NOTES table matches the output.

## Fixes

1. **The small-eps expressions are not bounds at finite eps.** They lie above the sharp bound (about 3180 against 2904 Gyr at eps = 0.001), so "T >=" is false there. Replace the sentence in F02.4 by: "As eps -> 0 the least time behaves as T_min ~ sqrt(pi c) eps^(-3/4)/H0 (any end), sqrt(2 pi c) eps^(-3/4)/H0 (crunch). At finite eps T_min is lower (by 9 % at eps = 0.001, any end); use the table."
2. **Formula for tau in F02.** "∫0^1 a da/E(a)" (which is 0.357) must read "∫0^1 da/E(a)". The value and the code are right.
3. **Plain summary.** The average is of the squared speed; "homogeneous" is missing; zero or open curvature is not mentioned. Replace with:
   "In a universe assumed the same everywhere, if the global closure holds and space is only slightly closed, the universe cannot reach an allowed end soon. The closure limits an average over the whole history: the square of da/dt (in units of H0, weighted by a) cannot exceed the small curvature. Today's value is far above that, so a very long slow stage must follow. If the closed curvature is at most 0.001, the remaining time is at least about 2900 billion years. The data do not show that space is closed. If it is flat or open, the premises fail; this does not mean that the time is infinite. No finite record can test the time bound."
4. **F03, meaning of eps limits.** Add: "The DESI+CMB LCDM rows condition on closed space although that fit puts only about 2 % of its Gaussian weight there." Also say that the CPL fits are not fits of the closure model (R321), beyond using a different past.
5. **F01/F02 wording.** "a_m" should be called the future supremum of a (it need not be attained).
6. **check.py.** The duplicate first `taup` line can go (its `if a else 0` guard is unused). The closed de Sitter assert is arithmetic only, not a test of the dynamics. Concavity and optimality are argued, not computed; RUN-001 already says so.
7. **F04/F05.** R321 opened Kaloper-Padilla "The End" (1409.7073), where a linear potential brings collapse. Under the present premises and a small eps, such a collapse cannot come before the times above, which would restrict the slope. This was not examined here (nor whether that paper's premises match). Record it as the next question; "not testable" refers to the time bound, not to every chosen potential.

## Verdict per target

- F01: holds.
- F02: holds (sharp as a kinematic relaxation), after fixes 1 and 2.
- F03: holds as our Gaussian arithmetic; fix 4. H0 and Omega_m are not re-opened, as stated.
- F04: acceptable as "argued, not built". It is not a proof that ordinary physics allows an early end for this data.
- F05: holds for the time bound.

**Accepted sentences.** "In a homogeneous universe obeying the global closure, with today's closed curvature at most 0.001 and the stated LCDM past, an allowed end is at least about 2900 billion years away. This rests on premises that data have not established, and no finite record can test it."

**Weakest step.** Carrying homogeneity over thousands of billions of years: with shear and collapse the average inequality is not shown to hold in this form. After that, the LCDM proxy for the past.
