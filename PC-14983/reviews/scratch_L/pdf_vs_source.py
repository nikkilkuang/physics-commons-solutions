# compares the word sequence of the delivered PDF with the raw source v9 (words of >=3 letters, and numbers)
import re, unicodedata, difflib, sys
import pymupdf
src=open('reviews/v9/solution_v9.md',encoding='utf-8').read()
doc=pymupdf.open('solution/solution.pdf')
pages=[p.get_text() for p in doc]
txt='\n'.join(pages)
def norm(s):
    s=s.replace('\u00ad','')
    s=re.sub(r'-\n(?=[a-z])','',s)       # hyphenation at line ends (approximate)
    s=unicodedata.normalize('NFKD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    return s
def words(s):
    return re.findall(r'[A-Za-z]{3,}',s)
s1=norm(re.sub(r'https?://\S+','',src)); s2=norm(re.sub(r'https?://\S+','',txt))
w1=words(s1); w2=words(s2)
print('pages',len(pages),'words source',len(w1),'words pdf',len(w2))
sm=difflib.SequenceMatcher(None,w1,w2,autojunk=False)
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag!='equal':
        n+=1
        if n<=int(sys.argv[1]) :
            print(tag,'| source:',' '.join(w1[max(0,i1-2):i2+1])[:160],'| pdf:',' '.join(w2[max(0,j1-2):j2+1])[:160])
print('differences',n)
