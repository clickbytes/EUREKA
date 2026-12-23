# Session four · Which measurements distinguish the histories?

21 December 2026 · [Evidence register](EVIDENCE.md) · [Worked collision](fixed-slot-closure.md) · [Next five](../docs/NEXT-FIVE.md) · [Reproduction](../experiments/R120/audit/RUN-001.md)

**A common arrival can conceal a different action.** Start at rest, emit the same three photon momenta at the same three times, and measure the final time, position, energy and momentum. Two orders pass every one of those checks. The sign of the first recoil separates them.

**One extra constraint can change the best possible error rate.** Given a particular complete mathematical scan of the speed distribution, the error in normalized proper time scales as the fourth root of scan error. A finite upper bound on the mean Lorentz factor improves the exponent to two fifths. A hard speed cap below light speed gives linear scaling. These are sharp exponents for specified classes, with exact first two speed moments.

These conclusions are deductions from declared models and synthetic controls. No laboratory data were collected, no new physical law was established and scientific priority has not been assessed.

## 1. What the arrival record misses

In one dimension use $c=1$, initial four-momentum $(22,0)$ and emission times 1, 2, 3. The orders $(-2,+2,-5)$ and $(+2,-5,-2)$ describe **signed photon momenta**. Both finish at $(t,x,E,p)=(3,1/10,13,5)$. The positive free-coasting actions are $299/5$ and $281/5$. Their difference is $18/5$. The signed canonical action has the opposite sign. Each action increment uses $M^2/E$ per unit lab time. The proper-time increment uses $M/E$.

The [complete family and proof](../experiments/R120/closure/RUN-001.md) also explains why two distinct photons cannot do this from rest at a common schedule. Different schedules change that answer. Measuring one recoil sign is enough for the specified pair. Keeping that information in the environment can destroy interference.

A conditional phase instrument with one unknown common phase reference needs at least two settings for these templates. Let $d$ be the angular separation between their two-setting phase differences modulo a turn. At identical known visibility $V$, both quadratures together with independent complex error disks of common radius $e$ guarantee discrimination exactly when

$$
e<V\sin(d/4).
$$

For the selected menu the widest gain gap aliases the two actions. The smaller gap gives $d=\pi$. If the disks touch, the worst absolute error in this two-candidate action problem is already $9/5$. No apparatus or actual visibility has been demonstrated.

## 2. What the extreme speeds cost

Write $u=v/c$ for normalized speed, $P$ for the time spent at each speed as a fraction of lab duration, and assume exact $m=\mathbb E u$ and $q=\mathbb E u^2$. The full record and target are

$$
K_P(t)=\int (u-t)|u-t|\,dP(u),\qquad
Y=\frac{\tau}{T}=\int\sqrt{1-u^2}\,dP(u).
$$

Here $t$ is a dimensionless scan threshold. The kernel comes from an angular detector problem. Applying the same transform to a speed law is a mathematical assumption. A measurement of radiation angles by itself supplies no speed history.

For deterministic additive full-curve noise bounded by $\epsilon$ in the supremum norm, the optimal worst absolute error has the following orders as $\epsilon$ decreases to zero.

| Information in addition to the scan and moments | Worst error order | Required domain |
|---|---|---|
| No further restriction | $\Theta(\epsilon^{1/4})$ | $m^2<q<m$ |
| Upper budget $\mathbb E\gamma\le G$ | $\Theta(\epsilon^{2/5})$ | $m^2<q<m$ and $G_*<G<\infty$ |
| Fixed $0\le u\le V<1$ | $\Theta(\epsilon)$ | $m^2<q<Vm$ |

The proof of the first row starts with a weaker one-sixth power obtained by combining two valid bounds. [Direct smoothing](../experiments/R116/direct/RUN-001.md) gives the stronger result. Four nearby speed atoms can match two moments while retaining a target contrast of order $\sqrt d$ and a scan contrast exactly $3d^2/4$. They can all lie strictly below speed one.

With a mean Lorentz budget only a weight of order $\sqrt d$ is needed near the endpoint for the lower bound. This turns the two contrasts into orders $d$ and $d^{5/2}$. The matching upper bound uses the nonnegative smoothing bias. [The budget proof](../experiments/R121/proof.md) identifies the threshold

$$
G_* = 1+\frac{m^2}{q}\left(\frac1{\sqrt{1-(q/m)^2}}-1\right).
$$

At equality the unique speed law puts weight $m^2/q$ at $q/m$ and the rest at zero. Below it the moments and the budget conflict. At this session a measured **exact** mean gamma above the minimum remained open. Requiring a common upper bound is weaker than matching that moment. The later [E-062 result](../experiments/R122/proof.md) establishes the sharp rate for its fixed interior moments and exact mean gamma.

## 3. Which formulas agree between projects?

- **SEED and time-matters.** For the stipulated affine response $R=b+(1-b)g$ let $k=1-b$, $x=kpc/U$ and $y=1+k(f-1)$. The observed norm becomes $y'^2+(y-xy')^2=1$. Every continuously differentiable solution normalized at rest follows $\sqrt{1+x^2}$ until a contact and then its tangent. Strict convexity or a limiting slope of one selects the root. This preserves SEED's result under its stronger hypotheses. A uniform squared-norm residual alone need not control the global energy error. [Classification](../experiments/R118/proof.md)
- **Clock calibration.** For an exact response as a function of $\beta=v/c$, $k=-R'(\beta)/z$ at one independently calibrated $z=pc/U\ne0$. Several uncalibrated species can preserve the same ambiguity. On a finite grid one must use a single rate at each node, shared by both neighboring intervals. Checking adjacent intervals independently can admit an impossible share. The finite design comparison retains over 75% of the share range even for its best nominal one-point reading. [Curve](../experiments/R114/proof.md) · [Grid](../experiments/R119/proof.md)
- **Moving calorimeter.** Write $H=U-M+\sqrt{M^2+p^2c^2}$, where $M$ is an inertial energy in joules. Two proposed models can be aligned at one state by matching $M$ and choosing one additive zero. Their responses to a common rest increment $Q$ have slopes $\lambda=\Delta M/Q$ equal to $1/k_H$ and $k_A$. For constant $0<k_H,k_A\le1$ a second match requires $k_H=k_A=1$. At fixed nonzero speed, $c^2\Delta p/(\gamma v)=\lambda Q$. At fixed momentum the energy increments can instead differ in sign. The radiation-only test concerns the open receiver. The whole source and receiver require a complete ledger. [Transfer proof](../experiments/R117/proof.md)
- **Pressure and geometry.** Under the prescribed weak static model, changes at fixed component energies and radius cancel outside. For interior probes the change in log clock ratio is $2\pi G\Delta p(r_1^2-r_2^2)/c^4$ to first order. Pressure preparation and backreaction remain open. A conditional extra scalar response needs an independent sensitivity pattern. [Pressure proof](../experiments/R115/proof.md)
- **Spectral channels.** Signed pressure and absorbed flux divided by light speed separate the two directional tails in the collinear model. Finite coverage permits distinct positive spectra with equal total energy density and equal photon count. An inclusive tail is left-continuous. [Inversion and witness](../experiments/R112/proof.md)

## 4. Study index

| Evidence | Protocol and run | Paper and final sheet | Question |
|---|---|---|---|
| E-051 | [R111](../experiments/R111/PLAN.md) · [run](../experiments/R111/RUN-001.md) | [P064](../papers/P064/paper.pdf) · [sheet](../papers/P064/final-equations.png) | Which order minimizes the target action? |
| E-052 | [R112](../experiments/R112/PLAN.md) · [run](../experiments/R112/RUN-001.md) | [P065](../papers/P065/paper.pdf) · [sheet](../papers/P065/final-equations.png) | Which spectral tails can two channels recover? |
| E-053 | [R113](../experiments/R113/PLAN.md) · [run](../experiments/R113/RUN-001.md) | [P066](../papers/P066/paper.pdf) · [sheet](../papers/P066/final-equations.png) | Does a closed target path guarantee a fringe? |
| E-054 | [R114](../experiments/R114/PLAN.md) · [run](../experiments/R114/RUN-001.md) | [P067](../papers/P067/paper.pdf) · [sheet](../papers/P067/final-equations.png) | Which momentum anchor fixes the share? |
| E-055 | [R115](../experiments/R115/PLAN.md) · [run](../experiments/R115/RUN-001.md) | [P068](../papers/P068/paper.pdf) · [sheet](../papers/P068/final-equations.png) | What remains visible inside a matched sphere? |
| E-056 | [R116](../experiments/R116/PLAN.md) · [run](../experiments/R116/RUN-001.md) | [P069](../papers/P069/paper.pdf) · [sheet](../papers/P069/final-equations.png) | When does composing error bounds lose sharpness? |
| E-057 | [R117](../experiments/R117/PLAN.md) · [run](../experiments/R117/RUN-001.md) | [P070](../papers/P070/paper.pdf) · [sheet](../papers/P070/final-equations.png) | Does matched motion survive a change of state? |
| E-058 | [R118](../experiments/R118/PLAN.md) · [run](../experiments/R118/RUN-001.md) | [P071](../papers/P071/paper.pdf) · [sheet](../papers/P071/final-equations.png) | Can the norm admit a straight segment? |
| E-059 | [R119](../experiments/R119/PLAN.md) · [run](../experiments/R119/RUN-001.md) | [P072](../papers/P072/paper.pdf) · [sheet](../papers/P072/final-equations.png) | Can adjacent cells use different readings at the same node? |
| E-060 | [R120](../experiments/R120/PLAN.md) · [run](../experiments/R120/RUN-001.md) | [P073](../papers/P073/paper.pdf) · [sheet](../papers/P073/final-equations.png) | Which phase settings separate two closed histories? |
| E-061 | [R121](../experiments/R121/PLAN.md) · [run](../experiments/R121/RUN-001.md) | [P074](../papers/P074/paper.pdf) · [sheet](../papers/P074/final-equations.png) | How does a bound on extreme speeds change the error? |

## 5. How the graph changed

The initial targets were R111–R120. The order and interference branches met in the fixed-schedule search. The stability branch produced a sharper direct bound, leading to the separately frozen R121. Five Luna workers at xhigh contributed in staggered assignments, with at most three active workers alongside the coordinator. The coordinator performed additional derivations, rendering, cross-checks and integration. Run logs record worker and coordinator changes. No throughput benchmark was performed.

~~~mermaid
flowchart TD
 O["1 · Photon order"] --> C["Same event, different action"]
 V["2 · Phase and visibility"] --> C
 C --> D["Two settings and a common phase offset"]
 S["3 · Spectral inversion"] --> M["Which detector targets remain stable?"]
 M --> Q["Direct quarter-power bound"]
 Q --> G["Mean Lorentz budget and speed cap"]
 R["4 · Clock response"] --> F["Continuous anchor versus finite grid"]
 R --> H["Homogeneous and additive energy shares"]
 P["5 · Pressure and source boundary"] --> B["Which clock or transfer can see a difference?"]
 H --> B
~~~

### Corrections that matter

The fixed-slot family first used an incorrect timelike boundary. Testing the complete final energy rejected it. The corrected condition is $E/a>(7+\sqrt{33})/2$. The finite-grid example initially used a linear profile and exact endpoints that would have fixed the share before sampling. The corrected comparison uses one added reading and an unknown increasing profile. The two-bin calculation, threshold convention, recoil signs, typeset recursion, calibration errors and publication checks are documented in the linked runs. All suggested examples were development controls. No blind evaluation or external priority review was performed.

## 6. Next five starting points

~~~mermaid
flowchart TD
 A["P074 · Match the exact mean gamma"] --> T["Can a finite constraint change the best error rate?"]
 B["P073 · Compare three phase settings"] --> D["Which measurement separates the surviving candidates?"]
 C["P070 · Include source recoil and work"] --> D
 E["P072 · Allow noisy momentum knots"] --> T
 F["P065 · Separate gain drift from spectral asymmetry"] --> D
 T --> V["Freeze the measurement model before testing"]
 D --> V
~~~

**First independent question.** Can two laws match the exact mean Lorentz factor above its feasible minimum, match both speed moments and still attain the two-fifths obstruction? The current common-budget construction does not force the two means to agree. Test that equality before treating the budget result as a theorem about an exact measurement.

[Five ranked starts and five reserves](../docs/NEXT-FIVE.md). Scores express scheduling judgment. No novelty score was assigned beyond the zero placeholder.

## 7. Verification and commits

The scientific and scheduling snapshot was 9bdd8aa. Both integrated runs passed all 70 groups with [identical output](../experiments/R120/audit/integrated.txt). [The audit](../experiments/R120/audit/RUN-001.md) contains the baseline, independent controls, negative fixtures, pinned references and reproduction commands. All 11 new working papers have five formula records each. Each final sheet matches its PDF export in PNG and SVG. The [atlas](../atlas/README.md) contains the dependency graph.

| Work | Local commits |
|---|---|
| Protocols, extensions and independent controls | 61b8302, d7436e6, 61417d0, 6b59bb8, 3b938ca, aa2fae7, 60ab9c8, 36a7e6b, 3c069c6, 10e3eb3, 0fb3148, 05e58ac |
| Emission, spectrum and phase | 36ebcab, a1856e8, 1ed53b7, 0643b51, 5e00fa0, cfd43a1, 73d9f4a |
| Clock, pressure and transfer | 4d20cfe, 8db7a7a, 4c588d3, 898b87f, 73fd987 |
| Sharp moduli | fcd6dfe, bc5eb11 |
| Editorial, scheduling and session index | 66f7ebd, 566a0df, 9bdd8aa, 1833262 |

For the complete history, including later audit and handoff commits, use `git log --oneline a5e826b..HEAD` on this session's merged revision. Source laboratories remain at [their existing pins](../docs/pins.json).
