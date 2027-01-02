"""Offline refit of the Gaia-constrained TESS light-time orbit. Python 3.9+."""
from pathlib import Path
from math import sin, cos, radians, atan2, sqrt, pi, isclose, log1p, fsum
from statistics import mean, median
import csv, hashlib, json

DATA = Path(__file__).resolve().parent / 'data'
MANIFEST = 'ccb4ea180e7d2a0c67932a669d3ea30dbe18fd5b91956283447940cbf81b1073'
C_AU = 499.004783836
P_IN = 0.3599297009291148
M_AB = 1.6
SCALE = 21.0

def check(condition, reason):
    if not condition:
        raise ValueError(reason)

def groups(rows, field="common"):
    sectors = {}
    for row in rows:
        sectors.setdefault(int(row["sector"]), []).append(row)
    return [(s, [float(r["time"]) for r in block], mean(float(r[field]) for r in block))
            for s, block in sorted(sectors.items())]

def mass_fraction(f, inclination, inner=M_AB):
    # q is the fraction of total mass in the tertiary.
    low, high = 0., 1.
    for _ in range(55):
        q = (low + high)/2
        if inner*(q*sin(radians(inclination)))**3 < f*(1-q):
            low = q
        else:
            high = q
    return q

def solve(A, y):
    a = [list(row) + [b] for row,b in zip(A,y)]
    for j in range(len(y)):
        k = max(range(j,len(y)),key=lambda i: abs(a[i][j]))
        a[j],a[k] = a[k],a[j]
        check(abs(a[j][j]) > 1e-16, "singular fit")
        a[j] = [v/a[j][j] for v in a[j]]
        for k in range(len(y)):
            if k != j:
                a[k] = [v-a[k][j]*w for v,w in zip(a[k],a[j])]
    return [row[-1] for row in a]

def delays(t, theta, inc, dynamical=True):
    P,e,w,T,A = theta[:5]
    l = (2*pi*(t-T)/P + pi) % (2*pi) - pi
    E = l
    for _ in range(9):
        d = (E-e*sin(E)-l)/(1-e*cos(E))
        E -= d
        if abs(d)<1.e-13:
            break
    v = atan2(sqrt(1-e*e)*sin(E),cos(E)-e)
    w = radians(w)
    light = A*((cos(E)-e)*sin(w) + sqrt(1-e*e)*sin(E)*cos(w))
    # Borkovits et al. 2015 eq. 13, circular inner orbit, coplanar limit.
    q = mass_fraction((A/C_AU)**3/(P/365.25)**2,inc) if dynamical else 0.
    dyn = 86400*q*P_IN**2/(2*pi*P*(1-e*e)**1.5)*(v-l+e*sin(v))
    return light,dyn

def model(t, theta, inc, dynamical=True):
    x = (t-2650.)/1000.
    return sum(delays(t,theta,inc,dynamical))+theta[5]+x*(theta[6]+theta[7]*x)

def prior(orbit):
    p = [orbit[k] for k in ("period","eccentricity","arg_periastron","t_periastron")]
    p[3] += 936.875
    err = [orbit[k+"_error"] for k in ("period","eccentricity","arg_periastron","t_periastron")]
    return p,err

def fit(obs, orbit, dynamical=True, scale=SCALE):
    # Cauchy loss on independent sector means, with diagonal Gaussian NSS constraints.
    p,err = prior(orbit)
    inc = orbit["inclination"]
    units = err+[50.,50.,50.,50.]
    ref = p+[50.,median(y for _,_,y in obs),0.,0.]
    def expand(u):
        return [v+s*x for x,s,v in zip(u,units,ref)]
    def residual(u):
        th = expand(u)
        return [(y-mean(model(t,th,inc,dynamical) for t in ts))/scale for _,ts,y in obs]+u[:4]
    def cost(r):
        return fsum(log1p(v*v) for v in r[:-4])+fsum(v*v for v in r[-4:])
    u = [0.]*8
    r = residual(u)
    for _ in range(70):
        weights = [1/(1+v*v) for v in r[:-4]]+[1.]*4
        cols = []
        for j in range(8):
            v = u.copy()
            v[j] += 1.e-5
            cols.append([(a-b)*1.e5 for a,b in zip(residual(v),r)])
        H = [[fsum(x*y*w for x,y,w in zip(a,b,weights)) for b in cols] for a in cols]
        rhs = [-fsum(x*y*w for x,y,w in zip(a,r,weights)) for a in cols]
        step = solve(H,rhs)
        if max(map(abs,step))<1.e-7:
            break
        for k in range(22):
            v = [x+s*2**(-k) for x,s in zip(u,step)]
            th = expand(v)
            if not (0 < th[0] < 500 and 0 <= th[1] < 0.95 and th[4]>0):
                continue
            rr = residual(v)
            if cost(rr)<cost(r):
                u,r = v,rr
                break
        else:
            break
    return expand(u)

def physical(theta, inc):
    P,e,w,T,A = theta[:5]
    axis = A/C_AU
    f = axis**3/(P/365.25)**2
    q0,q = mass_fraction(f,90.),mass_fraction(f,inc)
    return dict(period_d=P,eccentricity=e,omega_deg=w,periastron_btjd=T,
                light_seconds=A,a_sini_AU=axis,mass_function_Msun=f,
                minimum_M3_Msun=M_AB*q0/(1-q0),conditional_M3_Msun=M_AB*q/(1-q),
                K_km_s=2*pi*299792.458*A/(86400*P*sqrt(1-e*e)))

def read(name):
    with (DATA/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))

def main():
    manifest = (DATA/'manifest.json').read_bytes()
    check(hashlib.sha256(manifest).hexdigest()==MANIFEST,"manifest changed")
    files = json.loads(manifest)
    for name,digest in files.items():
        check(hashlib.sha256((DATA/name).read_bytes()).hexdigest()==digest,name+" changed")
    wide = read('screen.csv')
    funnel = json.loads((DATA/'survey.json').read_text())['after_holds']
    check(len({r['TIC'] for r in wide})==funnel['targets'] and min(int(r['nsector']) for r in wide)>=6,'sample mismatch')
    for field,key in [('prim','primary'),('sec','secondary'),('nsector','sector_visits')]:
        check(sum(int(r[field]) for r in wide)==funnel[key],'survey count mismatch')
    paired = read('paired.csv')
    for row in paired:
        check(abs((float(row['P'])+float(row['S']))/2-float(row['common']))<1e-6,"pair mismatch")
    for row in read('eclipses.csv'):
        check(abs((float(row["mid_btjd"])-float(row["calc_btjd"]))*86400-float(row["oc_s"]))<0.001,"O-C mismatch")
    cent = read('centroids.csv')
    check(len(cent)>=2 and {r['kind'] for r in cent}=={'P','S'},'incomplete pixels')
    check({(r['sector'],r['kind']) for r in cent}=={(str(s),k) for s in (24,25,26) for k in "PS"},'missing sector or eclipse')
    pix = read('pixels.csv')
    for row in cent:
        px,py = (float(row['target_'+axis]) for axis in 'xy')
        stamp = [(float(p['x']),float(p['y']),float(p['flux'])) for p in pix
                 if (p['sector'],p['kind'])==(row['sector'],row['kind']) and p['flux']]
        bg = median(f for x,y,f in stamp if (x-px)**2+(y-py)**2 > 3.8**2)
        inside = [(x,y,f-bg) for x,y,f in stamp if (x-px)**2+(y-py)**2 < 3.25**2]
        for j,axis in enumerate('xy'):
            center = fsum(p[j]*p[2] for p in inside)/fsum(p[2] for p in inside)
            check(abs(center-float(row['diff_'+axis]))<1e-7,'difference image centroid mismatch')
        radius = sqrt(sum((float(row['diff_'+c])-float(row['target_'+c]))**2 for c in 'xy'))
        check(radius<.2 and abs(radius-float(row['offset_px']))<1.e-7,'centroid failed')
    orbit = json.loads((DATA/'gaia.json').read_text())['astrometry']
    obs = groups(paired)
    th = fit(obs,orbit)
    params = physical(th,orbit['inclination'])
    saved = json.loads((DATA/'orbit.json').read_text())
    for key,v in params.items():
        check(isclose(v,saved["parameters"][key],rel_tol=1e-5,abs_tol=1e-6),key+" mismatch")
    for v,x in zip(th,saved["theta"]):
        check(isclose(v,x,rel_tol=1e-5,abs_tol=1e-5),'orbit refit mismatch')
    print("PASS",len(files),"tables,",len(obs),"sectors,",len(cent),"difference images")
    print(json.dumps(params,indent=2))

if __name__=="__main__":
    main()