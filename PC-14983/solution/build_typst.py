#!/usr/bin/env python3
"""Typeset the text (part*.md) with real mathematical typesetting -> solution.pdf   (needs: pip install typst)

Formatting only. Every line of the source is split into words and formulas; every formula is parsed into a tree (base, accent, primes,
subscript, superscript). The program stops if a tree does not reproduce the source string character by character, or if a line does not
reproduce the source line; so nothing can be lost or changed.   Usage: python3 build_typst.py [--keep]     (--keep: do not delete the generated solution.typ)"""
import os,re,sys,unicodedata
here=os.path.dirname(os.path.abspath(__file__))
parts=['part0.md','part1.md','part2.md','part3.md','part3b.md','part4.md','part6.md']
NFD=lambda s:re.sub('.\u0338',lambda m:unicodedata.normalize('NFC',m.group()),unicodedata.normalize('NFD',s))
BH='\U0001D407'                                   # **H** (the map H) is written as one bold letter
ACC={'\u0302':'hat','\u0303':'tilde','\u0304':'macron','\u0307':'dot','\u02D9':'dot'}
SUP={'¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁰':'0'}
FUN=['Sk','exp','max','min','det','dim','deg','ker','lim','sgn','div','int','ln','id']
OPNAME={'Sk':'op("Sk")','exp':'exp','max':'max','min':'min','det':'det','dim':'dim','deg':'deg','ker':'ker','lim':'lim','ln':'ln','sgn':'op("sgn")','div':'op("div")','int':'op("int")','id':'op("id")'}
MSEQ={'XYk','dcG'}                                # products of three letters
SYM={'<':'lt','>':'gt','−':'-','·':'dot.op','…':'dots.h','/':'slash','½':'frac(1,2)','#':'\\#','∼':'tilde.op','*':'ast.op','∎':'qed','&':'amp','∗':'ast.op','√':'√','"':'\\"','\\':'\\\\'}
STRONG=set('_^=<>≤≥≠∈∉⊂⊄⊊∩∪→↔↦⇔∂∇∞+−·×¹²³⁴⁵⁶⁷⁸⁹⁰½±∓∘∖√∫∼≈₃˙|{}∅⊕#ℒℓℛ')|set(ACC)
def strong(ch): return ch in STRONG or 'Α'<=ch<='ϵ' or ord(ch)>=0x1D400
SUBWORD=re.compile(r'(out|in|max|xx|xy|yy)(?![a-zα-ω])|\d+')

# ---------- formulas ----------
class Atom:
    def __init__(s,base,kind): s.base=base; s.kind=kind; s.att=[]      # att: list of (type, source text, tree or None) in the order of the source
def arg(s,i):
    """argument of _ or ^ at position i: returns (tree, source text, next position)"""
    if s[i]=='{':
        k=i+1; lev=1
        while lev: lev+={'{':1,'}':-1}.get(s[k],0); k+=1
        return parse(s[i+1:k-1]),s[i:k],k
    m=SUBWORD.match(s,i); k=m.end() if m else i+1
    while k<len(s) and s[k] in ACC and s[k]!='˙': k+=1
    t=s[i:k]
    if m and not t[0].isdigit() and t in('out','in','max'): a=Atom(t,'word'); return [a],t,k
    return parse(t),t,k
def parse(s):
    out=[]; i=0
    while i<len(s):
        m=re.compile('|'.join(FUN)).match(s,i)
        if m and not(i and s[i-1].isalpha() and s[i-1].isascii() and s[i-1] not in ')') and not re.match(r'[a-z]',s[m.end():m.end()+1]): a=Atom(m.group(),'fun'); i=m.end()
        elif re.compile(r'"[^"]*"').match(s,i): m=re.compile(r'"([^"]*)"').match(s,i); a=Atom(m.group(1),'text'); i=m.end()
        elif s[i].isdigit() and s[i].isascii(): m=re.compile(r'\d+(\.\d+)?').match(s,i); a=Atom(m.group(),'num'); i=m.end()
        else: a=Atom(s[i],'chr'); i+=1
        while i<len(s):                          # attachments
            c=s[i]
            if c in ACC: a.att.append(('acc',c,ACC[c])); i+=1
            elif c=="'": a.att.append(('prime',c,None)); i+=1
            elif c in '_^' and i+1<len(s) and s[i+1]!=' ':
                t,txt,k=arg(s,i+1); a.att.append(('sub' if c=='_' else 'sup',c+txt,t)); i=k
            elif c in SUP: a.att.append(('sup',c,parse(SUP[c]))); i+=1
            elif c=='₃': a.att.append(('sub',c,parse('3'))); i+=1
            else: break
        out.append(a)
    return out
def back(tree): return ''.join((f'"{a.base}"' if a.kind=='text' else a.base)+''.join(t for _,t,_ in a.att) for a in tree)
def typ(tree,top=True):
    """Typst code of a tree"""
    res=[]; n=len(tree); bar=False
    for k,a in enumerate(tree):
        b=a.base; nxt=tree[k+1].base if k+1<n else ''
        if a.kind=='fun': c=OPNAME[b]
        elif a.kind=='word' or a.kind=='text': c='"'+b+'"'
        elif a.kind=='num': c=b
        elif b=='Σ': c='sum' if any(t=='sub' for t,_,_ in a.att) or (nxt and (nxt.isalpha() or nxt=='|') and k+1<n) else 'Σ'
        elif b=='Π': c='product' if any(t=='sub' and x.startswith('_{') for t,x,_ in a.att) or nxt in('|','ℓ') and nxt!='' or (any(x in('_j',) for t,x,_ in a.att)) else 'Π'
        elif b in '()[]{}': c='\\'+b                            # brackets are not scaled
        elif b=='|':
            ev=not bar and any(t=='sub' for t,_,_ in a.att) and k>0      # restriction bar v|_U
            c='class("opening",|)' if not bar and not ev else 'class("closing",|)'
            if not ev: bar=not bar
        elif b=='+' and nxt==')': c='class("normal",+)'
        elif b==' ': c=' '
        else: c=SYM.get(b,b)
        acc=[x for t,_,x in a.att if t=='acc']; pr=sum(t=='prime' for t,_,_ in a.att)
        if b==')' and acc: c+='^(bullet)'          # derivative of a bracket
        else:
            for x in acc: c=f'{x}({c})'
        if pr:
            c+="'"*pr
        for t in('sub','sup'):
            xs=[x for y,_,x in a.att if y==t]
            if xs: c+=('_' if t=='sub' else '^')+'('+' '.join(typ(x,False) for x in xs)+')'
        res.append(c)
    return ' '.join(x for x in res if x.strip() or x==' ')
# ---------- words and formulas ----------
WORD=re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]{3,}(?:'s)?")
def ismathseq(w): return w in MSEQ or w in FUN
LETTERS=re.compile(r"[(\[]*(?:[A-Za-z]'*|\d+)(?:[,;:](?:[A-Za-z]'*|\d+|…))*[)\].,;:]*")
LABEL=re.compile(r'\((?:[a-zAB]|[ivx]+|\d+|α|β|γ|∗|F\d|S\d|E\d|Sk\d|[A-Z]\d)\)[).,;:]*')
def pieces(tok):
    """split a token (no blanks) into [(is_math, text)]"""
    if tok=='∎': return [(False,tok)]
    m=re.fullmatch(r"([A-Za-z]+)\)/([A-Za-z])([.,;:]*)",tok)
    if m: return [(False,m.group(1)),(True,')/'+m.group(2)),(False,m.group(3))]
    m=re.fullmatch(r"([A-Za-z]\([^)]*\))(-[a-z]{3,}.*)",tok)
    if m: return [(True,m.group(1)),(False,m.group(2))]
    if re.fullmatch(r"[\"“]?\(?(?:Sk|S|E|F|R)\d\)?(?:[–-]\(?(?:Sk|S|E|F|R)\d\)?)?[.,;:)]*",tok) and re.search(r'\(',tok): return [(False,tok)]
    if re.fullmatch(r'[(|]*(ln|exp|max|min)[(|][^A-Za-z]*(ln)?[^A-Za-z]*',tok): return [(True,tok)]
    if re.fullmatch(r'(\(([a-z]|[A-Z]k?\d)\)[,/]?){2,}[.;:]?',tok): return [(False,tok)]
    if LABEL.fullmatch(tok) and not re.search('[αβγ∗]',tok): return [(False,tok)]
    if not any(strong(c) for c in NFD(tok) if c not in '\u0301\u0308') or re.fullmatch(r"[A-Za-zÀ-ÖØ-öø-ÿ'’.,;:()\"\[\]!?-]{3,}",tok) and not re.search(r'[ÂÃÕÛĜŨ]',tok) and any(len(w)>2 for w in re.findall('[A-Za-zÀ-ÖØ-öø-ÿ]+',tok)):
        if re.fullmatch(r"[A-Za-z0-9,;'()]+[.,;:]*",tok) and re.search('[(,]',tok) and re.search('[A-Za-z]',tok) and not re.search('[A-Za-z]{2}',tok) and not LABEL.fullmatch(tok): return [(True,tok)]
        if (LETTERS.fullmatch(tok) and re.search('[A-Za-z]',tok)) or re.fullmatch(r"\(?[vPQX]\*[).,;:]*|\(?v\*\[[A-Za-z',]*\][).,;:]*|\(?\d+[a-z][).,;:]*|[(\[]*[A-Za-z]'*\([A-Za-z0-9,;']*\)[).,;:\]]*",tok) or re.fullmatch(r"\(?d?[A-Za-z]'*/d?[A-Za-z]'*[).,;:]*",tok): return [(True,tok)]
        return [(False,tok)]
    out=[]; i=0; last=0
    for m in WORD.finditer(tok):
        w=m.group()
        if ismathseq(w) or (m.start() and tok[m.start()-1] in '_') : continue
        if any(ismathseq(w[:3]) and w[3:]=='' for _ in (0,)): continue
        a,b=m.start(),m.end()
        if a and tok[a-1]=='-' : a-=1
        if a>last: out.append((True,tok[last:a]))
        out.append((False,tok[a:b])); last=b
    if last<len(tok): out.append((True,tok[last:]))
    if not out: out=[(True,tok)]
    # a word enclosed by formulas on both sides stays inside the formula as upright text
    k=1
    while k<len(out)-1:
        if out[k-1][0] and not out[k][0] and out[k+1][0] and re.fullmatch('[A-Za-z]+',out[k][1]) and (re.search(r'\w',out[k-1][1]) and re.search(r'\w',out[k+1][1]) or out[k-1][1].count('{')>out[k-1][1].count('}')): out[k-1:k+2]=[(True,out[k-1][1]+'"'+out[k][1]+'"'+out[k+1][1])]
        else: k+=1
    if len(out)>1 and out[-1]==(False,'const') and out[-2][0]: out[-2:]=[(True,out[-2][1]+'"const"')]
    res=[]
    for m,t in out:                              # brackets that belong to the text stay outside
        if m and re.match(r'\)[^/]',t): res.append((False,')')); t=t[1:]
        tail=''
        if m and re.search(r'[^A-Za-zΑ-ω]\($',t): tail='('; t=t[:-1]
        res.append((m and (any(c.isalnum() or strong(c) for c in t)),t))
        if tail: res.append((False,tail))
    return res
AMATH=[r'sgn (a)(?= for)',r'arrow (a)(?=[ ,])',r'If (a)(?= belongs)',r'only at (a)(?=,)',r'and (a)(?= depend)',r'α, (a)(?= is smooth)',r'before (A)(?= and its)',r'than (A)(?=\.)',r'matrix (A)(?= is 0)']
IPRON=re.compile(r'\bI (?=know|do |did|read|found|have|could|am )')
OPER='=<>≤≥≠∈∉⊂⊄⊊∩∪→↔↦⇔+−·×/±∓∘∖∼≈⊕:'
def glue(a,b):
    return a[-1] in OPER+'([{' or a.count('|')%2==1 and not re.search(r'\|_\S+$',a) or b[0] in OPER or b[0] in ')]}' or bool(re.search(r'(^|[^A-Za-z])('+'|'.join(FUN)+r')$',a)) or bool(re.search(r'[ΣΠ∫](_\S+|\^\S+)*$',a)) or bool(re.search(r'[ΣΠ∫][^ ]* [^ ]*$|[ΣΠ∫]',a) and not b.startswith('('))
def runs(line):
    """[(kind,text)], kind in math,text,code,url,strong,emph (nested lists for the last two)"""
    amath={m.start(1) for r in AMATH for m in re.finditer(r,line)}; ipron={m.start() for m in IPRON.finditer(line)}
    toks=[]                                                  # (is_math,text,position)
    for m in re.finditer(r' +|[^ ]+',line):
        t=m.group()
        if t.isspace(): toks.append((None,t)); continue
        if re.fullmatch(r'[A-Z]\.',t) and initials: toks.append((False,t)); continue      # initials of authors
        if re.fullmatch(r'\[I\][.,;:)]*',t) or t=='(I' and m.start()+1 in ipron or re.fullmatch(r's[).,;:]*',t) and re.search(r'\d $',line[:m.start()]): toks.append((False,t)); continue
        if t in('(a','(A','[a'): toks.append((False,t)); continue
        if re.fullmatch(r'\(?(ey|xy|zy|dX|dt|dx|dc|ax|rX|XY)[.,;:)]*',t): toks.append((True,t)); continue
        m2=re.fullmatch(r'(time-)(t)|([^ ]*[α-ω])(-)',t)
        if m2: toks+=[(False,m2.group(1)),(True,m2.group(2))] if m2.group(1) else [(True,m2.group(3)),(False,'-')]; continue
        m1=re.fullmatch(r'(\(?)([A-Za-z])(-[a-z]{3,}.*)',t)
        if m1:
            if m1.group(1): toks.append((False,'('))
            toks+=[(True,m1.group(2)),(False,m1.group(3))]; continue
        if t in('a','A'): toks.append((m.start() in amath,t)); continue
        if t=='I' and m.start() in ipron: toks.append((False,t)); continue
        if t=='-' or t=='–': toks.append((False,t)); continue
        toks+=pieces(t)
    # function names in front of a formula belong to it
    for k in range(len(toks)-1,-1,-1):
        if toks[k][0] is False and toks[k][1] in FUN and k+2<len(toks) and toks[k+2][0]: toks[k]=(True,toks[k][1])
        if toks[k][0] is False and re.fullmatch(r'\(?ln',toks[k][1]) and k+2<len(toks) and toks[k+2][0]: toks[k]=(True,toks[k][1])
    # join neighbouring formulas
    bal=lambda s:sum(s.count(c) for c in '([{')-sum(s.count(c) for c in ')]}')
    out=[]; k=0
    while k<len(toks):
        if not toks[k][0]: out.append((False,toks[k][1])); k+=1; continue
        s=toks[k][1]; k+=1
        while k<len(toks):
            if toks[k][0]: s+=toks[k][1]; k+=1
            elif toks[k][0] is None and k+1<len(toks) and toks[k+1][0] and (bal(s)>0 and '{' in s or not re.search(r'[,;:.]$',s) and glue(s,toks[k+1][1])): s+=toks[k][1]+toks[k+1][1]; k+=2
            elif toks[k][0] is None and k+1<len(toks) and re.fullmatch(r'[)\]}|]+[.,;:]*',toks[k+1][1]) and (bal(s)>0 or s.count('|')%2==1): s+=toks[k][1]+toks[k+1][1]; k+=2
            else: break
        pre=suf=''
        while s and s[0] in '(["' and (bal(s)>0 or s[0]=='"'): pre+=s[0]; s=s[1:]
        while s and (s[-1] in ',;:.!?' or s[-1]=='"' and s.count('"')%2==1 or s[-1] in ')]' and bal(s)<0):
            suf=s[-1]+suf; s=s[:-1]
        if pre: out.append((False,pre))
        if s: out.append((True,s))
        if suf: out.append((False,suf))
    assert ''.join(t for _,t in out).replace('"','')==line.replace('"',''),(line,out)
    return out
def esc(t): return re.sub(r'([\\#$*_`<>@~\[\]/=+;\-])',r'\\\1',t).replace('∎','#h(1fr)$qed$')
nform=0; expected=[]; initials=False
def glyphs(tree):
    r=''
    for a in tree:
        r+='∑' if a.base=='Σ' and typ([a]+tree[tree.index(a)+1:]).startswith('sum') else '∏' if a.base=='Π' and typ([a]+tree[tree.index(a)+1:]).startswith('product') else '12' if a.base=='½' else a.base
        if a.base==')' and any(t=='acc' for t,_,_ in a.att): r+='∙'
        for t,x,y in a.att: r+="'" if t=='prime' else '' if t=='acc' else glyphs(y)
    return r
def inline(line,display=False):
    """Typst code of a line without block markup"""
    global nform
    res=''
    for seg in re.split(r'(`[^`]*`|https?://[^\s);,]*[^\s);,.]|\*\*.+?\*\*|(?<![\wPQXv_])\*(?=\S)(?:[^*]|(?<=[vPQX])\*|(?<=_)\*)+?(?<![vPQX_\s])\*(?!\w))',line):
        if not seg: continue
        if seg[0]=='`' and len(seg)>1: expected.append(seg[1:-1]); res+='#raw("'+seg[1:-1].replace('\\','\\\\').replace('"','\\"')+'");'; continue
        if seg.startswith('http'): expected.append(seg); res+='#link("'+seg+'");'; continue
        if seg.startswith('**') and len(seg)>4: res+='#strong['+inline(seg[2:-2],display)+'];'; continue
        if seg[0]=='*' and len(seg)>2: res+='#emph['+inline(seg[1:-1],display)+'];'; continue
        R=runs(seg)
        for k,(m,t) in enumerate(R):
            if not m: res+=(' ' if k and R[k-1][0] and R[k-1][1][-1] in '=·+−' and (t[0].isalpha() or t[0]=='(') else '')+esc(t); expected.append(t); continue
            s=NFD(t); tree=parse(re.sub(r'(?<=[vPQX])\*','^∗',s)); nform+=1
            assert back(tree).replace('^∗','*')==s,(s,back(tree))
            code=typ(tree); expected.append(glyphs(tree)); res+='#dsp($'+code+'$);' if display else '#box($'+code+'$);' if len(tree)<=5 else '$'+code+'$'
    return res
# ---------- blocks ----------
def block(src):
    global initials
    out=[]; lines=src.split('\n'); i=0
    while i<len(lines):
        l=lines[i]; i+=1; initials=bool(re.match(r'\[(GI2?|IKS|D?I)\] |Also opened',l))
        if not l.strip(): out.append(''); continue
        if l.startswith('# '): out.append('#title['+inline(l[2:])+']'); continue
        if l.startswith('*(solution to'): out.append(inline(l)+'\n\n#contents()\n'); continue
        if l.startswith('## '): out.append('#heading(level:1)['+re.sub(r'^(\d+)\.',r'\1\\.',inline(l[3:]))+']'+(' <hfour>' if l.startswith('## 4.') else '')); continue
        if l.startswith('### '): out.append('#heading(level:2)['+inline(l[4:])+']'); continue
        m=re.fullmatch(r'!\[([^\]]*)\]\(([^)]*)\)',l.strip())
        if m:                                    # the figure floats together with its caption, the next paragraph
            f=m.group(2); v=f.replace('.png','.svg'); f=v if os.path.exists(os.path.join(here,v)) else f
            while not lines[i].strip(): i+=1
            out.append(f'#fig('+('bottom' if 'geometry' in f else 'auto')+f', image("{f}",width:100%))['+inline(lines[i])+']'); i+=1; continue
        if l.startswith('|') or l.startswith('   |'):
            pre=l[:l.index('|')]; width=450 if pre else 470; rows=[l]       # a table that belongs to a list item is indented by three blanks
            while i<len(lines) and lines[i].startswith(pre+'|'): rows.append(lines[i]); i+=1
            cells=[[c.strip().replace('\\|','|').replace('\0','\\|') for c in re.split(r'(?<!\\)\|',r.strip()[1:-1])] for r in rows if not re.fullmatch(r'[|:\- ]+',r)]
            n=len(cells[0]); assert all(len(r)==n for r in cells),cells
            vis=lambda c:re.sub(r'[_^{}`*]','',c)                       # column widths from the text length and the longest unbreakable word
            w=[max(12,min(60,max(len(vis(r[k])) for r in cells)),1.45*max(len(x) for r in cells for x in vis(r[k]).split(' '))) for k in range(n)]
            word=[5*max(len(x) for r in cells for x in vis(r[k]).split(' '))+11 for k in range(n)]                     # points needed by the longest word (text width 470 pt, in a list item 450 pt)
            t='tab(('+','.join(f'{a}pt' if x*width/sum(w)<a and a<90 else f'{x}fr' for x,a in zip(w,word))+f'),{n},'+','.join('['+inline(c)+']' for r in cells for c in r)+')'
            t='block(breakable:false,'+t+')' if len(cells)<8 else t; out.append('#pad(left:1.9em,'+t+')' if pre else '#'+t); continue
        if l.startswith('>'):
            q=[l[1:].strip()]
            while i<len(lines) and lines[i].startswith('>'): q.append(lines[i][1:].strip()); i+=1
            out.append('#thm['+'\n\n'.join(inline(x) for x in q)+']'); continue
        if re.match(r'   \S',l): out.append('#pad(left:1.9em)['+inline(l.strip())+']'); continue                      # a paragraph that belongs to a list item
        if re.match(r'  \S',l):
            m=re.fullmatch(r'(.*?)\s*\((\d+\.\d+)\)\s*',l); num='('+m.group(2)+')' if m else ''; expected.append(num); body=(m.group(1) if m else l).strip()
            out.append('#disp['+inline(body,True)+']['+num+']'); continue
        if re.match(r' \S',l) or l.startswith('- '): expected.append('–')
        if re.match(r' \S',l): out.append('#it[–]['+inline(re.sub(r'^ (– )?','',l))+']'); continue
        if l.startswith('- '): out.append('#it[–]['+inline(l[2:])+']'); continue
        m=re.match(r'(\d+)\. (.*)',l)
        if m: expected.append(m.group(1)+'.')
        if m: out.append(f'#it[{m.group(1)}.]['+inline(m.group(2))+']'); continue
        if re.fullmatch(r'\*\*[^*]+\*\*',l.strip()): out.append('#block(sticky:true)['+inline(l)+']'); continue      # a line that is only a bold title stays with the next block
        out.append(inline(l)+'\n')
    return '\n'.join(out)
HEAD='''#set document(title: "A numerical modulus of moderate topological equivalence for an open set of 12-parameter local families of planar vector fields")
#set page(paper: "a4", margin: (x: 2.2cm, y: 2.3cm), numbering: "1")
#set text(font: "New Computer Modern", size: 10.5pt, lang: "en")
#show math.equation: set text(font: "New Computer Modern Math")
#set par(justify: true, leading: 0.62em, spacing: 0.85em)
#show heading.where(level: 1): set text(size: 14pt)
#show heading.where(level: 2): set text(size: 12pt)
#show heading: set block(above: 1.5em, below: 0.9em)
#show link: set text(fill: rgb("#1a3f8b"), size: 0.93em)
#show raw: set text(size: 0.95em)
#set table.cell(breakable: false)
#let contents() = block(stroke: 0.4pt + luma(160), inset: 7pt, width: 100%, below: 1.2em, { set text(size: 8.8pt); set par(leading: 0.45em, justify: false); grid(columns: (1fr, 1fr), column-gutter: 1.6em, outline(title: none, indent: 1em, target: heading.where(outlined: true).before(<hfour>, inclusive: false)), outline(title: none, indent: 1em, target: heading.where(outlined: true).after(<hfour>))) })
#let fig(pos, img, cap) = place(pos, float: true, clearance: 1.4em, block(width: 100%, stroke: (y: 0.5pt + luma(150)), inset: (y: 8pt), { set align(left); img; set text(size: 9.3pt); set par(leading: 0.55em); cap }))
#let dsp(e) = math.equation(block: false, math.display(e.body))
#let title(b) = align(center, block(width: 90%, below: 1.4em, par(justify: false, text(size: 16pt, weight: "bold", hyphenate: false, b))))
#let disp(b, n) = block(above: 0.9em, below: 0.9em, grid(columns: (1.2em, 1fr, auto), column-gutter: 0.6em, [], par(justify: false, b), align(right + horizon, n)))
#let it(m, b) = block(above: 0.65em, below: 0.65em, grid(columns: (1.4em, 1fr), column-gutter: 0.5em, align(right, m), b))
#let thm(b) = block(inset: (left: 0.9em, y: 0.5em, right: 0.5em), stroke: (left: 2pt + rgb("#1a3f8b")), fill: rgb("#f5f7fb"), width: 100%, b)
#let tab(cols, n, ..c) = { set text(size: 9.3pt); set par(justify: false); table(columns: cols, stroke: 0.4pt + luma(140), inset: 4.5pt, fill: (x, y) => if y == 0 { luma(238) }, table.header(repeat: true, ..c.pos().slice(0, n)), ..c.pos().slice(n)) }
'''
def main():
    src='\n\n'.join(open(os.path.join(here,p),encoding='utf-8').read().rstrip('\n') for p in parts)
    src=src.replace('**H**',BH)
    code=HEAD+block(src)
    p=os.path.join(here,'solution.typ'); open(p,'w',encoding='utf-8').write(code)
    print('formulas:',nform)
    import typst
    try: pdf,warn=typst.compile_with_warnings(p)
    except typst.TypstError as e: print(e.diagnostic); sys.exit(1)
    for w in warn[:10]: print('warning:',str(w)[:300])
    out=os.path.join(here,'solution.pdf')
    open(out,'wb').write(pdf); print('written',out,len(pdf),'bytes')
    # independent check of a second setting (without hyphenation, page numbers and contents): the finished pdf has the same characters as the source with the same
    # frequencies, the same number of hats, tildes, bars and dots, and the same decimal numbers in the same order. Any difference: exit code 1.
    import pymupdf,collections
    q=os.path.join(here,'solution_check.typ'); open(q,'w',encoding='utf-8').write(code.replace(', numbering: "1")',')').replace('size: 10.5pt, lang: "en")','size: 10.5pt, lang: "en", hyphenate: false)').replace('#contents()','').replace('= place(pos, float: true, clearance: 1.4em, block(width: 100%,','= (block(width: 100%,').replace('header(repeat: true','header(repeat: false'))
    t=''.join(pg.get_text() for pg in pymupdf.open(stream=typst.compile(q),filetype='pdf')); os.remove(q)
    M={'“':'"','”':'"','‘':"'",'’':"'",'′':"'",'⋅':'·','∗':'*','∣':'|','⏐':'|','∎':'■','∙':'•','⟨':'<','ϕ':'φ','φ':'φ','…':'...','ˆ':'\u0302','˜':'\u0303','¯':'\u0304','˙':'\u0307'}
    ACC={'\u0302':'hat','\u0303':'tilde','\u0304':'bar','\u0307':'dot'}
    def norm(x):
        x=''.join(M.get(c,c) for c in x); x=unicodedata.normalize('NFKD',x); return ''.join(M.get(c,c) for c in x)
    a,b=norm(''.join(expected)),norm(t)
    cnt=lambda x:collections.Counter(c for c in x if not c.isspace() and not unicodedata.combining(c) and c not in '\u2061\u2062\u2063\u200b')
    acc=lambda x:collections.Counter(ACC[c] for c in x if c in ACC); num=lambda x:re.findall(r'\d+\.\d+',x); a_=norm(src.replace(')˙',')•'))          # accents and order of the numbers: compared with the source itself; the dot after a bracket is set as a superscript
    A,B=cnt(a),cnt(b); d={c:(A[c],B[c]) for c in set(A)|set(B) if A[c]!=B[c]}; na,nb=num(a_),num(b); k=next((k for k in range(max(len(na),len(nb))) if na[k:k+1]!=nb[k:k+1]),None)
    if '--keep' not in sys.argv: os.remove(p)
    print('characters expected/found in the pdf:',sum(A.values()),sum(B.values()),' differences {char:(expected,found)}:',d)
    print('accents expected/found:',dict(acc(a_)),dict(acc(b)),'  decimal numbers expected/found:',len(na),len(nb),' first difference in their order:',None if k is None else (k,na[k-2:k+3],nb[k-2:k+3]))
    if d or acc(a_)!=acc(b) or k is not None: print('PDF CHECK FAILED'); sys.exit(1)
    print('pdf check passed')
if __name__=='__main__': main()
