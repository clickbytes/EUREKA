# Cross-project formula atlas

Created during the 2026-12-21 coordinated research session. Each source
reference is pinned by docs/pins.json. Edges identify mathematical
derivation, conditional substitution, model comparison or analogy.
Source propositions retain their native evidence status. Local IDs
refer to the EUREKA registry and the cited run proof.

~~~mermaid
flowchart TD
    STO_E6["STO E6 finite-time trace identity"] -->|eliminate virial| P022_F01["P022/F01 corrected centroid clock"]
    STO_E6 -->|complete square| P022_F02["P022/F02 exact spread slack"]
    SEED_N["SEED norm postulate"] -->|compare observables| P022_F02
    SEED_N -->|conditional substitution| P022_F03["P022/F03 observed-rate norm"]
    TM065["time-matters D1-065 reciprocity"] --> P022_F03
    TM068["time-matters D1-068 affine shares"] -->|local integration premise| P022_F04["P022/F04 integrated shares"]
    P019["P019/F03–F04 proper-time bounds"] --> P022_F04
    TM_TRANSFER["time-matters moving-calorimeter transfer model"] -->|invert| P022_F05["P022/F05 finite-transfer inverse"]
    SIRA["SIRA profile_bounds"] -. inverse-problem context .-> P021_F04["P021/F04 finite sensor bounds"]
    MATTER["MATTER interval semantics"] -. measurement context .-> P021_F04
~~~

| Source formula family | Pinned path and status | EUREKA transformation | Comparison |
|---|---|---|---|
| STO E6 finite-time | 27f8d868ed16cc121bd908dd641cb5859611d6a4, docs/moving-calorimeter.md; exploratory classical identity | P022/F01–F02, [R69 trace proof](../experiments/R69/trace.md) | Endpoint spread rate replaces the virial correction. Exact slack distinguishes the causal inequality from the SEED norm. |
| SEED homogeneous norm | 04680c8c23ed664c83dd51f4ec4219f6e90e0322, docs/dispersion-control.md; conditional postulate | P022/F03, [coupling proof](../experiments/R69/coupling.md) | Affine rate substitution yields a different dispersion and can force a negative response. At b=0 returns to the original root. |
| time-matters D1-065/D1-068 | 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1, proofs/D1-065.md and D1-068.md; conditional first-order carrier model | P022/F04, [integrated clock proof](../experiments/R69/clock.md) | Local integration assumption added. Common shares alone leave an interval of possible clock times. |
| time-matters finite transfer | Same pin, reviews/moving-calorimeter.md; candidate finite Hamiltonian | P022/F05 | Unique finite inverse away from rest, ill-conditioned as momentum approaches zero. |
| SIRA pressure table | c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f, models.py/profile_bounds and README.md | P021/F04–F05, [R68 pressure proof](../experiments/R68/pressure.md) | Different physical domain; interval reconstruction uses conditional regularity, with no transfer of the hydrostatic mass law. |
| MATTER interval context | bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323, docs/SEMANTICS.md | P021/F04–F05 | Interval measurements define feasible records. |

Planned next branches R70 and R71 explicitly compare STO gravitational
lapse/Tolman trace expressions with SIRA and time-matters, and compare
the actual Dirac-control Hamiltonian with SEED homogeneity.
