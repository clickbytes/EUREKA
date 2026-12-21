# Original formula board

This is the B02 baseline. See the [current ranked questions](NEXT-FIVE.md) for the post-R110 selection.

Ten existing registry targets, prioritized around the requested scan, proper-time, mass-phase, Legendre-inversion, and recoil threads. IDs and statuses below are copied from each paper's current registry; questions are proposed transformations, not results.

| Rank | Formula | Registry status / model | Transformation question |
|---:|---|---|---|
| 1 | [P050/F02](../papers/P050/registry.json) | DERIVED / Scan inverse | Given the scan kernel derivatives, what is identifiable from a continuous calibrated scan, and how do endpoint atoms enter the inversion? |
| 2 | [P017/F03](../papers/P017/registry.json) | DERIVED / Two moments | How do the sharp proper-time bounds behave as the measured second moment approaches either feasible boundary? |
| 3 | [P053/F05](../papers/P053/registry.json) | CONDITIONAL / Boundary distinction | Which support and boundary terms are needed to distinguish the closed-coasting mass-phase identity from an emission-impulse claim? |
| 4 | [P046/F01](../papers/P046/registry.json) | DERIVED / Legendre dual | Under the strict dual slope map, which regularity and domain conditions make the inversion recover the energy function uniquely? |
| 5 | [P052/F02](../papers/P052/registry.json) | DERIVED / Isolated absorption | How does the recoil mass interval change when the axial second moment is only partially known? |
| 6 | [P047/F01](../papers/P047/registry.json) | DERIVED / Cold pressure-energy reconstruction | Which pressure data and normalization choices determine the integration constant in the cold equation of state? |
| 7 | [P040/F03](../papers/P040/registry.json) | DERIVED / Pressure cap | Under the stated DEC caps, when is the pressure bound attained and how does that limit the charge difference? |
| 8 | [P050/F05](../papers/P050/registry.json) | COUNTEREXAMPLE / Finite probe null | What extra angular regularity or probe placement prevents distinct direction measures from colliding on a finite scan? |
| 9 | [P017/F05](../papers/P017/registry.json) | DERIVED / Ramp | Which endpoint or feasibility conditions determine the clipped ramp parameter in the minimum proper-time profile? |
| 10 | [P053/F04](../papers/P053/registry.json) | DERIVED / Sharp interval | Are the relaxed-profile interval endpoints attainable by admissible histories, or only sharp limits? |

## Five starting points

Begin with **P050/F02, P017/F03, P053/F05, P046/F01, and P052/F02**, in that order. This sequence starts with a scan inversion and then checks proper-time bounds, the mass-phase system boundary, dual inversion conditions, and recoil sensitivity.

```mermaid
flowchart TD
  A["P050/F02 · scan inverse"] --> B["P017/F03 · two-moment proper time"]
  B --> C["P053/F05 · mass phase / boundary"]
  C --> D["P046/F01 · Legendre dual"]
  D --> E["P052/F02 · recoil interval"]
  E --> Q{"What remains unresolved?"}
  Q -->|"thermodynamic closure"| G["P047/F01"]
  Q -->|"finite-range cap"| H["P040/F03"]
  Q -->|"scan null space"| I["P050/F05"]
  Q -->|"proper-time extremizer"| J["P017/F05"]
  Q -->|"sharp phase bounds"| K["P053/F04"]
```

## Next-selection rules

1. Select one question that can be resolved by a bounded derivation, counterexample, or explicit obstruction using the pinned record.
2. Read the selected registry entry's parent IDs and assumption labels before transforming it; preserve its domain and conditional status.
3. Check boundary cases, dimensions, signs, frames, system boundaries, and any inputs the premise forbids.
4. If the record is insufficient, state the missing premise or datum and stop the inference there. Append the evidence and retain failed attempts when a research turn is undertaken.

## Upstream context pins

The following are context pins listed in [`docs/pins.json`](pins.json) and described in [`docs/SOURCES.md`](SOURCES.md). They are not independent evidence for the registry equations above.

- **SIRA** — `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` (inverse problems and budgets).
- **MATTER** — `bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323` (measurement context and missing values).
- **SPECIAL-THEORY-OF-OBJECTIVITY** — `27f8d868ed16cc121bd908dd641cb5859611d6a4` (moving calorimeter and heating protocols).
- **time-matters** — `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1` (process-calibration model conditions).
- **SEED** — `04680c8c23ed664c83dd51f4ec4219f6e90e0322` (dispersion norm and logarithmic control).
