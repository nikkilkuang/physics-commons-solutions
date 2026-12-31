import sys,re,html
for f in sys.argv[1:]:
    s=open(f,encoding='utf8').read()
    g=lambda p:[html.unescape(re.sub(r'<[^>]+>',' ',x)).strip() for x in re.findall(p,s,re.S)]
    print('=====',f)
    print('TITLE',g(r'<h1 class="title mathjax">(.*?)</h1>'))
    print('AUTH',g(r'<div class="authors">(.*?)</div>'))
    print('DATE',g(r'<div class="dateline">(.*?)</div>'))
    print('ABS',g(r'<blockquote class="abstract mathjax">(.*?)</blockquote>'))
    print('COMM',g(r'<td class="tablecell comments mathjax">(.*?)</td>'))
    print('HIST',g(r'<div class="submission-history">(.*?)</div>'))
