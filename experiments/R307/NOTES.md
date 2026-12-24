# R307 · What repeats across the fields?

2026-12-24. [Plan](PLAN.md) · [Cards](../../translation/) · [Check](check.py) · Status: CONDITIONAL. Written by the coordinator, who also set the final status rule of the cards.

The input is the set of 45 reviewed cards with 115 dimensionless response rows. Fixed throughout: α, Yukawa couplings, pure numbers, and what each card names. The share of the proton mass that follows v is `fp`.

## F01 · The whole table has two directions

Each row says how one dimensionless quantity responds to v, Λ and the Planck mass M. A dimensionless quantity cannot change when all three are scaled together, so its three powers add to zero. At most two independent directions are left. The cards reach both.

One card spans both: D6-01 holds m_e/m_p and m_p/M.

**Reading.** This is ordinary dimensional analysis, not a result of STO. It does limit the program: more cards of this kind add no new direction. New content can come only from the unknown strong-interaction numbers, from α, from Yukawa couplings that vary, or from a law that ties v, Λ and M together.

## F02 · Three combinations do most of the work

Of the 115 rows, 36 do not respond at all. Of the other 79, 45 have a response proportional to one of three combinations, with no unknown except `fp`.

| Family | Combination | Rows | Fields |
|---|---|---|---|
| A | v/Λ, seen most often as electron mass / proton mass | 26 | D1, D3, D4, D5, D6, D7, D8, D9 |
| B | (proton mass / Planck mass)² | 9 | D2, D6, D7 |
| C | proton mass × electron mass / (Planck mass)² | 10 | D2, D7, D8 |

C is the product of A and B, so there are only two independent ones. Among these rows, family A appears in every field except gravitation. Gravitation has one row of this kind with unknown shares: free fall of two materials (D2-05). Examples: the state count of a gas, the speed of sound, a molecular rotation line and the acceleration ratio of an electron and a proton.

**Published bounds.** Clocks and spectra test A. The usable bounds, with their corrections, are in [R309](../R309/NOTES.md). A bound on A from one field therefore carries over to every row of family A, at the same place and epoch and with the same held quantities. No bound was collected here for B or C, so no comparison between them is made.

**One name for one thing.** D5-04, D6-04 and D8-02 all read 1 − `fp` plus a nuclear factor. For hydrogen the factor is called `kg` in D5-04 and `kp` in D8-02. They are the same number.

## F03 · Closed relations

1. For an orbit at fixed angular momentum, let T be the period in electronic ticks and r the radius in Bohr radii. Then T r⁻² (m_e/m_p) does not respond. **Trivial:** this is the conservation of angular momentum written in atomic units. The version with m_p/m_e is wrong and serves as the negative control.
2. Three quantities move together (family C): the surface redshift of a solid body with fixed nucleon number and fixed size in Bohr radii; the inverse Eddington time in electronic units; and H²/m_e² for flat dust without a cosmological constant, at fixed nucleon number per Bohr volume. **Identity of the convention:** each contains G once, in the form G m_p m_e. It could fail only if G differed between the systems, or if the composition differed.
3. Most quantities that do not respond are pure numbers in ordinary theory: Carnot efficiency, T_rec/B, θb/(zR), Thomson σm². The product S(T/M)² of two D7-03 rows is another. One is a pure number of STO's own closure (D8-05). The muon lifetime against an optical clock (D6-04) is blind only while the Yukawa couplings are fixed.

None of relations 1 to 3 can fail while the imported laws and the held quantities stand. That is a negative result. The relations that can fail need a link between v and Λ: [R298](../R298/F05.md) and [R310](../R310/NOTES.md).

## F04 · Candidates

| Candidate | Search | Label |
|---|---|---|
| Three combinations govern laboratory and astrophysical scales | Web search 2026-12-24. Carr and Rees 1979; Press and Lightman 1983 (doi:10.1098/rsta.1983.0094); Carter (arXiv:0710.3543). Abstracts only | known |
| Clock and spectral bounds share m_e/m_p | Uzan's review (arXiv:1009.5514), search summary only | known |
| One moving v ties all fields to one number | see [R298](../R298/F05.md) and [R310](../R310/NOTES.md); Damour and Donoghue 2010 for free fall | known |
| d ln α/d ln v = (43/54π) α ≈ 1.85 × 10⁻³, for couplings fixed far above v, one loop, sharp thresholds, and light quarks stopping at Λ, which follows v | no separate search | known (standard thresholds) |

Nothing in this run is called new.

## F05 · Where STO is silent

The status SILENT means that STO does not restate the relation. The separate field `silent_on` names a missing law, and it is filled on most cards of any status. All five heat cards are SILENT. They need a measure on states, a temperature and a second law. The sorting by missing premise is [R311](../R311/NOTES.md).

## What this says about the program

- Passes 1 and 2 have done their job once a field is covered. Adding many similar cards would add to the count and teach little.
- The useful work lies in the unknown strong-interaction numbers, in measured comparisons, and in a premise that links the three scales.
