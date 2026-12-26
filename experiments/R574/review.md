# Independent review · R574 (reviewed at 1a396ba)

## Verdict

The dimensionless normalization and positive-gate jet estimate are internally consistent under BS1–BS4. The symbolic replay passes, but it does not prove the global derivative envelope for the oscillatory carrier; that remains an analytic estimate inherited from R572 plus the rational inequalities encoded in the checker. A signed-transfer extension is too broad as written and should be restricted to a separately justified calibrated positive-gain/log-average law.

## Independent derivation and checks

Let the proper-time clock field be (f_omega(t)=(t_c/t)^2sin^2(omega t)/(2omega^2)), with (f) having units of time squared. (W=omega_+) has units (T^{-1}), so (g=W^2f), (v=W(t-t_c)), (m=omega/W), (u=omega t), and (R=t_c/t) are dimensionless. Then

\[
g=\frac{R^2}{2m^2}\sin^2u,\qquad
\frac{dg}{dv}=\frac{R^2}{m}\left(\frac12\sin2u-\frac{\sin^2u}{u}\right).
\]

The amplitude is (a=B/W^2\ge0), dimensionless if (Bf) is a dimensionless fractional clock shift. (b) is a calibrated log reading and (c) is reading per dimensionless (v); it equals the proper-time log slope divided by (W). This is one fixed frequency normalization across trials, rather than a trial-dependent rescaling.

On (J=[W-2\pi/t_c,W]), the stated assumptions give (u\ge2999), (m\ge1-2\pi/3000>0), and (R^2\le(1-1/600000)^{-2}). The leading second and third derivatives are respectively (\cos(2\omega t_c)) and (-\sin(2\omega t_c)); their phase is fixed at (t_c), not at each gate point. The R572 remainder bounds and support averaging give the coordinate ceilings (g<1, |g'|<1, |g''|<2, |g'''|<3), and each of ((g'',g'''/2)) differs from (e=(\cos2\omega t_c,-\sin2\omega t_c)) by less than (1/50). Since (J) has width (2\pi/t_c), the phase (2\omega t_c) makes exactly one (4\pi) turn. Positive normalized averaging preserves component bounds. For translated log-of-positive-scale gates this requires one fixed relative shape under differentiation; it does not license changing shapes or weights independently by row.

For (\Phi_a(g)=\ln(1+ag)/a), (D=1+ag\ge1),

\[
\Phi_a''=g''/D-a(g')^2/D^2,\quad
\Phi_a'''=g'''/D-3ag'g''/D^2+2a^2(g')^3/D^3.
\]

Thus the two normalized jet coordinates move by at most (3a) and (9a/2+a^2). At (a\le10^{-3}), the total (L^1) deviation from (e) is at most (2/50+3a+9a/2+a^2<1/20); hence the Euclidean deviation is also below (1/20). The formula extends continuously to (a=0). The positive branch is essential: for a negative fractional shift one needs an explicit domain bound (1+ag>0) and a new error estimate.

## Signed normalization issue

BS5's algebra (b\ln(1+ag)/b=a\Phi_a(g)) only rescales a direct log response. It does not establish the preceding log-of-average formula for arbitrary signed (k). In general
\[
k\ln\langle e^{Y/k}\rangle
=b+cv+k\ln\langle e^{cu_0/k}(1+ag(v+u_0))^{1/k}\rangle,
\]
which for (k<0) is not (b+cv+\ln[1+a g_c(v)]) with the positive linear tilt claimed in BS4. Even for (k>0\), the power (1/k) requires a response-specific bound unless (k=1) (or a separately derived equivalent calibration). The check's signed identity is algebraic rescaling of a direct expression and does not check this nonlinear interchange. Narrow the signed-transfer sentence to a proven direct-log normalization, or derive the powered tilted law and its bound. This is the mandatory issue.

## Scope and pins

The pin trail is current for this review: R574's protocol/run records name EUREKA through 60202b0; its BS1 imports R572 after 29c168b; the requested reviewed head is 1a396ba, parent of R575. STO pin 27f8d868ed16cc121bd908dd641cb5859611d6a4 is stated consistently. No stale pin found in these two records. No assertion here upgrades the conditional STO transfer to established physics.

Replay from repository root: `.venv/bin/python -B experiments/R574/check.py` — PASS (all five printed controls). It checks symbolic identities and rational inequalities, not arbitrary TeX, the oscillatory envelope proof, or a physical clock law. No simulations or external inputs were used.
