# Session 15 · Reproduction record

Run `bash experiments/R160/audit/replay.sh` from the repository root with the documented environment and assertions enabled. It calls the existing analytical replay, including the pin check, B02, B06, current board comparison and R141/R146/R151 graph checks, then tests the R162 graph and the entire session diff. New study checks are registered in tools/check.py. Each study has its own PLAN.md and RUN-001.md.

| Record | Revision | Scope |
|---|---|---|
| [baseline](baseline.txt) | 2c476d3 | Pre-work R151 replay, 31.279 s |
| [arms](arms.txt) | ab1f479 contents | R160 direct controls |
| [clean](clean.txt) | 81bed8f | Complete science and board, 50.631 s |
| [reviewed](reviewed.txt) | da0a9d1 | Includes findings and handoff, 45.793 s |

For clean reproduction use a separate clone on a filesystem with room for the source checkouts. This run used local clones of the same Git objects. Initialize only the required pinned dependencies, without recursion.

~~~sh
git submodule update --init -- related/SEED related/time-matters related/SPECIAL-THEORY-OF-OBJECTIVITY related/SEED-G related/MATTER related/SIRA related/mass-confusion related/objectivity
bash experiments/R160/audit/replay.sh
~~~

Both clean runs used a symlink to the complete configured .venv (locally ignored in the second clone status check). A trial linking only its bin directory failed before the tests with missing SymPy distribution metadata. Restoring the complete environment fixed it. The earlier cross-device hardlink and temporary volume limitations are described in HANDOFF.md. No submodule revision changed.

Additional manual checks matched each plan commit to its run log and inspected all 13 rendered pages. PDF text extraction confirmed 5 and 8 pages respectively with references on the penultimate page and comparison on the final page. Local file checks of the session markdown found only mathematical expressions matching a simple link pattern. No validation of external scientific acceptance is implied.
