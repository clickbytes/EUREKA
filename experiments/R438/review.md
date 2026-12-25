# R438 review

2026-12-25. Independent reviewer. [Notes](NOTES.md) were not edited. `check.py` passes.

**Verdict.** The main message holds (nominal 4·10⁻⁹ from u, d only; no rigorous bound once the strange quark is included), but one summary sentence about published strange models is wrong and a sign conflict in a key source is not reported.

## MUST

1. **"Published strange-quark models give |u| < (1–8)·10⁻¹⁰" is wrong.** Dmitriev–Flambaum (astro-ph/0209409), listed in the note's own table, has s = −10 MeV and u,d = −2 MeV (total −12 MeV). That gives 1.7·10⁻⁹ at 20 meV, and the paper prints |δX_s/X_s + 0.2 δX_q/X_q| < 2·10⁻⁹. The review 0801.1994 prints 10⁻⁹ (with 0.1 eV). Say 1.2·10⁻¹⁰ to 2·10⁻⁹.
2. **The sign of K_σs in Berengut et al. (1301.1738) is inconsistent in the paper.** Table I prints +0.01 ± 0.05; the text of Sec. II says "our −0.01" (both checked on the page images). With −0.01 the strange term is about −12 ± 22 MeV and the central total −1.6 MeV, not +6. That is |u| < 1.2·10⁻⁸ at 20 meV for the central value. Give both. "Sign and size unknown" is unaffected.

## SHOULD

- "Honest range 10⁻¹⁰ to 10⁻⁸": the lower end rests on the singlet-σ model the note itself rejects. The upper end is not a ceiling (1 MeV total at 20 meV gives 2·10⁻⁸; the table already has 4·10⁻⁸). Better: "nominal 4·10⁻⁹ (u, d); published numbers run from 1·10⁻¹⁰ to a few 10⁻⁸; no rigorous bound".
- Davis 1406.7394 row: a ≈ −40 MeV, but its bound 1·10⁻⁹ uses the conservative |a| = 10 MeV.

## Holds

- Λ₃ ∝ (m_c m_b m_t)^(2/27) Λ_high^(21/27), so d ln Λ/d ln v = 2/9 and u = (7/9) Δ ln v. This is leading order; higher-order corrections are small beside the nuclear uncertainty.
- Heavy quarks through Λ only: yes at leading order in 1/m_Q; their share of the nucleon mass is inside Λ₃.
- m_e: a neutron capture does not change Z, so it does not matter here. α term drops out.
- The sum −4 ± 22 MeV: recomputed, −4.1 ± 21.7. It is clearly labelled as the worker's. Assumptions (K_ω = K_ρ, uncorrelated errors, no radius term) are stated.
- Few per cent for |total| < 1 MeV: 3.5 %. Labelled as illustration.

## Checked against primary text (arXiv PDF via pdftotext, passages read)

| Source | Confirmed |
|---|---|
| 0807.4943 | 10 MeV; 4·10⁻⁹; 20, −73..62, −11.6..26 meV; second solution; strange "treated separately"; −7.5/5.5 form; K_σq = 0.013, K_ωq = 0.034, K_N = 0.064 |
| hep-ph/0212403 | +1.7·10⁸ eV; 1.2·10⁻¹⁰; −0.56·10⁻⁹; K_σs 0.54, K_Ns 0.19 |
| 1301.1738 | Table I values (page image), 0.54 attributed to singlet σ; sign conflict above |
| astro-ph/0209409 | Eqs. 15–17 |
| 0801.1994 | Eqs. 8–9 |
| 2211.03325 | 120 MeV, 1.7·10⁻¹⁰, also a 17 MeV charm term (at its own fixed Λ) |
| 2508.07266 | Oklo section, < 2·10⁻⁹ |
| 1503.06011, 1406.7394, 1404.4948 | quoted coefficients |
| FLAG 2411.04268 | σ_s = 44.9(6.4), 41.0(8.8) MeV |
| 1001.5237 | σ changes < 1 % |

Not checked: the other table rows (reactor shift analyses, hep-ph/0201303, hep-ph/0205269); journal versions.
