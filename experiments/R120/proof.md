# R120 · From two closed histories to a discrimination threshold

## F01 · Restrict the candidate set

Use the [fixed-slot closure calculation](closure/RUN-001.md). Initial four-momentum $(22,0)$ and lab emission times 1, 2 and 3 are fixed, in natural units with $c=1$. The signed photon list is a permutation of $(-2,2,-5)$. Conditioning on the terminal position $1/10$ and target momentum $(13,5)$ leaves exactly A = $(-2,2,-5)$ and B = $(2,-5,-2)$. Their positive actions $I=\int M\,d\tau$ are $299/5$ and $281/5$ in one energy unit times one time unit. The canonical free action is $-I$. This is a finite prior class, a common lab and a target-only comparison. Total momentum including the photons remains $(22,0)$.

## F02 · What is actually read?

Assume a calibrated coherent interrogation against a common reference, repeatable for the same unknown candidate. At gain $g_j$ the normalized complex fringe coefficient has the form

$$
Z_j=V_j\exp[i(\theta-g_j A)]+e_j,\qquad |e_j|\le\epsilon_j,\quad A=I/\hbar.
$$

Here $0\le V_j\le1$ is a known visibility, identical across candidates but possibly different across settings. The dimensionless gains multiply the action phase. The unknown phase $\theta$ is common across settings, with known phases subtracted. These are assumptions on preparation, instrument and reference. No proposal to tune Planck's constant is involved. For example, scaling all durations by an identical factor within each run scales the free action but would also change the readout event and may change visibility and apparatus phase. Such a protocol needs fresh closure, phase and visibility calibration at every gain.

A single nonzero-visibility channel traces the same circle for all actions. With two such channels the noise-free cross product $Z_2\overline Z_1/(V_1 V_2)$ equals $\exp[-i(g_2-g_1)A]$. Thus candidates differing by $\Delta A$ alias exactly when $(g_2-g_1)\Delta A\in2\pi\mathbb Z$. A zero channel leaves at most one usable setting. Independent unknown offsets destroy this test. Recording the recoil sign instead may distinguish the histories but can erase coherence, and the same terminal event alone cannot establish $V_j>0$.

## F03 · Exact bounded-error threshold

Compare two noiseless templates with separately chosen nuisance offsets, since each candidate can explain the same data with a different value. In channel j the two closed error disks intersect exactly when the center chord is at most $2\epsilon_j$. Put

$$
d=\min_{n\in\mathbb Z}|(g_2-g_1)\Delta A-2\pi n|,\qquad
a_j=2\arcsin\min(1,\epsilon_j/V_j).
$$

Take $a_j=\pi$ at zero visibility. A candidate offset difference is allowed on an arc of half-width $a_j$ centered at the setting's ideal alignment angle. The centers have shortest separation $d\in[0,\pi]$. Both arcs intersect iff $d\le a_1+a_2$ by the circle triangle inequality and the shortest arc between centers. If they meet, channel midpoints provide a shared record. Independent bounded errors allow the midpoint choices simultaneously. Equality is ambiguity, including tangency of the disks.

For a common error radius $e$ and positive visibilities, split the shortest arc at $u$ from the first center. The smallest possible radius minimizes $\max(V_1\sin(u/2),V_2\sin((d-u)/2))$ for $0\le u\le d$. The monotone terms balance at the optimum. Expanding the second sine and solving gives

$$
e_* =\frac{V_1 V_2\sin(d/2)}{\sqrt{V_1^2+V_2^2+2V_1V_2\cos(d/2)}}.
$$

For a zero visibility define $e_*=0$. With equal visibility $V$, $e_*=V\sin(d/4)$. Only $e<e_*$ guarantees discrimination.

## F04 · Choose two gains

Measure actions in units with $\hbar=1$ in this control. For gap $18/5$, the menu $1,1+5\pi/18,1+5\pi/9$ gives shortest separations $\pi,0,\pi$ for pairs 12, 13 and 23. Thus widest spacing aliases exactly. At equal visibility either adjacent pair tolerates errors strictly below $V/\sqrt2$, the greatest possible threshold since $d\le\pi$. A gain-dependent visibility budget changes the comparison. The menu is designed for this known gap.

## F05 · Remaining risk

For a finite set and real target $Y$, keep all candidates whose offset arcs admit the actual record in both disks. Empty sets reject the model or error guarantee. The midpoint of the extreme remaining targets minimizes worst absolute loss. Maximizing over possible observations gives half the largest $|Y_i-Y_j|$ among pairs passing the overlap criterion, including identical pairs. One inequality follows because any common record admits both candidates. The reverse follows by selecting the extreme pair in each feasible set. Pairwise intersection need not imply joint feasibility of an entire collection. Here $Y=I$, so worst error is zero when the pair is separated and $9/5$ otherwise. This is a deterministic guarantee, independent of any statistical sampling model.
