# R337 · Review 1

2026-12-24. Independent review. Derived first (notes and check.py opened afterwards). One review; a conclusion about STO needs a second. Units as in NOTES (J = (1/6) ∫a^3 R dt).

## Verdicts

| Target | Verdict |
|---|---|
| F01 count | OK |
| F02 how finely | Accept as estimates. GAP: the plan's "largest relative change for each number" is not measured. |
| F03 price is not forced with a cut | **Accept with corrections.** The mechanism and the two quoted roots are right. The proposition lacks a continuity premise. The closeness to L_c is not general, and the case L < 0 breaks the dominant energy condition. |
| F04 count not lowered | OK |

## Derivation before reading

- Floor L, a^3 u constant, dust, closed: a'^2 = -k + C/(3a) + R/(3a^2) + K^2/a^4 + L a^2/3. It has a turn exactly when L < L_c (L_c = 4k^3/C^2 for K = 0, lower for K > 0). Recollapse is then certain.
- At fixed cut the cost is finite. As L -> L_c the time grows like (1/sqrt(L_c)) ln(1/delta), delta = 1 - L/L_c, and the integrand is positive there (R = 6k/a^2). So J -> +infinity. If J(0) < 0 there is a root in (0, L_c). The cost grows like K ln X / 6, so J(0) < 0 for **every cut above some density**.
- Each e-fold of 1/delta adds sqrt(k) a_c^2 to J (a_c = C/(2k)). So delta ~ exp(-(cost - gain)/(sqrt(k) a_c^2)), and delta ~ X^(-K/(6 sqrt(k) a_c^2)). The exponent grows like K k^(3/2). No cut-free limit exists: delta -> 0 and the age diverges.

My own quadrature (separate code, not in the repository; expansion of the R336 n = 6 family, free field on a zero floor in the collapse, L >= 0 or L < 0 as found):

| k | a_t | cut X | L/L_c at root | a_max / (Om/k) | age · k^(3/2)/Om |
|---|---|---|---|---|---|
| 0.001 | 2 | 1e60 | -16 | 0.57 | 1.07 |
| 0.001 | 6 | 1e60 | 0.047 | 1.01 | 3.1 |
| 0.001 | 6 | 1e122 | 0.68 | 1.16 | not computed |
| 0.001 | 10.17 | 1e60 | 0.980 | 1.45 | 7.6 |
| 0.001 | 10.17 | 1e122 | 0.9990 | 1.53 | 11.9 |
| 0.001 | 20 | 1e60 | delta below 1e-7 | | |
| 0.0031 | 10.17 | 1e60 | delta = 1.5e-6 | 2.17 | 22.6 |
| 0.0031 | 10.17 | 1e122 | delta below 1e-7 | | |
| 0.0001 | 10.17 | 1e60 | -6.6 | 0.69 | 1.49 |

The two roots of NOTES (delta = 0.020 and 0.0010) are reproduced. All rows computed satisfy a_max >= 0.516 Om/k and age >= 0.913 Om k^(-3/2). check.py passes.

## Is the closeness to L_c a fine tuning?

No input is dialled: L is the output of the closure equation, and in the rows with 0 < L < L_c, changing a_t, rho_b or k by order one only moves L. So in the sense of R333 F04 the price is not forced. But three limits belong in the text.

1. The closeness is not a general feature. It runs from none (L < 0) to delta far below 1e-7.
2. L itself is unobservably small (about 1e-9 of today's density). Today's dark energy is the step height, which the closure does not give. As a prediction about today it is empty. What it does fix (the length of the history) depends on the undeclared cut.
3. When delta is tiny, turn or escape is decided by a relative change of order delta. A uniform model includes this; a clumpy universe need not. So small delta loads the homogeneity premise.

## Findings

**E1 · ERROR (plain summary, sentence 3 and 4).** Replace "In the example (curvature 0.001) that constant ... not to the closure as such." with:

> In the example (curvature 0.001, step position a_t = 10.17) that constant is within 2 per cent (cut at 1e60) or 0.1 per cent (Planck cut) of the critical value, and no input number is tuned to make the closure hold. This closeness is not general: other step positions or curvatures give anything from a negative constant (which needs w > 1) to a distance from the critical value far below one part in a million. So, inside this uniform model, a tuned input is not forced by the closure once a cut is stated; the exact conditions of R336 come from asking for a cut-free answer.

**G1 · GAP (F03, premises).** V is only C1, so solutions need not be unique or continuous in L (the R336 n = 6 start is exactly such a case). "J is continuous in L" does not follow. Add the premise:

> - The history from rest, up to the floor, exists for every L in [0, L_c], depends continuously on L (for example V' is Lipschitz along the path and the start is unique), and reaches the floor before any turn.

and add: "K and a1 depend weakly on L; L_c is the first L at which f_L, with its own K(L), has a double zero." K > 0 need not be a premise: d(a^3 u)/dt = -a^3 V' >= 0 from rest, and it is positive if the field moves.

**G2 · GAP (F03, every cut).** Add after the proof:

> The cost of the moving end grows like (K/6) ln X, the rest of J(0) does not depend on X. So J(0) < 0, and a root in (0, L_c), holds for every cut above some density. As X grows the root tends to L_c and the age grows like ln X: there is no cut-free history.

**E2 · ERROR (F03, bullet "J(0) < 0").** Replace with:

> - **J(0) < 0** is exactly the case where the logarithm beats the gain. If J(0) > 0 the root needs L < 0. Then the floor has w > 1 (rho = u^2/2 + L, p = u^2/2 - L), so by R333 F04 note 6 it is not used for a conclusion about STO. Examples (review 1 quadrature): k = 0.001 with a_t = 2 gives L = -16 L_c; k = 0.0001 with a_t = 10.17 gives L = -6.6 L_c. So the clean case is a one-sided condition on the step and the curvature (K ln X large against the gain). It is an inequality, not a tuning.

**W1 · WORDING (F03, "How long").** After "f = K/(sqrt(k) a_c^2) is about 0.1." add:

> This holds for this a_t and k. f grows like a_t^3 k^(3/2): at k = 0.0031, or a_t = 20, delta is 1e-6 or far smaller, and there the K^2/a^4 term also moves L_c and a_c well away from the dust values.

**W2 · WORDING (F03, "What the example does not remove", first bullet).** R336 F06 already has a candidate start without the cusp. Replace the second sentence with:

> The exponent 4+6 mix of R336 F06 (not reviewed) has V'(phi_b) not zero and a unique start, and falls like a^-6 late, so it is the natural exact instance; it was not computed here.

**W3 · WORDING (F03, "L itself is extremely special").** Replace the bullet with:

> - L is the output of the closure, not a dial. It is below 4.5e-9 H0^2, so no observation today sees it; today's dark energy is the step height, which the closure does not give. The history length depends on L strongly and on the cut through ln X. In the local form L would be a tuned number.

**G3 · GAP (F02).** Add at the end of F02: "These are estimates. The largest relative change of each number in the sense of R333 F04 was not measured. In the flat-floor case it is of order one for changes that keep J(0) < 0."

**W4 · WORDING (RUN-001, F03 row).** "with a cut, tuning is not forced: conditional proposition (flat floor, J(0) < 0), plus an idealized quadrature example".

## OK

- F01, including "a potential that only falls can never meet them" (∫a^3 V' dt < 0 if the field moves).
- Convexity, one turn, divergence J -> +infinity, the e-fold rate sqrt(k) a_c^2, the cut cost (K/6) ln(X a1^6/K^2) + K.
- The join estimate 1e-8 (the potential tail falls like a^-12; the a^-6 kinetic part is already in K^2/a^4).
- F04.

## Not checked

Inhomogeneity; a smooth-start instance; J(0) > 0 in general (only the rows above); uniqueness of the root; the perturbation numbers quoted from R336 review 2.
