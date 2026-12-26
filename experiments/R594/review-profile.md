# R594 · Five force levels under a color mask and a free zero

26 December 2026 · reviewer modulus77 · [target 4](PLAN.md) · [profile being challenged](D2-05.md). I developed the earlier R593 three-marker extraction and R594 mechanical challenge. I did not write the R594 five-level analysis. This review is independent of its execution, with shared development data and a known three-level mask. It is not a second acquisition or an external peer review.

## Instrument and raster

I rechecked [Westphal et al., version 2, Fig. 3 on page 3 and force inference on pp. 10–11](https://arxiv.org/pdf/2009.09546v2#page=3). Panel b displays weighted mean levels. The black inverse-square fit and gravity reference are unsuitable as marker centers. The reported bootstrap band does not determine the covariance of these levels after calibration. I used the page-3 RGB image and opacity plane from my own Poppler extraction, matching the article fingerprint in L7. I checked integer pixels with Pillow on the unresized raster.

- Rows 1347 and 1355 at channel maxima below 50 give five dark runs of width three centered at columns 462, 746, 1030, 1315 and 1599 in the selected span. The left ticks at column 195 occupy triples centered at rows 850, 940, 1030, 1120, 1210, 1300. The upward ordinate sign and nine pixels/fN follow.
- The L7 rule gives counts $(76,91,91,26,88)$ and sums of the accepted pixel row numbers $(70201,95095,103649,31523,110715)$. The mid-extents reproduce $(393,150,-38,-180,-277)/18$ fN. Using the second rule with opacity gives counts $(73,89,89,25,85)$ with unchanged vertical extremes. All five tick windows are disjoint.
- Under eight-pixel adjacency the primary component sizes in tick order are $(76),(91),(91),(3,23),(88)$. At 4.5 mm I confirm the symmetric edge colors at column 1315 on rows 1205 and 1215, with lighter pixels at rows 1204 and 1216. The dark crossing hides the center. Two small red pieces are compatible with one crossing disk, yet not an independent observation of its center. In a deliberately harsh removal test replacing the R > 120 rule by R > 175 while retaining G and B cuts erases the fourth marker entirely and leaves only two pixels on each other tick. Such a cutoff also destroys the controls and cannot justify choosing a survivor as the true center.

## Independent finite certificate

For each candidate I minimized a convex piecewise-linear function of one positive gain without taking the dossier's ratio of drops. I used the printed tick coordinates, the stated radius boxes, and a fresh evaluation of K at both endpoints. Let $\ell_i=K(x_i+d)$ and $u_i=K(x_i-d)$. At gain a the **unclipped** least allowance is
$$
g(a)=\tfrac12\left[\max_i(y_i-a u_i)-\min_j(y_j-a\ell_j)\right].
$$
The offset is the midpoint between these extrema. The slope can change only at crossings among upper lines or among lower lines. For the decreasing observations the slope at zero is negative from $-u_1+\ell_5<0$ and at large gain positive from $-u_5+\ell_1>0$. An optimum therefore occurs at one of the positive same-family crossings. I used the following deterministic computation on the printed levels and repeated it after the ablations below. This enumerates exact candidate supports arithmetically, with ordinary floating evaluation of the reported prices.

~~~python
from math import exp

def audit(x, y, d, p):
    def k(r):
        return (1 + p*r) * exp(-p*r) / r**2

    low = [k(r + d) for r in x]
    high = [k(r - d) for r in x]
    cases = []
    for h in (low, high):
        for i in range(len(x)):
            for j in range(i + 1, len(x)):
                a = (y[i] - y[j]) / (h[i] - h[j])
                if a <= 0:
                    continue
                left = max(v - a*u for v, u in zip(y, high))
                right = min(v - a*l for v, l in zip(y, low))
                cases.append((max(0, (left-right)/2), a, (left+right)/2))
    return min(cases)
~~~

The two prices in fN are as follows for the registered midpoint extraction. This separate enumeration matches L9–L10.

| d in µm | Inverse | Pure p = 1/mm |
|---:|---:|---:|
| 0 | 0.965065 | 3.262807 |
| 20 | 0.451225 | 2.693125 |
| 42 | 0.005207 | 2.293883 |
| 43 | 0 | 2.278258 |
| 50 | 0 | 2.167674 |
| 60 | 0 | 2.005950 |
| 61 | 0 | 1.989531 |

At zero width the inverse-law amplitude is $(335/9)/(1/9-1/25)=8375/16$ fN mm². The ratio $(1/9-4/49)/(4/49-1/25)=325/459$ fixes the positive, negative, positive residual pattern on levels 1, 2 and 5. The amplitude and offset there reproduce $13619/14112$ fN. Negative gain would reverse the law. Allowing one gain per level removes this check. At 61 µm with the printed rounded finite witness, the model-minus-display residuals at the selected endpoints are approximately $(+1.9895304,-1.9895312,+1.9895304)$ fN on levels 1, 3 and 5. At the second level the two radial endpoints give −0.8523 and −4.4721 fN, at the fourth +0.08336 and −0.83782 fN. Both intervals admit readings within 2 fN. A rounded witness should only be used with the slack of the 2 fN gate. The exact minimizer governs equality at the least price.

## Challenge to the fourth marker and the other four

Removing the 4.5 mm level leaves the same printed-center optimum at zero radius width for both laws. At 50, 60 and 61 µm the finite-law prices survive deletion and both endpoints of the allowed fourth-marker span. For a fixed $A=545.1,\ b=-36.9$ the inverse solution at the two extreme readings of level four lies between 4.455772 and 4.548766 mm. These extrema remain within the 50 µm box. However changing only the fourth level to $-95/9$ fN raises the inverse prices at 0, 20, 42 and 43 µm to 0.9836735, 0.4725909, 0.0480046 and **0.0299420** fN. Even with the original other four levels, the 43 µm zero-cost conclusion fails for this end of the visible span. Its first zero occurs near 44.65 µm instead of 42.28 µm with the registered midpoint. Convexity at fixed radius support controls the maximum across the span. It does not imply a common interior witness at every smaller d.

**Alternate convention obstruction.** To avoid singling out the fourth point I used the unweighted means of **all five** surviving red masks in the first bullet calculation, keeping the original tick calibration. Set $y_i^*=(1120-\mathrm{sum}_i/\mathrm{count}_i)/9$ fN. Forces from these means are risky because of obscured ink. They serve only to challenge an unqualified graphical precision claim. With the convention changed uniformly, the finite-range cost is 2.154480 fN at 50 µm, **1.993032 fN at 60 µm**, and 1.976641 fN at 61 µm. The inverse law already reaches zero at 42 µm. In particular the 60 µm boundary at 2 fN can switch even though changing just the fourth reading cannot switch it. The endpoint means change by roughly −0.022 and +0.042 fN. At 60 µm the minimizing p = 1/mm corner has ratio Q 3.017128. Check the signed active expression $[Q(y_3-y_5)-(y_1-y_3)]/[2(1+Q)]$ using Q at (3.060, 3.940, 5.060) mm. Increasing the far force lowers this cost while decreasing the near force raises it. The former change dominates. This is a sensitivity audit, not a proposal to replace the frozen midpoint rule. Charge alternative center conventions once within a common allowance.

**Disposition.** Conditional pass for the displayed marker extraction, ordered box formulas, and the 50 µm case under declared joint bounds. The endpoint 60/61 µm distinction is reproducible under the declared convention but sensitive to other center conventions. Unknown common geometry, source averaging, signed transfer and shared acquisition preclude assigning a physical exclusion at these tolerances. I have not independently inferred the true radii, raw plotted means, uncertainty support or a composition charge.
