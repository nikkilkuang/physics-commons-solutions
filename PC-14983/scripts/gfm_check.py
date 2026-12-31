"""Render solution.md, README.md, OVERVIEW.md with GitHub's Markdown engine (cmark-gfm) and look for formula characters that were read as markup."""
import re,html,cmarkgfm
from cmarkgfm.cmark import Options
for f in ('solution/solution.md','README.md','solution/OVERVIEW.md','reviews/SUMMARY.md'):
    s=open(f,encoding='utf-8').read(); h=cmarkgfm.github_flavored_markdown_to_html(s)
    t=html.unescape(re.sub(r'<[^>]+>','',h)); src=re.sub(r'!\[[^\]]*\]\([^)]*\)','',s)
    em=re.findall(r'<em>(.*?)</em>',h,re.S); st=re.findall(r'<strong>(.*?)</strong>',h,re.S); dele=re.findall(r'<del>.*?</del>',h,re.S)
    print(f.split('/')[-1],'| underscores source/rendered',src.count('_'),t.count('_'),'| <del>:',len(dele),'| tables',h.count('<table>'),'| links',h.count('<a href'),'| images',h.count('<img'))
    sus=[e for e in em+st if re.search(r'[_^]|^\W|\W$',re.sub(r'<[^>]+>','',html.unescape(e))) and not re.search(r'[.):\'"?]$',html.unescape(re.sub(r'<[^>]+>','',e)))]
    print('   emphasised passages that contain formula characters or start/end with punctuation:',[html.unescape(re.sub(r'<[^>]+>','',x))[:90] for x in sus][:20])
