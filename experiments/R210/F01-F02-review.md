# R210 · Independent cross-check of photon transfer and recoil

Reviewed [F01](F01.md) and [F02](F02.md) within [the specified targets](PLAN.md). Conditional pass. The emission and mass-phase models in P052/F04–F05 remain outside this comparison.

## F01

The Lorentz factor multiplying energy density is squared. Dividing the absorbed energy current by the **detector-frame** photon energy removes one Doppler factor. The incidence cosine then cancels the remaining angular denominator in the count expression. The signed momentum factor gives the square with hemisphere sign in the force. Both vanish at grazing incidence. A rest threshold between the lines of the matched two-frequency tables gives force separation $E$ without a count or power difference.

Removing a last row and column leaves a free rectangle of entries. Completing row and column sums determines the remainder. For a full positive product table, either sign of each sufficiently small checkerboard is feasible. Thus testing each mixed difference is necessary as well as sufficient. In the separate threshold-scan example, the negative-beam perturbation at $-\eta$ contains $e^{-4\eta}$, so after multiplication by $e^{2\eta}$ it cancels the positive-beam perturbation. Compact support fixes the total energies. The derivative control uses $8e^4\,10^{-4}<1/4$, even with $e<3$. This example does not need preservation of a joint spectral marginal.

## F02

At fixed initial rest energy, strict convexity gives the equal-energy minimum. Pairwise transfer to a larger unsaturated slot raises the recoil sum until one slot empties or saturates. Zero slots and a zero cap have the stated separate interpretations. The reset requires external energy and momentum accounting.

In a single isolated history only total four-momentum enters. Equality $c|\mathbf P|=L$ requires all nonzero incoming momenta to point in the same direction. Counterpropagating rays can cancel instead. With no net transverse momentum and a fixed absorbed second moment, minimizing invariant mass requires equality in $m^2\le s$. A single ray with nonzero transverse component violates the axial assumption, explaining the different numerical example. The incidence-weighted absorbed ensemble must be specified.

For the transfer table the signed energy derivative uses the difference of the two row derivatives. For count one instead divides each column contribution by its own photon energy before adding. This gives the stated slopes and the full affine segment, including zero response where a conditional mean photon energy is undefined.

Both exact controls passed on independent replay.

    .venv/bin/python -B experiments/R210/F01.py
    .venv/bin/python -B experiments/R210/F02.py
