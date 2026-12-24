"""R280 F05: alternatives listed in the matrix."""
import sympy as sp

x, al, b, F = sp.symbols("x alpha b F", positive=True)
q = sp.exp(-x)
u = al/(sp.exp(x)+1)                     # at most one quantum per mode
A = b*al
assert sp.simplify(b*u - q*(A - b*u)) == 0
assert sp.simplify(b*u - q*(A + b*u)) != 0            # control: wrong sign of the light term
assert sp.limit(u, x, 0) == al/2                      # bounded
u_planck = al/(sp.exp(x)-1)
assert sp.simplify(b*u_planck - q*(A + b*u_planck)) == 0      # Einstein ratios
# changing A alone by a factor F (cavity) moves the steady occupation
assert sp.simplify(b*u_planck - q*(F*A + b*u_planck)) != 0
print("PASS F05")
