# Coordinated formula research · 21 December 2026

Session started 09:36:31 UTC on research/R01-premises at 56ca217.
Target duration one hour. All outputs are English. Three gpt-6-luna
high-reasoning agents independently derived and tested branches;
the coordinator integrated, reviewed, and preserved corrections.
These are development controls and conditional mathematical working
papers. No independent physical measurement or novelty evaluation
was performed during this session.

## Cross-project findings for author review

| Source formula family | Result | Scope |
|---|---|---|
| STO E6 vs SEED norm, time-matters D1-065 | Exact causal spread slack; native affine continuum Hamiltonian is SEED-homogeneous only on zero-share branch. Combining different velocity/rate laws can be nonintegrable. | [R69](experiments/R69/RUN-001.md), [R71](experiments/R71/RUN-001.md). Conditional cross-model equivalence and obstruction. |
| STO E9/E10 vs SIRA pressure inversion | TOV pressure-only Newtonian mass is an upper bound. SIRA empirical widening 1/(1+2.6w) fails on declared synthetic constant-w cases. | [R72](experiments/R72/RUN-001.md), [R74](experiments/R74/RUN-001.md). Original corpus status unchanged. |
| time-matters D1 lattice vs continuum | Exact group speed and gap calibration; miscalibration produces apparent negative share. Two distinct speeds jointly identify parameters in the admissible model. | [R73](experiments/R73/RUN-001.md). Mathematical lattice model. |
| General Objectivity S1–S4, STO E2/E8, time-matters D3 | Exact finite mass ratio and covariant projected gradient force. Optical and dynamic amplitudes identifiable with common known geometry. Body mass and clock transition sensitivities can differ. | [R75](experiments/R75/RUN-001.md), [R78](experiments/R78/RUN-001.md). Coupling-dependent. |
| mass-confusion C-0003 | Analytic continuous threshold 1.70922151 solar masses in source toy, whereas last stable grid sample is 1.566. | [R76](experiments/R76/RUN-001.md). Grid versus analytic threshold, no observed star correction. |
| time-matters D5 | Same first three spectral moments may have distinct spectra. Two identified physical bits resolve generic reference-reading ambiguity; d scalar probes needed for arbitrary coefficient recovery. | [R77](experiments/R77/RUN-001.md). Finite exact model. |
| mass-confusion C-0004/C-0005, SEED, STO E8 | Historical radial fit monotone, geometry-dependent surface density and dynamical/optical degeneracy. Prior SEED coincidence screen negative. | [R79](experiments/R79/RUN-001.md). No new empirical fit. |
| STO E3/E5 and mass-confusion C-0002/C-0007 | Full cycles equal angular phase divided by 2pi; source tick labels differ. Integrated changing Hubble sphere differs from snapshot by factor 1.11236 for declared historical inputs. | [R80](experiments/R80/RUN-001.md). Conditional history and boundary, no operational clock. |
| STO O5/global closure and Objectivity trace | Constant vacuum stress shift cancels with the declared global average; variable shifts leave residual. Dust-only or dust/radiation histories have nonpositive inferred closure. | [R81](experiments/R81/RUN-001.md). GR history controls do not solve the coupled closure model. |
| STO TC1–TC7, Objectivity S2/S3 | Correct scalar kinetic coefficient, exact universal PPN inverse, two-source charge reconstruction and exact Eotvos denominator. Unknown transition sensitivity gives rank loss. | [R82](experiments/R82/RUN-001.md). Historical bound and weak coupling. |
| STO/Objectivity T2 and E6 | Massive conformal scalar may have local zero trace; massless canonical scalar may have nonzero trace. Improvement flux depends on finite boundary, and potential determines classical conformal trace. | [R83](experiments/R83/RUN-001.md). Flat scalar field and periodic controls. |

## Main reproducible discrepancy

For the singular constant-w TOV solution with P=w epsilon, the exact
Newtonian-to-true enclosed mass ratio is sqrt(1+6w+w²). It exceeds
the empirical guard 1+2.6w on 0<w<5/36. Two independent regular-center
integrations demonstrate the extrapolation failure for w=.01,.05,.1
before any horizon and with positive edge pressure. In the 2048-cell
synthetic finite-sensor control the pressure lower estimate 4.28719804
exceeds reference mass 4.26584140, despite overlap with a density
interval. This is a finite non-vacuum-matched prefix and refinement
is not certified ODE error; it does not invalidate the original
polytrope dataset. R74 supplies a conditional rigorous enclosure
using explicit compactness and pressure-ratio caps.

## Dynamic dependency graph

~~~mermaid
flowchart TD
  A["P017/P018"] --> R66["R66 bounded proper acceleration / pressure"]
  R66 --> R67["R67 endpoints and sensors"] --> R68["R68 work / sensor inverse"]
  STO["STO E2/E6/E9/E10"] --> R69["R69 spread and norm"] --> R71["R71 integrability"]
  TM["time-matters D1/D3/D5"] --> R71 --> R73["R73 lattice calibration"]
  TM --> R77["R77 reference graphs"]
  STO --> R70["R70 TOV and lapse"] --> R72["R72 counter-control"] --> R74["R74 finite sensor bound"]
  SIRA["SIRA pressure route"] --> R72
  OBJ["Objectivity S1-S4"] --> R75["R75 finite mass scale"] --> R78["R78 optical and force"]
  MC["mass-confusion"] --> R76["R76 cold sphere"]
  MC --> R79["R79 radial acceleration"]
  R78 --> R79
  MC --> R80["R80 phase and history"] --> R81["R81 closure"]
  R78 --> R82["R82 scalar charge inverse"]
  R81 --> R83["R83 local field trace"]
  R83 --> R84["R84 curved and composite trace"]
~~~

Each Rnn/PLAN.md gives its own five targets, model domain, allowed
sources, controls, tolerances, phase and graph. The corresponding
RUN-001.md records execution, adjacent evidence and results.txt.
The [formula atlas](atlas/README.md) contains exact registry IDs;
[upstream atlas](atlas/UPSTREAM.md) links native source equations.

## Source custody

Eight initialized pinned source repositories were referenced as needed:
MATTER bd4b4f2, SEED 04680c8, SEED-G 82e2617, SIRA c3aba9c,
SPECIAL-THEORY-OF-OBJECTIVITY 27f8d868, mass-confusion 81f9c6d,
objectivity fa10bc3c, time-matters 4ba4355. Full hashes in docs/pins.json.
ASAP, AVED, DFID and research-boilerplate remained optional and uninitialized.
No recursive initialization, source edits, upstream execution or remote push.

## Working papers and archived evidence

| Experiment | Publication | Main focus |
|---|---|---|
| R66 | [P019](papers/P019/paper.pdf) | Sharp rest-to-rest clock and pressure bounds |
| R67 | [P020](papers/P020/paper.pdf) | Endpoint and sensor constraints |
| R68 | [P021](papers/P021/paper.pdf) | Cumulative work and sensor inversion |
| R69 | [P022](papers/P022/paper.pdf) | Spread and dispersion cross-check |
| R70 | [P023](papers/P023/paper.pdf) | Lapse, trace and pressure mass |
| R71 | [P024](papers/P024/paper.pdf) | Hamiltonian compatibility |
| R72 | [P025](papers/P025/paper.pdf) | TOV pressure-guard counter-control |
| R73 | [P026](papers/P026/paper.pdf) | Lattice calibration |
| R74 | [P027](papers/P027/paper.pdf) | Finite sensor enclosure |
| R75 | [P028](papers/P028/paper.pdf) | Two-origin mass scales |
| R76 | [P029](papers/P029/paper.pdf) | Cold sphere threshold |
| R77 | [P030](papers/P030/paper.pdf) | Reference and energy probes |
| R78 | [P031](papers/P031/paper.pdf) | Optical and differential clock consistency |
| R79 | [P032](papers/P032/paper.pdf) | Radial fit and optical ambiguity |
| R80 | [P033](papers/P033/paper.pdf) | Phase and histories |
| R81 | [P034](papers/P034/paper.pdf) | Trace closure |
| R82 | [P035](papers/P035/paper.pdf) | Scalar coupling inverse |
| R83 | [P036](papers/P036/paper.pdf) | Scalar trace and improvement |

## Verification limits and review priorities

The checked identities follow declared premises, which include imported
field laws and idealizations. No independent measurement was collected.
The internal source checks do not certify every cited manuscript or
physical hypothesis. Source-level conflicts must be reviewed in original
context before proposing upstream changes. The coefficient 2.6 guard
failure, phase/cycle normalization, and lattice/continuum compatibility
are high-priority review topics. Corrections to agent drafts are preserved
in individual run/evidence logs, including a non-unit spread factor,
finite quadrature weights, exact free-fall normalization, and the zero
invariant energy of a massless traveling mode.

R84 adds [P037](papers/P037/paper.pdf), with five curved/composite
trace transformations. Classical curved conformal trace reduces to
phi V'−4V. The Einstein coefficient kappa^-1−xi phi² may vanish;
Proca trace can have either sign. Periodic scalar rest and balanced
traveling records with E=100, P=0 give respective trace integrals
−100 and −36. [Evidence](experiments/R84/RUN-001.md).

## Final verification and repository state

19 completed turns, 95 formula targets, P019–P037, E-006–E-024.
The full check including gitlinks reported 33 PASS groups. All four
negative registry controls rejected their intentionally invalid inputs.
Branch research/R01-premises; commit range 56ca217..d7b728a,
39 local commits before this verification record. No remote push.
The next five-target graph is [R85](experiments/R85/PLAN.md), proposed and unexecuted.

### Full final check output

~~~text
PASS newton
PASS root
PASS norm
PASS offset
PASS log
PASS series
z=2: R, L, L norm 2.23606797749979 2.3250027473578645 1.0869165621356836
PASS reproduction
PASS R01
PASS R60
PASS R61
PASS R61E
PASS R62
PASS R63
PASS R66
PASS R67
PASS R68
PASS R69
PASS R70
PASS R71
PASS R72
PASS R73
PASS R74
PASS R75
PASS R76
PASS R77
PASS R78
PASS R79
PASS R80
PASS R81
PASS R82
PASS R83
PASS R84
PASS gitlinks
~~~

### Negative controls

~~~text
PASS rejected P016/F01
PASS rejected P016/F01: missing {'P999/F01'}
PASS rejected ('nodes are in a cycle', ['P016/F01', 'P017/F02', 'P016/F01'])
PASS rejected Stale atlas. Run python tools/check.py --write
~~~
