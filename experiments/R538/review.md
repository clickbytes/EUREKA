# Independent review · R538

## Review scope

Re-derived the symmetric-square equation, moment transport, one-epoch realizability test, and offset examples in R538. Checked the symbolic identities in the local checker. This review is conditional on the specified homogeneous oscillator and calibrated square readout; it does not validate those premises for data.

## Findings

- **AI1–AI2 induced equation and transport:** For $z=x^2$ and $x''+3Hx'+Qx=0$, the displayed third-order operator is the exact symmetric-square equation. The moment variables satisfy the stated first-order system. Differentiating $\Delta=m_0m_2-m_1^2$ gives $\dot\Delta=-6H\Delta$, hence $a^6\Delta$ is constant when $H=\dot a/a$. This transports rank but does not force the rank-one branch.
- **AI3 necessity and sufficiency:** A real single-field state at one epoch gives a PSD rank-at-most-one matrix $M$. Conversely, if $z\ge0$, $S\ge0$, and $\Delta=0$, the matrix factors as $(x_0,v_0)(x_0,v_0)^T$. Solving the second-order field equation with this state gives $x^2$ with the same $z,\dot z,\ddot z$ as the supplied third-order solution; ODE uniqueness proves equality on the regular interval. The test correctly includes the zero state: at $z=0$, determinant zero forces $\dot z=0$, and $S=\ddot z/2$ distinguishes a crossing ($S>0$), the trivial state ($S=0$), and impossibility ($S<0$). No division by $z$ is used.
- **AI4 rank-two control:** For $H=0$, $Q=\omega^2>0$, the two quadratures $A\cos\omega t$ and $A\sin\omega t$ yield $z=A^2$, which solves the linear equation while its moment matrix has determinant $\omega^2A^4>0$. This is a valid fixed-offset counterexample to using the third-order equation as a single-field certificate.
- **AI5 offset handling:** A constant shift changes the linear equation by $c(12HQ+2\dot Q)$. If this coefficient is not identically zero, at most one constant shift can make a given trajectory solve the equation. For the constant-oscillator rank-two witness, $\Delta=\omega^2(A^2+c)^2$ vanishes only at the offset that makes $z=0$, which is the trivial field. If $\dot Q=-6HQ$, the equation is shift-invariant, but the PSD/rank condition still needs separate checking.

## Corrections / issues

No mandatory correction found. The sufficient-state argument depends on uniqueness for the second-order equation and on the supplied $z$ solving the induced third-order equation over the interval; both are stated. Keep the known-offset/calibration requirement attached to the realizability claim.
