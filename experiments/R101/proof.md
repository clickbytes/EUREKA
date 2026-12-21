# R101 proof notes · emission reachability and clock inference

Conventions: c=1; target four-momentum P=(E,p) in 1+1 dimensions, metric (+,−); every emitted photon q_i=(e_i,e_i n_i), e_i>0, n_i∈{−1,+1}; no internal-transition model is presumed except T04. An isolated target initially P_0 loses listed photons, so P_k=P_0−Σ_{i≤k}q_i and P_f=P_0−Σ_iq_i.

## T01 · Reachability and prefix feasibility

Exact causal criterion: if P_f is future timelike and every remaining photon q_i is future null, then for every prefix k, P_k=P_f+Σ_{i>k}q_i is future timelike. The future timelike cone is closed under addition with future causal vectors; its time component stays positive and its Minkowski norm stays positive. Thus final timelike is sufficient for all prefix timelike constraints in this fixed finite list. It does not impose a target energy monotonicity condition beyond positive emitted energies: E_k=E_0−Σ_{i≤k}e_i decreases strictly. For arbitrary directions and total Q, reachability requires initial P_0=P_f+Q with P_f future timelike; a proposed final invariant mass must satisfy that vector equation. Relaxed integral profiles need not be reachable by a finite list, but for an actual list no additional prefix rejection occurs if the final target is future timelike. Null limit: if P_f is future null, adding any non-collinear future photon makes earlier prefixes timelike; collinear additions leave them null. The strict target-mass condition then fails at final state.

## T02 · Emission order and phase action

At c=1, start P0=(20,0), emit the fixed photons q1=(1,+1), q2=(2,−2), q3=(3,+3) in any order, with one unit lab-time slot in each pre-emission state, including the initial rest state. Every ordering ends at Pf=(14,−2), M_f²=192. The six intermediate-state sequences (after each emission) and proper-time sums over pre-emission unit slots (including initial rest) are:

| Order | Intermediate four-momenta | Σ M/E |
|---|---|---:|
| 123 | (19,−1),(17,1),(14,−2) | 2.99688239491715 |
| 132 | (19,−1),(16,−4),(14,−2) | 2.96685983449976 |
| 213 | (18,2),(17,1),(14,−2) | 2.99207638696915 |
| 231 | (18,2),(15,−1),(14,−2) | 2.99158329313962 |
| 312 | (17,−3),(16,−4),(14,−2) | 2.95255175012136 |
| 321 | (17,−3),(15,−1),(14,−2) | 2.98208121670922 |

Initial and final common coasting intervals can be added equally without changing the order comparison. Under the stipulated mass-time phase, the lab-time integrand is M dτ/dt=M²/E=(E²−p²)/E, not M. Therefore the unit-slot phase actions Σ M²/E have the exact extrema over all six permutations: minimum 51.40392156862745 (order 321), maximum 55.88854489164086 (order 123). Each sequence is timelike by T01. The two-photon P053 witness likewise establishes distinct intermediate proper-time rates, but the three-photon enumeration gives the requested finite min/max order result for both proper time and phase action.

## T03 · Finite recoil sensors

With c restored, the instantaneous target integrand is φ(E,p)=E−c²p²/E=M c²(dτ/dt), valid for future timelike target four-momentum. Under a declared piecewise-constant state history, measurements (E_i,p_i) held over intervals Δt_i give the exact sum ΣΔt_iφ(E_i,p_i). If between samples only E∈[E−,E+] and |p|∈[p−,p+] are known, a conservative valid interval is [φ(E−,p+),φ(E+,p−)] provided the rectangle is timelike (E−>c p+); φ increases in E and decreases in |p|. Integrate these bounds over each cell. Monotonicity of E alone does not determine p or the integral. For an unconstrained smooth interpolation class, finite endpoint readings do not determine the integral: distinct interior timelike paths can connect the same endpoint states and have different φ integrals. These excursions are a relaxed interpolation obstruction, not claims about irreversible photon emission; positive-energy emissions force target E to be nonincreasing and must satisfy the finite-list reachability constraints of T01. A tighter emission-history bound needs photon records or further recoil/path constraints. The null limit sends φ to zero, while a rest target has φ=E.

## T04 · Mass phase and transition action

For stipulated diagonal internal states a,b with invariant masses m_a,m_b, free phases are exp(−i m_s c²τ/ħ); the relative phase is (m_a−m_b)c²τ/ħ. At common constant velocity, branches have Δp=γvΔm and ΔE=γΔm c², so the phase along x=vt is (ΔE−vΔp)t/ħ=Δm c²t/(γħ)=Δm c²τ/ħ. At fixed momentum the first-order energy gap is ΔE≈Δm c²/γ; a finite mass gap has the exact square-root energy difference and is not generally linear in Δm. This equivalence presumes coherent preparation, a common worldline/velocity, diagonal stationary branches, and a phase reference that compares both branches. A transition action with its own coupling, drive, recoil, or path-dependent energy gap is not fixed by masses alone. One clock reference adds an unknown phase offset and cannot distinguish wrapping without multiple times or an independently calibrated offset; visibility requires nonzero branch overlap and controlled dephasing. Therefore “mass phase” versus “transition phase” is operationally distinguishable only after specifying the transition Hamiltonian, preparation, reference, and readout; otherwise the comparison is underdetermined.

## T05 · Target boundary versus isolated system

For a closed isolated system with total four-momentum P_tot, the center-of-energy proper-time relation concerns P_tot and its complete boundary energy flux (STO E6). During emission the target alone is open: its four-momentum changes by the escaping radiation, and its rate integrates to target proper time, not the isolated centroid clock. Equality of full initial/final conservation records does not identify the target's intermediate history (T02). A proposed equality therefore needs, at minimum, time-resolved target E,p or recoil, photon energies/directions/timestamps, calorimeter boundary flux and stored energy, and a specified operational transition phase/reference. P016-style fibre ambiguity remains if distinct histories share the reduced record. No universal target-only phase identity follows from total conservation alone.
