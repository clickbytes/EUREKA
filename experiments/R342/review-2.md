# R342 review 2: O6 wording and roadmap 4

2026-12-24. Reviewer 2. I did not open review.md. I read the notes first, so Part 1 is not a blind derivation. STO lines are from `related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md` (cited as `theory.md:n`).

## Part 1. The O6 wording

**Verdict: WORDING, with one real error in the first sentence. The number and the limits are fair.**

The lines it must fit:

- O6 (`theory.md:57`): "time carried by matter can be seen only where scale is broken differently for different kinds of matter."
- E2 (`theory.md:101`): "A mass varying in space in the same way for every body is, for matter, a metric Ω²g: the matter actions are identical. Only a composition-dependent variation is invisible to every choice of metric (O6)."
- E7 (`theory.md:111`): "every clock ratio drifts as (f_A − f_B) d ln(v/Λ_QCD), so all clock ratios are constant exactly when v/Λ_QCD is frozen."
- E8b (`theory.md:113`): "Cassini (...; value confirmed by search, not read in full): γ − 1 = (2.1 ± 2.3) × 10⁻⁵ at 1σ, so f ≤ 1.25 × 10⁻⁵ at 2σ for the Sun's potential (...). This bounds the universal variation; N2 bounds the composition-dependent one (O6)."
- G3 (`theory.md:85`): "sequestering makes the overall one (m/M_Pl) historical and leaves v/Λ_QCD untouched."

Findings:

1. **ERROR.** "which gravity sees as an extra scalar whose share in the Sun's potential light bounds (E8b)". E8b bounds the share f of the Sun's *static* potential that is universal scale variation (E8, `theory.md:112`). It does not bound every common change. A uniform drift in time is not sourced by the Sun, and E8b says nothing about it. R342 F03 case 1 and F04 need extra premises to connect the two.
2. **GAP.** "A change of scale that is the same for all of them" must say *against the Planck mass*. A change of all scales, Planck mass included, is a change of units (E1 to E1c) and nothing sees it.
3. **GAP.** E7 says "all clock ratios". With m_N/M drifting and v/Λ frozen, an orbit drifts against an atom. So E7 is compatible only if read as "all ratios of matter clocks". The wording should say so. T01 already proposes this.
4. **GAP.** In STO's global form (G1 to G3) the factor λ is one constant for the whole history. It then predicts no local drift of m/M_Pl through λ. STO has not adopted that form. The note must not read as if STO expected a drift.
5. **OK, small.** E2 is stated for variation in space. For time it is the same identity (compare E11), but the text should not quote E2 for more than it says. "Today" should be "averaged over about fifty years of lunar data". Einstein gravity and constant α are used by the fit: α is solved for from clocks (fine), Einstein gravity apart from the drift is a premise and should be named.

Is it empty? As physics, nearly: it restates a known lunar limit, and it says so. As a change to STO it is not empty. STO's "only" needs "among matter", and E8b already shows why: STO itself observes a universal variation with light.

**Replacement text.**

O6 row:

> O6 | Observability: among clocks and bodies made of matter, a change of scale can be seen only where it differs between kinds of matter. | proved in the two-origin model (S1 to S4)

Note below the table:

> A change common to all matter, measured against the Planck mass, is not a change of units. Gravity can see it. Light bending bounds the part that follows the Sun's potential (E8b). Clocks against the lunar orbit bound a uniform drift: if it is slow, linear and unscreened, with constant Yukawas and otherwise Einstein gravity, d ln(m_N/M_Pl)/dt = (−2.5 ± 4.8) × 10⁻¹⁵ per year, averaged over the lunar data. This restates a known lunar limit. STO predicts no such drift. In E7, "all clock ratios" means ratios of matter clocks.

## Part 2. Strategy

### What can still be touched

| STO statement | Touched by | State and evidence |
|---|---|---|
| S2, S3 (one number v/Λ for all matter clocks and free fall) | measurement | **Open, the best one.** A nonzero drift in two clock pairs, or a clock drift and a free-fall signal, must fit the ratios f_A − f_B (`theory.md:68-69`), at fixed α and Yukawas. Today all are null, so nothing is tested yet. |
| N2, N5, N6 (bounds; Th-229) | measurement | Open as **limits on a parameter**. STO predicts no value (R319). See the wording problem below. |
| N12 (1 % shift at recombination) | measurement, nuclear theory | Partly touched: helium disfavours it if the deuteron response is negative (R315). The sign is the open item. |
| O4 / F1, F2 | measurement (top mass, α_s) | Already touched: F2 misses in the SM (D3) and among the residents studied. It is an imported postulate. |
| O5 global, H5, H6, G1 to G3 | measurement, one-sided | An open universe refutes it. A flat result decides nothing (R339, T02). |
| H8 (sharper bound) | proof | Open: one step unchecked (T02). |
| H6 (numerical) | proof | Essentially done by the T02 short proof; only the wording is open. |
| O2 for quantum states | proof | Open in `theory.md`, but see (b): the average is a few lines. |

**Closed or not reachable.** O6 itself as logic (S1 to S4: algebra; no measurement of a composition-dependent change can contradict it). E1 to E11 (identities and known physics; E5 has no feasible observation). "No absolute structure" (`theory.md`: cannot be refuted by a null result). "No duration without matter" in the strong form (fails, R328; STO does not clearly claim it). A law for v/Λ (none found, R319). H11 to H13 (singular ends, no observation).

**A wording problem for option (a).** `theory.md:165` says "A measurement above these numbers, or a recombination shift without the switch-off, ends O6 as stated." O6 as stated allows any composition-dependent change. A detection would *show* what O6 describes, not end it. It could end a bound, or the extra premises of N4. What could end the two-origin model is a detection with the wrong ratios. This should be the first correction in any short text. I rank it above the O6 change in Part 1.

### The four options

**(b) Time in quantum matter.** The main question for expectation values is answered in a few lines. For a conserved, localised T^μν, ∫T^ij d³x = ½ d²/dt² ∫T^00 x^i x^j d³x. This is an operator identity. So ∫(−T) = ⟨H⟩ minus the stress integral, in any state. For bound stationary states the stress term is zero (E6b). For a free packet it gives the m²/E weighting. The anomaly is inside T and changes nothing in the argument, given conservation (standard result, source not opened). What is left, clocks in superpositions of energies, has its own literature (Zych, Pikovski and others; from memory, not searched).

**(c) Space from order alone.** A local scale from the light cones exists where C² ≠ 0: g_C = |C²|^(1/2) g (R327 NOTES, checked for Schwarzschild). It is not the time clocks show, it fails where C = 0 (exactly uniform universes, flat space) and on plane waves. My one search found conformal invariance of the Weyl tensor and nothing that makes it a unit ([example](https://arxiv.org/pdf/2107.07033)). That is not a literature review. STO does not claim space from order; E8c says the causal order depends on the optical geometry, which matter curves. The main question is answered.

**(d) Oscillating drift against lunar data.** Ultralight fields and orbits are studied: Blas, López Nacir and Sibiryakov ([1910.08544](https://arxiv.org/abs/1910.08544), binary pulsars), and later lunar and satellite ranging work ([2504.15334](https://arxiv.org/html/2504.15334v1), [2607.00072](https://arxiv.org/pdf/2607.00072)). Seen as search summaries only. A real bound needs a refit of ranging data, which we do not have. Also, STO's own field in N12 (about 10⁻²⁹ eV) has a period of order ten million years (h/mc²). On lunar time scales it is a linear drift, already covered.

| Criterion | (a) one short text | (b) quantum time | (c) space from order | (d) oscillation |
|---|---|---|---|---|
| Can it fail? | yes, but modestly: a reader can find errors, or find no refutable sentence | hardly | hardly | only with a refit |
| STO's own claim? | yes, all of it | yes (O2, listed open) | no | no |
| Unblocks a decision? | yes: what the author accepts | no | no | no |
| Short paper for an outsider? | a short, checkable note | unlikely new | unlikely | not without data analysis |
| Groundwork | T00, T01, T02, P185 | E6 to E6d | R327 remark | R342 F04 only |

### Recommendation: (a)

**First gate.** Before writing prose, freeze a claim table of at most one page. Each row has: the STO sentence quoted word for word; its status (definition, premise, known theorem, our proof, bound, test); the premises; the observation that would contradict it, or "none"; and the source line. Then a fresh worker, given only the table and STO, tries to break each row. **Gate:** is there at least one sentence, stated with its premises, that a named measurement could contradict? I expect two candidates (the ratios of S2 after a detection; closed space in the global form). So the gate is nearly known. Treat the cold reading as the real test: any row the reader cannot check from its sources fails.

**It can deliver:** one corrected text; a clear list of what is definition, known physics, limit and test; a list of decisions for the author.

**It cannot deliver:** a new prediction, confirmation of STO, novelty, or peer review. An outside physicist must be found by a person. The likely reading is "known physics plus an interpretation, with a one-sided cosmological bet". The text should say that itself. It should also be the last internal step: after it, wait for the author or an outside reader, and add no calculations.
