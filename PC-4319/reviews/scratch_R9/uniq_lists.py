import re,glob
seen={}
for f in sorted(glob.glob('sources/*.tsv')+glob.glob('sources/inspire/*.tsv')):
    for ln,l in enumerate(open(f,encoding='utf-8',errors='replace'),1):
        s=l.rstrip('\n')
        low=s.lower()
        if re.search(r'uniqueness|rigidity|nonexistence|non-existence|classif|no-hair|characteri[sz]',low) and re.search(r'static',low) and re.search(r'positive cosmological|de sitter|positive scalar|vacuum static|static vacuum|static metric|static triple|static space|static manifold|static potential',low):
            m=re.search(r'(\d{4}\.\d{4,5}|[a-z\-]+/\d{7})',s)
            key=m.group(1) if m else s[:40]
            if key not in seen: seen[key]=(f.split('/sources/')[1],ln,s)
for k,(f,ln,s) in sorted(seen.items()):
    print(k,'|',f,ln,'|',s[:330]); print()
print(len(seen))
