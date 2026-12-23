# R197/F03 · Reconstructing integrated scales with calibrated rows

Use the [frozen model](PLAN.md) and a positive count table. Divide each row by a representative of its known relative effective calibration, including both $\kappa_i$ and its row gain. Choose representatives in Hz/J. The corrected entries $C_{iw}$ have units J s. An unknown common normalization can be absorbed into the positive column gains. Knowing only $\kappa_i$ while independent row gains remain free would not justify this correction.

## Independent rows

Choose $i,j$ with $\Delta=a_i b_j-a_j b_i\ne0$. At each window suppress its label and solve $C_i=a_i L+b_i V$, $C_j=a_j L+b_j V$ for the two gain-scaled integrals,

$$
L=\frac{b_j C_i-b_i C_j}{\Delta},\qquad
V=\frac{a_i C_j-a_j C_i}{\Delta}.
$$

Require **both** $L>0$ and $V>0$. Check every remaining row against $C_k=a_k L+b_k V$. These tests suffice for the count table. They supply a positive factorization in every column. For separately prepared windows of duration $T_w>0$, any chosen positive effective column gain $g_w$ permits constant energies $\Lambda=L/(g_wT_w)$ and $v=V/(g_wT_w)$. A prescribed overlap between windows on a shared history would require checking integral consistency as well.

The ratio $x=V/L$ is independent of column gain. Write $r=C_i/C_j$. Then

$$
x=\frac{a_i-r a_j}{r b_j-b_i},
\qquad r b_j-b_i=\frac{\Delta}{a_j+b_j x}.
$$

A zero denominator is impossible for a finite positive solution. A zero numerator would require $x=0$. Otherwise $x>0$ implies $L=C_j/(a_j+b_jx)>0$ because the coefficient row is nonnegative and nonzero. The integrals are determined only up to the unknown column scale. This ratio alone does not determine a time profile.

## Proportional rows

If every determinant vanishes, write $(a_k,b_k)=d_k(a_j,b_j)$ with $d_k>0$. Require $C_k=d_k C_j$ in every column. If those equalities hold, any $x>0$ in each window works by taking $L=C_j/(a_j+b_j x)$ and $V=xL$. This includes rows with one coefficient zero.

## A rank-two rejection with unknown gains

For rows $(1,0),(0,1),(1,1)$, the recorded third row must be a positive linear combination of the first two, with the same coefficients across windows. The positive table

$$
\begin{pmatrix}1&1&2\\1&2&3\\2&5&7\end{pmatrix}
$$

has rank two because its third column is the sum of the others and the first two are independent. The second-to-first window multiplier of the third row must be a weighted average of 1 and 2. Its value $5/2$ lies outside that interval. No choice of positive row and column gains repairs the violation.
