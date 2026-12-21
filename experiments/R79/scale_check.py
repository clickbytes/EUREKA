"""Recompute historical RAR-scale and geometry controls."""
import mpmath as mp
mp.mp.dps = 50
G=mp.mpf('6.67430e-11')
c=mp.mpf('299792458')
g=mp.mpf('1.20e-10')
pc=mp.mpf('3.0857e16')
Ms=mp.mpf('1.989e30')
H0=mp.mpf('67.4e3')/(10**6*pc)
sheet=g/(2*mp.pi*G)
sphere=g/(mp.pi*G)
assert abs(sphere/sheet-2)<mp.mpf('1e-45')
cross=mp.log(2)**2*g
assert abs((cross/(2*mp.pi*G))/sheet-mp.log(2)**2)<mp.mpf('1e-45')
R=g/(c*H0)
rand=mp.mpf('.02e-10')/(c*H0)
sys=mp.mpf('.24e-10')/(c*H0)
assert abs(rand/R-1/mp.mpf(60))<mp.mpf('1e-45')
assert abs(sys/R-mp.mpf('.2'))<mp.mpf('1e-45')
print('PASS sheet/spherical factors and historical ratio uncertainty')
print('sheet and sphere [Msun/pc^2]',mp.nstr(sheet*pc**2/Ms,14),mp.nstr(sphere*pc**2/Ms,14))
print('ratio random systematic 1/(2pi)',*[mp.nstr(v,14) for v in [R,rand,sys,1/(2*mp.pi)]])
print('equal-share sheet density',mp.nstr(cross/(2*mp.pi*G)*pc**2/Ms,14))
