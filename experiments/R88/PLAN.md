# R88 · Can a range be recovered despite mass mismatch and drift?

Five-target continuation of R87/T05. Candidate P041. Read actual R87 response and R86 coupling, pinned time-matters D3-008, STO E8/TC1–TC2, Objectivity S2/S3, SIRA inverse observations in pinned source; connect P016 recovery and P027 finite sensors. New measurement model conditional: exterior signed pressure-modulated clock ratio y(r)=[A exp(−mu r)+B]/r+b, where A is an unknown scalar transition product, B is an unknown residual mass/lapse coefficient, b a constant gain offset, r>a, mu>=0. Units y dimensionless, A/B length, b dimensionless, mu inverse length in SI; natural units for source model. Static signed contrast, independent calibrated radius, same preparation pair, fixed amplitude and gain. Pressure-induced A may be O(mu²) from R87. No empirical claim. Freeze before testing; one-hour session ongoing, 10-minute target budget. Exact arithmetic and 50-digit checks, abs/normalized tolerance 1e-8, report domain and failures.

~~~mermaid
flowchart TD
  A["R87/T05 residual mass ambiguity"] --> T1["T01 exact equispaced inverse with nuisance"]
  T1 --> T2["T02 bounded-error interval and small-range conditioning"]
  B["R87 force / clock derivative contrast"] --> T3["T03 paired force observations"]
  T1 --> T4["T04 nonuniform uniqueness and degeneracy"]
  T2 --> T5["T05 sampling design and pressure budget"]
  T3 --> T5
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Multiply by r to get L=A exp(−mu r)+B+b r. On equal-spaced radii derive first differences with b known, second differences when b unknown; isolate q=exp(−mu step), invert remaining coefficients. Prove allowed signs and minimal counts for unrestricted real A,B,b, mu>0; zero signal/q=1/offset-only degeneracy. Exact rational q=1/2, step=1 and signed amplitude examples. |
| T02 | With |delta y_j|<=epsilon and known radii, build interval on adjacent differences and ratio, domain rejection and conservative interval for mu. Derive error amplification as mu→0, A→0, and R87 A~mu². Compare known-offset vs unknown-offset order. Check extrema and sign-changing error intervals, numerical 50-digit residual near small mu. |
| T03 | Assume independent force readout with calibrated sensitivity mapping to −d y_physical/dr, allow constant force gain offset and residual mass B. Explain when derivative relation follows from matched sensitivities and when independent charges invalidate it. Form derivatives of L or normalized r² force. Eliminate B and test two/three radii under calibrated relative gain; rank obstruction with unknown gain. |
| T04 | For arbitrary ordered distinct radii, prove uniqueness or construct equal readings for two candidate mu with free A,B,b. Use Rolle/linear independence of exponential and affine functions, divided differences or explicit null matrices. Include mu=0, duplicate radii, perturbations near coalescence. State minimal measurement class. |
| T05 | Use T02 and R87's pressure budget to compare equal-spaced radius choices in a fixed allowed detector interval. Maximize a specified lower bound or minimize exact worst-case deterministic error estimate for selected mu, signed A and known radius calibration. Grid candidates on [2a,6a] with a=1; compare 3 detectors with known b vs 4 unknown b. Uniform error epsilon=1e-8. Include tradeoff with exterior attenuation and r multiplication, near-zero mu, null amplitude, and uncertainty in mu. No experimental optimum beyond the stated budget/model. Propose next graph based on result. |

Three Luna High agents with disjoint branches T01/T04, T02/T05, T03 and cross-review. Coordinator independently tests exact differences, noise and units. Read-only pins, no empirical data. Stop on proof/counterexample/obstruction; record commands, versions, input hashes, frozen plan SHA, all corrections. Publish after registry/checks and PDF review, preserving previous results.
