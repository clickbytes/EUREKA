# R124 · Shared uncertain momentum knots

21 Dec 2026, B04 coordinator. Candidate P077. Based on 524b1b8 P046/F05, P067 and P072/F01–05, R119. Pinned inputs in docs/pins.json. All existing controls and the change of variables below are known development inputs.

~~~mermaid
flowchart TD
 A[1 Rate and momentum boxes] --> B[2 Scale knots by k]
 B --> C[3 Project the shared linear constraints]
 C --> D[4 Restore a continuous increasing profile]
 D --> E[5 Compare with independent cell choices]
~~~

One lab, dimensionless speed beta, momentum z and rate R with conditional R'=-kz, 0<k<=1. Maintain P072 assumptions except independent closed uncertainty intervals also on each momentum knot with z0=0. One latent value per knot shared between adjacent cells, continuous strictly increasing interpolation. No fixed dispersion, no extrapolated measurements. Test whether y_i=k z_i yields an exact interval projection, including strict endpoints. Give explicit elimination algorithm or an obstruction and a numerical witness comparing exact momenta, shared uncertain momenta and separately relaxed cells. Include impossible boxes, tight endpoints, k=1, k=0 exclusion, overlapping intervals and at least three knots. Independent reconstruction or rational inequalities, prefer exact fractions, absolute tolerance 1e-10 for nonexact controls. Synthetic development data only. Log plan commit, dates, commands, any failures. Budget 15 minutes plus review. Run .venv/bin/python experiments/R124/check.py. Stop with proof or explicit gap and reproducible finite controls.
