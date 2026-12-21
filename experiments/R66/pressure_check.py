"""Independent symbolic and geometric controls for R66/T05."""
import sympy as sp

def validate_width(width):
    if width <= 0:
        raise ValueError("plate width must be positive")
    return width


M, G, L, S, x, x0 = sp.symbols("M G L S x x0", nonnegative=True)

# Symbolic integration on the two regimes.
J_short = sp.integrate(M - G*x, (x, 0, M/G))
J_long = sp.integrate(M - G*x, (x, 0, L))
assert sp.simplify(J_short - M**2/(2*G)) == 0
assert sp.simplify(J_long - (M*L-G*L**2/2)) == 0
assert sp.simplify((sp.sqrt(2*G*S))**2/(2*G)-S) == 0
assert sp.simplify((S/L+G*L/2)*L-G*L**2/2-S) == 0
assert sp.simplify((G*L)**2/(2*G)-G*L**2/2) == 0

# Independent area evaluation: integrate a clipped linear cone by its support.
def cone_area(peak, slope, span):
    if slope == 0:
        return peak * span
    support = min(span, peak / slope)
    return peak * support - slope * support**2 / 2

# Numerical rational controls in both regimes and at the crossover.
for slope, span, peak in [(2, 3, 1), (2, 3, 6), (2, 3, 2), (0, 3, 4)]:
    area = cone_area(peak, slope, span)
    if slope == 0:
        assert area == peak*span
    elif peak <= slope*span:
        assert area == peak**2/(2*slope)
    else:
        assert area == peak*span-slope*span**2/2

# For an interior peak, the forced cone area equals the left and right
# edge-cone contributions. Each side is monotone in available side length,
# hence its minimum over x0 is at an endpoint. Check representative grid.
def one_side_area(peak, slope, span):
    return cone_area(peak, slope, span)

for peak, slope, span in [(1, 2, 3), (6, 2, 3), (2, 2, 3), (5, 1, 2)]:
    edge = one_side_area(peak, slope, span)
    for i in range(101):
        location = span*i/100
        forced = one_side_area(peak, slope, location) + one_side_area(peak, slope, span-location)
        assert forced + 1e-12 >= edge

# Exact attainment: invert S and construct its matching endpoint cone.
for slope, span, peak in [(2, 3, sp.Rational(1,2)), (2, 3, 6), (2, 3, 2)]:
    total = cone_area(peak, slope, span)
    recovered = sp.sqrt(2*slope*total) if total <= slope*span**2/2 else total/span+slope*span/2
    assert sp.simplify(recovered-peak) == 0

# G=0: Lipschitz zero forces constancy; peak is exactly mean.
assert sp.simplify((S/L)*L-S) == 0
# Geometry requires positive width.
try:
    validate_width(0)
except ValueError:
    pass
else:
    raise AssertionError("zero width was accepted")
assert validate_width(2) == 2
print("PASS R66/T05 symbolic branches, inverse, sharpness, endpoint control, G=0")
