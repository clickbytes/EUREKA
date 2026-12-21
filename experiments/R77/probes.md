# R77 · T05 exact recovery of pairwise energy coefficients

**Status:** exact finite-dimensional identification result for the diagonal pairwise model in pinned time-matters D5-001. It describes energy probes, not dynamical transitions or physical clock rates.

## Model and minimal count

For n two-level bits `z_i∈{0,1}`, D5-001 assumes

`E(z)=c+sum_i a_i z_i - sum_{i<j} J_ij z_i z_j`.

The coefficient vector has `d=1+n+n(n-1)/2` unrestricted real entries. A configuration probe returns one linear functional of this vector. Fewer than d scalar probes have design-matrix rank at most d−1 and therefore leave a nonzero coefficient nullspace: exact unrestricted recovery is impossible. This is a linear-algebra obstruction, independent of probe placement.

A d-probe set attains the bound: reference `0`, each of n single excitations `e_i`, and each of `n choose 2` double excitations `e_i+e_j`. Their readings give

`c=E(0)`, `a_i=E(e_i)-E(0)`,
`J_ij=E(e_i)+E(e_j)-E(e_i+e_j)-E(0)`.

Thus `d` is necessary and sufficient for unrestricted pairwise coefficients. The coefficient design matrix is triangular after this ordering, with diagonal entries of magnitude 1, so it has full rank exactly.

## Explicit fewer-probe counterexample

For n=3, d=7. Probe the six configurations `000,100,010,001,101,011`, omitting `110` and `111`. The two distinct coefficient sets `E_0(z)=0` and `E_1(z)=-z_1 z_2` agree on all six probes, but differ at `110` and `111`. Therefore six probes do not identify J_12. This is one concrete fibre with two target coefficient vectors, in the sense of P016/F01: the coefficient target does not factor through the reduced record. The general rank argument covers every possible probe set with fewer than d records.

## Pinned-source relation and scope

D5-001 proves that the pairwise class is preserved by relative readings and gives transformations of gaps/couplings. T05 asks what an energy record must contain to recover coefficients in a chosen reference labelling. The probe count does not resolve D5-001's separate ambiguity between reference readings; coefficient recovery assumes the probe configurations are physically and consistently labeled. P016/F01 supplies the exact factorization criterion: a target is recoverable from a record iff it is constant on every record fibre. The explicit omitted-double example violates that criterion. No claim is made that measured physical spectra provide these configuration-resolved probes or that coefficients are transition frequencies.

## Verification

`probes_check.py` constructs exact rational design matrices for n=4 and n=5, verifies rank d and exact recovery of rational coefficients, checks the n=3 six-probe collision, and verifies that the full d probe set separates the colliding models. All identities use exact rational arithmetic.
