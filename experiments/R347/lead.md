# R347 · F04 · The open lead: JHEP11(2025)086

2026-12-24. Target F04 of [the plan](PLAN.md). Follows [R346](../R346/NOTES.md) and its [second review](../R346/review-2.md).

## Verdict

**No stronger clock bound. 1.04e-16 per year stands.** The paper converts the same Yb+/Cs number (Lange et al. 2021) that R346 uses. In STO's variable it gives 1.02e-16 from its rounded figures (1.03e-16 unrounded). The 1 % difference comes from its caesium coefficient and rounding, not from new data.

## Identification (certain)

V. V. Flambaum and A. J. Mansour, "Constraints on the Variation of the QCD Interaction Scale Lambda_QCD", [arXiv:2508.07266](https://arxiv.org/abs/2508.07266). The arXiv page gives the journal reference J. High Energ. Phys. 2025, 86 and DOI 10.1007/JHEP11(2025)086. Current version v4, 19 Nov 2025.

Reading depth: arXiv v4, pages 1 to 12, read as page images. The JHEP typeset version was not opened or compared. R309 had already used 2508.07266 for Oklo.

## What it publishes

- **Linear drift from clocks: yes.** Eq. (7): "delta Lambda_QCD / Lambda_QCD = (3.2 +- 3.5) x 10^-17 yr^-1" (abstract and Sec. VII say the same). Premise: "Under the minimal assumption that this gluonic channel is the sole phi interaction" (Sec. II.A). alpha and the electron mass are fixed; quark masses are held fixed.
- **Its input** (Table I): 171Yb+/133Cs, "(-3.1 +- 3.4) x 10^-17", dependence "alpha^1.93 X_q^-0.039 X_e", Ref. [36] = Lange et al., PRL 126, 011102 (2021). Sec. VII instead cites Ref. [4] (Kobayashi et al., Yb/Cs) for the same number. That is a citation slip.
- **Oscillations or dark matter bounds from clocks: none.** Dark matter appears only as motivation: a field may oscillate "as phi_0 cos(mt)". No bound against mass or frequency is given.
- **Other limits:** optical/optical pairs (Table II: Yb+ E3/E2 gives (7.2 +- 11)e-17 per year; Al+/Hg+ (3.2 +- 4.9)e-15), quasars (Table III), BBN, and Oklo (below).

## In STO's variable

x = d ln(v/Lambda_QCD)/dt. With Yukawas and v fixed, x = -d ln Lambda_QCD/dt. Rule: |central| + 2 sigma.

| From the paper | Bound on x, per year |
|---|---|
| Eq. (7), Yb+/Cs | 3.2 + 7.0 = 10.2e-17, **1.02e-16** |
| Same, unrounded with its coefficient: (3.1 + 6.8)/(1 - 0.048 + 0.009) | 1.03e-16 |
| Yb+ E3/E2 (Table II) | 2.9e-16 |

The 1.03e-16 is already a row in R346 F03 (kappa = 0.009, magnetic moment only). The paper's X_q^-0.039 leaves out the caesium radius term (-0.007) that gives kappa = 0.002. R346's choice stays. Do not replace 1.04 by 1.02.

## Does it contradict R346?

Not on the caesium or proton sensitivity used for the number. -0.039 = -0.048 + 0.009 is the same proton quark share (0.048) and a listed caesium value. Three points to keep:

1. **Sign (our reading).** At fixed quark and electron masses, Yb+/Cs rises with Lambda_QCD, so the drift -3.1 gives d ln Lambda_QCD/dt = -3.2e-17, not +3.2e-17. Table I's exponents (X_e^+1, alpha positive) fit the inverse ratio Cs/optical. The bound uses |central| and does not change.
2. **alpha exponent.** 1.93 does not match E3/Cs (R346: |K_E3 - K_Cs| = 8.78). It is close to the E2 value, 2.83 - 0.88 = 1.95. alpha is fixed here, so nothing changes.
3. **Eq. (12)** writes d m_N/m_N = 0.909 dLambda/Lambda + 0.084 dm_q/m_q + 3e-4 (...) + 0.043 dm_s/m_s. These coefficients add to 1.036; for a mass they should add to 1. It also implies a quark share of about 0.127, not the 0.048 inside Table I. If 0.127 were used, the bound would be looser (about 1.12e-16), not stronger.

## Stronger than 1.04e-16?

**From clocks: no.** **From Oklo: yes, but it is another kind of bound.** Eq. (50): "|dot Lambda_QCD / Lambda_QCD| < 1 x 10^-18 yr^-1", from |delta Lambda/Lambda| < 2e-9 over 1.8 billion years.

- It assumes a linear drift over 1.8 Gyr. It is an average over the past, not a rate measured today.
- It assumes the other constants do not vary independently, and uses a u,d-only coefficient ("delta E_r ~ 10 delta m_q/m_q MeV"). The strange term is not covered (R309).
- It is not new to this programme: R309 and R317 already carry Oklo (R317: |r| < 2.2e-18 per year, strongest row). A grep of STO's theory.md for "Oklo" found nothing.

So the N5 clock entry should stay a clock entry at 1.04e-16.

## Thorium-229 nuclear clock, 2025 and 2026

Short search; the text below the first item comes from automated page extracts, not from reading the papers.

- The paper itself (Sec. III) estimates a sensitivity about 1e4 times that of atomic clocks. That is a prospect, not a limit.
- L. Toscani De Col et al., [arXiv:2606.04997v2](https://arxiv.org/abs/2606.04997), "A thorium-229 optical nuclear clock with feedback loop": over about 23 h, "a slope of (2+-4)x10^-14 /day, consistent with 0", converted to "(2+-4)x10^-18 [10^-19] /day" for sensitivity 1e4 [1e5]. By |central| + 2 sigma this is 3.7e-15 [3.7e-16] per year. **Weaker** than 1.04e-16.
- Ooi et al., [arXiv:2507.01180](https://arxiv.org/abs/2507.01180), reproducibility over months: the abstract states no drift limit. Full text not read here; R346 (row N6) already treats Ooi et al. trends as weaker than N5.
- No published thorium drift limit stronger than 1.04e-16 per year was found. Not found is not proof of absence.

## Not checked

JHEP typeset text; Tables II and III arithmetic; BBN numbers; the Oklo inputs; any joint fit of clock pairs.
