# R598 · Independent source challenge · orbit, alloy and exterior transfer

26 December 2026 · reviewer modulus77 · [frozen transfer question 1](TRANSFER-PLAN.md) · [geometry](P188.md) · [six-level price](D5-04.md) · [local sign](D2-02.md). Retrospective. I wrote the separate proton-reader target. This checks a leading signed inference using the flight materials and a stated strength convention. I read the primary experiment articles and the historic calculation in the pinned theory tree. I recomputed the arithmetic with independent scalar expressions. I ran no upstream program or field simulation. This is a declared performance allowance, without a new fit, simultaneous coverage claim, material assay, orbit reconstruction or owner ruling.

## Signed primary data and transfer premise

[Touboul et al., final MICROSCOPE report, Eq. 1, Table I p. 2, Eq. 5 p. 5](https://arxiv.org/pdf/2209.15487#page=5) define the ratio of acceleration difference to the mean and report the Ti-alloy **minus** Pt-alloy convention. The SUEP outer mass is Ti/Al/V, 0.300939 kg. The SUEP inner mass is Pt/Rh, 0.401706 kg. The Pt/Rh versus Pt/Rh SUREF reference is a separate instrument control. The raw inner-minus-outer servo convention must be converted before using the published material result. With inward physical acceleration positive, the printed reader and the [historical reproduction](../R591/D2-05.md) are
$$
\eta_{\rm T,P}=(-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst})10^{-15}.
$$
The paper labels the statistical scale at one standard deviation. For direct comparison to [STO, N2–N3](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#L148), I quote the numerical convention from [the pinned primary calculation, lines 30–35 and 90–126](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/core_numbers.py#L90):
$$
E_\eta=\left(1.5+2\sqrt{2.3^2+1.5^2}\right)10^{-15}=6.9918120871\ldots\,10^{-15}.
$$
This prescription combines the two component scales in quadrature. Linear charging of *each* full quoted component twice instead gives $9.1\times10^{-15}$. The central reading is common to both price rules. Neither stress rule constructs a new formal confidence support from the two printed scales. A residual unpriced projected acceleration, uncertain sign, source charge cancellation or fitted profile correction must be propagated separately.

Let $Z=\ln(v/\Lambda)$, define radial coordinate r increasing outward, positive depth $U=GM_\oplus/(rc^2)$ and define $g=GM_\oplus/r^2$ to leading order. Then $\partial_r U=-g/c^2$. Under the slow S2–S3 rest reader with identical source projection, independently held material responses and ordinary background removal,
$$
\Delta a_{\rm in}=c^2\Delta f\,\partial_r Z,\qquad
\eta=\frac{c^2\Delta f}{g}\partial_r Z
=-\Delta f\,\beta_{\rm loc},\qquad \beta_{\rm loc}=\frac{\partial_r Z}{\partial_r U}.
$$
This uses the inward physical difference. In [Damour and Donoghue, Eqs. 111–112 p. 38](https://arxiv.org/pdf/1007.2792v2#page=38) the positive-depth convention gives $Z-Z_\infty=-D_qU$ to first order in the held universal source approximation. Hence $\beta=-D_q$ and $\eta=+\Delta fD_q$. The subscript on this *coupling product* is unrelated to the dimensionless inverse range used below. The historical unsigned price is invariant to this distinction. Quoting the signed DD coefficient as the derivative with the same positive-depth sign would reverse it. If the measured mean force is $g_{\rm meas}=(1+\xi)g$, retain $(1+\xi)$ in the conversion from measured eta or define the depth with the transferred measured gradient instead. The nominal prices here take $\xi=0$. No shift in the common scale follows from differential acceleration alone. Near a zero mean retain the raw acceleration reader.

## Material calculation · elemental substitution challenged

[Touboul et al., first-results apparatus paper, §2.2.2 and Table 1 p. 7](https://arxiv.org/pdf/1909.10598v1#page=7) identify the actual test-body constituents and the measured platinum isotopic sample. The [final comparison, Table I and nearby text](https://arxiv.org/pdf/2209.15487#page=2) retains the alloy labels. [Damour and Donoghue, Eqs. 71–76, pp. 21–22, Eqs. 86–88 p. 27 and Table 1 p. 28](https://arxiv.org/pdf/1007.2792v2#page=22) distinguish their fuller atomic expressions from the leading simplified charges. To test the same response convention as the [held STO implementation, lines 47–86](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/core_numbers.py#L47) I use $F_A\simeq1$, mean A, a fixed fine structure constant and equal log responses of the electron mass, mean light-quark mass and their up/down difference with respect to the declared scale X. I use
$$
t=(A-2Z_n)/A,\quad
f=0.093-0.036 A^{-1/3}-0.020 t^2-0.00014 Z_n(Z_n-1)A^{-4/3}+0.0017t+0.00055Z_n/A.
$$
Here $Z_n$ denotes nuclear charge number. A is the paper's effective nuclear count, not the radial design radius. Mass-weighting a charge follows by differentiating $m_{\rm body}=\sum_i m_i$ for held species count. It gives $\partial\ln m_{\rm body}=\sum_i(m_i/m_{\rm body})\partial\ln m_i$. Alloy binding and work-function effects beyond this decomposition require separate corrections. The sensor masses themselves do not weight one another's acceleration because the observable has already divided out inertial mass.

| Constituent | A | $Z_n$ | Calculated f | Outer mass fraction | Inner mass fraction |
|---|---:|---:|---:|---:|---:|
| Ti | 47.9 | 22 | 0.0829739582 | 0.90 | 0 |
| Al | 27.0 | 13 | 0.0810307133 | 0.06 | 0 |
| V | 50.9 | 23 | 0.0831373286 | 0.04 | 0 |
| Pt | 195.1 | 78 | 0.0858071943 | 0 | 0.90 |
| Rh | 102.9 | 45 | 0.0848820373 | 0 | 0.10 |

I obtain $f_{\rm outer}=0.082863898291$ and $f_{\rm inner}=0.085714678625$. In outer-minus-inner order the signed strong average-mass, isovector and electron contributions to the contrast are respectively −0.002688964583, −0.000193043352 and +0.000031227601. Thus
$$\Delta f_{\rm alloy}=-0.00285078033412,\qquad
\Delta f_{\rm pure}=-0.00283323616478.$$
The matched weak-profile central slope $\beta=-\eta/\Delta f$ with alloys is $-0.52617\times10^{-12}$, statistical scale $0.80680\times10^{-12}$ and systematic scale $0.52617\times10^{-12}$. The $E_\eta$ price gives

| Convention | Conditional upper $|\beta_{\rm loc}|$ at orbit | Inverse-law price at $U_R=6.96\times10^{-10}$ |
|---|---:|---:|
| Pure Ti versus pure Pt, full three terms | $2.4677830\times10^{-12}$ | $1.7175770\times10^{-21}$ |
| SUEP specified mass fractions, full three terms | $2.4525959\times10^{-12}$ | $1.7070067\times10^{-21}$ |
| Same alloys, linear double charge for each uncertainty | $3.1921085\times10^{-12}$ | $2.22171\times10^{-21}$ |

The change from ideal elements to the quoted mixtures tightens the inferred ceiling by 0.6154% on the declared formula. The source-stage round $2.5\times10^{-12}$ and $1.7\times10^{-21}$ stand as approximate scales. A division by $0.01028-0.00695=0.00333$ instead would give $2.10\times10^{-12}$. That subtraction takes only the simplified Table 1 $\hat m$ channel. It would drop the asymmetry correction and other held channels and hence change the test.

**Material error challenge.** For the p. 7 six measured Pt isotope fractions, weight each by its integer nucleon count before normalizing the Pt response, because the publication gives molar entries. The quotients sum with rounded input 0.999997 in the molar chart. Using counts $(190,192,194,195,196,198)$ and printed molar entries $(0.000117,0.00782,0.32863,0.33776,0.25210,0.07357)$ gives $f_{\rm Pt}\simeq0.08580654890$ in this approximate charge law. Keeping the rest unchanged and weighting the Pt term by 0.90 shifts the signed contrast toward zero by about $5.81\times10^{-7}$. This isolated substitution gives $|\beta|\le2.45310\times10^{-12}$ by the same budget. It does not account for the other isotope distributions. A one-percentage-point **design** substitution Ti to Al would instead move the signed contrast by $-1.94324\times10^{-5}$. Moving one percent of total inner mass from Pt to Rh moves the signed contrast by $+9.25157\times10^{-6}$. The opposite signs follow from subtracting the inner member.

These numbers test the convention rather than the accuracy of the nuclear model. In particular Damour and Donoghue's discussion preceding their composition formulas describes an uncertain light-quark binding estimate. No probability for the STO transfer is inferred from agreement with the simplified table. The −0.036 term alone contributes −0.00367540 to the nominal alloy contrast. Varying just its magnitude by 20% changes the illustrative slope price between $1.9498$ and $3.3047$ in $10^{-12}$ units. This is a single-parameter removal test. If the externally budgeted error on $\Delta f$ in absolute units is z, replace the nominal denominator in every ceiling by $\max(0,0.00285078033412-z)$. At zero lower denominator no finite slope price follows. A variable fine structure constant would add another projected contrast, about −0.00193582 on these alloys using DD Eq. 76. It must not be added as an independent nuisance if already counted in the same nuclear transfer. A matched scalar with the same charges would have the same prices.

## Orbit to exterior support

[Mission paper, p. 13, orbit design](https://arxiv.org/pdf/1909.10598v1#page=13) gives the nominal orbital semimajor axis 7090 km, eccentricity $1.4\times10^{-3}$, and the quoted altitude 710 km. Use $r_o=7.090\times10^6$ m for a circular **price comparison**, $R=6.371\times10^6$ m as the independent proxy reference for the [centimetre illustration](D2-02.md), $U_R=6.96\times10^{-10}$ as declared by N3. The altitude 710 km and this R do not add exactly to the semimajor axis. Geoid, local radius and exterior support need their own determination. A polar path is not a laboratory sphere. The reported agreement in η is a geocentric modulated fit. It becomes a local source derivative only on the indicated static, shape- and transfer-held assumptions.

Define $D_{\rm price}=E_\eta/|\Delta f_{\rm alloy}|$ and $Z_{\rm price}=D_{\rm price} U_R$. On a common spherical exterior source at independent scale a let
$$
Z-Z_\infty=B\frac{a}{r}e^{-r/\lambda},\qquad q=a/\lambda,\qquad
\eta(r_o)=-\Delta f\frac{B}{U_R(R/a)}(1+z_o)e^{-z_o},\quad z_o=q r_o/a.
$$
This follows by differentiating the level in r and multiplying by $c^2/g_o$ with $g_o=GM/r_o^2$. The units of $U_R,B,q,\eta,z_o$ are one, while $\partial_r Z$ is in m⁻¹. A fixed source form factor at a given range may enter B once. If that form factor is a new angular function or if test bodies screen differently its transfer must be supplied anew. No ratio of a total force on one gold arm to its mode mass enters this derivation. Neither a laboratory attractor nor the Sun inherits the Earth's source normalization by default.

For inverse range parameter zero the surface magnitude of the anomalous log shift is at most $1.7070067\times10^{-21}$ at R in the model. The same shift at $r_o$ costs $1.5338984\times10^{-21}$. The local slope magnitudes there are respectively $Z_{\rm price}/R=2.679339\times10^{-28}$ m⁻¹ and $Z_{\rm price}R/r_o^2=2.163467\times10^{-28}$ m⁻¹. Multiplying the surface slope by $c^2$ with $c=299792458$ m/s gives $2.40807\times10^{-11}$ m/s² **per unit independent contrast**. The ground-to-orbit scale variation instead costs $Z_{\rm price}(1-R/r_o)\simeq1.73\times10^{-22}$. Across 1 cm near the surface the same shape would cost about $2.68\times10^{-30}$ before material gain. Offset at infinity, local slope and laboratory applied difference are three different readers.

**Six registered coordinates.** The [six-level contrast](D5-04.md) uses inverse coordinates $s=1+i/5$, so the physical radii run **from a to a/2**. The entire profile is exterior only for $a>2R$ in the spherical proxy. Using $a=6371$ km would bury the inner three-million-metre end. On the declared supports the inverse coefficient must satisfy
$$|B|\le D_{\rm price}U_R R/a <8.535034\times10^{-22}.$$
This is a ceiling on the log-driver amplitude at s unity. The full inverse excursion on s from 1 to 2 has that same magnitude, independent of the constant background. For a finite branch with $1\le q\le 2$, if the same nominal orbit tests that exterior radial law with unchanged charges, then
$$
|B|\le D_{\rm price}U_R(R/a)\frac{e^{z_o}}{1+z_o}
<1.229257\times10^{-21}.
$$
The strict upper edge follows since $R/a<1/2$, $z_o<r_o/R$ and $e^x/(1+x)$ is increasing for $x>0$. At q zero this reproduces the inverse expression. At $a=2.1R$ the finite upper costs on B are $9.0259\times10^{-22}$ and $1.13886\times10^{-21}$ at q one and two. The actual field difference multiplies B by $2e^{-q/2}-e^{-q}$, respectively about 0.84518 and 0.60042. Thus the illustrative floor $4\times10^{-14}$ would demand more than $3.25\times10^7$ times the maximum finite **coefficient** here, and $10^{-8}$ over $8.1\times10^{12}$ times. Neither budget can be held as an Earth normalization under this restricted coupling. An unrelated charge, source law, screened field or response with independent direction requires another test. In particular q here compares a profile at a chosen physical normalization, not an inverse length in mm or a separate apparatus reader.

**Finite transfer failure.** At fixed physical range $\lambda$ put $z_R=R/\lambda$. Relative to the inverse prices at R, the nominal orbital reading bounds the hypothetical exterior continuation at R by the factors
$$
{\rm level}:\ \frac{e^{(r_o-R)/\lambda}}{1+z_o},\qquad
{\rm slope}:\ \frac{(1+z_R)e^{(r_o-R)/\lambda}}{1+z_o}.
$$
The level transfer assumes the same zero at infinity. For $\lambda=R$ the factors are 0.529837 and 1.059675. At $\lambda=100$ km they are 18.44 and 1193.49. The latter witness has a level cost around $3.15\times10^{-20}$ and slope cost around $3.20\times10^{-25}$ m⁻¹. The weak exterior effect can remain small while violating the naive inverse envelope by large factors. That short branch is outside the held six-point $1\le q\le2$ design. A field normalized as $Z_R(R/r)e^{-(r-R)/\lambda}$ can be weak on the exterior even for an enormous formal coefficient B defined at a fictitious source center. Unless a calibrated source model bounds the exterior coefficient, the two ratios are unbounded as $\lambda\downarrow0$. This limit demonstrates loss of a uniform transfer. Beyond weak excursions use a different inference problem.

**Gate exception.** With constant calibrated charges and normalized positive weights on orbital distances the exact sensitivity denominator is the weighted mean of $(1+r/\lambda)e^{-r/\lambda}$. It is bounded below by the value at the largest registered radius. If integrating the original accelerations instead of their local quotients, charge the extra $1/r^2$ prior and normalization as part of the exposure. With nominal eccentricity 0.0014, replacing $r_o$ by its apogee value would lower that shape multiplier by about 0.0821% at $\lambda=R$ and 9.32% at 100 km. For a finite-range hypothesis the signed acceleration estimate, masks and moving orbit must be projected through the original response. The article's narrow orbital-fit uncertainty is not a signed normalized probability for all force templates. A kernel that cancels the nuisance profile, a second source with opposite charge or a contrast tending to zero can erase the bound. A generalized denominator cannot be inferred by dividing two fitted values assigned to the same acceleration trace.

**Disposition.** [The publication](https://arxiv.org/pdf/2209.15487#page=5) prices the Ti/Pt combination. The real alloys change the element proxy by less than one percent within the chosen approximate charge prescription. The independently imposed material law, the joint error convention and the source geometry set the scope of the numbers. **No go on the registered terrestrial amplitude at these specified nominal costs.** No profile transfer from a screened, transient, multisource or arbitrarily short-range rival has been established. A nominal gain below the cost floor leaves the empirical branch unresolved. No observational exclusion of STO follows.
