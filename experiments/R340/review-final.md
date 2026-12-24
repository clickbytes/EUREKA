# R340 final review of P185 and the letter

2026-12-24. Read: paper.tex, final-equations.tex, registry.json, P185 README.md, review.md, letter.md. Recomputed with mpmath quadrature (not interval arithmetic): kappa* = 0.5159949, K = 0.9128459, 1.685542. Abstracts of arXiv:1508.00631 and 1409.7073 were opened through a fetch tool. The project notes were not opened and no check.py was run.

## Verdict

**Ready for an outside reader: no.** The mathematics I checked holds. Items 4, 5 and 6 are small text edits where a sentence says more than the body supports. After them (and a new render): yes. Items 7 to 10 are recommended, not blocking.

## 1. Deep-cut corollary: correct, constant right

Own derivation. The end term is [a^2 a'] <= 0, so J = 0 gives sum int_{a_c}^{a1} a(eps/v - v) da >= 0, hence T >= sum int_{a_c}^{a1} h da for any lambda >= 0. kappa >= kappa* by Theorem 1, which allows cuts. For kappa <= 3/4 the removed part of the two halves is at most (4/3)(kappa^{3/2}/sqrt(0.99) + kappa^{1/2}) x_c^{3/2} Om eps^{-3/2}; the coefficient is 2.025 at kappa = 3/4, so the loss is at most 0.00203 and T >= (0.91285 - 0.00203) = 0.9108. The bound 0.99/x <= q holds on x <= 0.01. For kappa > 3/4 the loss is at most 2.339 x_c^{3/2} a1/sqrt(eps) and T >= 1.683 a1/sqrt(eps) >= 1.262 Om eps^{-3/2}. Unequal cuts at the two ends are covered.

The proof only lacks its last line in the first case. Replace

`\le0.0021\,\Om\eps^{-3/2}.
\]
For $\kappa>3/4$`

with

```latex
\le0.0021\,\Om\eps^{-3/2}.
\]
The full range gives at least $K\,\Om\eps^{-3/2}$, as in Theorem 2, so $T\ge(K-0.0021)\,\Om\eps^{-3/2}>0.910\,\Om\eps^{-3/2}$.
For $\kappa>3/4$
```

## 2. review.md: every ERROR and GAP is fixed

E1 (corollary, "The End" paragraph, cuts bullet, F02 title), G1 (premises, L<0), G2 (definition of convergent), G3 (all six insertions; it is now called an outline), G4, G5 (both sentences and the reason for 1.25), G6 (b defined, proof given), G7 (section removed). Wording: symbol clashes, title, the sentence on Avelino [4], reference titles and both letter changes are done. One wording point is only partly done: [8] and `check.py` still have no address or commit ("on request"). Acceptable for a letter; add them if the repository is public.

## 3. Consistency

Constants agree everywhere: 0.5159, 0.912, 0.910, the tables, F01 to F06. Theorem premises agree with registry A01 and A02. Differences are in items 4, 5, 8 and 9.

## 4. Abstract: the "today" sentence claims more than is shown (blocking)

The body gives only a continuity argument for a fluid with a purpose-built continuation. Replace

`Nothing that a telescope measures today is limited, apart from the sign of the curvature of the whole space.`

with

```latex
A continuity argument for fluids indicates that, among quantities measured today, the condition itself limits only the sign of the curvature of the whole space.
```

In the "Why nothing today is limited" section replace `So the condition limits neither $w_0$,` with `So, at this level, the condition itself adds no limit on $w_0$,`.

## 5. Abstract: the linear potential reads as unconditional (blocking)

Replace

`A linear dark-energy potential cannot meet the condition and match today, a conclusion that Ferreira and Avelino reported first.`

with

```latex
Within a stated window on today's parameters, a linear dark-energy potential cannot meet the condition and match today (given here in outline); Ferreira and Avelino reported this conclusion first.
```

Their abstract places the result in non-local sequestering. For fairness replace `has no solution compatible with observations, using analytic estimates and numerics.` with `has no solution compatible with observations in non-local sequestering, using analytic estimates and numerics.`

## 6. "The End" paragraph: a premise of the 22,000 Gyr is missing (blocking)

The number needs Omega_m >= 0.29 and deep cuts, which the text only expects for their histories. Replace

`It adds a measured input, $|\Omega_K|\le0.0031$; with it, uniform space and one turn, the life is at least $22\,000$ Gyr.`

with

```latex
It adds measured inputs, $|\Omega_K|\le0.0031$ and $\Om\ge0.29$; with them, uniform space, one turn and cuts that deep, the life is at least $22\,000$ Gyr.
```

Otherwise the treatment of Kaloper and Padilla is fair: their abstract supports the linear potential and a lifetime near the present Hubble time, and the paper says this is not a refutation. No sentence claims novelty.

## 7. Abstract: premises of the two bounds (recommended)

- Replace `Its largest size, relative to today, is at least $0.5159\,\Om/|\Omega_K|$.` with `In general relativity, with ends that converge or are cut on both sides of the maximum, its largest size relative to today is at least $0.5159\,\Om/|\Omega_K|$.`
- Replace `is at least $0.912\,\Om|\Omega_K|^{-3/2}$ Hubble times.` with `is at least $0.912\,\Om|\Omega_K|^{-3/2}$ Hubble times ($0.910$ for cuts at or below a hundredth of the largest size).`

## 8. Final page (recommended)

- Replace `uniform closed space, one expansion, one collapse.` with `general relativity, uniform closed space, one expansion, one collapse.`
- Replace `\heading{F03 \quad Linear potential (today matched: $\eps\le0.0031$, $-1\le w\le-0.9$ on $0.5\le a\le1$; stated cuts)}` with `\heading{F03 \quad Linear potential (outline; $0<\eps\le0.0031$, $0.29\le\Om\le0.345$, $-1\le w\le-0.9$ on $0.5\le a\le1$; radiation, dust, one scalar; cuts as in text)}`
- Replace `\quad\text{if swallowed matter stops counting};\quad b=0\ \text{if it counts}` with `\quad\text{if swallowed matter stops counting};\quad J=0\ \text{if it counts}`

## 9. registry.json (recommended)

In A03 replace `today 0<-Omega_K<=0.0031,` with `today Omega_r=9.2e-5, 0<-Omega_K<=0.0031,`.

## 10. Letter

Clear, honest and properly limited. It holds no name, address or other private data and no project name. "The short paper is attached" is right only after items 4 to 6. The paper itself names the private project STO, which means nothing to an outsider; if the author does not want it named, replace `The question came from STO, a speculative framework that has not adopted the condition.` with `The question came from a speculative framework that has not adopted the condition.`
