# R111 proof · finite photon order and observed histories

## Conventions and question

Work in 1+1 dimensions with $c=1$, metric $(+,-)$, and a target that coasts freely between emissions. Its four-momentum is $P=(E,p)$. Each listed photon has a fixed future-null momentum $q_i=(\epsilon_i,s_i\epsilon_i)$, with $\epsilon_i>0$ and $s_i\in\{-1,+1\}$. The list is fixed; only its order varies. Let
$$
P(S)=P_0-\sum_{i\in S}q_i,\qquad P_f=P(\{1,\ldots,n\}).
$$
Assume the initial and final target momenta are future timelike. Between events the target coasts for fixed, nonnegative pre-event lab-time slots $w_0,\ldots,w_{n-1}$. Slot $k$ follows exactly $k$ emissions. The initial state is included at $k=0$; the final state after the last emission is not included. A separate final coast would add the same term to every order.

The two rates are
$$
r_\tau(E,p)=\frac{\sqrt{E^2-p^2}}{E}=\frac{d\tau}{dt},\qquad
r_\phi(E,p)=\frac{E^2-p^2}{E}=\frac{M^2}{E}.
$$
The first rate is dimensionless; the second has energy units and is the mass-proper-time action rate $M\,d\tau/dt$ in units $c=\hbar=1$. Dividing its integral by $\hbar$ restores the phase. These objectives are distinct. For an order $\pi=(\pi_1,\ldots,\pi_n)$, write $S_k=\{\pi_1,\ldots,\pi_k\}$ and
$$
J_g(\pi)=\sum_{k=0}^{n-1} w_k r_g(P(S_k)),\qquad g\in\{\tau,\phi\}.
$$

## T01 · Exact subset recursion

First, every order is kinematically feasible under the strict final condition. For any prefix set $S$,
$$
P(S)=P_f+\sum_{j\notin S}q_j.
$$
The future timelike cone is closed under addition of future causal vectors: the sum has positive time component and positive Minkowski norm. Thus a future-timelike $P_f$ plus the remaining future-null photons is future timelike. This proves every pre-event and post-event prefix is future timelike. It is also a practical feasibility gate: if $P_f$ is not strictly future timelike (including a nonzero future-null, spacelike, or past-directed vector), the strict-target problem is rejected. This criterion does not impose a material preparation or emission mechanism.

For a precedence relation, let $B_i$ be the set of events that must precede event $i$. Define $V_g^-(S)$ and $V_g^+(S)$ as the minimum and maximum continuation costs from a state after the emissions in $S$. With $N=\{1,\ldots,n\}$,
$$
V_g^-(N)=V_g^+(N)=0,
$$
and for $S\ne N$,
$$
V_g^-(S)=w_{|S|}r_g(P(S))+
\min_{i\notin S:\,B_i\subseteq S}V_g^-(S\cup\{i\}),
$$
$$
V_g^+(S)=w_{|S|}r_g(P(S))+
\max_{i\notin S:\,B_i\subseteq S}V_g^+(S\cup\{i\}).
$$
An empty candidate set means the precedence constraints have no linear extension and is rejected. Without precedence constraints all remaining events are candidates. Each of $2^n$ subsets has at most $n$ outgoing transitions, so time is $O(n2^n)$. Storing one value and one backpointer per subset uses $O(2^n)$ space; the readable checker stores a complete order tuple at each state and therefore uses $O(n2^n)$ space and up to an extra factor of n in tuple copying time. The recursion includes the current pre-event slot once and terminates with zero at the final state; it does not accidentally count a post-event slot.

## T02 · Adjacent swap criterion

Suppose two adjacent events $a,b$ follow prefix state $P=(E,p)$, at slots $k,k+1$. Their common state after both events is $P-q_a-q_b$. All terms cancel between the two orders except the slot after the first event:
$$
J_g(\ldots ab\ldots)-J_g(\ldots ba\ldots)
=w_{k+1}\big[r_g(P-q_a)-r_g(P-q_b)\big].
$$
For $q_i=(\epsilon_i,s_i\epsilon_i)$, the phase-action bracket is explicitly
$$
\left(E-\epsilon_a-\frac{(p-s_a\epsilon_a)^2}{E-\epsilon_a}\right)
-\left(E-\epsilon_b-\frac{(p-s_b\epsilon_b)^2}{E-\epsilon_b}\right),
$$
and the proper-time bracket is
$$
\frac{\sqrt{(E-\epsilon_a)^2-(p-s_a\epsilon_a)^2}}{E-\epsilon_a}
-\frac{\sqrt{(E-\epsilon_b)^2-(p-s_b\epsilon_b)^2}}{E-\epsilon_b}.
$$
If $w_{k+1}>0$, the sign gives the exact local improvement test: $ab$ lowers the chosen objective iff its bracket is negative. At zero slot length there is a tie. The result is local to this prefix and adjacent pair; it does not establish a greedy global optimizer.

## T03 · Greedy counterexample with independent enumeration

Take
$$
P_0=(21,-2),\quad q_a=(4,-4),\quad q_b=(6,-6),\quad q_c=(5,5),
\quad (w_0,w_1,w_2)=(5,1,6).
$$
The final target is $P_f=(6,3)$, with $P_f^2=27>0$. All six permutations are therefore feasible by T01. Direct enumeration gives the exact phase-action sums:

| Order | $J_\phi=\sum w_k M_k^2/E_k$ | $J_\tau=\sum w_k M_k/E_k$ |
|---|---:|---:|
| abc | $596524/3927$ | 10.08841959129614362568 |
| acb | $134455/714$ | 11.77980310045958730041 |
| bac | $172178/1155$ | 10.05915293941223908612 |
| bca | $3725/21$ | 11.91098605190427716149 |
| cab | $61987/336$ | 11.68596603954342032133 |
| cba | $296327/1680$ | 11.84641564287201472197 |

To make the greedy claim precise, define “minimum-rate greedy” to choose first the event minimizing $r_\phi(P_0-q_i)$, then continue by the same rule at each prefix. The first-step rates are $285/17$ for $a$, $209/15$ for $b$, and $207/16$ for $c$, so it chooses $c$. Its best completion is $cba$, at $296327/1680$, while exhaustive optimization chooses $bac$, at $172178/1155$. The loss is exactly $72107/2640>0$. This refutes that stated greedy policy for this one list and slot vector. It does not show all greedy rules fail or that a different policy is always optimal. The table and subset recursion agree; exact rational arithmetic is used for phase action and 50-digit arithmetic for proper time.

## T04 · Partial order, uncertain slots, and rejection

Restrict the same example by requiring $a\prec c$. The allowed linear extensions are $abc, acb, bac$; the exact phase-action interval is therefore
$$
\left[\frac{172178}{1155},\frac{134455}{714}\right].
$$
If, in addition, the three slots are independently known only within $[w_k-1/10,w_k+1/10]$, the exact enclosure over this rectangular timing uncertainty and all allowed orders is
$$
\left[\frac{239381}{1650},\frac{919607}{4760}\right].
$$
The lower endpoint minimizes using the lower slot endpoints; the upper endpoint maximizes using the upper endpoints, valid because $r_\phi>0$. Coupled timing constraints require retaining their joint feasible set rather than applying these independent endpoints.

For a general finite order-information record, the same subset recursion restricted by $B_i$ returns sharp extrema over the compatible linear extensions. If the precedence graph is cyclic it has none. Separately, with $P_0=(6,0)$ and photons $(3,3),(3,-3)$, the final state is the zero vector $(0,0)$, which is not strictly future timelike (and is not a positive-energy null vector). It is rejected even though the initial state and both photons meet their individual domains. A nonzero future-null final state is also excluded by the strict final-mass assumption.

## T05 · Minimum order-sensitive sensor in a declared class

For the T03 list, every permutation has the same final four-momentum $(6,3)$, so a final-only momentum record contains no order information; yet all six phase-action values differ. In the declared noiseless instrumentation class, one scalar signed target-momentum channel $p(t)$, sampled immediately after each emission with event timestamps, is sufficient. Starting from known $p_0=-2$, its changes $+4,+6,-5$ identify the three distinct target recoil impulses, hence the full order and the objective. Zero additional time-resolved scalar channels cannot distinguish orders from the common final momentum, so one is minimal in this channel-count sense. This does not claim feasibility under finite detector resolution, missed events, or uncertain photon labels.

The phase-action result is a stipulated kinematic functional. Interpreting it as an internal transition phase still requires a transition Hamiltonian, coherent preparation, reference and readout. The whole isolated target-plus-photon momentum is conserved; it does not encode the target's intermediate order when only endpoint momentum is retained. The mathematical optimization neither imports the conditional clock calibration of time-matters nor validates a physical preparation protocol.

## Scope and reproducibility

The check uses exact rational momenta and phase actions, independent full permutation enumeration for small lists, 50-digit proper-time evaluation, precedence and timing uncertainty, and invalid final/ordering controls. The stated $10^{-10}$ tolerance applies to comparisons involving square roots. No large-$n$ runtime benchmark, detector-noise model, empirical data, universal greedy theorem, or novel physical law is claimed. Source pins and full command output are recorded in `RUN-001.md`.
