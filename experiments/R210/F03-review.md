# R210 · Independent cross-review of F03 and F04

**Conditional pass.** Reviewed [F03](F03.md) and [F04](F04.md), with independent replay of **.venv/bin/python -B experiments/R210/F03.py** and **.venv/bin/python -B experiments/R210/F04.py**. Both passed, consistent with the [impulse log](F03-replay.txt) and [scan log](F04-F05-replay.txt).

## E-040

* In the initial rest frame with $c=1$, subtracting the first photon gives the two timelike intermediate vectors $(9,-1)$ and $(8,2)$. Their invariant squares are 80 and 60. The energy rates differ by $80/9-60/8=25/18$, and their coasting velocities differ by $13/36$ in magnitude of the signed difference. The second release events therefore differ spatially. Equal opposite photons instead reverse intermediate velocity at identical speed, leaving both scalar rates equal. The correction to the original order control is justified.
* The closed-system check adds the null ray's momentum moment derivative $e$ and the coasting target's $p^2/E$. Adding the target trace magnitude $E-p^2/E$ restores 10. The impulse preserves the sum of first momentum moments because outgoing momenta begin at one position and sum to the incoming value.
* With weight $E\,dt/A$ the upper slack is $A\langle|\mathbf v-\mathbf u|^2\rangle/c^2$, and the lower slack is $A\langle V^2-|\mathbf v|^2\rangle/c^2$. Both are nonnegative. Constant velocity and constant speed respectively realize equality. The stated time fractions reproduce the prescribed vector mean. This gives sharp bounds in the relaxed class only. The mass-phase integral carries units J s and a cycle divides by $h$.

## E-041

* The identity $4(x-t)_+^2/2=k_t(x)+(x-t)^2$ gives the factor $1/4$ under matched moments. Expanding at the closed left endpoint includes both endpoint atoms. The derivative magnitude bound $4$ times total variation at most $2$ gives $8$ as a Lipschitz bound, hence $4h$ at a midpoint and the stated finite-scan error after integration.
* The finite-probe necessity proof preserves normalization because the constant belongs to the measured span. It produces some matched moment pair, without requiring the same obstruction for every specified pair.
* Reflection preserves the second moment $w d^2/3+1-w=1/3$ and the local mean is zero. Common endpoint weights cancel. The positive-side difference is $w/4-3w/4=-w/2$, while the kernel difference is supported on $[-d,d]$ with supremum at most $8wd^2$. A midpoint record in the overlap of both error balls forces worst-case band error at least $w/4$. The obstruction concerns a discontinuous acceptance at nonzero noise.

No additional corrections identified in these analytical targets. Historical numerical checks were not repeated.
