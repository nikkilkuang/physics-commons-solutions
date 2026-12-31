"""Escapes the characters of formulas that Markdown would swallow. Nothing else is changed.
  '_' after a punctuation mark, symbol or space  ->  '\\_'      (only such underscores can start an emphasis)
  '_*'                                           ->  '_\\*'
  '](' that is not a web link                    ->  '] ('      (would become a link)
Code spans and fenced blocks are left alone. Checks before writing: undoing the escapes gives the old file exactly; under both CommonMark conventions no symbol is lost; the visible text contains every '_' and every formula '*'.
Usage: python3 drafts/fix_markdown.py [--write] FILE [FILE ...]"""
import sys,re,unicodedata as U
sys.path.insert(0,'drafts'); from check_markdown import problems,visible
CODE=re.compile(r'(```.*?```|`[^`\n]+`)',re.S)
def fix(s):
    out=[]; prev=' '; links=0
    for i,part in enumerate(CODE.split(s)):
        if i%2: out.append(part); prev=part[-1]; continue
        part,k=re.subn(r'\]\((?!http)','] (',part); links+=k
        r=[]
        for j,ch in enumerate(part):
            p=part[j-1] if j else prev
            if ch=='_' and U.category(p)[0] in 'PSZC': r.append('\\_')
            elif ch=='*' and p=='_': r.append('\\*')
            else: r.append(ch)
        out.append(''.join(r)); prev=part[-1] if part else prev
    return ''.join(out),links
for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
    s=open(f,encoding='utf-8').read(); assert '\\' not in ''.join(CODE.split(s)[::2]),f
    t,links=fix(s); undo=t.replace('\\_','_').replace('\\*','*'); base=''.join(p if i%2 else re.sub(r'\]\((?!http)','] (',p) for i,p in enumerate(CODE.split(s))); assert undo==base,f
    vis=[]
    for new in (False,True):
        T,u,st,l=problems(t,new); assert not u and not st and not l,(f,new,u[:2],st[:2],l[:2]); v=visible(T)
        fence=sum(b.content.count('_') for b in T if b.type=='fence'); assert v.count('_')+fence==s.count('_'),(f,v.count('_'),fence,s.count('_')); vis.append(v)
    nstar=len(re.findall(r'_\*',''.join(CODE.split(s)[::2]))); code_star=sum(p.count('*') for p in CODE.split(s)[1::2] if not p.startswith('```')); assert vis[0].count('*')==nstar+code_star,(vis[0].count('*'),nstar,code_star)
    assert vis[0]==vis[1]
    print(f'{f}: escaped "_" {t.count(chr(92)+"_")}, escaped "*" {t.count(chr(92)+"*")}, spaces before "(" {links}; undo gives the old text; nothing lost under both conventions')
    if '--write' in sys.argv: open(f,'w',encoding='utf-8').write(t)
