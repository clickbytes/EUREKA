# R560–R561 interface audit · Session 75

Scope: final R560/R561 interface; BF2–BF5; continuous detector/profile mismatch; optional Jensen transfer; arithmetic-mean threshold; phase and support assumptions. This is a review of the stated conditional square-response model, not an empirical validation. No source or prior-study file was changed.

## Interface and BF2–BF4 budget

R560's nominal pair is internally consistent: its four displayed center readings give $(d_0,d_1,d_2)=A(3/512,9/4096,129/65536)$, hence $P=d_0-2d_1=3A/2048$ and $Q=4d_2-3d_1=21A/16384$. R559 excludes that joint positive-sign pattern for one zero-phase regular mode under the common $r^2/Z_h$ gate. This interface is conditional on the common origin, response law and signed calibration; it is not a general detector theorem.

For BF2–3, the stated coordinatewise raw-reading bound $c d_0^*$ with $c=1/500$ propagates through the R554 rows with their actual absolute coefficient sums: $2c d_0^*$ for $d_0$, $3c d_0^*$ for $d_1$, and $4c d_0^*$ for $d_2$. Consequently $P$ has error at most $8c d_0^*$ and $Q$ at most $28c d_0^*$ if these rowwise bounds are used independently. The sharper BF4 argument must retain the shared original-reading vector and use the listed $P,Q$ coefficient norms 4 and 7 on the *joint* level budget; the notes do this in the final $A/10000$ tube. Do not mix the coarser contrast bounds with the sharper joint-box conclusion.

The small-phase BF2 estimate cancels $p^4$ before taking $p\to0$; the high-phase BF3 lower bound is positive for every $p>0,h>0$, including arbitrarily short phase intervals. With $h=10^{-3}$, $\rho=10^{-9}$, the stated bounds give $100\rho<1/500$ and $16\rho/(9h^2)<1/500$. These are relative-profile bounds under separate normalization $\int u_jdw_0=0$ and common support. They do not cover timestamp displacement or changed supports. The specified competitor strength is eliminated through the positive reference contrast; the zero-strength branch fails the first contrast directly.

BF4 uses two closed per-hypothesis budgets of $A/40000$, so their possible discrepancy is carried as a joint total, not silently replaced by one budget. Its algebraic cap $d_0^*<7A/1000$ and resulting point-record tube $<A/10000$ leave the signed margins $3/2048-4/10000>1/2000$ and $21/16384-7/10000>1/2000$. The gaps are strict, so closed budget boundaries do not reach either sign boundary. This certifies the fixed R560 witness and the declared density class; it is not uniform over arbitrary true records or amplitude-independent absolute errors.

## BF5, mismatch and Jensen transfer

BF5's dark-node mechanism is sound as an existence obstruction to timing-only control: at $p=\pi$, all four point rows vanish at $r=1$, while each $g_j(1+v)$ is positive for a sufficiently small common $v>0$. Choose one finite $F$ larger than all four target-to-response ratios, then apply continuity separately in each row to obtain $v_j\in(0,v)$ with $Fg_j(1+v_j)=U_j$. A free common zero shifts the resulting positive vector as needed. The construction permits independently movable supports and unbounded competing amplitude; it does not contradict BF2–4's shared-support relative-density theorem. Arbitrarily small timestamp bounds alone therefore do not imply fixed relative density or a robust exclusion.

The optional Jensen/log transfer is conditional as written: a known nonzero signed gain, the exact logarithmic law, common constant zero, fixed response sensitivities and the stated exposure order are necessary. R560 BE4's log-of-average and average-of-log cases are distinguished. R561's BF4 square arithmetic result does not, by itself, transfer to log-averaged or fractional readings. Keep the BE4 bound on the competitor's own visible amplitude and its common-kernel premise attached to any transferred claim.

## Arithmetic mean control

For the newly recorded interval $I=[-\pi/4,\pi/3]$, the arithmetic weighted mean of $z=\sin^2x$ with weight $z^2$ exceeds $1/2$ exactly when $\int_I z^2(z-1/2)dx>0$. Direct expansion gives the primitive

$$F(x)=x/8-7\sin(2x)/64+\sin(4x)/32-\sin(6x)/192,$$

and therefore

$$F(\pi/3)-F(-\pi/4)=7\pi/96-5/48-9\sqrt3/128>0.$$

For example, $\pi>157/50$ and $\sqrt3<26/15$ give a strictly positive lower bound. Thus the exact new interval control corroborates (rather than refutes) the arithmetic-mean threshold. The broader R559 interval result is also consistent: any interval containing a point with $z\ge3/4$ has positive integral of this integrand, by the positive-lobe primitive comparison in R559. The threshold is not a claim for arbitrary disconnected profiles or arbitrary weights; profile shape changes the measure.

## Phase and detector qualification

R559's derivation is for the phase-zero regular profile, so it cannot be cited as a proof for a free contestant phase. For the checkable family $p=\pi/2$, $s=\sin^2\phi$, the four readings are $(s,(1-s)/4,s/9,(1-s)/16)$. Direct calculation gives $d_0-2d_1=(1-3s)/2$ and $4d_2-3d_1=(27s-11)/16$. Whenever the antecedent is true ($s\le1/3$), the conclusion is also nonpositive. This family therefore corroborates the implication but does not settle arbitrary $p,\phi$. No general-phase proof or valid counterexample is supplied by the R561 checker or the reviewed derivation; the arbitrary-phase extension remains unresolved and must not be included in the certified BF4 scope.

Fixed time density does not imply fixed phase. Even with the same normalized density in relative time $r$, the phase coordinate is $x=pr+\phi$; changing $p$ or $\phi$ changes its interval and induced phase measure. R559 cancels the $r^{-2}$ envelope for its specified zero-phase regular model and obtains uniform phase weighting only after the change of variables, not from density constancy alone. Disjoint or independently shifted profiles likewise fall outside that proof; BF5 gives the relevant timing obstruction.

## Exact requested replay

Command: `.venv/bin/python -B experiments/R561/check.py` (Python 3.12.16, SymPy 1.14.0; exit 0).

```text
PASS R554 contrast coefficient identity
PASS direct trigonometric kernel identity
PASS exact positive two-node determinant control = 1/1024
development interval integral F(pi/3)-F(-pi/4) = -9*sqrt(3)/128 - 5/48 + 7*pi/96
R559 supplies the full interval proof. Initial mismatch branch left open at 5ce0c87.
PASS BF2-BF4 uniform independent relative density envelope, closed signed budget
PASS BF5 dark-node quadratic branch. Timing existence uses the continuity proof.
PASS BF4 complete two-row budget on the original gate vector with strict margins
```

The exact script checks local identities and rational fragments, not the full phase-interval theorem, physical premises, arbitrary phase, or detector calibration. Mandatory disposition: retain the zero-phase/common-kernel scope on R559–R561 claims. The arbitrary-phase signed implication remains unresolved beyond the exact tested family above. No other mandatory arithmetic or closed-budget defect found in the stated restricted scope.
