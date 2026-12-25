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
