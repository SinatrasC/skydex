#!/usr/bin/env python3
"""Offline reconstruction from reduced public survey measurements. Python 3.10+."""
import csv
import hashlib
import json
import math
import statistics as st
from pathlib import Path

ROOT=Path(__file__).resolve().parent/'data'
HASHES={'associations.csv': '8fa8d759a8b0c13d393c94071d86cb7373d03b93665c25a6e07033f1589b9984', 'astrometry.csv': '5dfbf6abbbd1e9ec7d518724ee8f877e067ede17dda09a9a1decc5dd0052b3fc', 'audit.csv': '48d86dd6ded301a5e9b909d178d59d221a8951e7889ead61a0166fe25b6d2bc5', 'desi.csv': '2355b4445aa484c18821c70b5e9e85dd3bbc215930c321e05a6033236cc60991', 'desi_lines.csv': '4a1287a9cdf60abe4283faae811a63ee90782e40bbe399b665059d6bc78ef4b3', 'emitter_ztf.csv': '5091f8e3d081468330acd8c212bfc1e590ffe96db845b68b534ed1ea996e5b09', 'environment.csv': '366dd939517052c3cea8c505650934a6a9d8e8f1ee08fb3b1c9b90d6440ad486', 'field.csv': '0fa65bdbf1e0e8a8e10151ce7f25af727b2fbc9358a7555c23130d0ec6a496bd', 'gaia.csv': '192b3a477351d9a633b66414900b391b8cf08906fc3704d3c2f4054890a5fa7c', 'infrared.csv': '9cf8e451f61dcc5d6cc4fb794c1a0c78d722ddd353dd84f46a8bd1c77e88a0b8', 'measurements.json': '6baec9ee71827e01e26c67a21601710c777424c71a396933057657b1ff4a7e03', 'neighbor.csv': 'a3ab6101496b371e3e3ca3cc6b09b9625fc46d86d58fd3cd2dcf9aae60d1dd93', 'patrol.csv': '2623f502015a42b58064c99f4c4d8aba424b93f357a2a82081768e6e039e8369', 'quality.csv': 'bf7d2308427a084608ba44921ea5fa9a718a4f84c6fc513ceb70ba988f7819cd', 'regions.csv': '6fa393837939c52df3d3d1975ebfa90275231e9050fdad24d3a22f885376bc9b', 'sample.csv': 'be6656185d97d30e806ba1cd7bf6b4295c21e71dca7c5380c51a4c746582dd9a', 'selection.csv': 'fe67708a28e33fcf5a836c7b34509c6aea8443d671efd7d7d481e74a52fa1790', 'spectra0.csv': '9e3424509fd5045ceceb623919e07971b3a66e75e97f293466b1f32c38b53503', 'spectra1.csv': 'd17d913b8487aa59f72ce3a5d32b421674c497b595296422bc366ac647c7f89c', 'spectra2.csv': 'dda4822aac42b53cbf0bca13335fda9e7e9feaaa8e8f1b6091910093c1886e8c', 'unmatched.csv': '04bbc8defc0f10828ef93e54987fa17918a0e3241aa459daba65a0a6ebf77ea0', 'vsx_counts.csv': 'f8fbca2d6164041389ffa96924659226712e53055c397d1b63919024f46abf34', 'ztf.csv': '723409a5d0fa8d4861f074b5c483593c34650a3684b8c202d105a894aff1ff8c'}
FOCUS=('J1927','40899542','J1901')
CONTROL=('R CrB','RY Sgr','SU Tau')
def read(name):
    with (ROOT/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))
def numbers(r,names):
    return [float(r[k]) for k in names.split()]
def quantile(xs,p):
    xs=sorted(xs)
    i=(len(xs)-1)*p
    l,h=math.floor(i),math.ceil(i)
    return xs[l]+(i-l)*(xs[h]-xs[l])
def width(xs):
    return quantile(xs,.95)-quantile(xs,.05) if len(xs)>2 else None
def line(xy):
    if len(xy)<4:return [len(xy),None,None]
    xx,yy=zip(*xy)
    m,n=st.mean(xx),st.mean(yy)
    a=sum((x-m)**2 for x in xx)
    b=sum((y-n)**2 for y in yy)
    c=sum((x-m)*(y-n) for x,y in xy)
    return [len(xy),c/a,c/math.sqrt(a*b)] if a*b else [len(xy),None,None]
def byday(pairs):
    d={}
    for t,y in pairs:d.setdefault(int(t),[]).append((t,y))
    return [(st.median(t),st.median(y)) for t,y in (zip(*v) for v in d.values())]
def period(pairs,lo=10,hi=1200):
    """Floating-mean unweighted Lomb-Scargle. Uniform frequency grid."""
    if len(pairs)<12:return None
    t,y=zip(*pairs)
    mu=st.mean(y)
    t0=min(t)
    span=max(t)-t0
    if span<lo*2:return None
    n=len(t)
    ys=[z-mu for z in y]
    yy=sum(v*v for v in ys)
    if yy==0:return None
    f0=1/hi
    df=1/(6*span)
    best=(0,None)
    for i in range(1+int((1/lo-f0)/df)):
        f=f0+i*df
        omega=2*math.pi*f
        c=s=cc=cs=yc=ysn=0.
        for x,v in zip(t,ys):
            a=omega*(x-t0)
            p,q=math.cos(a),math.sin(a)
            c+=p
            s+=q
            cc+=p*p
            cs+=p*q
            yc+=p*v
            ysn+=q*v
        ss=n-cc-s*s/n
        cc-=c*c/n
        cs-=c*s/n
        det=cc*ss-cs*cs
        if det>1e-9:
            power=(yc*yc*ss+ysn*ysn*cc-2*yc*ysn*cs)/(det*yy)
            if power>best[0]:best=(power,1/f)
    return list(best)
def sedpoints(row,gaia):
    # Brightest fifth of G transits with useful simultaneous BP and RP.
    bright=sorted((g,b,r) for t,g,b,r in gaia if b and r)
    b=bright[:max(3,math.ceil(len(bright)*.2))]
    g,bp,rp=map(st.median,zip(*b))
    m=[bp,g,rp]+numbers(row,'Jmag Hmag Kmag W1mag W2mag W3mag')
    if row['W4mag'] and float(row['snr4'])>=3:m.append(float(row['W4mag']))
    return m
# Nominal band wavelengths in microns, Vega flux densities in Jy and
# approximate A_lambda/A_V coefficients. Broad-band monochromatic approximation.
WAVE=[.511,.622,.777,1.235,1.662,2.159,3.353,4.603,11.561,22.088]
ZERO=[3552,3229,2555,1594,1024,666.7,309.54,171.787,31.674,8.363]
EXT=[1.086,.858,.627,.282,.175,.112,.06,.048,.035,.02]
def planck(lam,t):
    x=14387.76877/(lam*t)
    return (15/math.pi**4)*x**4/math.expm1(x)
def fit(mags,parallax,error,omit=(),fixed=None):
    # Fit log Fbol and A_V analytically for each temperature pair and dust ratio.
    indices=[i for i in range(len(mags)) if i not in omit]
    n=len(indices)
    obs=[math.log10(ZERO[i]*2.99792458e-12/WAVE[i])-.4*mags[i] for i in indices]
    e=[EXT[i] for i in indices]
    E=sum(e)/n
    de=[x-E for x in e]
    den=sum(v*v for v in de)
    stars={t:[planck(WAVE[i],t) for i in indices] for t in ([fixed] if fixed else range(2800,8001,100))}
    dust={t:[planck(WAVE[i],t) for i in indices] for t in range(500,1201,25)}
    def solve(y):
        mu=sum(y)/n
        av=min(10,max(0,-2.5*sum(a*b for a,b in zip(y,de))/den))
        intercept=mu+.4*av*E
        rms=2.5*math.sqrt(sum((v-intercept+.4*av*x)**2 for v,x in zip(y,e))/n)
        return rms,av,10**intercept
    best=None
    single=1e9
    profile=[]
    for ts,p in stars.items():
        single=min(single,solve([a-math.log10(b) for a,b in zip(obs,p)])[0])
        for td,q in dust.items():
            for k in range(-40,9):
                ratio=10**(k*.05)
                rms,av,bol=solve([a-math.log10(b+ratio*c) for a,b,c in zip(obs,p,q)])
                cand=(rms,ts,td,ratio,av,bol)
                if best is None or cand<best:best=cand
                profile.append(cand)
    rms,ts,td,ratio,av,bol=best
    near=[p for p in profile if p[0]<=rms+.03]
    # Distance is conditional on uncorrected inverse parallax. No distance prior.
    dist=1/parallax
    lum=4*math.pi*(dist*3.08567758149e19)**2*bol/3.828e26
    return dict(Tstar=ts,Tdust=td,f=ratio,Av=av,Fstar=bol,rms=rms,single_rms=single,
                d_kpc=dist,Lstar=lum,Lsum=lum*(1+ratio),
                distance_bracket=[1/(parallax+error),1/(parallax-error)],
                ranges={k:[min(t),max(t)] for k,t in zip(('Tstar','Tdust','f','Av','Fstar'),list(zip(*near))[1:])})
def chemistry(spectra):
    xp=[numbers(s,'nm flux sigma') for s in spectra if s['instrument']=='XP']
    rv=[numbers(s,'nm flux sigma') for s in spectra if s['instrument']=='RVS']
    ratios={}
    if xp:
        def avg(c):
            return st.mean(y for x,y,_ in xp if abs(x-c)<=5)
        for c in (473.7,516.5,563.5,656.3,787,914):
            flanks=[avg(c-15),avg(c+15)]
            ratios[str(c)]=avg(c)/st.mean(flanks) if min(flanks)>0 else None
        ratios['median_snr']=st.median(f/e for x,f,e in xp if e>0)
    if len(rv)==9:
        for i in (0,3,6):
            (_,a,ea),(l,b,eb),(_,c,ec)=rv[i:i+3]
            err=math.sqrt(eb**2+.25*(ea**2+ec**2))
            ratios['Ca'+str(l)]=[(a+c)/2-b,err,((a+c)/2-b)/err]
    return ratios
def transmission(g):
    """A partially covered photosphere. Invert G, predict BP-RP, score absolute residuals."""
    base=min(t[1] for t in g)
    ref=st.median(b-r for _,m,b,r in g if b and r and m<base+.3)
    a=[(10**(-.4*(m-base)),b-r-ref) for _,m,b,r in g if b and r]
    dmin=10**(-.4*(max(t[1] for t in g)-base))
    def trial(s,p):
        blue=(.511/.622)**(-p)
        red=(.777/.622)**(-p)
        loss=[]
        for tr,obs in a:
            direct=(tr-s)/(1-s)
            color=-2.5*math.log10((s+(1-s)*direct**blue)/(s+(1-s)*direct**red))
            loss.append(abs(obs-color))
        return st.mean(loss),s,p,-math.log((dmin-s)/(1-s))
    fits=[trial(i*.002,j*.025) for i in range(31) if i*.002<dmin for j in range(101)]
    return dict(color0=ref,min_fraction=dmin,grey=trial(0,0)[0],
                full=list(min(t for t in fits if t[1]==0)),partial=list(min(fits)))
def screen():
    reg=sorted(read('regions.csv'),key=lambda r:int(r['lo']))
    start=0
    for row in reg:
        assert int(row['lo'])==start<int(row['hi'])
        start=int(row['hi'])
    assert start==12<<59
    d=read('selection.csv')
    missing=read('unmatched.csv')
    assert len({r['source_id'] for r in d+missing})==len(d)+len(missing)
    assoc=read('associations.csv')
    assert {r['source_id'] for r in assoc}=={r['source_id'] for r in d if int(r['wise_hit'])}
    def dusty(r):
        j,k,a,b,c,s,t,u=[float(r[f] or 'nan') for f in 'Jmag Kmag W1mag W2mag W3mag snr1 snr2 snr3'.split()]
        return j-k>.8 and a-b>.35 and b-c>.8 and s>=5 and t>=5 and u>=3
    hits=[r for r in d if int(r['cuts'])]
    assert {r['source_id'] for r in assoc if dusty(r)}=={r['source_id'] for r in hits}
    vsx=read('vsx_counts.csv')
    kept=[r for r in hits if not any(int(r[f]) for f in ('vsx_hit','prior','gaia_flag'))]
    sample=read('sample.csv')
    assert {r['source_id'] for r in d if int(r['target'])}=={r['source_id'] for r in sample if r['key'] not in CONTROL}
    return dict(vsx_shards=len(vsx),vsx_rows=sum(int(r['num_rows']) for r in vsx),regions=len(reg),rows=sum(int(r['rows']) for r in reg),
                initial=sum(int(r['selected']) for r in reg),pre=len(d)+len(missing),
                missing=len(missing),joined=len(d),queried=sum(int(r['wise_queried']) for r in d),
                matched=sum(int(r['wise_hit']) for r in d),dust=len(hits),
                vsx=sum(int(r['vsx_hit']) for r in hits),survive=len(kept),
                inspected=sum(int(r['target']) for r in d),after=sum(int(r['target']) for r in kept),
                spectra=[sum(int(r[k])>0 for r in sample) for k in ('xp','rvs')])
def separation(a,b):
    x,y=map(math.radians,numbers(a,'ra dec'))
    v,w=map(math.radians,numbers(b,'ra dec'))
    return 2*206264.806*math.asin(math.sqrt(math.sin((y-w)/2)**2+math.cos(y)*math.cos(w)*math.sin((x-v)/2)**2))
def crowd(row):
    sep,ident=min((separation(row,r),r['id']) for r in read('field.csv') if r['id']!=row['source_id'])
    env=min((separation(row,r)/60,r['main_id']) for r in read('environment.csv'))
    nb=read('neighbor.csv')
    pair=[numbers(x,'neighbor target') for x in nb]
    span=[max(c)-min(c) for c in zip(*pair)]
    z=read('astrometry.csv')
    pos=[[st.median(float(x[k]) for x in z if (float(x['mag'])>17.5)==faint) for k in ('east','north')] for faint in (False,True)]
    return dict(separation=sep,neighbor_id=ident,env=list(env),pairs=len(nb),ranges=span,
                correlation=line(pair)[2],ztf_n=len(z),centroids=pos,shift=math.dist(*pos))
def emission(row):
    src=read('desi.csv')[0]
    lines=[numbers(s,'wavelength flux ivar') for s in read('desi_lines.csv')]
    result=dict(z=float(src['redshift']),offset=separation(row,src))
    for center in (4862.68,6504.1,6564.61,8607.6):
        band=[(w,y,v) for w,y,v in lines if abs(w-center)<8]
        base=[(y,v) for w,y,v in lines if 12<=abs(w-center)<=24]
        continuum=st.median(y for y,v in base)
        total=.8*sum(y-continuum for w,y,v in band)
        uncertainty=.8*math.sqrt(sum(1/v for w,y,v in band)+len(band)**2*math.pi/2*st.median(1/v for y,v in base)/len(base))
        result[str(center)]=[max(band,key=lambda q:q[1])[0],total,uncertainty,-total/continuum]
    return result
def timed_pairs(g,w,band):
    # Pair each seasonal IR visit to a single optical median. Shift the complete
    # sequence of IR magnitudes, keeping the observing windows fixed.
    def pairs(shift=0,lag=0):
        return [(st.median(opt),w[(i+shift)%len(w)][band]) for i,(t,*_) in enumerate(w)
                if (opt:=[m for u,m,*_ in g if abs(u-(t-lag))<=45])]
    r=[line(pairs(i))[2] for i in range(len(w))]
    return dict(synchronous=[len(pairs()),r[0]],shifts_as_extreme=sum(abs(v)>=abs(r[0])-1e-10 for v in r),
                trials=len(r),lag180=line(pairs(lag=180)),lead180=line(pairs(lag=-180)))
def compute():
    sample=read('sample.csv')
    lc=sum([read(q+'.csv') for q in ('gaia','infrared','ztf','patrol')],[])
    spec=sum([read('spectra%d.csv'%i) for i in range(3)],[])
    result={'_screen':screen()}
    for row in sample:
        key=row['key']
        bands={}
        for r in lc:
            if r['key']==key:
                bands.setdefault(r['band'],[]).append(tuple(float(r[k]) if r[k] else None for k in ('mjd','mag','mag2','mag3')))
        g=bands['G']
        w=bands.get('W',[])
        zg,zr=bands.get('zg',[]),bands.get('zr',[])
        def values(s):return [t[1] for t in s]
        gmag=values(g)
        gr=[(m,m-r) for t,m,*_ in zg for u,r,*_ in zr if abs(u-t)<.30]
        r=dict(Gspan=max(gmag)-min(gmag),G90=width(gmag),W1_90=width(values(w)),
               W2_90=width([v[2] for v in w]),r90=width(values(zr)),
               bp_rp=line([(m,b-p) for t,m,b,p in g if b and p]),gr=line(gr),
               chemistry=chemistry([s for s in spec if s['key']==key]))
        r['periods']={k:period(byday([(v[0],v[1]) for v in b]),80 if k=='W' else 10) for k,b in bands.items() if k in ('G','zr','zg','W','ag','aV')}
        if w:r['periods']['W2']=period([(v[0],v[2]) for v in w],80)
        if key in FOCUS:
            r['mags']=sedpoints(row,g)
            r['sed']=fit(r['mags'],*numbers(row,'parallax parallax_error'))
            r['periods']['r_short']=period([(v[0],v[1]) for v in zr],1.1,10)
            for k,b in [('G',g),('zr',zr)]:
                pairs=[(st.median(vs),ir) for t,ir,*_ in w if (vs:=[y for x,y,*_ in b if abs(x-t)<=45])]
                r[k+'_W1']=line(pairs)
                # Compare successive observations separated by 10 to 120 d, no interpolation.
                series=sorted(byday([(x,y) for x,y,*_ in b]))
                rates=[(y2-y1)/(t2-t1) for (t1,y1),(t2,y2) in zip(series,series[1:]) if 10<=t2-t1<=120]
                r[k+'_rates']=[len(rates),max(rates),min(rates)] if rates else None
            if key in ('40899542','J1927'):
                r['timing']=[timed_pairs(g,w,col) for col in (1,2)]
                xy=[(m,b-p) for _,m,b,p in g if b and p]
                r['robust_slope']=st.median((y-v)/(x-u) for x,y in xy for u,v in xy if x>u)
            if key=='40899542':
                r['transmission']=transmission(g)
                r['counts']={k:len(b) for k,b in bands.items()}
                r['grange']=[min(gmag),max(gmag)]
                r['colors']=[float(row[a+'mag'])-float(row[b+'mag']) for a,b in [('J','K'),('W1','W2'),('W2','W3'),('W3','W4')]]
            if key=='J1927':
                r['crowd']=crowd(row)
                r['transmission']=transmission(g)
                t0=max(g,key=lambda v:v[1])[0]
                closest=min(w,key=lambda v:abs(v[0]-t0))
                r['ir_at_min']=[closest[0]-t0,closest[1],closest[2],st.median(values(w)),st.median(t[2] for t in w)]
                r['omit_w2']=fit(r['mags'],*numbers(row,'parallax parallax_error'),omit=(7,))
                r['warm_star']=fit(r['mags'],*numbers(row,'parallax parallax_error'),fixed=4800)
                r['counts']={k:len(b) for k,b in bands.items()}
                r['gr_wide']=[line([(m,m-z) for t,m,*_ in zg for u,z,*_ in zr if abs(u-t)<dt]) for dt in (3,5)]
                r['colors']=[float(row[a+'mag'])-float(row[b+'mag']) for a,b in [('J','K'),('W1','W2'),('W2','W3'),('W3','W4')]]
                r['event']=[list(min(g,key=lambda x:abs(x[0]-v))[:2]) for v in (57984.1,57987.45,58031.58,58060.14)]
                i,j,k,l=r['event']
                r['edges']=[j[0]-i[0],j[1]-i[1],l[0]-k[0],k[1]-l[1]]
                r['grange']=[min(gmag),max(gmag)]
                r['g_dropouts']=[sum((not b or not p) and m>18 for t,m,b,p in g),sum(m>18 for m in gmag)]
                r['G_W2']=line([(st.median(vs),ir) for t,_,ir,_ in w if (vs:=[y for x,y,*_ in g if abs(x-t)<=45])])
            if key=='J1901':
                for k,b in [('zr',zr),('W',w)]:
                    vals=[st.median(y for t,y,*_ in b if l<=t<h) for l,h in [(58200,58900),(60030,60280),(60300,60700)]]
                    r[k+'_windows']=vals
        if key=='17153059':
            r['desi']=emission(row)
            raw=read('emitter_ztf.csv')
            r['exposure_counts']={b:sum(q['filtercode']==b for q in raw) for b in ('zg','zr','zi')}
        result[key]=r
    return result
def main():
    if not __debug__:raise RuntimeError("Run without -O to enable integrity checks")
    paths={p.name for p in ROOT.iterdir() if p.is_file()}
    assert paths==set(HASHES),'unexpected or missing data file'
    for name,h in HASHES.items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    got=compute()
    expected=json.loads((ROOT/'measurements.json').read_text())
    def check(a,b):
        if isinstance(a,dict):
            assert set(a)==set(b)
            for k in a:check(a[k],b[k])
        elif isinstance(a,list):
            assert len(a)==len(b)
            for x,y in zip(a,b):check(x,y)
        elif isinstance(a,(int,float)):assert math.isclose(a,b,rel_tol=2e-6,abs_tol=1e-19),(a,b)
        else:assert a==b
    check(got,expected)
    for k in FOCUS:
        print(k,json.dumps(got[k],sort_keys=True))
    print('Screen',got['_screen'])
    print('PASS',len(HASHES),'files,',len(got)-1,'objects')
if __name__=='__main__':main()

