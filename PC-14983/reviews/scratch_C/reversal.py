# time reversal of Prop. 5 (4): bijection I<->I', S1<->S2, M<->M' with reversed arrows
from walks_core import ccw,edges
LIN={('S1','M'):1,('S1',"I'"):1,('S2',"I'"):1,('M','I'):2,("I'",'I'):2,("I'","M'"):2,('I','S1'):3,('I','S2'):3,("M'",'S2'):3}
TRI={'f1':[('I','S1'),('S1','M'),('M','I')],'f12':[("I'",'I'),('I','S1'),('S1',"I'")],'f23':[('I','S2'),('S2',"I'"),("I'",'I')],'f2':[("I'","M'"),("M'",'S2'),('S2',"I'")]}
b={'I':"I'","I'":'I','S1':'S2','S2':'S1','M':"M'","M'":'M'}
r=lambda e:(b[e[1]],b[e[0]])
print('G -> G with reversed arrows:',{r(e) for e in edges}==set(edges))
print('lines 1<->3, 2 fixed:',all(LIN[r(e)]=={1:3,2:2,3:1}[LIN[e]] for e in edges))
for f in TRI: print(f,'->',[g for g in TRI if set(map(r,TRI[f]))==set(TRI[g])])
flip={'in':'out','out':'in'}
rots=lambda s:[s[k:]+s[:k] for k in range(4)]
for v in ccw:
    im=[(flip[k],b[o] if o else None) for k,o in ccw[v]]
    print(v,'->',b[v],'cyclic order preserved' if ccw[b[v]] in rots(im) else 'REVERSED' if ccw[b[v]] in rots(im[::-1]) else 'WRONG')
w=['I','S1','M','I','S2',"I'",'I']; print('walk (4.2) ->',[b[x] for x in w[::-1]])
