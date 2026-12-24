# R343 notes: table of claims, read cold

2026-12-24. [Plan](PLAN.md) · [table](table.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). No novelty claim.

**Summary.** Twelve rows state the theory. A reader without context could check most of them. Two are worded wrongly (5 and 8), and one names the wrong refutation (12). Most of the content has earlier authors. Three rows can be contradicted by a named measurement, each only under a condition. No row fails on a number that the theory itself fixes.

## F01 · Table

The table is in [table.md](table.md): 12 rows, 14 quotations, at STO commit `27f8d868`. It is kept in one place so that a cold reader can get it alone.

| Kind | Rows |
|---|---|
| definition | 1 (principle), 4 (O2 duration) |
| premise | 2 (selection rule), 3 (O1), 6 (O4), 10 (O5) |
| known theorem | 5 (O3), 7 (S2), 8 (O6) |
| own proof | 11 (closed space) |
| limit | 9 (general relativity) |
| test | 12 (bounds today) |

Choices made by the author of F01. They are judgements, not proofs.

- S2 and O6 are marked "known theorem", not "own proof". STO calls O6 proved in its model. The algebra is elementary, and STO's N1 says the model is the Damour and Donoghue framework. No new search for earlier authors was made here (that is F03).
- Row 11 is the only "own proof". STO marks H5 and H6 "Ours". F03 has to test that.
- Left out: the black-hole lifetime (E5), light and optical geometry (E8 to E11), the map of limits (L1 to L16), the singular ends (H10 to H13) and the decaying-field estimates (N7 to N12). The theory can be stated without them.
- Named measurements. Rows 7, 8 and 11 can be contradicted by a measurement as they stand. Rows 7 and 8 need a detection first and carry no number. Row 11 carries a number and depends on the global form, which STO has not adopted. Row 12 names numbers, but T03 argues that exceeding them would not contradict the theory. This is input to F04, not its verdict.

Weakest step: the choice of the 12 rows. A different author could pick other rows.

## F02 · Cold reading

[Full report](cold-1.md). The reader saw only the table and the STO files.

| Row | Verdict | Reason |
|---|---|---|
| 1 principle | not checkable | a definition, and a proposal that five changes belong together |
| 2 selection rule | counting checked | tension: by the same rule alpha and the Yukawa couplings should be fields too, but row 7 holds alpha fixed |
| 3 O1 | trace values checked | the rest is imported |
| 4 O2 | checked for point matter | a definition otherwise |
| 5 O3 | **wrong as worded** | it lists the strong scale among classical masses, while the source calls it quantum running. A massless scalar can also have a nonzero trace |
| 6 O4 | not checkable | a postulate |
| 7 S2 | checked | |
| 8 O6 | **wrong as quoted** | a common change shows against a gravity clock and in light bending. Right if limited to matter |
| 9 GR as a limit | checkable only in part | |
| 10 O5 | checked | in the local form it says nothing on its own |
| 11 closed space | checked, by a shorter and stronger proof | uniform space is essential; shear breaks the argument |
| 12 bounds | numbers checked | the sentence on what would contradict it is wrong |

## F03 · Earlier authors

[Full list](cold-2.md). Rows 1, 3 to 10 and 12 have an earlier or standard source for their core. Not found elsewhere in a short search: the list of five changes as one principle; "no absolute structure except the causal class"; duration as accumulated scale breaking, in these words (Penrose and Rugh with Zinkernagel are close); the exact statement that flat and open histories fail. This does not show that they are new.

**Row 11 needs care.** Kaloper and Padilla (arXiv:1406.0711, section 4) already argue from <R> = 0 against open and flat space. They call the argument hasty because of a term at the cut, and conclude that a large old universe needs closed space. The short proof covers that term when the kept history starts expanding and ends contracting, because the term then has the harmful sign. It does not cover other ends.

## F04 · Gate K1

- **Rows that a named measurement can contradict:** 7 and 8, after a drift is seen in at least two pairs of clocks, and 11, if the whole space is found open. Row 11 holds only in the global form, which STO has not adopted.
- **Rows that need new words before they can stay:** 5, 8, 12.
- **Rows that are definitions or postulates and must be called that:** 1, 2, 4, 6.
- **No row fails on a number that the theory itself fixes.**

So the text may be written. Its first paragraph must say that STO is at present a way of arranging known physics, with one optional bet.
