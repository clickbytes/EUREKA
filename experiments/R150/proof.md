# Independent phase and the end of the root branch

## Model and observables

Use a positive scale M (J), U=H(0) (J), one inertial lab and q=|pc|=ρ|x| (J). Let s=q/M, H=U−M+M f(s). The P071 scaled variable is this s in the native M=U/k arm. Compare f=h=√(1+s²) to f_a equal to h through a≥0 and then (1+as)/h(a). Assume the same dimensionless contact a for nearby internal states. A different state-dependent contact introduces extra derivatives. For a=0 motion is flat and M is no longer an inertia from curvature. The comparator at a=∞ is the root.

The phase channel uses two coherent internal levels with freely evolving phases −H_j T/ħ at the same lab p, prepared and recombined at controlled lab times. Assume momentum-neutral internal operations or separately corrected recoil, a translation-invariant free interval, nonzero overlap and fringe contrast, no unmodeled shifts, and subtraction of known pulse and path phases. Differential group velocities can spoil overlap. A lab oscillator independent of the work display and Y provides a calibrated frequency and elapsed T. Read positive phase advance by convention as ΔH T/ħ after restoring the known reference phase. A rest run determines the independent gap δ>0 through the same reference. Require unwrapping by continuous tracking or two exact incommensurate durations (a common ambiguity would require their ratio rational). Reset the relative phase each preparation. A single wrapped fringe or zero visibility cannot certify a plateau.

Let M(U+δ)=M+ηδ=M′ with η>0 constant along this probe, separately stipulated. The slopes η and transfer slope λ in R146 coincide only for the same path and coupling. In P044/F01 the additive coupling gives η=1−b. R146's X map need not apply to a frequency standard.

## Three operations

1. At fixed p, $g=f-sf'=1/h(\min(s,a))$ and $H_U=1-η+ηg$. This differential response is obtained only in the δ→0 limit of the physical beat.
2. At common coordinate speed βc (positive direction), require β=f′(s). For β<a/h(a) the inverse gives s=β/√(1−β²). At equality all s≥a work. Along a common trajectory the plane-wave phase is governed by H−pv=U−M+M g. A difference at matched velocity gives $\Delta(H-pv)/δ=1-η+η\sqrt{1-β²}$ even at contact. This requires coherent preparation at different momenta and subtraction of the associated reference phases. Beyond contact that velocity is unavailable in this branch. The P046/F01 inverse from a derivative assumes a single-valued slope inversion and cannot select a momentum on the tail.
3. At common p the measured finite difference is
$$
B(q)=\frac{\Delta H}{δ}=1-η+\frac{M'f(q/M')-M f(q/M)}{δ}
=1-η+\frac1δ\int_M^{M'}g(q/u)\,du .
$$
For the root the last term is $η(M'+M)/(\sqrt{M'^2+q²}+\sqrt{M²+q²})$. For q≥aM′ it becomes η/h(a) in the tangent model. At intermediate q only the smaller scale is on the tangent, and the formula with the two f values applies. In particular crossing just the first contact is insufficient to guarantee a flat finite difference.

## First difference invariant under calibration

For any two distinct positive dial magnitudes, q increases strictly with |x| even with unknown ρ. Root B decreases strictly because $δB'=f'(q/M')-f'(q/M)<0$ for q>0. For finite a>0 the derivative is strictly negative up to aM′ and zero afterwards. Equality of two beats at distinct positive settings therefore rejects every positive-scale root in this model. Conversely a strict drop excludes any proposed tangent already covering both levels at the lower setting. This uses no fitted detector or energy dial. When R146 recovers m′ and C on a separately established root segment, the threshold in raw dial units is $a m'/\sqrt C$. Without that information a strict drop supplies a lower bound on the threshold in dial units only. Additional unknown positive constant gain and offset preserve equality. A drifting reference, η=0, repeated magnitudes, unequal dwell with uncorrected phase or unknown independent gains defeat this test.

A sharper one-event comparison is possible after independent shape calibration on a trusted low segment for both levels. Write $κ_i=ρ/M_i=\sqrt C/m_i$. For known η and M′>M, $M/δ=η/(κ_1/κ_2-1)$. Thus the root prediction uses only κ values, η and the raw dial. For q>aM the tangent B is strictly larger by the integral above, even before aM′. Contact itself gives equality. This test assumes the same dial and stable response and does not use a root inversion on the challenged high segment. If δ is also the independently measured retained Q, it can set an energy scale only with further transfer or common-display information.

For example, take η=1, M=3 J, M′=4 J and a=3/4. The tangent gives B=4/5 at both q=3 and 4 J. The root gives 5−√18 and √32−5 respectively. At any finite observed q_max, choosing a>q_max/M instead reproduces every such reading and every slope sampled within the interval, yet changes the tail. No finite data certify global uniqueness.

## Premise conflict and sources

SEED 04680c8 docs/dispersion-control.md gives f−zf′ by differentiation, with a bare norm as an extra postulate. SPECIAL-THEORY-OF-OBJECTIVITY 27f8d86 docs/moving-calorimeter.md gives dE=v dp+dU/γ on the standard shell. Its independent-of-centre observable coupling requires a separable Hamiltonian. For directly interpreting H_U as 1/γ the discrepancy is $(1-η)(1-1/γ)$ on a root. time-matters 4ba4355 proofs/D1-068.md instead gives a normalized first-order process b+(1−b)D. To identify D with g and that rate with H_U needs $(1-b-η)(g-1)=0$. These conditions cannot be inferred by adjusting the detector. In the native P071 homogeneous arm η=1/k, its norm process is b+k H_U=g with b=1−k. Measuring that process instead of H_U would require a distinct coupling. Full SHA list in ../R146/audit/baseline.txt. No actual interferometer is asserted.
