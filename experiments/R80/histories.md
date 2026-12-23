# R80 · T02 variable-emission histories and T05 Hubble-volume record

**Status:** exact integrations of conditional imported laws. The Hawking loss law is semiclassical; the FLRW calculation tracks a time-varying Hubble sphere, not one isolated object.

## T02 · Variable g(M), lifetime and phase

Assume positive black-hole mass and the imported loss law

`dM/dt = -g(M) ħ c⁴/(G² M²)`, with g(M)>0.

For cutoff `0<M_f<M_0`, require an integrable reciprocal 1/g for finite results, as clarified in [R206/F03](../R206/F03.md). Separation of variables gives exact elapsed model time and conditional Compton angular phase

`t_ev = G²/(ħc⁴) integral_(Mf)^M0 M²/g(M) dM`,
`Phi = integral M c² dt/ħ = G²/(ħ²c²) integral_(Mf)^M0 M³/g(M) dM`.

The cycle count is `N_cycles=Phi/(2π)` because `h=2πħ`. Phase is radians, not cycles. If `0<g_min<=g(M)<=g_max` on the closed interval, then

`G²(M0³-Mf³)/(3ħc⁴ g_max) <= t_ev <= G²(M0³-Mf³)/(3ħc⁴ g_min)`,
`G²(M0⁴-Mf⁴)/(4ħ²c² g_max) <= Phi <= G²(M0⁴-Mf⁴)/(4ħ²c² g_min)`.

For constant g these reduce to E5b; with `m_Pl²=ħc/G`, `Phi=(1/(4g))[(M0/m_Pl)^4-(Mf/m_Pl)^4]`. This dimensionless phase has a fourth-power scaling only when g is mass independent (or under a separate scale-invariance condition).

A transparent countermodel is `g(M)=g0(M/Mref)^q` with fixed positive Mref. For `q!=3,4`,

`t_ev = G² Mref^q/(g0 ħc⁴) [M0^(3-q)-Mf^(3-q)]/(3-q)`,
`Phi = G² Mref^q/(g0 ħ²c²) [M0^(4-q)-Mf^(4-q)]/(4-q)`.

At q=3 lifetime has a logarithm; at q=4 phase has a logarithm. For example q=1 and Mf→0 give lifetime ∝M0² and phase ∝M0³, not M0³ and M0⁴. Cutoff-zero limits are finite only for q<3 (lifetime) and q<4 (phase). For q at/above those thresholds the respective integral diverges at zero; unknown endpoint physics cannot be silently discarded. No actual species-threshold function g(M) is claimed here.

## T05 · Integrated Hubble-sphere mass history in flat dust+Lambda FLRW

Assume expanding spatially flat dust+Lambda with positive matter fraction, `a(t0)=1`, no radiation, `Omega_m+Omega_Lambda=1`, and H0 as stated. Then

`H(a)=H0 sqrt(Omega_m a^-3+Omega_Lambda)`,
`M_H(a)=(4π/3)rho_m(c/H)^3 = Omega_m c³/(2G H0) * a^-3/[Omega_m a^-3+Omega_Lambda]^(3/2)`.

The historical integrated mass-time record over the expanding solution from a→0 to a=1 is

`integral M_H dt = Omega_m c³/(2G H0²) integral_0^1 a²/(Omega_m+Omega_Lambda a³)² da`
`= c³/(6G H0²)`.

The simplification uses flatness; the endpoint a=0 integral converges. Multiplying by `c²/ħ` gives the angular phase count `Phi_H=c^5/(6GħH0²)` and dividing by 2π gives actual Compton cycles. C-0002 instead uses the present snapshot times an externally quoted age: `M_H(t0)t0`, so `Phi_snapshot=Omega_m c^5 t0/(2G H0 ħ)`. Their ratio is

`Phi_H/Phi_snapshot = 1/(3 Omega_m H0 t0)`.

If the age itself is taken from this exact flat dust+Lambda model, `H0t0=2/(3sqrt(Omega_Lambda)) asinh(sqrt(Omega_Lambda/Omega_m))`; the ratio is correspondingly exact. The source's stated 13.8 Gyr is retained for direct historical comparison, not replaced by a new cosmological fit.

The Hubble sphere changes its physical boundary with time. The integral sums the mass instantaneously inside each epoch's sphere; it is not accumulated phase along the worldline of a fixed comoving collection of matter. H0 and Omega_m are fixed historical inputs. No isolated system, actual clock, radiation era, or detailed cosmological fit is implied.

## Source conventions and limits

STO E3 defines angular phase by `tau=Phi ħ/(m c²)`. E5/E5b explicitly call the integrated `∫Mc²dt/ħ` a phase/ticks quantity; dimensionally and by `h=2πħ`, it is radians, while cycles are smaller by `2π`. This terminology correction is recorded locally only. Mass-confusion C-0002's `matter_ticks` code uses `M_H c² t0/ħ`, so its stored `1.08e121` is also an angular phase count under the usual Compton frequency convention, despite “ticks” in the claim title. No source artifacts are modified.

## Verification

`histories_check.py` verifies the separated-loss integrals for constant and power-law g, endpoint limits/cutoff divergences, and the FLRW Hubble-mass integral by exact symbolic substitution and 50-digit quadrature. It recomputes C-0002's snapshot value with the pinned constants, computes the integrated value and cycle conversion, and tests the exact dust+Lambda age ratio. Tolerance is 1e-8 for normalized values.
