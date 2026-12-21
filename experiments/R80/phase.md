# R80 · Compton phase, cycles and entropy cutoff (T01, T04)

Frozen plan `experiments/R80/PLAN.md` at `422bccb4acefbf074e81780d7381fec0f0bc4acc`; execution checkout matches. Pinned STO input `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `proofs/correspondence.py` E3/E5/E5b/E5c and `docs/correspondence.md`. Only `experiments/R80/phase.md` and `phase_check.py` changed; no commits.

## T01 · Exact angular phase versus cycles

For a constant rest mass `m`, STO E3 defines the accumulated Compton phase by
`Φ=mc²τ/ħ`, so `τ=Φħ/(mc²)`. Since `ħ=h/(2π)`, one full `2π` phase cycle has proper-time period
`T_C=h/(mc²)`.
Thus the number of cycles is
`N_C=τ/T_C=mc²τ/h=Φ/(2π)`.
All three expressions are dimensionless counts except `T_C`, which is seconds. `Φ` is an angular phase in radians; `N_C` counts full revolutions. This exact factor is not optional.

For variable mass history `M(t)>0`, the analogous accumulated angular Compton phase and cycles are
`Φ=∫M(t)c²dt/ħ`,
`N_C=∫M(t)c²dt/h=Φ/(2π)`.
The instantaneous Compton period is `h/[M(t)c²]`. This is a conversion of the source's phase integral and does not assert that a black hole is an operational clock.

**Source terminology discrepancy.** In E3 and the correspondence summary, STO explicitly defines “one tick” as `h/(mc²)` (one full cycle). But E5 computes `Φ=∫Mc²dt/ħ` and labels the result “lifetime in its own Compton ticks,” reporting `3840π(M₀/m_Pl)^4`. With E3's tick definition, the cycle count is instead
`N_C=Φ/(2π)=1920(M₀/m_Pl)^4`.
The factor `2π` is a terminology/conversion mismatch between the displayed angular phase and full-cycle ticks, not an algebra failure in the integrated mass-loss solution. To preserve the native result while removing ambiguity, this report calls the E5 integral `Φ` (radians) and divides by `2π` when reporting cycles.

## T04 · Finite evaporation cutoff and entropy normalization

Use the imported mass-loss law with a positive constant dimensionless emission coefficient `g`:
`dM/dt=−g ħc⁴/(G²M²)`.
Starting at `M₀` and stopping at a finite semiclassical cutoff `M_f>0`, direct integration gives the elapsed time
`Δt=G²(M₀³−M_f³)/(3għc⁴)`.
Integrating phase with `M(t)` as the rate weight yields

`Φ=(1/ħ)∫M c²dt=(M₀⁴−M_f⁴)/[4g m_Pl⁴]`,
`N_C=Φ/(2π)=(M₀⁴−M_f⁴)/[8πg m_Pl⁴]`,
where `m_Pl=sqrt(ħc/G)`. As `M_f→0`, the formulas have finite limits under the assumed law; the final small-mass regime remains outside the physical guarantee of this semiclassical model. Keeping `M_f>0` avoids relying on that endpoint.

For Schwarzschild Bekenstein–Hawking entropy, write the dimensionless entropy `s=S/k_B`, not dimensional `S`:
`s(M)=c³A/(4Għ)=4π(M/m_Pl)²`.
Then the cutoff relations are
`Φ=(s₀²−s_f²)/(64π²g)` radians,
`N_C=(s₀²−s_f²)/(128π³g)` cycles.
At zero cutoff this reduces to STO E5c's displayed `Φ=s²/(64π²g)` and its photon-only substitution `Φ=240s²/π`. The cycle count for that same photon-only case is `N_C=120s²/π²`.

If the coefficient varies with mass but is known only to obey `0<g_min≤g(M)≤g_max`, the same integral gives rigorous phase bounds
`(M₀⁴−M_f⁴)/(4g_maxm_Pl⁴) ≤ Φ ≤ (M₀⁴−M_f⁴)/(4g_minm_Pl⁴)`;
divide by `2π` for cycles. A mass-dependent coefficient does not in general preserve the single-constant-`g` formula. STO E5b itself notes thresholds/new species can modify the power behavior and leaves them untreated; the bounded interval is a conditional enclosure, not a source claim.

### Native source status and limits

STO E3 records proper time as accumulated Compton phase for classical point matter. E5 is **proved given the imported photon-only Hawking loss law**, with greybody factors omitted. E5b proves the same fourth-power phase scaling for a constant `g`; E5c uses imported Bekenstein–Hawking entropy, states the entropy-squared relation, and says its microscopic origin remains open. None of these source statuses establish an actual operational black-hole clock or remove uncertainty in the semiclassical endpoint.

## SI and exact controls

`phase_check.py` uses 50-digit mpmath with SI `c`, `h`, `ħ`, `G` and `k_B`. It checks E3 for a one-kilogram mass over one second, E5 with a nonzero cutoff, E5c entropy normalization, and a bounded variable-`g(M)` example.

Command: `.venv/bin/python experiments/R80/phase_check.py`

```text
PASS exact angular-phase to cycle conversion
PASS E5 cutoff lifetime and entropy normalization
PASS bounded variable-g phase interval
one-second one-kg phase, cycles, tick[s] = 8.52246536175101571e+50 1.3563924896521321e+50 7.37249732381270789e-51
M0,Mf,g,t[s] = 1.0e+12 100000000000.0 2.07232998818e-5 8.4030664218e+19
S0/kB,Sf/kB,phase[radians],cycles = 2.6528868297e+40 2.6528868297e+38 5.37595202913e+82 8.55609339261e+81
variable-g phase and bounds = 4.63816998358e+82 4.47996002428e+82 5.37595202913e+82
```

The phase/cycle equality residuals are below `1e−45` relative. The entropy is explicitly normalized by `k_B`, so it is dimensionless; `Φ` and cycles are also dimensionless, while the lifetime and one-tick period are seconds. No observational astronomy update or microscopic-clock claim is made.
