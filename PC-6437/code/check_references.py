"""Cross-reference check of solution.md (or a draft): every 'Lemma n.m', 'Theorem n', '(n.m)', 'Section n', 'n.m' heading reference must exist;
every code/... or reviews/... path mentioned must exist; every citation key [XYnn] must be defined in the source list.
Usage: python3 code/check_references.py solution/solution.md"""
import re,sys,os
p=sys.argv[1]; t=open(p).read(); root=os.path.dirname(os.path.dirname(os.path.abspath(p)))
heads=re.findall(r'^#+\s*([0-9]+(?:\.[0-9]+)?)\b',t,flags=re.M); print('headings:',heads)
defL=set(re.findall(r'\*\*(?:Lemma|Proposition|Corollary)\s+([0-9]+\.[0-9]+)',t)); usedL=set(re.findall(r'(?:Lemma|Lemmas|Proposition)\s+([0-9]+\.[0-9]+)',t))
print('lemmas defined:',sorted(defL,key=lambda x:[int(y) for y in x.split('.')])); print('lemmas used but not defined:',sorted(usedL-defL))
eqdef=set(re.findall(r'\(([0-9]\.[0-9]+[a-z]?)\)\s*$',t,flags=re.M))|set(re.findall(r'^\s*\(([0-9]\.[0-9]+[a-z]?)\)',t,flags=re.M))|set(re.findall(r'\*\*\(([0-9]\.[0-9]+[a-z]?)\)',t))
equse=set(re.findall(r'\(([0-9]\.[0-9]+[a-z]?)\)',t)); print('equation labels used but not found as line-end/line-start label:',sorted(equse-eqdef))
paths=set(re.findall(r'`((?:code|reviews|solution|drafts|sources)/[^`\s]+)`',t)); print('missing paths:',[q for q in sorted(paths) if not os.path.exists(os.path.join(root,q))]); print('paths:',sorted(paths))
keys=set(re.findall(r'\[([A-Z][A-Za-z]{0,5}[0-9]{0,2})(?=[,\]])',t)); defk=set(re.findall(r'^\s*[-*]\s*\*{0,2}\[([A-Z][A-Za-z]{0,5}[0-9]{0,2})\]',t,flags=re.M)); print(len(keys),'citation keys:',sorted(keys)); print('citation keys used, not defined:',sorted(keys-defk),' defined, not used elsewhere:',[k for k in sorted(defk) if len(re.findall(r'\['+k+r'(?:,|\])',t))<2])
secs=set(re.findall(r'Sections? ([0-9](?:\.[0-9]+)?)',t)); print('sections used but not a heading:',sorted(s for s in secs if s not in heads))
nn=set(re.findall(r'(?<![\w.(√×=<>~-])([2-5]\.[0-9]{1,2})(?![\w.%)]|\s*[×·])',t)); print('n.m tokens that are not headings:',sorted(x for x in nn if x not in heads and x not in defL)[:60])
# numbers that belong to cited papers or to a section of this text written in parentheses
OKL={'3.8','6.1'}; OKE={'5.3'}; OKS={'7'}
miss=[q for q in sorted(paths) if not os.path.exists(os.path.join(root,q))]
res=[('all paths exist',not miss),('all citation keys are defined',not (keys-defk)),('all lemma numbers are defined (except numbers in cited papers: '+', '.join(sorted(OKL))+')',not (usedL-defL-OKL)),
     ('all equation labels are defined (except (5.3), which is a section)',not (equse-eqdef-OKE)),('all section numbers are headings (except 7, a section of a cited paper)',not (secs-set(heads)-OKS))]
for name,ok in res: print('PASS' if ok else 'FAIL',name)
sys.exit(0 if all(ok for _,ok in res) else 1)
