# Internal review, separately written code: fits and zeta-regularised sums from the stored data (free fits).  usage: sums.py
# own fit and zeta-regularised sum from the JSON data (independent of pwsum.py)
import os, json, mpmath as mp
mp.mp.dps = 40
D=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'data', 'partial_waves', '')
def load(tag,s): return json.load(open(D+'%s_%s.json'%(tag,s)))['tab']
dl=mp.mpf(10)**-8
def data(tag):
    p,m=load(tag,'p'),load(tag,'m'); F={}; dF={}; cR={}; raw={}
    for J in p:
        j=int(J); a,b=mp.mpf(p[J][0]),mp.mpf(m[J][0]); raw[j]=(a,b); F[j]=(a+b)/2; dF[j]=(a-b)/(2*dl); cR[j]=(mp.mpf(p[J][2])+mp.mpf(m[J][2]))/2
    return F,dF,cR,raw
def linfit(xs,ys,pw):                 # exact interpolation
    n=len(pw); A=mp.matrix(n,n); b=mp.matrix(n,1)
    for i in range(n):
        for k in range(n): A[i,k]=xs[i]**pw[k]
        b[i]=ys[i]
    s=mp.lu_solve(A,b); return [s[k] for k in range(n)]
def zsum(F,dF,J0,n,low):
    """sum_{J<J0} low + sum_{J0..16} F + tail ; F_J(dl)=nu^(-6dl) sum (c_k+dl e_k) nu^(3-2k)  [no factor 1/2: e_k differs from the author's d_k by 6 ln2 c_k]; pole term e_2/6 (c_2=0)"""
    Js=[J for J in range(17-n,17)]; nu=[mp.mpf(J)+0.5 for J in Js]; pw=[3-2*k for k in range(n)]
    c=linfit(nu,[F[J] for J in Js],pw)
    # derivative data: dF = sum e_k nu^(3-2k) - 6 ln nu * F
    e=linfit(nu,[dF[J]+6*mp.log(v)*F[J] for J,v in zip(Js,nu)],pw)
    s=sum(low.values())+sum(F[J] for J in range(max(low)+1,17))
    s+=sum(ck*mp.zeta(2*k-3,mp.mpf(33)/2+1) for k,ck in enumerate(c) if k!=2)+e[2]/6
    return s,c,e
for tide,fac,ex in (('E',mp.mpf(2)/3,(mp.mpf(1)/9,mp.mpf(2)/15,mp.mpf(50)/3)),('B',-mp.mpf(2)/3,(0,0,-mp.mpf(8)/15))):
    S,V,G=[data(k+'_'+tide) for k in ('s0','v1','g2')]
    print('tide',tide)
    for nm,X in (('s0',S),('v1',V),('g2',G)):
        print('  pole of F_J (dl*F) :',nm,[mp.nstr((X[3][J][0]-X[3][J][1])*dl/2,6) for J in range(0,8)])
        print('  cR/(2J+1)          :',nm,[mp.nstr(X[2][J]/(2*J+1),10) for J in range(0,8)],mp.nstr(X[2][16]/33,12))
    low=json.load(open(D+'low_%s.json'%tide))['res']
    for sd in low:
        L=low[sd]; dv=sum(mp.mpf(v[1]) for v in L['lndetv'].values())
        lt={J:mp.mpf(L['S']['2,%d'%J][0])-G[2][J] for J in range(6)}; lg={J:mp.mpf(L['S']['1,%d'%J][0])-V[2][J] for J in range(6)}
        for n in (7,8,9,10,11):
            s=zsum(S[0],S[1],6,n,{J:S[0][J] for J in range(6)})[0]; v=zsum(V[0],V[1],6,n,{J:V[0][J] for J in range(6)})[0]
            g,cg,eg=zsum(G[0],G[1],6,n,lt); gh,cv,ev=zsum(V[0],V[1],6,n,lg)
            print('  seed',sd,'n=%d'%n,'scalar',mp.nstr(s*fac,11),'photon',mp.nstr((v-2*s)*fac,11),'graviton',mp.nstr((g-2*gh+dv)*fac,11),' without lndetv',mp.nstr((g-2*gh)*fac,11), 'c2(tensor)',mp.nstr(cg[2],3))
        # replacing only J<=3 or J<=4 by the exact values : is J=4,5 of the regulated run affected?
        print('  J=4,5,6 tensor exact - regulated:',[mp.nstr(mp.mpf(L['S']['2,%d'%J][0])-G[2][J]-G[0][J],5) for J in (4,5,6)],' vector J=3,4,5,6:',[mp.nstr(mp.mpf(L['S']['1,%d'%J][0])-V[2][J]-V[0][J],5) for J in (3,4,5,6)])
