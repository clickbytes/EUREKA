# R553 notes · E-510

## Scope and pins

Frozen protocol: `experiments/R553/PLAN.md` at EUREKA commit `fe588473b2f971c7ce58a85d24097c40fbf66efc`. Session-specific premises supplied by the coordinator define this bounded run: `H=2/(3t)`, positive `t`, common `lambda in [99/100,101/100]`, `x''+3Hx'+lambda^2/T^2 x=0`, supports `|u-v|<=1/500` at `v=1,2,1/2,1/4`, and the stated two-mode target. Source pin: SPECIAL-THEORY-OF-OBJECTIVITY `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. R551 is referenced in the supplied task as the source of the illustrative records and proper per-reading discrepancy threshold; no R551 executable record was present in the checkout at run time.

## Derivation

With `s=t/T`, `H=2/(3t)` makes `3H=2/t`. Substituting `x=y/t` gives `x''+2x'/t=(y''/t)`, hence `y''+lambda^2 y/T^2=0`. Thus `x=(c_s sin(lambda s)+c_c cos(lambda s))/s`; in normalized `u=s/pi`, the two indicated modes are `sin(pi lambda u)/u` and `cos(pi lambda u)/u`.

The two-mode square specified in the task is `q_2=A(sin^2(pi lambda u)+cos^2(pi lambda u)/2)/u^2`. At the admissible value `lambda=1`, its normalized center values `v^2 q_2/A` are `[1/2,1/2,1,3/4]`. A single sine mode has normalized center values `[0,0,1,1/2]`; a single cosine mode has `[1,1,0,1/2]`. Therefore neither mode can match the exact four center records for any amplitude `B>0`. This is amplitude-free: multiplying a zero by any finite `B` leaves zero. There is no need for an external upper bound on competitor amplitude for this *exact-center* obstruction.

A positive log-response map `L(q)=log(1+kq)` is strictly increasing when `k>0`; it preserves the zero-versus-positive obstruction. For `k<0`, the map is decreasing on its domain and the response sign reverses; require `1+kq>0` on every support before taking logs. At `k=0` there is no signal. These sign/domain conditions cannot be omitted.

## Limitation / open condition

The center calculation does **not** prove uniform exclusion for the requested finite supports and closed `A/50` discrepancy allowance. In particular, when `lambda` varies in the band, the center zeros move, and log-averaging is not the same operation as evaluating the log at an averaged square. An explicit uniform interval bound (including arbitrary amplitude and the exact averaging convention) remains required. No claim of finite-support exclusion is made here; the exact-center argument only answers that an external competitor amplitude ceiling is not intrinsically required for a zero-based exact obstruction.

Reproduce: `.venv/bin/python -B experiments/R553/check.py`.
