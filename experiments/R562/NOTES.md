# R562 · Local-span comparison of one and two regular matter-era modes

E-519 · Session 75 · 26 December 2026 · Conditional analytical result. Executed from EUREKA commit `f8aee60aead5e69567b57982bde467b45ae1ccef`; plan committed there. Inputs: R511 source context `3951ac19d2d22c899bab311dbb90b50f525e0a7d`, R512 at the same context, R513 source context `81a66e6`, R557 regular-mode derivation `d8c99aa411f282c1d148d13883b245bd46550c8c`; STO is motivation only, pinned `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. No observations or new data.

## Scope and physical units

R511 assumes a homogeneous source-free scalar in cosmological proper time, (H=2/(3t)), positive constant (omega^2), and a dimensionless calibrated square response with free additive clock zero. R557 gives the regular solution (x(t)=Ksin(omega t)/t). For a single mode the measured dimensionless response can therefore be written

\[
y(t)=b+C\frac{\sin^2(\omega t)}{t^2},\qquad [b]=[y]=1,\quad [C]={\rm s}^2,\quad [t]={\rm s},\quad [\omega]={\rm s}^{-1}.
\]

For two independent incoherently added regular modes, (C_i\ge0),
\[
y_2(t)=b+\sum_{i=1}^2 C_i\frac{\sin^2(\omega_i t)}{t^2}.
\]
The dimensionless cadence coefficients used in R557 are (A_i=C_i/T^2) at (t=jT). The R513 normalization (U_i=N_i/(2\omega_i^2)) is dimensionless when its conditional (N_i\) has units s(^{-2}); identifying (C_i) with (U_i t_*^2) would require an additional local normalization assumption and is not made here.

Let (t_*>0) denote the proper-time epoch assigned to “today” by a specified cosmological clock, without asserting a numerical age or calibrating the clock from a positive initial time. A local record is (t=t_*+\delta), −L\le\delta\le L, with (0<L<t_*). For the illustrative R513 cadence spacings (T=10\) or (40\) Julian years, (L=2T) covers four centered samples (\delta/T\in\{-3/2,-1/2,1/2,3/2\}) (30-year sample span); alternatively, any exposure or cadence convention must be stated separately. Positivity holds throughout the interval because (t_*>L). This is a local-span parameterization, not a cosmological-age estimate.

R513 uses (\hbar=6.582119569\times10^{-16}\,\mathrm{eV\,s}), one Julian year (=31557600\,\mathrm{s}), and illustrative masses (7.4\times10^{-30}\) and (5.08\times10^{-29}\,\mathrm{eV}), conditionally converted by (\omega=m/\hbar). The corresponding angular frequencies are approximately (1.124\times10^{-14}\) and (7.717\times10^{-14}\,\mathrm{s}^{-1}); at (T=10\) years, (p=\omega T\) is approximately (3.55\times10^{-6}) and (2.44\times10^{-5}), and at 40 years four times these values. These are conditional scale labels, not measured masses or a measured frequency band. R513’s (N) is a conditional kinetic scenario and does not provide a positive lower bound on (C_i) or (U_i).

## Five linked targets

**BG1 — matter-era solution and units.** Substitution of (x=K\sin(\omega t)/t) into (x''+2x'/t+\omega^2x=0) cancels the (t^{-2}\) and (t^{-3}\) terms, leaving zero. Since (\sin(\omega t)/t\to\omega) as (t\to0^+\), this is the regular branch. Squaring gives the record above; the coefficient (C) must carry time squared. The equation and response remain conditional on R511’s physical premises.

**BG2 — local one-square versus two active modes.** Define (q_\omega(t)=\sin^2(\omega t)/t^2\). The two-mode record differs from a proposed one-mode record by
\[
R(t)=(b_2-b_1)+C_1q_{\omega_1}(t)+C_2q_{\omega_2}(t)-Cq_{\Omega}(t).
\]
All terms are dimensionless. Distinct positive (\omega_1,\omega_2\) and positive (C_1,C_2\) are “two active modes”; no phase or cross term is introduced because the R557 premise is incoherent addition of squares. A useful exact centered-interval bound follows from Taylor’s theorem: after choosing the free constant to match at (t_*\), and a one-mode coefficient/frequency only if independently allowed, curvature controls the leading symmetric residual. For any twice differentiable residual with (R(t_*)=R'(t_*)=0\),
\[
|R(t)|\le \tfrac12\sup_{|s-t_*|\le L}|R''(s)|\,L^2.
\]
Here (R'') has units s(^{-2}), so the bound is dimensionless. It is an upper bound, not a guaranteed detectable difference. Crucially, if the two strengths are scaled by any (\lambda>0\), and the one-mode comparison is scaled likewise, (R\mapsto\lambda R\), so the supremum can be made arbitrarily small. The premises provide no positive strength floor; therefore no positive uniform error tolerance separates the two model classes on this interval.

**BG3 — exact contrast witness and branches.** At (t=T\), choose the R557 positive control (p_1=\pi/6\), (p_2=\pi/3\), (C_2=C_1/9\), (C_1>0\), and compare with a single mode at (p=\pi/6\) with coefficient (C=C_1\), same (b\). Their cadence-scaled contributions are (A/4+A/12=A/3\) and (A/4\), respectively, hence differ by (A/12>0\). This proves the selected one-mode comparator does not reproduce even this reading. It does not prove that every free (\Omega,C,b\) fails on a finite record. At a node (p=n\pi\), a nonzero coefficient can give zero at that cadence; zero-strength and node branches must not be conflated. The exact rational controls and endpoint branches are in `check.py`.

**BG4 — 10- and 40-year local spans.** For either cadence, four centered times remain in the interval (t_*>2T\). R513’s conditional endpoint phases are (p=\omega T\); no positive initial-time baseline is used to infer them. At these small phases, (\sin p\sim p\), but this limit only describes the conditional cadence shape. It does not turn the quoted masses or kinetic normalization into measured inputs. For any finite (t_*>2T\), the response is analytic on the full interval. A finite set of exact readings can reject a specifically fixed comparator, as in BG3, but finite record inequality alone cannot establish empirical resolution; calibration, exposure, correlated errors, and a strength lower bound are absent.

**BG5 — prescribed versus uncertain epoch; obstruction.** If (t_*\) is prescribed, exact functions can be compared on the stated positive interval, and the bound in BG2 applies to a residual whose value and slope have been matched. If the epoch or clock zero is uncertain, (b\) remains a nuisance parameter and a shift in epoch changes both phase and (1/t^2\) envelope. No inference can treat a chosen positive start time as a calibrated clock origin. The sharp uniform claim is obstructed: the model classes have arbitrarily close records as (C_1,C_2\to0^+\), while remaining two-active at every positive scale. Thus a claim of guaranteed separation at nonzero measurement precision is false without an independently justified minimum response. This obstruction is stronger than a point-frequency distinction and does not rely on simulation.

## Limitations

The calculation does not establish a scalar field, the matter-era history at the local epoch, a clock coupling, an experimental sensitivity, or the physical applicability of the R513 kinetic scenario. It does not classify all exact four-reading solutions for a freely fitted one-mode frequency. The exact witness separates only the declared selected comparator. No noise model, finite exposure, or empirical mass inference is supplied. No novelty or scientific acceptance claim is made.

Reproduce: `.venv/bin/python -B experiments/R562/check.py`.
