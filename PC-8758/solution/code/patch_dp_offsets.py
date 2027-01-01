# one-off patch of mkdp.py: every independent replica gets its own energy offset
# (replicas drift apart like sqrt(t); a shared offset overflowed the 8-bit range)
p = './src/mkdp.py'
s = open(p).read()
a = s.index("static long long Habs[512],Eoff=0;")
b = s.index("''',s)\ns=s.replace(\"static V nT1,nT2; static int cshift;\"", a)
new = '''static long long Eoff[64]; static int*rl; static void ref_update(void){} static int gmin,gmax; static int cs[64];
static void step_end(void){ // serial: check the 8-bit range of every replica, choose its offset for the next step
  V a=th[0].ex.mn,b=th[0].ex.mx; for(int k=1;k<T;k++){a=_mm512_min_epu8(a,th[k].ex.mn);b=_mm512_max_epu8(b,th[k].ex.mx);} uint8_t x[64],y[64],sb[64];_mm512_storeu_si512(x,a);_mm512_storeu_si512(y,b); int g=64/R; gmin=255;gmax=0;
  for(int k=0;k<R;k++){ int mn=255,mx=0;for(int i=k*g;i<(k+1)*g;i++){if(x[i]<mn)mn=x[i];if(y[i]>mx)mx=y[i];}
    if(mn<=0||mx>=255)die("8-bit range exceeded"); Eoff[k]+=cs[k]; if(mn<gmin)gmin=mn; if(mx>gmax)gmax=mx; int c=(mn+mx)/2-120; int nmx=mx+nmaxe; if(c<0)c=0; if(c>mn-1)c=mn-1; if(nmx-c>=255)die("8-bit range too small"); cs[k]=c; for(int i=k*g;i<(k+1)*g;i++)sb[i]=c; }
  subv=_mm512_loadu_si512(sb); }
'''
s = s[:a] + new + s[b:]
reps = [
    ("V sub=_mm512_set1_epi8((char)cshift);", "V sub=subv;"),
    ("Eoff=0;for(int c=0;c<2;c++)", "for(int k=0;k<64;k++){Eoff[k]=0;cs[k]=0;}subv=_mm512_setzero_si512();for(int c=0;c<2;c++)"),
    ("A[c][i]=_mm512_set1_epi8(60);cshift=0; ", "A[c][i]=_mm512_set1_epi8(60); "),
    ("(double)Eoff+m1+128;", "(double)Eoff[k]+m1+128;"),
    ("static V nT1,nT2; static int cshift; // noise", "static V nT1,nT2,subv; static int cshift; // noise"),
    ("s=s.replace(\"static V nT1,nT2; static int cshift;\",\"static V nT1,nT2; static int cshift,nmaxe;\")",
     "s=s.replace(\"static V nT1,nT2,subv; static int cshift;\",\"static V nT1,nT2,subv; static int nmaxe;\")"),
]
for old, nw in reps:
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, nw)
open(p, 'w').write(s)
print('patched')
