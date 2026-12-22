# Independent review · R160 tensor extensions

## Falsification attempt

I checked the boost formulas, the tilted-slice balance, the explicit split, and the proposed energy-condition obstruction against the stated convention `x⁰=ct`. I tried to break the construction at the support boundaries, by changing the sign of the wedge source, and by testing the selected and complement cap momenta on one common cut. I found no algebraic contradiction under the assumptions written in the drafts. `python experiments/R160/tensor.py` passes its symbolic checks.

For stationary `T^{μν}`, the common-slice integral has the stated longitudinal block after the tilted-slice Jacobian `r`; in particular `E−vp∥=r(U+βF_n)`. For a time-dependent selected volume the cap energy includes `+βS_n/c`. Applying the local energy balance and integrating the spatial divergence produces the side-wedge term with the displayed minus sign. With compact support away from `x=0`, the `ξ=−ct/x` constructions are smooth after cutoff. The selected and complement tensors have opposite divergences, and their sum is static dust. For diagonal tensors with zero energy flux, the strict inequalities `a>|z|` and `W−a>|z|` are sufficient for the dominant energy condition; the claimed choice of sufficiently large `M` and then `W` on a fixed compact cutoff range is feasible.

## Conditions that carry the claims

- The stationary result `F=0` needs full stationarity, local conservation, and vanishing boundary energy transport for the *whole volume used in the integral*. It does not force the flux integral of an open selected part to vanish.
- The wedge balance and the explicit countermodels require a fixed spatial region, matched rest-frame preparations, and the same spacetime cut for selected part and complement. Different cuts, moving boundaries, or unmatched endpoint histories add boundary or preparation terms.
- The dynamic split's opposite four-forces are local bookkeeping identities: the complement is prescribed to take exactly the negative divergence. This proves an admissible continuum ledger under the given tensor assumptions; it does not supply a microscopic interaction or an independent dynamical law.
- The all-speed energy obstruction uses a finite total rest energy and DEC for both parts on a shared cap. The exceptional `B=J/2` derivative argument additionally assumes bounded `C¹` tensor data near the limiting cap and permits differentiation under the integral. The momentum-flux/centroid alternatives are explicitly conditional in `full.md`.

The bound `|G|≤A≤W−|G|` follows if the integrated cap four-momenta of each DEC subsystem are future causal and their sum is the total cap vector `(W,0)`. It would not follow from DEC for an arbitrary selected “canonical momentum” that is not the stress-tensor cap momentum. The draft flags this distinction. Simultaneous cuts matter: applying the triangle inequality to different slices would not establish this bound.

## Limitations

`tensor.py` verifies boost identities, exceptional-ratio expressions, and the displayed exchange-force derivatives. It does not check cutoff regularity, positivity/DEC bounds, boundary integrals, or the causal-integral theorem; those are analytical arguments above and require the stated compactness and regularity. I found no evidence that the constructions describe a realized apparatus, a material equation of state, or an actual transfer process. The review only checks internal consistency and the scope of the conditional claims; it is not an independent physical validation.
