# R458 notes: the strange quark's share

E-413 · 2026-12-25 · [Plan](PLAN.md) · [check](check.py). Published numbers only. No new physics or novelty claim. Not reviewed. **Reviewed once ([R464](../R464/review.md)); corrections at the end.**

## Verdict

- **Proton share.** With all three light quarks following v, f_p = 0.093 (FLAG 2+1) to 0.109 (FLAG 2+1+1), with a 1σ envelope of about 0.085 to 0.12. One recent direct lattice result (Mainz 23) gives 0.077. The strange part alone is about 0.03 to 0.06 and positive.
- **N5.** 1.09 to 1.11 × 10⁻¹⁶ per year (envelope 1.08 to 1.12; Mainz alone 1.07). The range already in the ledger (R453, row 20) stands.
- **Oklo.** Neither the sign nor the size of the strange term can be fixed from the print read here. **The plan's "fails if" applies to Oklo: nothing more precise than what R438 holds was found.**

## Convention

The audited convention counts c, b, t **inside Λ** (the three-flavour scale): Λ₃ ∝ (m_c m_b m_t)^(2/27), d ln Λ/d ln v = 2/9, u = (7/9) Δ ln v ([R348](../R348/NOTES.md), [R438](../R438/NOTES.md)). So f_p = (σ_πN + σ_s)/m_N only. The heavy quarks' 0.2 of the nucleon mass (BMW: 0.212) must not be added again.

## Sigma terms (MeV)

| Source | σ_πN | σ_s | Method | Read |
|---|---|---|---|---|
| FLAG 2024, arXiv:2411.04268, N_f = 2+1 | 42.2(2.4) | 44.9(6.4) | average, Eqs. 445, 447 | part: Sec. 10.4.2–10.4.4, Tables 3, 71, 72 |
| FLAG 2024, N_f = 2+1+1 | 60.9(6.5) | 41.0(8.8) | average, Eqs. 444, 446 | same |
| Mainz 23, arXiv:2303.08741 | 43.7(3.6) | 28.6(9.3) | direct | part: abstract, introduction; also as described in FLAG |
| RQCD 22/23, arXiv:2211.03744 | 43.9(4.7) | 16 +58/−68 | Feynman–Hellmann | part: abstract, Eq. 6.15; σ_s as tabulated by FLAG (Table 72) |
| BMW 20, arXiv:2007.03319 | 37.4 (0.0398(32)(44) m_N) | 54.2 (0.0577(46)(33) m_N) | Feynman–Hellmann; preprint, not averaged by FLAG | part: main text, Table 1 |
| Gupta et al., arXiv:2105.12095 | 59.6(7.4) with Nπ, Nππ states; 41.9(4.9) standard fit | – | direct | part: abstract and result passage |
| Hoferichter et al., arXiv:1506.04142 | 59.1(3.5) | – | πN data, Roy–Steiner | part: abstract, Eq. 21 |
| Hoferichter et al., arXiv:2305.07045 | 59.0(3.5); minus 3.1(5) to compare with lattice (isospin convention), i.e. 55.9 | – | pionic atoms | part: abstract |

**Puzzle.** Phenomenology (59) against most lattice results (about 42). The isospin convention removes 3.1 MeV. FLAG says excited-state control is still an issue: the 2+1+1 average is dominated by one analysis that gives about 42 without its Nπ prior, and the two FLAG averages differ by 2.7σ, "unlikely" because of charm (Sec. 10.4.4). Not resolved.

**Strange share.** FLAG: σ_s/m_N = 0.048(7) (2+1) and 0.044(9) (2+1+1). Single results run from 0.017 ± 0.07 to 0.058; Mainz has 0.030(10). The sign is positive: 7σ and 4.7σ in the FLAG averages, about 3σ in Mainz. RQCD alone does not exclude zero.

## A. Proton share and N5

N5 = (3.1 + 2 × 3.4) × 10⁻¹⁷ / (1 − f_p + 0.002). Errors on σ_πN and σ_s are taken as independent (our assumption).

| Input | f_p | N5 (10⁻¹⁶ /yr) |
|---|---|---|
| u, d only, σ_πN = 45 | 0.048 | 1.038 |
| FLAG 2+1 | 0.093(7) | 1.089 |
| FLAG 2+1+1 | 0.109(12) | 1.108 |
| Mainz 23 | 0.077(11) | 1.070 |
| BMW 20 | 0.088 | 1.083 |
| pheno 55.9 + FLAG 2+1 σ_s (our mix) | 0.107 | 1.107 |

The whole spread changes N5 by about 4 %. The 0.002 in the denominator is the caesium light-quark coefficient κ_q; whether it needs a strange piece was **not examined**.

## B. The strange term in Oklo

δE_r = a_s δm_s/m_s, at fixed Λ.

| Source | a_s (MeV) | u, d beside it (MeV) | What it rests on | Read |
|---|---|---|---|---|
| Flambaum, Shuryak, hep-ph/0212403 (2003) | +170 | – | σ as SU(3) singlet: K_σs 0.54, K_ωs 0.15, K_Ns 0.19; theory error not included | full |
| Dmitriev, Flambaum, astro-ph/0209409 | −10 | −2 | rough estimate; prints \|δX_s + 0.2 δX_q\| < 2·10⁻⁹ (relative) | part: Secs. III, IV, Eqs. 15–21 |
| Flambaum, 0801.1994 | +100 | −10 | review; "accuracy of the main term is low" | part: Eqs. 8–9 |
| Flambaum, Wiringa, 0807.4943 | none | +10 | strange "should be treated separately" because of larger uncertainty; points to hep-ph/0212403 | part: that passage, reference list |
| Flambaum, Munro-Laylim, 2211.03325 (2022) | +120 | – | σ_s = 53, but K_σs 0.33, K_ωs 0.045 | part: Sec. III, Eqs. 5–21 |
| Davis, 1406.7394 | "negligible" | – | cites model-independent σ-term results | abstract only |

No coefficient for binding or for the resonance is printed in Berengut et al., arXiv:1301.1738 (2013; part: Sec. II, Table I). It gives K_σs = 0.01 ± 0.05 (table) or −0.01 (text), K_ρs = 0.02 ± 0.04, says the 0.54 comes from assuming a singlet σ, and then varies u, d only. So it is silent on Oklo, though its K values bear on it.

**Why the sign is open.** In the Walecka form used in print,

    a_s = V₀ (c_σ K_σs − c_ω K_ωs − K_Ns),   (c_σ, c_ω) = (8.6, 6.6) or (7.5, 5.5),   V₀ ≈ 50 MeV.

- K_Ns = σ_s/m_N is known and small (0.048). Alone it gives −2.4 MeV.
- The scalar and the vector terms enter with opposite signs and large weights. So the answer is open for **both** (a) the σ's strange content and (b) the vector-meson mass response. The large positive values come from (a), a singlet σ. With the 2013 values the errors of (a) and (b), about ±22 to ±25 MeV, swamp the central −4 to −13 MeV (check.py; our combination, K_ω = K_ρ, errors independent).
- (c) The model itself: two meson exchanges forming a tuned difference, no calculation of the ¹⁵⁰Sm compound state.

**Honest statement.** The strange quark follows v, so the Oklo limit on v/Λ contains a strange term that is not known. Published values run from −10 to +170 MeV; inputs from later work allow either sign with a size of a few tens of MeV. The u, d figure 4·10⁻⁹ is a nominal value and not a bound on the three-quark case. R438's range (about 10⁻¹⁰ to 10⁻⁸, no rigorous upper bound) stands.

**What would fix it (named, not done).** The m_s dependence of the short-range NN interaction at the physical point, from lattice two-nucleon calculations or SU(3) chiral EFT with its contact terms fixed, carried into a many-body or density-functional calculation of the ¹⁴⁹Sm + n resonance. Equivalently (Feynman–Hellmann, our remark): a_s is the strange sigma term of the compound state minus those of ¹⁴⁹Sm and a free neutron, so only the in-medium change of the nucleons' strange content contributes.

## Not read, not obtained

- hep-ph/0201303: only lines found by a search for "strange"; no number taken from it.
- arXiv:1906.00607: it is an update on the triple-alpha process (title and abstract; a search found no strange-quark mass statement). Not the binding-energy paper the task described.
- arXiv:2309.05774: an ETMC axial form factor paper, not the Mainz sigma-term paper. Mainz is 2303.08741.
- arXiv:1008.3957: not read. 2508.07266: not re-read (R438: no strange term in Oklo). FLAG 2021: not opened.
- Journal versions; page images (the ±0.01 conflict was seen in extracted text here, and on page images in R438's review).
- One web search for a newer strange-term calculation found none. This is not a claim that none exists.

## Corrections after review (coordinator, 2026-12-25)

The [review](../R464/review.md) opened the sources and confirmed the two conclusions: the clock bound with the strange quark is 1.09 to 1.11 × 10⁻¹⁶ per year, and neither the sign nor the size of the strange term in the Oklo resonance can be fixed from print. Accepted changes:

1. **The row "BMW 20" in table A mixed two sources.** BMW's own values give f_p = 0.098 and a clock bound of 1.095 × 10⁻¹⁶.
2. **Single results for the strange share** run from about 0.02 to 0.11, not to 0.058; the large values carry large errors, and the more precise ones lie between 0.03 and 0.06.
3. **The range 0.093 to 0.109 for f_p** is mostly the unresolved disagreement about the u, d sigma term (the two averages differ by 2.7σ), not a statistical spread.
4. **The Oklo range 10⁻¹⁰ to 10⁻⁸** is a range for typical totals. Its upper end is not a limit: if the strange term cancels the u, d term, Oklo gives no bound. The clock-to-Oklo ratio of 47 is for u and d only; over the printed coefficients it runs from about 1900 down to 19, and Oklo falls below the clocks if the total coefficient is under about 0.1 MeV.
5. Berengut et al. do print light-quark binding coefficients; only the strange one and the resonance one are absent. The −10 MeV of astro-ph/0209409 comes from the nucleon mass alone.
6. The clock-bound formula is 9.9 × 10⁻¹⁷/(1 − f_p + 0.002).
