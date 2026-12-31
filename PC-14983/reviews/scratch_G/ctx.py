s=open('reviews/v4/solution_v4.md',encoding='utf8').read().split('\n')
for p in ["classification","Ũ_0","Ũ_α","complementary","Bézout","Bezout","Gronwall","isolated","rotation 2π","Nakayama","Sard","N_0","proper","Ψ","triangular","half-orbits","sectors"]:
    if p in("N_0",): continue
    print('==',p)
    for n,l in enumerate(s,1):
        i=l.find(p)
        while i>=0:
            print('  %d: …%s…'%(n,l[max(0,i-60):i+len(p)+60])); i=l.find(p,i+1)
