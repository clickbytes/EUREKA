# Choosing and comparing formulas

[Current five questions](NEXT-FIVE.md) · [Batch workflow](BATCHES.md) · [B02 verification](../experiments/B02/RUN-001.md)

Start in the repository root with the README environment active. Use one registry ID per input. The first command shows the record, its source assumptions and their paths. The graph command emits Mermaid. The index emits JSON for every equation matching both filters.

~~~sh
python tools/research.py show P050/F02
python tools/research.py graph P022/F03
python tools/research.py index --premise P001/A01
python tools/research.py index --code CNT
python tools/research.py upstream
~~~

Every record carries its revision, source status, domain, check and ancestry. The ten [curated entries](research-priorities.json) add units, lost and recoverable information, failure conditions, relevant labs and questions. Empty context means those fields await review. The board's labs indicate research context. The upstream command checks specific literal anchors in pinned Git objects and reports missing checkouts. A text match establishes provenance only.

## Read the comparison in two steps

~~~sh
python tools/research.py compare P001/F02 P001/D01
python tools/research.py compare P001/F02 P001/D01 --normalize
python tools/research.py compare P001/D01 P022/F03
python tools/research.py compare P001/D01 P022/F03 --zero-share
python tools/research.py scan
~~~

1. Compare declared ancestors by fully qualified ID. A path can mark a comparison, a replaced premise or an actual derivation. Read the referenced paper before inferring necessity or compatibility. Identical premise text in separate papers retains distinct provenance.
2. Check the algebra under the displayed mapping. The first pair compares energy with a dimensionless factor. Normalization uses $U>0$, $c>0$ and $z=pc/U$. After division by $U$, the two expressions agree. P001/A03 assumes an invariant. P001/A06 uses the norm and a common dispersion function. The equivalence concerns the resulting functions.

The second pair tests a substitution. P022/F03 replaces the response $g$ in the norm by $b+(1-b)g$ with $0\le b<1$. Use the same rest scale and compare at fixed state. The original root reappears at zero share. The graph includes P001/D01 as a comparison parent. Applying both norms simultaneously would change the question.

The scan enumerates all six pairs of four guarded translations. It normalizes energies explicitly. A zero symbolic residual gives EQV on the declared domain. A witness requires a nonzero Taylor coefficient and an independently reportable numerical discrepancy on a finite grid. Other cases return unknown. Raw dimension mismatches return incompatible. An unsupported ID can still be compared for premises. Add translated expressions by hand in tools/normal_forms.py, match the registry expression and domain, and add independent controls. Never evaluate registry strings. The dimension checker handles products, rational powers, sums and the declared scalar functions in the mass, length and time basis.

## Select the next five

~~~sh
python tools/research.py rank
python tools/research.py board > docs/NEXT-FIVE.md
python experiments/B02/check.py
~~~

The coordinator assigns values in [0,1] to information gain, testability, cross-project relevance, novelty potential, reproducibility and feasibility. The scheduling score is

$$S=0.25I+0.20T+0.20C+0.15N+0.10R+0.10F.$$

Novelty is unassessed and contributes zero throughout this pilot. Scores are editorial judgments. Ties use ascending formula ID. Update the rationale and values after adjudicating a result, regenerate the board and commit the reviewed metadata. Keep the original [candidate pool](FORMULA-BOARD.md) as historical context. Choose operations explicitly when freezing the new experiment. Ranking order does not assign mathematical operations. Batch creation freezes the selected context. A worker receives the premise IDs, graph inputs and advisory question with the governing protocol. Older batches retain their original scope.

## Outcome vocabulary

| Code | Meaning | Required support |
|---|---|---|
| EQV | Equivalence | Explicit mapping and common domain |
| DER | Derivation | Premises and checked steps |
| INV | Reconstruction | Inverse and uniqueness conditions |
| OBS | Identifiability obstruction | Same record and distinct admissible targets |
| BND | Sharp bound | Proof and extremizer or limiting sequence |
| CNT | Counterexample | Explicit witness and premise checks |
| ASM | Assumption | Precise premise and affected inference |
| ERR | Calculation error | Failed step and correction |
| CON | Incompatible premises | Explicit joint contradiction |
| PRD | Conditional prediction | Model, coupling and observable |
| EXP | Experimental support | Measurement, calibration, uncertainty and provenance |
| NOV | Novelty candidate | Dated literature review and scope |

The index maps DERIVED, EQUIVALENT and COUNTEREXAMPLE directly. Curated codes can add other outcomes. Unclassified entries retain the registry status. A failed algebra comparison alone supplies neither a physical contradiction nor a new observational claim. Preserve review history in the experiment export and update FINDINGS only after adjudication.
