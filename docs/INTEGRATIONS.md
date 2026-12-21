# Working with the related laboratories

Gitlinks select exact commits. [pins.json](pins.json) mirrors them for review. The parent repository owns the study and its evidence. Fetch only inputs needed for the current question.

~~~sh
git submodule update --init -- related/SEED related/SEED-G
git submodule status
python tools/check.py --pins
~~~

| Submodule under related/ | Consult for |
|---|---|
| SEED-G | Typed dependencies, shared inputs and derivation versus approximation |
| SEED | Dispersion control in docs/dispersion-control.md and premise selection |
| SPECIAL-THEORY-OF-OBJECTIVITY | docs/moving-calorimeter.md and frame-specific transfers |
| objectivity | Proposed invariants and limits of correspondence |
| time-matters | Clock calibration and relative rates |
| mass-confusion | Distinguishable scales and dimensionless comparisons |
| MATTER | Context, units, missing values and scale transitions |
| SIRA | Static inverse problems and their assumptions |
| AVED | Conditional particle-physics examples |
| ASAP | Observational histories and population confounders |
| DFID | Light-cone inference and uncertainty |
| research-boilerplate | Record discipline, research workflow and upstream templates |

EUREKA adopts the research-boilerplate approach to questions, versioned evidence, plans and handoffs. It has a standalone publication layout. The upstream generator is a reference dependency. Running its initializer in this root could overwrite project files.

For a pin change first inspect upstream history and affected equations. Change the gitlink and pins.json together. Document old and new SHA, reason, changed evidence and affected downstream papers. Rerun checks and review the diff. The pins check reads committed HEAD and needs a Git checkout. Optional checkouts may remain absent. Never import a hypothesis as a measured result.
