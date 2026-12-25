# R352 · review 1 (sources and sensitivities)

2026-12-25. Not a blind review: PLAN, NOTES and sources.md were read before the papers. The arXiv texts were downloaded again and read by keyword and passage, not in full. Published journal pages were not opened.

## Verdict in one line

STO's −1.19 × 10⁴ is printed in the paper STO cites. The notes looked in the wrong Fadeev paper. The case for updating STO still holds, because that number is computed from the superseded K_α.

## Findings

### E1 · ERROR · the source of STO's number (F01, F05, sources.md)

arXiv:2112.13195 is by **Fadeev, Berengut and Flambaum** (dated December 2021; journal: Phys. Rev. C 105, L051303, 2022, identified via the arXiv record and Crossref, text not opened). Its Table I gives for ²²⁹Th: K_α = −0.82 × 10⁴ (13%), **K_q = −1.19 × 10⁴** (13%). Its eq. (5) is K_q = 1.45 (K_α − 1). This is the "Fadeev, Berengut and Flambaum 2021" of O6. arXiv:2007.00408 (same authors, 2020) is the α-only paper.

Replace in F01: "**STO's −1.19 × 10⁴** equals 1.45 (−8200 − 1). We did not find that number in the arXiv text of Fadeev et al., which STO cites; the journal version was not opened." by

> **STO's −1.19 × 10⁴** is in Table I of the paper STO cites (Fadeev, Berengut, Flambaum, arXiv:2112.13195; Phys. Rev. C 105, L051303, journal text not opened). STO quotes it correctly. The paper computes it as 1.45 (K_α − 1) with K_α = −0.82 × 10⁴, a value taken from the same authors' arXiv:2007.00408 and since revised.

In the K_q table and in sources.md, name the authors of 2112.13195. Delete "journal version of Fadeev et al." from the "not opened" line only if it is replaced by the two journal versions (2020 and 2022).

### K1 · OK · derivation and sign flip

With f = ΔE_C + E_S, δE_S/E_S = −1.45 δm_q/m_q at fixed Λ (from arXiv:0807.4943) and ΔE_C independent of m_q, K_q = 1.45 (K_α − 1) follows. With K_α = 5900 ± 2300 it gives +8.55 × 10³ ± 3.3 × 10³ (α-input error only). So the sign flips **within this model**. 1.45 (−8201) = −1.189 × 10⁴.

### G1 · GAP · how much the model itself can bear (weakest step 1)

Two points should be stated. They strengthen "sign and value not established".

- The formula applies the ratio for a whole binding energy to a small difference between two states. arXiv:0807.4943 argues that different parts respond differently (−1.45 bulk, −0.22 spin-orbit).
- It also holds ΔE_C fixed when m_q moves. The same paper gives δr/r ≈ 0.3 δm_q/m_q, so ΔE_C ∝ α/r should move. Our estimate, not from any paper: K_q ≈ 1.15 K_α − 1.45, that is about −9 × 10³ (old) or +7 × 10³ (new). The sign behaviour is the same.

### K2 · OK · which K_q refers to m_q/Λ_QCD, and the strange quark

- arXiv:2112.13195: X_q = m_q/Λ_QCD, m_q = (m_u + m_d)/2, Λ held constant. The word "strange" does not occur in the arXiv text.
- arXiv:0807.4943: same definition; says strange-quark effects are not considered.

So neither −1.19 × 10⁴ nor 1.5 × 10⁵ includes m_s. "K_q responds to v/Λ_QCD" (N6, O6) also assumes K_s is negligible, which is not shown. The notes say this correctly.

### G2 · GAP · a lower-bound statement was missed

Caputo et al. (arXiv:2407.17526) say that an O(1) enhancement "cannot be ruled out" from nuclear-model imperfection, but that in their scan it is "fairly unlikely" and needs fine tuning; typical K is 10⁴ to 10⁵. This is a model likelihood, not a bound. After "no published lower bound on |K_q + K_s| was found" add:

> Caputo et al. judge an enhancement near one unlikely (fine tuning needed in their model) but say it cannot be ruled out.

### W1 · WORDING · the November 2026 study

arXiv:2611.21807 says the hexadecapole difference and surface diffuseness prevent "a reliable determination of K **within this model**", for a Coulomb-energy (α-type) estimate. In summary point 2 replace "and a November 2026 study says it cannot be reliably determined" by "and a November 2026 study finds that its own model cannot reliably determine the enhancement".

### K3 · OK · quoted numbers checked

| Number | Source | Result |
|---|---|---|
| 4.707072615078(5), 150 K, systematics left to future | 2406.18719 | matches; 5 × 10⁻¹²/4.707 = 1.06 × 10⁻¹² |
| 280 Hz (1.4 × 10⁻¹³), two crystals, four months, no systematic drift against ⁸⁷Sr | 2507.01180 | matches |
| (2 ± 4) × 10⁻¹⁴ per day, about 23 h | 2606.04997 | matches |
| K_α = −(0.82 ± 0.25) × 10⁴ | 2007.00408 | matches |
| K_α = 5900(2300); −8200(2500) quoted as old | 2407.17300 | matches |
| K_q = 1.5 × 10⁵; earlier 0.4 and 0.7 × 10⁵ | 0807.4943 | matches |
| K_q 10⁴ to 10⁵ | 2606.26600 | matches |
| (0.30 ± 1.00 ± 0.16) × 10⁻¹⁴ per year | 1908.08722 | matches |

Note on F01/F03: 2606.04997 also reports run-to-run reproducibility of about 5 × 10⁻¹³ on different days in its own setup. F03 uses 1.4 × 10⁻¹³ from another setup. Add this to the "illustration, not a forecast" bullet.

Not checked: the 220 Hz Nature figure (not used), Sr and Cs coefficients, molecular scaling, F02 to F04 beyond a few products (the check script passes).

### K4 · OK · eq. (35) of arXiv:2508.07266 is inconsistent (confirmed)

The arXiv v4 text gives δω/ω ≈ 0.6 × 10⁴ (δα/α − 7 δΛ/Λ + 1.5 δm_q/m_q). ω/Λ is dimensionless, so at fixed α the Λ and quark-mass coefficients of δω/ω must add to 1 (their m_q includes m_s through δm_s/m_s = δm_q/m_q). They add to about −3 × 10⁴. The cause is visible: eq. (30), δE_S/E_S = 7.9 δΛ/Λ − 1.5 δm_q/m_q, adds to 6.4 instead of 1, and eq. (28) keeps only nucleon and pion terms; the text says V and Δ are omitted. No softening is needed. "Eqs. (28) to (30)" is better than "Their eq. (30) keeps only ...", and "may be the reason (our reading)" is right.

### W2 · WORDING · check.py line 36

`F(-7) + F(3, 2) != 1 - F(3, 2)` does not test the stated condition. Use `F(-7) + F(3, 2) != 1` and, for the eq. (30) input, `F(79, 10) - F(3, 2) != 1`.

### G3 · GAP · the proposed STO correction is incomplete (F05)

The correction is justified, as a note that the input was superseded, not as a misquotation. But it replaces only K_q. N6 and O6 also use K_α = −0.82 × 10⁴, and N6 derives 2.2 × 10⁻¹⁸ per year and "38 times below N5" from it. With |K_α| = 5900 these become about 3.1 × 10⁻¹⁸ and 27. Replace the proposed correction by:

> Proposed correction to N6 and O6 (not applied; needs two reviews). "K_q = −1.19 × 10⁴" is correctly quoted from Fadeev, Berengut and Flambaum (arXiv:2112.13195), but it was computed from K_α = −0.82 × 10⁴, which has since been revised to +5900 ± 2300 (arXiv:2407.17300). Write instead: "|K_q| is estimated at about 10⁴ to 10⁵; sign and value are not established; the strange quark is not included." Replace K_α = −0.82 × 10⁴ by +0.59(23) × 10⁴; in N6, 2.2 × 10⁻¹⁸ per year becomes about 3 × 10⁻¹⁸ and "38 times" about 27. "About 10⁴ times more sensitive" reads "expected to be much more sensitive, by a factor not yet established". The "3 years" of N6 scales as 1/|K_q|.

Summary point 3 should read: "STO's K_q = −1.19 × 10⁴ is quoted correctly but rests on an older input; ..."

## Verdict per target

| Target | Verdict |
|---|---|
| F01 literature | accept after E1, G2, W1 |
| F02, F03, F04 | not reviewed here beyond the inputs; inputs match the sources |
| F05 | accept C10 text as far as sources go; fix the STO correction (G3, E1) |
| STO claim (N6, O6) | update justified as "superseded input"; no misquotation. This is one of the two reviews needed |

## Weakest step

The sign and size of K_q for thorium rest on crude nuclear models. No source opened settles them, so the review supports "not established", not "+8.6 × 10³".
