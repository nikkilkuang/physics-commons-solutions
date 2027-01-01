#!/usr/bin/env python3
"""text changes that belong to the complete L=96 data of d=4 (both models); every replacement must match exactly once"""
import os
S='./solution/'
R={'statement.md':[("Sizes L = 24 to 64 for both models and L = 96 for m = 0 so far.","Sizes L = 24 to 96 for both models so far."),("The runs with L = 96 for m = 1, L = 128 and L = 192 follow.","The runs with L = 128 and L = 192 follow.")],
's0_statement.md':[("d = 4 has data up to L = 96 (one of two models) and is preliminary.","d = 4 has data up to L = 96 and is preliminary.")],
'README_template.md':[("96 so far, one of two models (128; three samples at 256)","96 so far (128; three samples at 256)")],
'status_template.json':[("(L=24-64 for two models, L=96 for one)","(L=24-96)"),("d=4: L=96 for m=1 about 15:00, L=128 about 23:30","d=4: L=128 about 23:30")],
's6_d4.md':[("L = 16 to 64 and, for m = 0, L = 96 (so far; the other runs with L = 96, 128 and 192 follow)","L = 16 to 96 (so far; L = 128 and 192 follow)"),("These values contain L = 96 for m = 0 only. The runs with L = 96 for m = 1, L = 128 and L = 192 follow.","These values contain sizes up to L = 96. The runs with L = 128 and L = 192 follow.")]}
T={}
for f,l in R.items():
    t=open(S+f).read()
    for a,b in l:
        assert t.count(a)==1,(f,a,t.count(a)); t=t.replace(a,b)
    T[f]=t
import sys
if len(sys.argv)>1 and sys.argv[1]=='apply':
    for f,t in T.items(): open(S+f+'.tmp','w').write(t); os.replace(S+f+'.tmp',S+f)
print('ok',{f:len(l) for f,l in R.items()},'applied' if len(sys.argv)>1 else 'dry run')
