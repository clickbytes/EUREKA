# R82 · Scalar charge normalization and source-composition observables

Frozen 2026-12-21 from R78 mass-action and optical comparison.
Parent 2234a5ba7867c30ae381edc9b4a6db5b8e405bf9.
Directly review STO trace_coupling.py TC1–TC7, SIRA source-charge
context and Objectivity S2/S3. This is a conditional coupling model
and historical source-number arithmetic, not an updated experimental fit.

~~~mermaid
flowchart TD
    A["STO TC1 scalar source/probe normalisation"] --> T1["T01 · exchange coefficient and units"]
    A --> T2["T02 · two source compositions inverse"]
    B["STO TC2–TC5"] --> T2
    C["STO TC6 / E8b Cassini map"] --> T3["T03 · exact bound vs linear approximation"]
    A --> T4["T04 · exact Eotvos inverse"]
    D["objectivity S2/S3"] --> T4
    T2 --> T5["T05 · combined clock and free-fall identifiability"]
    T4 --> T5
    E["R78/T05 transition sensitivity"] --> T5
~~~

| Target | Direct formula transform | Completion |
|---|---|---|
| T01 | TC1 scalar action with adjustable kinetic coefficient k, DD dimensionless field vs reduced Planck normalization | Derive field, force exchange and factor of two under coupling-coordinate convention; compare explicitly with TC7 wrong-kinetic-term falsification. |
| T02 | TC2 d_q=d_h−d_g, alpha_E=d_g+d_q Q_E, D_q=d_q alpha_E | Derive two-source composition contrast and inversion for d_q² and d_q d_g from known Q_E; pure trace/Higgs limits and sign ambiguity. |
| T03 | TC6 exact universal PPN formula gamma−1=−2d_g²/(1+d_g²) versus E8b f mapping | Derive exact bound on d_g² and M_* using historical E8b input, quantify difference from linearized approximation and separate source/probe charge. |
| T04 | TC1 accelerations a_X=g_N(1+alpha_E alpha_X/k), Eotvos eta=2(a_A-a_B)/(a_A+a_B) | Exact denominator and inversion for D_q/k given calibrated mean acceleration and Q contrast. Compare weak limit and degeneracy. |
| T05 | Combine two-source D_q contrasts, differential optical and clock/freefall sensitivities | Identify which combinations of charges are fixed by calibrated measurements; explicit rank or sign ambiguities when unknown common coupling, transition sensitivity, or source geometry. |

Use DD conventions from pinned TC file: c=hbar=1 for scalar action,
dimensionless varphi=κ phi, κ=sqrt(4pi G), reduced M_Pl²=1/(8pi G);
physical dimensionless Newtonian U=GM/(rc²) restoration where
needed. k>0 kinetic normalization, weak linear scalar charge,
positive source mass, prescribed known Q_E species charges, no
electromagnetic coupling unless separately specified. Signed
d_g,d_h real, d_q may vanish. Body accelerations in common spatial
direction in weak field, positive mean needed for eta. T03 source
Cassini numbers historical only; verify arithmetic with exact
denominator, not a present empirical bound. T05 transition
sensitivities distinct from total body composition and include
unknown gain if appropriate. No claims of actual scalar field.
One analytic proof or obstruction and exact/50-digit numerical check
per target; normalized tolerance 1e-8, include zero contrast, k/2,
pure trace, denominator degeneracy, dimensional conventions.
Three Luna high agents, distinct evidence files. Pinned STO
27f8d868ed16cc121bd908dd641cb5859611d6a4
proofs/trace_coupling.py TC1–TC7, proofs/correspondence.py E8b;
objectivity fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d proofs/scale.py;
SIRA c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f relevant TC context;
R75 and R78. Native prior-art review and original failed factor
preserved. No upstream changes.
