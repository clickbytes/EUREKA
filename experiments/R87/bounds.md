# R87/T03 · Sharp pressure contrast under the DEC bounds

## Fixed-geometry model

Take a ball of radius $a>0$, interior energy $E_i\ge0$, uniform energy density $\epsilon=E_i/V$, $V=4\pi a^3/3$, pressure $p\ge0$, and a thin shell of fixed energy $E_s\ge0$. Hemispherical force balance fixes $\sigma=pa/2$; shell energy density is $\eta=E_s/(4\pi a^2)$. The requested dominant energy bounds are $p\le\epsilon$ and $\eta\ge\sigma$. Therefore the exact admissible interval is
\[
0\le p\le p_*:=\min\!\left(\frac{3E_i}{4\pi a^3},\frac{E_s}{2\pi a^3}\right).
\]
The interval is nonempty for every nonnegative split. When $E_i=0$ or $E_s=0$, $p_*=0$.

For $h_\mu(r)=\sinh(\mu r)/(\mu r)$, the radial Yukawa charge is
\[
Q_\mu(p)=(-\epsilon+3p)B_\mu+(-E_s-4\pi p a^3)h_\mu(a),\quad
B_\mu=4\pi\left(\frac{a\cosh(\mu a)}{\mu^2}-\frac{\sinh(\mu a)}{\mu^3}\right).
\]
The shell term counts both tangential stresses once. Equivalently, writing $x=\mu a$,
\[
Q_\mu(p)=Q_\mu(0)+p C_\mu,\quad
Q_\mu(0)=-\frac{E_i}{V}B_\mu-E_s h_\mu(a),\quad
C_\mu=4\pi a^3\frac{3x\cosh x-(x^2+3)\sinh x}{x^3}.
\]
At $\mu=0$, use continuous limits $B_0=V$, $h_0=1$, and $C_0=0$. Hence $Q_0(p)=-(E_i+E_s)$ for every allowed pressure: exact whole-system massless cancellation of the pressure modulation.

## Sharp contrast and energy-split optimum

For any two allowed pressures, the exact charge difference is
\[
|Q_\mu(p_2)-Q_\mu(p_1)|=|p_2-p_1|\,|C_\mu|\le p_*|C_\mu|.
\]
Both endpoints $p=0,p_*$ are allowed, so this is a sharp attained bound. If $C_\mu=0$, every pressure pair has zero charge contrast. This occurs at $\mu=0$ only. For $x>0$, $C_\mu<0$: it is proportional to the difference between the volume average of the strictly increasing kernel $h_\mu(r)$ and its boundary value $h_\mu(a)$.

At fixed total $E=E_i+E_s$, the pressure cap is maximized when the two caps are equal:
\[
\frac{3E_i}{4\pi a^3}=\frac{E_s}{2\pi a^3},\quad
E_i=\frac{2E}{5},\quad E_s=\frac{3E}{5},\quad p_{*,\max}=\frac{3E}{10\pi a^3}.
\]
Optimizing over splits held fixed within each pair, the sharp charge contrast is $3E|C_\mu|/(10\pi a^3)$. This optimum is attained and saturates both local DEC pressure caps at the endpoint $p=p_*$. The maximizing split is a model-level bound; it does not establish a realizable material shell.

The uniform interior and shell pieces should not be mistaken for an uncancelled global virial trace. At $\mu=0$ their pressure coefficients cancel exactly, as required by the finite-system force balance. At finite range they have different radial form factors, so the cancellation is incomplete.

## Small and large range limits

The series is
\[
C_\mu=4\pi a^3\left(-\frac{x^2}{15}-\frac{x^4}{210}+O(x^6)\right),\qquad
\Delta Q_\mu=(p_2-p_1)\,4\pi a^3\left(-\frac{(\mu a)^2}{15}+O((\mu a)^4)\right).
\]
At small positive $\mu a$, the maximum contrast is quadratically suppressed. At large $x$,
\[
C_\mu=-2\pi a^3\frac{e^x}{x}\left[1-\frac3x+\frac3{x^2}-e^{-2x}\left(1+\frac3x+\frac3{x^2}\right)\right].
\]
Although the charge grows in magnitude due to the shell form factor, the exterior field contrast at a fixed $r>a$ is
\[
|\Delta\psi(r)|=\frac{|g|e^{-\mu r}}{4\pi r}|p_2-p_1|\,|C_\mu|
\sim \frac{|g|a^2|p_2-p_1|}{2r\mu}e^{-\mu(r-a)}\left(1-\frac3{\mu a}+\frac3{(\mu a)^2}\right),
\]
which tends to zero. A growing $Q_\mu$ is not a growing exterior signal. For $g=0$, equal pressure, $\mu=0$, or either zero energy component, the contrast vanishes. $E_s=0$ removes shell support and forces $p=0$ under $\eta\ge\sigma$; $E_i=0$ independently forces $p=0$ under $p\le\epsilon$.

## Verification

Correction record: an earlier draft misread $B_\mu$'s normalization and multiplied its pressure coefficient by an extra factor of three. It claimed positive small-$\mu a$ contrast and a possible positive-range zero. Those claims were withdrawn. The corrected coefficient is $C_\mu=3B_\mu-4\pi a^3h_\mu(a)$, strictly negative for $\mu>0$ because the interior volume average of $h_\mu$ is below its boundary value. The exact script checks the corrected formula and series.

`bounds_check.py` verifies the form factor, pressure interval, affine charge law, endpoint sharpness, fixed-total-energy maximin split, limiting series, an exact zero case and large-range attenuation at $r>a$, with exact symbolic identities and 50-digit evaluation. Command: `python experiments/R87/bounds_check.py`.

Scope: static flat leading-order force balance and the stipulated Yukawa mediator only. Pressure and shell constitutive changes, material realizability, gravity/scalar backreaction and a clock response remain separate questions.
