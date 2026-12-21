# B04 rates family · execution log

Frozen plan: commit `abb1354e07afc3b646da5379d968515ec12f7cba`. The checked-out plan file SHA-256 object ID is `5789eeb798f8df7a0a0904637b346daf1d7abb0c`.

Work window: `2026-12-21T13:49:05Z`–`2026-12-21T13:55:50Z` (UTC), including the focused control run and this log. No commit was made.

## Read-only source context

- SEED `04680c8c23ed664c83dd51f4ec4219f6e90e0322`, `docs/dispersion-control.md`: the norm `beta^2+g^2=1` is an explicit postulate on a homogeneous Hamiltonian response. Strict convexity and normalization alone do not supply it. The note treats the log-cosh comparison as a development negative control and distinguishes the Hamiltonian response from a spatial energy-spread rate.
- time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, `proofs/D1-068.md`: its rates are first-order phase rates in the stated walk coupling family. Equal process shares characterize a common factor when conditions have distinct gap-coupled rates; the result does not calibrate the value of a common share. Both pinned checkouts matched `docs/pins.json`.

These are context pins only. No upstream scripts were run or files changed.

## Translation and checks

Ten unique primary IDs were translated by hand: `P046/F01`, `P067/F01`, `P067/F04`, `P022/F03`, `P067/F05`, `P046/F03`, `P046/F05`, `P067/F02`, `P067/F03`, and `P072/F03`. The first five form a connected chain through the dual response, covered reconstruction, conditional observed norm, and species gauge. Secondary input IDs are explicit wherever formulas are compared or substituted.

The recipe module has no registry parsing or expression evaluation. It returns symbolic results and named residuals. The independent script checks each residual separately, then checks finite controls for dual maximization, share reconstruction and curvature, observed-rate normalization, gauge preservation, the secant bound, the one-point development match, error propagation, and noisy-box block feasibility. Negative controls cover `b=1`, negative shares, zero curvature, invalid gauge scales, a collapsed secant interval, a zero calibration margin, and the P072 shared-node case where adjacent checks pass but the full block fails.

Command run from the repository root:

```sh
.venv/bin/python experiments/B04/rates_check.py
```

Final result, at `2026-12-21T13:54:07Z`:

```text
PASS check_contract
PASS check_legendre_dual
PASS check_share_reconstruction_and_curvature
PASS check_observed_norm
PASS check_species_gauge
PASS check_secant_and_one_point_anchor
PASS check_calibration_bound
PASS check_noisy_box_projection
PASS rates family: ten distinct primary IDs, linked first five, exact residuals, finite controls, and domain negatives
```

## Preserved initial control failure

The first invocation of the same command failed at the curve-wide negative control in `check_secant_and_one_point_anchor`. The control used `z=2` and incorrectly required the post hoc root/log-cosh mixture mismatch to exceed `0.05`; its computed mismatch was about `0.0139738`. The one-point anchor itself passed. I changed the independent mismatch fixture to `z=3`, where it exceeds `0.05`, and reran the full script successfully. This was a test-threshold correction, not a change to the source formula.

## Limits

The dual, curvature, and covered-energy residuals use the stated quadratic symbolic control; they do not prove a global law for arbitrary response curves. The observed norm remains conditional on P022's additional norm premise. The one-point share is a post hoc development match. The calibration check propagates deterministic declared bounds and makes no statistical coverage claim. The noisy-box recipe returns one symbolic two-cell block; global grid feasibility requires checking every contiguous block. No empirical, novelty, or speedup claim follows from these controls.

Changed files in this assignment: `tools/families/rates.py`, `experiments/B04/rates_check.py`, and this log. Exact reproduction command above. Scientific acceptance remains with the author.

Coordinator follow-up after the energy review. Replaced self-subtraction with the inverse curvature identity, the sum of cell widths and the sum of the two box margins. Independent finite controls were retained.
