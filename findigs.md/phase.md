# E-020 · Angular phase and full cycles

STO E3 assigns a tick the full period $h/(mc^2)$. E5 and mass-confusion C-0002 use the word “ticks” for a quantity calculated with $\hbar$. Under E3’s definition the conversion is

$$
\Phi=\int \frac{M(t)c^2}{\hbar}\,dt,\qquad
N=\frac{\Phi}{2\pi}=\int \frac{M(t)c^2}{h}\,dt.
$$

For the imported photon-only evaporation law, initial mass $M_0$, final mass $M_f$ and $m_{\rm Pl}=\sqrt{\hbar c/G}$, this gives

$$
N=1920\frac{M_0^4-M_f^4}{m_{\rm Pl}^4}.
$$

The phase integral is consistent. The discrepancy concerns the unit assigned to a tick. Taking $M_f$ to zero is a formal extrapolation of the semiclassical law. A physical clock interpretation needs a separate measurement model.

[Derivation and conventions](../experiments/R80/phase.md) · [Working paper](../papers/P033/paper.pdf) · [Checks](../experiments/R80/results.txt) · [Source pins](../experiments/R80/PLAN.md)

Reproduce with `.venv/bin/python experiments/R80/check.py`.
