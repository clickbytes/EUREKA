# How to get more verified transformations per session

[Measured results and raw timings](../experiments/B03/RUN-001.md) · [Executable example](../experiments/B03/chain.py) · [Existing queue](../docs/BATCHES.md) · [Next five scientific questions](../docs/NEXT-FIVE.md)

**Recommendation. Give each worker a family of related formulas, let it reuse one model and one set of assumptions, and review the resulting steps before preparing a paper.** Store the formula, operation, domain, assumptions, result, independent check and failure cases immediately. Publish a complete paper once the connected argument warrants one. The existing project already permits this separation.

The measured gains range from **2.49× to 3.77× for particular computations**. The longest of those four median savings is under two seconds per small batch. The last session did not capture authoring time, tokens, failed candidates or independent review latency consistently enough to infer a research speedup. Tenfold verified research throughput remains an open benchmark.

## What was measured

| Workload | Separate | Grouped | Practical implication |
|---|---:|---:|---|
| Five operations on the P001 root | 1.352 s | 0.471 s | Share a symbolic process when starting from separate invocations. B01 already does this in serial mode. |
| Six comparisons of normalized formulas | 2.103 s | 0.558 s | The existing scan command avoids repeating initialization. |
| Five connected calorimeter and phase controls | 1.540 s | 0.466 s | Reuse the same energy model and input checks across operations. |
| Eleven recent check scripts | 2.794 s | 1.120 s | Three workers helped, with appreciable run-to-run variation. |

These are medians of three trials per arm with matching outputs, excluding human and agent authoring. The older B01 cache replay measures reuse of identical answers. It is not a discovery metric.

### Coverage is the first constraint

At 1f878a0 there are 304 formula rows in 60 working papers and 235 declared cross-paper formula edges. [The comparison tool](../tools/normal_forms.py) has four guarded translations, 1.32% of rows. The [built-in batch runner](../tools/batch.py) executes five operations on one root, 0.33% of rows. The general dispatcher can send other formulas to an external worker. Individual studies also have executable checks. Neither mechanism gives the generic comparison tool an algebraic representation of those formulas.

None of the five ranked starting formulas is translated directly. Their five separate dependency graphs contain 118 formula occurrences, with only 87 distinct formula IDs. Counting assumptions as well gives 230 occurrences and 170 distinct nodes. Building a common reference index once could avoid 31 repeated formula records. These counts do not measure actual token savings. Each worker should still receive only its relevant branch and any explicit cross-model mapping. Keep assumptions with their source IDs even when their wording matches.

The registry has 46,056 unordered pairs of rows. Most pairs do not ask the same question. Filter first by dimensions, target, fixed variables, frame, boundary and domain. Compare alternatives across different assumptions only when the change is explicitly recorded. An expression match cannot resolve a difference in measurement protocol.

### The validation bottleneck

A full pin check took 167.366 s. The interval for [R90](../experiments/R90/check.py) was 88.836 s, about 53% of the total. It includes a high-precision rotating-system ODE check. The individual R90 substeps were not timed, so profiling them comes before any rewrite. With R90 unchanged and indivisible, even perfect overlap of all other checks would cap this full-suite speedup near 1.88× on this run. Preserve both the independent ODE and its precision controls.

For local changes, run the edited study and affected downstream scripts during development. Use the existing impact command and inspect any dependencies missing from the declared graph. Run the full pinned suite at baseline and release. A focused pass over R111–121 took 2.493 s inside the measured full run. Those eleven scripts alone cannot certify the entire repository. Use a single checked immutable revision for a release and rerun when scientific inputs change. Separate working directories prevent a partially written registry from blocking unrelated tasks.

### Publication and coordination

The last session produced 11 packages and 55 rows in a 45-minute budget. They include 29 derived rows, 15 conditional rows, six counterexamples, four bounds and one equivalence. They do not establish 55 independent discoveries. The 33 PDF, SVG and PNG files account for 5.92 MB out of 6.75 MB of final file sizes touched by that session. This is a storage measurement. The last new paper commit preceded the last replication note by 510 seconds. That interval also included documentation, verification and publishing. It cannot be assigned entirely to rendering or reclaimed wholesale.

A tenfold increase over 55 rows would mean 550 rows in 45 minutes, one row every 4.9 seconds. That is a poor incentive. A better metric is **distinct reviewed transformations per wall hour**. A valid obstruction counts. Reformatting, rerunning, renaming a variable or reversing a known identity without new domain information does not count twice. Track generated candidates, reviewed candidates, rejections, unresolved disputes, first-pass acceptance, reopened decisions, costs and elapsed time separately.

## Worked case · one source, five useful operations

The [five-step control](../experiments/B03/CHAIN.md) uses existing [P070](../papers/P070/final-equations.tex), [P044](../papers/P044/final-equations.tex) and [P018](../papers/P018/final-equations.tex). The open receiver is in one inertial lab. Use $q=pc$, $M=m_i c^2$, $U=H(0)$ and rest gain $Q>0$, all in joules. P018's mass symbol requires the conversion by $c^2$. Write $F(M,q)=\sqrt{M^2+q^2}$, $H=U-M+F$ and $M'=M+\lambda Q>0$.

| Operation | Checked result | Essential qualification |
|---|---|---|
| 1. Differentiate | $\beta=\partial_q H=q/F$ | Hold the internal state fixed. |
| 2. Invert | $q=M\gamma\beta$ | Positive energy, monotone signed velocity, $\gamma=(1-\beta^2)^{-1/2}$. |
| 3. Form a finite gap | $\Delta H_p=(1-\lambda)Q+\lambda Q(M'+M)/(F(M',q)+F(M,q))$ | Same momentum at both endpoints. |
| 4. Change protocol | $\Delta H_v=Q[1+\lambda(\gamma-1)]$, $c\Delta p=\gamma\beta\lambda Q$ | Same velocity requires momentum exchange. |
| 5. Compare model arms | $\Delta(H-pv)/Q=1+\lambda(1/\gamma-1)$ | $\lambda=1$ gives the SR phase expression and $\lambda=1-b$ gives the affine expression. |

At $\beta=3/5$, $\lambda=4/5$, $Q=4$ J, the common-speed energy gap is 4.8 J, the momentum change times c is 2.4 J and the phase energy gap is 3.36 J. The control checks the inverse at positive speed and rejects rest and the light-speed endpoint. A dynamical phase law or a real clock requires additional physical assumptions.

The first run failed after substituting $\lambda=1-b$. Declaring $b\ge0$ alone missed $b<1$. The corrected control uses $b=t/(1+t)$ with $t\ge0$ to preserve positivity. The failed run is retained. The change illustrates the value of carrying domains through substitutions. A forced simplification of $\sqrt{x^2}$ to $x$ could silently change the result.

## How to run the next session

1. **Pick one observable and record its input contract.** Include exact source versions, dimensions, quantities held fixed, admissible state class, boundary, branch and singular limits. Hand-translate only the needed parent formulas into reviewed symbolic expressions. Keep the display registry inert.
2. **Freeze five linked operations.** A useful starting set is differentiation, inversion, integration with an anchor, a change of model or protocol, and a counterexample. Change the order when the dependencies demand it. Do not assign arbitrary operations by the priority rank of an unrelated formula.
3. **Run two derivation workers and one independent reviewer.** The coordinator owns the plan, input snapshot, queue, decisions and publishing. Give one worker an entire related chain, and the second an alternative derivation or a search for a witness. Let the reviewer test completed steps while later ones run. Do not count the author as the independent reviewer. Use the existing dispatch path only with a trusted configured runner.
4. **Save each step once.** Include parent IDs, operation, expression, domain change, units, fixed variables, result class, independent control, check command and unresolved limitation. Reject contradictory premises. Put a failed step on a separate branch of the graph and retain the original. The existing queue accepts result, verification and limits. It needs a reviewed extension for operation-specific fields, a second input per substitution and reliable semantic deduplication.
5. **Decide which questions merit publication.** Keep a batch log and graph every turn. Ask the coordinator to consolidate related accepted results into a complete paper package, preserving the project's final sheet and audit requirements. Defer expensive formatting until mathematical review settles the formulas.

### What to build first

| Priority | Change | Test for success |
|---|---|---|
| 1 | Extend guarded mappings by family, starting with P070/F04, P044/F01–02, P018/F03 and P070/F05. | One command repeats the five controls, preserves units and rejects drift and inadmissible branches. |
| 2 | Store operation-specific inputs and proof obligations, including the second parent of a substitution. | A fixed-speed result cannot be silently reused as a fixed-momentum result. |
| 3 | Deduplicate exact results within the same assumptions, with separate records for changed domains, approximation order and boundary terms. | Equivalent rewrites collapse. A new counterexample or a narrower domain survives. |
| 4 | Add stage timestamps and independent review outcomes to exports. | Derivation, review, correction, formatting and full validation can be compared separately. |
| 5 | Schedule independent checks concurrently and profile R90 separately. | Identical validation coverage and output with lower end-to-end wall time. |

### Next five linked research steps

The top board question is whether replacing a Lorentz-factor budget by an exact measurement improves the error exponent. These steps are proposed, not executed or registered as new findings.

~~~mermaid
flowchart TD
 A["1 · Define the exact gamma measurement"] --> B["2 · Preserve normalization, mean and second moment"]
 A --> C["3 · Impose equality of both gamma means"]
 B --> D["4 · Recompute scan and proper-time contrasts"]
 C --> D
 D --> E["5 · Verify positivity, fixed moments and the limiting exponent"]
~~~

Start with P074/F04–05, P069/F04 and P062/F05. If the witness fails, record which equality failed. A failed construction alone cannot establish improved stability. If the witness survives, check both laws against the exact same measured value before promoting the result.

### Test the tenfold goal

Freeze matched, previously unworked tasks of comparable difficulty. Randomize comparable tasks between a serial workflow and a grouped workflow, with the same model budget, input access and review requirements. Use disjoint tasks to avoid giving the second arm the first arm's answers. Repeat across families. Score only independently adjudicated results and report unresolved items and corrections alongside throughput. Compare exploration and full publication separately. With unchanged quality, achieving 10× overall requires reducing at least 90% of serial time even if accelerated stages became free. The local measurements alone cannot support such a claim.
