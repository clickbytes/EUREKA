# R531 · Window averaging of a local oscillator

E-488 · 2026-12-26 · execution of the frozen five-target plan. This is an exact harmonic calculation and an illustrative scale comparison, not a reconstruction of any historical clock window.

## Model and units

Use one dimensionless log ratio y in co-located proper time t. In the undamped constant-frequency limit of R511, let

\[
y(t)=y_*+U\cos^2(\omega t+\psi),\qquad U>0,\quad \omega>0.
\]

Here U and y are dimensionless, ω has units of inverse time, the phase ψ is arbitrary, and the kinetic/curvature benchmark is N=2ω²U with units of inverse time squared. No exposure or clock response is built into U. A rate kernel w(t) is nonnegative, normalized by ∫w(t)dt=1, and has units of inverse time. The exact transfer identity needs only normalization; the moment bounds below additionally assume finite m₁ and m₂.

## AC1 · Sharp instantaneous derivative and curvature

Writing Θ=2(ωt+ψ),

\[
D=\dot y=-U\omega\sin\Theta,\qquad C_y=\ddot y=-2U\omega^2\cos\Theta.
\]

Thus the sharp phase-uniform bounds are |D|≤Uω=N/(2ω) and |C_y|≤2Uω²=N. Both are attained, at different phases. The exact ellipse

\[
\left(\frac{D}{U\omega}\right)^2+\left(\frac{C_y}{N}\right)^2=1
\]

shows that the two extrema cannot occur together. At U=0 or ω=0 the signal is constant and both derivatives vanish; the N-based slope expression requires ω>0.

## AC2 · One normalized rate kernel versus the instantaneous slope

Choose a reference epoch t₀, let τ=t−t₀, and define the first two signed moments m₁=∫wτdt and m₂=∫wτ²dt. The exact complex transfer is

\[
H_w=\int w(t)e^{2i\omega\tau}dt,
\quad \bar D_w=\int wDdt=-U\omega\,\mathrm{Im}(e^{i\Theta_0}H_w),
\quad D_0=-U\omega\,\mathrm{Im}(e^{i\Theta_0}),
\]

where Θ₀=2(ωt₀+ψ). Therefore the exact worst-phase slope bias is

\[
\sup_{\Theta_0}|\bar D_w-D_0|=U\omega|H_w-1|.
\]

The Taylor remainder bound |e^{ix}−1−ix|≤x²/2 gives

\[
H_w=1+2i\omega m_1+\rho,\quad |\rho|\le2\omega^2m_2,
\quad |\bar D_w-D_0|\le2U\omega^2|m_1|+2U\omega^3m_2.
\]

More precisely, \(\bar D_w-D_0=C_y(t_0)m_1+R\), with |R|≤2Uω³m₂ because |d²D/dt²|≤4Uω³. The first-moment term is the signed local-curvature contribution. For a kernel symmetric about t₀, m₁=0 and H_w is real, so the exact worst-phase bias is Uω(1−H_w), bounded by 2Uω³m₂ using 1−cos x≤x²/2. If H_w=1 the bias vanishes; the formulas also vanish for U=0 or ω=0.

## AC3 · Exact comparison of two windows

For two normalized rate kernels w₁,w₂ with transfer factors H₁,H₂, their averaged slopes differ by

\[
\bar D_1-\bar D_2=-U\omega\,\mathrm{Im}[e^{i\Theta_0}(H_1-H_2)],
\qquad \sup_{\Theta_0}|\bar D_1-\bar D_2|=U\omega|H_1-H_2|.
\]

This is phase-free as an upper envelope and is attained by a suitable phase. For rectangular top-hat windows of equal length L centered at c₁ and c₂,

\[
H_j=e^{2i\omega(c_j-t_0)}\,\mathrm{sinc}(\omega L),\qquad
|H_1-H_2|=2|\mathrm{sinc}(\omega L)\sin(\omega\Delta)|,
\]

where Δ=c₂−c₁ and sinc q=sin(q)/q with sinc 0=1. The transfer difference is zero if sinc(ωL)=0 or sin(ωΔ)=0. For two idealized lengths L₁,L₂, the general expression is |sinc(ωL₁)e^{2iω(c₁−t₀)}−sinc(ωL₂)e^{2iω(c₂−t₀)}|. This compares the same oscillator and response under matched proper-time conventions; it does not license treating distinct historical measurements as simultaneous.

## AC4 · Ten-year scale at the R511 reference masses

For a concrete scale comparison, use R511’s N=6H₀²Ωₘx with H₀=67.4/(977.8×10⁹) yr⁻¹, Ωₘ=0.315, x=0.0085, hence N=7.63309130105×10⁻²³ yr⁻². Convert mass to angular frequency by ω=m(31557600 s/yr)/(6.582119569×10⁻¹⁶ eV·s). The declared windows are (i) one centered 10-year top-hat versus its center slope and (ii) two 10-year top-hats whose centers are 10 years apart. The exact worst-phase envelopes are

\[
B_{center}=\frac{N}{2\omega}[1-\mathrm{sinc}(10\omega)],\qquad
B_{pair}=\frac{N}{\omega}|\mathrm{sinc}(10\omega)\sin(10\omega)|.
\]

The subtractions 1−sinc(q) were evaluated by a high-precision series, not cancellation-prone floating-point subtraction.

| m (eV) | ω (yr⁻¹) | U=N/(2ω²) | center-window bias (yr⁻¹) | as fraction of N5 | two-window bias (yr⁻¹) | as fraction of N5 |
|---:|---:|---:|---:|---:|---:|---:|
| 7.4×10⁻³⁰ | 3.54788814685×10⁻⁷ | 3.03200995176×10⁻¹⁰ | 2.25677951257×10⁻²⁸ | 2.16998030×10⁻¹² | 7.63309130102×10⁻²² | 7.33951087×10⁻⁶ |
| 5.08×10⁻²⁹ | 2.43557726838×10⁻⁶ | 6.43378638471×10⁻¹² | 1.54924863831×10⁻²⁷ | 1.48966215×10⁻¹¹ | 7.63309129954×10⁻²² | 7.33951086×10⁻⁶ |

N5=1.04×10⁻¹⁶ yr⁻¹ is the archived drift comparison. The first column of bias is the worst phase difference between a centered average and its center value; a symmetric window at a zero-slope phase has zero bias. The second is the worst phase difference between separated window averages. Both are below N5 in this illustrative oscillator, but neither number is a measured exposure correction. In the short-window limit the center bias is NωL²/12 while the separated-window bias for Δ=L is NΔ to leading order.

## AC5 · Relative error and unknown alpha curvature

A small absolute bias need not give a finite relative error. Take one top-hat of length L centered at t₀+Δ, with t₀ used for the instantaneous comparison. Its transfer is H=sinc(ωL)e^{2iωΔ}. At phase Θ₀=0, D₀=0 but

\[
\bar D-D_0=-U\omega\,\mathrm{sinc}(\omega L)\sin(2\omega\Delta),
\]

which is nonzero for generic Δ. The absolute bias can be arbitrarily small as Δ→0; the relative error is undefined at D₀=0 and diverges along phases with D₀→0 while the fixed-window bias remains nonzero.

An uncalibrated alpha response is a separate obstruction. If the measured log ratio is Y=ku+Aαℓ(t), where ℓ=ln α is dimensionless and Aα is a dimensionless unknown or unbounded response, the slope includes Aαℓ̇. For the smooth witness ℓ(t)=ℓ₀+qαt²/2, qα has units time⁻². Two symmetric equal windows centered at c₁,c₂ have alpha-slope difference Aαqα(c₂−c₁), which has units time⁻¹. With no bound or independent measurement for Aαqα, that difference can mimic any oscillator window bias. The harmonic transfer calculation constrains only the specified component ku; it cannot assign a measured bias to u while alpha curvature is unrestricted.

Reproduce with `.venv/bin/python -B experiments/R531/check.py`. The checker verifies the exact transfer identities and evaluates the small biases stably; it performs no fit, phase scan, or simulation.
