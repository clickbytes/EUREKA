# B04 phase-family run

## Freeze and scope

- Frozen execution plan: commit `abb1354e07afc3b646da5379d968515ec12f7cba`.
- `experiments/B04/PLAN.md` SHA-256: `ec036c3d84e3cf3bd4964303f9239b79db4329a0215a8aefe41cdffbda1c97c4`.
- `experiments/B04/INTERFACE.md` SHA-256: `c93d63acf99d7481812252b28a93f1c651ece045db5e5ef336456d56eb0eb7af`.
- Start: 2026-12-21 13:49:14 UTC. End: 2026-12-21 13:55:20 UTC.
- Scope: hand-translated the ten requested primary IDs into `tools/families/paths.py`; controls are in `paths_check.py`. First five are linked in order by named input IDs. This is a bounded engineering translation, not a physical or research-speedup claim.

## Pinned context read

- `related/SPECIAL-THEORY-OF-OBJECTIVITY` at `27f8d868ed16cc121bd908dd641cb5859611d6a4`; read `docs/moving-calorimeter.md`. Its whole-system trace identity needs the stated finite-moment and boundary assumptions; it explicitly does not identify an open receiver or individual transition phase with that integral.
- `related/time-matters` at `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`; read `directions/d1-duration/rate-and-inertia/README.md`. D1-065 states a rate identity for the declared carrier model and separates it from the stronger assumption that every internal process has inertia.
- These repository notes are context only. They were not promoted into the B04 recipe results.

## Commands and results

- `git rev-parse HEAD && git rev-parse abb1354^{commit} && sha256sum experiments/B04/PLAN.md experiments/B04/INTERFACE.md && git status --short`: confirmed the HEAD and frozen-plan commit both resolve to `abb1354e07afc3b646da5379d968515ec12f7cba`; recorded hashes above; no pre-existing local changes were reported at start.
- `PYTHONPATH=tools .venv/bin/python - <<'PY' ...` imported all ten callbacks and simplified every returned residual. PASS; results were `(80, 60)`, `(80/9, 15/2)`, `(80/9, 15/2)`, the common-velocity phase identity, `(-80/9, -15/2)`, the complex fringe/readout pair, the Gaussian spatial-overlap pair, the symbolic fixed-schedule expressions, the exact disk witness `(3/10, 2/5, -1/10)`, and gain-menu values `(pi, V/sqrt(2), 2*pi, 0)`.
- Final command: `.venv/bin/python experiments/B04/paths_check.py`.
- Final full output:

  ```text
  PASS paths recipe contract, ten source IDs, connected first-five chain, and all recipe residuals
  PASS independent controls: recoil rates, phase sign, overlap factors, collision witness, disk branches, and gain alias
  ```

## Error and correction

The first checker run failed at its chain assertion because the checker accidentally required all ten recipes to form one chain. The frozen plan requires the first five to be linked. The assertion was narrowed to recipes 2–5; the final command above then passed. This was a checker-scope error, not a formula or control failure.

## Limitations

- All recipes are hand translations of the listed records. Controls cover the finite identities and explicit branches in this package; they do not prove general physical or analytical claims.
- P053 rates remain conditional on the mass-phase functional and the stated open-target boundary. P057/F04 remains conditional on common-velocity coherent branches and a common worldline.
- P066 spatial closure is only the target spatial overlap factor. Radiation overlap remains independent; equal endpoint momentum or spatial closure does not establish visibility.
- P073/F03 is checked with exact finite ambiguity, tangency, separated, and zero-visibility branch controls. Its general circle-arc criterion remains the source's analytical premise.
- The coordinator owns generic caller validation, premise-closure digest freezing, full batch integration, and comparative timing.

Coordinator follow-up after the rates worker's independent review, 13:56:29 UTC. The original P066/F03 and P073/F01 residuals restated the implementation. Replaced them with complementary-port, quadrature and factored mass-shell identities. Added a width derivative and direct bright, intermediate, dark, zero-overlap and shell controls. The same paths_check.py command passed both groups. These are development controls.
