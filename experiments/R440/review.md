# R440 review

2026-12-25. Independent reviewer. [Notes](NOTES.md) were not edited. `check.py` passes.

**Verdict.** The formula, the table and the α-leak arithmetic are right and the conclusion is properly conditional, but three statements need correction.

## MUST

1. **1.5·10⁵ is traceable.** It is Flambaum–Wiringa, arXiv:0807.4943 (abstract and Eq. 7, for a 7.6 eV transition), already used in R438. It is u, d only; the paper excludes the strange quark. Replace "I did not trace".
2. **"Cs hyperfine reference: K_ref = 0.954" is wrong.** Relative to Λ, f_Cs carries m_e/Λ times m_e/m_p, so K_ref = 1.954 and K_eff = |K_q − 1.954|. The 0.954 is K_eff of Cs against an optical line (used correctly in the atomic section). The table uses |K_q| + 1, so no number there changes.
3. **"The strange term is nine times the u,d sum with the opposite sign"** is wrong: it is ten times (+1 against −10); the *net* is −9 times.

## SHOULD

- The −3.8·10⁵ rests on K_σs = 0.54 (singlet σ), which R438 says later work does not support. The same eq. (9), rescaled, gives an α coefficient of about 1.7·10⁵ against today's K_α = 5900, so the model should not be used for size. Say "my rescaling" in the strange paragraph too.
- "The Oklo level" 2.2·10⁻¹⁸ /yr is nominal. R438 allows about 5.6·10⁻²⁰ to 5.6·10⁻¹⁸; at the strict end every T is about 40 times longer. Put this in the verdict and the last section.
- "Leading candidate for the first present-day test" is not supported by a survey. Say "could, if the conditions hold".
- K_q table: add 2508.07266 eq. (35) (rough; 0.9·10⁴ on m_q, −4.2·10⁴ on Λ, reported in R436). The relation 1.45(K_α − 1) with the revised K_α would give +8.6·10³.
- α leak: at |K_q/K_α| = 0.35 the α uncertainty alone uses the whole Oklo budget, so it is a minimum, not "well enough". With K_α at +2σ (10500) it is 0.63.
- Atomic clocks use u, d only (0.954). With the strange quark following v, 1 − f_p is 0.89–0.91 (R309, R317), and the limit is about 1.10·10⁻¹⁶. The molecular 0.48 is half of 0.952 (own derivation; say so).

## Holds

- T = 2√2 σ/(r K_eff); slope factor for n points.
- Entries recomputed: (1.19·10⁴, 1.1·10⁻¹³, 2.2·10⁻¹⁸) 11.9 yr; (10³, 10⁻¹², 1.04·10⁻¹⁶) 27 yr; (10², 10⁻¹⁵, 4·10⁻¹⁸) 7.0 yr.
- Yb⁺/Cs K_eff = 0.954 = 0.952 + 0.002, almost all from m_e/m_p; matches R436.
- Optical/optical at fixed α: essentially no r sensitivity (only small nuclear-size and nuclear-mass effects).
- α leak: |2.4| + 2×2.7 = 7.8·10⁻¹⁹; times 5900/|K_q| gives 3.9·10⁻¹⁹, 4.6·10⁻¹⁸, 4.6·10⁻¹⁷; threshold 0.354.
- Rescaling arithmetic 4.2·10⁴ and −3.8·10⁵, marked as the worker's in the table.
- "What can be said today" is otherwise fairly conditional.

## Sources checked

Passages read in pdftotext copies: 0807.4943, physics/0604188 (eqs. 5–9), 2112.13195 (Table I, eqs. 4–5), 2010.06620 (−3.1(3.4)·10⁻¹⁷), 2606.04997 (slope), 2507.01180 v1 (280 Hz, 1.4·10⁻¹³). The journal value 220 Hz = 1.1·10⁻¹³ over seven months: search summary only (the PDF did not download here either). Not checked: 1110.2490, 2409.11590, 2303.04789, the α-drift preprint 2609.26775.
