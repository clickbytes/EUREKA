# R586 · Independent joint audit of CE4–CE5

E-543. Reviewed the local CE4–CE5 draft at 67b04db under [the challenge plan](PLAN.md) at c8a6bf0 and STO S2/N12 at 27f8d868ed16cc121bd908dd641cb5859611d6a4. I contributed the fractional witness [R584](../R584/NOTES.md). Here I checked the separate exponential-law extension and its compatibility with [R583](../R583/NOTES.md). CE1–CE3's inflection count is an input to this part of the audit. **Conditional pass** with one fixed signed calibration for the four-row reconstruction and a shared affine acquisition image for the five-row rejection.

## CE4 · Same pair parameters under either law

Use $d=p-q$ and write $d_0$ for the dimensionless window. Take the perturbed square and the revised line in CC2. Their point margin before response conversion exceeds $(1/20-1/200)A d_0^4$. On the interval joining any such pair of levels, $0\le z\le2A\le.002$. Each mass denominator lies between 1 and $e^z$. Thus $H'\ge e^{-z}\ge.998$ and $H'\le e^z\le1/(1-.002)<1.003$. Since $0\le\eta\le2$, $|H''|=H'|1-\eta|\le1.003$. The line displacement in the R584 phase variable is at most $2A|b+\Delta b|\beta U d_0$, and its squared relative weight change is below 1.001. The Taylor remainder includes the half factor. With $A\beta^2/d_0^2\le1/500$, the exact surviving lower coefficient is

$$
\frac9{200}\frac{998}{1000}
-\frac{1001}{1000}\left(2\frac{13}{50}\frac{41}{20}\right)^2\frac{1003}{10^6}
=\frac{10942273791733}{250000000000000}>\frac1{25}.
$$

The rational branch has its own tangent and also exceeds $1/25$ under CC2. This gives one pair of driver parameters with two possible output vectors. It does not imply equality of the records under a change of law or identification of the law. Each record individually rejects the union if the two obstruction arguments apply. A known nonzero d scales its raw signed margin by $|d|$, flipping the orientation for negative d. A rival may have a different fixed sign in the five-level count since the affine comparison can be made in raw units. Equal shares give the pure line branch. A uniform positive raw margin requires a lower bound on the generating absolute sensitivity.

For arithmetic means of logs use the true centroids. For ratio means with translated compact positive profiles the reference image at any fixed slope s has one constant term $\ln\langle e^{su}\rangle$ in addition to the affine center line. This holds separately at each hypothesis, including unrestricted baseline drift inside its exposure. Order and constant translation preserve each strict sign over the corresponding whole support. Two total level-plus-reference allowances $|d|A d_0^4/100$ sum to half the guaranteed margin. With a fixed profile known per row but unequal across rows, one can still use the true image for the shape exclusion. The affine triple shortcut and four-row translated reconstruction require their own premises.

## CE5 · Time chain and signed gate charge

Uniformly over the share box, $H'''=H'[(1-\eta)^2-K]$. The looser stated $3J/2$ follows directly and $J$ alone would suffice by $0\le K\le1/2$. For $z\le\epsilon$, $e^{-z}\le H'\le e^z\le J$ gives $|H'-1|\le J\epsilon$. With $f=H(ag)/a$ and the CB2 carrier bounds, $|f''-g''|\le2J\epsilon+aJ/l^2=3J\epsilon$. The third-order deviation after halving has the three costs

$$
\tfrac32 J\epsilon,\qquad 3J a/l,\qquad \tfrac34 J a^2/l^3.
$$

For $a=\epsilon l^2$ and $0<l\le1$ their sum is at most $J(4.5\epsilon+.75\epsilon^2)$. These estimates extend continuously to a dark trial. The envelope uses $l=1$ only on the high trial turn and $l=m_0$ on the entire generating prior.

For the log of a ratio mean, fix the trial slope during differentiation and use the fully tilted probability measure of [R580](../R580/NOTES.md). With $r=da$ the second derivative adds $r\operatorname{Var}(f')$, bounded in absolute value by $\epsilon J^2$. The half-third terms add $(3r/2)\operatorname{Cov}(f',f'')$ and half the r-squared centered third moment of $f'$. Using the supremum product for the covariance and $2J/l$ for the centered speed gives the costs $1.5\epsilon J^2(2+\epsilon)$ and $4\epsilon^2 J^3$. Their signs can change. Positivity of the tilted measure and the uniform absolute bounds are sufficient. For arithmetic averages of logs these last three exposure costs vanish.

Including the matter envelope, I obtain the same full ceiling $6763329971472448483/163784710220566720000\simeq0.04129403<0.05$ at $\epsilon=9/80000$. The fractional ceiling of CB3 is also below .05. Thus both maps generate a target within $1.05n$ in the same contrast plane and either trial covers it because $.94(9n/8)=1.0575n$. The allowed strength can range from zero to the ceiling. One cannot infer a fit at a mandatory fixed strength. The point and tilted columns, signed normalization and affine kernel must be the same across the chosen fit. Different freely varying calibration magnitudes would require rescaling the target norm and resource allowance.

The fitted slope may vary continuously across the rectangle since the first pair has a strictly positive support gap. Degree is applied after this matching. There is no need to differentiate a slope along the trial path. Each four-subset admits a separately refitted frequency and strength. One common fitted frequency across all subsets would be an additional inference. The illustrative CC4 prior meets the full-hull phase bound at W, with $W>3\omega$. Its strength ratio $n/m_0^2<10^{-9}$ fits the stated weak hypotheses. The analysis assumes one regular time origin, positive additive squares, a specified clock law and the stated reserve in response units.

## Replay

From repository root, `.venv/bin/python -B experiments/R586/check.py`, `.venv/bin/python -B experiments/R583/check.py` and `.venv/bin/python -B experiments/R584/check.py` each exited 0. The R586 transcript matched [results.txt](results.txt). I separately evaluated the rational tangent coefficient and tilt sum above. The exact controls check identities and sufficient inequalities. The shape obstruction, continuous extension, gate order and rectangle lifting rely on analytical arguments. This audit introduces no observations, sensitivity claim or measured limit on N12.
