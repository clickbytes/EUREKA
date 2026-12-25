# Session 60 · The thorium number, an audit of STO's bounds, and a correction of our own

2026-12-25 · [Evidence](EVIDENCE.md) · [Session 59](session-59.md) · [Decision 16](../docs/roadmaps/DECISIONS.md) · STO `main` 1e99ddb4889c7d97223ec4f6ae617697d73b9d93; proposed STO branch 867415b818779cd888e232e5220be46123feafc9, not merged

Three workers, one reviewer, one coordinator.

| Question | Answer | Evidence |
|---|---|---|
| What is established about the thorium clock's sensitivity K_q? | Neither its sign nor its size. Printed values run from 0.9 × 10⁴ to 1.5 × 10⁵ and none is a lower bound. | E-398 · [R443](../experiments/R443/NOTES.md) |
| Do STO's bounds agree with the published numbers? | The bounds do. Six figures in STO's plan are stale. | E-399 · [R444](../experiments/R444/NOTES.md) |
| Do R439 and R441 hold? | R441 yes. R439's headline was false. | E-400 · [R445](../experiments/R445/review.md) |
| Does P186 need a change? | One addition, made: revision 3 names Oklo. | E-401 · [R446](../experiments/R446/NOTES.md) |
| What must the owner decide? | Five items, [in Polish](../experiments/R447/LIST-PL.md). | E-402 · [R447](../experiments/R447/NOTES.md) |

**Correction of session 59.** We wrote that STO does not mention the Oklo limit. It does, in `docs/bridges.md`, with the right conditions. The coordinator had searched three files only. An auditor and a reviewer found this independently. R437, R439, session 59 and P186 are corrected; the proposal for STO shrank to carrying two existing rows into the main table.

**For STO.** Pull request 122 (STO-CORR-02) does that and marks the stale figures. Tested in the local CI. It waits for the owner.

**Limits.** No physicist has read any of this. R443 and R444 were not reviewed. Two remarks of R443 on printed formulas in published papers are unconfirmed observations.
