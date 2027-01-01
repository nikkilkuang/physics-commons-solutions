"""solution.md -> solution.pdf (pandoc -> typst -> pdf)"""
import pypandoc,typst,sys,re,os,shutil
src,out=sys.argv[1],sys.argv[2]; wd=os.path.dirname(os.path.abspath(out)) or "."
s=open(src,encoding="utf8").read()
s=s.replace(r"\boxed","")                                   # no typst equivalent in pandoc
s=re.sub(r"\{\\rm ([A-Za-z]+)\}",r"{\\mathrm{\1}}",s)
s=re.sub(r"\\tag\{([^}]*)\}",r"\\qquad\\qquad\\text{(\1)}",s)
t=pypandoc.convert_text(s,"typst",format="markdown-implicit_figures+pipe_tables+tex_math_dollars",extra_args=["--wrap=none"])
t=re.sub(r"\bparallel\b","dbar",t)            # norm and modulus bars without relation spacing
t=re.sub(r"(?<!\[)\\\|(?!\])"," vbar ",t); t=re.sub(r"\$ vbar ","$vbar ",t); t=re.sub(r" vbar \$"," vbar$",t); t=re.sub(r"(?<=\$) +(?=vbar[^$]*[^ $]\$)","",t)
t=re.sub(r'\\?\((A|C)\$""_(O|D|\(tilde\(D\)\))\$\)',r'#box[(\1$""_\2$)];',t)   # no line break inside these labels
pre='''#set page(paper: "a4", margin: (x: 2.1cm, y: 2.2cm), numbering: "1")
#set text(font: "New Computer Modern", size: 10pt)
#set par(justify: true)
#show heading.where(level: 1): set text(size: 15pt)
#show heading.where(level: 2): set text(size: 13pt)
#show heading.where(level: 3): set text(size: 11pt)
#set table(stroke: 0.4pt + gray, inset: 4pt)
#show table: set text(size: 8.5pt)
#show table: set par(justify: false)
#show figure: set block(breakable: true)
#let sect = sym.inter
#let dbar = math.class("normal", "∥")
#let vbar = math.class("normal", "|")
#let horizontalrule = line(length: 100%, stroke: 0.5pt)
#show link: set text(fill: rgb("#1a4f9c"))
'''
ty=os.path.join(wd,"_tmp.typ"); open(ty,"w",encoding="utf8").write(pre+t)
typst.compile(ty,output=out); print("ok",out,os.path.getsize(out)); os.remove(ty)
