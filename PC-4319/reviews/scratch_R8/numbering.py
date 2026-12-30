# Recompute theorem and equation numbers of [McC] from the LaTeX source (read only, no execution of its content)
import re,sys
src=open(sys.argv[1],encoding='utf-8',errors='replace').read()
src=re.sub(r'(?<!\\)%.*','',src)
envs={'theorem','proposition','lemma','corollary','definition','remark'}
tok=re.compile(r'\\(section|subsection)\*?\{|\\appendix|\\begin\{(\w+)(\*?)\}|\\end\{(\w+)(\*?)\}|\\label\{([^}]*)\}|\\tag\{|\\nonumber|\\notag|\\\\')
sec=0;sub=0;thm=0;eq=0;app=False;out={};stack=[];mainthm=0
cur=None
def secname(): return chr(64+sec) if app else str(sec)
numbered_multi={'align','gather','eqnarray','alignat','multline','flalign'}
pend=None
for m in tok.finditer(src):
    s=m.group(0)
    if s.startswith('\\section'):
        if s.startswith('\\section*'): cur=None; continue
        sec+=1; sub=0; thm=0; cur=('Section',secname())
    elif s.startswith('\\subsection'):
        sub+=1; cur=('Section',secname()+'.'+str(sub))
    elif s=='\\appendix':
        app=True; sec=0
    elif m.group(2):
        e,st=m.group(2),m.group(3)
        if e in envs and not st:
            thm+=1; cur=(e.capitalize(),secname()+'.'+str(thm)); stack.append(('t',cur))
        elif e=='mainthm':
            mainthm+=1; cur=('Theorem',chr(64+mainthm)); stack.append(('t',cur))
        elif e=='equation' and not st:
            eq+=1; stack.append(('e',cur)); cur=('Eq','(%d)'%eq)
        elif e in numbered_multi and not st:
            stack.append(('m',cur)); eq+=1; cur=('Eq','(%d)'%eq); pend=True
        else: stack.append(('x',cur))
    elif m.group(4):
        if stack:
            k,c=stack.pop()
            if k=='m':
                if pend is False: eq-=1   # last line had \nonumber
                pend=None
            if k in 'em': cur=stack[-1][1] if (stack and stack[-1][0]=='t') else c
    elif s in('\\nonumber','\\notag'):
        if stack and stack[-1][0]=='m': pend=False
    elif s=='\\\\':
        if stack and stack[-1][0]=='m':
            if pend: eq+=1
            pend=True; cur=('Eq','(%d)'%eq)
    elif m.group(6):
        out[m.group(6)]=cur
for k,v in out.items(): print('%-22s %s'%(k,v))
