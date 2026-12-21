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

## R70 continuation — static gravity and matter thermodynamics

~~~mermaid
flowchart TD
    STO_E9["STO E9 lapse"] --> P023_F01["P023/F01 layer lapse interval"]
    STO_E9 --> P023_F02["P023/F02 hot equilibrium"]
    STO_E9B["STO E9b cold chemical potential"] --> P023_F02
    STO_E9 --> P023_F03["P023/F03 exact uniform-star trace"]
    STO_E10["STO E10 Tolman minus trace"] --> P023_F03
    TM_D3001["time-matters D3-001 universal scaling"] --> P023_F04["P023/F04 cycle and differential redshift"]
    TM_D3008["time-matters D3-008 exponent model"] --> P023_F04
    STO_E9 --> P023_F05["P023/F05 exact TOV pressure correction"]
    SIRA_N32["SIRA N32 empirical guard"] -->|compare| P023_F05
~~~

| Pinned source | EUREKA result | Confirmed relation or boundary |
|---|---|---|
| STO E9/E9b, proofs/correspondence.py | P023/F01–F02 | Pressure layer intervals give sharp lapse enclosure in record class. Cold chemical-potential formula needs entropy term and thermal equilibrium at finite temperature. |
| STO E10 | P023/F03 | Exact uniform-star trace ratio may be negative outside DEC while local lapse remains positive. Weak-field coefficient agrees. |
| time-matters D3-001 and D3-008 | P023/F04 | Universal conformal cycle identity versus conditional differential exponents; distinct assumptions. |
| SIRA models.py and N32-regime.md; STO E9 | P023/F05 | Exact TOV correction involves compactness plus two pressure ratios. The 2.6 guard is explicitly empirical and lacks an explicit compactness factor. R72 examines regular profiles. |

Source SHAs are the same as the prior table, with R70 exact file
paths and literature scope in [run evidence](../experiments/R70/RUN-001.md).

## R71 continuation — calibrating the actual carrier

~~~mermaid
flowchart TD
    TM065["time-matters D1-065 Dirac carrier"] --> P024_F01["P024/F01 homogeneity check"]
    SEED_N["SEED homogeneous root"] -->|compare| P024_F01
    P024_F01 --> P024_F02["P024/F02 calibrated norm"]
    P022_F03["P022/F03 observed-rate norm"] -->|compare| P024_F02
    TM065 --> P024_F03["P024/F03 finite gap"]
    TM065 --> P024_F04["P024/F04 mixed partial compatibility"]
    SEED_N -->|candidate hybrid| P024_F04
    TM_TRANSFER["time-matters transfer model"] --> P024_F05["P024/F05 rank and error bound"]
    P022_F05["P022/F05 inverse"] --> P024_F05
~~~

Actual D1-065 sources are used at their pinned time-matters revision.
The candidate hybrid mixed-partial mismatch is a model-combination
obstruction. It is not a failure of either native Hamiltonian.
The source finite transfer proposal only determines differences
between shares at full zero-sum rank; the common share needs another
calibration. See [R71 evidence](../experiments/R71/RUN-001.md).

## R72 continuation — empirical guard stress test

~~~mermaid
flowchart TD
    P023_F05["P023/F05 TOV exact correction"] --> P025_F01["P025/F01 singular analytic ratio"]
    SIRA_26["SIRA N32 empirical 2.6 guard"] -->|compare| P025_F01
    P025_F01 --> P025_F02["P025/F02 regular numerical counter-controls"]
    STO_E9["STO E9 lapse"] --> P025_F03["P025/F03 constant-w lapse"]
    STO_E1["STO E1 units"] -->|compare fixed constants| P025_F04["P025/F04 homologous TOV scaling"]
    STO_E10["STO E10 Tolman trace"] --> P025_F05["P025/F05 weighted trace bound"]
~~~

The source guard is explicitly empirical. P025 demonstrates failure
when extrapolated to specified constant-w TOV prefixes; its singular
analytic limit is not a regular-center witness, and the regular
numerical prefixes have nonzero edge pressure. See [R72 evidence](../experiments/R72/RUN-001.md).
R74 independently refines the regular profiles and finite sample
pressure integration, and derives a conditional rigorous correction.

## R73 continuation — lattice versus continuum

~~~mermaid
flowchart TD
    TM043["time-matters D1-043/060 walk"] --> P026_F01["P026/F01 inverse"]
    TM043 --> P026_F02["P026/F02 continuum calibration bias"]
    P024_F02["P024/F02 continuum share"] --> P026_F02
    TM043 --> P026_F03["P026/F03 continuum expansion"]
    TM084["time-matters D1-084 nonlinear momentum"] --> P026_F04["P026/F04 canonical momentum Jacobian"]
    TM069["time-matters D1-069 gap rate"] --> P026_F05["P026/F05 joint inverse"]
    TM068["time-matters D1-068 affine rate"] --> P026_F05
~~~

Native exact lattice identities are retained as source controls. The
SEED-form norm applies to calibrated variables; gap and momentum are
not identified by the rest rate. A continuum-calibrated affine share
can become negative for a valid nonnegative lattice share. Two distinct
nonzero speeds can recover gap and share jointly in the stipulated
model, with low-speed conditioning loss. [R73 run](../experiments/R73/RUN-001.md).

## R74 continuation — finite sampled correction

~~~mermaid
flowchart TD
    P025_F02["P025/F02 regular TOV counter-control"] --> P027_F01["P027/F01 autonomous solver"]
    SIRA_SAMPLE["SIRA profile_bounds, empirical guard"] --> P027_F02["P027/F02 finite sample guard failure"]
    P027_F01 --> P027_F02
    P023_F05["P023/F05 exact TOV correction"] --> P027_F03["P027/F03 pressure-derived compactness"]
    P027_F03 --> P027_F04["P027/F04 layerwise enclosure"]
    P027_F02 --> P027_F05["P027/F05 pair overlap witness"]
    P027_F04 --> P027_F05
~~~

Finite sample test and independent autonomous solver reproduce the
guard extrapolation failure. At 2048 exact intervals empirical pressure
and density still overlap while empirical pressure excludes the
reference mass. The alternative lower bound requires independent
density/pressure-ratio constraints, no horizon and monotone density.
[R74 run](../experiments/R74/RUN-001.md).

## R75 continuation — General Theory of Objectivity S1–S4

New targeted inputs initialized at exact pins objectivity
fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d and mass-confusion
81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f.

~~~mermaid
flowchart TD
    OBJ_S2["objectivity S2 two-origin mass"] --> P028_F01["P028/F01 finite inverse"]
    OBJ_S3["objectivity S3 rest force"] --> P028_F02["P028/F02 finite matched-speed force"]
    OBJ_S2 --> P028_F02
    OBJ_S2 --> P028_F03["P028/F03 finite sensitivity"]
    MC_MT["mass-confusion material-time composition"] --> P028_F03
    MC_MT --> P028_F04["P028/F04 fixed energy vs matched gamma"]
    P024_F02["P024/F02 continuum calibration"] --> P028_F04
    OBJ_S4["objectivity S4 common-time rank"] --> P028_F05["P028/F05 finite double ratio"]
    STO_MT["STO material-time log contrast"] --> P028_F05
~~~

Sources S1–S4 are checked under the two-origin mass and proportional
clock-frequency premises. P028 preserves that limitation, derives a
finite inverse and matched-speed action result, and explicitly shows
the transition sensitivity and gain degeneracy. [R75 run](../experiments/R75/RUN-001.md).

## R76 continuation — mass-confusion cold sphere and STO matter trace

~~~mermaid
flowchart TD
    MC_C3["mass-confusion C-0003 uniform cold sphere"] --> P029_F01["P029/F01 cold EOS"]
    MC_C3 --> P029_F02["P029/F02 analytic threshold"]
    MC_C3 --> P029_F03["P029/F03 analytic radius maximum"]
    P029_F02 --> P029_F04["P029/F04 kinetic fraction"]
    STO_E9B["STO E9b local cold equilibrium"] --> P029_F01
    STO_E10["STO E10 global trace"] -->|compare local material EOS| P029_F05["P029/F05 Coulomb and fermion trace"]
    P029_F01 --> P029_F05
~~~

The source C-0003 is a computed Newtonian variational toy model with
a relativistic Fermi gas. Its last-stable grid sample is retained as
reported; the exact analytic threshold is 1.70922 solar masses for
the source mu_e=2 constants. This is a distinction between the grid
resolution and underlying model, not an observed stellar correction.
[R76 evidence](../experiments/R76/RUN-001.md).

## R77 continuation — reference-clock graph and energy probes

~~~mermaid
flowchart TD
    TM_D5001["time-matters D5-001 pairwise relative readings"] --> P030_F01["P030/F01 auxiliary edge model"]
    P030_F01 --> P030_F02["P030/F02 three spectral moments"]
    TM_D5004["time-matters D5-004 n+1 generic classes"] --> P030_F03["P030/F03 one physical bit"]
    P030_F03 --> P030_F04["P030/F04 two physical bits"]
    TM_D5001 --> P030_F05["P030/F05 minimum energy probes"]
    P016["P016/F01 recovery criterion"] --> P030_F05
~~~

Native pairwise reference-reading symmetry is preserved. The new
exact graph moments exhibit loss of full spectral information, and
two distinct identified physical bits select the original generic
reference class. Coefficient recovery in an already identified
labeling needs d=1+n+n(n-1)/2 scalar probes. [R77 evidence](../experiments/R77/RUN-001.md).

## R78 continuation — force and optical consistency

~~~mermaid
flowchart TD
    STO_E2["STO E2 universal conformal action"] --> P031_F01["P031/F01 covariant mass force"]
    OBJ_S3["objectivity S2/S3"] --> P031_F02["P031/F02 species contrast"]
    P031_F01 --> P031_F02
    STO_E8["STO E8/E8b"] --> P031_F03["P031/F03 optical split"]
    P031_F03 --> P031_F04["P031/F04 measurement rank"]
    P031_F02 --> P031_F05["P031/F05 clock-gradient consistency"]
    TM_D3008["time-matters D3-008 exponent model"] -->|compare| P031_F05
~~~

Exact source action equivalence requires a common mass factor.
The differential clock/force relation needs mass-proportional
transition frequencies; counter-controls show distinct transition
sensitivities can mimic a disagreement. Optical E8 potential share
is not the same parameter as body composition sensitivity.
[R78 evidence](../experiments/R78/RUN-001.md).

## R79 — Radial acceleration and the optical mass ambiguity

Historical mass-confusion radial fit is strictly invertible, has bounded relative inverse sensitivity and yields a conditional spherical effective density. Sheet and spherical surface densities differ by two. SEED negative coincidence result retained. STO E8 permits the same acceleration with different deflection; variable split adds a derivative term. No new empirical fit.
[Five-target graph and evidence](../experiments/R79/PLAN.md) · [run](../experiments/R79/RUN-001.md).

## R80 — Phase counts and histories with changing mass

STO E3 defines a full cycle, while E5 and mass-confusion C-0002 label angular phase as ticks; cycle counts differ by 2pi. Variable emission changes scaling and finite mass cutoffs yield entropy differences. A bounded absorption toy model encloses the crossing time. Flat dust+Lambda integrated changing Hubble-sphere mass differs from the snapshot product by 1/(3 Omega_m H0 t0). No operational black-hole or cosmological clock claim.
[Five-target graph and evidence](../experiments/R80/PLAN.md) · [run](../experiments/R80/RUN-001.md).

## R81 — History averages and conditional trace closure

STO closure requires actual four-volume weights, constant vacuum shifts cancel while varying shifts leave a residual. Finite flat dust+positive-Lambda GR history gives negative inferred closure; closed cycloid yields -64/35 times maximum-expansion dust energy density. Dust and radiation cannot yield positive closure under the stated premise; sufficient stiff weight can. These GR controls are not self-consistent closure solutions.
[Five-target graph and evidence](../experiments/R81/PLAN.md) · [run](../experiments/R81/RUN-001.md).

## R82 — Scalar charge normalization and source-composition observables

DD scalar exchange coefficient is 1/k; k=1/2 reproduces the wrong factor two. Two source compositions identify d_q² and d_q d_g with simultaneous sign ambiguity. Historical universal PPN inverse gives M*/M_Pl >=399.99749999, compared with linearized 400. Exact Eotvos inverse needs calibrated mean acceleration and unknown transition sensitivity adds product ambiguity. No new empirical bounds.
[Five-target graph and evidence](../experiments/R82/PLAN.md) · [run](../experiments/R82/RUN-001.md).

## R83 — Local field trace, improvement and finite-time accumulation

Massive conformally improved scalar may have zero trace at an individual field node. A periodic traveling mode has distinct trace ratios to lab energy and to the invariant norm. The massless traveling invariant norm vanishes. Massless canonical standing wave may have nonzero trace; conformal improvement and Maxwell n=4 controls vanish. Finite slab improvement is a boundary flux. General classical conformal potential gives T=phi V_prime-4V.
[Five-target graph and evidence](../experiments/R83/PLAN.md) · [run](../experiments/R83/RUN-001.md).

## R84 — Curved and composite stress-trace records

STO T2 / P036/F05 yields the curved nonminimal scalar trace and effective Einstein coefficient. STO T1/T3 is compared with Proca; P036/F02 yields the weighted trace enclosure and P016/F01 the equal-record obstruction. [Five-target plan](../experiments/R84/PLAN.md) · [run](../experiments/R84/RUN-001.md).

## R85 — Trace to transition response

STO T2 / P037/F01–F02 lead to curvature compatibility and conservation; P037/F04 and P017 lead to spectral moment bounds; STO E6/E6c and P022 specify complete apparatus boundary accounting. Objectivity S2/S3, time-matters D3-008 and P035/F05 motivate a conditional transition rank control. [Five-target plan](../experiments/R85/PLAN.md) · [run](../experiments/R85/RUN-001.md).

## R86 — Finite-range transfer

STO E6/E6c and P038/F04–F05 motivate a stipulated Helmholtz response, with known Yukawa form factors. P038/F03 motivates radial rank obstruction with known total. Objectivity S2/S3, STO TC1–TC2, and time-matters D3-008 provide conditional calibration comparison. [Plan](../experiments/R86/PLAN.md) · [run](../experiments/R86/RUN-001.md).

## R87 — Matched geometry pressure modulation

P039/F01 and P038/F04 give the finite-range charge contrast at fixed radius and energies. STO E10 motivates the weak complete active-energy control; STO E8 and P039/F05 motivate optical and local probe comparisons. [Plan](../experiments/R87/PLAN.md) · [run](../experiments/R87/RUN-001.md).

## R88 — Range inversion with nuisance coefficients

P040/F05 and P039/F05 yield conditional exterior readout; P016/F01 supplies identifiability criterion and P027 finite measurement context. STO TC1–TC2 and Objectivity S2/S3 constrain derivative comparisons; D3-008 supplies possible lapse nuisance. [Plan](../experiments/R88/PLAN.md) · [run](../experiments/R88/RUN-001.md).

## R89 — Variational source and response

STO E2/E8/E9/E10 and TC1–TC2, Objectivity S1/S3, time-matters D3-001/D3-008; P039/F01 and P040/F01 support the prescribed-source/force comparison. Universal conformal ratio cancellation and separate transition slope motivate P043. [Plan](../experiments/R89/PLAN.md) · [run](../experiments/R89/RUN-001.md).

## R90 — Operational phase and gap

STO E3 and P033 phase conversion; Objectivity S1–S3, time-matters D3-001/D3-008 and P042/F05 motivate diagonal transition sensitivity, explicit noncommuting witness and calibration. [Plan](../experiments/R90/PLAN.md) · [run](../experiments/R90/RUN-001.md).

## R91 — Carrier phase and coherence

time-matters D1-065 and native D1-043/060/069/084, SEED dispersion, P024/F03 and P026/F03 yield fixed-p secants and matched-speed phase. P043 operational history extends to reduced momentum coherence and native lattice finite matched-speed rate. [Plan](../experiments/R91/PLAN.md) · [run](../experiments/R91/RUN-001.md).

## R92 — Common phase rates and loops

time-matters D1-065/D1-078 and SEED dispersion, P024/F03–F04, P044/F01–F04. Fixed-momentum exact common secants, matched-speed phase, native finite interval order and finite hybrid loop. [Plan](../experiments/R92/PLAN.md) · [run](../experiments/R92/RUN-001.md).

## R93 — Dispersion inverse

SEED root/logcosh and norm control, time-matters affine rate calibration, P045/F02–F05 and P016/F01. Matched-speed dual, sparse reconstruction and finite derivative-free consistency. [Plan](../experiments/R93/PLAN.md) · [run](../experiments/R93/RUN-001.md).

## R94–R95 — Thermodynamic pressure and lapse inverse

STO E9b/E10 and SIRA R74, MATTER thermodynamic composition context; P046 inverse and P045 loop applied to cold/warm potential reconstruction, anisotropic conservation and calibrated sensors. [R94](../experiments/R94/PLAN.md) · [R95](../experiments/R95/PLAN.md).

## R96–R98 — Directional and spectral radiation records

SIRA N13 and MATTER PSS motivate sharp force envelope and identical full stress tensor collision. Lorentz boost yields moving absorber kernel, ideal velocity-continuous scan and finite measurement fibres. Joint spectral-directional response and recoil controls link to P001/R01 and P033. [R96](../experiments/R96/PLAN.md) · [R97](../experiments/R97/PLAN.md) · [R98](../experiments/R98/PLAN.md).

## R99–R100 — Recoil and phase history

R01/P001 symmetric emission, MATTER PSS energy-momentum accounting, P051 selective absorption, STO E3/E6, P033 phase conversion, P017 sharp speed records and time-matters D1-065/P044. Fixed-mass reset partition and isolated invariant intervals, asymmetric emission, first temporal loss moment and recoil-order counterexample. Sharp relaxed lab energy/momentum phase enclosure, system boundary control. [R99](../experiments/R99/PLAN.md) · [R100](../experiments/R100/PLAN.md).
