# R77/T03–T04 · Reference classes selected by physical bit labels

## Source scope

This is the finite pairwise-spectrum model of time-matters D5-001/D5-004, pinned `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, with the generic distinct-spectrum assumptions in D5-002/D5-004. A reading is an energy function on `{0,1}^n` considered up to ordinary cube permutations and independent bit flips. For `n>=4`, D5-004 proves the full admissible symmetry group has `n+1` reading classes, represented by reference choices `k=0,1,...,n`: k=0 is the original labeling and k=i is relative reading R_i. We add the condition that one or more physically labeled bit functions are measured on every energy level. This is a label constraint, not a claim that relabeling is physically executable or that the static spectrum supplies dynamics.

## One identified bit

Represent a configuration by z∈{0,1}^n. Reference class k=0 has coordinate functions `z_j`. For k=i>0, the D5-001 relative reading has coordinate `z_i` at i and `z_j xor z_i` at every j≠i. Cube symmetries can permute coordinates or complement a coordinate, so a physical bit label z_l is compatible with a class precisely when one coordinate function equals z_l or `1-z_l` on all configurations.

For k=0 this holds for every l. For k=l it holds because the reference coordinate remains z_l. For k≠0,l, the available coordinate functions are z_k and z_j xor z_k; none equals z_l or its complement on the full cube. Therefore one labeled bit l leaves exactly `{0,l}` among the n+1 generic reference classes. This is a necessary and sufficient finite truth-table condition, not only a count argument.

## Two distinct identified bits

For distinct labels i,j, their one-bit compatible sets intersect as `{0,i}∩{0,j}={0}`. Equivalently, both physical bit functions can appear as distinct coordinates in the same class only for the original reference. Thus two distinct labels select a unique reference class modulo ordinary cube permutations and flips. They do not recover all pairwise couplings or forbid remaining cube symmetries among unlabeled bits. If an ordinary cube symmetry permutes/complements the remaining coordinates while fixing the two labeled functions, it remains a residual description symmetry.

Physical labels must be distinguished from coordinate names: allowing arbitrary renaming to count as a physical relabeling would erase the added information. A sign/bit complement is likewise allowed only as a description symmetry when it preserves the measured bit record; it cannot change the measured 0/1 assignment. The enumeration checks equality up to complement only for the role of a coordinate convention, then requires distinct labeled bits to map to distinct coordinate functions.

## Degeneracies and limits

The exact `n+1` class statement relies on a generic spectrum with distinct energy levels, as D5-004 specifies. If distinct configurations share energy, a bit may not be a single-valued function of energy level; then the stipulated “measured at every level” record is undefined unless the degeneracy is resolved by an additional observable. If a nongeneric energy has extra admissible symmetries, its actual reading orbit can collapse or change; the generic class count does not apply. This is not a counterexample to D5-004. For n=3, D5-004 explicitly has the exceptional larger automorphism group; the theorem is not applied. For n<4, no conclusion is claimed here.

## Verification

Run `.venv/bin/python experiments/R77/readings_check.py`. Exact finite enumeration constructs all configurations and the n+1 representative reference maps for n=4 and 5, then checks coordinate truth tables. For every physical bit it verifies exactly two compatible reference classes; for each pair of distinct bits it verifies exactly one class. It also checks the n=3 caveat is not silently included. Enumeration validates these finite controls; the general n≥4 class theorem is inherited from D5-004, not reproved by the finite test.
