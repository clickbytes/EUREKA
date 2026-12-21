# B04 energy family

Plan SHA-256: `ec036c3d84e3cf3bd4964303f9239b79db4329a0215a8aefe41cdffbda1c97c4` (`experiments/B04/PLAN.md`).

Family start: 2026-12-21 13:49:25 UTC. Family completion: see the final timestamp below.

## Coverage and premises

Ten hand-written recipes have distinct primary IDs, in the frozen order:
P070/F01–F05, P018/F03, P044/F01–F02, and P061/F02–F03. The first five form a linked chain through explicit source IDs. The P070 chain uses `q=pc` in joules and keeps fixed momentum (`q`) separate from fixed coordinate speed (`beta`). The P044 records are conditional affine-share and coherent phase models. P061 uses SI mass, momentum, and `c` with the positive relativistic Hamiltonian. Each recipe states units, domain, fixed quantity, boundary, claim, and limitations; all ten provide symbolic residuals.

The positive branch uses `M>0`, `Q>0`, `0<beta<1`, and `gamma=(1-beta^2)^(-1/2)`. The momentum inverse is exact-input only. Error discrimination is not implemented here. P070/F04 receiver formulas remain conditional on the transfer ledger; radiation-only feasibility needs `Delta H >= c|Delta p|`. P018/F03 is used as the `lambda=1` specialization. P044/F02 is a stipulated path phase response, not a generic process clock. P061/F03's finite-gap midpoint inequality depends on Taylor's remainder theorem; its curvature maximum is checked on the lower positive-mass endpoint. No empirical, novelty, or physical validation claim is made.

Read-only context pins from `docs/pins.json`: SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4` (moving calorimeter note) and time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1` (D1-068). The former distinguishes receiver protocols and whole-system boundaries; the latter supplies affine positive-branch context, not a proof of dynamics.

## Commands and results

- `.venv/bin/python experiments/B04/energy_check.py` — PASS: ten recipes; all symbolic residuals simplify to zero; independent finite controls pass for source coverage, transfer signs and limits, fixed-p/fixed-v separation, affine phase response, and the fixed-p curvature bound. The `beta=0` control substitutes into the fixed-v recipe and checks both `Delta H=Q` and `Delta p=0`. Forbidden unregistered recipe, operation mismatch, and user-expression calls are rejected by the independent control harness.
- `git diff --check -- tools/families/energy.py experiments/B04/energy_check.py` — PASS.

Errors and corrections: the first P070/F01 residual only compared a local expression with itself. Replaced it with a common-rest-increment secant cross-check against the pure-mass P044/F01 response. A first fixed-v symbolic comparison left equivalent positive square-root branches in different forms; the final residual uses the positive-branch energy shell and the explicit ledger increment. After review, the beta=0 control was changed to substitute into the recipe. An initial unpacking selected the fixed-p component and raised `TypeError` on float conversion; corrected to select the second (fixed-v) component. The final commands above pass.

Family completion: 2026-12-21 13:57:04 UTC.

## Next action

Coordinator to integrate the family into the B04 manifest and runner, then perform cross-family review and the full frozen protocol checks.
