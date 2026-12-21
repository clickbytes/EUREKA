# B05 clock trace · execution log

Frozen plan commit: `18ff9c61a915606234d8bc4635c5937a2c7a676f`. Plan blob hash: `8dd9cf7d224f4db60090ee7b25ddd6d5a160d971`.

Work window: `2026-12-21T14:00:39Z`–`2026-12-21T14:11:36Z` (UTC). No commit was made.

## Source pins and model scope

Verified checkouts match `docs/pins.json`:

- SEED `04680c8c23ed664c83dd51f4ec4219f6e90e0322`, `docs/dispersion-control.md`.
- time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, `proofs/D1-068.md`.
- SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/moving-calorimeter.md`.

The five `CLK01`–`CLK05` records follow the SEED positive root with the extra affine share line `a+b=1`, and compare its energy differential to STO's fixed-momentum identity. TM D1-068's native rate `D` is a walk coupling rate; its identification with the homogeneous Hamiltonian response `g` is marked as an added cross-model premise. The response diagnostic is therefore conditional and only identifies `b` away from rest when `g` is supplied or inferred from the calibrated root branch.

P022/F03 and P071/F03 are checked separately in the script. They impose `beta^2+R^2=1` and lead to a scaled-root dispersion; the main trace instead writes the SEED root relation as `beta^2+((R-b)/(1-b))^2=1`. P022's `b=1` strict-convexity obstruction does not apply to the root-plus-share model, where `b=1` simply gives `R=1`.

## Checks

Command run from the repository root:

```sh
.venv/bin/python experiments/B05/clock_check.py
```

Final result, at `2026-12-21T14:11:36Z`:

```text
PASS check_trace_contract
PASS check_homogeneous_differentials
PASS check_conditional_inverse_and_source_match
PASS check_distinct_p022_p071_norm
PASS check_branch_diagnostics_and_loss
PASS B05 clock trace: source conditions retained, exact identities, distinct P022/P071 model, branches, negative control, and conditioning
```

No numerical trials, simulations, upstream scripts, or source writes were made. The checks use exact SymPy identities, an exact Taylor coefficient, and a JSON serialization check.

## Preserved failures and corrections

The first symbolic run failed with SymPy's `ValueError: Can't calculate derivative wrt c*p/U.` The code had tried to differentiate the root function directly with respect to the composite expression `z=pc/U`. It now differentiates with respect to an independent symbol `z` and substitutes `pc/U` afterward. The same chain-rule pattern is used in the independent check.

During control development, a sequential-operation assertion was corrected to the frozen catalog IDs `OP05`, `OP02`, `OP09`, `OP09`, `OP07`. Two stale assertions were also corrected after the P022/P071 model was moved to a separate control. A structural equality check between `cosh(z)^(-2)` and `sech(z)^2` was changed to an exact zero simplification.

The first inverse-gap expansion assertion retained only the leading singular term and omitted the constant. In the normalized momentum variable `z`,

```text
1 / (1 - 1/sqrt(1+z^2)) = 2/z^2 + 3/2 + O(z^2).
```

The check now verifies the exact leading limit `lim z^2/(1-1/sqrt(1+z^2)) = 2`; the derivation records the conditioning order without discarding the `3/2` term.

## Limits

The exact identities establish compatibility of the stated mathematical models, not that every physical process follows them. The TM-to-Hamiltonian response identification and the share line are added premises. The rest point loses share identifiability exactly; away from rest, inversion is ill-conditioned as `beta` approaches zero. The log-cosh function is only a negative control. No scientific acceptance or empirical inference is claimed.

Changed files: `tools/analytical_clock.py`, `derivations/cross-project/clock.md`, `experiments/B05/clock_check.py`, and this log. Reproduction command is above.
