# prints the text around a word in an html file (untrusted data, read only): python3 -I grep_html.py FILE WORD [WIDTH]
import sys,re,html
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
s=re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',s); s=html.unescape(re.sub(r'<[^>]+>',' ',s)); s=re.sub(r'\s+',' ',s)
w=int(sys.argv[3]) if len(sys.argv)>3 else 500
print('length of text:',len(s))
last=-10**9
for m in re.finditer(sys.argv[2],s,flags=re.I):
    if m.start()-last<w: continue
    last=m.start(); print('---',m.start(),':',s[max(0,m.start()-w):m.end()+w])
