# R439: should STO name the Oklo limit?

[Plan](PLAN.md). 2026-12-25. Coordinator's reading of STO `main` 1e99ddb4889c7d97223ec4f6ae617697d73b9d93, `docs/theory.md`, `README.md`, `docs/plan.md`. Not reviewed. Nothing was written to STO. **Some sentences in the body are superseded: see the reader's note at the end.**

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

## Correction (coordinator, 2026-12-25, after [R444](../R444/NOTES.md))

**The verdict above was wrong in one point.** STO does list Oklo, methanol and helium: in `docs/bridges.md`, lines 45 to 47, with the u, d restriction and the second Oklo solution stated. The coordinator had searched only `docs/theory.md`, `docs/plan.md` and `README.md`. What is true: the N5 row and the O6 table of `docs/theory.md`, and `proofs/core_numbers.py`, do not carry these rows.

So the proposal shrinks: carry the two rows that `docs/bridges.md` already has into the N5 row and the O6 table of `docs/theory.md`, and add there the caveat that `docs/bridges.md` states. [proposal.md](proposal.md) is rewritten accordingly. Also wrong above: a thorium clock passes the clock limit in about 0.25 years at the 1.1 × 10⁻¹³ stability reported so far; 2.3 years is the figure at 10⁻¹² ([R440](../R440/NOTES.md)).

R444 found more for the owner's list: six stale numbers in `docs/plan.md` that still rest on the old clock bound, and the clock bound's proton share, which leaves out the strange quark.

The [review](../R445/review.md) found the same error independently and three more points, all accepted: the limit is on the net change since then, so a later start is still bound, only more weakly; the proposal must keep the caveat that there is no rigorous upper limit; "2.2 × 10⁻¹⁸ per year" is an average rate, not today's rate. The comment on "switches off by z ≈ 4" in the table above is withdrawn: R444 and the review disagree on it, and it is not needed.

## Reader's note from the ledger (coordinator, 2026-12-25)

The body sentence that two published points are missing from STO is wrong: they are in STO's docs/bridges.md. The correction is recorded further up in this note; this line repeats it so that the first paragraph is not read alone. See [the ledger](../R453/NOTES.md) for the values in force.
