import re,sys
s=open('src/2509.01687/tex/touching_patches.tex','rb').read().replace(b'\x00',b'').decode('utf8','replace')
L=s.split('\n')
pat=sys.argv[1]; w=int(sys.argv[2]) if len(sys.argv)>2 else 0
last=-1
for i,l in enumerate(L):
    if re.search(pat,l):
        for j in range(max(0,i-w,last+1),min(len(L),i+w+1)):
            print(j+1,':',L[j][:1500]); last=j
        print('--')
