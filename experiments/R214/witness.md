# R214/F03 · Independent pair-only witness and endpoint check

This note treats each piece action as a positive pair $(A,B)$ in J s. Set
$C=A+B$ on every piece and choose $\rho_A=\rho_B=\rho_C=1$ Hz/J.
Every displayed piece therefore has $C=A+B$ in J s and positive channel
responses in J. The tables initially use unit gains. For nominal $(1,x,1+x)$ columns take the reciprocal of each corrected A reading as its gain, including after any channel swap. These are exact
stipulated-model constructions; no count share is identified with a duration.

## Pair-only arm: a strict universal obstruction

Name the positive disjoint pieces $E_1,E_2,E_3,I_{12},I_{13},I_{23}$, with
each $I_{ij}$ appearing in exactly windows $i,j$. Let $d(P)=B(P)-A(P)$.
If all three observed window ratios are $x_i=1$, then
$$
 d(E_1)+d(I_{12})+d(I_{13})=0,\quad
 d(E_2)+d(I_{12})+d(I_{23})=0,\quad
 d(E_3)+d(I_{13})+d(I_{23})=0.
$$
Summing, the union difference is
$$
 B_U-A_U=\sum_i d(E_i)+\sum_{i<j}d(I_{ij})=-\sum_{i<j}d(I_{ij}).
$$
Since $B(I_{ij})>0$, $d(I_{ij})>-A(I_{ij})$. Thus
$B_U-A_U<\sum_{i<j}A(I_{ij})<A_U$, so $u=B_U/A_U<2$.
Swap $A$ and $B$: the window ratios stay one, so the same argument gives
$1/u<2$, or $u>1/2$. Consequently every pair-arm fit lies in the open interval $(1/2,2)$;
both endpoints are forbidden for finite strictly positive pieces. In particular $u=2,5/2,1/2,2/5$ are rejected.

The interior point $u=1$ has this six-piece exact witness, in the order
$E_1,E_2,E_3,I_{12},I_{13},I_{23}$:
$$
 (A,B,C)=(1,1,2)\quad\text{for each piece}.
$$
Every window has $(A,B,C)=(3,3,6)$, and the union has $(6,6,12)$.
Every piece and every response is strictly positive.

## Common-part arm: exact separating witnesses

For the common arm the four disjoint pieces are $E_1,E_2,E_3,I$, each
window is $E_i\cup I$, and the union is all four pieces. Here are exact
piece actions in the order $E_1,E_2,E_3,I$:

| Target $u$ | Each exclusive piece $(A,B,C)$ | Common piece $(A,B,C)$ | Each window $(A,B)$ | Union $(A,B)$ |
|---:|---|---|---|---|
| $1$ | $(1,1,2)$ | $(1,1,2)$ | $(2,2)$ | $(4,4)$ |
| $2$ | $(1/4,9/8,11/8)$ | $(1,1/8,9/8)$ | $(5/4,5/4)$ | $(7/4,7/2)$ |
| $5/2$ | $(1/18,67/72,71/72)$ | $(1,1/8,9/8)$ | $(19/18,19/18)$ | $(7/6,35/12)$ |

All entries are strictly positive and satisfy $C=A+B$. The ratios of all
three windows are exactly one. The final union ratios are respectively
$1,2,5/2$. Swapping $A$ and $B$ piece by piece preserves each window ratio
and gives union ratios $1/2$ and $2/5$ for the last two rows. Therefore
$u=2$ (and also $u=5/2$) separates the incidence models: the common-part
arm has a positive exact realization while the pair-only arm has the
strict obstruction above. The reciprocal controls give the same common-only
separation at $1/2$ and $2/5$.

At $u=1$ the two different histories produce identical observed columns $(1,1,2)$ after scaling each local column by $1/3$ and the union by $1/6$ in the pair arm, or $1/2$ and $1/4$ in the common arm. Thus this control
does not distinguish incidence. For the common arm the shared ratio is
$h=1$ in the first row and $h=1/8$ in the other rows.

## Replay

From the repository root, run:

```sh
python experiments/R214/witness.py
```

The driver uses only Python `fractions.Fraction` and exact assertions. It
checks window and union ratios, response-line identities, positivity and
the reciprocal common-arm witnesses. Output:

```text
PASS R214 F03 exact common witnesses u=1,2,5/2 and reciprocal controls
PASS R214 F03 exact pair-only witness u=1
```

This is a local independent F03 calculation for the frozen R214 protocol;
it does not certify empirical status or broader physical premises.
