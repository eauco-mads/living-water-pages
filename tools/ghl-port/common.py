import re
ROOT='/Users/maddiegalloway/living-water-pages/h2eau/'
LIVE='/private/tmp/claude-501/s/148488046041/scratchpad/live/'
CAL='https://calendar.app.google/dQDghh8oNdiUKoUd8'
SHOP='https://maddiegalloway.buysite.cc'
NAV=[('Start Here','index.html'),("Check Your Water",'whats-in-my-tap/index.html'),
     ('Learn','learn/index.html'),('Business','business.html')]
def nav(p,cur):
    return '<nav class="nav">\n'+'\n'.join('      <a href="%s%s"%s>%s</a>'%(p,u,' aria-current="page"' if n==cur else '',n) for n,u in NAV)+'\n      <a class="nav-cta" href="%s" target="_blank" rel="noopener">Talk with me</a>\n    </nav>'%CAL
def header(p,cur):
    return '''<header class="site-head">
  <div class="wrap">
    <a class="brand" href="%sindex.html"><img src="%simg/logo.png" alt="">H2Eau</a>
    <button class="menu-btn" onclick="document.querySelector('.nav').classList.toggle('open')">Menu</button>
    %s
  </div>
</header>'''%(p,p,nav(p,cur))
def footlinks(p):
    L=[("What's In My Tap",'whats-in-my-tap/index.html'),('Water Calculator','calculator/index.html'),('Learn','learn/index.html'),('Science, Simplified','learn/science-simplified.html'),('Guided Walk','learn/walk.html'),('Topics','learn/topics.html'),('Your Water','water.html'),('Healthier Home','home.html'),('Uses (for owners)','uses/index.html'),('Business','business.html'),('Earn With It','earn.html')]
    return ''.join('<a href="%s%s">%s</a>'%(p,u,n) for n,u in L)+'\n        <a href="%s" target="_blank" rel="noopener">Shop</a><a href="https://ig.me/m/h2eau.co" target="_blank" rel="noopener">Message me</a>\n        <a href="mailto:maddie@elevatealign.com">Email</a>'%SHOP
def footer(p):
    return '''<footer class="site-foot">
  <div class="wrap">
    <div class="foot-top">
      <a class="brand" href="%sindex.html"><img src="%simg/logo.png" alt="">H2Eau</a>
      <div class="foot-links">
        %s
      </div>
    </div>
    <p class="disclaim">These statements have not been evaluated by the FDA. Products and information on this site are not intended to diagnose, treat, cure, or prevent any disease. This site is for education only and isn't medical advice. Talk to your healthcare provider about your own health. Results and experiences are individual.<br><br>Maddie Galloway / ElevateAlign is an independent distributor of Enagic USA, Inc. and is not employed by or acting on behalf of Enagic USA, Inc. © 2026 Eau Co · Elevate. Align. Unlock.</p>
  </div>
</footer>'''%(p,p,footlinks(p))
GHL_RESET='''<style>
.ghl{font-family:'Lato',Helvetica,sans-serif;font-size:16px;line-height:normal;color:#1a3a3a;background:#fff}
:where(.ghl) :is(h1,h2,h3,h4,h5,h6,p,a,section,nav,header,footer,main,details,summary,img,video,iframe,ul,ol,li,em,strong,b,button,input,select,textarea,label,blockquote,figure,figcaption,sup,sub,small,table,th,td,hr,span){all:revert;box-sizing:border-box}
:where(.ghl) :is(img,video,iframe){max-width:100%}
:where(.ghl) summary::after{content:none}
:where(.ghl) *{box-sizing:border-box}
.site-head .nav a{padding:9px 11px}
</style>'''
def head(p,title,desc,extra=''):
    return '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:image" content="https://eauco-mads.github.io/living-water-pages/h2eau/img/logo.png">
<link rel="icon" href="%simg/favicon.png">
<link rel="apple-touch-icon" href="%simg/apple-touch-icon.png">
<meta name="theme-color" content="#066664">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500&family=Lato:ital,wght@0,300;0,400;0,700;0,900;1,300;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%sstyles.css">
<link rel="stylesheet" href="%sicons.css">
%s
</head>
<body>
'''%(title,desc,title,desc,p,p,p,p,extra)
def strip_wrapper(block):
    i=block.index('>')+1; j=block.rindex('</div>'); return block[i:j]
def rep(s,a,b,count=1):
    n=s.count(a)
    assert n>=1, 'missing: '+a[:80]
    if count==1: assert n==1,'multiple(%d): %s'%(n,a[:80])
    return s.replace(a,b)
def cut(s,a,b):
    """remove from marker a up to (not including) marker b"""
    i=s.index(a); j=s.index(b,i); return s[:i]+s[j:]
def subform(interest,btn='Notify me',dark=False):
    c='#fff' if dark else '#1a3a3a'
    return ('<form class="sub-form" data-interest="%s" style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin:0">'
      '<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">'
      '<input type="email" required placeholder="Your email" aria-label="Your email" autocomplete="email" style="flex:1;min-width:200px;padding:13px 16px;border:2px solid #cde8e8;border-radius:100px;font:15px Lato,Helvetica,sans-serif;color:#1a3a3a">'
      '<button type="submit" style="background:#FDBB89;color:#066664;border:none;border-radius:100px;padding:13px 24px;font:700 15px Lato,Helvetica,sans-serif;cursor:pointer">%s</button></form>'
      '<p class="sub-done" style="display:none;margin:12px 0 0;font-weight:700;color:%s;text-align:center">You\'re on the list. Thank you for being here.</p>')%(interest,btn,'#B1E9E8' if dark else '#066664')
