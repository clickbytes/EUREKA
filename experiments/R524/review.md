# Independent review · R524

## Mandatory

No algebraic correction found for the stated model. The exact cancellation identity and the complete-grid boundedness criterion hold when `H=GᵀG` ranges over Gram matrices with unrestricted canonical field dimension and only the centered, differenced bounds `|B_ij|≤E_ij` are used. If `q=Tλ=Sμ`, then `qᵀHq=λᵀBμ` gives the finite bound. If `q` is outside either span, a rank-one Gram witness from that span's orthogonal complement gives zero on the complete differenced grid and unbounded `qᵀHq`. The R524 checker contains both span witnesses and the missing-cell off-diagonal example.

The result is about the differenced grid only. It must not be read as a criterion for raw detections `η_i(f_j)` or for nonzero, generally inconsistent central values with error boxes: the subtraction deliberately discards absolute source information and the converse witness is centered at zero. Raw constraints may add information, but they are not analyzed by this theorem.

The rank-one scaling is unbounded in the algebraic response model. It does not show arbitrarily large physically admissible charges: sufficiently large `G` can leave the assumed leading weak-field regime, whose quantitative domain is not specified. Likewise, taking the witness scale small keeps it perturbative but does not itself contradict an arbitrary proposed finite numerical ceiling; the no-ceiling result is the algebraic supremum absent an independent domain prior.

## Optional

- In V3, explicitly say that arbitrary canonical field dimension is part of the supremum. With a fixed number of fields the same span criterion still works for the displayed rank-one witnesses, but the model domain should be clear.
- V5's displayed `2V` saturation is for the signed complete identity grid and a chosen one-field velocity aligned with the gradient. It is not a statement that a physical source/test grid or correlated experimental errors attain that value.
- The exact pin checks agree with the notes' normalization: R448 supplies the conditional kinetic ceiling; R454/R492 supply the common-field model; R517 is the single-driver predecessor. The checkers validate identities, not the experimental availability of independent material contrasts.
