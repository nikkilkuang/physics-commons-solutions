"""Read the plotted points of the figures of arXiv:2401.14830 from the vector graphics (EPS files of the arXiv source; parsed as text only).
usage: python3 -I epsdata.py <dir with the EPS files> <output json>"""
import re,sys,json,os
src,out=sys.argv[1],sys.argv[2]
num=r'(-?\d+\.?\d*)'
def body(f):
    t=open(os.path.join(src,f),errors='replace').read(); i=t.index('%%EndPageSetup'); return t[i:]
def parse(f):
    """axis ticks and symbols:  returns segments [(colour,x1,y1,x2,y2)] and texts [(x,y,string)]"""
    col=(0,0,0); seg=[]; txt=[]; cur=None; pos=None
    for l in body(f).split('\n'):
        l=l.strip(); m=re.fullmatch(num+' '+num+' '+num+' RG',l)
        if m: col=tuple(float(a) for a in m.groups()); continue
        m=re.fullmatch(num+' G',l)
        if m: col=(float(m[1]),)*3; continue
        m=re.fullmatch(num+' '+num+' m',l)
        if m: cur=(float(m[1]),float(m[2])); continue
        m=re.fullmatch(num+' '+num+' l',l)
        if m and cur: p=(float(m[1]),float(m[2])); seg.append((col,*cur,*p)); cur=p; continue
        m=re.search(num+' '+num+' Tm',l)
        if m: pos=(float(m[1]),float(m[2]))
        m=re.search(r'\((.*)\)Tj',l)
        if m: txt.append((*pos,m[1]))
    return seg,txt
def axes(seg,txt):
    """linear calibration from the tick marks and tick labels"""
    fl=lambda s: re.fullmatch(r'-?\d+\.?\d*',s) is not None
    X=[];Y=[]; xs=sorted({s[1] for s in seg if s[1]==s[3] and abs(abs(s[4]-s[2])-44)<1}); ys=sorted({s[2] for s in seg if s[2]==s[4] and abs(abs(s[3]-s[1])-44)<1})
    for x,y,s in txt:
        if not fl(s): continue
        if y<17:      # x labels: centred below the tick
            c=min(xs,key=lambda q:abs(q-(10*x+len(s)*18))); X.append((c,float(s)))
        else: c=min(ys,key=lambda q:abs(q-(10*y+27))); Y.append((c,float(s)))
    def lin(P): n=len(P); mx=sum(a for a,_ in P)/n; my=sum(b for _,b in P)/n; b=sum((p-mx)*(q-my) for p,q in P)/sum((p-mx)**2 for p,_ in P); r=max(abs(my+b*(p-mx)-q) for p,q in P); return (lambda z:my+b*(z-mx)),r
    return lin(X),lin(Y)
def symbols(seg,fx,fy):
    """crosses: two consecutive segments with a common centre;  error bars: vertical segments with two horizontal caps"""
    S=[];E=[];i=0
    while i<len(seg)-1:
        a,b=seg[i],seg[i+1]; ca=((a[1]+a[3])/2,(a[2]+a[4])/2); cb=((b[1]+b[3])/2,(b[2]+b[4])/2); la=((a[3]-a[1])**2+(a[4]-a[2])**2)**.5; lb=((b[3]-b[1])**2+(b[4]-b[2])**2)**.5
        if a[0]==b[0] and abs(ca[0]-cb[0])<.6 and abs(ca[1]-cb[1])<.6 and abs(la-lb)<1 and 10<la<120: S.append((a[0],'x' if abs(a[3]-a[1])>1 and abs(a[4]-a[2])>1 else '+',round(fx(ca[0]),5),round(fy(ca[1]),5))); i+=2; continue
        if a[1]==a[3] and i+2<len(seg):
            c=seg[i+2]
            if b[2]==b[4] and c[2]==c[4] and b[2] in (a[2],a[4]) and c[2] in (a[2],a[4]): E.append((a[0],round(fx(a[1]),5),round(fy(min(a[2],a[4])),5),round(fy(max(a[2],a[4])),5))); i+=3; continue
        i+=1
    return S,E
R={}
for f in ('Fig12','Fig14','Fig16','Fig17'):
    seg,txt=parse(f+'.eps'); (fx,rx),(fy,ry)=axes(seg,txt); S,E=symbols(seg,fx,fy); R[f]=dict(symbols=S,errors=E,calib=(rx,ry)); print(f,'calibration residuals %.1e %.1e'%(rx,ry),len(S),'symbols',len(E),'error bars',[t[2] for t in txt][-8:])
json.dump(R,open(out,'w'))
