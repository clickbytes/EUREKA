# Independent review · R537

## Review scope

Re-derived the representability, weak-weight, gate approximation, and missed-support statements in R537. Checked the polynomial signs and units against the undamped R535 weak operator. No physical oscillator premise or exposure availability was independently validated.

## Findings

- **AH1–AH2 exact span criterion is valid.** For $W,w_i\in L^1(I)$, equality of the functionals on every continuous record is equivalent to equality of their densities almost everywhere, since continuous functions separate nonzero $L^1$ functionals. If the densities differ, the annihilator of the finite-dimensional kernel span contains a continuous witness on which the target differs. For normalized gates, a representing zero-mass target necessarily has coefficient sum zero, so the offset condition is exact. The positive/negative-part construction is a mathematical gate synthesis and is correctly distinguished from realizability.
- **AH3 weak equation checks.** With $\chi=s^3(1-s)^3$ and $\psi_T(t)=\chi(t/T)$, the endpoint jets through order two vanish. Three integrations by parts give $W_T=-T^{-3}\chi'''-4QT^{-1}\chi'$. The displayed derivatives and endpoint signs $W_T(0)=-6/T^3$, $W_T(T)=+6/T^3$ are correct. Integrating gives zero mass. $W_T$ has time$^{-3}$ units, and its moment against dimensionless $y$ has time$^{-2}$ units. For $Q\ge0$, it changes sign and therefore cannot be a nonzero scalar multiple of one nonnegative normalized gate.
- **AH4 approximation bound is conservative and valid.** Cell averages preserve each cell's target mass, so constants cancel exactly. Subtracting a cell reference value from a Lipschitz record gives the bound $L_y\sum_j\Delta_j\int_{I_j}|W-W_j|$. A Lipschitz $W$ satisfies $\int_{I_j}|W-W_j|\le L_{W,\mathrm{lip}}\Delta_j^2/2$, so the stated cubic-mesh error bound follows. Units reduce to time$^{-2}$. Signed coefficients are required; the physical gates themselves stay nonnegative.
- **AH5 obstruction and restricted-prior distinction are sound.** The compact bump on missed support has zero readings and nonzero target moment. More generally the finite-span criterion, rather than support coverage alone, controls exact representability. A known oscillator frequency restricts the record to a finite-dimensional function space and can change identifiability, but this conditional inversion does not establish the equation or recover arbitrary records.

## Corrections / issues

No mandatory correction found. The weak identity requires the stated endpoint regularity and a sufficiently smooth (or weakly regular) record; the scope section already says this. Keep the error bound conditional on the supplied Lipschitz constants and avoid treating the illustrative $\omega T$ scale as a sensitivity estimate.
