# R453: one ledger of the numbers of sessions 58 to 61

2026-12-25. One checker, not reviewed. [Plan](PLAN.md), [check](check.py) (`.venv/bin/python experiments/R453/check.py`, prints PASS R453). Arithmetic and cross-reading of R433 to R452 only. No paper was opened, no novelty claim.

## Verdict

**The plan's fail condition triggers, mostly in small ways.** The physics numbers recompute. Five pairs of values disagree on the same premises without either note saying so (X1 to X5). One matters: the portal drift coefficient and the free-fall limit of R434/R437 still use the nucleon Earth charge 0.048 (1.99 to 2.0 × 10⁻¹⁶, δ sin θ 4.93 × 10⁻⁶), while R448 as corrected uses 0.081 (1.91 × 10⁻¹⁶, 4.70 × 10⁻⁶). The other four are a methanol input, two roundings and one range. Many bodies are also stale below their own correction sections.

Counts over the 40 ledger rows: CONSISTENT 13, DIFFERENT CONVENTION 7, CONFLICT 6 (five distinct conflicts, X1 fills two rows), STALE IN BODY 14. A row carries one status, the worst that applies.

## Ledger

C = CONSISTENT, DC = DIFFERENT CONVENTION, X = CONFLICT, S = STALE IN BODY. "c.n" = correction n at the end of the note.

| # | Quantity | Value in force | Note, section | Inputs, convention | Recomputed | Status |
|---|---|---|---|---|---|---|
| 1 | Leftover amplitude C m_H⁴ | −1.58 × 10⁴³ eV⁴, V_N = +1.58 × 10⁴³ δ^N 2^(2−N)cos Nθ/((N−1)(N−2)) | R433 verdict, review | m_t 172.7; summed over copies; factor about 1.5 uncertain | used in row 2 | C |
| 2 | δ for N V_N = ρ_DE | 2.24, 8.94, 27.7, 71.1 × 10⁻⁶ (N = 9 to 12); 8.9 × 10⁻⁶ at N = 10 | R433 numbers; R435, R441 | ρ_DE = 2.8 × 10⁻¹¹ eV⁴ | same | C |
| 3 | δ(r) in R434 | 8.8 × 10⁻⁶ r^(1/10) | R434 premises, tuning | built on N V_N/ρ = 3 × 10⁻⁵ at δ = 3.1 × 10⁻⁶; R433 gives 2.6 × 10⁻⁵ | 8.97 (R433 slope) against 8.78 | X (X4) |
| 4 | ρ_DE, H₀ | 2.8 × 10⁻¹¹ eV⁴; H₀ = 70 (7.16 × 10⁻¹¹/yr) in R434, R448, R445; 67.4 (6.89) in R449, R450 | R434, R448, R449 c.4 | about 4 % | ρ(70, 0.7) = 2.78 × 10⁻¹¹ | DC |
| 5 | ε | 264 MeV | R435 c.3; R441, R442 | √δ × m_H/√2 | 264.3 | C |
| 6 | Constant mismatch η between copies | 1.3 × 10⁻⁵⁰ | R435 c.3 | factor 1 to 2 in the leftover | 0.66 to 1.3 × 10⁻⁵⁰ | S (R435:22, 36, 61) |
| 7 | Gravity: charge-1 term | S ≳ 87, c ≲ 1.2 × 10⁻³⁸ | R435 c.1; R437; R441 | ln(M²/ε²), reduced M | 87.33; 1.18 × 10⁻³⁸ | S (R435:12, 76) |
| 8 | Gravity: direct cos Nθ | S > 277 | R435, R437, R441 | ln(M⁴/ρ_DE) | 276.5 | C |
| 9 | Other couplings c | Planck-sensitive: c ≲ 10⁻³⁸ (Higgs term), 10⁻¹² (M⁴c^N) | R435 c.2 | 10⁻⁵ only for electroweak size | not recomputed | S (R435:41) |
| 10 | Free fall N2 | 2.47 × 10⁻¹² (used as 2.5) | R444; R448, R449 | MICROSCOPE, 2σ, Δf = 2.833 × 10⁻³, u,d binding | 2.468 × 10⁻¹² | C |
| 11 | Earth charge f_E | **0.081** (u,d with binding); 0.13 to 0.14 with strange | R448 c.1, c.2 | 0.048 free nucleon; 0.093 DD bulk matter u,d; 0.083 STO reviewer, unverified; R449's "0.337" is c + f_E at 0.048 | not re-sourced | DC |
| 12 | d, δ sin θ at free fall | d = 3.5 × 10⁻⁶ and δ sin θ = 4.93 to 4.97 × 10⁻⁶ (f_E = 0.048); 4.70 × 10⁻⁶ at 0.081 | R434, R442, R448, R449 | portal | 3.52; 4.93; 4.98; 4.70 | X (X1) |
| 13 | β_max | portal 1.84 × 10⁻⁶ (0.081), 1.93 (0.048); v alone 5.10 (0.048), 3.93 (0.081) | R448 c., review; R449 c.1 | 1.92 in R449 is rounding | 1.846, 1.935, 5.10 | DC |
| 14 | Common-scale coupling c | 2/7 portal, 0 (Λ/M fixed), −1 gluon; not fixed by STO | R448, R449 c.1 | | taken as premise | C |
| 15 | Ceiling C | 2.29 / 4.87 / 1.45 × 10⁻¹⁶ (portal / c = 0 / gluon); with strange about 2.1 (portal) | R448 c.1, c.2; R452 | f_E = 0.081, H₀ = 70 | 2.29, 4.87, 1.45 | S (R448:9, 57-60) |
| 16 | Portal drift per √(1+w₀), Ω = 0.7 | R448: 1.91 × 10⁻¹⁶. R434, R437: 1.99 to 2.0 × 10⁻¹⁶ | R448 c.1; R434; R437 item 2 | same premises, different f_E | 1.916; R434 at 0.081 gives 1.90 | X (X1) |
| 17 | 1+w₀ above which clocks reach the ceiling | 0.30 / 0.065 / 0.74 (0.27 is the 0.048 value) | R448 c.1; R452 | N5 = 1.04, Ω = 0.7 | 0.293 (0.298 with N2 2.47), 0.065, 0.73 | S (R448:10, 65, 81) |
| 18 | 1+w₀ for 10⁻¹⁷ per year | ceiling 0.0025; allowed vacua about 0.007; and above the no-turn cap | R442 MUST 2; R437 | R434 coefficient | 0.0025; 0.0070 | S (R434:7) |
| 19 | Clock bound N5 | 1.04 × 10⁻¹⁶ /yr, 2σ, α fixed | R436, R444; all | (3.1 + 2×3.4)/(0.952 + 0.002) | 1.038 | C |
| 20 | N5 with strange; proton share f_p | 1.09 to 1.11 × 10⁻¹⁶; f_p 0.093 to 0.109 (1.10 in R434 c.5) | R434 c.5, R444, R442 | f_p = 0.048 u,d only. This 0.093 is not the Earth charge 0.093 of row 11 | 1.089, 1.109 | DC |
| 21 | Cs sensitivity | 1.954 relative to Λ; 0.954 against an optical line | R440 c.2; R444 | | 0.952 + 0.002 | S (R440:18) |
| 22 | Oklo limit | 4 × 10⁻⁹ (u,d; 2–7 × 10⁻⁹). 2 × 10⁻⁹ is another printed value | R438; R436 | 20 meV / 10 MeV | | DC |
| 23 | Oklo range with strange | 1.2 × 10⁻¹⁰ to 2 × 10⁻⁹ published models; about 10⁻¹⁰ to 10⁻⁸ overall; no rigorous upper bound | R438 c.1-3; R446 | | 20 meV / 12 MeV = 1.7 × 10⁻⁹ | S (R438:8, 82) |
| 24 | Oklo rate | 2.2 × 10⁻¹⁸ /yr, average over 1.8 Gyr | R438, R440, R445 | linear drift | 2.22 | C |
| 25 | Clocks over Oklo | 47 | R438, R445, R446; R437 and R442 quote 45 | 1.04/0.0222 | 46.7 | X (X3) |
| 26 | No-turn drift cap | 2.4 to 4.0 × 10⁻¹⁸; about 10⁻¹⁷ on the second Oklo solution | R434 c.3; R437; R442 | f_E = 0.048 orientation | not re-integrated | S (R434:8) |
| 27 | Tuned turn | allowed values 1.2, 2.7, 4.2, 3.2, 7.9 × 10⁻¹⁷ (r = 2, 3, 4, 6, 10); R437 says "3 to 8" for N·A = 2 to 10 | R434 review, c.1; R437 table | | r = 2 gives 1.2, outside "3 to 8" | X (X5) |
| 28 | Tuned-turn window and w₀ | 0.002 to 0.014 wide in Nθ; 0.011 at r = 3; largest w₀ about −0.75 | R442; R437; R434 | | 1+w₀ = (10/19.9)² = 0.25 | C |
| 29 | Methanol limit (v/Λ) | 4.2 × 10⁻⁷ (4.5 with strange) | R434, R445 (from R317/R309) | μ ≲ 4 × 10⁻⁷, 2σ. R436 prints 1.1 × 10⁻⁷ "2σ" for the same paper | 4.20; 1.16 from R436 | X (X2) |
| 30 | Quasar limit | μ < 5 × 10⁻⁶ (3σ), v/Λ < 5.3 × 10⁻⁶ | R444 table; R436 item 2 | divide by 0.952 | 5.25 | S (R436:110) |
| 31 | K_q(Th) | not established, sign unknown. u,d printed 1.19 × 10⁴ to 1.5 × 10⁵; 0.89 × 10⁴ includes strange | R443 c.1-4; R451 | −1.19e4 = 1.45(K_α − 1), old K_α; +8.6e3 with Beeks | −1.19e4; 8.55e3 | S (R443:11, 70, 77, 94) |
| 32 | 1.5 × 10⁵ origin; strange factor | arXiv:0807.4943, u,d; strange −10 × u,d, net −9 | R440 c.1, c.3 | | | S (R440:81, 85-86) |
| 33 | Thorium time to Oklo | 12 yr (K = 1.19e4); 0.94 to 16 yr over print; 141 yr at 10³ | R440; R443; R451 | two points, 2σ, σ = 1.1 × 10⁻¹³, nominal Oklo | 11.9; 0.94, 15.9; 141 | C |
| 34 | Thorium time to N5 | 0.25 yr (2.3 at 10⁻¹²; 2.4 at STO's 1.06 × 10⁻¹²) | R440, R444, R445 | same | 0.251; 2.28; 2.42 | S (R439:13) |
| 35 | α drift | 2.4(2.7) × 10⁻¹⁹ /yr (preprint); 1.8(2.5) single apparatus | R436, R440 | 1σ as printed | 2σ: 7.8 × 10⁻¹⁹ | C |
| 36 | Fractional thorium drift needed | about 5 × 10⁻¹⁴ /yr (no-turn case) | R437, R442 | 4 × 10⁻¹⁸ × 1.19e4 | 4.8 | C |
| 37 | N12 window | 7.4 × 10⁻³⁰ to 5.08 × 10⁻²⁹ eV; m/H₀ 5150 to 35300; period of u 8.9 to 1.3 × 10⁶ yr; drift 1.00 to 0.18 N5 | R449 | H₀ = 67.4, C = 0.25 | 5150, 35350, 8.85 × 10⁶ | C |
| 38 | N12 coupling over free fall, peak | portal 6.3 to 1.0; v alone 2.4 to 0.38; phases passing 10 % to 93 % | R449 c.1, c.2 | f_E = 0.048 | 0.101, 0.930 | S (R449:75) |
| 39 | N12 largest drift / N5, lower edge | 0.31 portal, 0.77 v alone at f_E = 0.048; 0.30 and 0.62 at 0.081 | R449 c.1, c.4; R452 table row 4 | R452 row 1 uses 0.081, row 4 uses 0.048; said only under "Not checked" | 0.296, 0.618 | DC |
| 40 | Linear oscillating ceiling, Ω_φ = 0.03 | 5.6 × 10⁻¹⁷ portal; 1.5 × 10⁻¹⁶ v alone (0.048, H₀ 67.4); R448 row gives 5.9 (H₀ 70, also 0.048) | R448, R449 c.1 | at 0.081 about 5.4 and 1.15 | scaling only | DC |

Also consistent and not tabled: e^(−0.96N) gives 10¹¹⁶ ρ_DE (R435); S > 190 (R435); Dent-Stern-Wetterich 3.3 × 10⁻¹⁶ → 2.6 × 10⁻¹⁶ for v/Λ (R450); R445's N12 envelope 4 × 10⁻¹⁰ and 2 × 10⁻⁹ agrees with R449.

## CONFLICT items

**X1. Earth charge in the portal numbers.** [R434/NOTES.md](../R434/NOTES.md) lines 17, 27 and [R437/NOTES.md](../R437/NOTES.md) line 23 against [R448/NOTES.md](../R448/NOTES.md) correction 1. R448 says 0.048 is wrong for α_E but does not say that R434, R437 (or its own reader's "1.90 instead of 1.99", review SHOULD 6) change.
Fix, one dated line in R434 and R437: "With the Earth charge 0.081 (R448) the free-fall limit is δ sin θ ≤ 4.70 × 10⁻⁶ and the coefficient 1.90 × 10⁻¹⁶, not 4.93 × 10⁻⁶ and 1.99 × 10⁻¹⁶."

**X2. Methanol.** [R436/NOTES.md](../R436/NOTES.md) line 102 ("< 1.1e-7 (2 sigma)") against [R434/NOTES.md](../R434/NOTES.md) line 97 (4.2 × 10⁻⁷, 2σ), both from arXiv:1412.7757. R309 lines 64 and 69 record the abstract as ≲ 4 × 10⁻⁷ and say "about 10⁻⁷" is a 1σ figure. The paper was not reopened here.
Fix at R436:102: "R309 reads this paper as ≲ 4 × 10⁻⁷ (2σ, robust line set); 1.1 × 10⁻⁷ is not the value used."

**X3. Clock-to-Oklo ratio.** [R437/NOTES.md](../R437/NOTES.md) line 25 "about 45"; R438, R445, R446 "47". Fix: write 47.

**X4. δ(r).** [R434/NOTES.md](../R434/NOTES.md) line 18 (8.8 × 10⁻⁶) against [R433/NOTES.md](../R433/NOTES.md) line 67 (8.94 × 10⁻⁶ at r = 1). Effect 2 % in δ, about 2 % in the sin θ ceilings. Fix: "δ = 8.9 × 10⁻⁶ r^(1/10) (R433); 8.8 came from a rounded slope."

**X5. Tuned-turn range.** [R437/NOTES.md](../R437/NOTES.md) line 13 "N·A two to ten times ... about 3 to 8 × 10⁻¹⁷" against [R434/review.md](../R434/review.md) table (1.2 × 10⁻¹⁷ at r = 2). Fix: "about 1 to 8 × 10⁻¹⁷".

## STALE IN BODY items

Each is corrected somewhere, but the sentence still reads as current. Paths are under `experiments/`.

| file:line | Stale text | One-line fix |
|---|---|---|
| R434/NOTES.md:7 | "do not exclude a drift above 10⁻¹⁷ per year, because 1 + w₀ ≥ 0.0025 is enough" | need about 0.007 and it is above the no-turn cap (R442; not in R434's own corrections) |
| R434/NOTES.md:8 | "at most about 2.4×10⁻¹⁸ ... breaks it about 25 times" | 2.4 to 4.0 × 10⁻¹⁸, so 15 to 25 times (c.3) |
| R434/NOTES.md:9 | strange term "cancels" listed as a way out | unknown, either way (c.2) |
| R434/NOTES.md:100 | "Methanol: marginal at r = 1" | with f_p the limit is 4.5 × 10⁻⁷; r = 1 passes (c.5) |
| R434/NOTES.md:111-112 | "breaks methanol. Coupling × 0.6 repairs it"; "Other r were not scanned" | one sign of sin θ only; turns exist at r = 2 to 10 (c.1) |
| R435/NOTES.md:12 | cos Nθ, S ≳ 277 "is the most serious problem found" (also lines 76) | the charge-1 Higgs term, S ≈ 87, is worse (c.1) |
| R435/NOTES.md:22, 36, 61 | η ≲ 2 × 10⁻⁵⁰, 2 × 10⁻²⁸ eV², σ ≲ 2 × 10⁻¹³ eV | 1.3 × 10⁻⁵⁰, about 1 × 10⁻²⁸ eV², about 1.6 × 10⁻¹³ eV (c.3; the last two are scaled here) |
| R435/NOTES.md:39 | "kills if Z_N not gauged" | S ≳ 43 would save it (c.4) |
| R435/NOTES.md:41 | "needs c ≲ 10⁻⁵" | 10⁻³⁸ and 10⁻¹² for Planck-sensitive operators (c.2) |
| R436/NOTES.md:110 | "5.3e-6 was not found there; check the journal" | 5.3e-6 is 5e-6/0.952, the v/Λ value (R444) |
| R438/NOTES.md:8 | "(1–8)·10⁻¹⁰" | 1.2 × 10⁻¹⁰ to 2 × 10⁻⁹ (c.1) |
| R438/NOTES.md:82 | "central sum, 6 MeV" | +6 or −1.6 MeV by the sign of K_σs (c.2) |
| R439/NOTES.md:7 | "Two published points between them are missing" | they are in STO docs/bridges.md (correction) |
| R439/NOTES.md:13 | "passes the clocks in about 2 years" | 0.25 yr at 1.1 × 10⁻¹³ (correction) |
| R439/NOTES.md:20 | "started to move later, escapes it" | a later start is still bound, more weakly (correction) |
| R440/NOTES.md:18 | "Cs hyperfine reference: K_ref = ... 0.954" | 1.954 (c.2) |
| R440/NOTES.md:81, 85-86 | "I did not trace 1.5e5"; "nine times" | 0807.4943; ten times, net −9 (c.1, c.3) |
| R443/NOTES.md:11, 94 | "u,d ... 0.9e4 to 1.5e5" | u,d: 1.19e4 to 1.5e5 (c.1) |
| R443/NOTES.md:70, 77 | 2508.07266 "neglects the strange quark" | it includes it (c.1, c.2) |
| R444/NOTES.md:7, 35-36 | plan.md lines 262, 275, 346 "wrong today", lower end included | the lower end 1.4 × 10⁻¹³ and 27 do not come from the clock bound (c.1) |
| R444/NOTES.md:39 | switch-off row (b) | withdrawn (c.2) |
| R448/NOTES.md:9-10 | C = 2.40 × 10⁻¹⁶, x ≤ 2.0 × 10⁻¹⁶, 0.27, 4.5 × 10⁻¹⁷ | 2.29, 1.91, 0.30, 4.3 × 10⁻¹⁷ (c.1) |
| R448/NOTES.md:57-60 | rows "with strange quark", f_E = 0.093 | 0.093 is u,d with binding; strange is 0.13 to 0.14 (c.2) |
| R448/NOTES.md:65-67, 73-75, 81-91 | thresholds, matter-like values, "present clocks already add something", reverse table | all at f_E = 0.048; the c = 0 sentence is withdrawn (c.1, c.3) |
| R449/NOTES.md:12, 87, 105 | "at most about 0.31 of N5"; "Ω_φ < 0.10" | portal only; 0.77 and 0.015 at c = 0 (c.1) |
| R449/NOTES.md:18 | "f_E = 0.337" | c + f_E (c.1) |
| R449/NOTES.md:75 | "all of them at the upper edge" | about 93 % (c.2) |
| R450/NOTES.md:48 | "The repository's 2x10^-16 sqrt(1+w0) is 6.3x10^-17" | now 1.91 × 10⁻¹⁶, 6.0 × 10⁻¹⁷ (R448; R450 has no correction section) |

## Not checked

- No paper, STO file or earlier note was re-sourced, except R309/R317 for methanol. N2's composition factor, f_E, the Oklo nuclear numbers and every K_q are taken from the notes.
- R434's integration (rows 26 to 28), R433's two-loop estimate, R441's construction table and R435's rows for matter, (H†H)³ and portals were not recomputed; earlier reviews did.
- N-rows of R444 other than N2 and N5 (N3, N4, Th trend bounds).
- Line numbers refer to the files as read on branch research/R453-ledger-n12. No other note was edited.
