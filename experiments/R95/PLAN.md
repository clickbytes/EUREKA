# R95 · Warm equation-of-state ambiguity and rate reconstruction

Five-target continuation of R94 pressure/composition null directions, with MATTER thermodynamic sector and SIRA rate-field comparison. Candidate P048. Read pinned STO E9/E9b/E10 and SIRA R74-rate notes, MATTER PHYSICS.md, P023/P027/P047 evidence. Cold identities from R94 are comparison controls. Warm one-species compressible fluid under local reversible thermodynamic equilibrium: Helmholtz free density F(n,T), n>0, absolute temperature T>=0; P=n F_n−F at fixed T, entropy density s=−F_T, energy epsilon=F+T s, mu_ch=F_n. Use k_B=1, G=c=1 only in relativistic equations; temperature energy units. Static geometry with lapse N>0, no heat flux in equilibrium. Distinguish warm perfect fluid from anisotropic static spherical stress model. No empirical claim. Frozen plan, exact symbolic and numerical independent checks, abs/normalized tolerance 1e-8, report 50-digit residual and domain. Approximate 12-minute budget in ongoing session. Source pins docs/pins.json.

~~~mermaid
flowchart TD
  A["R94 cold pressure null / MATTER composition"] --> T1["T01 warm free-energy reconstruction"]
  T1 --> T2["T02 entropy/heat-capacity calibration"]
  B["STO E9b / Tolman-Klein"] --> T3["T03 warm rate consistency"]
  T2 --> T3
  C["SIRA R74 anisotropy warning"] --> T4["T04 anisotropic lapse obstruction"]
  T3 --> T5["T05 temperature & chemical sensor rank"]
  T4 --> T5
~~~

| Target | Procedure and controls |
|---|---|
| T01 | At fixed T reconstruct F=n[C(T)+integral P(n,T)/n² dn]; derive changes in energy, entropy, chemical potential and heat capacity under nC(T). Verify exact differentiability and units, cold C constant limit, idealized separable polytropic thermal free function. Construct two models with identical full P(n,T) but distinct caloric states satisfying positive entropy and heat capacity on finite domain, third-law entropy limit if desired. |
| T02 | Determine what additional entropy or heat-capacity data recover C(T): entropy shift −nC', heat capacity shift −nT C''; integrate, boundary constants, T=0 regularity, third-law constraint on slope and energy calibration on intercept. Show equal measured finite temperatures and derivatives can leave smooth hidden perturbations. Use one explicit C(T) polynomial, positive heat-capacity and finite-domain stability checks. |
| T03 | For perfect fluid static thermal/chemical equilibrium, compare differential Gibbs-Duhem dP=s dT+n dmu and epsilon+P=Ts+mu n with hydrostatic relation. Given both Tolman TN const and Klein mu N const recover hydrostatic identity. Conversely hydrostatics alone leaves a family of gradients; prove one relation plus nonzero other density implies the second (positive T domain, n>0). Show known local T ratio measures lapse if full equilibrium premise holds. Compare STO E9b cold limit and SIRA R74 assumptions. Construct explicit obstruction without full equilibrium rather than infer temperature from pressure. |
| T04 | For spherical anisotropic stress p_r,p_t and epsilon, conservation gives p_r'=−(epsilon+p_r) N'/N+2(p_t−p_r)/r. Derive local inversion and integrated error when using isotropic pressure path, compare SIRA R74 anisotropy result. Construct two smooth models with same epsilon,p_r profile and different anisotropy/lapse in prescribed metric conservation, regular center p_t−p_r=O(r²). No full Einstein solution unless all field equations checked. If geometry independently measured use it to identify anisotropy. Sharp conditional bound using known |p_t−p_r| and enthalpy/r domain. Include center limit, zero anisotropy and enthalpy degeneracy. |
| T05 | Combine warm free-energy null function, cold composition null R94/T05, Tolman/Klein and anisotropy as separate possible records. For known P(n,T,x) reconstruct F up to n C(T,x); entropy gives C_T, chemical potential difference gives C_x, exact path compatibility C_Tx=C_xT on simply connected domain. Derive finite rectangle integral test and remaining constant; explicit nonintegrable hybrid sensor witness and cross-check with R92 loop. Show what extra data identify lapse vs material EOS; no claim that finite samples fully identify arbitrary functions. |

Three Luna High agents disjoint T01/T02, T03/T04, T05; coordinator independent checks and cross-review. Record plan commit, source hashes and complete checks. No empirical or new physics claim. Next graph selected from actual thermal inverse or anisotropy/calibration obstruction. Publish checked artifacts and preserve failures.
