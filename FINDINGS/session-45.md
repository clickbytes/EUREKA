# Session 45 · Known physics translated into STO

2026-12-24 · [Roadmap](../docs/STO-TRANSLATION-ROADMAP.md) · [Cards](../translation/) · [Note to the author of STO](../docs/STO-T00-TRANSFER.md) · [Evidence](EVIDENCE.md) · [Session 43](session-43.md)

45 basic formulas from nine fields were written in dimensionless form. Each card says whether STO restates the formula, how it responds to the scales v, Λ and the Planck mass, and which law STO does not supply. The panel in the [README](../README.md) shows the state.

## What came out

| Result | Status | Evidence |
|---|---|---|
| All responses of the 45 cards span two directions. Three combinations cover 45 of the 79 nonzero ones. | dimensional analysis, known | E-262 · [R307](../experiments/R307/NOTES.md) |
| If only v moves and couplings are fixed at high energy, Λ follows with the power 2/9. | known (Damour and Donoghue 2010) | E-253 · [R298](../experiments/R298/F01.md) |
| With that link, today's clocks cap an apparent drift of G at 3 × 10⁻¹⁶ per year or less, depending on its definition. Lunar ranging reaches 2.4 × 10⁻¹⁴. | conditional, a step from known inputs | E-265 · [R310](../experiments/R310/NOTES.md) |
| Published helium limits v/Λ in the first minutes to about 0.4 %, for a 2007 range of the deuteron response, with α, Yukawa couplings, Λ and the baryon-to-photon ratio fixed and without the strange quark. | conditional, imported response matrix | E-268 · [R313](../experiments/R313/NOTES.md) |
| The same helium value disfavours the 1 % shift of v that STO N12 keeps, by several standard deviations. A deuteron response near zero or positive would remove the tension. | conditional; the test is known (Fung et al. 2021), the helium value is newer | [R313](../experiments/R313/RUN-001.md) |
| STO is silent on a law behind 42 of 45 cards. All five heat formulas are silent as formulas. | judgement on the cut into groups | E-263, E-266 · [R311](../experiments/R311/NOTES.md) |
| Four numbers and seven wordings in STO deserve a check by its author. | proposals | [Transfer note](../docs/STO-T00-TRANSFER.md) |

**No new law and no confirmation of STO was found.** A measurement that agrees with a law STO takes over supports that law, not STO.

**Pass 3.** 23 of the 45 cards have a reviewed comparison with a published measurement. The rest have none, often because no source was opened. Nearly all of these measurements test ordinary physics.

## What failed on the way

- The rule for the status "responds" was too loose at first. Almost any formula with a mass could pass. It was tightened, and cards were changed after review.
- [R311](../experiments/R311/NOTES.md) first claimed that a constant Planck mass clashes with STO. That is a choice of units, and the claim is withdrawn.
- [R310](../experiments/R310/NOTES.md) first compared α with an older measurement than the one STO already quotes. The margin is 2.6, not 12.
- [R307](../experiments/R307/NOTES.md) first said that two cards are needed to span all responses. One is enough.
- Several proposed comparisons with measurements were rejected, because the measured quantity is not on the card ([R312](../experiments/R312/review.md), [R313](../experiments/R313/review.md)).
- An audit of the note to the author of STO found eleven statements that were wrong or lacked a condition. They were corrected before the merge.
- Commit d3ebc5f contains one check that fails for a bookkeeping reason ([R304](../experiments/R304/RUN-001.md)). It is fixed in the next commit.

Reviews were done by separate workers inside this project. They are not peer review. Many textbook formulas were not opened at a source; each run says which.

~~~sh
for n in $(seq 298 314); do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B tools/translation.py
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** Pass 4 for one field, chosen by the author. Heat is the clearest gap: which rule for states can STO accept?

**Correction, 24 December 2026.** The helium limit of 0.4 % is replaced by −0.35 % to +0.7 %, for negative deuteron responses only. One recent calculation leaves a 1 % shift possible at about 2σ on helium. See [R315](../experiments/R315/NOTES.md).
