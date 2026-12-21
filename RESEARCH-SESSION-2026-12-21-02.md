# Coordinated formula research · 21 December 2026, second session

Started 10:44:33 UTC from published main ba401df; planned stop 11:44:33 UTC. Active branch research/R85-trace-clocks. Three gpt-6-luna high agents independently execute bounded branches, with coordinator review, exact controls and publication. Inputs remain pinned in docs/pins.json. No empirical discovery or independent novelty assessment is claimed.

## Dynamic dependency graph

~~~mermaid
flowchart TD
  A["R84 equal E,P / distinct trace"] --> R85["R85 boundary cancellation & transition rank"]
  R85 --> R86["R86 finite-range spatial form factor"]
  R86 --> R87["R87 matched-radius pressure modulation"]
  R87 --> R88["R88 range inversion despite residual mass and drift"]
  R88 --> R89["R89 variational source, backreaction and universality"]
  R89 --> R90["R90 operational two-level phase"]
  R90 --> R91["R91 moving carrier and lattice phase"]
  R91 --> R92["R92 exact common-clock rates"]
  R92 --> R93["R93 Legendre dispersion recovery"]
  R93 --> R94["R94 cold pressure null"]
  R94 --> R95["R95 warm EOS and anisotropy"]
  R95 --> R96["R96 sharp directional force"]
  R96 --> R97["R97 moving absorber scans"]
  R97 --> R98["R98 spectral joint information"]
  R98 --> R99["R99 recoil and mass-time histories"]
  R99 --> R100["R100 recoil order and phase bounds"]
  R100 --> R101["R101 proposed reachability and transition calibration"]
~~~

## First five research turns

| Study | Evidence and consequence |
|---|---|
| R85 / P038 | Undivided curvature trace confirms P037/F01; D=1+kappa xi(6xi−1)phi² and F zero sets differ. Full Hilbert source conserved on shell. Spectral moment bounds sharp. Complete closed static energy-matched trace contrast zero; positive spatial detector can distinguish periodic coherence, conditional response remains calibrated. |
| R86 / P039 | Exterior Yukawa charge has hyperbolic radial weights. Equal-energy radiation-shell sources with distinct radii have different finite-range charge. Known total and two ranges leave exact four-shell null family. |
| R87 / P040 | At same a,Ei,Es and different p, Delta Q=3V Delta p(f−h), weak metric exterior equal. DEC sharp pressure cap at split 2/5,3/5. Scalar coupling and transition response conditional. |
| R88 / P041 | Equal-spaced range inference removes nuisance mass and constant gain via differences. Paired force/clock reduces mass term with known relative sensitivity; unknown gain can hide range change. |
| R89 / P042 | Variational conformal source and clock universality, positive field energy and prescribed-source interaction, leading backreaction. |

## Corrections preserved

- R85 agent omitted F in the Einstein trace, then restored it and confirmed P037. The discrete spectral uncertainty envelope was corrected to [−31/50,−421/1250]. An off-shell FLRW trial profile was replaced by on-shell controls.
- R86 agent initially omitted 1/(4pi) in exterior field and divided the radiation shell charge by three. Corrected by shell jump normalization. Two-charge null construction was extended to include known total with four shells.
- R87 pressure form-factor expansion corrected to f−h=−x²/15−x⁴/210. Direct kernel monotonicity excludes positive roots. SymPy large-range limit initially failed due to undecidable symbolic exponent ordering; exact expanded attenuation with positive separation resolves it.

R88/P041 and R89/P042 completed. Four distinct calibrated radii uniquely recover the positive exponential range with affine nuisance on the stated model; independent ratio intervals give conservative bounded-error enclosures. Integral cyclic force/clock calibration still needs a material model. Conformal matter variation supplies a consistent source/exchange law and confirms universal same-event ratio cancellation. Prescribed-source energy/traction enter at order alpha²; full matched material energy remains open. See E-028/E-029. R90 uses actual two-level Hamiltonian phase and R91 moving phase comparisons, feeding R92 common-clock functional equations.

R90/P043 and R91/P044 completed with independent exact and high precision ODE/quadrature. Same instantaneous energy gap and duration, different Hamiltonian path: rotating-axis occupation .464554 vs fixed-axis 0. The moving-carrier native lattice finite-gap path phase is strictly below the continuum reference; matching speed requires momentum transfer and packet coherence requires momentum history. R92 explores exact common rates, R93 dispersion from calibrated speed phase, R94–R95 carry the inverse method to cold/warm pressure and composition records.

R92/P045 and R93/P046 completed. Fixed-momentum universally equal finite rates force an affine law under the stated unbounded energy and speed assumptions. Fixed-speed phase admits root or logcosh and other convex duals. A calibrated matched-speed phase factor reconstructs dispersion; sparse observations and unknown independent share retain ambiguity. Finite momentum/phase test rejects a synthetic cross-pair on a specific speed interval and error budget. R94–R95 extend inverse methods to thermodynamic pressure, chemical potential, equilibrium lapse and anisotropy. R96 follows SIRA N13 and MATTER PSS directional radiation force.

R94–R98/P047–P051 completed. Thermodynamic pressure nulls, independent Klein/sound/geometric calibrations, warm entropy/composition integration and anisotropy. SIRA N13 extension gives exact sharp zero-flux moment bound and general first/second moment feasibility. Axial 3D witnesses share full stress tensor and differ by E/3 in ideal absorber force at s=1/3 and 1/2. Their force-free frames differ despite identical lab flux. Continuous moving-absorber scan recovers direction distribution by third distributional derivative; finite scans remain nonidentifying. Joint spectral and angular marginals and count still hide selective detector response; a combined Doppler scan admits nonzero spectral null. Recoil accounting closes the isolated transfer comparison. See E-034–E-038. R99–R100 follow energy-transfer history and original R01 source boundary.

R99/P052 and R100/P053 finish the graph with energy-momentum accounting and history reconstruction. Reset recoil convexity and selected absorbed spectral records distinguish detector protocols. Asymmetric emission gives rest-energy loss equal to emitted lab energy plus recoil. Symmetric loss schedules with identical endpoints bound conditional mass phase, including a finite rate cap. Reversing two prescribed photon emissions can preserve final target four-momentum while changing intermediate proper time and mass phase; the reduced lab energy/momentum record gives sharp relaxed bounds. [E-039/E-040](findigs.md/recoil-history.md). R101 next asks which of the relaxed extrema remain reachable under actual emission constraints.


## Completed publication index

| Research | Working paper | Evidence |
|---|---|---|
| [R85](experiments/R85/PLAN.md) | [P038 · Trace to clock response](papers/P038/paper.pdf) | [E-025 run](experiments/R85/RUN-001.md) |
| [R86](experiments/R86/PLAN.md) | [P039 · Finite-range trace transfer](papers/P039/paper.pdf) | [E-026 run](experiments/R86/RUN-001.md) |
| [R87](experiments/R87/PLAN.md) | [P040 · Matched geometry pressure modulation](papers/P040/paper.pdf) | [E-027 run](experiments/R87/RUN-001.md) |
| [R88](experiments/R88/PLAN.md) | [P041 · Range inference and nuisance](papers/P041/paper.pdf) | [E-028 run](experiments/R88/RUN-001.md) |
| [R89](experiments/R89/PLAN.md) | [P042 · Variational trace response](papers/P042/paper.pdf) | [E-029 run](experiments/R89/RUN-001.md) |
| [R90](experiments/R90/PLAN.md) | [P043 · Operational transition phase](papers/P043/paper.pdf) | [E-030 run](experiments/R90/RUN-001.md) |
| [R91](experiments/R91/PLAN.md) | [P044 · Moving carrier phase](papers/P044/paper.pdf) | [E-031 run](experiments/R91/RUN-001.md) |
| [R92](experiments/R92/PLAN.md) | [P045 · Exact common rates](papers/P045/paper.pdf) | [E-032 run](experiments/R92/RUN-001.md) |
| [R93](experiments/R93/PLAN.md) | [P046 · Dispersion dual recovery](papers/P046/paper.pdf) | [E-033 run](experiments/R93/RUN-001.md) |
| [R94](experiments/R94/PLAN.md) | [P047 · Cold pressure and missing rest energy](papers/P047/paper.pdf) | [E-034 run](experiments/R94/RUN-001.md) |
| [R95](experiments/R95/PLAN.md) | [P048 · Warm pressure and lapse](papers/P048/paper.pdf) | [E-035 run](experiments/R95/RUN-001.md) |
| [R96](experiments/R96/PLAN.md) | [P049 · Directional radiation moments](papers/P049/paper.pdf) | [E-036 run](experiments/R96/RUN-001.md) |
| [R97](experiments/R97/PLAN.md) | [P050 · Moving absorber recovery](papers/P050/paper.pdf) | [E-037 run](experiments/R97/RUN-001.md) |
| [R98](experiments/R98/PLAN.md) | [P051 · Spectral correlation and recoil](papers/P051/paper.pdf) | [E-038 run](experiments/R98/RUN-001.md) |
| [R99](experiments/R99/PLAN.md) | [P052 · Energy-transfer histories](papers/P052/paper.pdf) | [E-039 run](experiments/R99/RUN-001.md) |
| [R100](experiments/R100/PLAN.md) | [P053 · Recoil history and phase bounds](papers/P053/paper.pdf) | [E-040 run](experiments/R100/RUN-001.md) |

## Results of greatest follow-up interest

1. **Stress record is insufficient for absorber force.** R96 derives a sharp conditional interval at zero axial flux and known normal stress E s. The signed ideal absorber force per area lies in ±E s(1−s)/(1+s). At s=1/3 and 1/2, extremal mirror ensembles have equal entire local stress tensors, yet forces differ by E/3. R97 gives opposite force-free detector speeds even when the stress flux vanishes in the same lab frame. This is a detector-response counterexample, not a stress transformation failure. R98 shows another collision even with separate angular and spectral marginals and photon count. Source comparison to pinned SIRA N13 and MATTER PSS. See findigs.md/radiation-moments.md.
2. **Matched geometry and energy do not identify a conditional finite-range charge.** R87 redistributes trace between static isotropic interior and balancing wall at fixed radius and fixed Ei,Es. Delta Q_mu=3V Delta p(f−h) with uniform-ball and shell hyperbolic factors. The complete weak static exterior metric remains −GE/r. R89 confirms a canonical conformal action can source a scalar from trace while universally scaled local clock ratios cancel, and mechanical recalibration enters at order alpha². Source coupling, differential transition and material support require independent models. See findigs.md/finite-range.md and conformal-response.md.
3. **Common rate observations depend on which kinematic comparison is held fixed.** R91 obtains the native finite matched-speed lattice phase rate as an angle average below the continuum factor for moving positive-angle states. A continuum calibration underestimates an assumed offset share. R92 shows exact fixed-momentum universal gap rate on unbounded U plus bounded speed forces affine H with R=1, while homogeneous convex matched-speed phase has a common rate for many dispersions. R93 reconstructs the dispersion by a Legendre inverse conditional on calibrated phase response, and rejects one synthetic hybrid via finite endpoint measurements without derivative fitting. See findigs.md/operational-clocks.md and dispersion-reconstruction.md.
4. **Endpoint four-momentum leaves target history unresolved.** R100 reverses order of two specified opposite photon emissions of energies 1 and 2. Initial (E,p)=(10,0) and final (7,1) match; intermediate (9,−1) and (8,2) give proper-time rates sqrt80/9 and sqrt60/8 and mass-phase energy rates 80/9 and 15/2. For unit lab duration difference in conditional mass phase is 25/18 energy-time units. General integrand E−c²p²/E yields sharp relaxed bounds from integrated energy, momentum and speed cap. Photon emission reachability and actual transition response remain open. See findigs.md/recoil-history.md.

## Remaining questions

Which constrained emission profiles reach the relaxed R100 extrema? Which independent detector calibration identifies a nonuniversal transition slope? Can a finite directional sensor arrangement achieve a specified force uncertainty on a restricted radiation class? Which EOS/caloric observations constrain the material energy term in an actual system? These are independent research questions, with novelty and empirical acceptance unresolved. R101 proposes a bounded next graph around recoil history and clock measurement.

Literature review orientation is recorded in R85/literature.md, R86/literature.md, R94/literature.md and R96/literature.md (paths under experiments/). It covers Laue conservation, scalar charge sensitivity, known spherical Yukawa form factors, Tolman–Klein equilibrium and radiation moment closure. The review used abstracts and indexed excerpts and does not establish scientific priority. The SIRA N13 m1-only minimax result is explicitly a reproduction. The P049 final-sheet audit corrected zero-first-moment sign convention and the deterministic endpoint branch in revision 2, preserving the previous revision in Git.

## Source-level review matrix

| Pinned source family | Result from this session | Review status |
|---|---|---|
| STO E3 | Full cycle remains angular phase divided by 2pi; R90–R100 use h for cycle counts and hbar for angular phase. | Existing normalization note E-020 retained. No new source correction implied. |
| STO E6/E6c, moving calorimeter | R85 includes weighted traction and endpoint G. R87 complete shell cancels static pressure contribution. R100 distinguishes complete centroid from open target across impulses. | Native closed-system premise reproduced. Open-subsystem extrapolation requires additional flux and internal stress information. |
| STO T2 / E9b / E10 | R85 confirms nonminimal trace when moved Einstein coefficient retained. R94–R95 reproduce cold chemical-potential calibration and extend finite inverse and anisotropy controls. | Conditional implications; source evidence level preserved. |
| STO TC1–TC2, Objectivity S1–S3 | R89 shows universal conformal action can source scalar trace with zero local differential ratios. Nonuniversal transition slope remains independent of whole-body charge. | Additional detector coupling would need its own material Hamiltonian or measurement. |
| time-matters D1-065/D1-078, D3-001/D3-008 | R91 finite calibrated lattice phase below continuum factor on native domain, R92 matched-speed and fixed-momentum notions separated; common local scaling ratios cancel in R89/R90. | Conditional source models reproduced; continuum calibration of native finite angle can bias share. No physical measured time anomaly. |
| SEED dispersion control | R92 matched-speed phase universal for strictly convex homogeneous models; R93 convex dual mixtures preserve low-speed curvature but fail SEED norm except root. | Norm is an additional premise and exact selection criterion within family. |
| SIRA N13/R74 and MATTER PSS | R96 independently reproduces N13 minimax and adds sharp first/second-moment force fibre; R97 full-tensor frame witness and scan inverse; R98 spectral-direction correlation. R94/R95 show pressure-null thermodynamic terms and anisotropy lapse obstruction. | SIRA source status retained, no source modification. Concrete additional sensor requirements and idealized witnesses available for author review. |

Final independent audit also sharpened P047 revision 2's equal-density/constant-pressure calibration condition (equal q with unequal lapse is incompatible, equal q and equal lapse leaves C unidentified), and P048 revision 2's full Tolman/Klein equilibrium and positive-temperature domain. No mathematical bound changed. All three corrected final sheets P047/P048/P049 were rebuilt and inspected. Prior revisions retained in Git.

## Final verification and publication

16 completed five-target turns, R85–R100, 80 formula records, P038–P053 and E-025–E-040. Three Luna High agents coordinated. All 46 current PDF pages inspected across the papers (including three revised papers at final audit); each has source, registry, final PNG and SVG. 67 findings links verified and all 16 study plans/run/check/environment sets present. All eight initialized source checkouts clean at exact pins; remaining four optional modules left uninitialized. The integrated suite before final display/domain revisions passed 49 groups including gitlinks (R100/integrated.txt), and four negative fixtures were rejected. After final P047/P048/P049 revision-only corrections, the fresh full-suite invocation was terminated by process timeout (exit 143). The underlying proof/check code remained unchanged. Direct final atlas and gitlink validation and all three affected experiment suites R94–R96 plus R64 negative controls passed. Exact outputs in R100/final-R94.txt, final-R95.txt, final-R96.txt and final-negative.txt. No false claim of a completed second full-suite pass. Prior failed derivations and final audit issues are preserved, with corrections and current PDF revisions. Next graph R101 proposed and unexecuted.
