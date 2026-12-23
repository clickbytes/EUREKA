# R203 · Audit the foundational mechanics and reconstruction results

Visible design based on v0.3.0 and R201–R202 review. EUREKA baseline 0803cdae1ceb2643e1b80d245ab905a0c01433eb; STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Original P001 development controls remain historical, not blind or preregistered. The review concerns exact model implications.

1. F01 (E-001, P001/R00-R/R01): inspect the low-speed normalization, fourth-order divergence, radiation balances, and imported norm. Distinguish the conditional energy relation from uniqueness. Exact countermodels and review scope.
2. F02 (E-002, P016/R60): audit fibrewise identifiability and scalar absolute-loss minimax. Verify bounded target, zero-diameter, nonattainment and empty cases. Compare to corrected P069.
3. F03 (E-003, P017/R61): verify sharp ideal clock bounds at fixed duration/distance and the extra-moment ambiguity, including signs, extremizers and jumps or continuity.
4. F04 (E-004, P018/R62–63): check coordinate split, field boundary and receiver calibration in the separate models. Identify exactly which quantities are measured and which are stipulated.
5. F05 (E-006, P019/R66): audit the acceleration-capped rest-to-rest elapsed-time interval and attainability, including zero displacement and maximum displacement.

F01 → F02 → F03 and F04 → F05 → independent review. Read original plans and pins, preserve historic evidence and record any correction. Check dimensions, signs, limits and forbidden substitutions. E-005 is software validation and may be linked as such without promoting it to physical evidence. No simulations, observations, or novelty claim. End with exact proofs and hand-coded controls. Commands: `.venv/bin/python experiments/R203/check.py` and full analytical replay with pins. Revise any affected manuscript and registry, regenerate and inspect PDF and atlas as required.
