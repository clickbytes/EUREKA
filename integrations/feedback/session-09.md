# Session 09 · Local feedback only

The [six-input graph](session-09.seed-g.json) derives P094/F02 from a specific affine exposure of the root derivative. [Pin inventory](../../experiments/R146/audit/baseline.txt) provides full SHAs. Validation checks the pinned SEED-G schema and the dependency graph locally. No upstream scripts, synchronization or submissions.

| Source | Use and limits |
|---|---|
| SEED 04680c8 docs/dispersion-control.md | R146 uses the inner root derivative M/F, while R150 differentiates the full offset energy. Common coupling remains an extra premise. |
| time-matters 4ba4355 proofs/D1-068.md | R146 absorbs a normalized affine share into positive gain only for b<1. R150 compares the first-order rate with a coherent finite difference. |
| SPECIAL-THEORY-OF-OBJECTIVITY 27f8d86 docs/moving-calorimeter.md | R147 needs ordinary complementary endpoints. R149 preserves the transient stress moment. R150 tests the fixed-p partial derivative against an explicitly coupled probe. |
| MATTER bd4b4f2 iterations/I-0032.md | R148 keeps common units and a boundary label for each reservoir. A component tag or unit convention supplies no exchange potential. |
| SEED-G 82e2617 schemas/graph.schema.json | The exported route requires independent raw dial and work measurements. The graph does not validate field or detector physics. |
