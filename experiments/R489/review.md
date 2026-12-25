# R489: review of R485 to R488

## Part 1: R486 and the two N12 notes in STO at afe2c769

2026-12-25. Independent reviewer. [Check](check.py) (about 1 minute, ends `PASS R489`): own integration to today, then mutations of R486's program. STO read by `git show` only.

**Verdict.** R486 holds: every printed number is reproduced for the stated inputs. Two points in the STO notes must be corrected before merge: the baryon weight, and the reading behind 2.0 to 2.4σ.

| Question | Verdict |
|---|---|
| 1. Baryon weight | **MUST.** f_X as the note defines it includes the strange quark: 0.093 to 0.109 (R458, R464), not 0.048. "2 % or less" then fails. R463 and R466 used 0.048 (R463 estimated only helium binding, about 0.056); neither raised the strange term. STO already states this caveat at N5. |
| 2. Mass range | **SHOULD.** The percentages are over the free window (7.4×10⁻³⁰ to 5.08×10⁻²⁹ eV). At the moved lower edges the lowering is 13 % (C = 0.25) and 47 % (C = 1). Say so in five words. |
| 3. 2.0 to 2.4σ | **MUST.** The row's δv_rec is the frozen value (QF4: frozen at φ_ini; C ≥ 0.25 gives φ_ini = 0.28 M). For a frozen 1 % the result is 1.4 to 1.7σ at every mass. 2.0 to 2.4σ holds only if 1 % is the value at z = 1100 near the upper edge. L17 is quoted correctly: −0.48 to +0.86 %, confidence level not stated; STO's 1.2σ is the 1σ reading. |
| 4. The program | **Holds.** It imports no earlier check; equations and method follow R463 and R469, so it is a re-implementation, not an independent derivation. Docstrings are true. check.py has teeth: 8 of 11 mutations fail. |

### Numbers (lowering of today's envelope, per cent, over the free window)

| f | c = 0, C = 0.25 | c = 2/7, C = 0.25 | c = 2/7, C = 1 |
|---|---|---|---|
| 0.048 (R486: the same) | 1.1 to 1.9 | 7.3 to 12.4 | 26.5 to 41.6 |
| 0.093 | 2.1 to 3.6 | 8.3 to 13.9 | 29.6 to 45.9 |
| 0.109 | 2.5 to 4.2 | 8.6 to 14.5 | 30.6 to 47.3 |
| 0.117 (with helium binding, rough) | 2.6 to 4.5 | 8.8 to 14.8 | 31.1 to 48.0 |

The annihilation factor (1.11 to 1.32) does not depend on f. With the 1 % at z = 1100, the strange term moves 1.97 to 2.41σ by at most 0.03. Shared dark matter: 36 to 55 % at C = 0.25.

R486's suggested ranges (8 to 15 %, 29 to 48 %, "about 4 %") are close; the ones below follow 0.093 to 0.109.

### SHOULD (program)

- check.py tests the annihilation factor only for c = 0, so `q_e = 1 + c` is untested. Removing the Σ/2 friction term or the Hubble term in ω also passes: both are below the printed precision.
- `quadratic_medium.py` repeats H₀, Ω and the drift bound from `core_numbers.py`; import them if it moves to STO.

### Paste-ready text for docs/theory.md, row N12

First note:

> *Noted (2026-12-25): the field is treated as free. Cosmic matter adds to its mass squared 3CH₀²Σ(c + f_X)Ω_X/a³, where c = d ln(Λ_QCD/M_Pl)/du, f_X = d ln(m_X/Λ_QCD)/du for matter of kind X and u = ln(v/Λ_QCD); for cosmic baryons f is about 0.048 from the u and d quarks and about 0.09 to 0.11 with the strange quark. With baryons only and C > 0, at the free window's masses, today's envelope is lower than the free one by 2 % or less (about 4 % with the strange quark) for c = 0 and C = 0.25; for c = 2/7 by 7 to 12 % (8 to 14 %) at C = 0.25 and 27 to 42 % (30 to 47 %) at C = 1, and the lower mass edge moves down. If dark matter shares the coupling the effect is several times larger. The vacuum-energy mass of a field coupled to v is assumed cancelled (EUREKA R463, R466, R471, R486).*

Second note:

> *Noted (2026-12-25): the shift at nucleosynthesis is not the one at recombination. The electron-positron plasma lowers the field during annihilation; for C = 0.25 and c = 0 the shift at nucleosynthesis is 1.1 to 1.3 times the value left afterwards. For a frozen value of 1 %, as δv_rec is used in this row, and with the BBN window's quoted interval read as 1σ, 1.2σ becomes about 1.4 to 1.7σ. If 1 % is instead the value at z = 1100, then near the upper mass edge, where the field has rolled to about 0.73 of the frozen value, it is about 2.0 to 2.4σ. The 3.3σ figure was not recomputed. This weakens agreement and excludes nothing; a time-dependent v was not run through a nucleosynthesis code (EUREKA R469, R471).*

Cite R486 only once it is committed, and pin its commit in FINDINGS.

## Part 2

2026-12-25. Same reviewer. Papers opened from arXiv (text, passages): 2602.02815, 2610.35947, 0807.4943v2, 2508.07266v4, 1807.00824, 1706.07415; downloads deleted. STO read by `git` only. CI was not rerun.

**No MUST item in A to D. STO pull request 123: merge at b7ded877 once the EUREKA records it cites (commit 53c00a34, now only on `origin/research/R485-reading`) are on EUREKA main. Fix A1 first if another commit is made.**

### A. STO b7ded877: holds

- Ross et al. eq. (2) is 0.66 ± 0.61 fm/s² (1σ); 5.9 mm/s² is theirs. η = (1.12 ± 1.03)×10⁻¹³. Their 2.1×10⁻¹³ equals 2σ without the central value; the code's |central| + 2σ = 3.2×10⁻¹³ is the more cautious.
- Replacing the 2012 Be-Al is fair: an upgraded balance and data of 2024 to 2025, so independent of the 2012 run that still supplies Be-Ti. Combining both Be-Al values would give slightly stronger limits (3.1×10⁻⁵, joint 2.9×10⁻⁵).
- Recomputed: ratios 1.28×10⁵, 3.65×10⁵, 1.40×10⁵; single 3.3×10⁻⁵; joint 3.1×10⁻⁵; floor factor 790; decaying shift 1.3×10⁻⁵. All printed values agree.
- No leftover 5×10⁻⁵, 500 or 2×10⁻⁵ from the old result in STO; the one "5 × 10⁻⁵" in FINDINGS names it as the old value. N row cell counts are right.

SHOULD:

1. FINDINGS, STO-CORR-04: "...found 5 × 10⁻⁵ (R485), so N10's floor..." reads as if the floor factor followed from the old records. Write: "(R485). N10's floor d > 0.026 is therefore about 800 times too large at any excursion."
2. The paper does not say whether Δa is Be minus Al. The single limits do not care; the joint fit does: with the sign flipped it is 2.0×10⁻⁵, not 3.1×10⁻⁵. The printed value is the weaker one. Add to the comment at `core_numbers.py`: "sign taken as Be minus Al, which the paper does not state; the other sign gives a stronger joint limit".
3. N4: "about 3 × 10⁻⁵ (joint fit 3 × 10⁻⁵)" looks like a slip. Write "(3.3 × 10⁻⁵ from the strongest single limit, 3.1 × 10⁻⁵ from the joint fit)" and update the test.
4. FINDINGS: after "31 to 150 with no nuclear-binding dependence" add "(with the 2012 Be-Al value)". "come from R486 and R489 (one program and its review), from R463..." should read "are recomputed in R486 and R489 (one program and its review) after R463...".

### B. R485: holds

"Not found by this search", with "not a statement that no such limit is in print", is fair. Spot check of arXiv:2610.35947: one Earth-like source charge in the equivalence-principle rows and a two-charge fit; no solar source in the text searched. It does not defeat the verdict.

### C. R487: holds

- Sign: −1.04 × (−0.22 + 1.45) = −1.28 MeV, K = −1.7×10⁵ at 7.6 eV. The printed inputs (E_so ≈ −1.04 MeV, coefficients −0.22 and −1.45, prefactor +1.3×10⁵, eq. (6) +1.2 MeV) are as quoted.
- Coefficients: the paper prints ΔE(m_N) ≈ 12, ΔE(m_π) ≈ −6 and omits V and Δ. With eqs. (12), (13) this gives 7.91 and −1.48, sum 6.4; eq. (35) then has −5.4. The attribution to truncation follows from 12 − 6 ≠ 1.
- The wording is fair: it says "arXiv versions", labels its readings and says the journal text was not seen.

### D. R488: holds

- Actions at f = M: π√6/4 = 1.92, π√6/8 = 0.96. Hebecker et al. print 1.92 as the full wormhole (eq. 12) and weight the potential by half of it. Alonso and Urbano call 1.92 the half-wormhole and say themselves that this is a factor 2 above others.
- Gauged Z₁₀: Φ Σ_k ω^k |H_k|² is invariant and of dimension 3; the coupling needed is about ε²/f = 3×10⁻²⁰ GeV. Correct.
- Question 5 is right. SHOULD: say "(with a fixed radial mode)" after "Einstein-gravity wormholes", and add that the axion weak gravity conjecture expects instantons with action below about 1.9, which the construction would have to deal with. In R488, "a difference of conventions" is better "a disagreement between the papers that we did not resolve".
