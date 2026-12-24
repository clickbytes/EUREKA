"""R272 status of every used law and symmetry in four explicit models.

H holds (reason given), F fails (reason), X not expressible (the model has no such object),
S not shown. Only H counts. Notes F03.md defines the models and the reading rule.
"""

# ---- M1: flat sector world (Minkowski, c = 1, disjoint sectors) ----
M1 = [
 ("H", "Poincare invariance of every sector", "REL ISO HOM FIN BOO ONE CTX CTV"),
 ("H", "every sector has an action with conserved energy and momentum; local field equations", "ACT CON LOC"),
 ("H", "one action per sector includes its interactions (Higgs sector H)", "WHL"),
 ("H", "every sector has non-negative energy and a positive inner product", "BND PSN"),
 ("H", "spacetime is 3+1 and every species uses eta with constant masses and couplings", "DIM MET BLK RAT ALP"),
 ("H", "the free actions of the fields have first derivatives only", "FST"),
 ("H", "free Maxwell light: massless, on the cone, scale free, analytic, a vector, finite speed", "LGT SCL ANA VEF FSL"),
 ("H", "free light modes: oscillator algebra, H = sum of omega(N+1/2) with the zero subtracted", "AEQ EGN QNT OSP NOO EJO"),
 ("H", "massive particle wave of positive energy on a line (Newton-Wigner), p = lambda k", "WAV SHW BOR FLO SPC QKE KRE"),
 ("H", "unitary translation- and rotation-invariant evolution of that wave; linear", "NRM TRV GRP TRA ROT CLN PRJ"),
 ("H", "free Dirac field: first order, psi-dagger-psi conserved, antiparticles", "NDF XCL LBC IDP"),
 ("H", "judged: every start is allowed for Dirac, and for Maxwell only in transverse variables", "EVF"),
 ("H", "argued: every particle is a quantum of a free field; fields (anti)commute at spacelike separation", "LFC CRE CHG"),
 ("H", "abelian Higgs sector: minimal coupling, gauge identity, massive mediator", "MCP IDN"),
 ("H", "all charges are whole multiples of one step", "CHS"),
 ("H", "the only other mediator is massive; no massless field acts on matter", "ONF"),
 ("H", "finite quantum systems with projective measurements and the trace rule", "SVO NOS CND CRT OUT POS PIN"),
 ("H", "finite unitary motion with a real Hamiltonian: reversible, count preserving", "MES REV RVS"),
 ("H", "Gibbs state of a finite system; all unitaries are allowed", "CPS EQW"),
 ("H", "judged: operations come from outside the model, so charge and parity rules do not limit them", "ALU"),
 ("H", "a finite spin system: smooth free energy in the field", "LFE"),
 ("H", "finite family of Hamiltonians with a unique ground state", "GDC"),
 ("H", "relativistic perfect fluid: exact local balance in every frame; flux local, smooth, mirror even", "EAF EBL"),
 ("S", "a perfect fluid has no gradient fluxes, so it has nothing these speak of", "INS AGR GIL MIR"),
 ("H", "relativistic elastic solid: stress is a smooth function of first gradients", "DFS FGR"),
 ("H", "retarded response of the solid to an applied field", "CAU"),
 ("H", "complex field with a U(1) Mexican-hat potential: exact continuous symmetry, local forces, inertia", "CSY SYM SHR INR"),
 ("H", "that field is single valued; its current vanishes only at zero phase gradient", "SGV ONZ NBO"),
 ("S", "a body in vacuum that couples to nothing makes no excitation, so there is nothing to speak of", "SPE"),
 ("F", "the free particle is Lorentzian; it is not Galilean", "DEN GBO NWT"),
 ("F", "no compressible relativistic flow obeys div u = 0 or coefficient one in every frame", "INC ADV"),
 ("F", "other fields are present, so light is not the only field", "VEC"),
 ("F", "the Higgs sector contains forces, among them a one-form coupling", "NOF"),
 ("F", "sound in the solid and fluid has speed below c, so not every free wave is relativistic", "REW"),
 ("F", "the fixed metric eta is a background", "NBG"),
 ("F", "the quantum systems violate factorization at fixed state", "OIN"),
 ("X", "no gravity in M1", "ATT MTO MIN ORD DIV SRE TOR TEQ EIV AMS GIT SLF CNH PFF GSM"),
 ("X", "no gravitational flux, static source or horizon", "FLX ALG SRC FFX SSP QFD MGE HEN"),
 ("X", "no interacting quantum theory is constructed here, so no transfer event", "CNT PHM"),
 ("X", "no radiating source, position-only pull, comoving matter or Coulomb atom", "ONR XPO IEO RSA"),
 ("S", "no standard-model quantum theory is constructed here", "GFL ANM LMT NRN"),
 ("S", "no open stochastic dynamics, entropy production or phase transition is built", "GEN SLL"),
]

# ---- M2: general relativity with a perfect fluid and a free Maxwell field ----
M2 = [
 ("H", "Einstein-Maxwell-fluid action, local field equations, Lambda = 0", "ACT LOC MTO ORD DIV SRE TOR TEQ EIV AMS MIN NBG"),
 ("H", "one metric; couplings and rest masses constant", "DIM MET BLK ONE CNH RAT ALP WHL"),
 ("H", "local light cone; massless light on it", "FIN LGT FSL VEF SCL ANA"),
 ("H", "massless symmetric tensor with diffeomorphism symmetry, consistent classically", "GIT SLF"),
 ("H", "positive coupling; geodesic motion of test bodies; neutral matter", "ATT PFF ONF"),
 ("H", "fluid particles as free test waves or particles in the local frame", "FST"),
 ("H", "expanding homogeneous solution with the same fluid", "IEO EBL"),
 ("H", "perfect fluid: smooth local fluxes, mirror even; hyperbolic so response is causal", "CAU"),
 ("S", "a perfect fluid has no gradient fluxes", "INS AGR MIR"),
 ("F", "no global inertial frames in a generic solution", "REL ISO HOM BOO CTX CTV CON EAF"),
 ("F", "pressure is a force; a one-form field is present", "NOF VEC"),
 ("F", "not Galilean, not incompressible", "DEN GBO INC ADV NWT GIL"),
 ("X", "no quantum object", "QNT CNT SPC WAV SHW BOR FLO MES REV GRP TRA ROT NRM TRV PRJ SVO NOS CND CRT OUT EQW RSA KRE QKE XCL OSP NOO EJO CLN REW EVF NDF IDP LBC PSN LFC CRE QFD POS PIN OIN EGN AEQ CPS ALU RVS GFL ANM LMT NRN"),
 ("X", "no source, gauge-charged matter, medium or thermal state of the stated kind", "IDN MCP CHG CHS PHM FLX ALG SRC FFX SSP ONR XPO SPE SHR INR CSY SYM SGV ONZ NBO GDC LFE DFS FGR SLL GEN HEN"),
 ("S", "energy bound and black-hole statements rest on theorems not opened", "BND GSM MGE"),
]

# ---- M3: a finite quantum system in a thermal state ----
M3 = [
 ("H", "finite unitary motion with a real Hamiltonian", "MES REV RVS GRP TRV NRM"),
 ("H", "it is the Schroedinger action of the finite system; energy = hbar times generator", "ACT EGN"),
 ("H", "finite spectrum", "BND PSN"),
 ("H", "projective measurements and the trace rule", "SVO NOS CND CRT OUT POS PIN"),
 ("H", "Gibbs state; all unitaries allowed", "CPS ALU EQW"),
 ("H", "a finite sum of exponentials: smooth free energy; unique ground state for all settings", "LFE GDC"),
 ("F", "entangled states violate factorization at fixed state", "OIN"),
 ("X", "no space, field, gravity or medium", "REL ISO HOM FIN BOO ONE FST CON QNT CNT SPC MET RAT NOF WAV SHW BOR DIM LOC VEC SCL ANA FLX ALG SRC PFF ATT MTO NBG ORD DIV SRE TOR LGT ALP WHL CTX CTV PHM MIN TRA ROT DEN PRJ GBO GIT CNH SLF BLK ONF RSA KRE FFX SSP TEQ IDP LBC IDN OSP NOO EJO CLN REW EVF NDF MCP QFD EIV MGE GSM HEN IEO EBL AMS GEN EAF INS AGR GIL MIR SLL GFL ANM LMT NRN SGV ONZ NBO CHS QKE XCL DFS FGR CAU CSY SYM SHR INR LFC CRE CHG INC ADV FLO ONR XPO NWT SPE AEQ VEF FSL"),
]

# ---- M4: Galilean sector world (absolute time) ----
M4 = [
 ("H", "Galilean invariance of every sector, K = 0 shared", "REL ISO HOM ONE BOO CTX CTV"),
 ("H", "actions with conserved energy and momentum where sectors are conservative; local field equations", "CON LOC WHL"),
 ("H", "positive inner product", "PSN"),
 ("H", "three dimensions, constant parameters", "DIM ALP RAT"),
 ("H", "Newtonian gravity and point bodies", "FST NWT XPO FLX ALG SRC PFF ATT"),
 ("H", "Schroedinger wave of a free particle", "WAV SHW BOR FLO SPC QNT QKE NRM TRV GRP TRA ROT PRJ CLN DEN GBO"),
 ("H", "Navier-Stokes-Fourier fluid, incompressible case included", "INC ADV INS AGR SLL EAF GIL MIR"),
 ("H", "Galilean superfluid field and solid", "DFS FGR CSY SYM INR SGV ONZ NBO CAU"),
 ("H", "finite quantum and thermal systems", "SVO NOS CND CRT OUT POS PIN MES REV RVS EQW CPS ALU GDC EGN"),
 ("H", "fixed charges in steps; wave quantization of a free matter field", "CHS CHG IDP"),
 ("F", "no finite invariant speed", "FIN FSL LGT VEF SCL ANA"),
 ("F", "absolute time and Euclidean space are a background", "NBG"),
 ("F", "dissipative fluid and measurement rules have no action", "ACT"),
 ("F", "a point mass has unbounded Newtonian binding energy", "BND"),
 ("F", "gravity has long range", "SHR ONF NOF"),
 ("F", "entangled states violate factorization", "OIN"),
 ("X", "no relativistic object, metric dynamics or gauge field", "VEC MET MTO ORD DIV SRE TOR MIN GIT CNH SLF BLK TEQ EIV AMS GSM MGE HEN QFD IEO EBL MCP IDN LBC LFC CRE REW EVF NDF KRE XCL RSA FFX SSP PHM CNT OSP NOO EJO AEQ ONR"),
 ("S", "not built", "GEN LFE SPE GFL ANM LMT NRN"),
]
MODELS = {"M1": M1, "M2": M2, "M3": M3, "M4": M4}


def table(name):
    out = {}
    for status, reason, keys in MODELS[name]:
        for k in keys.split():
            assert k not in out, (name, k)
            out[k] = (status, reason)
    return out


def held(name):
    return {k for k, (s, _) in table(name).items() if s == "H"}
