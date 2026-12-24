"""R276/F05: first-order change of the energy balance under a momentum defect."""
import sympy as sp
V, m, u1, u2 = sp.symbols('V m u1 u2')
ins, outs = [1, 0], [-1, 0]
bal = lambda V: sum(sp.Rational(1, 2)*(u-V)**2 for u in outs) - sum(sp.Rational(1, 2)*(u-V)**2 for u in ins)
dp = sum(outs) - sum(ins)
assert bal(0) == 0 and sp.expand(bal(V) + V*dp) == 0 and dp != 0
print('PASS F05')
