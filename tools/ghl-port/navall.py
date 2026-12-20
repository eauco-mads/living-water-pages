from common import *
import glob,os
CUR={'index.html':'Start Here','business.html':'For Business','earn.html':'Earn With It','uses/index.html':'Uses','calculator/index.html':'Water Calculator','whats-in-my-tap/index.html':"What's In My Tap"}
for f in sorted(glob.glob(ROOT+'*.html')+glob.glob(ROOT+'*/*.html')):
    rel=f[len(ROOT):]
    s=open(f).read()
    if 'class="site-head"' not in s: print('skip',rel); continue
    p='../' if '/' in rel else ''
    cur=CUR.get(rel,'Learn' if rel.startswith('learn/') else '')
    s2=re.sub(r'<nav class="nav">.*?</nav>',nav(p,cur),s,count=1,flags=re.S)
    s2=re.sub(r'(<div class="foot-links">).*?(</div>)',lambda m:m.group(1)+'\n        '+footlinks(p)+'\n      '+m.group(2),s2,count=1,flags=re.S)
    if 'icons.css' not in s2: s2=s2.replace('styles.css">','styles.css">\n<link rel="stylesheet" href="%sicons.css">'%p,1)
    if '.site-head .nav a{padding:9px 11px}' not in s2: s2=s2.replace('</head>','<style>.site-head .nav a{padding:9px 11px}</style>\n</head>',1)
    if s2!=s: open(f,'w').write(s2); print('updated',rel,cur)
