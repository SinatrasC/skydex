"""Offline arithmetic and integrity checks for the J175037+671717 candidate.
Python 3.9+. No network access or third-party packages. Does not refit the mosaics.
"""
import csv
import hashlib
import json
from math import atan2, cos, degrees, exp, expm1, hypot, isclose, log, log10, pi, radians, sin, sqrt
from pathlib import Path
from statistics import mean, median, pstdev, stdev

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
HASHES = {
    "all_pairs.csv": "b2609ca077b7b5dbf1cbfe0b821b52c8e49d34b282cedf14a38fd955d5756e0e",
    "ancillary.csv": "2711cc4f501000542f04fb815014c583f6036fc153f4924de27defdf5378dda4",
    "astrometry.csv": "2a1856c24878aab04ed05a139ae577bb46c0724676273b61eff9d200c42eeb39",
    "colors.csv": "f291ee144298011fad0b4a63a0d56e6b7b488ca0722bf8627f70de40af28a94c",
    "core_colors.csv": "5acc72f5a6942137f987c4c0c4d0383416b9048ec3413bda9e283d1a60f820d5",
    "core_crossmatch.csv": "338fd4f39c30e3682d229b74b7c4f7e890be32137179f15cce5b28700dd8ad02",
    "core_epochs.csv": "5fcf9d99ce3e152d51ae7f96ab61acf4f06099f7250840715fde16a746783e14",
    "core_gaia.csv": "df41749f6925e264ed1cefd0d29efcbfb9a88115b0bfa572f4370ce711e526e4",
    "core_gravlens.csv": "9b6ece52f24670d19fdfed72f537deaac26ddc1302942d35b8d4f61a176c5519",
    "core_maxima.csv": "714d7ebb1c8257b62270a618fbb3324ec1cb558c30d0fc46ab578e4693838399",
    "core_mer.csv": "b1e9fa020b127054524441908dc82083d82ae0e12723636a5f8a722afc95733f",
    "core_milliquas.csv": "c329a776f477bd71af7d280ffe6ebd5cc40bd0d28f175667b89d7155f9c1fcf6",
    "core_models.csv": "8f89b989fd2940b0784d0ce77ee8e6b86b444ed5d414781ec3e11379bbaec134",
    "core_pixels.csv": "1ca41274bb902abd2002140e630e0ee676f89e8fd61fcdab030bbc5431e68fff",
    "core_prior.csv": "dc475b3f1749cc66943bd2afa92658152f143b0cef727e2d08b270499cb704c0",
    "core_sir.csv": "3e1a27fa4fbd6de5c85c871e4dd69a63d8f080a6e419504954c35869a2d21def",
    "core_tests.csv": "da8622eb8ca35cacb3aa7be58a64518762c835ec0c80521eaf6ddd10137452a0",
    "core_wise.csv": "91822ed31de4f82e892fe29c9e3b91acdf908c2b6582595c41e4583335b5ca4b",
    "cutouts.csv": "ccd560a2102e382d9570d4ae65267b1aa14328beb9bf4a979c77671c09481457",
    "decomposition.csv": "53dae84dd3e83e68b0a5fc6a465e3c3659ac154d48dddfb1e9cb6811ef24d5eb",
    "desi_spectra.csv": "83f7d81d3b71d73fcfcf4107a818a5f86831ae6aab9f4af18501c5c6c84096dc",
    "epochs.csv": "6509d8658f7b37114c15d6d9661113bba7bad1c30683de1ab1d336e088a31eb3",
    "exclusions.csv": "6f740d04565a0ebfd74a14257b35430ab6293a6468fdcbfb944f38bcc526daa6",
    "flags.csv": "7d27fae1fa352f0d1b5f5b5c25452923adf0fd8037c054e6528b19f3145a346b",
    "funnel.json": "9484a730b72358f31aecc7566b17d0f2016ee939b45783f8cb1901bc8ac17dbc",
    "gravlens.csv": "6f292a297a6e1733965c9776c9cf1a9c8dd561319cb40c1e82147d27529d9b2e",
    "hypotheses.csv": "8dc3d8df0529aafd665806677a18ad1b7a8fb78227791b5bffc49a4639723e3e",
    "lines.csv": "c652939dfacede70d5a372e007fb4ff4c5c087fcb3a176c66d60f51ff6964bdb",
    "motion.csv": "1acfa4d70f36b19e5ff5f9e0c6bfb22bb4cc74983aa213e3b2800fae21a17055",
    "qsoc.csv": "885afda9e6370827f04457f5f76b0a1c083fc7514de54ebb2d5f14ee98b8e6dd",
    "radio_pixels.csv": "51812f213ac2f7e115f5748ef8d4c29f439664b80980650e498c0bfd77de9ae0",
    "redshift_options.csv": "8a0286a735a926ac5401c3a3574ff537b0cfaec271885ac2230431fe0e71e657",
    "scorecard.csv": "e3c4698711f3ce4b67a1c98a026347175266fa86ff476eb70a49ea23b3ffcaa1",
    "selection.csv": "032a2274fd706137e3e7d526bb4d3272c75556ee0644d883089437b4662dff07",
    "shape_test.csv": "3249941ab838c5471c2bbed9efa49da00ada476e0529789cc6825f08db25c58d",
    "sir.csv": "a66d949663a1bfba0920575388f3f2201177a0d46d87236c03d01387d1f71c54",
    "variability.csv": "10bdcb19a7f8d465181b796331f9dcbad8694fff20cf4d1a416cd3fc2ed37590"
}
TAG = 'Q39633465863308900'


def read(name):
    with (DATA / (name+'.csv')).open(encoding='utf-8', newline='') as fp:
        return list(csv.DictReader(fp))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def close(a, b, atol=1e-6):
    check(isclose(float(a), float(b), abs_tol=atol, rel_tol=1e-7), (a,b))


def numbers(row, names):
    return [float(row[k]) for k in names.split()]


def proper_motion(r):
    x, sx, y, sy, rho = numbers(r,'pmra pmra_error pmdec pmdec_error pmra_pmdec_corr')
    a, b = x/sx, y/sy
    sn = sqrt((a*a - 2*rho*a*b + b*b)/(1-rho*rho))
    close(sn,r['pmsig'],2e-5)
    close(abs(float(r['parallax'])/float(r['parallax_error'])),r['plxsig'],2e-5)
    return sn


def geometry(r):
    a,d,b,e=map(radians,numbers(r,'ra dec raB decB'))
    x=cos(e)*sin(b-a)
    y=cos(d)*sin(e)-sin(d)*cos(e)*cos(b-a)
    z=sin(d)*sin(e)+cos(d)*cos(e)*cos(b-a)
    sep=3600*degrees(atan2(hypot(x,y),z))
    pa=degrees(atan2(x,y))%360
    close(sep,r['sep'])
    close(pa,r['pa'],2e-5)
    return sep,pa


def selection():
    c=json.loads((DATA/'funnel.json').read_text())
    groups=read('selection')
    count=lambda test: sum(int(r['n']) for r in groups if test(r))
    close(c['parent'],c['desi']+c['sdss_kept'])
    close(c['overlap'], count(lambda r:True))
    close(c['overlap_with_gaia'],count(lambda r:int(r['ng'])>0))
    close(c['multi'],count(lambda r:int(r['ng'])>=2))
    for key,col in [('euclid','is_euclid'),('roman','is_roman'),('mp','mp'),('jitter','jitter'),('both','pair')]:
        close(c[key],count(lambda r:r[col]=='True'))
    for s in ['DESI','SDSS']:
        close(c[s.lower()+'_overlap'],count(lambda r:r['survey']==s))
    close(c['union'],count(lambda r:any(r[k]=='True' for k in ['mp','jitter','pair'])))
    flags=read('flags')
    ids={r['TARGETID'] for r in flags}
    veto=read('exclusions')
    check(ids=={r['TARGETID'] for r in veto} and len(ids)==c['union'],'flag register')
    close(c['vis_pixels'],sum(r['VIS']=='nonblank' for r in veto))
    close(c['mp'],len({r['TARGETID'] for r in flags if float(r['ipd_frac_multi_peak'])>15}))
    both=[r for r in read('all_pairs') if r['both']=='True']
    for label,upper in [('stationary_unique',2.5),('stationary_in_range',2)]:
        close(c[label],len({tuple(sorted([r['A'],r['B']])) for r in both if .2<=float(r['sep'])<=upper}))
    print('Spectroscopic targets {parent:,} | in polygons {overlap:,} | Gaia matches {overlap_with_gaia:,} | flagged {union}'.format(**c))


def imaging():
    rows=read('core_models')
    vis=[r for r in rows if r['band']=='VIS' and r['model']=='doublehost' and r['n']=='1']
    wide=[r for r in vis if r['tag'].startswith('NEP')]
    deep=[r for r in vis if r['tag']==TAG]
    check(len(wide)==10 and len(deep)==3,'mosaic and reference counts')
    for r in vis:
        check(r['ok']=='True','primary fit failed')
        geometry(r)
        sh,=[s for s in rows if s['psf']==r['psf'] and s['model']=='singlehost']
        check(float(r['cost2'])<float(sh['cost2']),'single host comparison')
    v,=[r for r in deep if r['psf']=='ref'+TAG]
    sep,pa=geometry(v)
    x=[float(r['sep']) for r in wide]
    print(f'Deep VIS {sep:.6f} arcsec at {pa:.3f} deg | wide median {median(x):.6f}, sample SD {stdev(x):.6f}, range {min(x):.6f} to {max(x):.6f}')
    print('Three reference stars', [round(float(r['sep']),6) for r in deep])
    shape=read('shape_test')
    for ref in {r['psf'] for r in shape}:
        vals=[r for r in shape if r['psf']==ref]
        best=min(vals,key=lambda r:float(r['cost2']))
        check(len(vals)==5 and sum(numbers(best,'sigma_A_pix sigma_B_pix'))==0,'PSF broadening')
    for row in read('core_pixels'):
        a,b,c=numbers(row,'after_psfs sersic full_residual')
        close(a-b,c,3e-5)
    return rows,sep,float(v['ratio'])


def regression(x,y):
    a,b=mean(x),mean(y)
    slope=sum((t-a)*(f-b) for t,f in zip(x,y))/sum((t-a)**2 for t in x)
    return slope,pstdev(f-slope*t for t,f in zip(x,y))


def physics(rows,sep,ratio):
    colors=read('core_colors')
    dm=[];um=[]
    for r in colors:
        a,b=numbers(r,'FA FB')
        close(b/a,r['ratio'])
        dm.append(-2.5*log10(b/a))
        close(dm[-1],r['dm'])
        um.append(float(r['um']))
        vals=[float(k['FB'])/float(k['FA']) for k in rows if k['tag']==TAG and k['band']==r['band'] and k['model'].startswith('double') and k['ok']=='True']
        close(min(vals),r['minimum']);close(max(vals),r['maximum'])
    t,=read('core_tests')
    slope,rms=regression([(x/.55)**-1.2 for x in um],dm)
    close(slope,t['dust_k']);close(rms,t['dust_rms']);close(pstdev(dm),t['const_rms'])
    for comp in 'AB':
        mag=[float(r['mag'+comp]) for r in colors]
        alpha,scatter=regression([log10(x) for x in um],mag)
        close(alpha/2.5,t[comp+'_alpha_nu']);close(scatter,t[comp+'_pl_rms'])
        bb,temp=min((pstdev(2.5*log10(x**3*expm1(14387.77/x/k))-m for x,m in zip(um,mag)),k) for k in range(2000,16001,100))
        close(temp,t[comp+'_tempK']);close(bb,t[comp+'_bb_rms'])
    print('B/A VIS Y J H',*[round(float(r['ratio']),4) for r in colors],f' | constant/dust RMS {pstdev(dm):.4f}/{rms:.4f} mag')
    dl,ds,dls,zl=numbers(t,'Dl Ds Dls zl_assumed')
    th=sep/2/206264.806
    c=299792.458
    v=c*sqrt(th*ds/(4*pi*dls))
    mass=c*c*dl*ds*th**2/(4*4.30091727e-9*dls)
    delay=(1+zl)*dl*ds/dls*2*th**2*(1-ratio)/(1+ratio)*3.08567758149e19/c/86400
    close(sep/2,t['thetaE']);close(2*th*ds*1000,t['projected_kpc'])
    close(v,t['sigma']);close(mass,t['mass']);close(delay,t['delay_days'])
    print(f'Same-distance scale {2*th*ds*1000:.3f} kpc | hypothetical circular lens {v:.2f} km/s, {mass:.3g} solar masses, {delay:.3f} d')


def spectra():
    maxima={r['line']:int(r['maxima']) for r in read('core_maxima')}
    for r in read('lines'):
        mu,s,chi1,chi2,n=numbers(r,'centroid sigma_A chi1 chi2 n')
        fwhm=s/mu*2.35482*299792.458
        bic=chi2-chi1+3*log(n)
        close(fwhm,r['fwhm_kms']);close(bic,r['deltaBIC21'])
        if r['tag']==TAG:
            center=float(r['expected'])
            a,b,j,k,f,g=numbers(r,'mu_a mu_b s_a s_b amp_a amp_b')
            y=[f*exp(-.5*((x-a)/j)**2)+g*exp(-.5*((x-b)/k)**2) for x in (center*(.965+i*.07/8000) for i in range(8001))]
            peaks=sum(u<v>w for u,v,w in zip(y,y[1:],y[2:]))
            close(peaks,maxima[r['line']])
            print(r['line'],f'FWHM {fwhm:.1f} km/s | delta BIC {bic:.2f} | maxima {peaks}')
        if r['tag']=='J183809' and r['mask']=='strict':
            print(f'Comparison only, J183809 conditional H-alpha redshift {mu/6564.61-1:.5f}')
    for r in read('desi_spectra'):
        close(float(r['weighted'])/float(r['IVAR']),r['flux'])
    g,=read('core_gaia')
    z=float(g['Z'])
    close(z,read('core_tests')[0]['z'])
    oiii=5008.24*(1+z)
    s=min(read('core_sir'),key=lambda r:abs(float(r['WAVELENGTH'])-oiii))
    check(int(s['MASK'])!=0,'[O III] mask')
    used=[r for r in read('core_epochs') if int(r['n'])>=5 and float(r['err'])>0 and float(r['flux'])/float(r['err'])>=5 and r['mag']]
    print(f'DESI z {z:.8f}, Gaia PM {proper_motion(g):.3f} sigma, {len(used)} usable blended G epochs, [O III] nearest mask {s["MASK"]}')
    w,=read('core_wise')
    a,b,sa,sb=numbers(w,'w1mpro w2mpro w1sigmpro w2sigmpro')
    print(f'AllWISE W1-W2 {a-b:.3f} +/- {hypot(sa,sb):.3f} mag')
    for r in read('astrometry'):
        proper_motion(r)
    for r in read('motion'):
        x,y,u,v,dx,dy,dt=numbers(r,'gaia_E gaia_N vis_E vis_N dpm_E dpm_N years')
        close(hypot(x-u,y-v),r['static_mas'])
        close(hypot(x+dx*dt-u,y+dy*dt-v),r['linear_mas'])


def prior_and_radio():
    g,=read('core_gaia')
    mq,=read('core_milliquas')
    check(mq['name']=='DESI '+g['TARGETID'] and mq['broad_type']=='Q','Milliquas identification')
    check(read('core_gravlens')[0]['n_components']=='1','Gaia GravLens')
    for r in read('core_prior'):
        x=dict(ra=g['TARGET_RA'],dec=g['TARGET_DEC'],raB=r['ra'],decB=r['dec'])
        a,d,b,e=map(radians,numbers(x,'ra dec raB decB'))
        sep=3600*degrees(atan2(hypot(cos(e)*sin(b-a),cos(d)*sin(e)-sin(d)*cos(e)*cos(b-a)),sin(d)*sin(e)+cos(d)*cos(e)*cos(b-a)))
        close(sep,r['arcsec'],.0001)
        check(sep>6 and int(r['matches6'])==0,'retained prior match')
    for r in read('core_crossmatch'):
        if r['status']=='returned':
            close(r['n'],0)
    r,=[r for r in read('radio_pixels') if r['layer']=='vlass']
    p,b,s=numbers(r,'peak3 median mad_sigma')
    close((p-b)/s,r['peak3_snr'])
    print(f'Milliquas {mq["name"]} | one Q entry | VLASS 3 arcsec maximum {(p-b)/s:.2f} local sigma')


if __name__=='__main__':
    for name,digest in HASHES.items():
        check(hashlib.sha256((DATA/name).read_bytes()).hexdigest()==digest,'SHA-256 mismatch in '+name)
    print('Verified',len(HASHES),'frozen files')
    selection()
    physics(*imaging())
    spectra()
    prior_and_radio()
    print('PASS | two compact components, physical classification unresolved')


