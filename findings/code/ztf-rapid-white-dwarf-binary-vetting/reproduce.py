"""Offline audit of the compact-star search and the J2130 positive control. Python 3.9+."""
import csv
import hashlib
import json
import math
from pathlib import Path
from collections import defaultdict
from math import pi, sin, cos, sqrt, atan2, hypot

ROOT = Path(__file__).resolve().parent
D = ROOT / 'data'
DIGESTS = {'box_checks.csv': '412adc113b95ba23735a08fe543c68430fe8c4400b3255ad6651062357192614', 'box_tess.csv': 'acf74759aca8a69e4fa108804bad1506751adcd4482baec721edec21e91aaffd', 'coherence.csv': '2ce1e995999623a03e24981ed94e3dc64726a370aafc858265f571ad7902c4df', 'controls.csv': '416a946c90a51b59e7e5c1d98ae05d6b812419a7904d0409958fb40ee4a13e0e', 'fit.json': 'd8efd5f1f751be9c46ceed9b890af666776064ab913029cdd444e08d28cfb6e4', 'folded.csv': '69a320ca0b0c21620f3cafb4134687ec33fb689687f76060c641ef1fd68f1ae6', 'funnel.json': '6f8383f46987db30ade4d8d2d30ca3131359b2afd7f59213c6c6e4bc3c812f94', 'inputs.json': 'eee0efd295fd73f0ec8e0f70649e783bb8e66019b29a133272be165ee533e2a3', 'pixels.csv': '513382854e14b9c24c9ec03a61a2122444114d7e57654e8d068b8f340573b46c', 'prior.json': '7838fe1b4181bb4715908451c8ab5936331544fe06f807ca28cf1220db3cc856', 'spoc_checks.csv': '02d35fd2ed158d21d6c482a831ca86e136a39e60b7f85f6b1848478dbcc3da58', 'survey.csv': 'b4d5898faf2c4ddca9c90429405fc53981ada6ad0d5626a76ae36a22d9cd6745', 'tess.csv': 'f4a6929072841e4e164a59e8d77956bce564d0f294477d23217379e6414759a1', 'ztf_part1.csv': '859de91d28e17e47f4ed4e1c1a9ac8c58d552925919eb2148e918ed0850bbe52', 'ztf_part2.csv': '9d311940d879f6a4ad0f86e4983242b428c1e514fa871e3db33aa89a9ba0d2f7'}
TAU = 2*pi

def read(name):
    if name == 'ztf.csv':
        out = []
        for part in ('ztf_part1.csv', 'ztf_part2.csv'):
            with (D / part).open(encoding='utf8', newline='') as f:
                out.extend(csv.DictReader(f))
        return out
    with (D / name).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))

def series():
    data = defaultdict(list)
    for r in read('ztf.csv'):
        data[r['key'], r['band']].append(tuple(float(r[k]) for k in ('time','y','error')))
    return data

def solve(a, b):
    rows = [list(x)+[v] for x,v in zip(a,b)]
    for i in range(len(b)):
        j = max(range(i,len(b)),key=lambda j:abs(rows[j][i]))
        rows[i],rows[j] = rows[j],rows[i]
        q = rows[i][i]
        if abs(q)<1e-13:
            raise ValueError('singular sampled design')
        rows[i] = [x/q for x in rows[i]]
        for j,row in enumerate(rows):
            if j!=i:
                m = row[i]
                rows[j] = [x-m*y for x,y in zip(row,rows[i])]
    return [row[-1] for row in rows]

def spectrum(d,f):
    # Weighted floating-mean Lomb-Scargle at the actual, irregular times.
    w=y=y2=c=s=cc=cs=yc=ys=0.0
    for t,v,e in d:
        a = TAU*f*t
        x,z = cos(a),sin(a)
        u = 1/(e*e)
        w+=u
        y+=u*v
        y2+=u*v*v
        c+=u*x
        s+=u*z
        cc+=u*x*x
        cs+=u*x*z
        yc+=u*x*v
        ys+=u*z*v
    ss = w-cc-s*s/w
    cc -= c*c/w
    cs -= c*s/w
    yc -= y*c/w
    ys -= y*s/w
    det = cc*ss-cs*cs
    b,h = (yc*ss-ys*cs)/det,(ys*cc-yc*cs)/det
    power = (yc*b+ys*h)/(y2-y*y/w)
    score = -.5*(len(d)-3)*math.log1p(-power)
    return score,(y-c*b-s*h)/w,b,h

def residual(d,f):
    _,a,b,c = spectrum(d,f)
    return [(t,y-a-b*cos(TAU*f*t)-c*sin(TAU*f*t),e) for t,y,e in d]

def profile(pair,seed):
    # Local fine grid and parabolic interpolation around a frozen wide-scan peak.
    def merit(f):
        return sum(spectrum(d,f)[0] for d in pair)
    df = 0.00001
    grid = [(merit(seed+i*df),i) for i in range(-18,19)]
    _,i = max(grid)
    if abs(i)==18:
        raise ValueError('peak outside bracket')
    f = seed+i*df
    a,b,c = (grid[i+j][0] for j in (17,18,19))
    f += 0.5*df*(a-c)/(a+c-2*b)
    return f,df/sqrt(2*b-a-c)

def summary(pair,seed,trials):
    f,err = profile(pair,seed)
    out = dict(f=f,seconds=86400/f,local_sigma_s=86400*err/(f*f))
    for band,d in zip('gr',pair):
        score,_,a,b = spectrum(d,f)
        # Formal Gaussian single-sine F statistic. A grid-size diagnostic only.
        out[band] = dict(log10_single=-score/math.log(10),
                         log10_grid=min(0,(math.log(trials)-score)/math.log(10)),
                         semiamp=hypot(a,b),phase=atan2(b,a)/TAU%1)
    return out

def physical(p,prior):
    # SI throughout. The RV mass function and inclination break the photometric degeneracy.
    G,ms,rs,c,pc = 6.67430e-11,1.98847e30,6.957e8,299792458.,3.085677581491367e16
    yr = 365.25*86400
    m1 = prior['M1_solar']
    inc = math.radians(prior['inc_deg'])
    k1 = prior['K1_kms']*1000
    fm = p*k1**3/(TAU*G*ms)
    low,high = .001,3.
    for _ in range(70):
        m2 = (low+high)/2
        if (m2*sin(inc))**3/(m1+m2)**2 < fm:
            low = m2
        else:
            high = m2
    a = (G*ms*(m1+m2)*(p/TAU)**2)**(1/3)/rs
    q = m1/m2
    rl = a*.49*q**(2/3)/(.6*q**(2/3)+math.log1p(q**(1/3)))
    mc = (m1*m2)**.6/(m1+m2)**.2
    f = 2/p
    dist = 1000/prior['parallax_mas']
    A = (G*ms*mc)**(5/3)*(pi*f)**(2/3)/(c**4*dist*pc)
    h = 2*A*hypot(1+cos(inc)**2,2*cos(inc))
    # Robson, Cornish & Liu 2019, four-year confusion-noise prescription.
    oms = (1.5e-11)**2*(1+(.002/f)**4)
    acc = (3e-15)**2*(1+(.0004/f)**2)*(1+(f/.008)**4)
    noise = 10/(3*(2.5e9)**2)*(oms+4*acc/(TAU*f)**4)*(1+.6*(f/.01909)**2)
    noise += 9e-45*f**(-7/3)*math.exp(-f**.138-221*f*sin(521*f))*(1+math.tanh(1680*(.00113-f)))
    tgw = (5/256)*(G*ms*mc/c**3)**(-5/3)*(pi*f)**(-8/3)
    return dict(period_s=p,M2_solar=m2,a_solar=a,RL1_solar=rl,fill=prior['R1_solar']/rl,
                Mc_solar=mc,distance_pc=dist,f_hz=f,hc=h*sqrt(f*4*yr),
                noise_char=sqrt(f*noise),snr=h*sqrt(4*yr/noise),point_mass_Myr=tgw/(1e6*yr))

def basis(phase,prior,model):
    # Circular orbit. Linear limb darkening integrated over concentric annuli.
    b = TAU*phase
    z = model['a_solar']*hypot(sin(b),cos(b)*cos(math.radians(prior['inc_deg'])))
    r1,r2 = prior['R1_solar'],prior['R2_solar']
    if cos(b)<0:
        r1,r2 = r2,r1
    block = 0.
    if z<r1+r2:
        u = prior['limb']
        total = 0.
        for j in range(96):
            r = (j+.5)/96
            weight = r*(1-u+u*sqrt(1-r*r))
            mu = (z*z+(r*r1)**2-r2*r2)/(2*z*r*r1)
            block += weight*math.acos(max(-1,min(1,mu)))/pi
            total += weight
        block /= total
    return [1.,-cos(2*b),cos(b),sin(b),-block if cos(b)>0 else 0.,-block if cos(b)<0 else 0.]

def fitcurve(d,prior,model):
    # Three samples across a 30 s integration. Both eclipse coefficients are unconstrained.
    a = [[0.]*6 for _ in range(6)]
    b = [0.]*6
    for t,y,e in d:
        phase = (t-prior['t0'])*86400/model['period_s']
        cols = [basis(phase+dt/model['period_s'],prior,model) for dt in (-10,0,10)]
        v = [sum(col)/3 for col in zip(*cols)]
        flux = 10**(-.4*y)
        w = 1/(.921034*e*flux)**2
        for j in range(6):
            b[j] += w*v[j]*flux
            for k in range(6):
                a[j][k] += w*v[j]*v[k]
    # A darkening component cannot add light. Compare both boundaries too.
    choices = []
    for fixed in ((),(4,),(5,),(4,5)):
        use = [j for j in range(6) if j not in fixed]
        coeff = solve([[a[i][j] for j in use] for i in use],[b[i] for i in use])
        v = [0.]*6
        for i,u in zip(use,coeff):
            v[i] = u
        if min(v[4:])>=0:
            choices.append((sum(v[i]*(sum(a[i][j]*v[j] for j in use)-2*b[i]) for i in use),v))
    return min(choices)[1]

def harmonics(d,f):
    a = [[0.]*5 for _ in range(5)]
    b = [0.]*5
    for t,y,e in d:
        z = TAU*t*f
        v = (1,cos(z),sin(z),cos(2*z),sin(2*z))
        for j in range(5):
            b[j] += y*v[j]/(e*e)
            for k in range(5):
                a[j][k] += v[j]*v[k]/(e*e)
    c = solve(a,b)
    return dict(coeff=c,A1=hypot(c[1],c[2]),A2=hypot(c[3],c[4]))

def pg_test(f,prior,light):
    # Zero-extinction monochromatic Planck estimates at PS1 effective wavelengths.
    pc,rs,G,ms = 3.085677581491367e16,6.957e8,6.67430e-11,1.98847e30
    dist = 1000/prior['parallax_mas']
    h,c,k = 6.62607015e-34,299792458.,1.380649e-23
    radii = []
    for nm,mag in zip(prior['nm'],prior['ab']):
        nu = c/(nm*1e-9)
        b = 2*h*nu**3/c**2/math.expm1(h*nu/(k*prior['T']))
        radii.append(sqrt(3631e-26*10**(-.4*mag)/(pi*b))*dist*pc/rs)
    rgrav = sqrt(G*prior['mass']*ms/(10**prior['logg']*.01))/rs
    # Kepler + leading equilibrium tide. Maximise sin(i) and M2/(M1+M2).
    def cap(r,m):
        return 2*(TAU*f/86400)**2*(r*rs)**3/(G*ms*m)
    result = dict(distance_pc=dist,radii_solar=radii,Rg_solar=rgrav,
                  tide_cap=cap(rgrav,prior['mass']),
                  enlarged_cap=cap(prior['large_radius'],prior['small_mass']))
    for band in 'gr':
        d = light['PG',band]
        result[band] = harmonics(d,f)
        result[band]['relative_A2'] = .4*math.log(10)*result[band]['A2']
        result[band]['ratio'] = result[band]['relative_A2']/result['enlarged_cap']
        result[band]['relative_A1'] = .4*math.log(10)*result[band]['A1']
    result['Gaia'] = harmonics(light['PG','Gaia'],f)
    for sector in ('70','71'):
        d = [(float(r['phase']),float(r['delta_mag_linear']),float(r['se']))
             for r in read('tess.csv') if r['key']=='PG' and r['sector']==sector]
        result['S'+sector] = harmonics(d,1.)
    return result

def compute():
    light = series()
    inputs = json.loads((D/'inputs.json').read_text())
    results = {}
    for key,info in inputs['seeds'].items():
        pair = [light[key,b] for b in 'gr']
        out = summary(pair,info['f'],info['trials'])
        if 'residual' in info:
            rem = [residual(d,out['f']) for d in pair]
            out['second'] = summary(rem,info['residual'],info['trials'])
        results[key] = out
    prior = inputs['control_prior']
    model = physical(2*results['J2130']['seconds'],prior)
    results['PG_geometry'] = pg_test(results['PG']['f'],inputs['PG_prior'],light)
    results['physical_control'] = model
    results['coefficients'] = {b:fitcurve(light['J2130',b],prior,model) for b in 'gr'}
    return results

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:
            compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):
            compare(x,y)
    else:
        assert math.isclose(a,b,rel_tol=2e-7,abs_tol=1e-30),(a,b)

def main():
    assert DIGESTS and set(DIGESTS)=={p.name for p in D.iterdir() if p.is_file()}
    for path,digest in DIGESTS.items():
        assert hashlib.sha256((D/path).read_bytes()).hexdigest()==digest,path
    results = compute()
    compare(results,json.loads((D/'fit.json').read_text()))
    for key,seconds,m in [('J0538',866.60331,1),('J1539',414.7915404,1),('J2130',2360.4062,2)]:
        p = results[key]['seconds']*m
        assert abs(p-seconds)<.025
        print(key,'recovered orbit (s)',round(p,6))
    print('PG 0226+151 photometric seconds',results['PG']['seconds'])
    assert min(results['PG_geometry'][b]['ratio'] for b in 'gr') > 10
    survey = read('survey.csv')
    funnel = json.loads((D/'funnel.json').read_text())
    assert sum(r['decision']=='screened' for r in survey)==funnel['screened']
    assert len(survey)==funnel['attempted']
    for k in ('f_hz','hc','snr','point_mass_Myr'):
        print('J2130 control',k,results['physical_control'][k])
    print('PASS',len(DIGESTS),'frozen data files,',funnel['screened'],'screened targets')
if __name__=='__main__':
    main()