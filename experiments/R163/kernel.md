# R163 · Arm 4: a compact conserved kernel invisible to full records

## Construction

Use coordinates `x⁰=ct` (all four coordinates in metres) and metric `η=diag(−1,1,1,1)`. Let `φ(x)` be a nonzero smooth scalar with compact spacetime support strictly inside the device world tube. Define

`δT^{μν}=ε(∂^μ∂^ν−η^{μν}□)φ`,  `□=η^{αβ}∂_α∂_β`.

This perturbation is symmetric. Commutation of derivatives gives exact local conservation:

`∂_μδT^{μν}=ε(□∂^νφ−∂^ν□φ)=0`.

It is generally nonzero locally. For example `δT^{00}=ε∇²φ`; any compact bump with nonzero spatial Laplacian somewhere produces a local energy-density perturbation. In `x⁰=ct` coordinates each derivative contributes m⁻¹, so if `ε` is dimensionless, `φ` has units J/m. Then every `δT^{μν}` has units J/m³ = Pa. Equivalently, absorb a dimensional amplitude into `φ`.

## Identical full records on all translated slices

For every complete spacelike hyperplane Σ, its integrated four-momentum perturbation times c (energy units, surface covector with positive time component) is

`cδP^ν(Σ)=∫_Σ δT^{μν} dΣ_μ`.

Because `δT` is conserved and compactly supported in spacetime, this integral is independent of Σ: the divergence theorem applied between any two such slices has no side contribution at spatial infinity. Choose a translated slice wholly before the compact support, where the integral is zero. Therefore `cδP^ν(Σ)=0` on every translated slice, for every subluminal normal and every orientation. In particular all signed energy and three momentum records, including both transverse momentum components, are unchanged. This is stronger than cancellation for a finite set of boosts: the perturbation lies in the kernel of the entire full-record map.

The constant-time form makes the transverse components explicit. One has `δT^{00}=ε∇²φ`, whose spatial integral vanishes by compact support, and `δT^{0i}=−ε∂₀∂ᵢφ`, whose spatial integral also vanishes for each `i=1,2,3`. Covariant conservation then carries the zero four-vector to tilted slices. Reversal and arbitrary direction sweeps do not recover the local perturbation.

## Dominant two-world embedding and closure

Let a smooth compact spatial density `ρ(x)≥0` be positive on a neighborhood containing the support of `φ`, with integral one and units m⁻³. Choose constants `a>0`, `W>a`, and `0≤κ<min(1,(W−a)/a)`, with a and W in J and κ dimensionless. A static split is

`T_sel,0 = ρ diag(a, κa, κa, κa)`,
`T_cmp,0 = ρ diag(W−a, −κa, −κa, −κa)`.

Each part strictly satisfies DEC (`|pressure|<energy density`); their sum is static dust `ρ diag(W,0,0,0)`. Construct two worlds by adding `+δT` to the selected part in world 1 and `−δT` in world 2, while adding the opposite perturbation to the complement in each world. The total tensor remains exactly the same static dust in both worlds. Each perturbation is separately conserved. A nonzero κ leaves the same opposing force densities ±κa∇ρ in the two parts in both worlds. Setting κ=0 makes even the individual parts separately conserved. Choose `|ε|` small enough that both perturbed parts remain inside the open DEC cone throughout the compact support. Outside it the baseline already obeys DEC. Thus both worlds have smooth compact differences, satisfy DEC, have identical closed totals, and differ locally in their selected tensors while giving exactly identical signed full records on every translated slice.

The strict baseline margin is essential for the small-perturbation DEC argument; a boundary DEC state would not guarantee it. `ρ` may be chosen positive on a compact neighborhood of the perturbation support, so its support remains inside the known ball. This construction is an obstruction to local-tensor reconstruction from integrated full records, not a proposed material model. It uses no canonical-momentum identification or equation of state.

## Exact check

Run `.venv/bin/python experiments/R163/kernel.py`. SymPy verifies symmetry, the four exact divergence identities, the constant-time energy and momentum divergence forms, and a nonzero local witness. Compact support and the all-hyperplane charge argument are analytic; the script does not sample a spacetime history.
