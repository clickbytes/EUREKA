# R84/T04–T05 · Composite periodic-mode trace records

**Status:** exact classical statements for the plan's finite periodic-mode model. These formulae do not assign a stress integral to a bound clock or a localized isolated body.

## Source conventions and status

Use natural units (c=\hbar=1), signature −+++, four dimensions, a finite periodic spatial cell, and full time/space averages over the model's periods. STO `proofs/trace.py` at pin `27f8d868ed16cc121bd908dd641cb5859611d6a4` (SHA-256 `4c9bca2a7b63b38210cee5b367d4c600613c293aa8e9b270ee013b24526b6ab0`) gives the conformally improved massive scalar trace (T=-m^2\phi^2) on shell. R83/T02 explicitly derives the corresponding one-mode averaged trace and lab energy. STO `correspondence.py` E6 (SHA-256 `fd52523ab6efea7e2cb7a7e1eaab53430623fb0a3d239d82f1ce5f9722beee8d`) calls the total mass including binding the reading of a bound clock; the moving-calorimeter note states the boundary and finite-moment assumptions for its stress-integral identity. Those results are restricted to the specified closed apparatus. The periodic mode model below has no walls or binding stress, and is not an E6 system.

## T04 · Sharp trace-to-lab-energy range

Take (N<\infty) mutually orthogonal real modes of one free scalar with common rest mass (m>0):
\[
\phi_j=A_j\cos(\omega_jt-\mathbf k_j\cdot\mathbf x),\qquad
\omega_j^2=|\mathbf k_j|^2+m^2,\qquad A_j\ne0.
\]
Orthogonality over the declared periods removes all cross terms. For the sum field, each mode contributes
\[
\overline{T}_j=-\frac{m^2 A_j^2}{2},\qquad
\overline E_j/V=\frac{\omega_j^2A_j^2}{2}>0.
\]
Define mode energy fractions (w_j=\overline E_j/\sum_i\overline E_i), spectral speed (v_j=|\mathbf k_j|/\omega_j\in[0,1)), and (r=\overline T/(\overline E/V)). Since (m^2/\omega_j^2=1-v_j^2),
\[
r=-\sum_jw_j(1-v_j^2)=-1+\sum_jw_jv_j^2,\quad
\sum_jw_j=1,\quad w_j>0.
\]
If all mode speeds lie in a stipulated spectral interval (v_{min}\le v_j\le v_{max}), then
\[
-1+v_{min}^2\le r\le-1+v_{max}^2.
\]
Both endpoints are sharp when a mode at the relevant endpoint is allowed and all energy is placed there; if an endpoint is only a limit point, the corresponding value is a supremum/infimum and need not be attained. Equality requires the nonzero energy modes to sit at that speed endpoint. In the rest-only control (v_{min}=v_{max}=0), (r=-1); a single (m=3,k=4,\omega=5) traveling mode has (v=0.8) and (r=-0.36). This is a lab-energy ratio. The result uses positive mode energies, fixed common (m>0), and orthogonal full-period averages; it is not asserted for interacting or non-orthogonal modes.

## T05 · Equal energy and momentum do not determine the trace here

Construct two periodic records at (m=3). Record A is one homogeneous rest mode with amplitude (A_0=10\sqrt2/3). It has (E=\tfrac12A_0^2m^2=100), (P=0), and integrated trace density (\overline T=-100). Record B is the orthogonal pair of modes with (k=+4) and (k=-4), each amplitude 2 and ω=5. Each mode has (E=50), (P=\pm40), and trace density −18. Together record B has (E=100), (P=0), and (\overline T=-36). Therefore both records have the same four-momentum and invariant energy 100 in the periodic-cell bookkeeping, but unequal mean trace. The individual record traces are negative, and the difference is spectral composition, not a sign convention.

This does not contradict E6. Its bound-clock statement includes binding and a complete isolated apparatus, with spatial-boundary and finite-moment conditions. These free periodic cells are not localized apparatuses and omit the walls and support stresses needed to meet that boundary. The control demonstrates that (E,P) alone do not determine a trace for this deliberately broader periodic field class. It does not refute an E6 identity under E6's complete-system premises.

## Verification

Run `.venv/bin/python experiments/R84/modes_check.py`. It proves the weighted-mean bound algebraically, verifies endpoint sharpness by positive normalized weights, and checks both records exactly plus a 50-digit one-mode ratio. Successful output:

```text
PASS spectral-speed trace/energy bound and sharp endpoint equality
PASS equal-energy/equal-momentum records have different traces
m,k,omega,speed, trace ratio traveling = 3.0 4.0 5.0 0.8 -0.36
rest E,P,T; symmetric-pair E,P,T = 100 0 -100 100 0 -36
```

The first assertion draft compared a factored SymPy polynomial directly by structural equality; although algebraically equivalent, SymPy used a different factor order. Rechecking the difference with `simplify` resolved that test representation issue. Current run exits 0. No upstream or shared files were changed.
