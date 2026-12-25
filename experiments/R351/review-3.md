# R351 review 3: the construction for selection rule + global closure

2026-12-25. Final check of the corrected NOTES, F03. Derived by hand (the notes were open, so not blind). check.py not rerun. No novelty claim.

## OK

- Identity (C), the bang and crunch signs, and k > 0 from the closure alone. The split U = V + Λ_res/κ is right.
- Expansion: κφ'² = 2(-Ḣ + k/a²) - κρ and κU = Ḣ + 3H² + 2k/a² - κρ/2 follow from the Friedmann and acceleration equations. ρ + p = φ'² + ρ ≥ 0, so the null energy condition holds. Its contribution to Q has no fixed sign.
- Static phase: needs κρ_total = 3k/a² and p_total = -ρ_total/3. Dust plus scalar gives κφ'² = 2k/a² - κρ > 0 and κU = 2k/a² - κρ/2 > 0 for a > a*. With U flat on the new field values and β = 0 it is an exact solution for any duration τ. It adds +k a_L τ to Q.
- Kinetic collapse with cutoff: a²ȧ = -C, a finite negative logarithm plus the negative end term, independent of τ.
- The barrier: the maximum of k/a² - κD/(3a³) is at a*, and the condition Ω_DE > 4|Ω_K|³/(27 Ω_m²) follows exactly.
- Q_rest < 0: τ = -Q_rest/(k a_L) balances it.

## ERROR: Q_rest > 0

"Make the collapse faster ... this lowers Q without bound" is false with a density cutoff. With |H| ≤ H_c = (κρ_cut/3)^(1/2), one monotonic collapse from a_L lowers Q by at most a_L³ H_c (integral plus end term). The balance does exist, by another route, with no new premise.

Replace the sentence "If it is positive, make the collapse faster ... gives Q = 0." with:

> If it is positive, choose a_L > 20 a* and add cycles before the collapse. Each goes from a_L down to a₁ (2a* < a₁ < a_L/10) and back, following ȧ² = (k/2)(a²/a₁² - 1) with a quick smooth turn at a_L. There κφ'² = k/a² - κD/a³ > 0, H² ≤ k/(2a₁²), and each half adds about (a₁k/ω)(S - S³/6) < 0, with ω² = k/(2a₁²) and S² = a_L²/a₁² - 1. After enough cycles Q is negative, and a static phase with τ = -Q/(k a_L) closes it.

So a balance exists for either sign of the rest. (Hand argument; smooth joins assumed as in the rest of F03.)

## GAP: the added premise is sufficient, not necessary

"ρ_φ cannot grow while the space expands" uses β = 0. With free masses on new values (F01), βφ' < 0 feeds the field from the dust and can lower the barrier.

- Replace "**Added premise (step 1).** With φ'² ≥ 0" with "**Added premise (step 1).** With β = 0 in the future (a choice of this construction) and φ'² ≥ 0".
- Replace "So review-2's \"any U₀ and any matter density\" is too wide." with "So with β = 0 review-2's \"any U₀ and any matter density\" is too wide. Below the threshold the case is open: masses that fall on new field values were not examined."
- Replace "Under these premises, the measured past (drift, total dark energy, curvature size, density) is not restricted" with "Under these premises and above that threshold, the measured past (drift, total dark energy, curvature size, density) is not restricted".

## WORDING

Replace "step 3 need not be stable (theory.md H13)." with "steps 2 and 3 need not be stable (the static phase is of Einstein's type and needs exactly tuned data; theory.md H13)."

## Verdict

K3 as worded stands, with the two repairs above. The closed history is shown to exist, not to be stable or natural.
