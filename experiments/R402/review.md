# R402 · Independent check of the labelled collision

E-357 · 2026-12-25 UTC. The R369 worker read [the note](NOTES.md) and reran `.venv/bin/python -B experiments/R402/check.py` at 03:00:02. Passed. A first independent stress trace test failed at 03:00:17 because I omitted the two transverse pressures when using the longitudinal matrix. Restoring the four-dimensional tensor gave zero trace and passed at 03:00:26. The collision itself only needs the longitudinal plane.

**Test of a second receiver.** In units of mc the change of A momentum in the exchange branch is (0,−3/2). With a common active boost of rapidity ln 2 this becomes (−9/8,−15/8), with opposite change for B. The boosted observer convention uses the inverse boost and the opposite energy sign. In either case total impulse is zero. Energy alone misses the swap in the original center frame and need not miss it elsewhere. Recording just the unordered momenta loses the swap in every frame.

**Field check.** In units of ℏc C H₀⁴ the tensor is 4n⊗n+g⁻¹ in the orthonormal lab axes. In four dimensions the mixed trace is −4+4=0. For the tilted ray the lab density is 4·25/16−1=21/4. The threshold is evaluated on the relative state, with X matched in the two preparations. It requires a marked reaction and independent access to those field states. For identical f, a permutation leaves the combined unlabelled line measure unchanged. The two constituent streams can still source the field during the run, as in [R405](../R405/NOTES.md).

**Verdict.** Conditional pass for the prescribed test vertex and transported field. Neither finite-mass source cancellation nor microscopic realization follows.
