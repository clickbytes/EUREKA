# R350 · second review: texts for C1-C4 and C6-C11

2026-12-25. Reviewer 2. C5 not reviewed. I did not derive first: I read the plan, notes and patch, then the cited run notes and STO at `27f8d868` (read only) with `common.patch`, `local.patch` and `choices.patch` applied in that order (all three apply). Cited papers were not reopened; numbers were checked against the EUREKA notes. STO tests were not rerun.

## Verdicts

| Choice | Verdict |
|---|---|
| C1 | OK (optional wording) |
| C2 | WORDING |
| C3 | ERROR: one claim is false and a pronoun now points to the wrong thing |
| C4 | OK |
| C6 | GAP: missing conditions and reading depth |
| C7 | ERROR: one old statement left unpatched; GAP in the standing cell |
| C8 | GAP: one premise, and the Rules sentence (G1) |
| C9 | OK (no text; LIST-PL says "Nie") |
| C10 | ERROR if the thorium sentence of R352 is added as written (contradicts N6); merged text below |
| C11 | GAP: attribution, and the Rules sentence (G1) |

## G1 · ERROR (C8, C11): a sentence that stays is contradicted

The last section of `docs/theory.md` says: "A number in these chapters comes from a proposition in `proofs/`; the suite checks the ones quoted in prose." The C8 number (-2.5 ± 4.8) and the C11 number 0.24 % come from no proposition in `proofs/`. This meets the plan's "fails if". Add to the patch:

- Old: "A number in these chapters comes from a proposition in `proofs/`; the suite checks the ones quoted in prose."
- New: "A number in these chapters comes from a proposition in `proofs/`, or is quoted with its source when it comes from outside this repository; the suite checks the ones from `proofs/` that are quoted in prose."

## C1 · OK

Matches LIST-PL, consistent with `local.patch`. No number. Optional: in all three places "with one optional hypothesis" can be read as part of "put together"; "plus one optional hypothesis that can be left out" is closer to the Polish "plus jedna hipoteza".

## C2 · WORDING

Matches the promise and O3's standing cell. A running coupling does not "include" a scale. New cell:

"Scale is broken by the masses written into the equations (made from the Higgs value v), and by the way coupling strengths change with energy (β-functions), which is where the strong scale Λ_QCD comes from."

## C3 · ERROR

1. "Here the rule is applied to ratios of mass scales only" is not true. Yukawa couplings are ratios of masses to v, and the model holds them fixed (E7: "fixed α and Yukawa couplings"). The rule is applied only to the two ratios of F3. Naming α alone also understates the open point.
2. The new sentences sit before "Its observable consequence is O6", so "Its" now reads as α.
3. "The ratio left absolute is v/Λ_QCD" stays. It must be read as "of the two ratios of F3", as G3 already says.

On the principle: the text does not create a contradiction. The tension between "no absolute structure except the causal class" and fixed pure numbers is already there. Saying it is open is honest, once the scope is stated correctly.

Exact text. Do not insert after "The rule asks that they be fields." Instead:

- Old: "The ratio left absolute is v/Λ_QCD, the one O6 bounds."
- New: "Of the two ratios of F3, the one left absolute is v/Λ_QCD, the one O6 bounds. Here the rule is applied only to those two ratios of mass scales. The model also holds fixed pure numbers, among them the fine-structure constant α and the Yukawa couplings (N1); whether the rule should make them fields too is open."

## C4 · OK

"Not decided", as promised. Traceable to E-293 and E-299. Compatible with P1 (proper time ends at the singularity) and with the uniform-universe results H1 to H10. No change.

## C6 · GAP

Numbers agree with R309 F04/F05 (4.2e-7; 4e-9; second solution about 1e-8) and R315 F05 (-3.5e-3, +7e-3, k_d ≤ -0.41). Two gaps. The Polish list promises the assumptions, and the helium row lacks most of them. The table's sources are what STO read ("[abstract]", "read in full"), so "passages read" must say who read them.

Replacement rows:

"| methanol absorption in one galaxy, z = 0.89 | < 4.2 × 10⁻⁷ in total (2σ; one sight line) | Kanekar et al., arXiv:1412.7757 |"

"| ¹⁴⁹Sm resonance in the Oklo reactor, 1.8 billion years ago | < 4 × 10⁻⁹ in total (2σ), if the shift does not oscillate, counting u and d quarks only (no strange-quark term) and taking the solution with no shift (another allows about 1 × 10⁻⁸) | Flambaum and Wiringa 2008, arXiv:0807.4943 (passages read in EUREKA R309, outside this repository) |"

"| primordial helium, nucleosynthesis | between −3.5 × 10⁻³ and +7 × 10⁻³ (about 2σ), if the deuteron binding in units of Λ falls as the quark mass rises (d ln(B_D/Λ)/d ln(m_q/Λ) ≤ −0.41), with α, the Yukawa couplings, G_N Λ², the baryon-to-photon ratio and three neutrino species held fixed and the strange quark left out; one 2024 calculation still allows 1 %. N12 quotes other windows, on δv/v with other premises | EUREKA R315 (E-270), outside this repository, from the matrix of Dent, Stern and Wetterich 2007, arXiv:0705.0696, and deuteron calculations (passages read there) |"

Caveat (iii) as patched is right.

## C7 · ERROR and GAP

1. ERROR. `docs/theory-space.md` line 33 still says "so the foundation O4 (λ = β_λ = 0 at M_Pl) can stand only". It states the old postulate. The notes say only that "what F2 means" was left there. Add:
   - Old: "the foundation O4 (λ = β_λ = 0 at M_Pl)"
   - New: "the foundation O4 (λ and β_λ close to zero at M_Pl)"
2. GAP. LIST-PL says the other readings fit "similarly, though not ideally". The cell omits this (E-300: about 2 standard deviations). Replacement standing cell:

"**postulate.** The exact form is known from Shaposhnikov and Wetterich 2009; with no unknown particles it disagrees with today's data (D3). Weaker forms are about 2 standard deviations off (EUREKA R345, outside this repository). With new particles the exact form can be met in principle (D4, L11)"

Not an error, but the author should know: "close to zero" has no tolerance. "F2 cannot" and "miss F2 by 7 σ_β" (What the proofs change, L7, README) stay true of the exact F2 = 0 only.

## C8 · GAP

Numbers agree: R341 G1 (-5.0 ± 9.6)e-15 and R342 F02 (-2.5 ± 4.8)e-15 (E-297). The step from Ġ/G to m_N/M_Pl also uses the atomic-clock limits on α and m_p/m_e (the Moon is timed against caesium). Replace the fourth sentence of the added text:

"In this model, with Einstein gravity, a constant Planck mass, uniform linear drifts, fixed Yukawa couplings, the Sun, Earth and Moon changing mass like the nucleon, and the atomic-clock limits on the other two drifts, that is d ln(m_N/M_Pl)/dt = (−2.5 ± 4.8) × 10⁻¹⁵ per year (EUREKA R342, outside this repository)."

R342 did not verify how the lunar fit treats the Sun's mass loss (estimated at about a tenth of the error). Acceptable unprinted; keep it in the reason against.

## C10 · merged text (four sentences)

R350 is right on structure. R352 rightly adds the nuclear sensitivities, the scope sentence and the thorium warning. But "tests nothing while the sign and size of its nuclear sensitivity are not established" contradicts what stays: N6, the falsifier table and "What the proofs change" give K_q = −1.19 × 10⁴ as known. That wording may go in only together with R352's correction A26. The text below does not depend on it.

"**What would count against the two-origin model.** A set of measured clock drifts and limits, at least one of them a detected drift, that no single drift of ln(v/Λ_QCD) explains with the log-slopes of E7 and each clock's calculated nuclear sensitivities, or a set of free-fall differences that no single gradient of ln(v/Λ_QCD) explains with the differences of S2 and S3. A drift of α larger than the small induced one of N1 would count against the premise that α is fixed. One drift by itself tests nothing, since one value of the drift of ln(v/Λ_QCD) can always fit it. This tests the known assumption that only v/Λ_QCD moves, not anything particular to this theory."

LIST-PL's condition (a drift must first be detected) is kept. The older bullet "This is the refutable core" can stay.

## C11 · GAP

0.24 % follows from R348 F02: 43α/54π = 1.85e-3, divided by 7/9 = 2.38e-3 (E-303). N1's figure is 1.9e-3, so "it is" is slightly too strong. The number and the tuning estimate are EUREKA's, not the 2008 paper's, and the tuning estimate is a naturalness argument, not a loop calculation. Replacement:

"**Example for N1, not part of this theory.** A light scalar coupled to the Higgs mass term (Piazza and Pospelov 2010, arXiv:1003.2313) gives the two-origin model up to a shift of α of about 0.24 % of that of v/Λ_QCD (derived in EUREKA R348, outside this repository, from the relations of Dent, Stern and Wetterich 2008, arXiv:0808.0702; this agrees with N1's estimate of about 0.19 % of the change of v). A scalar coupled to gluons gives a shift of similar size and opposite sign. For the Higgs-coupled case an order-of-magnitude naturalness estimate in the same work says that a drift visible to present clocks needs fine-tuning."

## Weakest step of this review

C3 and G1 rest on my reading of STO's wording. The search for contradicted sentences was by grep and by reading `theory.md`, parts of `bridges.md` and the listed lines; figures, `plan.md` (a work log) and `proofs/` were not checked.
