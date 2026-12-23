# Next 30 minutes · How accurate must the gain calibration be?

[Protocol](../experiments/R216/PLAN.md) · [Starting proof](../experiments/R214/RUN-001.md) · [Session 23](../FINDINGS/session-23.md)

With free gains, data admitting pair overlaps always admit one common part. Known gains allow either direction of separation. Find the first calibration uncertainty that removes each distinction. The proposed work keeps the counts exact and changes only the information about the gains.

```mermaid
flowchart TD
 A["00–03 · Check pins, freeze inputs and reproduce R214"] --> B["03–07 · F01 · Normalize by the union"]
 B --> C["07–14 · F02 · Strict feasibility in each arm"]
 B --> D["07–14 · F03 · Two exact threshold examples"]
 B --> E["07–14 · F05 · Shared reference versus relative bounds"]
 C --> F["14–19 · F04 · General threshold and limits"]
 D --> F
 E --> G["19–23 · Independent check on original pieces"]
 F --> G
 G --> H{"All admissions reconstruct and rejections certified?"}
 H -->|Yes| I["23–27 · Paper, ledger and atlas"]
 H -->|No| J["23–27 · Record obstruction and retain failed controls"]
 I --> K["27–30 · Replay pins, inspect output and hand off"]
 J --> K
```

The coordinator owns F01 and integrates F04. Three workers can handle the parallel branches, then cross-check a different branch. The final review compares the original piece equations with the reduced test. Begin long regression checks as soon as the candidate stabilizes. Leave publication pending if verification is incomplete.

**Reader test.** Given a calibration certificate and four count vectors, report which patterns remain possible, whether an endpoint is attained and one reconstruction or rejection certificate per pattern. Keep the two uncertainty models separate. No R216 result is claimed here.
