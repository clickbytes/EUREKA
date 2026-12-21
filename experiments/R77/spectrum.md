# R77 · Auxiliary-spin transform and uniform spectral moments (T01–T02)

Frozen plan `experiments/R77/PLAN.md` at `2bdd837`; execution checkout is `2234a5ba7867c30ae381edc9b4a6db5b8e405bf9`. Pinned native input: time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, `proofs/D5-001.md` and `D5-004.md`; SEED-G graph language at `82e26171e497316cfe1476108a5b18db5456cf46`. Only `experiments/R77/spectrum.md` and `spectrum_check.py` changed; no commits.

## T01 · Pairwise bit energy as an auxiliary-spin edge model

For `n` two-level bits `z_i∈{0,1}`, D5-001 takes
`E(z)=c+Σ_i a_i z_i−Σ_{i<j}J_ij z_i z_j`.
Introduce spins `s_0=1` (auxiliary reference) and `s_i=1−2z_i`, so `z_i=(1−s_i)/2`. Expand each field and pair term. With vertices `0,1,…,n`, write

`E=C+Σ_{0≤a<b≤n}K_ab s_a s_b`,
`C=c+(1/2)Σ_i a_i−(1/4)Σ_{i<j}J_ij`,
`K_0i=−a_i/2+(1/4)Σ_{j≠i}J_ij`,
`K_ij=−J_ij/4` for physical `i<j`.

Thus a pairwise function on `n` bits is an edge-weighted complete graph on `n+1` spin vertices plus a constant. Energies retain the source's physical energy unit (J, or normalized units); `C,K` have energy units and spins are dimensionless.

In the new reading relative to clock `k`, the spin map is `s'_i=s_i s_k` for `i≠k`, while `s'_k=s_k`. Equivalently, permute the auxiliary vertex 0 with physical vertex `k` and then normalize the new auxiliary spin back to +1. Every edge product is unchanged by normalization, so the transformed coefficient table is exactly
`K'_{ab}=K_{π(a)π(b)}`, with `π=(0 k)`.
The constant is unchanged. This recovers D5-001's bit transformation and its pairwise closure. In particular, a change of reference trades edges incident to the auxiliary vertex (linear gaps) for edges incident to the selected physical clock (couplings). It is a relabelling of a diagonal energy function, not an added physical interaction.

## T02 · Mean, variance and third centered moment

Use the uniform measure over all `2^n` bit configurations, equivalently over spin classes with `s_0=1`. For an edge `e={a,b}`, define character `χ_e=s_as_b`. Each edge character has zero mean. Distinct edge characters are orthogonal: `⟨χ_eχ_f⟩=0` for `e≠f`, since their product is a nontrivial spin character. Thus

`⟨E⟩=C`,
`Var(E)=Σ_e K_e²`.

For the third centered moment, expand `⟨(Σ_e K_eχ_e)^3⟩`. Terms with a repeated edge reduce to a single nontrivial edge character and vanish. A product of three distinct edge characters has mean 1 exactly when every vertex has even degree in those three edges, which means they form a triangle. Each triangle has `3!=6` ordered appearances, giving

`⟨(E−C)^3⟩=6 Σ_{0≤a<b<c≤n} K_ab K_ac K_bc`.

The mean is a vertex-independent offset, the variance is total squared edge weight, and the skew moment sums signed triangle products. Under vertex permutation and spin switching (level flips), all three are invariant. The first three moments therefore do not generally identify the full spectrum or graph.

### Explicit same-moment, distinct-spectrum pair

Take `n=4`, `C=0`. Graph A has one edge of weight 2, all others zero: its spectrum is `−2` and `+2`, each with multiplicity 8. Graph B has a four-cycle with all four edge weights 1 on vertices `0,1,2,3`, all other edges zero. Its four edge characters have product +1; the allowed sign patterns have 0, 2, or 4 negative edges, giving spectrum `−4` (multiplicity 2), 0 (12), and `+4` (2). Both have
`mean=0`, `variance=4`, and `third centered moment=0`, but their spectra differ. Their support graphs (one edge versus a 4-cycle) are not vertex-isomorphic, so they also belong to distinct support-graph label classes under vertex permutations/switchings. These are valid pairwise bit energies by T01. They are nongeneric degenerate spectra; this does not contradict D5-001/004's count of `n+1` readings under the stated generic distinct-energy assumptions.

## Source status and scope

D5-001 states and proves the finite relative-reading transformation and group action for diagonal pairwise functions. D5-004 proves the generic `n+1` reading result for `n≥4` using distinct energy levels and the folded-cube automorphism argument; its own `n=3` exception is separate. This turn checks the exact graph transform and moment invariants. No static spectrum is identified with a dynamical clock frequency, and the auxiliary spin is only a reference vertex.

## Exact controls and run record

`spectrum_check.py` uses exact `fractions.Fraction` arithmetic and enumerates every bit string for `n=4` and `n=5`. It checks bit-to-edge energy equality for rational generic coefficients, verifies the D5 relative reading equals the augmented-graph reference swap, and checks enumerated moments against the general triangle formulas. It then exactly enumerates the explicit graph pair.

Command: `.venv/bin/python experiments/R77/spectrum_check.py`

Complete output:

```text
PASS n=4/n=5 exact bit-to-edge transform and relative-reference swap
PASS n=4 exact mean, variance and triangle third moment
PASS same first three moments but distinct spectra/support graphs
moments = ('0', '4', '0')
one-edge distinct spectrum/multiplicity = [('-2', 8), ('2', 8)]
4-cycle distinct spectrum/multiplicity = [('-4', 2), ('0', 12), ('4', 2)]
```

Failed implementation routes retained: the initial coefficient code indexed physical spin `i` as augmented vertex `i` instead of `i+1`; exact n=4 enumeration exposed the mismatch and the auxiliary vertex indexing was corrected. A first sparse-graph triangle sum indexed absent zero-weight edges directly; it now treats missing edges as exact zero. The final complete enumerations pass with exact rational equality and no tolerance.
