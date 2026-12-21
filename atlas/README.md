# EUREKA mathematical atlas

[P001](../papers/P001/paper.pdf) · working revision 1

```mermaid
graph TD
    A01 --> F01
    A02 --> F01
    A01 --> F02
    A03 --> F02
    A01 --> D01
    A06 --> D01
    A01 --> F04
    A05 --> F04
    F04 --> F03
    A04 --> F03
    F01 --> F05
    F02 --> F05
    F03 --> F05
    A04 --> F05
    A07 --> F05
```

- **A01** One free coordinate, p real, U and c positive, v=dH/dp, m=1/H''(0), H even and analytic near zero
- **A02** Classical kinetic energy is exactly quadratic
- **A03** Positive energy and H^2-(pc)^2=U^2
- **A04** U=m*c^2 imposed in normalized R versus L comparison only
- **A05** Logarithmic ansatz with dimensionless a>0
- **A06** H=U*f(pc/U) for all U, f(0)=1, f''>0 and (f')^2+(f-z*f')^2=1
- **A07** Local expansion near z=0 with z=pc/U

| ID | Model | Status | Expression | Domain |
|---|---|---|---|---|
| F01 | N | KNOWN | `U+p**2/(2*m)` | `classical` |
| F02 | R | KNOWN | `sqrt(U**2+(p*c)**2)` | `positive branch` |
| D01 | R | CONDITIONAL | `f(z)=sqrt(1+z**2)` | `all real z` |
| F04 | A | COUNTEREXAMPLE | `U*(1+log(cosh(a*z))/a)` | `a>0, z=pc/U` |
| F03 | L | COUNTEREXAMPLE | `U*(1+log(cosh(z)))` | `a=1` |
| F05 | R,L,N | DERIVED | `(H_L-H_R)/U=z**4/24-29*z**6/720+O(z**8)` | `abs(z)<<1` |
