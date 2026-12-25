# R446 notes: does P186 still agree with the notes?

E-401 · 2026-12-25 · [Plan](PLAN.md). One worker, not reviewed. `papers/P186/paper.tex` was read in full and not changed.

## Verdict

**No sentence of P186 was found false against R436 to R440 or sessions 58 and 59. The plan's failure condition is not met, so revision is optional.** It is recommended: the only number the paper gives for a drift of v/Λ_QCD is the clock limit, and a referee would ask about Oklo.

(a) false: 0. (b) true but incomplete: 1 (one omission, table row and its note, lines 103 and 110).

The paper has no mention of quasars, methanol, the thorium clock, a "sharpest" or "next" test, or a copy (Z_N) model. It has no epoch-by-epoch table. Nothing needs adding on those subjects.

## Table

| Line | Quote | Class | Note or proposed text |
|---|---|---|---|
| 51 | "In a rough estimate for the Higgs-coupled case, a drift large enough for today's clocks needs extreme fine-tuning." | c | Still true. It does not speak of the copy model. |
| 103 | "none detected; $\|d\ln(v/\LQ)/dt\|<1.04\times10^{-16}$ per year (about $2\sigma$; [a])" | b | True as a rate today (R436 rechecked it). No past-epoch bound anywhere. Keep the row; add the text to note [a] (below). |
| 104 | "$\|d\ln(v/\LQ)/d\Phi\|<2.5\times10^{-12}$ [b]" | c | A bound on change with position, not in time. |
| 106 | "$d\ln(m_N/\MP)/dt=(-2.5\pm4.8)\times10^{-15}$ per year" | c | Not a bound on v/Λ_QCD. |
| 110 | "[a] Before the corrections STO printed $8.4\times10^{-17}$; the corrected STO prints $1.04\times10^{-16}$ ..." | b | Append text 1. |
| 112 | "A drift larger than these bounds would \emph{not} contradict STO ... would show the earlier limits wrong." | c | True. Text 1 says itself that Oklo does not bind an unsteady drift. |
| 112 | "A drift of $\alpha$ of the small size such a field would induce (at most a few $10^{-19}$ per year, given today's caesium comparison)" | c | Consistent with R436 (2.4(2.7)×10⁻¹⁹ preprint). The condition "given today's caesium comparison" is stated. With a steady drift and Oklo it would be far smaller; no change needed. |
| 134 | "clock and free-fall bounds [a], [b] & STO N5, N2; runs R302, R316, R346; [d]: run R342" | c | Add a row only if text 1 is added (text 2). |

## Proposed text (not applied)

**1. In note [a], after "(two reviewers inside the project agree; not checked outside it)." and before "[b]":**

```latex
This is a bound on the rate today. The Oklo natural reactor limits the change of $v/\LQ$ over the last 1.8 billion years to $4\times10^{-9}$ ($2\sigma$, $\alpha$ fixed) [20]; for a drift steady since then this means less than $2.2\times10^{-18}$ per year, about 47 times stricter. That number counts only the $u$ and $d$ quarks; with the strange quark, whose effect is not known in sign or size, EUREKA's estimate is about $10^{-10}$ to $10^{-8}$, with no rigorous upper bound. Oklo does not bound a drift that began later or has turned back.
```

**2. In the "Where to check" table, after the clock and free-fall row:**

```latex
Oklo, in note [a] & runs R309, R438\\
```

**3. In the references, after [19] (arXiv:0808.0702):**

```latex
\quad [20] V. Flambaum, R. Wiringa, arXiv:0807.4943.
```

If applied, the header "REVISION 2" would become "REVISION 3".

## Not checked

- Page count with the added text: no TeX engine was found here. The text adds about five lines of small print on page 5 or so and two elsewhere; the build must confirm eight pages.
- Flambaum and Wiringa was not reopened; the numbers are taken from R309 and R438.
- The other claims of the paper (principle, closure, prior work) were read but not tested: the new notes do not bear on them.
- R317, R309 and the notes themselves were not re-verified.

## Coordinator's decision (2026-12-25)

Applied as revision 3 of P186, with one added sentence saying where STO gives the limit (first written as "STO does not list it", which [R444](../R444/NOTES.md) showed to be wrong; corrected before the merge). The paper stays at eight pages; all pages were inspected after the build. R344 and R427 checks pass.
