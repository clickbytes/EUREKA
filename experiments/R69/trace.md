# R69 · Trace and spread transformations (T01–T02)

Frozen plan `experiments/R69/PLAN.md` at `ee88ef58f10158777a5cef864ecf7eb1f474c8b5`; execution checkout matches. Pinned inputs: SPECIAL-THEORY-OF-OBJECTIVITY (STO) `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/moving-calorimeter.md` and `docs/correspondence.md`; SEED `04680c8c23ed664c83dd51f4ec4219f6e90e0322`, `docs/dispersion-control.md`. Source statuses are retained below. This branch changes only `experiments/R69/trace.md` and `trace_check.py`; no commits.

## T01 · Corrected centroid clock from STO finite-time E6

### Source equation and transformation

STO's moving-calorimeter note defines energy density `e=T⁰⁰`, momentum density `gᵢ=T⁰ⁱ/c`, total energy `E`, momentum `P`, energy centroid `X=∫x e d³x/E`, and `V=dX/dt=c²P/E`. With `x⁰=ct`, signature `(-,+,+,+)`, symmetric conserved stress-energy, finite moments and vanishing weighted boundary flux, the note defines

`G=∫(x−X)·g d³x`, `L=∫(−tr T)d³x`

and derives its source identities

`dG/dt=∫ΣᵢTⁱⁱd³x−V·P`,
`L=E−V·P−dG/dt=Mc²/γ_V−dG/dt`.

For the isolated whole, `E,P` are conserved, so `V` and `γ_V` are constant. Integrate the second identity on `[t₁,t₂]` and rearrange, without dropping the virial/cross-moment endpoint term:

`∫ₜ₁ᵗ₂ L dt + G₂−G₁ = Mc² (t₂−t₁)/γ_V`.

The centroid is an inertial worldline, with proper time `Δτ_X=Δt/γ_V`; therefore the corrected identity is

`(∫Ldt+G₂−G₁)/(Mc²)=Δτ_X`.

For arbitrary signed density use the centered second moment I = ∫e|r|² d³x/E directly. Its derivative is 2c²G/E by continuity. The radius interpretation below assumes e≥0 and R>0, with causal flux (including zero flux in vacuum) when expressed through u. See [R204/F03](../R204/F03.md). Now use STO's energy-weighted spread definitions. Let `⟨·⟩=E⁻¹∫e(·)d³x`, `r=x−X`, `R²=⟨|r|²⟩`, and local energy-flow velocity `u=c²g/e` where `e>0`. From energy continuity and `⟨r⟩=0`, the source states `R Rdot=⟨r·(u−V)⟩=c²G/E`. Since `E=γ_V Mc²`, eliminate `G` exactly:

`G/(Mc²)=γ_V R Rdot/c²`.

Thus the fully transformed correction is

`∫Ldt/(Mc²) + [γ_V R₂ Rdot₂−γ_V R₁ Rdot₁]/c² = Δt/γ_V = Δτ_X`.

Dimensions: `L` is energy, so `∫Ldt/(Mc²)` is seconds; `R Rdot/c²` is seconds; `γ_V` is dimensionless. The endpoint correction is observable only if the energy density profile is measured over time well enough to estimate endpoint `R` and `Rdot`; `G` can instead be measured from the momentum-density moment. The raw integrated trace alone is not the centroid proper time unless `G₂=G₁`. A finite radius bound is distinct: STO gives `|∫Ldt/(Mc²)−Δt/γ_V|≤(R₁+R₂)/c` under its causal-flux assumptions.

### Isolation contradiction and status

An isolated system has constant total four-momentum and hence inertial energy centroid (`V=c²P/E` constant). It cannot represent an externally accelerated point-particle trajectory with changing `V` while retaining the same isolated boundary assumptions. If the apparatus exchanges force/momentum with an environment, boundary flux and stress terms must be included; the isolated E6 equation cannot simply be reused. This is a scope obstruction, not a contradiction in the derived identity.

The STO moving-calorimeter document labels itself a research note that checks finite-time E6 scope and does not promote a new proposition; its general clock interpretation remains open. `correspondence.md` calls E6 proved classically for stationary closed systems (with stated additional bounds for particular quantum cases), while explicitly listing nonstationary systems as open. T01 is therefore a conditional classical continuum identity, not a claim that arbitrary trace integrals are physical clock readings.

## T02 · Exact slack in the STO spread inequality

Assume STO's `e≥0`, causal energy flow `|u|≤c`, finite second moment and `R>0`. The centroid condition gives `⟨u⟩=V`. Define `q=u−V`; then `⟨q⟩=0`, `R Rdot=⟨r·q⟩`, and `⟨|r|²⟩=R²`. Expand the nonnegative square:

`⟨|q−(Rdot/R)r|²⟩`
`=⟨|q|²⟩−2(Rdot/R)⟨r·q⟩+(Rdot²/R²)⟨|r|²⟩`
`=⟨|u−V|²⟩−Rdot²`.

Also, by `⟨u⟩=V`, `⟨|u−V|²⟩=⟨|u|²⟩−|V|²`. Add the local flux deficit `⟨c²−|u|²⟩` to obtain the exact residual identity

`c²−|V|²−Rdot² = ⟨c²−|u|²⟩ + ⟨|u−V−(Rdot/R)(x−X)|²⟩ ≥ 0`.

This is the STO spread bound with its full slack resolved into (i) non-null local flux and (ii) failure of the velocity fluctuation to be a purely radial homologous expansion/contraction. Both terms have units m²/s². Equality requires both terms vanish almost everywhere with respect to energy weight: `|u|=c` and `u−V=(Rdot/R)(x−X)`. Energy-zero regions do not affect these weighted conditions. These are strong flux/geometric conditions, not a clock calibration.

### Contradiction check against the SEED norm

SEED's `docs/dispersion-control.md` starts from a separate postulate `β²+g²=1` for the homogeneous Hamiltonian response `β=f′`, `g=f−zf′`; only after that postulate does it derive the relativistic dispersion relation. SEED explicitly says the postulate is the crucial physical input and separately states that the STO spread inequality does not supply it: `R` is an energy-weighted radius, distinct from internal phase. Replacing the inequality with equality or identifying `Rdot` with the phase would need independent justification. Its negative control `f=1+ln cosh z` has `β²+g²≈1.08692` at `z=2`, while meeting the listed low-z and limiting-speed premises. Thus the STO inequality cannot be used as SEED's equality premise: they concern different observables and have different logical strength.

A direct counterexample to identifying `Rdot` with a clock derivative is a symmetric two-stream distribution at positions `x=±R`, with equal energy weights, `V=0`, and local velocities `u=±0.4c` aligned with positions. It has `Rdot=0.4c`, but the energy-centroid proper-time rate is `dτ_X/dt=1`. All flow is causal; the residual identity gives slack `1−0.4²=0.84` in units `c²`, entirely local flux deficit, while the geometric residual is zero. Another limiting case, equal opposite null streams, has `Rdot=c` and centroid rate 1; it saturates the spread bound while still not representing a clock derivative. Hence neither equality nor inequality permits the proposed identification.

SEED marks the dispersion example exploratory, developed after its motivating question, not a blind prediction; it makes no empirical Lorentz-invariance claim. The STO bound and the SEED norm remain distinct conditional claims. No physical clock coupling is inferred here.

## Controls and run record

`trace_check.py` implements the weighted identities independently at 50 decimal digits with exact decimal inputs. It checks: null homologous equality; a causal unequal-stream case; a four-point case with nonzero geometric residual; and the `V=0`, `Rdot=0.4c`, `dτ_X/dt=1` counterexample. These are discrete kinematic controls, not smooth stress-energy solutions; analytical derivations above carry the continuum result.

Command: `.venv/bin/python experiments/R69/trace_check.py`

Complete output:

```text
PASS exact slack identity: homologous null streams
PASS exact slack identity: timelike unequal streams
PASS nonzero spread-residual case
PASS dR/dt != centroid clock rate counterexample
null: lhs, deficit, residual, Rdot, R = 0.0 0.0 0.0 1.0 1.0
unequal: lhs, deficit, residual, Rdot, R = 0.8 0.8 0.0 -0.4 1.0
four-point: lhs, deficit, residual, Rdot, R = 0.935 0.87 0.065 0.0 1.0
clock counterexample: V, dRdt, dtaudt = 0 0.4 1.0
```

Residual identities in all controls are below `1e-45` in normalized units, stronger than the plan's `1e-8` tolerance. A coordinator review found that the first written coefficient `Rdot/R²` was dimensionally wrong: it made the vector inside the norm have inconsistent units and was invisible in controls with `R=1`. It was corrected to `Rdot/R`; a new `R=2` control was added and rerun. Source hypotheses are carried conditionally; empirical validation and priority are open.
