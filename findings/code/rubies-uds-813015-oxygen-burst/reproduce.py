"""Offline check of frozen JWST pixels. Only the Python standard library is used."""
import csv, hashlib, json, math
from pathlib import Path
D = Path(__file__).resolve().parent / 'data'
C = 299792.458
def rows(name):
    with (D/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))
def load(name):
    return json.loads((D/name).read_text(encoding='utf8'))
def inv(a):
    n=len(a)
    b=[list(r)+[float(i==j) for j in range(n)] for i,r in enumerate(a)]
    for i in range(n):
        j=max(range(i,n), key=lambda j: abs(b[j][i]))
        b[i],b[j]=b[j],b[i]
        b[i]=[v/b[i][i] for v in b[i]]
        for j in range(n):
            if j!=i:
                b[j]=[v-b[j][i]*w for v,w in zip(b[j],b[i])]
    return [r[n:] for r in b]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def gaussian(w,d,mu,s):
    t=math.sqrt(2)*s
    return (math.erf((w+d/2-mu)/t)-math.erf((w-d/2-mu)/t))/(2*d)
def design(w,d,fit):
    # Flux is in 10^-19 erg/s/cm^2 per rest Angstrom. The first term is f_lambda at 5000 A.
    if fit['continuum']=='jump':
        x=[1,(w-3646)/500,float(w<3646)]
    else:
        scale=(5000/w)**2 if fit['continuum']=='flat_nu' else 1.
        x=[scale]
        if fit['continuum']=='linear':
            x.append((w-fit['ref'])/500)
    return x+[gaussian(w,d,mu,s) for mu,s in fit['profiles'].values()]
def observations(data,fit):
    for row in data:
        if row['mode']!=fit['mode']: continue
        w,d,flux,err,z=[float(row[k]) for k in ('rest_A','width_A','uJy','err_uJy','zref')]
        if not any(lo<=w<=hi for lo,hi in fit['windows']):continue
        conv=299792458/(w*w*(1+z))
        yield w,d,flux*conv,err*conv
def solve(data,fit):
    obs=list(observations(data,fit))
    a=[[v/e for v in design(w,d,fit)] for w,d,y,e in obs]
    b=[y/e for w,d,y,e in obs]
    at=list(zip(*a))
    cov=inv([[dot(x,y) for x in at] for y in at])
    rhs=[dot(x,b) for x in at]
    beta=[dot(v,rhs) for v in cov]
    chi=sum((y-dot(x,beta))**2 for x,y in zip(a,b))
    n=len(b)
    offset=len(beta)-len(fit['profiles'])
    k=len(beta)+fit['nonlinear']
    result=dict(n=n,k=k,chi2=chi,bic=chi+k*math.log(n),coeff=beta,
                err=[math.sqrt(r[i]) for i,r in enumerate(cov)],
                sn=[v/math.sqrt(cov[i][i]) for i,v in enumerate(beta)])
    if 'O5007' in fit['profiles']:
        line=sum(beta[offset:offset+3])
        g=[-line/beta[0]**2]+[0]*(offset-1)+[1/beta[0]]*3+[0]*(len(beta)-offset-3)
        result.update(ew=line/beta[0],ew_err=math.sqrt(dot(g,[dot(r,g) for r in cov])),
                      flux=line,flux_err=math.sqrt(sum(sum(r[offset:offset+3]) for r in cov[offset:offset+3])))
        result['line_cov_c']=sum(cov[0][offset:offset+3])
    if 'O3729' in fit['profiles']:
        result['cov_OII']=cov[-2][-1]
    return result
def stats(data,models):
    return {k:solve(data,m) for k,m in models.items()}

def trace_checks(data,models):
    spec={(r['mode'],r['pixel']):r for r in data}
    pix=rows('trace.csv')
    out={}
    for mode in ('PRISM','G395M'):
        for tag in ('opt','gamma','oii'):
            fit=models[mode+'_'+tag]
            # Fit the same line templates independently in each spatial row.
            # Convert uJy weights to inverse-variance errors for the linear solver.
            grid={}
            lo,hi={'opt':(4750,5110),'gamma':(4270,4405),'oii':(3690,3760)}[tag]
            for p in pix:
                if p['mode']!=mode or not 10<=int(p['y'])<=20:continue
                row=spec[mode,p['pixel']]
                if not lo<float(row['rest_A'])<hi:continue
                grid.setdefault(int(p['y']),[]).append(dict(row,uJy=p['uJy'],err_uJy=1/math.sqrt(float(p['weight']))))
            fit=dict(fit,windows=[[lo,hi]],continuum='flat_nu')
            results={i:solve(v,fit) for i,v in grid.items() if len(v)>=len(fit['profiles'])+2}
            for j,line in enumerate(fit['profiles'],1):
                def extract(i):
                    sub=[results[r] for r in range(max(10,i-1),min(i+2,21))]
                    flux=sum(v['coeff'][j] for v in sub)
                    err=math.sqrt(sum(v['err'][j]**2 for v in sub))
                    return [flux,err,flux/err]
                core=extract(15)
                positive=[(r,max(0,results[r]['coeff'][j])) for r in range(13,18) if r in results]
                cen=sum((i-15)*a for i,a in positive)/sum(a for i,a in positive)
                out[mode+'_'+line]=dict(center_offset_px=cen,central=core,nod_minus=extract(10),nod_plus=extract(20),
                    row_fraction=max(v for i,v in positive)/sum(v for i,v in positive))
    return out
def photo():
    from statistics import median
    pixels=rows('aperture.csv')
    blanks=rows('blanks.csv')
    phot={}
    for m in rows('photometry.csv'):
        band=m['band']
        a=[float(r['nJy']) for r in pixels if r['band']==band]
        b=[float(r['nJy']) for r in blanks if r['band']==band]
        med=median(b)
        noise=1.4826*median(abs(v-med) for v in b)
        value=sum(a)
        for k,v in [('flux_nJy',value),('err_nJy',noise),('snr',value/noise)]:
            check(v,float(m[k]),band+' '+k)
        phot[band]=(value,noise)
    return phot
def angular(z):
    # Flat LCDM, H0 = 70 km/s/Mpc, Omega_m = 0.3. Simpson integration.
    n=4096
    dc=C/70*z/(3*n)*sum((1 if i in (0,n) else 2 if i%2==0 else 4)/math.sqrt(.3*(1+z*i/n)**3+.7) for i in range(n+1))
    return dc*1000/(1+z)*math.pi/648000,dc*(1+z)
def calzetti(w):
    return 2.659*(-2.156+1.509/w-.198/w**2+.011/w**3)+4.05
def oxygen(R,o3,o2,ne=100.):
    # Conditional two-zone approximation. Neither the density nor the temperature is secure.
    t=1.5
    for _ in range(25):
        x=1.e-4*ne/math.sqrt(t)
        ct=(8.44-1.09*t+.5*t*t-.08*t**3)*(1+.0004*x)/(1+.044*x)
        t=1.432/math.log10(R/ct)
    u=.7*t+.3
    opp=math.log10(o3)+6.200+1.251/t-.55*math.log10(t)-.014*t
    op=math.log10(o2)+5.961+1.676/u-.4*math.log10(u)-.034*u+math.log10(1+1.35e-4*ne/math.sqrt(u))
    return [t*1.e4,math.log10(10**opp+10**op)]
def physical(stats,models,meta,phot,morph):
    f=stats
    out={}
    z=meta['G395M']['z_best']
    scale,dl=angular(z)
    out.update(kpc_arcsec=scale,luminosity_distance_Mpc=dl)
    for mode in meta:
        opt=f[mode+'_opt']
        gamma=f[mode+'_gamma']
        hb,o49,o50=opt['coeff'][2:]
        hg,aur=gamma['coeff'][2:]
        r=hg/hb
        er=r*math.hypot(1/gamma['sn'][2],1/opt['sn'][2])
        fac=2.5*4.05/(calzetti(.434168)-calzetti(.486268))
        av=fac*math.log10(.468/r)
        center,sig=models[mode+'_opt']['profiles']['O5007']
        out[mode]=dict(zfit=(1+meta[mode]['z'])*center/5008.24-1,
            fwhm_observed_kms=2.35482*C*sig/center,Hg_Hb=r,err_Hg_Hb=er,Av_formal=av,Av_sigma=fac*er/(r*math.log(10)),
            Av_nonnegative=max(0.,av),O3_Hb=o50/hb,doublet=o50/o49,EW=opt['ew'],EW_error=opt['ew_err'],
            dBIC_lines=f[mode+'_null']['bic']-opt['bic'],dBIC_4363=f[mode+'_gamma0']['bic']-gamma['bic'],
            L5007_uncorrected=4*math.pi*(dl*3.085677581491367e24)**2*o50*1e-19)
    out['dBIC_jump']=f['PRISM_nojump']['bic']-f['PRISM_jump']['bic']
    out['dBIC_broad_signed']=f['G395M_opt']['bic']-f['G395M_broad_signed']['bic']
    if 'G395M_broad_grid' in f:out['dBIC_broad_grid']=f['G395M_opt']['bic']-f['G395M_broad_grid']['bic']
    q=f['G395M_oii']
    den,num=q['coeff'][-2:]
    ratio=num/den
    out['OII_3729_3726']=ratio
    out['OII_ratio_err']=math.sqrt(q['err'][-1]**2+ratio**2*q['err'][-2]**2-2*ratio*q['cov_OII'])/den
    out['ne_formal']=(.3771*2468-638.4*ratio)/(ratio-.3771)
    hb,o49,o50=f['PRISM_opt']['coeff'][2:]
    o2=f['PRISM_oii']['coeff'][-1]
    aur=f['PRISM_gamma']['coeff'][-1]
    out['O32']=(o49+o50)/o2
    out['conditional_Te_OH']=[oxygen((o49+o50)/(aur+i*f['PRISM_gamma']['err'][-1]),(o49+o50)/hb,o2/hb) for i in (-1,0,1)]
    out['morphology']={}
    for band,m in morph.items():
        rad=[m[k]['re_major_arcsec']*math.sqrt(m[k]['q'])*scale for k in ('fiducial','psf_90','psf_110','free_n')]
        v=m['fiducial']
        out['morphology'][band]=dict(re_kpc=rad,core_fraction=v['core_nJy']/(v['core_nJy']+v['host_nJy']),
                                       star_minus_extended_chi2=v['chi2_star']-v['chi2'])
    a,sa=phot['F410M'];b,sb=phot['F356W']
    out['F410M_F356W']=[a/b,a/b*math.hypot(sa/a,sb/b)]
    out['projected_kpc_per_0p1_arcsec']=.1*scale
    return out
def check(a,b,label):
    if isinstance(a,dict):
        if set(a)!=set(b):raise ValueError('key mismatch '+label)
        for k in a:check(a[k],b[k],label+'/'+k)
    elif isinstance(a,list):
        if len(a)!=len(b):raise ValueError(label)
        for i,(u,v) in enumerate(zip(a,b)):check(u,v,label+str(i))
    elif not math.isclose(a,b,abs_tol=1.e-7,rel_tol=1.e-7):
        raise ValueError(f'{label} {a} != {b}')

def joint(f,tag):
    # At fixed EW, optimize the individual normalization of each spectrum.
    def delta(w):
        value=0.
        for mode in ('PRISM','G395M'):
            r=f[mode+'_'+tag]
            var=r['flux_err']**2+(w*r['err'][0])**2-2*w*r['line_cov_c']
            value+=(r['flux']-w*r['coeff'][0])**2/var/max(1,r['chi2']/(r['n']-r['k']))
        return value
    lo,hi=1000,8500
    for _ in range(100):
        a,b=(lo*2+hi)/3,(hi*2+lo)/3
        if delta(a)<delta(b):hi=b
        else:lo=a
    w=(lo+hi)/2
    def limit(bound,d):
        a,b=w,bound
        for _ in range(80):
            m=(a+b)/2
            if delta(m)<delta(w)+d:a=m
            else:b=m
        return (a+b)/2
    return dict(EW=w,lo68=limit(1000,1),hi68=limit(8500,1),lo95=limit(1000,3.84146),
                hi95=limit(8500,3.84146),delta_at_3000=delta(3000)-delta(w),minimum=delta(w))
def synthetic(data,phot,models,f):
    pr={r['pixel']:r for r in data if r['mode']=='PRISM'}
    m=models['PRISM_opt']
    weights=rows('throughput.csv')
    result={}
    for band in ('F356W','F410M','F444W','F460M'):
        tot,var,lines=0.,0.,0.
        for a in weights:
            r=pr[a['pixel']]
            w,d=float(r['rest_A']),float(r['width_A'])
            wt=1000*float(a[band])
            tot+=wt*float(r['uJy'])
            var+=(wt*float(r['err_uJy']))**2
            lines+=wt*dot(design(w,d,m)[2:],f['PRISM_opt']['coeff'][2:])*w*w*(1+float(r['zref']))/299792458
        result[band]=dict(nJy=tot,err_nJy=math.sqrt(var),line_fraction=lines/tot)
    result['ratio_410_444']=result['F410M']['nJy']/result['F444W']['nJy']
    a,b=phot['F410M'],phot['F444W']
    result['imaging_ratio_410_444']=[a[0]/b[0],a[0]/b[0]*math.hypot(a[1]/a[0],b[1]/b[0])]
    return result
def derived(data,models,f):
    phot=photo()
    out=physical(f,models,load('spectra_meta.json'),phot,load('morphology.json'))
    out['synthetic']=synthetic(data,phot,models,f)
    out['profile']={tag:joint(f,tag) for tag in ('opt','local','wide','nu')}
    return out

def verify():
    hashes=load('sha256.json')
    for file,digest in hashes.items():
        if hashlib.sha256((D/file).read_bytes()).hexdigest()!=digest:
            raise ValueError('SHA-256 mismatch in '+file)
    data=rows('spectra.csv')
    models=load('models.json')
    f=stats(data,models)
    check(f,load('fits.json'),'fit')
    spatial=trace_checks(data,models)
    check(spatial,load('spatial.json'),'trace')
    ctrl=load('benchmark.json')
    check(solve(ctrl['pixels'],ctrl['model']),ctrl['result'],'GN-z11')
    count=load('funnel.json')
    check(sum(count['gratings'].values()),count['rows'],'catalog size')
    check(len(rows('nitrogen.csv')),count['z_gt_4_any_NIV_or_NIII_snr_ge5'],'N screen')
    check(len(rows('ew.csv')),count['z_gt_5_O5007_gt10_Hb_gt5_each_EW_positive_rest_sum_gt3000'],'EW screen')
    check(len(rows('colors.csv')),count['plus_F150W_F200W_gt1_and_F444W_F277W_gt2'],'colors')
    check(len(rows('shortlist.csv')),count['PRISM_and_Hb_gt11_and_DJA_F444W_notna_exact_position_dedup'],'shortlist')
    results=derived(data,models,f)
    check(results,load('physical.json'),'derived')
    print('OK',len(hashes),'SHA-256 checks,',len(f),'linear fits at frozen profiles,',len(spatial),'spatial line tests')
    print('GN-z11 N III] S/N %.2f'%ctrl['result']['sn'][-1])
    for mode in ('PRISM','G395M'):
        r=results[mode]
        print('%s EW %.1f +/- %.1f A, delta BIC lines %.1f, 4363 %.2f'%(mode,r['EW'],r['EW_error'],r['dBIC_lines'],r['dBIC_4363']))
        print('  Hbeta, O4959, O5007 S/N',' '.join('%.2f'%s for s in f[mode+'_opt']['sn'][2:]))
        for name in ('Hb','O4959','O5007'):
            q=spatial[mode+'_'+name]
            if not (abs(q['center_offset_px'])<.5 and q['central'][2]>7 and q['nod_minus'][2]<-3 and q['nod_plus'][2]<-3):
                raise ValueError('Line trace failed '+mode+' '+name)
    pr=results['profile']['opt']
    print('Shared EW %.1f A (68%% interval %.1f to %.1f)'%(pr['EW'],pr['lo68'],pr['hi68']))
    print('F410M/F444W %.3f, synthetic %.3f, F410M Re %.3f kpc'%(results['synthetic']['imaging_ratio_410_444'][0],results['synthetic']['ratio_410_444'],results['morphology']['F410M']['re_kpc'][0]))
    print('Candidate only. This offline check cannot establish novelty.')
if __name__=='__main__':
    verify()
