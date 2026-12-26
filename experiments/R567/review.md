# R567 independent accuracy audit

E-524 · Session 75 · Audit of R567 at execution commit `c6f0d9bb0c7d8c99b7c50c3cdbd0ed513d7d5622`, against R565, R566 and R511–513. Scope is the requested local scaling, signed coefficient perturbation, transfer, conditional matter era and numerical boxes. This is an equation and arithmetic audit, not a physical or empirical validation.

## Findings

- **Two masses and proper-time scaling.** With $H_*=67.4/(977.8\times10^9)\ \mathrm{yr}^{-1}$, $t_c=2/(3H_*)=9.671612265\times10^9$ Julian years. The selected carrier is $\omega=(1200\pi+\pi/4)/t_c=3.8987259612\times10^{-7}\ \mathrm{rad\,yr}^{-1}$. Since radians are dimensionless and $1\ \mathrm{yr}=31557600\ \mathrm{s}$, $m=\hbar\omega/(31557600\ \mathrm{s/yr})=8.13175921\times10^{-30}\ \mathrm{eV}$; the second mode at $3\omega$ has $2.43952776\times10^{-29}\ \mathrm{eV}$. Both are inside R513's illustrative $7.4\times10^{-30}$ to $5.08\times10^{-29}\ \mathrm{eV}$ interval. These are the two mode masses, not two duration-specific masses. Each duration has the same $t_c$ and $\omega$; using $d=\omega L$ gives $1.94936298\times10^{-6}$ at 10 years and $7.79745192\times10^{-6}$ at 40 years. The proper-time scale factors are dimensionless, and $N=6H_*^2(0.315)(0.0085)=7.633091301\times10^{-23}\ \mathrm{yr}^{-2}$, so $A=N/[2\omega^2(1+9b)]$ is dimensionless as required.

- **Conditional matter era and transfer.** The substitutions $H=2/(3t)$, $t_c=2/(3H_*)$, and the regular-origin oscillator branches are explicitly conditional premises. They do not identify $H_*$ with a measured present-day history or establish field coherence. In R565's normalization the regular-origin field amplitudes have squared ratio $9b$, because the second branch's origin derivative carries $3\omega$; the observable square sum therefore has the stated $1+9b$ normalization. A common fixed calibrated sensitivity transfers that square response linearly. For the fractional log law, R565's $0\le S<2A$ and $A<10^{-3}$ give $|d\log(1+S)/dS|=1/(1+S)>1/(1+2A)>0.9$. The gain factor must still multiply absolute budgets; this is a conditional transfer statement, not an instrument calibration.

- **Signed (b) perturbation.** Direct subtraction at the re-centered (x=0) level gives
  \[
  \Delta S_b=\frac{A\,\delta b}{2}\,
  \frac{-\sin(3x)-2\beta x-\beta^2x^2}{(1+\beta x)^2}.
  \]
  The sign of $\delta b$ is immaterial to the absolute bound. On the full closed support, $|x|\le41d/20$, with the frozen $\beta,d$ limits, the stated $(16/5)A d|\delta b|$ bound is conservative. Taking $|\delta b|\le d^2/64$ makes it at most $A d^3/20$, hence strictly below the claimed $A d^3/16$. The reported weight tolerances $d^2/64$ are $5.9375250\times10^{-14}$ and $9.5000401\times10^{-13}$.

- **Closed support and duration boxes.** Four centers at offsets $(-L,-L/2,L/2,L)$ have outer center distance $L$; adding the closed support radius $L/40$ gives total half-span $41L/40$. Thus $|x|\le41d/20$ for $x=2\omega(t-t_c)$, while the half-phase support is $d/40$. Full allowed exposure widths $L/20$ are 0.25 and 1 Julian years for total center spans 10 and 40 years. The closed boxes are already included in the pointwise support bound, so no additional aperture allowance is needed. The checker gives $A d^3/8=5.8139111\times10^{-29}$ and $3.7209031\times10^{-27}$, above the rounded-down declared per-reading budgets $5.0\times10^{-29}$ and $3.0\times10^{-27}$. These are sufficient conditional boxes, not precision claims about real clocks. R566's larger overlap bounds address a different, worst-case approximation question and do not conflict with this constructed separated witness.

## Disposition

No mandatory mathematical correction found in the audited claims. For clarity, the mass sentence in R567 should keep “for the pair” explicitly tied to the $\omega$ and $3\omega$ modes; the durations do not produce separate masses. The protocol's conditional scope and its stated lack of a physical lower signal bound remain essential.

Reproduction command: `.venv/bin/python -B experiments/R567/check.py` (Python 3.12.16, SymPy 1.14.0). Exit 0; full output is in `results.txt`. No failed controls occurred in this audit replay; earlier preserved control failures are documented in `RUN-001.md`.
