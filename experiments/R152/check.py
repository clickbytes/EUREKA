import sympy as s

q, M, U, eta, delta, a, ap, E = s.symbols(
    'q M U eta delta a ap E', positive=True, finite=True
)
M1, M2, a1, a2 = s.symbols('M1 M2 a1 a2', positive=True, finite=True)

h = lambda x: s.sqrt(1 + x**2)
froot = lambda x: h(x)
ftan = lambda x, c: (1 + c*x)/h(c)
groot = lambda x: 1/h(x)
gtan = lambda c: 1/h(c)
zero = lambda x: s.simplify(x) == 0

# Root and tangent identities, including matching value/slope at contact.
assert zero(froot(a) - ftan(a, a))
assert zero(s.diff(froot(q), q).subs(q, a) - s.diff(ftan(q, a), q).subs(q, a))
assert zero(froot(q) - q*s.diff(froot(q), q) - groot(q))
assert zero(ftan(q, a) - q*s.diff(ftan(q, a), q) - gtan(a))
assert zero(s.diff(M*froot(q/M), M) - groot(q/M))
assert zero(s.diff(M*ftan(q/M, a), M) - gtan(a))

# General independent-contact secant and its q derivative.
B = 1-eta + (M2*ftan(q/M2, a2)-M1*ftan(q/M1, a1))/delta
Bd = s.diff(B, q)
assert zero(Bd - (a2/h(a2)-a1/h(a1))/delta)

# Choose branches from the inequalities, never a manually supplied tag.
def level(M,A,x):
    return M*(h(x/M) if x<=M*A else ftan(x/M,A))
for X,value in [(s.Rational(5,3),s.Rational(13,15)),(s.S(3),s.Rational(4,5)),(s.Rational(55,12),s.Rational(13,15))]:
    assert s.Rational(3,2)<X<s.Rational(16,3)
    assert zero((level(4,s.Rational(4,3),X)-level(2,s.Rational(3,4),X))/2-value)
    A=s.sqrt(56)/13
    assert zero(level(2,A,X)-level(1,A,X)-s.Rational(13,15))
    # Independent all-root witness for these finite settings.
    assert X<2*3 and zero(level(2,3,X)-level(2,4,X))
assert zero(s.diff(q/h(q),q)-1/h(q)**3)
assert zero((q/M2-a1).subs(q,M2*a1))
# Variable contact chain rule and the smooth equal-endpoint bump example.
fa = ftan(q/M, a)
fixedp_general = 1-eta + eta*gtan(a) + M*ap*s.diff(fa, a)
assert zero(fa-q*s.diff(fa,q) - gtan(a))
assert zero(fixedp_general - (1-eta+eta*(fa-q*s.diff(fa,q))+M*ap*s.diff(fa,a)))
assert zero(s.diff(fa, a) - (q/M-a)/h(a)**3)
U1, U2, kappa = s.symbols('U1 U2 kappa', real=True)
abump = s.symbols('a0', real=True) + kappa*((U-U1)*(U-U2)/E**2)**2
assert zero(abump.subs(U, U1)-s.symbols('a0', real=True))
assert zero(s.diff(abump, U).subs(U, U1))
assert zero(s.diff(abump, U).subs(U, U2))

# Zero-coupling and no-switch boundaries are explicit limiting controls.
assert zero((1-eta+eta*groot(q)).subs(eta, 0)-1)
root_B = 1-eta + (M2*h(q/M2)-M1*h(q/M1))/delta
assert zero(s.diff(root_B,q) - (q/M2/h(q/M2)-q/M1/h(q/M1))/delta)
print('PASS R152 exact secant, derivative, supplied values, finite all-root example, variable-contact response and boundaries')
