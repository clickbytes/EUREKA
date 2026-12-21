# R117 · Where the two share models diverge

## F01 · Common kinetic form

Write $q=pc$ in joules and $H=U-M+\sqrt{M^2+q^2}$ with $M>0$ an **energy** scale. Here $U=H(0)$ labels a receiver state, $M/c^2$ is its inertial mass and $\partial_p H=cq/\sqrt{M^2+q^2}$. All statements refer to a single lab frame. Fix the two alternatives separately.

- **H, homogeneous observed norm** (P022/F03). With $k_H=1-b_H\in(0,1]$ constant, $H/U=1+(\sqrt{1+k_H^2q^2/U^2}-1)/k_H$. Hence $M=U/k_H$ and $U-M\le0$. The selected branch needs the additional norm and a selection condition such as strict convexity.
- **A, additive excitation** (P044/F01). Before a constant change of energy reference, $U=U_0+x$ and $M=U_0+k_A x$, $0<k_A\le1$. The offset is $(1-k_A)x$. No affine rule for a measured process fixes either Hamiltonian without a further coupling assumption.

## F02 · What motion fixes

At any one state, equality of all velocities as functions of calibrated momentum is equivalent to equal $M$. Necessity follows from $H''(0)=c^2/M$, sufficiency by substitution. The Hamiltonians then differ by one constant. If the rest energies have an absolute common calibration, the values must also match. With a free zero one relative constant can align the initial values. Do this once, never independently for each state. Changing the zero of an already selected homogeneous Hamiltonian does not authorize replacing $U$ inside its square root.

For example, the H state $U=8$ J and $k_H=4/5$ has $M=10$ J. Use A with $U_0=10$ J and $x=0$, shifting its displayed energy by $-2$ J once. This compares the same kinetic law and permits a common displayed rest label. If instead both arms must use the same unshifted $U$ and excitation $x\ge0$, then $M_A\le U\le M_H$. A nontrivial initial match may already be impossible. Signed excitation $x=-10$ J with $U_0=18$ J also gives the matched values at $k_A=4/5$.

## F03 · The second state

Independently calibrate a nonzero rest-energy increase $Q$ and denote $\lambda=\Delta M/Q$. We assume $M+\lambda Q>0$. The alternatives predict

$$
\lambda_H=1/k_H\ge1,\qquad \lambda_{\rm SR}=1,\qquad \lambda_A=k_A\le1.
$$

Given an initial match, equality at a second state up to the same constant requires and suffices for $\lambda_H=\lambda_A$. In these ranges both must be one. The rest offset changes by $(1-\lambda)Q$. Free state-dependent zeros remove the common $Q$ premise. Allowing $k_H$ to vary can instead match $k_H(U)=U/M_A(U)$ wherever $0<U\le M_A$ in the chosen normalization. Then the constant-share test no longer applies. A drifting partition must specify whether it governs a derivative or a finite fraction.

## F04 · Two transfer protocols

At fixed $q$, put $M'=M+\lambda Q$ and $F(m)=\sqrt{m^2+q^2}$. Rationalization gives

$$
\Delta H_p=(1-\lambda)Q+\lambda Q\frac{M'+M}{F(M')+F(M)}.
$$

For $Q>0$ its derivative in $\lambda$ is $Q(M'/F(M')-1)<0$ at nonzero momentum. At rest every gap is $Q$. For $|q|\to\infty$ the gap tends to $(1-\lambda)Q$, negative for $\lambda>1$. An energy decrease at fixed momentum cannot be supplied by incoming photons alone.

At common speed $v$ with $\beta=v/c$ and $\gamma=(1-\beta^2)^{-1/2}$ the momentum must change. From $pc=\gamma\beta M$,

$$
\Delta H_v=Q[1+\lambda(\gamma-1)],\quad
c\Delta p=\gamma\beta\lambda Q,\quad
\Delta(H-pv)=Q[1+\lambda(1/\gamma-1)].
$$

An incoming radiation-only ledger requires $\Delta H_v\ge c|\Delta p|$, equivalent for $Q>0$ to $1-\lambda+\lambda\sqrt{(1-|\beta|)/(1+|\beta|)}\ge0$. This is sufficient for a decomposition into two incident null pulses of nonnegative lab energies $(\Delta H_v\pm c\Delta p)/2$. It does not imply a realizable absorber. If the inequality fails, a different source or work ledger is needed. The receiver is open. An isolated whole including sources, fields and supports must balance its complete energy and momentum. No transformation law for the alternative four-momenta was assumed.

## F05 · A discriminator with units

For a known nonzero speed, one measured momentum change gives $X=c^2\Delta p/(\gamma v)=\lambda Q$ in joules. If the common calibrated reading is $Q_0$ with error $\epsilon_Q$ and $X$ has error $\epsilon_X$, the possible reported interval is $\lambda Q_0\pm(\lambda\epsilon_Q+\epsilon_X)$. Nonoverlap is exactly the criterion for guaranteed pairwise classification in this bounded independent error model. With $Q_0=4$ J, both errors 0.1 J and $\beta=3/5$, the H, SR and A intervals are [4.775,5.225], [3.8,4.2] and [3.02,3.38] J for $\lambda=1.25,1,0.8$. All three ledgers are future causal here. Arbitrarily small departures from one cannot be distinguished uniformly at fixed error. Without independently measuring the initial inertia and rest transfer, this test loses its interpretation.

The STO calorimeter assumes the SR invariant. Its fixed-speed and fixed-momentum answers reappear at $\lambda=1$ with $U=M$. The alternative calculations compare premises. They do not refute STO, Einstein or time-matters. The latter's affine observation map is distinct from a dynamical transfer rule.
