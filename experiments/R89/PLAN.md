# R89 · Can a scalar-trace response arise from a consistent matter action?

Five-target continuation of R86–R88. Candidate P042. The previous mediator and clock models used separate stipulated source and response laws. Compare them against one common variational model and ask what a closed source and universal matter scaling actually imply. Classical real scalar psi, natural units c=hbar=1, -+++; g denotes Einstein-frame metric, A(psi)>0 smooth conformal matter factor; alpha=d ln A/dpsi has inverse mass dimension. Action S=integral sqrt(-g)[R/(2kappa)−(grad psi)^2/2−mu² psi²/2]+S_m[A²g,chi], matter Hilbert tensor defined by metric variation. No quantum anomaly or empirical claim. Flat weak static approximation where stated, mu>=0. Pinned input STO E2/E8/E9/E10, TC1–TC2, Objectivity S1–S3, time-matters D3-001/D3-008, docs/pins.json exact revisions. Read original files, model status preserved. Budget 12 minutes, exact algebra and 50-digit quadrature, abs/normalized tolerance 1e-8. All development controls. No upstream modifications. Freeze this plan before testing.

~~~mermaid
flowchart TD
  A["STO TC1/TC2 + R86 source law"] --> T1["T01 derive trace source and matter exchange"]
  T1 --> T2["T02 perturbative energy and reciprocity"]
  B["R87 pressure modulation and support"] --> T4["T04 scalar traction correction"]
  T1 --> T4
  T2 --> T4
  C["Objectivity S1/S3 + time-matters D3-001/008"] --> T3["T03 universal versus species response"]
  T1 --> T3
  T3 --> T5["T05 nonuniversal calibration and rank"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | Vary matter action w.r.t. psi and metric, derive T_E=A^4 T_J in trace convention, scalar EOM Box psi−mu²psi=−alpha T_E and matter divergence =alpha T_E grad psi. Check total divergence cancellation, constant A, alpha=0, conformally invariant traceless matter, point mass worldline sign, field-dependent alpha. Distinguish metric variation and on-shell stress. |
| T02 | In flat static prescribed-source limit alpha constant and T0 supplied, derive energy functional of the mediator plus external source, extremum and on-shell interaction energy −alpha²/2∫T0 G_mu T0 with symmetric Green function. Distinguish scalar field energy positive from interaction energy sign and actual closed material energy budget. Verify reciprocity and explicit finite thin spherical shell self-energy using R86 Green solution, mu→0, coincident-radius limit, two shells and zero source. Determine orders in alpha for source force and backreaction under regular perturbation. |
| T03 | In universal conformal action derive point probe mass m_E=A m_J and local frequency scaling for all dimensional frequencies with constant Jordan parameters; clock ratios cancel, null paths conformally equivalent, source force remains common at same event/velocity. Compare STO E2/E8, Objectivity S1/S3, time-matters D3-001/008. Demonstrate explicit two-clock ratio when sensitivities differ under an additional nonuniversal coupling. No optical or atomic signal inferred without model. |
| T04 | For flat spherical thin shell source of integrated trace S0, match scalar radial jump and continuous psi from R86. Compute jump of scalar T_rr=1/2 psi'^2−mu² psi²/2, using averaged derivative or distributional limit. Derive leading O(alpha²) correction to hemisphere mechanical balance using total stress. Uniform fluid pressure gradient from matter exchange with nonzero trace; radiation T=0 control. Check alpha=0, source sign, mu→0, finite-radius shell, equal internal pressure and fixed shell energy need adjusted tension. Explain first-order fixed-source validity versus total O(alpha²) energy and pressure calibration. No claim thin-shell material dynamics solved. |
| T05 | Introduce two independently specified nonuniversal log mass and transition derivatives s_i,K_i; recover R86 differential relation only with matched differences. Source g and probe sensitivity products, universal conformal rank zero for differential ratios; add calibrated scalar amplitude or force channel to determine ratios. Build exact counterexample to inferring nonuniversal coefficients from equal-system energy. Compare source response under alpha→0 and same geometry, and whether clock signal can exist with universal action. Next graph based on source-response obstruction or self-energy mismatch. |

Three Luna High agents disjoint T01/T03, T02, T04; coordinator T05 and independent checks. Record SHA, source file hashes, commands, exact evidence, errors, PDF/render review. Stop on proof, counterexample or explicit obstruction, preserve failure. No measured parameters. Source and transition actions must be separately stated. Do not treat prescribed-source energy as exact total closed apparatus energy. Publish only supported derivations and next question.
