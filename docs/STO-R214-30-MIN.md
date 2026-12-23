# Chapter 34 proposal · Can the same counts reveal an overlap pattern?

[Protocol](../experiments/R214/PLAN.md) · [P104](../papers/P104/README.md) · [Chapter 33](../atlas/sto.html#R213-F01) · [Separate R211 audit](../experiments/R211/PLAN.md)

The next question compares three windows sharing one piece with three windows that overlap only in pairs. Hold the calibration fixed across comparisons. Start with disjoint event pieces and write the two gain-corrected action equations for each window and the union. A proposed witness is a test input until independently verified.

~~~mermaid
flowchart TD
 A["00–05 · F01 · incidence and feasible shares"] --> B["05–11 · F02 · eliminate the shares"]
 A --> C["05–11 · F03 · independent separating example"]
 B --> D["11–16 · F04 · tolerance and endpoint"]
 C --> D
 C --> E["11–16 · F05 · connected time intervals"]
 D --> F["16–23 · independent review and controls"]
 E --> F
 F --> G["23–30 · paper, atlas, findings and checks"]
~~~

If a proposed bound fails, retain the first exact counterexample and identify the incorrect implication before attempting a replacement. Leave the graph open where the review stops.
