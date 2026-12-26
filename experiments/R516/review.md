# Independent review · R516

Scope: `NOTES.md`, including the R440 correction and R444 bound as quoted in the frozen source set. I recomputed orientation, sensitivity contrasts and rank conditions from the displayed linear response model; no simulation was used.

## Mandatory corrections

No algebraic or sign correction found in N1–N5 under the stated model. In particular, reversing an oriented ratio reverses its response and error; the Cs/O row is `(0.954,2)` and O/C is `(-0.954,-2)`; the optical pair cancels the scale driver when both optical scale sensitivities are one; and the two-row determinant in N5 has the displayed sign and zero set.

## Confirmed derivations and limits

- The cycle relation leaves `n-1` independent exact instantaneous ratios in a connected network. A contrast `L` removes a single shared reference error exactly when `L 1=0`; it can also erase a shared signal, as the equal-optical-scale example shows. Unrestricted independent row errors survive such contrasts.
- The R440 correction is applied consistently: absolute Cs scale sensitivity `1.954`, Cs relative to optical `0.954`, and the Th/Cs coefficient `K_q-1.954`. The R444 arithmetic gives `(3.1+2*3.4)e-17/0.954 = 1.038e-16 /yr` to the shown precision, conditional on its fixed-alpha and fixed-Yukawa assumptions.
- The optical-differential plus O/C determinant is nonzero exactly when the differential alpha coefficient is nonzero (given the displayed nonzero `-0.954` coefficient). An unspecified third species does not guarantee rank; the singular witness is valid.

## Optional clarification

The “only if `L 1=0`” wording assumes the common reference-error amplitude is unrestricted and nonzero as an allowed nuisance. If its amplitude is known to vanish, cancellation is vacuous. Similarly, rank-two driver identification after a contrast requires the transformed measurements to remain available with a specified error model; the notes correctly avoid turning the algebraic rank condition into a precision claim.
