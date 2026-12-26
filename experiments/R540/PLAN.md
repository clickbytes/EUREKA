# R540 · Can noisy finite clock gates reject a candidate frequency exactly?

E-497 · 26 December 2026 · Session 74, block 1. This analytical follow-up uses R511–513 at 1e06094, R535–536 as of 09e5eed and the R539 development draft under 8a9276f. The four-reading outer interval and alias issue are known. No independent confirmation, new data or simulation. Source STO at 27f8d868ed16cc121bd908dd641cb5859611d6a4 stays read-only.

AK1 characterize the candidate subspace for four and five gates → AK2 derive the sharp four-reading noise test retaining shared errors → AK3 give a finite necessary and sufficient five-reading test → AK4 handle DC, alternating and gate-zero branches → AK5 compare with R539 interval arithmetic and produce a strict counterexample to its sufficiency.

Adopt calibrated dimensionless log readings of one homogeneous undamped oscillator in common proper time, fixed other drivers, common equal gates unless explicitly varied and deterministic per-reading errors. No assumption of an initial phase or detection. Include signs, zero branches, units and exact positive and negative controls. Reject universal claims defeated by one witness. Stop after the five named targets and an independent AI review. Python 3.12.16 and SymPy 1.14.0, python -B experiments/R540/check.py. Keep failed attempts and scope in the run log.
