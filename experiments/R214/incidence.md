# R214 worker note · F01 incidence and F02 reduction

Scope: independent algebra for the common-part and pair-only event-set arms in the frozen R214 plan. Counts are positive integrals in each channel. After dividing a channel's union count by itself, the atomic weights are dimensionless and strictly positive. This is a set-incidence statement; it does not identify a count share with a duration.

## F01 · One channel at a time

For one channel write the normalized window shares as `x=(x1,x2,x3)`. The three exclusive atoms and the common atom have the same units (counts before normalization; dimensionless after it). All equations below apply separately to A and B. There is no cross-channel constraint at this stage.

### Common-part arm

Let `a_i>0` be the exclusive atom in window i and `h>0` the atom common to all three. The incidence equations and union normalization are

```text
x1=a1+h,  x2=a2+h,  x3=a3+h,
1=a1+a2+a3+h.
```

Summing gives `h=(x1+x2+x3−1)/2`, and hence the exact share domain

```text
h>0 and xi>h for each i.
```

Equivalently, `x1+x2+x3>1` and `xj+xk<1+xi` for each i. The latter inequalities also imply `xi<1`: because `xj>h` and `xk>h`, `xi=1+2h−xj−xk<1`. Necessity follows from the equations. For sufficiency set `h=(Σx−1)/2` and `ai=xi−h`; the stated strict inequalities make all four atoms positive, and `Σa+h=1` by substitution.

For example, `x=(1/2,3/5,7/10)` gives `h=2/5` and `(a1,a2,a3)=(1/10,1/5,3/10)`, all exact and positive.

### Pair-only arm

Let `a_i>0` be the exclusive atom in window i and let `p_ij>0` be the atom in exactly windows i and j. There is no triple atom. The equations are

```text
x1=a1+p12+p13,  x2=a2+p12+p23,  x3=a3+p13+p23,
1=a1+a2+a3+p12+p13+p23.
```

Writing `S=Σxi` and `P=p12+p13+p23`, summing the windows gives `S=1+P`; summing the exclusive atoms gives `Σai=2−S`. Thus strict positive atoms require `1<S<2`; also each `xi<1` because the union contains positive atoms outside that window. These are sufficient too.

For a constructive proof, assume `0<xi<1` and `1<S<2`, put `P=S−1`, and index the three edges by their opposite vertex: `t_i=p_jk/P`, where `{i,j,k}={1,2,3}`. Define

```text
L_i=max(0,1−xi/P),  δ=(1−ΣL_i)/3,  t_i=L_i+δ.
```

Here `δ>0`. To check it, let K be the set of indices with `xi<P`. If `|K|=0`, `ΣL=0`. If `|K|=1`, `ΣL<1` since that one `xi` is positive. If `|K|=2`, `ΣL<1` is equivalent to `P<xj+xk`, which follows from `P=S−1` and `xi<1`. If `|K|=3`, it is equivalent to `P<1`, which follows from `S<2`. Therefore `t_i>L_i`, `Σt_i=1`, and each is positive. Set `p_jk=P t_i`; then the total pair mass is P and the incident pair mass at i is `P(1−t_i)<xi`, so `ai=xi−P(1−t_i)>0`. The atoms sum to `S−P=1` and reproduce every window share. `pair_atoms` implements this construction using exact fractions.

The exact domain for this arm is therefore

```text
0<xi<1 (i=1,2,3), and 1<x1+x2+x3<2.
```

The two share domains are incomparable. For example, `(4/5,4/5,4/5)` is common-part admissible (`h=7/10`, each exclusive atom `1/10`) but has sum 12/5 and is pair-only inadmissible. Conversely `(1/10,4/5,4/5)` is pair-only admissible (sum 17/10) but fails the common-part condition `x1>h=7/20`. Thus `Σx=2` is allowed in the common-part arm and forbidden in the pair-only arm.

## F02 · Ratio elimination checkpoint

Let `r_i=B_i/A_i>0` be the three measured window ratios and `u=B_U/A_U>0` the union ratio. Normalize the A union and B union independently. If their share vectors are x and y, then the ratio equations give

```text
x in D, y in D, and yi=(ri/u) xi,
```

where D is the applicable F01 domain. This is the exact elimination setup; the two normalizations must remain separate. In particular, substituting `yi=ri xi` would silently set the union ratio to one.

For the pair-only arm, D has the simple box-and-sum form. Set `c_i(u)=min(1,u/ri)` and `C=Σc_i`. Then the exact feasibility test can be stated without share variables. First require `C>1`. Let `L` be the minimum of `Σri zi` over the closed capped simplex `0≤zi≤c_i, Σzi=1`; compute it by filling unit mass in increasing-r order. Let `H` be the maximum of `Σri zi` over `0≤zi≤c_i, Σzi=min(2,C)`; compute it by filling that mass in decreasing-r order. Then

```text
pair-only fit exists exactly when C>1, L<2u, and H>u.
```

Reason: the open share domain has `Σx∈(1,2)` and `0<xi<c_i`. Its linear image under `r·x` is an interval. The infimum is L and the supremum is H; both are limiting rather than attained because the relevant share boundaries are strict. The required union condition is that this image intersect `(u,2u)`. Convexity gives the stated two strict comparisons. This is a finite rational check after sorting the three ratios. `pair_ratio_feasible` implements it with exact fractions.

The upper bound alone cannot handle small u. The [coordinator proof](RUN-001.md) reduces this test to that upper bound and its reciprocal, without any further restrictions. The two directions are both essential.

For the common arm impose both positive sums above one and all three triangle tests on each of x and y. This gives eight comparisons, or eleven if the redundant three positive x coordinates are listed too. An earlier count of six or nine was incorrect. The proposed alternative of enumerating dual rays was not pursued, since the constructive proof directly eliminates all shares.

Equality is excluded at every true boundary. In particular S=2 is impossible for pair-only incidence. A draft also excluded it for the common arm, where x=(2/3,2/3,2/3) actually gives h=1/2 and each exclusive 1/6.

## Exact controls and reproduction

`python experiments/R214/incidence.py` checks the common-arm reconstruction and three asymmetric pair-arm constructions with `fractions.Fraction`, and checks representative excluded share vectors. It prints `PASS R214 incidence rational controls`. These are exact algebraic controls, not simulations and not checks of TeX or physical truth.

The response and action premises remain those conditionally stipulated by R214/P103. The normalized shares here are called w in the paper. The local ratios r here are called x there.

## Correction retained

The first draft called the pair-only domain strictly larger than the common-part domain. That comparison was incorrect. The domains are incomparable, as shown above: `(4/5,4/5,4/5)` belongs only to the common-part domain, while `(1/10,4/5,4/5)` belongs only to the pair-only domain. The corrected comparison is the one used throughout this version.

In the second counterexample the draft value 3/10 for the required common weight was an arithmetic slip. The corrected value is (17/10−1)/2=7/20. The rejection is unchanged.
