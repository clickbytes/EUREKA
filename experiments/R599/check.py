"""Analytical checks of signed gates and joint feasibility."""
from fractions import Fraction
import sympy as sp

x, v, p, k, d, z, u, a, b = sp.symbols("x v p k d z u a b")
clock = k*z + a*u
fall = d*z + b*u
assert sp.expand(d*clock-k*fall-(d*a-k*b)*u) == 0
assert sp.expand(x*(p+u/x)-p*x-u) == 0
s, h, j = sp.symbols("s h j", positive=True)
assert sp.integrate(2*j*s/h, (s, 0, h/2)) == j*h/4
assert sp.integrate(2*(sp.Rational(1,2)-s/h), (s, 0, h/2)) == h/4
print("PASS D2-02 determinant, midpoint and exposure costs")
rows = sp.Matrix([[1, 0], [0, 1], [1, 1]])
target = sp.Matrix([1, 1, 3])
for omit in range(3):
    keep = [i for i in range(3) if i != omit]
    trial = rows[keep,:].inv()*target[keep,:]
    assert 0 <= trial[1] <= 2*trial[0]
    assert (rows*trial-target)[omit] != 0
dual = sp.Matrix([-1, -1, 1])
assert dual.T*rows == sp.zeros(1, 2)
price = abs(dual.dot(target))/sum(map(abs, dual))
assert price == Fraction(1,3)
assert max(map(abs, rows*sp.Matrix([1+price, 1+price])-target)) == price
print("PASS P188 all pairs survive, exact shared half-width", price)

# Coefficient stress via rational enclosures of the cube root inputs.
from itertools import product


def inverse_root(value):
    floor, high = 0, 10**14
    while high-floor > 1:
        mid = (floor+high)//2
        if mid**3 * value <= 10**42:
            floor = mid
        else:
            high = mid
    return Fraction(floor, 10**14), Fraction(high, 10**14)


def terms(mass, charge, inv):
    share = charge/mass
    asym = 1-2*share
    coulomb = share*(charge-1)*inv
    return [-36*inv, -20*asym**2, -Fraction(14,100)*coulomb,
            Fraction(17,10)*asym, Fraction(55,100)*share,
            Fraction(82,100)*share, Fraction(77,100)*coulomb]


samples = [(Fraction(m,10), n) for m,n in
           [(479,22),(270,13),(509,23),(1951,78),(1029,45),(90,4)]]
weights = [[90,6,4,-90,-10,0],[-100,0,0,0,0,100]]
inputs = [[terms(m,n,inv) for inv in inverse_root(m)] for m,n in samples]
# Each response entry is affine in the six inverse roots.
def weighted(row, term, upper):
    return sum(w*pair[int((w>0) == upper)][term] for w,pair in
               zip(row,inputs))/100 if term not in (0,2) else sum(
                   w*pair[int((w<0) == upper)][term] for w,pair in zip(row,inputs))/100


def multiply(i,j):
    products = [a*b for a,b in product(i,j)]
    return min(products), max(products)


def difference(i,j):
    return i[0]-j[1], i[1]-j[0]


def total(items):
    return tuple(map(sum,zip(*items)))


arr = [[[weighted(row,i,flag) for flag in (False,True)] for i in range(7)]
       for row in weights]
coeff = [[difference(multiply(arr[0][i],arr[1][j]),
                     multiply(arr[1][i],arr[0][j])) for j in (5,6)] for i in range(5)]
# Algebraic zeros restore exact input dependencies.
for i,jj in [(2,1),(3,0),(4,0)]:
    lo,hi = coeff[i][jj]
    assert lo <= 0 <= hi
    coeff[i][jj] = (0,0)
for i,row in enumerate(coeff):
    for jcol,entry in enumerate(row):
        if entry != (0,0):
            assert entry[0]*entry[1] > 0
            assert (entry[0]>0) == ((i,jcol) in [(0,0),(3,1)])
assert 14*coeff[0][0][1]+coeff[0][1][1] < 0
aa = total([coeff[i][0] for i in range(3)]+[coeff[3][1]])
bb = total([coeff[i][1] for i in (0,1,4)])
assert aa[0]>0 and bb[1]<0
assert aa[1]*13+bb[1]<0 and aa[0]*14+bb[0]>0
ratio_lo,ratio_hi = -bb[1]/aa[1], -bb[0]/aa[0]
collapse = [(r-1)/(r+1) for r in (ratio_lo,ratio_hi)]
assert Fraction('0.86007170')<collapse[0]<=collapse[1]<Fraction('0.86007172')
print("PASS D2-05 shared charge determinant and nominal singularity", *map(float,collapse))
assert Fraction(-14830)*Fraction(17,20) == -Fraction(25211,2)
assert Fraction(-14950)*Fraction(19,20) == -Fraction(28405,2)
print("PASS D6-01 common gain endpoints")

# Compare the two possible unequal coating substitutions at fixed nominal charges.
def composing(values):
    return sum(values[:5]), sum(values[5:])


def minor(left, right):
    return left[0]*right[1]-left[1]*right[0]


nominal = [composing(pair[0]) for pair in inputs]
gold = composing(terms(Fraction(197),79,inverse_root(Fraction(197))[0]))
base = [tuple(sum(w*entry[i] for w,entry in zip(row,nominal))/100
              for i in range(2)) for row in weights]
original = minor(*base)
for label, idx in [('Be',5),('Ti',0)]:
    change = [gold[i]-nominal[idx][i] for i in range(2)]
    derivative = minor(base[0],change)*(1 if idx == 5 else -1)
    print("Gold replacement", label, "relative slope", float(derivative/original))
slopes = [minor(base[0], [gold[i]-nominal[idx][i] for i in range(2)])*sign/original
          for idx,sign in [(5,1),(0,-1)]]
assert sum(slopes) == -1
assert all(-1 < value < 0 for value in slopes)
size = (Fraction(40,642000)+Fraction(15,688000))*Fraction(53,10)**2
assert Fraction('.00235') < size < Fraction('.00237')
minimum = Fraction(16-13,10**18)/Fraction('.0024')
assert minimum == Fraction(125,10**17)
print("PASS D5-03 printed mean-square sensitivity proxy and illustrative threshold", float(size), float(minimum))
