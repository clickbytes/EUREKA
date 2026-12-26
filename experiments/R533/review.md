# Independent review · R533

## Mandatory

No algebraic correction found under the stated one-field, calibrated, source-free canonical model. With `x=φ/M`, both `x` and `u` are dimensionless, `g=u_x` and `P=g²` are dimensionless, and `D=Ẏ/k=g ẋ` has units time⁻¹. Thus `K=ẋ²/2=D²/(2P)` has units time⁻². For `W=V/M²`, `W`, `K`, `B`, and `W_u` have units time⁻² (natural units). Differentiating gives `B=(P_u/2)ẋ²-gW_x`, hence the boxed expression has the stated sign and dimensions.

The zero branches are handled correctly: `P>0,D=0` gives zero speed and `W_u=-B/P`; `P=0` forces `D=0` for finite speed and the regular-branch formula cannot be divided through. The constant clock offset disappears under derivatives, whereas an offset in absolute `P` does not cancel in `D²/(2P)`. The multi-field expression is only a lower bound, with invisible transverse kinetic energy.

The repeated-state witness is consistent: `x(±T)=0`, `ẋ(±T)=2/T`, but `−ẍ(±T)=±6/T²`; with `H=0` it requires two different values of a single-valued `W_x` at the same `x`. The energy identity `d(K+W)/dt=−6HK` is correct. The quadratic control gives `P=2Cu`, `W_u=m²/C`, and node value `B=Cẋ²`; `m²/C` has units time⁻².

The source extension is conditional. Recovering `P` requires the R525 absolute force calibration and common-gradient assumptions; stable channel offsets, unmatched epochs/gates, extra drivers, external forces, or a mismatch between the local field and homogeneous field invalidate the reconstruction. The notes state these restrictions and do not claim a measured potential.

## Optional

- Say `W_u` is only a derivative on the visited regular branch; the additive constant in `W` and the horizontal shift from `Y₀` remain unmeasured.
- At a node with known nonzero `u_xx`, `B=u_xx ẋ²` gives speed squared, but it does not by itself define `W_u` there. The note's distinction is right and could be kept adjacent to AE5's node statement.
- The checker verifies the force algebra and chosen trajectory, not the smooth-record premise, absolute `P` calibration, or cosmological equation of motion. The execution record correctly limits its claim.
