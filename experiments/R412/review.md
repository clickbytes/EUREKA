# R412 · Independent total stress audit

E-367 · 2026-12-25 UTC. The R411 worker read [the note](NOTES.md) and ran `.venv/bin/python -B experiments/R412/check.py` at 03:02:59. An independent subluminal coupled mode passed at 03:03:15. The reviewer derived the parent equations in R411.

**Metric variation.** Holding the flux density fixed, write ρ²=−g_ab JᵃJᵇ. The variations of the two J factors contribute +ρ²g_ab δg^ab. The metric variation of their contraction contributes +ρ²u_a u_b δg^ab. Thus the pressure term carries the extra h in K. Dropping the density factor when varying J would spoil the total trace. For co-motion the total energy density is 3KH⁴ in action units, yielding δT⁰⁰/A⁴=12Kp+3hbR. The flux variation is −Gq+hv=−4Kq+hw.

**A coupled mode below c.** Use C=1, F=z^(6/5) at z=1. Then b=1/5, K=h=6/5, G=18/5, D=102/25, λ=1/4 and s²=3/17. For a common factor cos[k(x−st)] set the amplitudes R=1, p=−1/20, q=1/(20s), v=3q, r=17/20. Direct substitution yields sr=v, sq=−p, sv=p+bR. Both 4p+bR and −3q+v vanish, which kills all components of the linear stress in the stated units. The scalar current equation holds because 3Gp+zG′R=−Gq/s. This mode retains a phase response despite the vanishing stress projection. A Lorentz transformation of the zero variation leaves it zero.

**Verdict.** Conditional pass. The decoupling is a first-order stress property in the imported constitutive model. It gives no inference about nonlinear observability, a material thermometer or gravitational dynamics.
