# R339 review 2 · gate K2 and priority

2026-12-24. Second reviewer. review.md not opened. The order had me read the notes before deriving anything, so this is an attack on a known text, not a blind derivation. F01 to F03 were not re-proved; check.py prints PASS R339.

## Verdict

| Item | Verdict |
|---|---|
| F04, "nothing measurable today except the sign" | Holds for finite data, with the fixes E1 to E3. It says too little about the future and too much about "flat" |
| F05, gate K2 | **K2: no**, with the wording below |
| Priority | No prior bound of this form found. Earlier qualitative statements exist and must be cited |
| Short paper | Not yet. A short note is possible after the items in part 3 |

## 1. Attack on F04

**E1 · ERROR (flat).** R321 F02 says flat data never refute. F04 says the opposite. A measurement can never show that eps is exactly 0; it only raises the bounds on size and lifetime. Replace the paragraph that starts "**What would refute the global form:**" with:

> **What would refute the global form:** a secure measurement that space is open (Omega_K > 0), read as the curvature of the whole space. Flat or open space in a finite history gives J < 0 for any matter, also when the space is compact ([R321](../R321/NOTES.md) F01, with its end condition). This rests on the finite-history premise: an open dust universe that expands for ever has an average of R that tends to 0, and only that premise excludes it. Flat data never refute, they only raise the bounds. The observed patch cannot fix the sign when |Omega_K| is near its local fluctuations (about 1e-5 to 1e-4; Waterhouse and Zibin 2008, Vardanyan et al. 2009, seen as search summaries only). A collapse is not observable in advance, and no finite record tests the size or time bounds.

**E2 · ERROR (the continuation needs w far above 1).** "Just after today the extra part falls to the constant L" is a sudden drop of density. It needs a very large pressure. R333 F04 note 6 does not allow such a result for a conclusion about STO. A stiff fall (w = 1, as a^-6) repairs it: J <= J* still holds at kappa*, and the large-J end still exists, shifted very slightly. Replace "just after today the extra part falls to the constant L of F01, then dust plus L up to a1 = kappa m/eps and back" with:

> just after today the part above the constant L of F01 decays no faster than a^-6 (w <= 1); in the contraction it is held constant (w = -1); a1 is near kappa m/eps

**E3 · GAP (one canonical scalar).** Can any past be continued?
- Field moving at a = 1: V beyond the present field value is free (match V and V'). A steep fall turns the potential energy into motion, which fades as a^-6. In the contraction it grows back, and J diverges logarithmically. With a declared cut a continuation by continuity is plausible (R337 builds one kind, for its own past). It is not proved for every past. Without a cut the field must come to rest at the collapse, which needs a shaped potential (R336, R337).
- Field exactly at rest for the whole past (exact Lambda CDM): with a unique solution (V' Lipschitz) it stays at rest, the universe expands for ever, and the closure fails. So the closure does exclude an eternal constant. No measurement separates this from a very slow field, so there is still no limit on w0 or wa.

Replace "With a canonical scalar, a field exactly at rest is replaced by a slowly moving one, and then the collapse end needs a cut ([R334](../R334/NOTES.md)); this step was not proved." with:

> With one canonical scalar this is not proved. A moving field leads to a logarithmic divergence at the collapse, so a cut or a shaped potential is needed. A field exactly at rest for the whole past (with unique solutions) never leaves rest, and then the closure fails; a very slow field is allowed, and data cannot tell the two apart.

**E4 · GAP (what does follow for dark energy).** A redshift limit does follow, but in the future. At the turnaround, with anything beside dust written as Omega_x, Omega_x = eps/a1^2 - m/a1^3 <= 4 eps^3/(27 m^2) (the maximum is at a1 = 3m/(2 eps); this is the Einstein static value, standard result, source not opened). It needs only recollapse, not the closure. At eps = 0.0031, m = 0.29 this is 5.2e-8, a fall by a factor of at least 1.3e7 from 0.69. Add after the table:

> Dark energy must still fade: at the turnaround everything beside dust is at most 4 eps^3/(27 m^2), about 5e-8 of today's critical density at eps = 0.0031. No latest size for the fall is known. At fluid level (rho + p >= 0, potential allowed to go far below zero) a fall at any large size can be balanced by a fast collapse (sketch by continuity, not proved). So no limit on present w follows.

**WORDING.**
- "at least 0.516" and "at least 0.913" round lower bounds upward. Use "at least 0.5159" and "at least 0.912" in the summary. "at most 1.94" is fine.
- Weakest step: "at least 10^4 Hubble times" is true near eps = 0.001 only. At eps = 0.0031 the bound is about 1500. Replace with "at least about 1500 Hubble times".

**F05 replacement:**

> **K2: no. Within GR, a homogeneous closed bang-to-crunch history and rho + p >= 0, the closure demands a very large and long-lived universe and that dark energy fades before the turnaround, but it limits nothing measurable today except the sign of the curvature, and that only if the observed curvature is that of the whole space.**

## 2. Earlier work

Opened as text (searched and read in parts, not line by line):
- **Avelino, arXiv:1410.4555.** Closed space, one fluid with constant w, numerical iteration, ratios at a_max (analytic at w -> 1 and w -> -1/3). His dust case is the extreme history of F01. I saw no bound over all matter and none in Omega_m/|Omega_K|.
- **Kaloper and Padilla, 1406.0711.** Order of magnitude: Lambda_eff = O(1) rho_age, a_max ~ 1/H_age. They say acceleration must be transient, with a negative potential later and/or closed space. So "dark energy fades" and "closed" are theirs. I saw no lifetime bound from Omega_K.
- **Kaloper and Padilla, 1409.7073.** Linear potential; they say the universe is on the brink of collapse, Omega_k < 0, and that a detailed analysis is warranted.
- **1508.00631.** Numerical, linear potential, no solution found (as in R333 F02).

Searches (web; results read as summaries):
1. "vacuum energy sequestering lower bound on lifetime of the universe spatial curvature Omega_k Kaloper Padilla collapse"
2. "Avelino 2014 vacuum energy sequestering cosmological dynamics arXiv 1410.4555 maximum scale factor curvature matter density"
3. "sequestering cosmology spacetime average of Ricci scalar vanishes closed universe minimal size at turnaround bound a_max Omega_m/Omega_k"
4. "global constraint average curvature cosmological constant problem prediction universe must recollapse, curvature bound lifetime Barrow Shaw"
5. "Kaloper Padilla sequestering universe will collapse old and big lower bound age Omega_k prediction w = -1 transient"
6. "closed universe quintessence recollapse lower limit on maximum scale factor theorem null energy condition ... Omega_m/|Omega_k|"

No search showed lifetime >= const Omega_m/|Omega_K|^(3/2) or a_max >= const Omega_m/|Omega_K| as a theorem. a_max proportional to Omega_m/|Omega_K| for closed dust is textbook. Citations of these papers were not walked through. This does not show novelty.

Add to sources.md: the four papers above, the six searches, and remove "not opened" for Avelino.

## 3. Short paper

**What could carry it.** The extremal theorem: under rho + p >= dust, a_max and lifetime have best lower bounds, reached by Avelino's dust history. A consequence to state and check: F03 gives at least about 22 000 Gyr for |Omega_K| <= 0.0031. A collapse "soon", as in 1409.7073, then appears incompatible with their own closure in the homogeneous case (their scalar obeys rho + p >= 0). Check their conventions and cut before saying so.

**First referee objection.** Homogeneity over more than a thousand Hubble times and through the collapse, when black holes and structure dominate. The bound is about a regime where the model is not credible. R338 is only partial; say whether F01 survives its black hole model.

**Missing.**
- A statement as a theorem about Kaloper-Padilla sequestering, with STO as a side remark.
- Interval bounds (or an analytic bracket) for kappa*, K and 1.68554.
- F01 with swallowed matter, or a plain statement that it is open.
- A potential-level continuation, or F04 labelled "fluid level" in the sentence itself.
- A citation walk from the three sequestering papers.
- A reading by a cosmologist from outside (box E2).

**Weakest step of this review.** E2 and E4 rest on continuity sketches, not proofs.
