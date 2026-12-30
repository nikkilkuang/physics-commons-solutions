"""Textual comparison of the five even-parity mode equations: McCormick, main.tex Appendix C, against Appendix A of solution.md."""
import re
mc=open('sources/x_2612.13691/main.tex',encoding='utf-8').read()
so=open('solution/solution.md',encoding='utf-8').read()
def norm(s):
    s=re.sub(r'\\label\{[^}]*\}|\\notag|\\qquad|\\left|\\right|\\big|\\Big|\\,','',s)
    s=s.replace('\\tfrac','\\frac').replace('\\ell(\\ell+1)','L').replace('&','').replace('\\\\','').replace('{}','')
    s=re.sub(r'\\frac\s*([^{\s\\])',r'\\frac{\1}',s)                       # \frac f{..} -> \frac{f}{..}
    s=re.sub(r'(\\frac\{(?:[^{}]|\{[^{}]*\})*\})\s*([^{\s])',r'\1{\2}',s)  # \frac{..}r -> \frac{..}{r}
    s=re.sub(r'\s+','',s).replace('[','(').replace(']',')')
    return s.rstrip('.,;')
def canon(s):
    """write c*(1/r^2)(..)I and (..)I/r^2 in the same way"""
    s=norm(s)
    s=s.replace('\\frac{1}{r^2}(\\frac{f}{r}+\\frac{f\'}{2})I','(\\frac{f}{r}+\\frac{f\'}{2})\\frac{I}{r^2}')
    return s
a=mc[mc.index('\\label{app-modes}'):]
def grab(txt,start,stop): i=txt.index(start)+len(start); return txt[i:txt.index(stop,i)]
M={'tt':grab(a,'\\mathcal E_{\\tau\\tau}&=','\\label{eq-Mtt}'),'rr':grab(a,'\\mathcal E_{rr}&=','\\label{eq-Mrr}'),'rth':grab(a,'\\mathcal E_{r\\vartheta}&=','\\label{eq-Mrth}'),
   'O':grab(a,'\\mathcal E_\\Omega&=','\\label{eq-MP}'),'tf':grab(a,'\\mathcal E_{\\rm tf}&=','\\label{eq-MQ}')}
b=so[so.index('## Appendix A.'):]
S={'tt':grab(b,'\\mathcal E_{\\tau\\tau}={}&','\\mathcal E_{rr}={}&'),'rr':grab(b,'\\mathcal E_{rr}={}&','\\mathcal E_{r\\vartheta}={}&'),'rth':grab(b,'\\mathcal E_{r\\vartheta}={}&','\\mathcal E_O={}&'),
   'O':grab(b,'\\mathcal E_O={}&','\\mathcal E_{\\rm tf}={}&'),'tf':grab(b,'\\mathcal E_{\\rm tf}={}&','\\mathcal E_{r\\star}={}&')}
for k in M:
    x,y=canon(M[k]),canon(S[k]); print(k,'identical after normalisation:',x==y)
    if x!=y: print('   McC:',x); print('   sol:',y)
