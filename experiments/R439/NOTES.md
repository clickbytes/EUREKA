# R439: should STO name the Oklo limit?

[Plan](PLAN.md). 2026-12-25. Coordinator's reading of STO `main` 1e99ddb4889c7d97223ec4f6ae617697d73b9d93, `docs/theory.md`, `README.md`, `docs/plan.md`. Not reviewed. Nothing was written to STO.

## Verdict

**No sentence of STO is false because of Oklo. The list of bounds is incomplete in a way a reader would want to know.** STO lists bounds on v/Λ_QCD "epoch by epoch" (N5): clocks today, quasars at z = 2 to 4, the microwave background. Two published points between them are missing: the Oklo reactor (1.8 billion years ago) and methanol in a lensing galaxy (z = 0.89). For a drift that has been steady since Oklo, the reactor is about 47 times stricter than the clocks, under a nuclear model that covers the u and d quarks only ([R438](../R438/NOTES.md)).

| STO sentence | Still true? | Comment |
|---|---|---|
| N5: "Bounds on ln(v/Λ) epoch by epoch: clocks today … quasars … CMB + BAO" | yes | incomplete: no Oklo, no methanol |
| O6: "Non-universal scale breaking today is below … 1.04 × 10⁻¹⁶ per year (clocks)" | yes | a bound on today's rate; Oklo bounds a difference over time, not today's rate |
| O6: "The sharpest coming test is the ²²⁹Th nuclear clock … sign and size of both coefficients are not established" | yes, with its own caveat | [R440](../R440/NOTES.md): at K_q near 10⁴ it passes the clocks in about 2 years and the Oklo level in about a decade at the stability reported so far; nothing can be said if K_q is much smaller |
| Table row "²²⁹Th against ⁸⁷Sr (coming): time to reach N5 not established" | yes | reaching N5 is not the interesting mark for a steady drift; the Oklo level is |
| README: "which current experiments bound and a ²²⁹Th nuclear clock is expected to test" | yes | — |
| "For a field coupled linearly, a larger shift in the early universe is allowed only if it switches off by z ≈ 4" | yes | with methanol and Oklo the same reasoning reaches to z ≈ 0.9 and 0.14 ([R317](../R317/NOTES.md)) |

## Why Oklo does not replace N5

- It limits the difference of v/Λ_QCD between then and now. A field that moved and came back, or that started to move later, escapes it. Clocks limit the rate today whatever the history.
- Its nuclear input is uncertain. The published number 4 × 10⁻⁹ uses the u and d quarks only, with at least a factor 2 of stated uncertainty. With the strange quark, whose sign and size are not known, the honest range is 10⁻¹⁰ to 10⁻⁸ (R438).
- It assumes α fixed, as N5 does.

## Proposal for the author (not applied)

Add one sentence to N5 and one row to the O6 table. Text in [proposal.md](proposal.md). The numbers would need a line in STO's `proofs/core_numbers.py` and a test, as STO does for every bound; that is not written here.

## Not checked

`docs/material-time` and the proofs were not searched for other uses of N5. The proposal was not tested against STO's test suite. The choice to change STO is the owner's.
