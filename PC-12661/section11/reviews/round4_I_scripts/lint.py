import re, os, sys
base='/workspace/section11/'
for fn in (base+'carryover.md', base+'short_version.md', base+'map.md', '/workspace/README.md'):
    s=open(fn,encoding='utf8').read(); print('==',fn,len(s))
    # dollar parity per block
    for i,blk in enumerate(re.split(r'\n\s*\n',s)):
        t=re.sub(r'`[^`]*`','',blk); t2=t.replace('$$','\0'); 
        if t2.count('\0')%2 or t2.replace('\0','').count('$')%2: print('  odd $ in block',i,blk[:100].replace('\n',' '))
    # braces in math
    for m in re.finditer(r'\$\$(.+?)\$\$|\$([^$]+?)\$',s,re.S):
        x=m.group(1) or m.group(2); y=re.sub(r'\\[{}]','',x)
        if y.count('{')!=y.count('}'): print('  brace mismatch:',x[:80])
        if len(re.findall(r'\\left(?![a-z])',x))!=len(re.findall(r'\\right(?![a-z])',x)): print('  left/right mismatch:',x[:80])
    # tags used and defined
    tags=set(re.findall(r'\\tag\{([^}]*)\}',s)); used=set(re.findall(r'\((B\d\.\d+)\)',s))
    print('  tags defined',sorted(tags),'\n  tags used',sorted(used),'\n  used but not defined in this file',sorted(used-tags-set(re.findall(r'\*\*\((B\d\.\d+)\)\*\*',s))))
    L=set(re.findall(r'(?:Lemma|Lemmas|Proposition) (B\.\d+′?)',s)); D=set(re.findall(r'\*\*(?:Lemma|Proposition) (B\.\d+′?)',s)); print('  statements used',sorted(L),'defined',sorted(D))
    files=set(re.findall(r'`((?:checks/|section11/|reviews/|scratch/)?[A-Za-z0-9_./]+\.(?:py|txt|csv|md|json))`',s)); 
    for f in sorted(files):
        cands=[base+f,'/workspace/'+f,base+'checks/'+f]
        if not any(os.path.exists(c) for c in cands): print('  file not found:',f)
