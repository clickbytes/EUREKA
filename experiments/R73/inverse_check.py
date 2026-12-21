"""50-digit controls for R73/T01-T02 lattice inverse and calibration bias."""
import mpmath as mp
mp.mp.dps=50

def forward(k,theta):
    omega=mp.acos(mp.cos(k)*mp.cos(theta))
    v=mp.sin(k)*mp.cos(theta)/mp.sin(omega)
    D=mp.cos(k)*mp.sin(theta)/mp.sin(omega)
    return v,D,omega

def inverse(v,D):
    if D==1 and v==0: return None
    if not (0<D<1 and 0<abs(v) and v*v+D*D<1):
        raise ValueError('outside nondegenerate central-zone image')
    costheta=abs(v)/mp.sqrt(1-D*D)
    theta=mp.acos(costheta)
    k=mp.atan(v*mp.sin(theta)/(D*costheta))
    return k,theta

def main():
    k,theta=mp.mpf('.5'),mp.mpf('.7')
    v,D,_=forward(k,theta)
    kr,tr=inverse(v,D)
    assert abs(k-kr)<mp.mpf('1e-45') and abs(theta-tr)<mp.mpf('1e-45')
    assert abs(v*v/(mp.cos(theta)**2)+D*D-1)<mp.mpf('1e-45')
    h=mp.sqrt(1-v*v)
    assert D< h
    b=mp.mpf('.2'); R=b+(1-b)*D
    bhat=(R-h)/(1-h)
    bias=bhat-b
    assert bias<0
    corrected=(R-D)/(1-D)
    assert abs(corrected-b)<mp.mpf('1e-45')
    # Even true b=0 looks negative under the wrong unit-speed calibration.
    b0hat=(D-h)/(1-h)
    assert b0hat<0
    # Unit-circle image and rest degeneracy.
    assert inverse(mp.mpf(0),mp.mpf(1)) is None
    for bad in [(mp.mpf('.5'),mp.mpf('.9')),(mp.mpf(0),mp.mpf('.8'))]:
        try: inverse(*bad)
        except ValueError: pass
        else: raise AssertionError('invalid lattice data accepted')
    print('PASS exact lattice inverse and D1-043 norm')
    print('PASS continuum calibration bias and lattice correction')
    print('PASS rest degeneracy and invalid-data rejection')
    print('k,theta,v,D,h =',mp.nstr(k,18),mp.nstr(theta,18),mp.nstr(v,18),mp.nstr(D,18),mp.nstr(h,18))
    print('b,R,bhat,bias =',b,mp.nstr(R,18),mp.nstr(bhat,18),mp.nstr(bias,18))
    print('true b=0 inferred share =',mp.nstr(b0hat,18))

if __name__=='__main__':main()
