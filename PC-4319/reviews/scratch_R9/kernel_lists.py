import re,glob,sys
pat=sys.argv[1]; seen={}
for f in sorted(glob.glob('sources/*.tsv')+glob.glob('sources/inspire/*.tsv')):
    for ln,l in enumerate(open(f,encoding='utf-8',errors='replace'),1):
        s=l.rstrip('\n')
        if re.search(pat,s,re.I):
            m=re.search(r'(\d{4}\.\d{4,5}|[a-z\-]+/\d{7})',s); key=m.group(1) if m else s[:40]
            seen.setdefault(key,(f.split('/sources/')[1],ln,s))
for k,(f,ln,s) in sorted(seen.items()): print(k,'|',f,ln,'|',s[:int(sys.argv[2])]); print()
print(len(seen))
