import re,sys
pat=re.compile(r"(theorem of|standard|known|elliptic regularity|elliptic estimates|rescaled (?:interior )?estimates|Schauder|weak(?:ly)?\b|compact|Fredholm|\bindex\b|closed\b|connected|completion|\bflows?\b|maximum principle|Bochner|Gauss|Codazzi|Riccati|Bianchi|Killing form|fundamental solution|distribution|polynomial|Fourier|parametrix|harmonic|Peter|Frobenius|character|averag|contraction|fixed point|intermediate value|diffeomorphism|homeomorph|Lie group|Arzel|equicontinuous|subsequence|unique|determined by|Lie derivative|commut|divergence free|orthogonal|smooth function|linear equation|linear system|linear ODE|geodesic|parallel transport|conformal|invariant)",re.I)
for n,l in enumerate(open('solution_v6.md',encoding='utf8'),1):
    if 417<=n<=504: continue
    for m in pat.finditer(l):
        s=max(0,m.start()-70); e=min(len(l),m.end()+60)
        print(f"{n}: ...{l[s:e].strip()}...")
