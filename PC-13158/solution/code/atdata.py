"""Transfer-matrix data: loading, level assignment, interpolation in temperature."""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import json,glob,math,numpy as np
DATA=os.environ.get('ATDATA',os.path.dirname(os.path.abspath(__file__))+'/../data')
def _load(pats,size,keys,lnk):
    """D[(xi,size)] = {T: record}.  Two kinds of runs: temperature scans (>=3 temperatures) and runs at one temperature T1 (close to T_c) with exact derivatives d/dT.
    Where a T1 run exists it fixes value and slope at T1, and only the curvature (and higher derivatives) is taken from the scan of the same size; if there is none, it is extrapolated from the two largest scanned sizes."""
    D={};HF={}
    for pat in pats:
        for f in sorted(glob.glob(os.path.join(DATA,pat))):
            for l in open(f):
                d=json.loads(l); key=(d['xi'],d[size])
                if d.get('hf'): HF[key]=d            # later patterns (data/tc) take precedence
                else: D.setdefault(key,{})[d['T']]=d
    scans=dict(D); full={}
    for (x,n),v in scans.items():
        if len(v)>=5 or (len(v)>=3 and x not in full): full[x]=max(full.get(x,0),n)
    for key,d in HF.items():
        if key not in scans and key[0] not in full: continue
        own=key in scans; n=key[1]; T1=d['T']
        if own: ref=scans[key]
        else:
            # no scan of this size: curvature and higher derivatives are extrapolated in the size from the two largest full scans (power law; linear if the sign changes)
            n1=full[key[0]]; n2=max([m for (x,m),v in scans.items() if x==key[0] and m<n1 and len(v)==len(scans[(x,n1)])],default=n1); ref=scans[(key[0],n1)]; ref2=scans[(key[0],n2)]
        ts=np.array(sorted(ref)); sc=np.ptp(ts)/2; new={t:dict(d,T=float(t)) for t in ts}
        def poly(r_,m,k,i):      # Taylor coefficients in (t-T1)/sc of the scan of size m
            tt=np.array(sorted(r_)); y=np.array([(r_[t][k] if i is None else r_[t][k][i])/(m if k==lnk else 1) for t in tt]); y0=y.mean(); c=np.polyfit((tt-T1)/sc,y-y0,len(tt)-1)[::-1]; return c
        def put(k,i,v,dv):
            c=poly(ref,n if own else n1,k,i).copy(); m=n if k==lnk else 1
            if not own and n2<n1:
                b=poly(ref2,n2,k,i)
                for q in range(2,min(len(b),len(c))):
                    if b[q]*c[q]>0 and abs(math.log(c[q]/b[q])/math.log(n1/n2))<6: c[q]*=(n/n1)**(math.log(c[q]/b[q])/math.log(n1/n2))
                    else: c[q]+=(c[q]-b[q])*(n-n1)/(n1-n2)
            c[0]=v/m; c[1]=dv/m*sc; return [float(np.polyval(c[::-1],(t-T1)/sc))*m for t in ts]
        for t,z in zip(ts,put(lnk,None,d[lnk],d['d'+lnk])): new[t][lnk]=z
        for k in keys:
            rs=[ref] if own else [ref,ref2]; nk=min([len(d[k])]+[len(r_[t][k]) for r_ in rs for t in r_]); col=[put(k,i,d[k][i],d['d'+k][i]) for i in range(nk)]
            for q,t in enumerate(ts): new[t][k]=[c[q] for c in col]
        D[key]=new
    return D
XIALL=(.001,.005,.02,.05,.1,.15,.2,.3,.4,.6,.8,1.0,1.4,1.8,2.2,2.6,3.0,3.2,3.4,3.5)      # all fugacities of the final analysis
def load_diag(): return _load(('prod/d*.jsonl','tc/d*.jsonl'),'N',('A1','pl','B1','sg'),'lnq0')
def load_row(): return _load(('row/r*.jsonl','tc/r*.jsonl'),'L',('p0','n0','pp','np'),'lnL0')
# level assignment: s columnar order parameter (x_sigma), p polarization, t energy, pl plaquette; sp: half splitting of the two columnar components (row geometry)
DIA=dict(s=lambda d:d['sg'][0],p=lambda d:d['B1'][0],t=lambda d:d['A1'][0],pl=lambda d:d['pl'][0])
ROW=dict(s=lambda d:(d['n0'][0]+d['pp'][0])/2,p=lambda d:d['p0'][0],t=lambda d:d['p0'][1],pl=lambda d:d['np'][0],sp=lambda d:(d['n0'][0]-d['pp'][0])/2)
def sizes(D,xi): return sorted(n for (x,n) in D if x==xi)
def val(dd,fun,T):
    """value and T derivative at T from the interpolating polynomial through all temperatures"""
    r=sorted((t,fun(d)) for t,d in dd.items()); t=np.array([a for a,_ in r]); y=np.array([b for _,b in r]); s=max(np.ptp(t)/2,1e-9); p=np.polyfit((t-T)/s,y,len(t)-1); return p[-1],(p[-2]/s if len(p)>1 else 0.)
def free(geo): return (lambda d:d['lnq0']/d['N']) if geo=='diag' else (lambda d:d['lnL0']/d['L'])
def fval(D,xi,dd,geo,T0):
    """free energy per site at T0.  Runs anchored at T1: own polynomial.  Pure scans: only the difference to a reference curve (largest scan with >=5 temperatures) is interpolated, because the interpolation error of the bulk part is multiplied by 12N^2/pi"""
    F=free(geo)
    if next(iter(dd.values())).get('hf'): return val(dd,F,T0)
    ref=[N for N in sizes(D,xi) if len(D[(xi,N)])>=5 and not next(iter(D[(xi,N)].values())).get('hf')]
    if not ref or dd is D.get((xi,max(ref))): return val(dd,F,T0)
    rd=D[(xi,max(ref))]; ts=np.array(sorted(rd)); yr=np.array([free('diag')(rd[t]) for t in ts]); sc=np.ptp(ts)/2; tm=ts.mean(); pr=np.polyfit((ts-tm)/sc,yr-yr[0],len(ts)-1); fr=lambda t:np.polyval(pr,(t-tm)/sc)+yr[0]
    keys=sorted(t for t in dd if ts[0]-1e-9<=t<=ts[-1]+1e-9)
    if len(keys)<2: keys=sorted(dd)
    t=np.array(keys); y=np.array([F(dd[k])-fr(k) for k in keys]); s_=max(np.ptp(t)/2,1e-9); p=np.polyfit((t-T0)/s_,y,len(t)-1); d1=np.polyval(np.polyder(pr),(T0-tm)/sc)/sc
    return p[-1]+fr(T0),(p[-2]/s_ if len(p)>1 else 0)+d1
