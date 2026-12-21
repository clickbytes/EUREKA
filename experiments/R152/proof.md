# R152 · Three equal phase readings

P094/F05 and R150 at fccf67e. Pinned extracts and SHAs in [execution log](RUN-001.md). This is an analytical test of a specified coupling, with the supplied numbers as controls.

## The finite gap

Assume one lab, coherent positive levels with $q=|pc|=\rho|x|$, stable common positive gain, $U_2-U_1=\delta>0$, $M_2-M_1=\eta\delta>0$ (energies in J). Write $h(s)=\sqrt{1+s^2}$ and $v(s)=s/h(s)$, a speed fraction. Replace h beyond dimensionless $a_i>0$ by its tangent $(1+a_i s)/h(a_i)$ to obtain $f_i$. Both value and derivative match. From $H_i=U_i-M_i+M_i f_i(q/M_i)$,

$$B=\frac{H_2-H_1}{\delta}=1-\eta+\frac{M_2 f_2(q/M_2)-M_1 f_1(q/M_1)}{\delta},\qquad
\delta B'=v(\min(q/M_2,a_2))-v(\min(q/M_1,a_1)).$$

Since $v'=h^{-3}>0$ compare arguments directly.

* If $a_2<a_1$ both candidates in the second minimum (level 1) exceed the level-2 minimum for every positive q. Strict decrease holds for **either** order of $M_i a_i$, including a tie.
* If $a_2=a_1=a$, B decreases strictly up to $M_2a$ then remains $1-\eta+\eta/h(a)$. This is precisely R150.
* If $a_2>a_1$, $M_1a_1<M_2a_1<M_2a_2$. The derivative changes from negative to positive only at $M_2a_1$. Any horizontal line intersects at most twice.

Thus three equal values at distinct positive magnitudes force common contact and put even the smallest setting on the shared plateau. Two do not. For $M_1=2,M_2=4,\delta=2$ J and contacts $3/4,4/3$, all three settings $5/3,3,55/12$ lie between $3/2$ and $16/3$ J. Directly $B=(\sqrt{16+q^2}-(8+3q)/5)/2$ gives $13/15,4/5,13/15$. The equality need not even match the common-contact height if absolute gains are known. With unknown scales a common $a=\sqrt{56}/13$ has $1/h(a)=13/15$ and choosing both M and delta half as large puts both equal settings on its plateau. Conversely, on any finite set of strictly root data, changing either contact beyond all its sampled arguments is invisible. This different quantifier was the flaw in the first draft.

With $\eta=0$ the two M agree. Equal contacts give B=1 throughout, unequal contacts can still agree on the entire initial segment. A zero phase readout gain also destroys the test. For $a_1=0<a_2$ B increases immediately, with indices reversed it decreases. Both flat give B=1. Infinite contact means no switch. Both roots decrease strictly and one infinite contact gives the corresponding strict or single-minimum case above. Zero gap makes normalization undefined.

## Local and physical comparisons

At fixed q, with $M_U=\eta$, $g=f-sf_s=1/h(\min(s,a))$, the chain rule gives
$$H_U=1-\eta+\eta g+\mathbf1_{q>Ma}\,a'(U)(q-Ma)/h(a)^3.$$
B averages this derivative over U. The extra term vanishes at contact. $a=a_0+\kappa[(U-U_1)(U-U_2)]^2$ with positive $\kappa$ in J$^{-4}$ preserves both endpoint contacts and derivatives. It leaves all secants and endpoint slopes unchanged but changes interior values where q exceeds the original contact. At the midpoint the derivative of the bump vanishes yet g changes for sufficiently large q.

SEED docs/dispersion-control.md supplies $f-sf_s$. SPECIAL-THEORY-OF-OBJECTIVITY docs/moving-calorimeter.md supplies $dE=v_{\rm lab}dp+dU/\gamma$ on a standard shell. On the root $H_U-1/\gamma=(1-\eta)(1-1/\gamma)$. Identifying time-matters proofs/D1-068.md normalized $b+(1-b)D$ with this derivative and additionally imposing $D=g$ requires $(1-b-\eta)(g-1)$ equal to the extra term above. Even if matched below contact, a varying contact can break it. Versus the all-root secant the exact discrepancy is $(M_1(h_1-f_1)-M_2(h_2-f_2))/\delta$, with each h evaluated at its level argument. It first departs immediately above the earlier contact, positive for level 1 first and negative for level 2 first. At a tie the two tangents have zero curvature beyond contact while the root curvatures there are $M_i^2/(M_i^2+q^2)^{3/2}$ at the common q. Even if these agree at that point they cannot agree on a whole interval for distinct masses. Transfer slope needs the same retained channel and independently fixed gap to identify it with eta.

Use a phase coupling $\phi_j=\delta B(q_j)T_j/\hbar$ after reference subtraction with an independent clock, calibrated dwell and a consistent sign. Equal momentum requires coherence and overlap at readout despite group separation, recoil accounting and known reference pulses. At equal velocity momenta generally differ and the phase along a moving path uses $H-pv_{\rm lab}$, not this secant. Unwrap by a known cycle count or phase continuity with a margin exceeding the error at the wrap ambiguity. Otherwise retain all integer lifts. With phase errors bounded by $e_j$, intersect intervals of radius $\hbar e_j/(\delta T_j)$ around normalized data to test a plateau, checking contact domain and allowed height as well. Disjoint intervals exclude it. Nonzero uncertainty cannot uniformly certify exact equality because arbitrarily close unequal contacts approximate a plateau at finite settings. A stable affine readout with nonzero gain preserves exact equalities, while varying gains and repeated absolute momenta do not supply this test.

Scope of the source substitution. SEED's strict positive curvature excludes a linear tail. R152 retains the differentiation rule and deliberately relaxes that source premise to a convex continuously differentiable continuation. The plateau world with rescaled masses and gap is an alias for normalized beats when those scales can change. With the supplied fixed masses, the unequal example alone disproves the implication from two equal readings.
