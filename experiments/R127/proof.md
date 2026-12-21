# A01 · Which constant survives a transition network?

## F01 · What the two balances determine

Take a state before (i) and after (f) simultaneous emission of opposite light pulses with energy L/2 each in the emitter rest frame. There is no recoil. No other external work, support, or uncounted radiation crosses the boundary. Energies U and L are in joules, inertial coefficients m in kg, speed c in m/s. In the comparison frame the body has the same speed v before and after, with $\beta=v/c$ and $\gamma=(1-\beta^2)^{-1/2}$. The stipulated light transformation gives the sum
$$
\tfrac12 L\gamma(1-\beta\cos\phi)+\tfrac12 L\gamma(1+\beta\cos\phi)=\gamma L.
$$
Write $H_j(v)-U_j=K_j(v)+C(v)$ with the same reference convention for both states. The two energy balances give
$$
U_i-U_f=L,\qquad H_i-H_f=\gamma L,\qquad K_i-K_f=(\gamma-1)L.
$$
For $K_j(v)=m_j v^2/2+o(v^2)$ divide by $v^2/2$ and take the limit. The **positive loss** is $m_i-m_f=L/c^2$. No absolute normalization entered. An unknown state-dependent change in C at order two would contaminate the inference. If recoil is allowed, comparing the same speed on each side requires another argument.

This follows the two balances in the September 1905 paper through its low-speed step, in the Fourmilab edition of the 1923 translation. Einstein explicitly keeps the reference constant unchanged during emission. His original mass-change argument, the editor's modern notation and our inverse problem are different layers. The network analysis below is our extension. A conserved additive charge in that extension is distinct from the frame reference C.

## F02 · Differences identify one constant per component

Let $M_j=m_j c^2$ be the independently calibrated inertial coefficient in joules and $d_j=U_j-M_j$. Each measured transition gives $d_i-d_f=0$. Stack the corresponding rows $e_i-e_f$ into D. If arbitrary observed losses are specified before assigning states, their signed sum around every undirected cycle must vanish. Necessity follows by telescoping. For sufficiency choose a reference state in each component and integrate the signed losses along paths. Two paths differ by cycles. Strictly positive absolute rest energies can be achieved by raising each reference in this differences-only problem.

For n states and k connected components (including isolated vertices), $Dd=0$ iff $d=Bz$ where the columns of B indicate components. Indeed every edge equates its two values and paths propagate equality. Thus $\operatorname{rank}D=n-k$. A spanning forest of n-k exact differences suffices. More edges in a component test consistency but cannot supply an absolute reference.

## F03 · Composite balances can leave a conserved offset

Let stoichiometric rows S count incoming minus outgoing whole entities. Include all binding energy inside the chosen states, and require additive separated endpoints. Only add $Sd=0$ when the independently justified balances give $SU=SM$ including all external corrections in the same units. It is not a consequence of merely naming a reaction. For example, an isolated transition between sets of mutually resting emitters with both sets comoving and only a symmetric light loss gives the same subtraction as F01 for the summed inertial coefficients. An external apparatus or relative motion must be included explicitly or the row is unavailable.

The exact residual freedom is $d=Bz$, $SBz=0$. For a single connected component a row with unequal total counts fixes the remaining common constant. Multiple components need rank, not just count change. Take four states $A^*,A,B,C$ with $M=(5,4,3,6)$ J. Use $A^*\to A$ and $A+B\to C$, each releasing 1 J, plus $A+A\to C$ releasing 2 J. Thus
$$
d_{A^*}=d_A,\quad d_A+d_B=d_C,\quad 2d_A=d_C.
$$
Consequently $d=t(1,1,1,2)$ for any $t>-3$ J. At $t=0$ and $t=1$ J every M, every release and every kinetic law below agrees. The C rest energy differs by 2 J. The positive integer vector is conserved by all three reactions even though two change the number of entities. The energy assigned per unit of that conserved quantity is undetermined. These are formal balances, without a proposed reaction mechanism.

## F04 · Which anchor suffices?

Given external linear readings $A U=y$ and known M, stack $N=[D;S;A]$ vertically with right side $b=(0,0,y-AM)$. Exact consistency requires b in the column space and some solution with $M+d>0$. For a feasible set,
$$
\ell^T U\text{ is fixed}\quad\Longleftrightarrow\quad \ell\in\operatorname{row}N.
$$
If $N^Tw=\ell$, the value is $\ell^TM+w^Tb$. Otherwise a null vector has nonzero pairing with $\ell$. Small changes along it preserve strict positivity and every reading. All coordinates require at least $k-\operatorname{rank}(SB)$ additional independent scalar anchors before any A readings. This count is attainable with selected coordinate readings because coordinate functionals span the dual of the nullspace. Restricted menus can fail even with many readings. Uniqueness does not guarantee $U=M$. The anchor values must also be consistent with zero defect. In F03 a measurement of $U_C$ fixes t, while another observation of $U_A-U_B$ is useless.

## F05 · A kinematic realization and two stronger premises

Use one spatial dimension, $q=pc$, and for each state take
$$
H_j(p)=d_j+\sqrt{M_j^2+q^2}.
$$
Then $H_j(0)=M_j+d_j$, $H_j''(0)=c^2/M_j=1/m_j$, and at matched velocity $p_j=\gamma M_jv/c^2$, $K_j=(\gamma-1)M_j$. Every row that annihilates d has the same boosted energy loss $\gamma L$ and signed momentum loss $\gamma v L/c^2$ as the moving radiation, in the convention that the emitter moves at +v. Equal offsets per conserved charge cancel at the boundary. This free Hamiltonian only realizes the ledger. It supplies neither an emission mechanism nor Lorentz covariance of its assigned absolute energies.

Two stronger routes must be distinguished. If **the assigned energy** is the time component times c of a Lorentz four-vector with rest momentum zero, then $H_j(v)=\gamma U_j$ and matching $d_j+\gamma M_j$ at any nonzero speed requires $(\gamma-1)d_j=0$. Equivalently, on the positive shell the rest energy is the invariant energy. This route adds covariance. In a separate homogeneous route $H=Uf(pc/U)$, $m=U/(c^2 f''(0))$. The SEED norm and strict convexity give the positive root, hence $f''(0)=1$. Only this local curvature is needed for $U=mc^2$. The log-cosh control has that same curvature without the full norm. Neither route follows just from graph connectedness. No proof of new physics, empirical validation or claim of historical priority.
