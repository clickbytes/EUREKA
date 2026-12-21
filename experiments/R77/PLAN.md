# R77 · Recovering a pairwise clock network from reduced records

Frozen 2026-12-21. Parent R75/R76 plans d4eed64 and a5fa5ca.
Use time-matters D5-001/004 checked relative-reading symmetry and
P016 recovery criterion. This is a finite mathematical model.
No dynamical clock identification follows from a static spectrum.

~~~mermaid
flowchart TD
    A["time-matters D5-001 relative reading"] --> T1["T01 · auxiliary spin graph transform"]
    T1 --> T2["T02 · spectral moment invariants"]
    B["time-matters D5-004 n+1 reading classes"] --> T3["T03 · identified clock-bit constraint"]
    T1 --> T3
    T3 --> T4["T04 · two labeled bit resolution"]
    C["P016/F01 factorization"] --> T4
    T1 --> T5["T05 · transition probes recover coefficients"]
    C --> T5
~~~

| Target | Transformation | Completion |
|---|---|---|
| T01 | D5-001 bit energy E=c+sum a_i z_i−sum J_ij z_i z_j | Convert to spin-edge energy on n+1 vertices with auxiliary vertex; derive constant and edge coefficients, show R_k corresponds to swapping reference vertex. |
| T02 | Uniform spectrum moments under D5 relative readings | Derive mean, variance and third centered moment in edge coefficients (triangle sums); test invariance and one pair of distinct graphs with same low moments if possible. |
| T03 | D5-004 generic n+1 readings modulo cube symmetries; one physically labeled bit measured at every energy level | Determine exact compatible reference classes under that bit constraint; use auxiliary graph, justify no hidden labels and sign flips. |
| T04 | Add a second distinct physically labeled bit measured at every level | Determine whether reference choice becomes unique modulo remaining cube symmetries; distinguish recovering reference from recovering all labels. Counterexamples if readings degenerate. |
| T05 | Known configuration energy probes at reference and single/double excitations | Derive exact recovery of pairwise gaps and couplings, minimal number of independent linear energy samples in the unrestricted pairwise coefficient class, relation to P016. |

Use n>=4 generic distinct spectrum (D5-004 conditions) for T03-T04.
For bit-labeled data each measurement is the physical bit on every
energy level, not a local rate or a claim that physical relabeling
is freely executable. Remaining comparison permits unlabeled
rename and flips consistent with measured bits. T01,T02,T05 use
n>=2, real energy coefficients, spins ±1, uniform discrete measure
over all 2^n levels with multiplicities. Auxiliary spin vertex
represents gauge, not an additional physical clock. Energy units J
(or normalized controls); no dynamical transition rates assumed.
One proof or explicit obstruction per target; independent exact
rational enumeration on n=4 plus one nontrivial n=5 reference
control where useful. Preserve failed attempts and source status.
Three high Luna agents; local publication only.
Pinned time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1,
proofs/D5-001.md and D5-004.md; SEED-G 82e26171e497316cfe1476108a5b18db5456cf46,
typed relation graph; objectivity fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d
principle of reference-clock changes; P016/F01.
