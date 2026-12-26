# R593 · Independent check of three mechanical readings

26 December 2026 · stars77 · [frozen target 4](PLAN.md) · [D2-05](D2-05.md). I wrote D1-03 and the R592 stellar checks. I did not draft this force target. I had seen the proposed thresholds before extracting the markers. This review tests the published raster, the algebra and the sensitivity of the conditional exclusion. The authors' time series, phase transfer and per-bin errors were unavailable in this check. Author acceptance remains open.

## What appears in the source

I downloaded the [versioned primary manuscript](https://arxiv.org/pdf/2009.09546v2#page=3) into an empty temporary directory and separately checked the indexed text. SHA-256 6da22b1a4ef1c76dd535d45c83d2c7ce01a00eca42cf881178acc0f9a0c7dd14. Page 1 gives source and test masses $92.1\pm0.1$ and $90.7\pm0.1$ mg. Multiplying fN by $10^{-15}/(90.7\times10^{-6})$ converts to test-equivalent m/s². Carry the mass error as one common multiplicative nuisance. A real torsion readout also couples to the counterbalance. Two gold bodies do not provide a composition difference.

Page 3 Fig. 3b and p. 11 separate weighted red force means, the bootstrap width and the fitted Newtonian trace. The plot is a force reconstruction using weighting from the estimated instantaneous noise, with a 5–75 mHz band. The Newtonian fit follows that representation. Removing its black line avoids direct reuse of the target as an input. An unknown constant force is a necessary nuisance because the device does not resolve static attraction in this channel. The 13.5-hour line fit and the many-run result share data. Neither supplies the error on a digitized contrast. The [journal record](https://doi.org/10.1038/s41586-021-03250-7) describes data access by request. I did not request or recover original logs.

## Independent extraction

I used Poppler's image extraction and an 8-connected component audit, retaining the soft opacity mask for the tick check. Coordinates below are zero-based, y increasing down. Run in a new scratch directory.

~~~sh
curl -fsSL https://arxiv.org/pdf/2009.09546v2 -o signed.pdf
sha256sum signed.pdf
pdfimages -f 3 -l 3 -list signed.pdf
pdfimages -f 3 -l 3 -png signed.pdf extracted
pdftotext -layout signed.pdf work.txt
~~~

First image object 244, 2160 × 1500 RGB and companion opacity plane. Columns with more than eight dark pixels in rows 1347–1363 are grouped at 461–463, 745–747, 1029–1031, 1314–1316, 1598–1600 and 1882–1884 (black channels below 40 and opacity above 160). The centers of the six left-hand ticks from columns 188–204 are 850, 940, 1030, 1120, 1210, 1300. The figure labels therefore support the nominal columns and the nine rows per fN. Using evenly spaced labels is approximate to a raster column. One column is about 1.76 µm.

~~~python
import numpy as np
from PIL import Image
from scipy import ndimage

r, g, b = np.asarray(Image.open("extracted-000.png")).astype(int).transpose(2, 0, 1)
opacity = np.asarray(Image.open("extracted-001.png")).astype(int)
for mask in [(r > 120) & (g < 70) & (b < 55),
             (r > 140) & (r > 3*g) & (r > 8*b) & (opacity > 210)]:
    group, _ = ndimage.label(mask, np.ones((3, 3)))
    for column in (462, 1030, 1599):
        middle = round(np.flatnonzero(mask[835:1330, column]).mean()) + 835
        assert group[middle, column] > 0
        points = np.argwhere(group == group[middle, column])
        print(len(points), points.min(0), points.max(0), points.mean(0))
~~~

With the specified color rule, each selected marker is isolated. The three counts were 76, 91 and 88 pixels. Column spans were 457–467, 1025–1035 and 1594–1604. Row spans were 919–928, 1134–1144 and 1254–1263, reproducing the stated midpoints and $431/239$. As a challenge the average row coordinates of the filled pixels were 923.69737, 1139.00000 and 1258.12500, giving 1.80737. With the second color rule the respective mean rows became 923.73973, 1139.00000 and 1258.22353, giving 1.80552. Both retain the nominal deficit relative to $175/81$. All three use the same picture. Their spread probes digitization only. A bootstrap interval and a force-transfer calibration cannot be estimated from these pixel counts.

## Independent algebra

With $K_p=(1+pr)e^{-pr}/r^2$, direct differentiation gives $\partial_p K_p=-p e^{-pr}$. Thus the p derivative of the force drop across any nonzero ordered interval is negative at positive p. The *fractional* drop is stronger on the farther interval: dividing $p(e^{-pr_i}-e^{-pr_j})$ by the interval drop gives a weighted mean of $p^2r^3/[(pr)^2+2pr+2]$ with positive weight $-\partial_r K_p$. That integrand increases strictly with r for $p>0$. Hence $Q_p$ increases. Expanding $K_p=r^{-2}-p^2/2+p^3r/3+O(p^4r^2)$ at fixed radius confirms the lost second order after subtracting the common offset. Differentiating $\ln[(1+pr)e^{-pr}]$ separately confirms the two-point sign. The shell normalization is $\sinh(p l)/(p l)$ for one shell by integrating between $r-l$ and $r+l$ with the positive Jacobian in separation. For a finite fixed-radius body this multiplier can grow exponentially. At large p the effective attenuation then depends on the strictly positive *gap*. A claim of a fixed effective amplitude at all p would require a separate material premise.

The numerator decreases with increasing $r_1$ and increases with $r_2$. The denominator decreases with $r_2$ and increases with $r_3$. Thus the same extreme corner minimizes all candidate ratios in the admitted independent radius intervals. After eliminating offset and scale, the residual at ratio Q has weights $(1,-1-Q,Q)$ and total absolute weight $2(1+Q)$. For true levels $F_i^{\rm print}+s_i$, the exact minimum common per-level budget at fixed Q is

$$e_*(Q)=\frac{|215.5-119.5Q|}{18(1+Q)}\ \mathrm{fN}.$$

Whenever $Q>431/239$ this is attained by $(s_1,s_2,s_3)=(+e_*,-e_*,+e_*)$. For the reverse inequality exchange signs. The corrected differences retain positive signs since their sum is the observed positive end-to-end difference and the ratio is positive. Matching them determines a positive amplitude and an offset. This confirms sharpness for an independent rectangular allowance. Correlations can forbid that corner. For $p=0$ at the nominal radii $Q_0=175/81$ costs 0.750217 fN. For a positive two-law mixture, writing the far-contrast contribution of the shorter range as $f\in[0,1]$ gives $Q=(1-f)Q_0+fQ_p$. The stated 0.894 bound follows by minimizing each term at the same corner. Signed cancellation, a changing gain or different bin supports without a common effective radius invalidate this fraction argument.

## Adversarial distance change

I evaluated the three closed-form levels at fixed points using 35 decimal digits with mpmath. These are arithmetic checks. In the following rows $p=1$ mm⁻¹, the corner is $(3+\delta,4-\delta,5+\delta)$ mm, and the level allowance is 2.00 fN. The maximum measured ratio under that allowance is $503/167=3.011976\ldots$.

| δ in mm | Minimum Q | Required e in fN | Within force support? |
|---:|---:|---:|---|
| 0.050 | 3.162428 | 2.167674 | no |
| 0.060 | 3.017128 | 2.005950 | no |
| 0.061 | 3.002942 | 1.989531 | yes |
| 0.062 | 2.988817 | 1.973067 | yes |

At 61 µm the radii $(3.061,3.939,5.061)$ and signs $(+,-,+)$ with the unrounded $e_*$ above are an explicit pure finite-range fit. The transition at 2 fN lies strictly between 60 and 61 µm by continuity and strict decrease of the minimizing ratio. This shows why resolving the tracking component at 20 µm alone cannot certify this threshold. A single shared range-zero offset would be a different uncertainty set. The witness relies on alternating bin displacements.

The manuscript p. 14 explains the beginning/end videos, 20 µm tracking scale and untracked motion above 100 µm under adverse conditions. This last number is neither a strict bound nor evidence that this particular 13.5-hour record shifted by 61 µm. Table II p. 18 lists −0.076 for the twice-modulation filter contribution relative to expected gravity. A harmonic transfer can change curvature and cannot be priced by multiplying all three levels by the same factor. A broad **positive** bin average admits a representative radius for each total monotone law. A signed processing kernel can violate even that range property. The 50 µm box gives a valid conditional performance result. Its physical coverage and any model exclusion on the observed run remain open.
