# R400 · Does reversing a laboratory velocity measure an intrinsic clock scale?

[Plan](PLAN.md) · [Check](check.py) · E-355. ORR closing contrast. [R370](../R370/NOTES.md) → [R374](../R374/NOTES.md) → [R386](../R386/NOTES.md) → [R389](../R389/NOTES.md) with the response ambiguity in [R394](../R394/NOTES.md). Use R389's notation b for a dimensionless scale exponent, distinct from the velocity fraction β. This trial clock law is not a prediction attributed to STO. Compare the same physical pair of transitions in two controlled preparations.

## F01 · Keep the orientation, change the motion

Let η=atanh |β|>0. Tag the + direction physically and compare inertial passages with signed rapidities ±η along the very same axis. In each run illuminate one velocity class from both directions. Use a common ideal laboratory cone, aligned plane waves, negligible recoil or calibrated line-center correction and the same resolved rest gaps. Assume a response in lab cycles per second divided by rest frequency

    aᵢ(±η)=sech η exp(∓bη+eᵢ(η)),

where eᵢ is an even log departure at the matched magnitudes. This imports the matter coupling and a one-dimensional axis from the R389 model. A coordinate reflection also relabels the orientation. Only a physical reversal against the maintained structure can test a directional law. A drift or a rotating axis during the acquisition can break the setup.

## F02 · Count what the two products give

In each passage write D_±=√[ν_a ν_p/(ν₁ν₂)] using that run's opposite laboratory lasers. Count phase intersections as in R386. Their directional factors multiply to 1−β², cancelling sech² η. Include a residual log calibration error g_± in the product. With e=(e₁+e₂)/2 and l_±=ln D_±,

    l₊=e−bη+g₊,       l₋=e+bη+g₋.

The common frequency unit cancels within each product. The g terms represent differential reference errors, distinct from a change of frequency unit applied to every entry. The antisymmetric contrast is insensitive to an even line shift under the matching assumption. The mean is insensitive to b. Species-dependent odd shifts add to b in the antisymmetric channel. An odd pair that sums to zero is invisible there.

## F03 · Information and controls

For stable g₊=g₋ one obtains b=(l₋−l₊)/(2η) and e+g=(l₋+l₊)/2. The two-row matrix has determinant 2η. At β=0 it loses rank and an apparent velocity reversal changes nothing. At one nonzero magnitude the identification of b assumes the linear law in η. An arbitrary odd term cη(η²−η₀²) is invisible at |η|=η₀. If two unequal magnitudes are tested separately with matched sign pairs, the extracted slopes should agree within joint errors under the single-exponent law. For unequal magnitudes within a pair an unknown even shift need not cancel.

## F04 · Drift competes with the signal

If |g₋−g₊|≤G and independent readout bounds are ε₊ and ε₋ on l, the feasible b interval about the nominal estimate has radius (G+ε₊+ε₋)/(2η). This interval is sharp for the stated rectangular difference errors and unconstrained common intercept. A Gaussian linearized uncertainty for known η has variance [Var(l₊)+Var(l₋)−2Cov(l₊,l₋)]/(4η²). The deterministic and statistical budgets answer different questions.

Repeat plus, minus, plus at three radar times, correcting the plus readings with [R377](../R377/NOTES.md) weights. Under affine log drift across the three acquisitions, constant e, settled preparation and unchanged |η|, the middle reading minus the interpolated plus baseline equals 2bη. If |g″|≤M add MLR/2 to the numerator error budget with L,R the neighboring time spacings. This concerns log products assigned to point times. Actual line fits in finite windows may have different effective weights. R382 gives an example of why integration must be checked. Neither a finite acceleration memory nor an unconstrained change of gain is removed by this algebra.

## F05 · A rejection threshold and its obstruction

With free per-direction gains any b→b+δ can be absorbed by g₊→g₊+δη, g₋→g₋−δη. Even a perfect data set then leaves b unrestricted within the model domain. Conversely a measured |l₋−l₊| strictly larger than the total deterministic nuisance budget would exclude the common metric response plus only even shifts and the specified instrument assumptions. It would leave uncontrolled direction-dependent physics as a competing explanation.

One conditional scale check uses the published [Botermann et al. product, Eq. 4](https://arxiv.org/pdf/1409.7951#page=4), D−1=(1.5±2.3)×10⁻⁹ at β=0.338. Under **extra** assumptions of a fixed positive laboratory alignment throughout the probed interaction, e=g=0, identical odd response of the two transitions, exact nominal speed and the unmodified light model, the arithmetic conversion −ln D/atanh(0.338) gives (−4.3±6.5)×10⁻⁹ to the shown precision. Propagation uses σ_D/(Dη). This one-orientation illustration ignores orientation history, transfer of calibrations, possible speed covariance and additional systematics. It is not a measured bound on a new field. The two laser directions in one run do not constitute a reversed ion preparation. No reversed pair or new limit has been extracted.

**Record, 02:52–02:53 UTC.** Initial temptation to equate two laser directions with two material motions rejected. The return to experiment requires a matched reversed preparation, measured nuisance bounds and a justified relation between lines and the trial clock. The general issue of complete histories is addressed separately in [R384](../R384/NOTES.md).
