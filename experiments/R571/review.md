# R571 · Independent audit after correction

## Verdict

The corrected curvature jet, direction argument, gain estimate and fourth-order bound are internally consistent under the stated continuous-band, common-origin and affine-calibration premises. The script passes its exact controls. The results are conditional compatibility bounds; they do not establish instrument sensitivity or identify which physical model is realized.

## Jet and turn

For $f_\omega(t)=(t_c/t)^2\sin^2(\omega t)/(2\omega^2)$, differentiating at $t=t_c$ gives
\[
 f_\omega''=\cos(2u)-2\sin(2u)/u+3\sin^2u/u^2,
\]
\[
 f_\omega'''/(2\omega_+)=-(u/u_+)\sin(2u)-3\cos(2u)/u_+
 +9\sin(2u)/(2u_+u)-6\sin^2u/(u_+u^2).
\]
Both coordinates are dimensionless. The sign of the leading third derivative is negative sine; the fixed positive normalization $2\omega_+$ is essential for summing mixture contributions. At $u=n\pi$ the vector is $(1,-3/u_+)$, and at $(n-1)\pi$ it is the same. On the selected interval of length $\pi$ in $u$, the comparator $(\cos2u,-\sin2u)$ makes one full turn. The stated uniform distance bound $\gamma<1/250$ keeps the response nonzero and the endpoint relative angle equal, so its lift also makes one full turn. This proves directional coverage, not coverage of a disk.

The whole-band norm bound follows by separating the leading circle coordinates (with the running $u/u_+$ retained) from the displayed remainder terms. Hence for nonnegative weights totaling $N$, the mixture jet has norm at most $(1+\eta)N$; the chosen comparison response has norm at least $1-\gamma$. The resulting $B_*\le(1+\eta)N/(1-\gamma)<1.006N$ is valid. A hard shared cap therefore requires the true mixture budget to be at most the cap divided by 1.006. A cap on the true signal alone at its full limit does not establish a capped fit.

## Local fourth-derivative and examples

Four differentiations give the derivative displayed in NOTES.md. Bounding each term on $t\in[t_c-L,t_c+L]$ with $\omega\le\omega_+$ and $\omega\ge\omega_-$ yields its stated supremum. Since the two explanations agree through order three at $t_c$, the integral Taylor remainder is bounded by $M|t-t_c|^4/24$ on either side. The total absolute weight is at most $N+B_*<2.006N$. Positive normalized arithmetic exposures preserve the sup-norm bound, including unequal windows contained in the support. The overlap conclusion is a sufficient worst-case statement for a shared observation; it is not a guaranteed resolution threshold for a particular instrument.

The script reproduces the unrounded upper witnesses: for total supports of 10 and 40 proper years, respectively, $9.463193597709157\times10^{-32}$ and $2.4225775685286821\times10^{-29}$, with half-witness per-side overlap allowances $4.7315967988545786\times10^{-32}$ and $1.2112887842643411\times10^{-29}$. These use the explicitly hypothetical envelope $N=6H_*^2(0.315)(0.0085)$ and fitted gain allowance $1.006N$. They are dimensionless reading bounds under the given calibration; neither is an empirical precision claim. The separate R570 examples measure center span and extend each edge by $41/40$, so their numbers should not be compared as identical support definitions.

The fixed-mass endpoint obstruction has the right sign: $f''=1$ at a node, while $f''=-1+3/u^2<0$ at the adjacent half-period for $u>\sqrt3$. A nonnegative fixed gain cannot match the latter curvature after an affine recalibration. This does not contradict the present theorem, which permits a continuous frequency turn and a different fitted gain.

## Reproduction

Command: `.venv/bin/python -B experiments/R571/check.py` (Python 3.12.16; SymPy 1.14.0; working tree commit 5000de56eb5b03b0ced3fca8dc872dec37c2e99f). Exit status 0; all five printed controls passed. No failed control in this independent replay.

Scope remains conditional on the regular matter branch, fixed epoch and calibration frame, nonnegative mixture, continuous band width at least $2\pi/t_c$, $u_-\ge3000$, and the stated amplitude-budget convention. Fractional-square point readout does not inherit the log-square projection or this Taylor constant automatically.
