# R592 · What has to be measured independently?

[Protocol](PLAN.md) · [Verification](RUN-001.md) · [Earlier Atlas work](../../FINDINGS/session-76.md). Session 77, E-548. Five retrospective analytical comparisons. Source locators, uncertainties and fit restrictions are in L10 of each file. No historical card changes.

| Target | Independent input | Surviving decision | Challenge |
|---|---|---|---|
| [D7-05](D7-05.md) | Rotation-specific stellar calculations and timing mass | Hyperonic I needs at least 0.29 solar masses beyond its stressed envelope under the monotone transfer. Hyperonic II survives the same conservative screen. | [Spin and support](review-stars.md) |
| [D7-01](D7-01.md) | Orbital mass and atmospheric helium limit | Replacing carbon with oxygen leaves the ideal electron fraction fixed. Changing the core neon fraction changes the cap without moving the atmospheric constraint. | [Core and shell](review-stars.md) |
| [D9-02](D9-02.md) | Tensile stiffness and transverse contractions | Paired static rows imply 151.50 GPa in the ideal conversion. A dissipative solid with matching relaxed tensor changes the echo delay. | [Transfer](review-material.md) |
| [D5-04](D5-04.md) | Signed optical responses and caesium comparison | A known projection cancels the leading electronic alpha term. A nuclear moment and a mass ratio have identical response columns. | [Clock signs](review-transfer.md) |
| [P188](P188.md) | Prescribed solar profiles | A radial slope and central acceleration agree after an amplitude change. An additional radial level can recover profile shape under a bounded linear clock response. | [Range](review-transfer.md) and [time support](review-material.md) |

## What survives a change of source?

Write B for the signed central clock scale in the [range challenge](review-transfer.md). The two weighted differences are $B(h+e^{qh}-1)$ and $B(h+1-e^{-qh})$. Provided the sum is nonzero, dividing their difference by their sum removes B. This removes an additional calibration compared with joint force normalization. It also removes access to the overall source strength. A separate force comparison with independently known charge ratio still checks the model.

For $0<h<1$ and $q\ge0$, the shape starts at zero and tends to one as q increases to infinity. Its first derivative is
$$\frac{h(h\sinh(qh)+\cosh(qh)-1)}{(h+\sinh(qh))^2}.$$
The numerator is strictly positive in the interior. This independently checks the reviewer extension. Near q zero the shape is $q^2h/2+O(q^3)$ at fixed h. Inverting near zero amplifies small additive error. At large q the original signed amplitude can become arbitrarily small. For known q use the undivided residual $W(h+\sinh(qh))-(D_-+D_+)(\cosh(qh)-1)$ and its original covariance. A freely varying nonlinear reader defeats even noiseless shape identification. On a compact exterior interval each profile with finite q is strictly decreasing. A reader composed with $F_{q_1}\circ F_{q_2}^{-1}$ reproduces the first profile from the second. Its derivative remains positive. Bounding the reader curvature is a physical premise.

## Disputes and next measurement

The first clock replay gave an uncancelled cross term −1108 S Y/601 for the draft weights. The coordinator rejected that formula and its variance and requested a second look after correcting both. The material review corrected table attribution and two transverse fit IDs. The independent reviews are internal to the agent team. Original committees and owner decisions stay open.

Next test whether a second curvature ratio distinguishes one exponential from mixtures, which sample masks retain it, how much calibration nonlinearity it tolerates, whether signed clocks transfer to a single field and which observed record can actually be replayed. Keep R587 available to the N12 thread.
