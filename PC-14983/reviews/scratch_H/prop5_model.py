# Planar model: six linear saddles joined by the nine arrows of the graph G; on every arrow a section with a coordinate s (positive = LEFT of the motion).
# out[a] = position of the outgoing separatrix of the initial saddle, inn[a] = position of the incoming separatrix of the final saddle.
# passage at a saddle: distance x from the incoming separatrix on side sigma -> distance x^lambda from the outgoing separatrix on the same side sigma.
from mpmath import mp, mpf, log, exp
import sys
mp.dps=400
# turn[v][in-arrow] = (left turn, right turn); None = leaves U_0 along a free separatrix.   Planar data taken from the cyclic orders in section 4
A=['S2I2','I2I','IS1','S1M','MI','IS2','S1I2','I2M2','M2S2']      # I2 = I', M2 = M'
fin={'S2I2':'I2','I2I':'I','IS1':'S1','S1M':'M','MI':'I','IS2':'S2','S1I2':'I2','I2M2':'M2','M2S2':'S2'}
ini={'S2I2':'S2','I2I':'I2','IS1':'I','S1M':'S1','MI':'M','IS2':'I','S1I2':'S1','I2M2':'I2','M2S2':'M2'}
turn={'I2I':('IS2','IS1'),'MI':('IS1','IS2'),'S2I2':('I2I','I2M2'),'S1I2':('I2M2','I2I'),'IS1':('S1M','S1I2'),'S1M':('MI',None),
      'IS2':('S2I2',None),'I2M2':(None,'M2S2'),'M2S2':(None,'S2I2')}
face={ # face on the left / right side of every arrow
 'S2I2':('f23','f2'),'I2I':('f23','f12'),'IS1':('f1','f12'),'S1M':('f1','outer'),'MI':('f1','outer'),'IS2':('f23','outer'),'S1I2':('outer','f12'),'I2M2':('outer','f2'),'M2S2':('outer','f2')}
# consistency of the planar data: the face on the side of the turn must be the same before and after the turn
for a,(L,R) in turn.items():
    if L: assert face[a][0]==face[L][0],(a,L)
    if R: assert face[a][1]==face[R][1],(a,R)
line={'S1M':1,'S1I2':1,'S2I2':1,'MI':2,'I2I':2,'I2M2':2,'IS1':3,'IS2':3,'M2S2':3}
def model(l,eta,theta=None):
    l=[None]+[mpf(z) for z in l]
    theta=theta or {}
    lam={}
    for a in A:
        for b in turn[a]:
            if b: 
                v=fin[a]; val=l[line[a]]/l[line[b]]; 
                if v in lam: assert abs(lam[v]-val)<mpf(10)**-50,(v,)
                lam[v]=val
    lam={v:lam[v]*(1+mpf(theta.get(v,0))) for v in lam}
    x1=exp(-eta/l[1]); x2=exp(-eta/l[2]); y1=exp(-eta/(2*l[2])); z1=exp(-eta/(2*l[1]))
    D=lambda v,x: x**lam[v]
    inn={a:mpf(0) for a in A}; out={}
    # the nine prescriptions, in the order of the text (left = +)
    out['S2I2']= x1                         # side of f23 = left
    assert face['S2I2'][0]=='f23'
    # I'->I : point at distance D_I'(x1) from sep of I' on the side of f23 (left) is at distance x2 from the sep. of I on the side of f12 (right)
    out['I2I']= -x2 - D('I2',x1)
    # I->S1 : point at distance D_I(x2) from the sep. of I on the side of f12 (right) lies on the sep. of S1
    out['IS1']= D('I',x2)
    out['S1M']= mpf(0)
    out['MI'] = -y1                         # outer side = right
    out['IS2']= D('I',y1)                   # outer side = right
    out['S1I2']= z1                         # outer side = left
    out['I2M2']= -D('I2',z1)                # outer side = left
    out['M2S2']= mpf(0)
    return l,lam,inn,out,(x1,x2,y1,z1)
def step(a,s,lam,inn,out):
    d=s-inn[a]
    if abs(d)<mpf(10)**-380: return None,None,'hits separatrix of '+fin[a]
    b=turn[a][0] if d>0 else turn[a][1]
    if b is None: return None,None,'leaves U_0'
    return b,out[b]+(1 if d>0 else -1)*abs(d)**lam[fin[a]],None
def follow(a,s,lam,inn,out,n):
    tr=[(a,s)]
    for k in range(n):
        b,s2,msg=step(a,s,lam,inn,out)
        if msg: tr.append((msg,)); break
        a,s=b,s2; tr.append((a,s))
    return tr
def back(a,s,lam,inn,out,n):
    tr=[(a,s)]
    pre={v:[(x,0,turn[x][0]) for x in turn if turn[x][0] and fin[x]==v]+[(x,1,turn[x][1]) for x in turn if turn[x][1] and fin[x]==v] for v in set(fin.values())}
    for k in range(n):
        v=ini[a]; d=s-out[a]
        if abs(d)<mpf(10)**-380: tr.append(('hits separatrix of '+v,)); break
        side=0 if d>0 else 1
        c=[x for (x,sd,b) in pre[v] if b==a and sd==side]
        if not c: tr.append(('leaves U_0 backwards',)); break
        a2=c[0]; s=inn[a2]+(1 if d>0 else -1)*abs(d)**(1/lam[v]); a=a2; tr.append((a,s))
    return tr
if __name__=='__main__':
    for l,eta in (((3,1,4),60),((4,1,3),60),((1.5,1,1.7),160)):
        l_,lam,inn,out,(x1,x2,y1,z1)=model(l,eta)
        print('=== l',l,'eta',eta)
        E=follow('S2I2',out['S2I2'],lam,inn,out,12); print('E  :',[t[0] for t in E])
        E2=follow('MI',out['MI'],lam,inn,out,12);  print('E2 :',[t[0] for t in E2])
        E3=follow('S1I2',out['S1I2'],lam,inn,out,12); print('E3 :',[t[0] for t in E3])
        E1=follow('S1M',out['S1M'],lam,inn,out,12); print('E1 :',[t[0] for t in E1]); print('E4 :',[t[0] for t in follow('M2S2',out['M2S2'],lam,inn,out,12)])
        posE={t[0]:t[1] for t in E if len(t)>1}; posE2={t[0]:t[1] for t in E2 if len(t)>1}; posE3={t[0]:t[1] for t in E3 if len(t)>1}
        def lev(a,s):
            ref=posE.get(a,posE2.get(a)); 
            if a=='S1M': ref=out['S1M']
            d=s-ref
            return ('L' if d>0 else 'R'), float(l_[line[a]]*log(1/abs(d))/eta)
        w=follow('IS1',out['IS1'],lam,inn,out,14); print('w  (side of gamma, level/eta):',[(t[0],)+tuple([lev(*t)[0],round(lev(*t)[1],3)]) for t in w if len(t)>1], [t for t in w if len(t)==1])
        w2=follow('IS2',out['IS2'],lam,inn,out,7); print('w2 (side of gamma, level/eta):',[(t[0],)+tuple([lev(*t)[0],round(lev(*t)[1],3)]) for t in w2 if len(t)>1], [t for t in w2 if len(t)==1])
        # sections of Figure 3, positions from left to right or top to bottom
        W={};cnt={}
        def names(tr,base):
            r={}
            k=1; prev=None
            return r
        sec={}
        for nm,tr in (('w',w[:8]),('w2',w2[:4])):
            for idx,t in enumerate(tr):
                if len(t)>1: sec.setdefault(t[0],[]).append((t[1],f'{nm}[{idx}]'))
        for a in ('S2I2','I2I','IS1','MI','IS2'):
            L=[(posE[a],'E')] if a in posE else []
            if a in posE2: L.append((posE2[a],'E2'))
            L+=sec.get(a,[])+[(inn[a],'in-sep '+fin[a]),(out[a],'out-sep '+ini[a])]
            L.sort(key=lambda t:-t[0]); print('  section',a,'left->right of motion:',' | '.join(t[1] for t in L))
        L=[(posE3['S1I2'],'E3'),(inn['S1I2'],"in-sep I'")]; L.sort(key=lambda t:-t[0]); print("  section S1->I' left->right:",[t[1] for t in L])
        L=[(posE3['I2M2'],'E3'),(out['I2M2'],"out-sep I'")]; L.sort(key=lambda t:-t[0]); print("  section I'->M' left->right:",[t[1] for t in L])
        # reversed time: w' = incoming separatrix of I' along S2->I'?, and the other one
        for nm,a in (("w'",'S2I2'),("w'2",'S1I2')):
            b=back(a,inn[a],lam,inn,out,12); print(nm,'backwards:',[t[0] for t in b])
