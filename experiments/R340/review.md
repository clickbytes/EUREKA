# R340 referee report: P185 and the letter

2026-12-24. Read: paper.tex, paper.pdf (all 8 pages), final-equations.tex, letter.md. Both theorems were rederived from the paper alone, before any run note was opened. Then R335 and R336 NOTES, and parts of R333/R338 by search. arXiv abstract pages: 1508.00631, 1410.4555, 1409.7073, 1411.0104 (summaries through a fetch tool). Constants recomputed by mpmath quadrature (not interval arithmetic). DESI and Planck numbers and the price section were not checked.

## Verdict

**Not ready yet.** Fix E1, G1, G2, G3 and G6 (all text edits). Then it can be shown to an outside cosmologist as a conditional working note with one question. The letter is ready after one small change.

## What holds

- **Theorem 1: correct.** The half integral, the monotonicity in v, w' < 0, dJ*/da_c, the cut argument, the scaling and dI/dkappa > 0 all check. Cuts are treated correctly.
- **Theorem 2: correct and complete with a_max free.** kappa >= kappa* comes from Theorem 1. Both cases check, including d(kappa w)/dkappa. Case 2 has no upper limit on kappa.
- **Constants.** kappa* = 0.51599491, K = 0.91284594, 1.68554, 1.264, 1/kappa* = 1.938, both tables, 1500 Hubble times, 4 eps^3/(27 Om^2): all agree. Shallow cut: the root is a_c = 0.8106, time 0.7933.
- **Black holes: the extension is true.** Keep it and prove it (G6).
- **History:** rho_b, phi-dot, V, a_t >= 1.64 and the tables agree with R336.
- **Linear sketch:** every number agrees with R335. Steps are missing (G3).
- **Refs [4], [7], [2]:** authors and content match. [9] has the right author.

## ERROR

**E1. Theorem 2 is applied to a cut history.** The "The End" paragraph uses Theorem 2 for Kaloper and Padilla. Their linear potential has kinetic ends and Planck cuts. The paper itself says a straight line needs a cut and Theorem 2 is for uncut ends. The conclusion can be rescued, because deep cuts can be proved harmless. Add after the proof of Theorem 2:

```latex
\textbf{Corollary (deep cuts).} Under G, T, D, C and E, let both cuts lie at $a_c\le\amax/100$, and let $T$ be the time kept. Then $T\ge0.910\,\Om\eps^{-3/2}$.

\textit{Proof.} The end terms are not positive, so $J=0$ gives $\sum\int_{a_c}^{a_1}a(\eps/v-v)\,da\ge0$. Hence $T\ge\sum\int_{a_c}^{a_1}h\,da$. The removed pieces are bounded as follows, with $x_c=a_c/a_1\le0.01$. For $\kappa\le3/4$ one has $0.99/x\le w\le1/x$ for $x\le x_c$, and the two halves remove at most $2.1\,x_c^{3/2}\,\Om\eps^{-3/2}\le0.0021\,\Om\eps^{-3/2}$. For $\kappa>3/4$ they remove at most $2.34\,x_c^{3/2}a_1/\sqrt\eps$, which leaves $T\ge1.68\,a_1/\sqrt\eps>1.26\,\Om\eps^{-3/2}$. $\square$
```

(Checked by hand in this review; it needs one more reader.) Then replace

- `Theorem 2 adds a measured input, $|\Omega_K|\le0.0031$; with it,` with `The deep-cut form of Theorem 2 covers their Planck-density cuts. It adds a measured input, $|\Omega_K|\le0.0031$; with it,`
- `\item Theorem 2 holds for uncut ends, and very deep cuts change it negligibly. For shallow cuts` with `\item Theorem 2 holds for uncut ends, and with $0.910$ in place of $0.912$ for cuts at $a\le\amax/100$. For shallow cuts`
- in final-equations.tex, `F02 \quad Lifetime (same, convergent or very deeply cut ends)` with `F02 \quad Lifetime (same, convergent ends; $0.910$ for cuts at $a\le\amax/100$)`

## GAP

**G1. Theorem 2 states no premises.** Replace the sentence "Let $T$ be the whole time ... uncut ends." and the theorem line with:

```latex
Let $T$ be the whole time from bang to collapse, in units $1/H_0$.

\textbf{Theorem 2.} Under G, T, D and C, with convergent, uncut ends, \quad $\boxed{T\ge K\,\Om\,\eps^{-3/2},\qquad K=0.912846\ldots}$
```

In Case 3/4, write `because $L<0$ and so $af_*=\Om+La^3$ decreases to $\eps a_1$`.

**G2. "Convergent" is not defined.** After premise E add: `An end is \emph{convergent} if the integral $J$ below converges there and $a^2a'\to0$.`

**G3. The linear-potential sketch cannot be followed.** t_h is not shown to exist. Step 3 silently uses that there is no slow time before t_h. a_1 <= 3.63 a_h has no reason. The text also calls it "a proof".

- Replace `What follows is a proof under listed premises.` with `What follows is the outline of a proof under listed premises; the full steps are in the project notes [8].`
- Step 2, after `$s=g^{-1/2}$ the potential falls by $g/4$ and becomes non-positive.` insert `Then $u^2\ge g/4$.`
- Replace the start of step 3, `After the fall $a'$ only decreases.`, with `By step 4, $t_h$ exists and no slow time ($a'^2<\eps$) comes before it. After the fall $a'$ only decreases.`
- After the step 3 display add: `Here $\ln(a_1/a_h)\le h\,(1+\sqrt{12})/\sqrt g<1.29$: at most $g^{-1/2}$ of expansion at $H\le h$, and then $H'\le-g/12$ (using $g\ge24\,\eps/a^2$).`
- Replace step 4 with: `\textbf{4. Expansion before the fall is fast.} $H\ge\sqrt{g/24}$ and $a'^2\ge\eps$ from today to $t_h$, and $t_h$ exists before the turnaround. For $g\ge0.08$ this follows from $\rho>g/4$ before $t_h$ and $a\ge1$. For $g<0.08$ the potential needs a time of at least $1.5/g^2$ to fall from $1.86$ to $0.9$, with $H\ge0.54$; so $a$ grows by $e^{125}$ first, and curvature is negligible.`

**G4. "(both proved)" with no proof here.** Replace `(both proved)` with `(proved in the project notes, R336; not reproduced here)`.

**G5. "At finite eps the matched constant is slightly larger" and "come as close as wanted" are not shown.** Replace the two sentences `Histories that match it ... was not computed.` with `We expect histories that match today to approach it as $\eps\to0$ (compare the fluid construction below); this is not proved here, and the best constant at finite $\eps$ was not computed.`

Also give the reason for 1.25. Replace `The time already passed is at most $1.25$ Hubble times in both rows,` with `The time already passed, $\int_0^1da/v\le\int_0^1da/v_*$, is at most $1.25$ Hubble times in both rows,`.

**G6. Black holes: J changes meaning and b is not defined.** The extension is correct. In C the integral of R is then 6J - 3 b Om T per comoving volume. Replace from `then` + display up to `been separately reviewed [8].` with:

```latex
then, with $J$ still computed from the outer $a(t)$ by the formula above, the swallowed dust is missing from the average and C reads
\[
 J=\tfrac12\,b\,\Om\,T\ge0,
\]
with $T$ the time kept and $b\ge0$ the time average over it of the swallowed fraction of dust. Both theorems (and the corollary) still hold. Theorem 1 shows $J<0$ for $\kappa<\kappa_*$. In Theorem 2,
\[
 T=\sum\int\Big[\frac1v-\lambda a\Big(\frac\eps v-v\Big)\Big]da+\lambda\sum\int a\Big(\frac\eps v-v\Big)da\ge\sum\int h\,da,
\]
since $\lambda\ge0$ and the last integral equals $J$ minus the end terms, hence is not negative. The linear-potential argument shows $J<0$. All this holds only under the assumptions just listed.
```

**G7. "The price" gives no argument.** Cut the section, or add the mechanism in three lines. "This part rests on one review" tells an outsider nothing.

## WORDING

- **Symbol clashes.** `\Lambda=\kappa\langle T\rangle/4` uses kappa for 8 pi G: replace with `\Lambda=\langle T\rangle/4` and add `(with $8\pi G=1$)`; T there is the trace, so write `\langle T^\mu{}_\mu\rangle`. In the linear section G and D clash with premises G and D: use `J_+` and `J_-` everywhere there, in final-equations F03 too.
- **Title.** "curvature averages to zero" reads as spatial curvature in a paper on Omega_K. Use `whose Ricci scalar averages to zero`.
- **[4] and the linear potential.** The abstract of 1410.4555 already says that a linear-potential quintessence model has no well-behaved counterpart under sequestering. After `The priority is theirs.` add `Avelino [4] had already noted a difficulty for this potential.`
- **References need titles.** [4] `P. P. Avelino, \emph{Vacuum energy sequestering and cosmic dynamics}, arXiv:1410.4555`. [7] `R. Z. Ferreira, P. P. Avelino, \emph{The fate of a Universe driven by a linear potential}, arXiv:1508.00631`. [9] `P. P. Avelino, \emph{Could the dynamics of the Universe be influenced by what is going on inside black holes?}, arXiv:1411.0104`. Add titles to [1], [3], [5], [6] after opening them.
- **Outside reader.** [8] and `check.py` need a repository address and commit. "Searches made" reads as a lab log; two sentences are enough. "read in full by a reviewer" can go.

## Letter (letter.md)

Claims match the paper and are properly limited. Two changes:

- `In the historic average,` to `In the average over the whole history,`.
- `The bounds still hold in the first two cases under idealized assumptions` to `My bounds still hold in the first two cases if the space outside the holes stays exactly uniform (a Swiss-cheese model)`.

Send only after the paper edits, since it says the paper is attached.
