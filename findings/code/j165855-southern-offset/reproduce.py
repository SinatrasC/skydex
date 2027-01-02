"""Offline re-fit of Chandra spectra with Poisson source and background errors.
Run with Python 3.10+ using -I. Inputs include the response integrated over
each channel group and Wilms-abundance TBabs cross sections in 1e-22 cm^2.
"""
import csv, hashlib, json, math
from pathlib import Path

D = Path(__file__).resolve().parent/'data'
KEV = 1.602176634e-9
MPC = 3.0856775814913673e24
FAC = 4*math.pi*KEV**3/(6.62607015e-27**3*2.99792458e10**2)*(1e5/(MPC/100))**2
STEP = 0.002
# Integral from x to infinity of t^(5/3)/(exp(t)-1) dt.
tail = [0.0]*25001
for i in range(24999,-1,-1):
    t = (i+0.5)*STEP
    tail[i] = tail[i+1]+STEP*t**(5/3)/math.expm1(t)

def disk(e, temp):
    x = e/temp
    if x>=50:
        return 0.
    i=int(x/STEP)
    f=x/STEP-i
    return FAC*e*e*(4/3)*x**(-8/3)*((1-f)*tail[i]+f*tail[i+1])

def ph(e,typ,p):
    return e**(-p) if typ=='pl' else disk(e,p)

def dot(a,b):
    return sum(map(float.__mul__,a,b))

def profbg(m,s,b,a):
    y=a*(s+b)-(1+a)*m
    return (y+math.sqrt(y*y+4*a*(1+a)*b*m))/(2*(1+a))

def dev(n,m):
    return m-n+n*math.log(n/max(m,1e-100)) if n else m

def amplitude(o,v):
    a=o['alpha'];s=o['src'];b=o['bg']
    lo,hi=0.,(sum(s)+1)/sum(v)
    for _ in range(27):
        norm=(lo+hi)/2
        grad=0.
        for t,x,y in zip(v,s,b):
            m=norm*t
            mu=m+profbg(m,x,y,a)
            grad+=t*(1-x/max(mu,1e-100))
        if grad>0: hi=norm
        else: lo=norm
    w=0.;pred=[]
    for t,x,y in zip(v,s,b):
        m=norm*t
        bg=profbg(m,x,y,a)
        w+=2*(dev(x,m+bg)+dev(y,bg/a))
        pred.append(m+bg)
    return w,norm,pred

def solve(spec,typ):
    obs=spec['obs']
    cache={}
    def obj(x,y):
        if (x,y) not in cache:
            if not -4<=x<=1.5 or not (0.1<=y<=5.0 if typ=='pl' else -1.3<=y<=1.3):
                return 1.e90
            par=y if typ=='pl' else 10**y
            v=[ph(e,typ,par)*math.exp(-s*10**x) for e,s in zip(spec['e'],spec['sigma'])]
            res=[amplitude(o,[dot(row,v) for row in o['rsp']]) for o in obs]
            cache[x,y]=(sum(a[0] for a in res),res)
        return cache[x,y][0]
    x,y=-0.6,1.5 if typ=='pl' else .2
    dx,dy=.6,.4 if typ=='pl' else .25
    for _ in range(60):
        w,xx,yy=min((obj(x+i*dx,y+j*dy),x+i*dx,y+j*dy) for i in [-1,0,1] for j in [-1,0,1])
        if xx==x and yy==y:
            dx*=.5;dy*=.5
            if dx<.0003:break
        x,y=xx,yy
    par=y if typ=='pl' else 10**y
    # Observed energy flux 0.5-8 keV. Instrument channels stop at 7 keV.
    factor=sum(e*KEV*.01*ph(e,typ,par)*math.exp(-s*10**x)
               for e,s in zip(spec['e'],spec['sigma']) if .5<=e<8.)
    shape = [ph(e,typ,par)*math.exp(-s*10**x) for e,s in zip(spec['e'],spec['sigma'])]
    rows=[]
    for o,(best,n,pr) in zip(obs,cache[x,y][1]):
        a=o['alpha']
        v=[dot(row,shape) for row in o['rsp']]
        def loss(z):
            total=0.
            for t,s,b in zip(v,o['src'],o['bg']):
                m=z*t
                bg=profbg(m,s,b,a)
                total+=2*(dev(s,m+bg)+dev(b,bg/a))
            return total
        def limit(r):
            l=n
            for _ in range(42):
                mid=(l+r)/2.
                if loss(mid)>best+2.7055434541: r=mid
                else: l=mid
            return l*factor
        rows.append(dict(obsid=o['obsid'],norm=n,flux=n*factor,lo=limit(0.),hi=limit(10*n),model=pr))
    return dict(nh22=10**x,parameter=par,deviance=w,epochs=rows)

def pchance(flux,theta):
    # Lehmer et al. 2012 Table 1 observed full band, S in 1e-14.
    b=.81;f=flux/1e-14
    dens=562.2*b**(2.35-1.34)*max(f,b)**(1-2.35)/(2.35-1)
    if f<b: dens+=562.2*(f**(-.34)-b**(-.34))/.34
    area=4*math.pi*math.sin(math.radians(theta/3600)/2)**2*(180/math.pi)**2
    return dens,-math.expm1(-dens*area)

def fitall(spec,host):
    result={}
    for typ in ['pl','disk']:
        fit=solve(spec,typ)
        fs=[]
        for epoch in fit['epochs']:
            f=epoch['flux'];fs.append(f)
            epoch['L']=4*math.pi*(MPC*host['distance_Mpc'])**2*f
            if typ=='disk':
                epoch['Rproj_km']=100*host['distance_Mpc']*math.sqrt(epoch['norm'])
        mean=sum(f*o['exposure'] for f,o in zip(fs,spec['obs']))/sum(o['exposure'] for o in spec['obs'])
        density,pc=pchance(mean,host['offset_arcsec'])
        fit.update(ratio=max(fs)/min(fs),mean_flux=mean,agn_per_deg2=density,pchance=pc,
                   peak_pchance=pchance(max(fs),host['offset_arcsec'])[1])
        result[typ]=fit
    return result

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a: compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y)
    elif isinstance(a,float):
        assert math.isclose(a,b,rel_tol=1.e-6,abs_tol=1.e-27),(a,b)
    else: assert a==b

def csvrows(file):
    with (D/file).open(newline='',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def sep(ra,dec,ra2,dec2):
    d=math.radians(dec);d2=math.radians(dec2)
    s=math.sin((d2-d)/2)**2+math.cos(d)*math.cos(d2)*math.sin(math.radians(ra2-ra)/2)**2
    return math.degrees(2*math.asin(math.sqrt(s)))*3600

def derive(host,fits):
    ra,dec=host['xra'],host['xdec']
    offset=sep(ra,dec,host['ra'],host['dec'])
    compare(offset,host['offset_arcsec'])
    proj=math.radians(offset/3600)*host['distance_Mpc']*1.e3/(1+host['redshift'])**2
    compare(proj,host['projected_kpc'])
    opt={}
    for row in csvrows('optical.csv'):
        if row['source']==host['object'] and row['image']=='sLS11f':
            f=float(row['gross'])-float(row['bg'])*int(row['pixels'])
            compare(f,float(row['flux_nmgy']))
            mag=22.5-2.5*math.log10(f)
            compare(mag,float(row['mag']))
            opt[row['band']]=mag
    nu=2.99792458e18/6231.
    optical=nu*10**(-.4*(opt['r']+48.6))
    wise=csvrows('wise.csv')[0]
    v=csvrows('vista.csv')[0]
    color=float(wise['w1mpro'])-float(wise['w2mpro'])
    err=math.hypot(float(wise['w1sigmpro']),float(wise['w2sigmpro']))
    return dict(offset_arcsec=offset,projected_kpc=proj,aperture_ab=opt,
        nu_fnu_r=optical,log_xr=math.log10(fits['pl']['mean_flux']/optical),
        wise_offset=sep(ra,dec,float(wise['ra']),float(wise['dec'])),
        wise_color=color,wise_color_err=err,vista_offset=sep(ra,dec,float(v['_RAJ2000']),float(v['_DEJ2000'])),
        J_minus_Ks=float(v['Jap3'])-float(v['Ksap3']),
        mean_L=4*math.pi*(MPC*host['distance_Mpc'])**2*fits['pl']['mean_flux'])

def chance_rows(host,fits):
    rows=[]
    for k,model in fits.items():
        for ep in model['epochs']+[dict(obsid='mean',flux=model['mean_flux'])]:
            n,p=pchance(ep['flux'],host['offset_arcsec'])
            rows.append(dict(model=k,epoch=str(ep['obsid']),flux=ep['flux'],N_deg2=n,p_chance=p))
    return rows

def check_epochs(spec):
    events=csvrows('photons.csv')
    epochs=csvrows('epochs.csv')
    gtis=csvrows('gti.csv')
    timing=csvrows('timing.csv')
    assert len(epochs)==len(spec['obs'])==len(timing)==len(gtis)
    for ep,o,t,gt in zip(epochs,spec['obs'],timing,gtis):
        assert ep['obsid']==str(o['obsid'])==t['obsid']==gt['obsid']
        assert int(ep['src'])==sum(o['src']) and int(ep['bg'])==sum(o['bg'])
        compare(o['alpha'],float(ep['alpha']))
        selected=[r for r in events if r['obsid']==ep['obsid'] and float(r['r'])<1.5]
        assert len(selected)==int(t['n'])==int(ep['n_ap'])
        assert sum(float(r['energy'])<2000 for r in selected)==int(t['soft'])
        assert len(selected)-int(t['soft'])==int(t['hard'])
        lo,hi=float(gt['start']),float(gt['stop'])
        values=sorted((float(r['t'])-lo)/(hi-lo) for r in selected)
        assert 0<=values[0]<=values[-1]<=1
        bins=[0]*8
        for v in values: bins[min(7,int(8*v))]+=1
        assert bins==list(map(int,t['bins'].split()))
        ks=max(max(abs(v-i/len(values)),abs(v-(i+1)/len(values))) for i,v in enumerate(values))
        compare(ks,float(t['ks_D']))
        assert float(ep['exp_fraction'])>.98 and all(int(ep[k])==0 for k in ('edge','conf','multi'))
        assert ep['dither']==ep['streak']=='False'
    assert {e['obsid'] for e in events}=={e['obsid'] for e in epochs}



def main():
    if not __debug__: raise RuntimeError('Run without -O')
    manifest=json.loads((D/'manifest.json').read_text())
    for f,h in manifest.items():
        assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h,f
    spec=json.loads((D/'spectra.json').read_text())
    check_epochs(spec)
    host=json.loads((D/'host.json').read_text())
    fits=fitall(spec,host)
    compare(fits,json.loads((D/'fits.json').read_text()))
    compare(derive(host,fits),json.loads((D/'derived.json').read_text()))
    rows=csvrows('chance.csv')
    for row in rows:
        for k in ('flux','N_deg2','p_chance'): row[k]=float(row[k])
    compare(chance_rows(host,fits),rows)
    for k,z in fits.items():
        print(k,'NH22 %.4g, shape %.4g, peak L %.4g, ratio %.4g, P %.5g' %
            (z['nh22'],z['parameter'],max(o['L'] for o in z['epochs']),z['ratio'],z['pchance']))
    print('PASS',len(manifest),'frozen tables and both model fits. Distance is conditional.')
if __name__=='__main__':main()