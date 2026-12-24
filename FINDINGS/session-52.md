# Session 52 · Roadmap 7: all corrections for STO in one list

2026-12-24 · [List](../experiments/R347/LIST.md) · [Run R347](../experiments/R347/NOTES.md) · [Evidence](EVIDENCE.md) · [Session 51](session-51.md)

Can the author of STO accept or reject every correction in one place?

**Answer: yes.** The [list](../experiments/R347/LIST.md) has 25 corrections, 10 choices (11 since [session 53](session-53.md)) and one question. A short [Polish version](../experiments/R347/LIST-PL.md) is for the author. Every item says what changes if it is refused. Patches are ready for both forms of the closure. **Nothing was applied to STO.**

## What came out

| Result | Status | Evidence |
|---|---|---|
| The patches apply cleanly to the pinned STO commit. The tests that ran on a reduced copy give the same result before and after: 172 passed, and the same 28 failed because data were left out of the copy. Three test files could not run there. | check | E-302 · [R347](../experiments/R347/NOTES.md) |
| With the corrected clock bound, one registered prediction of STO fails in one variant. It said that an allowed mass range is narrower than one factor of ten. In the sudden variant it is 1.02 powers of ten wide. In the free-field variant the prediction still holds. The registered conditions that would end the model are not met. | recomputed by a second worker | E-302 · [R347](../experiments/R347/NOTES.md) |
| A paper of 2025 on the strong scale and clocks gives no stronger bound. It uses the same clock data. | reading | E-302 · [lead](../experiments/R347/lead.md) |
| A [letter](../experiments/R347/letter.md) for an outside physicist, with one question. Replaced in [session 53](session-53.md). | draft, not sent | E-302 |

## What failed or was corrected

- The first patches corrected a sentence in one file and left its opposite in another.
- One new sentence spoke for the author. It is now a choice.
- The margin of the failed prediction is small. A change of 5 % in one input reverses it. The original score stays, with a dated second score.

## Limits

STO's full test suite was not run on the full data. Reviews were done by separate workers inside this project, not by peers.

~~~sh
.venv/bin/python -B experiments/R347/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The author of STO answers the list.
