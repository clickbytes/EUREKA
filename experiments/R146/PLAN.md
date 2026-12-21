# R146 · Paired dial, work and response

Session 09, 2026-12-21. Frozen manual packet, known development controls. Base 0fcf5b308bc77e0996fe9dfa679e129dd9ec1fd3, R145 and indicated paper registries. All lab SHAs in ../R146/audit/baseline.txt. Graph in R146/PLAN.md.

P093/F03, P082 and R145 §§1,5. SEED docs/dispersion-control.md, time-matters proofs/D1-068.md. Candidate P094. Two stable states, one inertial lab. Rows (i,x,X,Y) with dimensionless signed dial pc=ρx, positive work scale r, X=rK/(1+hK) in J on displayed [0,L], positive inverse denominator. M and ρ in J, t=h/r in inverse J. Stable separate positive detector gains on M/(M+K), offsets arbitrary. Require root shell and independent work. Compare full and sparse lines, repeated and reversed settings, missing reference, flat and signed slopes, inconsistent gains, true versus distorted Q. Seek all parameters and minimal rows in an explicit class. Challenge uniqueness with two compatible distortions and a falsifying extra point. Compare to separate summaries without using them as inputs.

~~~mermaid
flowchart TD
 A["R146 · P093/P082 paired calibration"] -->|challenge root| E["R150 · P071/P044/P046 phase"]
 C["R148 · P088/R142 reservoirs"] -->|determine Q| B["R147 · P070/P080 network"]
 D["R149 · P086/R144 field realizability"] -->|audit boundary| B
 B -->|conditional constraint| A
~~~

Budget one restricted analytical classification or exact obstruction with boundary cases. No grid, simulation, tuning, registry execution or unseen-prediction claims. Stop at constructive proof or explicit missing premise. Run .venv/bin/python experiments/R146/check.py with exact SymPy or rational identities. Record failures, plan SHA, units, scope and an independent reviewer challenge before acceptance.
