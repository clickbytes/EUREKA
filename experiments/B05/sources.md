# B05 pinned analytical sources

Plan commit: `18ff9c6`. Frozen plan SHA-256: `8cd08af594e12a708353ea976ed850753071c146d99f4109a78d25ae3d04601b`.

`tools/analytical_sources.py` reads only committed Git objects. `scan()` verifies each top-level committed gitlink against the committed `docs/pins.json`, requires an initialized submodule's `HEAD` to equal that pin, then reads the selected file with `git show <pin>:<path>`. It returns stable, JSON-safe records with source line and short context. It does not execute source text. `discover(lab, limit=20)` searches a reviewed fixed set of Markdown and TeX files through pinned `git grep`; every hit is marked `candidate_untrusted`. The line limit is 1–100, and each context is capped at 1,200 characters. Mapped pinned labs without initialized worktrees return `status=unavailable`.

## Reviewed anchors

All eight initialized repositories had matching committed gitlinks, pins, and checked-out `HEAD`s. `scan()` returned eight `available` records:

| ID | Pinned lab and commit | Exact anchor | Scope limit |
|---|---|---|---|
| `SEED.H` | SEED `04680c8c23ed664c83dd51f4ec4219f6e90e0322` | `f = √(1+z²)` in `docs/dispersion-control.md` | The norm is postulated; the note explicitly says this does not determine `c`. |
| `TM.R` | time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1` | `R_{ij}=b_i+a_iD_j` in `proofs/D1-068.md` | First-order positive-branch affine coupling under the stated walk assumptions. |
| `STO.E` | SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4` | `dE = v dp + dU/γ` in `docs/moving-calorimeter.md` | Receiver response; fixed momentum and fixed velocity are distinct, and open-system boundaries matter. |
| `SEED-G.CODATA` | SEED-G `82e26171e497316cfe1476108a5b18db5456cf46` | `sources/S-0006.md` CODATA index entry | A local source index only; no CODATA equation or value is imported as a new derived result. |
| `MATTER.C1` | MATTER `bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323` | `c = 1` in `iterations/I-0032.md` | A unit convention in an exact frame-composition case, not a physical determination of `c`. |
| `OBJECTIVITY.U` | objectivity `fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d` | `u=2GM/(Rc²)` in `docs/middle-ground.md` | Schwarzschild compactness inversion assumes the spherical model and surface radius; it does not derive gravity or `c`. |
| `MASS-CONFUSION.TICKS` | mass-confusion `81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f` | Compton ticks `M c² t0/ħ` in `claims/C-0002.md` | Local computed claim; source lineage and stated cosmological inputs remain attached. |
| `SIRA.DENSITY-MASS` | SIRA `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` | `dm/dr = 4πr²ε/c²` in `README.md` | Local TOV/density route summary; this adapter only points to the pinned text. |

The other four pinned labs (ASAP, AVED, DFID, research-boilerplate) are uninitialized in this checkout. `discover()` returns one explicit `unavailable` record for each instead of attempting network access or guessing a source path. Discovery was also exercised on all eight initialized labs; it returned bounded untrusted candidates for each.

## Verification

- `.venv/bin/python experiments/B05/sources_check.py` — PASS: eight exact reviewed anchors available, deterministic repeated scan, JSON round-trip, formula text checks, bounded discovery, and explicit unavailable response for AVED.
- Direct `discover(lab, 1)` across all 12 names in committed `docs/pins.json` — eight `candidate_untrusted`; four `unavailable` for the uninitialized worktrees.
- `git diff --check -- tools/analytical_sources.py integrations/mappings/sources.json experiments/B05/sources_check.py` — PASS.

Failures preserved: the first discovery regex used a non-portable noncapturing group, which `git grep` rejected. After replacing it with POSIX extended-regex alternatives, discovery still returned no lines because pinned `git grep` prefixes output with the tree hash; the parser was corrected to handle that format. The final focused check passes.

## Limits and next step

Source discovery is candidate generation, not formula extraction or claim validation. The adapter does not prove source status, check premises across repositories, or promote source statements to evidence. SEED-G and MATTER explicitly lack a mapped physical derivation of `c`; their captured anchors are a CODATA index and a `c=1` convention, respectively. Next: coordinator can add this adapter to the B05 analytical campaign and have a reviewer adjudicate candidate lines before mapping them to equations.
