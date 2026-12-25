# R438 notes: the Oklo limit when every quark follows v

E-393 · 2026-12-25 · [Plan](PLAN.md) · [check](check.py). Known physics and published numbers. No new measurement, no refit, no novelty claim. Reviewed once ([review](review.md)); corrections at the end, not read again.

## Verdict

- With u = Δ ln(v/Λ_QCD), the **nominal** published limit stays |u| < 4·10⁻⁹ (single analyses 2–7·10⁻⁹). It is a u, d estimate with a stated nuclear uncertainty of at least a factor 2.
- Published strange-quark models give |u| < (1–8)·10⁻¹⁰. They rest on a strange content of the σ meson that later work does not support.
- With the later inputs the strange term is about −4 ± 22 MeV against +10 MeV for u, d. This sum is ours, not published. It can strengthen or weaken the limit. **No rigorous upper bound on |u| follows from print**, because neither the sign nor the size of the total coefficient is established.
- Honest range: |u| from about 1·10⁻¹⁰ to about 1·10⁻⁸, nominal 4·10⁻⁹; weaker still if the total coefficient nearly cancels.

## What is held fixed

α, Yukawa couplings and high-scale gauge couplings are fixed. Λ₃ ∝ (m_c m_b m_t)^(2/27), so d ln Λ/d ln v = 3 × 2/27 = 2/9. Therefore, exactly at this (one-loop threshold) order,

    u = Δ ln(v/Λ) = (7/9) Δ ln v = Δ ln X_u = Δ ln X_d = Δ ln X_s,   X_q = m_q/Λ.

- c, b, t act only through Λ. A nucleon charm term (78 MeV in 2211.03325) added on top of this Λ would count the threshold twice.
- α is fixed, so the Coulomb term (−1.1 MeV × δα/α) vanishes.
- m_e does not enter the resonance energy in any formula read. Atomic electrons are not part of the nuclear level. (Not examined: m_e in the geochemical analysis beyond the argument of 2508.07266 that such effects are not enhanced.)
- m_d − m_u also scales with v; its own effect on the resonance was not computed. Weak-interaction energies (G_F ∝ v⁻²) are assumed negligible (our estimate, not sourced).

## Combined expression

    ΔE_r = [a_ud + a_s] u,        |u| < |ΔE_r|max / |a_ud + a_s|

There is no separate threshold term: it is already inside u. In the Walecka form used by the sources,

    a_f = V₀ (7.5 K_σf − 5.5 K_ωf − K_Nf),   V₀ ≈ 50 MeV,   K_Hf = ∂ln(m_H/Λ)/∂ln X_f

(Flambaum–Shuryak use 8.6 and 6.6; the radius term is dropped). The result is a small difference of larger terms.

## Sources

"Part" = PDF converted with pdftotext and the named passages read. Shift limits are as printed.

| Source | Formula or number | Quarks; stated uncertainty; shift limit | Passage | Read |
|---|---|---|---|---|
| Flambaum, Wiringa, 0807.4943 | δE_r = 10 (δX_q/X_q − 0.1 δα/α) MeV; \|δX_q/X_q\| < 4·10⁻⁹ | X_q = (m_u+m_d)/2Λ; strange "should be treated separately"; "not better than a factor of 2"; 20, −73..62, −11.6..26 meV; second solution −101.9..−79.6 | Eqs. 11–16, 20–24, conclusion | nearly full |
| Flambaum, Shuryak, hep-ph/0212403 | δE₀ = +1.7·10⁸ eV δm_s/m_s; \|δ(m_s/Λ)\| rel. < 1.2·10⁻¹⁰; non-zero (−0.56 ± 0.05)·10⁻⁹ | s via σ as SU(3) singlet (K_σs 0.54, K_ωs 0.15, K_Ns 0.19); theory error not included; 20 meV | Secs. II, IV | full |
| Flambaum, Shuryak, hep-ph/0201303 | pion only: δπ(Oklo) < 7·10⁻¹⁰ | light quarks; order of magnitude | Eqs. 38–41 | part |
| Dmitriev, Flambaum, astro-ph/0209409 | δE₀ = −10 MeV δm_s/m_s − 2 MeV δm_q/m_q | both; called rough estimates; 20 meV | Eqs. 15–19 | part |
| Flambaum, 0801.1994 (review) | δE_r ≈ 10⁶ eV (δα/α − 10 δX_q/X_q + 100 δX_s/X_s) | u, d, s; "accuracy of the main term is low"; 0.1 eV | Eqs. 8–9 | part |
| Flambaum, Munro-Laylim, 2211.03325 | δE = 120 MeV × δm_s/m_s; < 1.7·10⁻¹⁰ | K_σs 0.33 (singlet σ); 20 meV | Sec. III.B | part |
| Olive et al., hep-ph/0205269 | \|ΔE_r\|/E_r ≈ (2.5–10)·10⁷ \|Δv/v − ΔΛ/Λ\|, i.e. 2.4–9.7 MeV; < (1–4)·10⁻⁸ | chiral-log contact term; range from ⟨N\|m_q q̄q\|N⟩ = 100–200 MeV; "very conservative"; \|ΔE_r/E_r\| < 1 (about 0.1 eV) | Eqs. 2.27–2.34 | part |
| Davis, 1406.7394 | a ≈ −40 MeV (u, d; in-medium chiral theory); \|Δm_q/m_q\| ≲ 1·10⁻⁹ | pion-mass dependence only; order of magnitude; 11 meV; calls strange sensitivity negligible | Secs. II–IV | part |
| Davis, Gould, Sharapov, 1404.4948 | light-nucleus redo with newer sigma terms: preferred set \|coefficient\| ≲ 1 MeV, other sets up to about 14 MeV | depends on unknown K_V; "no firm conclusions" | Sec. VI.B, Tables IV–VI | part |
| Davis, Hamdan, 1503.06011 | α bound; \|k_q\| ≳ 10 MeV taken from earlier work | u, d; \|ΔE\| < 23 meV (95 %); not a v/Λ bound | Introduction, Eqs. 1–3 | part |
| Flambaum, Mansour, 2508.07266 (v4) | δE_r ≈ 10 MeV (−1.1 δΛ/Λ + δm_q/m_q − 0.1 δα/α); < 2·10⁻⁹ | u, d; 20 meV; no strange term in Oklo, although its Eq. 12 has m_s in m_N | Eqs. 38–50 (page image for 43–50) | part |
| Damour, Dyson, hep-ph/9606486 | α only; −0.9·10⁻⁷..1.2·10⁻⁷; notes m_q/m_p would need more data | shift about −120..90 meV (quoted via Petrov and Fujii) | abstract, discussion | part |
| Fujii et al., hep-ph/9809549 | \|ΔE_r\| ≲ 16 meV; with Gd −26..9 meV; other branch about −100 meV | couplings, no quark-mass formula seen | Sec. 6 and limits | part |
| Gould, Sharapov, Lamoreaux, nucl-ex/0701019 | −11.6 ≤ Δ_r ≤ 26.0 meV (2σ); −101.9..−79.6 | α only; notes m_q/m_p could enter | Eqs. 30–31 | part |
| Petrov et al., hep-ph/0506186 | −73 ≤ ΔE_r ≤ 62 meV | α only | Eq. 30, comparison | part |
| Onegin, 1010.6299 | −11.3 < ΔE_r < 0.8 meV | α only | Sec. V–VI | part |

Inputs for the strange term:

| Source | Number | Read |
|---|---|---|
| FLAG 2024, 2411.04268 | σ_s = 44.9(6.4) MeV (2+1), 41.0(8.8) MeV (2+1+1) | part (Eqs. 446–447) |
| Berengut et al., 1301.1738 | K_σs 0.01 ± 0.05, K_ρs 0.02 ± 0.04 (pion decay constant: 0.00 ± 0.06); K_σq 0.081, K_ρq 0.058; says the 0.54 of Ref. 0212403 comes from assuming a singlet σ | part (Sec. II, Table I) |
| Nebreda, Peláez, 1001.5237 | σ mass and width change by less than 1 % over m_s = 0.7–1.3 physical | part (Sec. IV) |

## Range for |u|

| Case | Coefficient | \|u\| < |
|---|---|---|
| u, d only, as published | 10 MeV | 4·10⁻⁹ (2–7·10⁻⁹) |
| u, d with the factor 2 | 5–20 MeV | 1·10⁻⁹ to 1.5·10⁻⁸ |
| u, d, other published estimates | from −40 MeV to \|a\| < 1 MeV | 5·10⁻¹⁰ to 4·10⁻⁸ or worse |
| with 2002 strange, same sign (+10 +170) | 180 MeV | (1.1–4.1)·10⁻¹⁰ |
| with review 0801.1994 (−10 +100) | 90 MeV | (2.2–8.1)·10⁻¹⁰ |
| with later K values (ours) | 10 + (−4 ± 22) MeV | about (1–20)·10⁻⁹ for a typical total; unbounded near zero |
| second solution (−101.9..−79.6 meV), 10 MeV | | (0.8–1.0)·10⁻⁸ instead of zero |

**Relative sign.** Not determinable from print. 0209409 has u, d and s with the same (negative) sign; 0801.1994 has opposite signs (−10, +100); 0807.4943 has u, d = +10 and 0212403 has s = +170 (same sign, different papers and models). In the Walecka formula the sign of a_ud itself flips with the unknown scalar response: with the inputs printed in 0807.4943, K_σq = 0.013 gives about −8 MeV and K_σq = 0.05 gives +6 MeV; the values of 1301.1738 give +12 MeV.

**Does small σ_s reduce the 2002 estimate?** Yes for the central value. The nucleon's strange response is 0.048 instead of 0.19, and the σ response is about 0.01 instead of 0.54. The same formula then gives about −4 MeV instead of about +170 MeV. But the errors of 1301.1738 (±0.05, ±0.04), multiplied by 7.5 and 5.5 times 50 MeV, give ±22 MeV (errors taken as independent). This use of those K values in the Walecka formula is ours. K_ω = K_ρ is assumed. K_Ns = σ_s/m_N.

**Cancellation by more than a factor 10** (total below 1 MeV): not implausible. Treating a_s as Gaussian −4 ± 22 MeV with a_ud = +10 MeV gives a few per cent. This is an illustration, not a probability for nature. Since a_ud alone ranges over both signs in print, a small total cannot be excluded. For Oklo to become weaker than the clock limit, the total would have to be below about 0.2 MeV (under 1 % in the same illustration).

**Strange quark: stronger or weaker?** Unknown. With the 2002 σ model: 10 to 30 times stronger. With later inputs: comparable to u, d, either way (the illustration gives about 2 to 1 for stronger, but the central sum, 6 MeV, is slightly weaker than 10 MeV).

## Drift

Oklo age 1.8 Gyr (some analyses use up to about 2 Gyr; 1010.6299 uses 1.93). Linear drift assumed.

| \|u\| | per year (1.8 Gyr) | clock limit 1.04·10⁻¹⁶ divided by it |
|---|---|---|
| 1·10⁻¹⁰ | 5.6·10⁻²⁰ | about 1900 |
| 4·10⁻⁹ (nominal) | 2.2·10⁻¹⁸ (2.0·10⁻¹⁸ at 2 Gyr) | 47 |
| 1·10⁻⁸ | 5.6·10⁻¹⁸ | 19 |

In terms of v alone, Δ ln v = (9/7) u: nominal |Δ ln v| < 5·10⁻⁹. Without a linear drift Oklo and clocks cannot be compared.

## What is not known

- K_σ and K_ω (the short-range force) for u, d and s. This fixes both signs.
- Whether the light-nucleus result carries over to Sm (the Flambaum–Wiringa conjecture).
- Any calculation of the Sm resonance itself with quark-mass dependence.
- Correlations of the errors in K_σ, K_ω; the radius term.

## Not checked

- Published journal versions; only arXiv texts were used. 0807.4943 was not compared with its journal version.
- No paper was found that redoes the Oklo strange term with small σ_s. Searches were few; this is not a claim that none exists.
- Lattice nuclear-binding results with varied quark masses.
- Reactor modelling behind the shift limits; which of them is right.
- Whether α-only reactor analyses hold when the other nuclear resonances also move.

## Corrections after review (coordinator, 2026-12-25)

The [review](review.md) confirmed the bookkeeping (7/9, heavy quarks through Λ only, no m_e term) and the main conclusion. Accepted changes:

1. **Published strange-quark models.** "(1 to 8) × 10⁻¹⁰" is too narrow. Dmitriev and Flambaum (astro-ph/0209409, in the table above) have a strange term of −10 MeV and a total of −12 MeV, which gives 1.7 × 10⁻⁹ at a 20 meV shift; that paper prints 2 × 10⁻⁹. Read the published range as 1.2 × 10⁻¹⁰ to 2 × 10⁻⁹.
2. **Sign in Berengut et al. (arXiv:1301.1738).** Its Table I prints K_σs = +0.01 and its text −0.01. With −0.01 the worker's own combination gives a strange term of about −12 ± 22 MeV and a central total of −1.6 MeV (|u| < 1.2 × 10⁻⁸ at 20 meV), not +6 MeV. Both readings are possible. "Sign and size unknown" stands.
3. **Range to carry forward:** nominal 4 × 10⁻⁹ (u and d only); with the strange quark about 10⁻¹⁰ to 10⁻⁸, with no rigorous upper bound.
