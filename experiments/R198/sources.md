# R198 · Source audit and F05 alternatives

[Plan](PLAN.md) c7adb0126e5d4ea3ea8f30db789c33f3a8bf5989. EUREKA inputs 8c0269ffc3584d88e755c78b80fdcb6325e3beac. [STO S1–S4](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/scale.py#L3-L23) includes an assumed link between masses and rates. [STO E3](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/correspondence.py#L25-L27) gives the full-cycle convention. Neither fixes every transition law.

## F01–F04 · Which hypothesis is tested?

Use [R178](../R178/RUN-001.md) for proper time in seconds along a timelike path. Each column covers the same events for all species. Frequencies in Hz integrate against dτ to real unwrapped cycles. In a flat inertial lab dτ = dt/γ. No remote reception time or phase wrapping is included.

With νᵢ(τ) = fᵢ λ(τ), fᵢ positive constants in Hz and λ a positive dimensionless common modulation, ideal counts including gains are

$$
C_{ij}=a_i f_i b_j\int_j \lambda\,d\tau .
$$

Gains aᵢ and bⱼ are positive and dimensionless. [R196](../R196/RUN-001.md) explains why a common modulation enters the integrated weight. Here it becomes one column factor. Known equal intrinsic rates impose equal rows only if relative row gains are known and corrected. Free column factors exclude constraints based on independently known exposure ratios.

Take natural logs of counts in units of one cycle. As in [R193](../R193/RUN-001.md), the error box permits every combination of raw log deviations within its limits. Differences sharing a cell cannot choose that cell independently. [R197](../R197/RUN-001.md) gives a separate two-scale affine model. Exact rank one can occur in both models. A nonzero three-row minor excludes the affine model on exact counts. A noisy determinant alone supplies no sharp tolerance.

## F05 · Distinguish response from kinematics

Take two successive one-second proper windows on an inertial worldline at rest. Let the first transition run at 1 Hz and the second at 1 Hz then 2 Hz. This gives rows (1,1) and (1,2). The same data arise under R197 with coefficient rows (1,0) and (0,1), κᵢ = 1 Hz/J, Λ = 1 J and v changing from 1 to 2 J. Both descriptions use ordinary proper time. Failure of fixed relative response identifies neither a unique coupling nor a change of spacetime kinematics.

Conversely, even an exact fit can hide a changing rate ratio. For any finite windows choose a positive-length subinterval inside one window with no window endpoints in its interior. Add to one rate a sine of one complete period there and zero outside, with amplitude smaller than its original constant rate. Every window contains the whole perturbation or none of its interior, so all integrated counts stay fixed. This is the [R194 finite-window obstruction](../R194/RUN-001.md).

**Negative controls.** Two constant 1 Hz clocks also give (1,1) and (1,2) if only the second clock samples two seconds in the second column. Alternatively multiply just that cell by two. With completely free cell gains any positive array can be reproduced by scaling each nominal cell separately. Both controls violate the joint test premises.

A next question is how much joint log error permits a positive two-scale affine fit with specified composition rows and free row and column gains.
