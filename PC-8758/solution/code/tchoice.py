#!/usr/bin/env python3
"""adds the transfer estimate (section 9h) with the chosen width sc of the common change to solution/tables/headline_d{D}.json (key 't'), so that text and figure can use it; reads the table d{D}_tr3.txt. usage: tchoice.py D sc [D sc ..]"""
import sys,json
T='./solution/tables/'; A=sys.argv[1:]; pub={4:(.2537,.0008),5:(.232,.007),6:(.197,.008)}
for D,sc in zip(A[::2],A[1::2]):
    r=[[c.strip() for c in l.split('|')[1:-1]] for l in open(f'{T}d{D}_tr3.txt') if l.startswith('| 0')]; r=[c for c in r if abs(float(c[0])-float(sc))<1e-9]; assert len(r)==1,(D,sc)
    a,e=(float(v) for v in r[0][1].rstrip(')').split('(')); f=f'{T}headline_d{D}.json'; h=json.load(open(f)); p,q=pub[int(D)]; d=1/int(D); h['t']=dict(alpha=a,err=e,sc=float(sc),upper95=a+1.645*e,pub_dev=(p-a)/(e*e+q*q)**.5,dev=(a-d)/e); json.dump(h,open(f,'w'),indent=1); print(D,h['t'])
