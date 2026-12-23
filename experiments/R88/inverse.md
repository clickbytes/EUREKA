# R88/T01–T04 · Exact range inversion with affine nuisances

## Measurement model and normalization

Assume the frozen conditional exterior model at independently calibrated
radii \(r>a\):
\[
 y(r)=\frac{A e^{-\mu r}+B}{r}+b,\qquad \mu\geq0,
\]
where \(A\) is the unknown signed finite-range response amplitude, \(B\)
is a residual Coulomb/lapse coefficient, and \(b\) is a constant offset.
All three are held fixed over one preparation pair. Multiplication by the
measured radius gives \(L(r)=ry(r)=Ae^{-\mu r}+B+br\). Here \(A,B\) have
length units, \(b,y\) are dimensionless and \(\mu\) has inverse-length
units. Radius uncertainty, radius-dependent gain or pressure drift violates
this model.

## Equal-spaced exact inverses

Let \(r_j=r_0+j d\), \(d>0\), and \(q=e^{-\mu d}\). For known \(b\),
\[
 D_j=L_{j+1}-L_j-bd=Ae^{-\mu r_j}(q-1),\qquad
 q=D_1/D_0.
\]
With three distinct radii and \(D_0\ne0\), the inverse is
\(\mu=-\ln(q)/d\), \(A=D_0/[e^{-\mu r_0}(q-1)]\), and
\(B=L_0-br_0-Ae^{-\mu r_0}\). Physical finite positive range requires
\(0<q<1\); a zero denominator or an inferred q outside this interval
rejects the assumed nonzero-signal model. An observed \(q=1\) with a nonzero denominator is inconsistent.
At \(\mu=0\) or zero amplitude the quotient is undefined.

When \(b\) is unknown, take second differences
\(S_j=L_{j+2}-2L_{j+1}+L_j=Ae^{-\mu r_j}(q-1)^2\). Four distinct
equal-spaced radii give \(q=S_1/S_0\), provided \(S_0\ne0\). Then
\(A=S_0/[e^{-\mu r_0}(q-1)^2]\),
\(b=[L_1-L_0-Ae^{-\mu r_0}(q-1)]/d\), and
\(B=L_0-Ae^{-\mu r_0}-br_0\). Again \(0<q<1\) is required. This is
minimal: with only three samples and four unrestricted unknowns
\((A,B,b,\mu)\), each fixed candidate \(\mu\) generically admits a
solution for \((A,B,b)\). For example, at \(r=1,2,3\), the readings
\(L=(1/2,1/4,1/8)\) arise from \((A,B,b,\mu)=(1,0,0,\ln2)\) and also
from \((A',B',b',\mu')=(27/32,9/32,-1/16,\ln3)\). The original text used the shifted
coefficient \(A^\prime e^{-\mu^\prime r_0}=9/32\) as the amplitude.
[R208/F01](../R208/F01.md) corrects the normalization. Four samples are necessary
for global identification in this measurement class; a vanishing A leaves
\(\mu\) unidentifiable at any number of radii.

An offset-only or zero-signal record is affine in r and has all second
differences zero. It identifies neither A nor \(\mu\); reporting \(q=1\)
as a fitted positive range would be incorrect. At \(\mu=0\), A and B
coalesce into a single constant coefficient, so their separate values are
not identifiable. The inverse range zero is identifiable from four distinct
exact samples only if the nonzero-signal model is maintained and the data
are affine; arbitrary finite-range exponential plus affine cannot match an
affine function at four distinct radii.

## Arbitrary distinct radii: uniqueness and degeneracies

For two positive candidate inverse ranges \(\mu\ne\nu\), equality of readings at
four distinct radii would make
\(F(r)=A e^{-\mu r}-A'e^{-\nu r}+c_0+c_1r\) vanish at four points.
Its second derivative is a difference of two exponentials and has at most
one zero unless it is identically zero: after division by one positive
exponential, the zero equation is a strictly monotone exponential equation.
Rolle's theorem would require at least two zeros of \(F''\), contradiction.
If one candidate inverse range is zero, its exponential term joins the constant;
the other candidate's second derivative has no zero for nonzero amplitude,
again contradicting four roots. Thus four arbitrary distinct calibrated
radii uniquely determine \(\mu\) whenever the observed record has nonzero
exponential amplitude and belongs to the model. Once \(\mu>0\) is known,
\(A,B,b\) are unique: the three columns \((e^{-\mu r},1,r)\) form a
strict Chebyshev system at distinct ordered radii. For \(\mu=0\), only
\(A+B\) and b are determined.

Three readings cannot guarantee range uniqueness: the exact pair above is
an ambiguity at three distinct radii. Duplicate radii add no information.
As radii coalesce, divided differences and the exponential/affine design
matrix become ill-conditioned; exact uniqueness does not imply stable
recovery. When \(A\to0\), curvature vanishes and range sensitivity is lost.
At small positive \(\mu\), \(e^{-\mu r}=1-\mu r+\mu^2r^2/2+\cdots\):
the constant and linear terms are absorbed by B and b, leaving curvature
of order \(A\mu^2\), which explains severe conditioning near zero.

## Verification

`inverse_check.py` reconstructs an exact \(q=1/2\) record with known and
unknown offset, checks signs and range limits, verifies the three-radius
ambiguity, and checks rank/determinants and the four-radius uniqueness
argument's zero-count ingredients symbolically. It also checks near-zero
curvature at high precision. This is an exact-data structural result under
the frozen model; noise, finite precision, unknown radius calibration and
physical transition response require separate evidence.
