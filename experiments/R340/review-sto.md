# R340 · Second review of what will be told to the author of STO

2026-12-24. Second reviewer. Read: R333 F01 and F04 with its note; NOTES.md of R334 to R339 (R339 as it stood during this review; its author was still editing); STO docs/decision-o5.md and the cited rows and lines of docs/theory.md at the pinned checkout. No review file was opened. I rechecked by hand only. I did not rerun any check.py or quadrature. kappa*, K and the R336 history were not rechecked.

## 1. Recheck of R337 and R338

### R337, existence of L below the critical value, with a cut: OK under its premises

- On the floor a^3 u is constant, so a'^2 = C/(3a) + R/(3a^2) + K^2/a^4 + L a^2/3 - k. Correct. It is strictly convex for L >= 0. The field keeps moving forward in the collapse, so it stays on the floor.
- As L rises to the double zero, the time near a_c grows like ln(1/(L_c - L)), and the integrand a(k - a'^2) tends to a_c k > 0. So J goes to plus infinity. With J(0) < 0 and continuity in L there is a root. Correct.
- Dust estimate rechecked: per e-fold of 1 - L/L_c, J grows by sqrt(k) a_c^2, about 7e3 at k = 0.001.
- The premises carry weight: flat floor exactly, P_bang = 0, the history exists and depends continuously on L up to L_c, the floor is reached before a turn, J(0) < 0, homogeneity. J(0) > 0 needs L < 0 and is outside the proposition.

### R337, dependence on the cut: OK

- Raising the cut lowers J(0) by (K/6) ln of the ratio of cuts. With K = 871, from 1e60 to 6e122 this is about 2.1e4. The table gives -20778 to -41762. It agrees.
- The roots agree too: 1 - L/L_c should fall by a factor near 20; the table has 0.020 to 0.0010.
- **WORDING.** Say what depends on the cut. L stays below L_c, about 4.5e-9 H0^2, and no observation today sees it. The length of the future grows like ln(cut) without limit. The limit L = L_c is cut-free but is not a finite history.

### R338, the sign: OK

The uniform a(t) counts all dust for all time in the integral of R. The true integral lacks the part of matter already at a singularity: 6 J - 3 Omega_m b T = 0 (per comoving volume). So J = +b Omega_m T/2. It is the harder direction. The vacuole flux 12 pi G M = (3/2) kappa M also agrees.

### R338, the open decision: OK, one addition (my reading, not checked further)

If each singularity counts as a point mass for all later time, the term is that of dust again and b drops out. This is a second open decision, separate from global against local. STO C3 reads Lambda as the total Compton phase of matter. Phase is counted along a worldline, and the worldline ends at the singularity. So STO's own reading leans to "it stops counting". STO does not say so, and quantum fate is unknown.

## 2. Global or local O5

Gate K2: within GR, a uniform closed bang-to-crunch history and rho + p >= 0, nothing measurable today is limited except the sign of the curvature.

**For the global form**

1. Only it makes O5 say something that could be false. A secure open universe would end it.
2. It survives these tests. The straight-line potential fails, but a history that closes and matches today can be written down (R336).
3. It returns the constant: a constant vacuum energy drops out and the closure fixes the rest (the radiative side is imported).
4. It has definite consequences: closed space, a1 >= 0.516 Omega_m/k, a very long life, fading dark energy (premises of R339).
5. No proved result is lost by adopting it. Data with free dark energy do not refute it.

**For the local form**

1. It is GR plus cancellation. It needs no closed space, no collapse, no cut and no rule for singularities.
2. The one present test of the global form is one-sided. Flat data can never refute it. The observed patch cannot fix the sign once |Omega_K| is near local fluctuations.
3. The other consequences lie more than a thousand Hubble times ahead. The fading of dark energy follows from recollapse alone.
4. No natural model exists. R336 is read off from the history. R337 moves the small number to a potential step; the count of small numbers is not lowered.
5. With a moving field at an end the history length depends on the cut. By STO's own change 5 that is not objective.
6. A new undecided rule appears (singularities), and homogeneity through black holes and collapse is not shown.
7. With constant dark energy the curvature data lean open (2.1 sigma, as quoted in STO, not reopened by me). With free dark energy they are within 1 sigma of flat, on the open side.

**Strongest honest recommendation.** These runs neither support nor refute the global form. They give no new reason to adopt it. State the theory so that its baseline is the local form (nothing in it can be lost), and carry the global form as a named, optional bet with exactly one test available today: the whole space is not open. If the author wants O5 to have content beyond GR, only the global form gives it, and choosing it for that reason is legitimate; it is then a choice of principle, not a result of data. This differs from decision-o5.md, which recommends the global form as the main statement. Its first reason holds, but much more narrowly than it reads.

## 3. STO sentences

| Item | Verdict | Words or reason |
|---|---|---|
| O5 (theory.md:56) | untouched | Sequestering stays imported. |
| H5 | untouched | The exact ratio stands. The broader exclusion is below. |
| H6 | sharpened | The exclusion of open space needs no numerics (identity below). The ratio "above 2" stays numerical. |
| H7 | untouched | Consistent with R337: a positive L there comes from a stiff field plus the cut logarithm, with a small share at turnaround. "At turnaround large" should not be read as covering w = 1, where the cut matters. |
| H8 | sharpened | Holds as stated, but very weakly. From R339 F01 (uniform space, rho+p >= dust, only dust and a constant left at the turn), Lambda_res/3 lies between -3.53 k^3/m^2 and +0.148 k^3/m^2. At k = 0.0031, m = 0.29 this is below about 2e-4 per cent of the observed Lambda, not 0.42 per cent. **My own step, not reviewed by anyone; check before telling.** |
| H9 | untouched | Superseded already. |
| H10 | untouched | The scalar there still does not match today. R337 gives a second mechanism of the same kind. |
| H11 | sharpened | Proved for the flat-floor class: root below the edge and tending to it. Add: "The bound does not depend on the cut; the length of the history does, and grows like ln of the cut." |
| H12 | needs a rider | Bounces were not tested. Add (R333 observation, not tested): "In the modified equations <R> = 0 and Lambda = kappa<T>/4 are different conditions; the second is meant here." The author must say whether that is what is meant. |
| H13 | untouched | R336 and R337 ask for a start exactly at rest, which agrees. |

**The known point, theory.md:185.** The sentence is true but its cited rows cover only flat space (constant w) and open dust. Words:

> **Space must be closed (H5, H6).** In a uniform universe no finite history that starts expanding, ends contracting and satisfies the closure can be flat or open, for any matter: ∫a³R dt = 6[∫a(k − ȧ²) dt + a²ȧ at the ends] < 0 when k ≤ 0 (the integral taken with the stated ends or cuts). H5 gives the exact ratio for flat constant-w fluids, H6 the numerical value for open dust.

I checked the identity: d(a²ȧ)/dt + a(k − ȧ²) = a²ä + aȧ² + ak. Each term on the left is <= 0 as stated, and the integrand is not identically zero.

**Other wording changes in theory.md**

- :185 and :195: replace "flat or open" / "Ω_K ≥ 0" as a refuting measurement by "a secure measurement that the whole space is open (Ω_K > 0); a flat value can only be approached".
- :42 and :184: "negative for fluids" becomes "negative for fluids with p ≤ ρ/3".
- :196: "No model of today's acceleration..." becomes "No natural model of today's acceleration that satisfies the global version has been found. A history with one ordinary scalar field that satisfies it and matches today can be written down, but its potential is read off from that history (EUREKA R336). A straight-line potential cannot do it (R335; Ferreira and Avelino 2015 first)."
- :195 and :184, "a dark energy still constant when the expansion stops": true as logic, but add "this cannot be observed at any finite time".

**decision-o5.md, the table**

| Row | Verdict | Words or reason |
|---|---|---|
| What it is; Relation to GR | untouched | |
| The universe | sharpened | Add: "in a uniform model with no phantom matter, at least 0.516 Ω_m/|Ω_K| times today's size, and a life of at least 0.91 Ω_m |Ω_K|^(-3/2) Hubble times (lifetime: uncut or very deep cuts)". |
| Today's acceleration | sharpened | Fading follows from recollapse with ρ+p ≥ 0; no date for it is known. |
| Sign of the constant part | needs change | "negative for fluids with p ≤ ρ/3; with a moving scalar it can be zero or positive, and then depends on the potential and the cut". |
| Singular ends | needs change | Add: "the length of the history depends on the cut; whether matter in a black hole singularity keeps counting is undecided". |
| Refuted by | needs change | "Testable now: the whole space measured open (Ω_K > 0) beyond errors. In principle only: dark energy constant for good, or no recollapse." |
| Status of O5 | needs change | "a prediction with one present-day test, the sign of the curvature". |
| Results that count as predictions | untouched | The labels stand; most are not observable. |

**decision-o5.md, text outside the table**

- "Both are open to measurement now (Ω_K, w(z))": **doubtful**. Replace by: "Only the first is open to measurement now. Today's w(z) does not test the second: the closure and recollapse allow the change to come later (argument by continuity at fluid level, EUREKA R339 F04)."
- "the w(z) data lean toward the transient": add "they are compatible with it; they do not test it".
- "a negative constant plus fields with w ≥ −1": it is one minimal version, not the only global one. In "If any of the fits needs open space or a crossing, the global form loses", a crossing hits the premise w ≥ −1, not the closure: say "this version of the global form loses".
- Recommendation, reason 1: "Only the global form makes O5 refutable; today the one test is the sign of the curvature."

## 4. A paragraph for the author

We tested the global form of O5 in a uniform universe with ordinary matter and one scalar field. It was not refuted. If you also assume no phantom matter, it asks for a closed universe that grows far beyond today's size and lives for at least tens of thousands of billions of years, with today's dark energy fading at some unknown later time. None of that can be checked now. The one thing that can is the sign of the spatial curvature, and only as "not open": a flat result will never decide it. A history that satisfies the closure and fits today exists, but we built it backwards from the answer; no natural potential predicts it, and the fine-tuning problem is moved rather than solved. Two things are still yours to decide: global or local, and whether matter that falls into a black hole singularity keeps counting in the average. We have assumed uniformity through black holes and the final collapse without showing it. So the fair message is: the global form is possible, not supported. Choose it if you want O5 to stake something beyond general relativity, knowing the stake that can be checked today is one sign.
