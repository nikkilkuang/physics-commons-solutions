"""Poles of the g^4 coefficients H_j(w) at w=3/2 (four V -> operators of dimension 8, i.e. g^4 ~ l^-6).  The tables (hpt/kjs/v4.json) end at w=1.3;  theory.py uses the last value for 1.3<w<1.8, which concerns xi=.3 and .4.
Residue from polynomial fits of H (w-3/2) for several ranges and degrees.  Names of the levels as on the KT side.   usage: pole32.py  (-> data/record7/pole32.txt by redirection)"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,numpy as np,at7
V=json.load(open(os.path.join(at7.DATA,'hpt/kjs/v4.json'))); w=np.array(V['w'])
def residues(nm):
    o=[]
    for lo,d in ((.1,7),(.2,6),(.3,6),(.4,5),(.5,5),(.6,4),(.7,4)): i=w>lo; o.append(float(np.polyfit(w[i]-1.5,(np.array(V['H'][nm])[i]-(0 if nm=='0' else 0))*(w[i]-1.5),d)[-1]))
    return o
def main():
    r={}
    for nm,n in (('pl','x_t'),('t','x_plaq'),('h','x_p'),('0','ground state')): q=residues(nm); r[n]=(min(q),max(q)); print(f"{n:13s} H(1.15)={V['H'][nm][-2]:+.4f} H(1.30)={V['H'][nm][-1]:+.4f}   residue at w=3/2: {min(q):+.4f} ... {max(q):+.4f}")
    for x in at7.START:
        if at7.START[x][0]=='m': P=json.load(open(os.path.join(at7.DATA,f'record7/xi_{x:g}.json')))['ref']['P']; u=16*P[0]-2; print(f"xi={x:g}: w(20)={u:.3f} g(20)={P[1]:.4f}"+('   beyond the tables' if 1.3<u<1.8 else ''))
    return r
if __name__=='__main__': main()
