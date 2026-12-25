# R455 notes: methanol and Oklo rows in STO's proofs

E-410 · 2026-12-25 · [Plan](PLAN.md). Not blind. No new physics or novelty claim. Scratch clone of STO, branch `research/eureka-bounds-2026-12-25`, head 3023342. Changes are uncommitted. Not reviewed.

## Verdict

Both rows are computed and tested; the plan's fail test did not trigger. One limit on this: the Oklo number is a **published summary entered as a constant**, not derived from one resonance-shift limit.

## Added

| Where (in the clone) | What |
|---|---|
| `proofs/core_numbers.py:181-228` | constants `METHANOL_MU`, `OKLO_*`; `methanol_bound`, `oklo_bound`, `oklo_single_analyses`, `oklo_second_solution`, `oklo_mean_rate` |
| `proofs/core_numbers.py:432-433` | the two rows printed with the N5 list |
| `tests/test_proofs.py:72-102` | `test_methanol_row`, `test_oklo_row`; they parse the N5 row and the O6 table rows of `docs/theory.md` |
| `docs/theory.md:154` | "two more points, not used in the proofs" became "two more points" |
| `docs/theory.md:171, 179, 180` | lead-in exception removed; source column of both rows now "N5" |

The rows are separate functions, not entries of `n5_epochs()`, so `tools/figures.py` and its figures are unchanged. `tests/test_tables.py` only counts table cells and has no row registry.

## Inputs

| Input | Value | Source as held in the repository or EUREKA |
|---|---|---|
| methanol, m_p/m_e limit | 4e-7 (2 sigma), z = 0.886 | Kanekar et al., arXiv:1412.7757, abstract ([R309](../R309/NOTES.md); STO `docs/bridges.md:45`) |
| proton quark-mass share | 0.048 | the file's `P_HIGGS_FRACTION` (Damour and Donoghue eq. 64) |
| Oklo, \|dX_q/X_q\| | < 4e-9 | Flambaum and Wiringa, arXiv:0807.4943, authors' summary (R309, [R438](../R438/NOTES.md); `docs/bridges.md:46`) |
| resonance coefficient | 10 MeV | same paper (R438) |
| shift limits | 20; -73..62; -11.6..26 meV; second solution -101.9..-79.6 meV | as quoted in that paper (R438) |
| age | 1.8e9 yr | R438 |

No web search was made and no paper was reopened.

## Computed against printed

| Quantity | Computed | Printed in `theory.md` |
|---|---|---|
| methanol | 4.20e-7 | 4.2 × 10⁻⁷ |
| Oklo (identity u = dln X_q) | 4e-9 | 4 × 10⁻⁹ |
| second solution | 1.02e-8 | about 1 × 10⁻⁸ |
| average rate | 2.22e-18 /yr | 2.2 × 10⁻¹⁸ per year |
| clock bound / average rate | 46.8 | 47 |
| single shift limits / 10 MeV | 2.0e-9, 7.3e-9, 2.6e-9 | not printed; they bracket 4e-9 |

## Tests

The clone is sparse (`docs/material-time` excluded), so `python3 -m pytest -q` in it stops with 3 collection errors, with or without this change. The full suite was run on throwaway copies of HEAD in the scratchpad (`git archive`, plus the `docs/material-time` top-level files and linked files), system `python3` 3.13.5. The EUREKA `.venv` has no pytest.

| | passed | skipped | failed |
|---|---|---|---|
| before (HEAD) | 218 | 2 | 0 |
| after | 220 | 2 | 0 |

## Diff

```
 docs/theory.md         |  8 ++++----
 proofs/core_numbers.py | 52 ++++++++++++++++++++++++++++++++++++++++++++++++++
 tests/test_proofs.py   | 32 +++++++++++++++++++++++++++++++
 3 files changed, 88 insertions(+), 4 deletions(-)
```

## Not done

- No derivation of 4e-9 from a single shift limit: none of the quoted limits gives it, and no combined limit is held.
- The strange-quark range in the N5 row (10⁻¹⁰ to 10⁻⁸) is not computed. It is a spread of model estimates.
- STO `FINDINGS.md` (entry STO-CORR-02) still says the two rows are not in the proofs. It is append-only and needs a dated follow-up from the coordinator.
- Document build and local CI were not run.
