# R553 independent review · E-510

Reviewed after `850e1e7` (`Prove singular-design concealment and transfer the band test through finite log exposures`). Scope: the unknown constant log zero and opponent exposure transfer in `NOTES.md`, especially AX3–AX4. This review does not certify the underlying physical premises.

## Verdict

The central transfer is algebraically sound under the stated positive square, nonnegative normalized gate, common constant zero, and same calibrated nonzero signed sensitivity. It correctly allows a different representative point in each gate. The exact-check output passes, but the checker is not an independent proof of the prose bound. The earlier point-zero argument alone would not establish finite-support exclusion; AX3–AX4 now supply the needed transfer, conditional on R551's uniform theorem and its precise per-reading metric.

## Unknown zero and exponentiation

For a true averaged-log record
\[
\bar Y_i^*=Y_0^*+k\int\ln(1+q_i^*(u))\,dw_i(u),\quad k\ne0,
\]
set \(B_* = e^{Y_0^*/k}>0\). Continuity on the closed support and positivity of \(1+q\) imply the integral is between the minimum and maximum of \(\ln(1+q)\). The intermediate value theorem therefore gives a gate-specific \(\xi_i\) in the support (or its enclosing interval) with
\[
e^{\bar Y_i^*/k}/B_*=1+q_i^*(\xi_i).
\]
For an average of the scale ratio instead, the right side is \(1+\int q_i^*dw_i\); the same point-value conclusion follows from continuity and a normalized nonnegative gate. These are distinct observables and must stay separately identified.

If both candidate and true readings are within \(\epsilon_Y\) of the same reported reading, then \(|\bar Y_i^c-\bar Y_i^*|\le2\epsilon_Y\). Exponentiating after division by signed \(k\) yields a multiplicative ratio in \([e^{-2\epsilon_Y/|k|},e^{2\epsilon_Y/|k|}]\), independent of the sign of k. Since the true \(q_i^*\le A/(1/4-h)^2\), writing \(D=1+A/(1/4-h)^2\), the absolute normalized discrepancy is bounded by
\[
D(e^{2\epsilon_Y/|k|}-1).
\]
The candidate's unknown zero is not bounded or set equal to the true zero: it appears as the free positive constant \(B_c/B_*\), and its field coefficients are rescaled by its square root. Thus an arbitrary candidate offset and amplitude are included in the R551 comparison. This absorption is valid only for a common constant zero per explanation and the stated common k; gate-dependent offsets or gains are outside the proof.

The AX4 tolerance \(\epsilon_Y\le(|k|/2)\ln(1+A/(50D))\) indeed makes the bound at most A/50, including equality. Its claimed implication for the log-square law follows from \(\ln(1+x)\le x\), provided the R551 contradiction is stated in exactly the same normalized per-reading metric and includes closed errors. The simpler A=1/2000 allowance follows from \(D<101/100\) and \(\ln(1+x)\ge x/(1+x)\); please retain the strict inequality in the bound on D as written.

## Required corrections / limits

1. **Make the dependency explicit in AX4.** Cite the exact R551 theorem/record and state that its A/50 discrepancy is the absolute difference of normalized gated square readings after free-offset elimination, with the same support, frequency band, and arbitrary candidate amplitude. R553's RUN says the R551 executable record was absent at its run time; the later R551 notes now exist in this checkout, but that historical provenance should not be rewritten. The numerical checker does not verify this imported theorem.
2. **Qualify the exposure sentence in AX3.** “The same display holds” for ratio-averaging is true only after replacing the averaged-log expression with \(1+\int q\,dw\); explicitly say its representative point can differ from the averaged-log representative and from gate to gate.
3. **Keep the domain/sign gate visible.** For k<0, require \(1+q>0\) over every true and candidate support before logarithms are taken. At k=0 no inverse transformation exists. If the instrument averages a scale ratio that is not positive, this proof does not apply.
4. **Do not describe the check as proving a physical or universal result.** It checks selected identities and the declared envelope/error transfer, not arbitrary TeX, the R551 theorem, calibration, or nature. Retain the explicit unresolved status for altered gains, signed kernels, readout drift, and a different exposure law.

## Reproduction

Command: `.venv/bin/python -B experiments/R553/check.py` (Python 3.12.16; SymPy 1.14.0; execution checkout recorded as `fe588473b2f971c7ce58a85d24097c40fbf66efc`). Exit 0. Full output: `experiments/R553/results.txt` — six PASS lines: ODE reduction; center signatures; fixed-zero obstruction; positive-k monotonicity/sign qualification; AX1–AX4 gate bracket and A/50 transfer; AX5 signed-response/free-zero/node control. No failed control in this execution. The unresolved finite-support issue in the earlier run was explicitly superseded by AX3–AX4, not erased; the historical R551-source limitation also remains part of provenance.
