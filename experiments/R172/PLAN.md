# R172 · When does a fourth clock separate reciprocal states?

2026-12-23 · coordinator · Atlas 03 · A08/A10/A12. Frozen before execution. [R171/F05](../R171/RUN-001.md) at EUREKA 479458f, [STO proportional clock premise](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py) 27f8d868ed16cc121bd908dd641cb5859611d6a4. The ranked P071/F03 beat problem concerns a different map. No transfer of sensitivities or evidence. Visible design examples only.

At each matched event in one local frame, r=x, s=y+1/y are exact dimensionless readings from the R171 example with positive x,y. All gap laws fixed. The two alternatives at s>2 are Y>1 and 1/Y. A fourth positive transition ratio to C is H(x,y), measured as z=gH exp(e) with positive gain g and |e|≤η, η≥0 known. All quantities here are dimensionless, underlying gaps in J, frequencies in Hz. Additional law and bounds are hypotheses. No calibrated absolute frequency, gain prior outside each arm, distribution, physical identification of y, model fitting or simulation.

1. F01 derive necessary and sufficient pointwise separation under known gain and no error. Test a symmetric H and H=y^k, real k including zero and negative. Include s=2 and invalid s.
2. F02 for 0<g_min≤g≤g_max<∞ and bounded error derive exact attainable sets, overlap condition and equality witness. Distinguish uniform classification from a particular observed z.
3. F03 remove the gain bound for one event. Add a matched reference event with known H₀ and common gain. Derive a sharp criterion with bounded log errors and a separate shared-error control.
4. F04 remove the known reference. For two events with H=y^k and one common unbounded positive gain, enumerate all branch pairs, collisions and sharp worst-case separation including equal s and the merged roots. Check that projecting out gain does not lose a consistency constraint.
5. F05 challenge F04 with bounded gain drift between events and derive an explicit failure witness. Compare the STO arm H independent of y. Record which extra information a new comparison would require.

Use one batch. F01 feeds independent F02 and F03, then F04 and F05. Independently review all five. Controls Y=2,3, k=1, ratios at exact touching and either side. Use exact identities and inequalities, zero symbolic tolerance. Stop at proof or explicit obstruction per arm. Preserve failures and amendments in a separate run. No data, novelty or experimental claims. Run .venv/bin/python experiments/R172/check.py, .venv/bin/python experiments/B02/check.py and .venv/bin/python tools/check.py --analytical --pins.
