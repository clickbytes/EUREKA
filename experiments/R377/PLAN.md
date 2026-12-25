# R377 · Can repeat runs separate clock response from drifting gain?

2026-12-25 UTC · ORR coordinator · E-332 reserved. Parent R370, R374, base 01bd56b. [Journal](../ORR/JOURNAL.md). Inherited source pins EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. Development examples are known.

1. F01 · repeated two-slope measurement
2. F02 · exact affine log drift elimination
3. F03 · matched times with unequal spacing
4. F04 · sharp bounded curvature and readout errors
5. F05 · arbitrary drift obstruction

Spend one recursive pass on the indicated class. Use exact transformations and a witness under a missing hypothesis. State domain, units, measurement and boundary. Keep labels separate from preparations. Forbid assuming the target symmetry, an unmeasured calibration or uniqueness of the inverse. Check admissibility, singular and zero cases. Close each implication with a proof, a witness or an explicit obstruction. Record errors, timing, dependencies and next unresolved constraint. Cross-review by another worker. .venv/bin/python -B check.py in this directory plus shared B02 and tools/check.py --analytical --pins. No simulation. Results conditional, no novelty inference. Full logs and environment in the ORR record.
