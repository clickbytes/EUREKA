# Independent review · R536

## Review scope

Checked R536's lifted system and exact examples against R535's operator identity and the stated R511 normalization. Re-derived the compatibility condition and inspected the symbolic checker. This review concerns the conditional homogeneous model and exact identifiability algebra; it is not evidence that the density law or clock response applies experimentally.

## Findings

- **AG1–AG2 signs and units check.** With $r=a^{-3}$, $r'=-3Hr$ and $Q=\mu+\kappa r$, R535's coefficient $12HQ+2Q'$ becomes $12H\mu+6H\kappa r$. Expanding the R535 equation for $z=y-y_0$ gives the row $(4y'+12Hy,\ r(4y'+6Hy),\ -12H,\ -6Hr)$ against $(\mu,\kappa,p,q)$ with $p=\mu y_0$, $q=\kappa y_0$, and right side $-L_0y$. Before integration, each row entry has time$^{-1}$ units; multiplying by the coefficient vector yields time$^{-3}$. The lifted product variables have time$^{-2}$ units.
- **AG3 compatibility is exact.** For $(\mu,\kappa)\ne(0,0)$, $\mu q=\kappa p$ is precisely the condition that $(p,q)$ is proportional to $(\mu,\kappa)$; the proportionality is the common offset. At $(\mu,\kappa)=(0,0)$, both products must vanish and the offset is free. The stated range constraint must still be applied to the recovered parameters. Rank four gives a unique lifted vector only; it does not impose the single-field state constraint.
- **AG4 positive expanding witness checks.** For $a=t^{2/3}$, $H=2/(3t)$, $r=t^{-2}$, $x=\sin t/t$ solves $x''+3Hx'+x=0$. The stated four epochs yield nonzero determinant $-98304/\pi^{11}$ and lifted answer $(1,0,7,0)$. The smooth-gate continuity statement is valid for gates with unit integral and shrinking supports, provided each gate is centered at its corresponding epoch and the row integrands are continuous there; it establishes nonzero determinant, not good conditioning.
- **AG5 distinguishes coefficient identification from one field.** The static row has identical $\mu,\kappa$ columns, so only their sum can appear; its offset columns vanish. In the expanding two-quadrature witness, both components solve the same equation, so their squared sum obeys the linear square equation. The nonzero state determinant $1/(2t^4)$ rules out a single real square at the uniquely recovered offset and coefficients. This correctly blocks the inference from a full-rank lifted fit to a single field.

## Corrections / issues

No mandatory correction found. Keep “smooth finite gates” tied to shrinking unit-mass gates and preserve the conditioning caveat; nonzero determinant alone gives no robust noise bound. The density normalization and single-field state condition remain separate premises.
