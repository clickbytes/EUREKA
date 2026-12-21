# B04 · Can a reviewed formula family be reused safely?

Coordinator, 21 December 2026. Starting tree 524b1b8, docs/pins.json. Engineering protocol only. All registry values, B01–B03 results and proposed controls are known. Work on one research branch. No source laboratory writes, no parsing registry expressions or user strings as algebra. Preserve B01 and B02 contracts. No empirical, novelty or research speedup claim.

~~~mermaid
flowchart TD
 A[1 Freeze IDs and parent dependencies] --> B[2 Translate three families by hand]
 B --> C[3 Execute one or five linked operations]
 C --> D[4 Challenge signs, units, domains and drift]
 D --> E[5 Compare serial and grouped work through review]
~~~

1. Use existing P070, P044, P018 and P061 energy records, P046/P067/P072 and P022 response records, and P053/P057/P066/P073 phase records. Seek ten distinct source IDs per family. Handwrite the algebra and verification separately from the registry. A recipe covers the stated part of each record only. Expose operation, named input IDs including second operands, domain, quantity held fixed, boundary, units and limitations, result and a reproducible residual. Unsupported targets must fail visibly. Freeze input digests including premise closure and verify on use. A caller may select only registered recipes and supported operation types. No arbitrary expression evaluation.
2. Require five connected controls per family at minimum. Check signs, limiting cases, held variables and annotations. Distinguish exact identities, conditional transformations and counterexamples. A zero residual does not prove a universal physical statement. Require independent cross-review of the three packages, record corrections and preserve negative controls. Check source mutation, unrecognized operations, duplicate or missing IDs, wrong substitution partners, disconnected or invalid batches, branch misuse and deterministic replay. Use standard library and configured SymPy. Exact identities or absolute error <=1e-10 on stated finite controls. Require matching ordered answers, excluding timing metadata, on repeated selection.
3. Reproduce the same five known transformations per family via separate CLI invocations and one grouped invocation over three alternating trials. Record medians, range, failures, environment, commands, elapsed time and limitations. Track worker delivery and review independently. No claim that these workloads measure discovery. For a paired task comparison freeze an additional protocol before new assignments. Budget 30 min to first working set, 45 min including integration. Stop with verified coverage count and explicit remaining gaps. Full --pins baseline and handoff, focused B01/B02/B04 checks. No change to scientific evidence under B04.
