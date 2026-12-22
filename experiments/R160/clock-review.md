# Independent review · R160-C clock arm

## Verdict

The local fixed-canonical-momentum derivative is correct, conditional on a regular Legendre map. The finite-phase section mixes that derivative with a fixed-velocity path: its displayed integral and endpoint formula are valid only if (r) is held constant along the integration path, but the stated generator is (H_x|_p=-L_x), with (p) held constant. In the R159 model, fixed (p) generally makes (v), and hence (r), vary with (x). This is a material path-condition error. The endpoint alias and local controls survive; the asserted finite phase formula and the claimed endpoint-preserving interior perturbation need qualification.

## Independent fixed-p derivation

Write β=v/c and

\[
L(x,v)=-B(x)-M(x)r(v)+\tfrac12J(x)\beta^2,
\quad r=\sqrt{1-\beta^2},\quad B'=b,\quad M'=1-b.
\]

The canonical momentum is

\[
p=L_v=\frac{v}{c^2}\left(\frac{M}{r}+J\right).
\]

The velocity Hessian is \(L_{vv}=(M/r^3+J)/c^2\). Under R159's regularity condition \(M/r^3+J>0\), the Legendre map is locally invertible and the envelope identity gives \(H_x|_p=-L_x\). Directly,

\[
-L_x=b+(1-b)r-\tfrac12J'(x)\beta^2.
\]

Since \(x,B,M,J\) have units J, \(J'=dJ/dx\) is dimensionless and this rate is dimensionless. At fixed p, however, \(r=r_p(x)\) solves the momentum equation above; it is not generally constant. For a state interval on one fixed-p trajectory, the phase-generator premise therefore gives

\[
\Delta\Phi_p=\int_{x_0}^{x_1}\!\left[b+(1-b)r_p(x)-\tfrac12J'(x)(1-r_p(x)^2)\right]dx.
\]

There is generally no reduction to \([b+(1-b)r]\Delta x-\beta^2\Delta J/2\). That reduction is correct for a prescribed fixed-v path, but then it is not the integral of the fixed-p Hamiltonian derivative claimed immediately before it. Fixed p and fixed v coincide only in special cases (for example no state change, or additional model-specific constraints).

A useful control is constant J and \(M>0\): for fixed nonzero p, changing M changes v through \(p=v(M/r+J)/c^2\), hence changes the \((1-b)r\) term. Thus even with \(J'=0\), the fixed-p finite phase is not generally the constant-r R157 rate times \(\Delta x\). The local formula remains valid pointwise.

## Other checks and limits

- The modulo-\(2\pi\) endpoint alias is mathematically valid conditional on an operational phase measurement. It does not repair the path mismatch.
- The perturbation argument that \(\delta J(x_0)=\delta J(x_1)=0\) leaves the displayed fixed-v integral unchanged while altering the interior local rate is valid for the fixed-v integral. For fixed p, changing J also changes the implicitly solved \(r_p(x)\), so this argument does not establish the same statement without a separate construction.
- Rest gives \(p=0\), \(v=0\) along the fixed-p path; then the rate is 1 and J is invisible, assuming the regular branch remains at rest.
- The pure b=0 / b=1 and constant-J identities are correct as local identities. The statement “constant J restores the R157 family at every calibrated speed” is local, not a finite fixed-p conclusion.
- No physical realization of J or phase-generator coupling is established, as the arm appropriately acknowledges.

The symbolic script verifies local differentiation and a fixed-v integral. It does not check fixed-p trajectory dependence; its finite-integral check should be labeled fixed-v or replaced by an implicit fixed-p path derivation. I did not edit `clock.md` or `clock.py`; this review is in `clock-review.md` only.
