"""Exact comparison of ZY, E1, E2 (section 5.1 of solution.md, coefficients in data/inequalities.json) with the forms printed in the cited papers (typed here from the papers).
usage: python3 published_forms.py"""
import json,os
from collections import Counter
if not __debug__: raise SystemExit('run Python without -O: the checks use assert')
I={x['name']:x for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/inequalities.json')))}
def m(s): return sum(1<<'ABCDE'.index(x) for x in set(s))
class V(Counter):
    def __add__(a,b): r=V(a); [r.__setitem__(k,r[k]+v) for k,v in b.items()]; return r
    def __rmul__(a,c): return V({k:c*v for k,v in a.items()})
    def __sub__(a,b): return a+(-1)*b
    def d(a): return {k:v for k,v in a.items() if v and k}
def mi(x,y,z=''): r=V(); [r.__setitem__(k,r[k]+c) for k,c in ((m(x+z),1),(m(y+z),1),(m(x+y+z),-1),(m(z),-1))]; return r
def box(a,b,c,d): return mi(a,b,c)+mi(a,b,d)+mi(c,d)-mi(a,b)            # [a,b,c,d] = -(a,b)+(a,b|c)+(a,b|d)+(c,d)
A,B,C,D='ABCD'
mine={n:{sum(1<<(i-1) for i in S):v for S,v in I[n]['coefficients']} for n in ('ZY','E1','E2')}
def same(name,x,text): assert x.d()==mine[name],(name,text); print('%s = %s'%(name,text))
# arXiv:2512.23316, Theorem 22 (credited to Matus): (b,z|a)+k([a,b,c,d]+(a,z|b)+(a,b|z))+k(k-1)/2((a,c|b)+(a,b|c)); its last display ("strikingly similar"); and the one-copy form
def T22(k,a,b,c,d,z): return mi(b,z,a)+k*(box(a,b,c,d)+mi(a,z,b)+mi(a,b,z))+(k*(k-1)//2)*(mi(a,c,b)+mi(a,b,c))
def Tour(k,a,b,c,d,z): return mi(a,b,z)+k*(box(a,b,c,d)+mi(a,z,b)+mi(b,z,a))+(k*(k-1)//2)*(mi(a,c,b)+mi(b,c,a))
same('ZY',box(A,B,C,D)+mi(A,B,C)+mi(A,C,B)+mi(B,C,A),'arXiv:2512.23316, last section, one-copy inequality with z=c')
same('E1',T22(2,A,B,C,D,C),'arXiv:2512.23316, Theorem 22 (credited to Matus), k=2, z=c')
same('E2',Tour(2,A,B,C,D,C),'arXiv:2512.23316, family displayed after Theorem 22, k=2, z=c (= arXiv:2509.12439, family [a,b,c,d] of the claim on 5-variable inequalities for each k, k=2, z=c)')
# arXiv:1207.5742, proof of Theorem 2 (credited to Matus), square_{AB,CD}=I(C;D|A)+I(C;D|B)+I(A;B)-I(C;D); here multiplied by 2k
def sq(a,b,c,d): return mi(c,d,a)+mi(c,d,b)+mi(a,b)-mi(c,d)
def KRi(k,a,b,c,d,e): return 2*k*(sq(a,b,c,d)+mi(a,c,e)+mi(a,e,c))+2*mi(c,e,a)+k*(k-1)*(mi(a,d,c)+mi(a,c,d))
def KRiii(k,a,b,c,d,e): return 2*k*(sq(a,b,c,d)+mi(c,d,e)+mi(c,e,d))+2*mi(d,e,c)+k*(k-1)*(mi(b,c,d)+mi(c,d,b))
def half(x): assert all(v%2==0 for v in x.values()); return V({k:v//2 for k,v in x.items()})
same('E2',half(KRi(2,C,D,A,B,B)),'arXiv:1207.5742, Theorem 2 (credited to Matus), series (i), k=2, E=D, with their (A,B,C,D) = (C,D,A,B), times 2')
same('E1',half(KRiii(2,D,C,A,B,C)),'arXiv:1207.5742, Theorem 2 (credited to Matus), series (iii), k=2, E=B, with their (A,B,C,D) = (D,C,A,B), times 2')
# arXiv:2512.02767, Remark 4, multiplied by k
def R4a(k,x,y,a,b): return k*box(x,y,a,b)+mi(x,y,a)+(k*(k+1)//2)*(mi(x,a,y)+mi(y,a,x))
def R4b(k,x,y,a,b): return k*box(x,y,a,b)+mi(y,a,x)+(k*(k+1)//2)*(mi(x,y,a)+mi(x,a,y))
same('E2',R4a(2,A,B,C,D),'arXiv:2512.02767, remark on non-asymptotic versions, first family (credited to Matus), k=2, times 2')
same('E1',R4b(2,A,B,C,D),'arXiv:2512.02767, same remark, second family (credited to Matus), k=2, times 2')
# arXiv:1104.3602: first infinite list credited to Matus, and the form a..i of the lists of inequalities
def L1(s): return ((s*(s+3)//2)*mi(A,B,C)+(s*(s+1)//2)*mi(A,C,B)+mi(B,C,A)+s*mi(A,B,D)+s*mi(C,D))-s*mi(A,B)
def form(a,b,c,d,e,f,g,h,i): return (b*mi(A,B,C)+c*mi(A,C,B)+d*mi(B,C,A)+e*mi(A,B,D)+f*mi(A,D,B)+g*mi(B,D,A)+h*mi(C,D)+i*mi(C,D,A))-a*mi(A,B)
same('ZY',L1(1),'arXiv:1104.3602, first list credited to Matus, s=1'); same('E1',L1(2),'arXiv:1104.3602, first list credited to Matus, s=2')
same('E2',form(2,3,3,2,2,0,0,2,0)+mi(B,C,A),'arXiv:1104.3602, list entry (2,3,3,2,2,0,0,2,0), plus I(B;C|A)')
print('all comparisons exact')
