# R70/T02 · Hot matter, Gibbs–Duhem and the lapse

**Status:** DERIVED conditionally. `N=sqrt(-g_tt)>0` is the static lapse, normalized by a chosen time coordinate; `T` is local temperature, `mu` local chemical potential including rest energy, `n` number density, and `s` entropy density. The result requires a static fluid in global thermal and diffusive equilibrium, a single conserved species, and a differentiable local equation of state. It is not a claim about a nonequilibrium hot star.

## Finite-temperature derivation

Hydrostatic equilibrium in the pinned GR correspondence gives `d ln N = -dP/(eps+P)` (STO E9, with proper energy density `eps` and pressure P). Global thermal equilibrium supplies the Tolman relation `T N = const`, hence `d ln T = -d ln N = dP/(eps+P)`. Local thermodynamics for a single species gives Euler `eps+P=Ts+mu n` and Gibbs–Duhem `dP=s dT+n dmu`. Substituting `dT=T dlnT` and the hydrostatic/Tolman relation:

`n dmu = dP - s dT = (eps+P)dlnT - sT dlnT = mu n dlnT`.

For `n>0` and `mu>0`, `dlnmu=dlnT=-dlnN`, so `mu N=constant`. Equivalently, if the Klein diffusive-equilibrium law `mu N=const` is independently assumed alongside Tolman, it follows directly; the Gibbs–Duhem route shows the consistency with E9. In a multicomponent fluid, the Euler and Gibbs–Duhem terms are sums over species, and a separate equilibrium constraint for each independent conserved charge is needed. Chemical reactions impose corresponding relations among chemical potentials; a single `mu` conclusion cannot be assigned without specifying those charges.

The cold E9b proof is a special case, not a finite-temperature proof by itself. At T=0, `eps=eps(n)`, `mu=d eps/dn=(eps+P)/n`, so `dlnmu=dP/(eps+P)` and E9 gives `dln(mu N)=0`. At finite T, `mu=(eps+P-Ts)/n`, not `(eps+P)/n`; omitting the entropy term is the precise gap in extending the cold derivation unchanged. Tolman equilibrium (or Klein equilibrium directly) is an additional premise.

## Thermodynamically consistent countermodel without global thermal equilibrium

Hydrostatic E9 alone does not force `mu N` to be constant, even when the local equation of state and thermodynamic identities hold. Use a classical ultrarelativistic gas in units `k_B=1`, on a static interval `0<=r<=1/2` with `N(r)=exp(-r)`. Set local temperature `T=1` and pressure `P(r)=exp(4r)`. Then `eps=3P`, `n=P/T=P`, and `d ln N/dr=-1=-P'/(eps+P)`, so the hydrostatic E9 relation holds exactly. Use the local classical-gas chemical potential and entropy

`mu/T=ln(n/T^3)`, `s=(eps+P-mu*n)/T`.

These satisfy Euler identically. At fixed T, Gibbs–Duhem is `dP=n dmu`, also satisfied because `mu=4r` and `P'=4P=n mu'`. The entropy density is `s=P(4-4r)>0` on the chosen interval. Yet `mu N=4r exp(-r)` is not constant (it is 0 at r=0 and positive at r=1/2). The failure is precisely `TN=exp(-r)`, so global Tolman thermal equilibrium is absent. This is a local thermodynamic material record obeying hydrostatic balance; it is not asserted to be a globally thermal-equilibrium star or a solution with a specified heat-transport law. Thus Euler/Gibbs–Duhem plus hydrostatic balance alone are insufficient; the Tolman/Klein equilibrium premise is substantive.

**Earlier weaker construction retained:** the first attempt assigned constant local `mu` on an E9 hydrostatic profile. That shows the logical gap if no local EOS is imposed, but by itself does not establish a thermodynamically consistent matter model. The explicit gas construction above replaces it for the countermodel claim.

## Pinned-source comparison and status

STO `proofs/correspondence.py:e9b_clock_rate_is_inverse_energy_per_particle` explicitly states one species at zero temperature, `eps=eps(n)`, `mu=(eps+P)/n`, and combines the first law with E9. It labels the relation a cold-star result and records Klein 1949 as source context. Its proof is internally consistent in that domain. The correspondence table explicitly lists “hot or mixed matter” as outside E9b. The finite-T extension here adds Euler/Gibbs–Duhem and Tolman/Klein equilibrium assumptions; it does not contradict the cold source, and it does not support a universal clock interpretation of chemical potential.

The pinned time-matters `D3-001.md` is a conformal-cycle / rate-scaling proposal and contains no hydrostatic, Gibbs–Duhem, Tolman, or Klein equilibrium derivation. It therefore neither supplies nor tests these thermodynamic premises. Its status remains that of its own model. No source was used to promote it to evidence here.

Targeted literature screen (2026-12-21): Klein, “On the Thermodynamical Equilibrium of Fluids in Gravitational Fields,” *Rev. Mod. Phys.* 21, 531 (1949), DOI 10.1103/RevModPhys.21.531, states both Tolman `T sqrt(g00)=const` and chemical-potential `mu sqrt(g00)=const` conditions for a fluid at rest in a static field. This supports those as equilibrium conditions, not as consequences of hydrostatics without equilibrium. The local derivation above makes the assumptions visible. Literature priority/novelty is not claimed.

## Domains, boundaries and controls

Require `N>0` (no horizon in the region), `eps+P>0`, `n>0`, finite differentiable thermodynamic fields, and a connected equilibrium region. Logarithms need `T>0` and `mu>0`; if a chemical potential is zero or changes sign, use the undivided differential identity and do not claim a logarithmic constant. At a phase boundary, apply the relation on each equilibrium phase and require the appropriate interface equilibrium conditions before matching constants. At a vacuum boundary, the matter identity stops; continue N from geometry, not from nonexistent `eps+P`.

`thermo_check.py` verifies the finite-T algebra symbolically, the cold limit, units, a numerical hydrostatic profile, and the nonequilibrium countermodel. Controls are normalized and use 50-digit arithmetic; numerical tolerance is 1e-8. Scientific acceptance and the interpretation of N as any particular clock remain separate.
