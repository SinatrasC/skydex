"""Offline, Python 3. Run from any directory with python -I reproduce.py."""
import csv
import hashlib
import math
import statistics
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
EXPECTED = {
  "comparison.csv": "ce95b82757777f2b8c6ff7650399087d9ec97340f20db68cfeabf46e214c5453",
  "controls.csv": "ae747a016e12ba1b8a3ec30081316e8fdeb8890bd7b43878d6082295a3657a0b",
  "corrected_fast_localization.csv": "db6eb3b8e7e9328ff31b537a5bf584ed97ea420beb964c083877fb24c249888f",
  "corrected_fast_pixels.csv": "0b83b1b7a3497171c3054274ef1b3f76f2c32470a36853a8e6613680685497e1",
  "corrected_localization.csv": "9e34fb25211cd9ccc807d4222a45ea9ec8c5f33e5d9af87324026127c74d6564",
  "corrected_pixels.csv": "2ce8b6766b0e95c9ec3c145433709713b9e197d6f859028dfc53da5f0857b995",
  "fast_localization.csv": "1bd32076e619355086fcfa66d3437ec7f73fc9d8432839281a6e7c94d6498bee",
  "fast_neighbours.csv": "3b14958757d6ef7c5076d73b3878e63ef6d76a21e32d11670fad4726defce903",
  "fast_pixels.csv": "04f4f54d9655f0cb1e7425b088603b96ead642c027f69f85f8aa2e76749d38ca",
  "localization.csv": "854509cbaf5d7eec137a74d6d0074126fa8f3f7474e4f4e93235657eaea0b80a",
  "modes.csv": "ac2365e95b4830f0134eedd7daa58772ccdca13b58770846d8c2e58c1f95c951",
  "neighbours.csv": "d3937d600e6136eb6242c4e2c83279ab669cd00ea969009af96bfeeebae675b8",
  "pixels.csv": "36308309d253c44958a1ab5bb2e22bdc5935f5786f9d52511340906f662ef79b",
  "products.csv": "e5c0e14659ee0b38595d1aae2922592c127e5770ab21ed1814a4b16b27eebe7e",
  "residuals.csv": "b27672aca4f3758065040571048294f32c837b2b5e7812b625a9c43c4088c1c0",
  "rotation.csv": "2c88fe427c23ba54f8f48d23035792b4c420ea0ba4fb5a5a7df65232ee76652e",
  "s107_120.csv": "b8c2ddd5cc088ab5dfbe92fb67bbe9368c93e7d6922f5c34740f23c3fbb92496",
  "s36_120.csv": "ef4bd17475d5d4e9f367ac847adedb8c80128d58bf3528c5a17ab6c142e8166d",
  "s36_20_01.csv": "98b8ebd86cab6f8d30d1af19a95cc63fabec5c8663ee1c4da9f6808277071022",
  "s36_20_02.csv": "3021ee47ea0adfdbff2a46074c7e1cd5021d64ebdd26960d9f607df5e45cbeac",
  "s36_20_03.csv": "9d316cb5c2f943c4de25860b32676b7e1586a5a1a00f060f764f0eb005f544a0",
  "s36_20_04.csv": "b4a479138c39582858d40f5bf772fe82f99ff2a9290c443e7925ae7603fe3054",
  "s36_20_05.csv": "8e5e0538ad8d956735e4ebd03cc64c9bd4ec9eb9721f92bf3b6d3695157d39b3",
  "s99_120.csv": "be95deb225526912fd724fd343cddc880cf673aadccc30b147bf7e4c2a66e9a2",
  "spectra.csv": "74220382ca4a119b9e6f31480ac4fdf8ccaafd5a28c4cb760d092c471d9fff0c",
  "spin_profiles.csv": "0e0407d077ed0c3d1eb9173bdf3bd4f7dd3e3656b3c3ff13fd2a026ee5431968",
  "stability.csv": "570b320e5ea100469f34e480d59d7eb5f6ea60ab6427c1a89a727c74d12461cc",
  "supplement.csv": "2d70d756de95f891bf1495bd5300c78c341ec30d06092dda64264c7c943411bf",
  "survey.csv": "e85001945b1d86aa0bb4e69c91cd932d9ee16d420431e59efb2bd8a4980d24b9"
}

def check(condition, message):
    if not condition:
        raise ValueError(message)

def rows(name):
    with (DATA/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))

def close(a,b,tol):
    check(abs(a-b)<tol, f"{a} differs from {b} by at least {tol}")

def logfap(power,n,trials):
    return min(0., math.log10(trials)+(n-3)*math.log1p(-power)/(2*math.log(10)))

def gls(t,y,frequency):
    """Two sinusoid coefficients after projecting out the intercept."""
    xx=xy=yy=sx=sy=xv=yv=vv=0.
    k=math.tau*frequency*1e-6
    for time,value in zip(t,y):
        x,w=math.cos(k*time),math.sin(k*time)
        xx+=x*x
        xy+=x*w
        yy+=w*w
        sx+=x
        sy+=w
        xv+=x*value
        yv+=w*value
        vv+=value*value
    xx-=sx*sx/len(y)
    yy-=sy*sy/len(y)
    xy-=sx*sy/len(y)
    det=xx*yy-xy*xy
    a=(yy*xv-xy*yv)/det
    b=(xx*yv-xy*xv)/det
    return (a*xv+b*yv)/vv, math.hypot(a,b), math.atan2(-b,a)

def refine(t,y,seed):
    for step in (.09,.025,.004,.0005):
        l,c,r=[gls(t,y,seed+step*j)[0] for j in (-1,0,1)]
        check(2*c>r+l,'local peak concavity')
        seed+=step*(r-l)/(2*(2*c-r-l))
    return seed,gls(t,y,seed)

def centroid(items,key):
    total=sum(v[key] for v in items)
    return [sum(v[key]*v[k] for v in items)/total for k in ('x','y')]

def pixels(prefix):
    maps=rows(prefix+'pixels.csv')
    for ref in rows(prefix+'localization.csv'):
        data=[{k:float(x) for k,x in a.items()} for a in maps if a['sector']==ref['sector']]
        phase=float(ref['phase'])
        for a in data:
            close(math.hypot(a['re'],a['im']),a['amp'],1e-8)
            close(math.atan2(a['im'],a['re']),a['phase'],1e-7)
            a['wave']=a['re']*math.cos(phase)+a['im']*math.sin(phase)
        bg=statistics.median(v['wave'] for v in data if v['outer'])
        for v in data:
            v['wave']-=bg
            close(v['wave'],v['inphase'],1e-7)
        core=[v for v in data if v['core']]
        u=[v['median'] for v in core]
        w=[v['wave'] for v in core]
        avgu,avgw=statistics.fmean(u),statistics.fmean(w)
        cross=sum((x-avgu)*(y-avgw) for x,y in zip(u,w))
        corr=cross/math.sqrt(sum((x-avgu)**2 for x in u)*sum((y-avgw)**2 for y in w))
        close(corr,float(ref['corr']),1e-7)
        aperture=[v for v in data if v['aperture']]
        cx,cy=centroid(core,'wave')
        dr=math.hypot(cx-float(ref['tx']),cy-float(ref['ty']))
        close(cx,float(ref['x']),1e-7)
        close(cy,float(ref['y']),1e-7)
        close(dr,float(ref['offset']),1e-7)
        dif=[a-b for a,b in zip(centroid(aperture,'high'),centroid(aperture,'low'))]
        close(dif[0],float(ref['dx']),1e-9)
        close(dif[1],float(ref['dy']),1e-9)
        print(f"  {prefix or 'raw_'}S{ref['sector']} offset {dr:.4f} px, phase shifts {dif[0]:+.7f} {dif[1]:+.7f}")

def main():
    check(set(EXPECTED)=={p.name for p in DATA.iterdir()},'file set changed')
    for name,digest in EXPECTED.items():
        check(hashlib.sha256((DATA/name).read_bytes()).hexdigest()==digest,'modified '+name)
    survey=rows('survey.csv')
    for r in survey:
        l,c,h=(float(r[k]) for k in ['pminus','pzero','pplus'])
        curve=2*c-l-h
        check(curve>0,'survey peak is not concave')
        delta=(h-l)/(2*curve)
        check(abs(delta)<.51,'unbracketed survey maximum')
        f=float(r['center'])+.002*delta
        power=c+curve*delta**2/2
        close(f,float(r['freq']),.00004)
        lp=logfap(power,int(r['n']),int(r['bins']))
        close(lp,float(r['power_logFAP']),.002)
        check((lp < -5 and float(r['amp'])/float(r['noise'])>5.5)==(r['hit']=='True'),'threshold')
    print(f"{len(EXPECTED)} SHA-256 checks. {len(set(r['TICID'] for r in survey))} targets, {len(survey)} curves, {len(set(r['sector'] for r in survey))} sectors.")
    def count(test):
        return len({r['TICID'] for r in survey if test(r)})
    print('  Magnitude and class selection',count(lambda r:r['eligible']=='True'),
          'after preliminary exclusions',count(lambda r:r['eligible']=='True' and r['known']=='False'),
          'with a primary trigger',count(lambda r:r['eligible']=='True' and r['known']=='False' and r['hit']=='True'))
    triplet=[]
    for r in rows('modes.csv'):
        series=[v for name in r['series'].split('|') for v in rows(name)]
        t=[float(v['seconds']) for v in series]
        y=[float(v['ppm']) for v in series]
        avg=statistics.fmean(y)
        y=[v-avg for v in y]
        # Only the approximate peak neighbourhood is supplied to the time-domain fit.
        f,(power,amp,phase)=refine(t,y,round(float(r['frequency']),1))
        close(f,float(r['frequency']),2e-5)
        close(1e6/f,float(r['period']),2e-5)
        close(amp,float(r['amplitude']),.001)
        close(phase,float(r['phase']),.0003)
        lp=logfap(power,len(y),int(r['grid_bins']))
        close(lp,math.log10(float(r['grid_fap'])),.001)
        print(f"  TIC {r['tic']} S{r['sector']} {r['cad']}s {f:.5f} uHz {1e6/f:.4f}s {amp:.2f} ppm FAP {10**lp:.3g}")
        if r['tic']=='33601621':triplet.append(f)
    a,b,c=sorted(triplet)
    splitting=(c-a)/2
    check(abs(c-2*b+a)<.05,'control triplet')
    print(f"  HD 42659 control splitting {splitting:.5f} uHz, period {1e6/splitting/86400:.5f} d")
    spins={(r['sec'],r['cad']):r for r in rows('rotation.csv')}
    for r in rows('spin_profiles.csv'):
        l,c,h=[float(r[k]) for k in ('lower','middle','upper')]
        check(l>c<h,'rotation minimum missing')
        f=float(r['center'])+.0002*(l-h)/(2*(l+h-2*c))
        close(f,float(r['best']),2e-7)
        days=1e6/f/86400
        close(days,float(r['days']),5e-7)
        if r['sec']=='0':
            print(f'  Joint photometric modulation {f:.6f} uHz, {days:.6f} d')
        else:
            m=spins[r['sec'],r['cad']]
            close(f,float(m['fspin']),2e-7)
            close(days,float(m['days']),5e-7)
            check(max(float(m[k]) for k in ('fm2','fm1','fp1','fp2'))/float(m['err'])<2.6,'strong sideband')
    stable={(r['sec'],r['cad']):r for r in rows('stability.csv') if r['part']=='whole'}
    for r in rows('residuals.csv'):
        s=stable[r['sec'],r['cad']]
        lp=logfap(float(r['power']),int(r['n']),int(r['bins']))
        close(10**lp,float(s['residual_fap']),1e-7)
        close(float(r['amp']),float(s['second_amp']),1e-6)
        check(10**lp>.15,'second significant peak?')
    pixels('')
    pixels('corrected_')
    pixels('fast_')
    pixels('corrected_fast_')
    print('PASS. Full searches and pixel regressions require the original FITS products.')
if __name__=='__main__':
    main()
