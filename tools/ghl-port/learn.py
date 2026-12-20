from common import *
import emo,os
P='../'
h=open('hcw-orig.html').read()
w=open(ROOT+'learn/walk.html').read()
def sl(s,a,b,start=0):
    i=s.index(a,start); j=s.index(b,i); return s[i:j]
def after_id(s,cid): i=s.index('id="%s"'%cid); return s.index('</section>',i)+len('</section>')
# ---------- widgets from the walk ----------
c=lambda cid: w[w.index('id="%s"'%cid):]
W={}
W['body']=sl(c('c1'),'<div class="panel" style="margin-top:26px">','<p class="lead" style="margin-top:26px">It')
W['pill']=sl(c('c2'),'<div class="pillars">','<div class="piece">')
W['fr']=sl(c('c3'),'<div class="two">','<div class="piece">')
W['scale']=sl(c('c4'),'<div class="scale-wrap"','<p class="lead" style="margin-top:22px">Over time')
W['h2']=sl(c('c5'),'<div class="two">','<div class="facts">')
W['orp']=sl(c('c6'),'<div class="ox">','<div class="piece">')
W['pipe']=sl(c('c7'),'<div class="panel" style="margin-top:26px">','<div class="piece">')
W['cmp']=sl(c('c8'),'<div class="tabs"','<div class="piece">')
W['story']=sl(c('connect'),'<div class="story" id="story">','<p class="collected"').replace('class="sstep"','class="sstep on"')
def ix(kind,kicker,title,lead,body):
    return '\n<section class="ix %s"><div class="wrap"><p class="ix-k"><svg class="ico"><use href="#i-tap"/></svg> %s</p><h2>%s</h2>%s%s</div></section>\n'%(kind,kicker,title,('<p class="lead">%s</p>'%lead) if lead else '',body)
INS=[
 ('ch2',ix('mist','Try it yourself','You are mostly <em class="soft">water.</em>','Hover over (or tap) a part of the body and watch the drop fill.',W['body'])),
 ('HYD',ix('','Try it yourself','The two things your health depends on most.','Your body can only use what it can <b>absorb</b>, and it works best when its cells can <b>communicate</b>. Water plays a crucial role in both. Tap each one, then compare a healthy cell with an inflamed one.',W['pill'])),
 ('ch4',ix('','Try it yourself','Tip the balance.','On one side, free radicals. On the other, antioxidants. Tap the things in your life on each side and watch what happens.',W['scale'])),
 ('ch5',ix('deep','Try it yourself','Watch a free radical steal.','Play it out step by step.',W['fr'])),
 ('ch6',ix('mist','Try it yourself','From water to <em class="soft">neutralized.</em>','Water already has hydrogen in it, the H in H₂O, but it is locked onto oxygen. Tap through what changes.',W['h2'])+
        ix('','Try it yourself','Oxidation takes. <em class="soft">Reduction gives.</em>','<b>ORP stands for oxidation reduction potential.</b> It is a simple reading, in millivolts (mV), that tells you whether a liquid leans toward taking electrons or giving them.',W['orp'])),
 ('ch8',ix('deep','The big picture','The whole story, in five steps.','',W['story'])),
 ('GEN',ix('alt','Try it yourself','How it is made, and how your options compare.','No tablets, no additives. Just clean water and electricity. Tap each step, then compare every option side by side.',W['pipe']+W['cmp'])),
]
s=h.replace('#hcw','.hcw').replace('<main id="hcw">','<main class="hcw">')
# anchor for the healthy vs cancer cell section
k=s.index('A healthy cell vs a cancer cell'); k=s.rindex('<section',0,k); s=s[:k]+'<section id="cells-compare"'+s[k+len('<section'):]
pos={}
pos['HYD']=s.index('</section>',s.index('Drinking water and being <em'))+len('</section>')
pos['GEN']=s.index('</section>',s.index('You cannot change your genetics'))+len('</section>')
for cid,html in sorted(INS,key=lambda x:-(pos[x[0]] if x[0] in pos else after_id(s,x[0]))):
    p=pos[cid] if cid in pos else after_id(s,cid)
    s=s[:p]+'\n</main>'+html+'<main class="hcw">\n'+s[p:]
# short-version strip under the hero
hero_end=s.index('</section>',s.index('<section class="hero" id="top">'))+len('</section>')
STRIP='''\n</main>
<section class="ix-strip"><div class="wrap"><span>Short on time?</span><a href="science-simplified.html">The science, simplified (5 minutes) <svg class="ico"><use href="#i-arrow"/></svg></a><a href="walk.html">The 10-minute guided walk <svg class="ico"><use href="#i-arrow"/></svg></a></div></section>
<main class="hcw">\n'''
s=s[:hero_end]+STRIP+s[hero_end:]
# closing CTA: point to the new free tools
s=rep(s,'<a class="btn-primary" href="../water.html">Explore your water</a>','<a class="btn-primary" href="../whats-in-my-tap/index.html">See what\'s in your tap</a>')
s=rep(s,'<a class="btn-secondary" href="index.html">Research by topic</a>','<a class="btn-secondary" href="../uses/index.html">Explore the uses</a>')
s=rep(s,"<button onclick=\"location.href='../water.html'\"","<button onclick=\"location.href='../whats-in-my-tap/index.html'\"")
s=rep(s,'>Explore your water →</button>','>See what\'s in your water →</button>')
s=s.replace('<a href="../home.html" style="background:#fff;border:1.5px solid #b0dcdc;color:#066664;font-size:13px;font-weight:700;padding:9px 16px;border-radius:100px;text-decoration:none;">Planet</a>','<a href="planet.html" style="background:#fff;border:1.5px solid #b0dcdc;color:#066664;font-size:13px;font-weight:700;padding:9px 16px;border-radius:100px;text-decoration:none;">Planet</a>')
# save + subscribe box from the old Learn page
li=open('learn-index-orig.html').read()
SUB=li[li.index('<section class="band-mist" id="subscribe">'):]; SUB=SUB[:SUB.index('</section>')+len('</section>')]
s=s.replace('\n<footer class="site-foot">',SUB+'\n<footer class="site-foot">',1)
# head: title + walk styles + sprite + scripts
wcss=re.search(r'<style>(.*?)</style>',w,re.S).group(1)
wcss=wcss.replace('.ch.','.ix.').replace('.ch{','.ix{')
IXCSS='''<link rel="stylesheet" href="../journey.css"><style>'''+wcss+'''
.ix{padding:64px 0;background:#fff}.ix.mist{background:var(--mist)}.ix.alt{background:var(--paper)}
.ix .wrap{max-width:1100px}
.ix-k{display:inline-flex;align-items:center;gap:8px;font-size:.74rem;font-weight:900;letter-spacing:.2em;text-transform:uppercase;color:var(--sea);margin-bottom:10px}
.ix.deep .ix-k{color:var(--aqua)}
.ix.deep{background:var(--deep);color:#fff}.ix.deep h2,.ix.deep h3{color:#fff}.ix.deep .lead{color:rgba(255,255,255,.8)}
.ix.deep .sstep p{color:#fff}
.ix .opt-card a{color:var(--teal);font-weight:700}
.ix-strip{padding:16px 0;background:var(--paper);border-bottom:1px solid var(--line)}
.ix-strip .wrap{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:center;font-size:.95rem}
.ix-strip span{color:var(--muted);font-weight:700}
.ix-strip a{display:inline-flex;align-items:center;gap:6px;font-weight:900;text-decoration:none;color:var(--teal);background:#fff;border:1.5px solid var(--line);padding:8px 16px;border-radius:999px}
.ix-strip a:hover{border-color:var(--sea)}
</style>
<script src="save.js" defer></script><script src="../bodymap.js" defer></script>'''
s=s.replace('<link rel="stylesheet" href="../styles.css">','<link rel="stylesheet" href="../styles.css">\n<link rel="stylesheet" href="../icons.css">\n'+IXCSS,1)
s=re.sub(r'<title>.*?</title>','<title>Learn · How Cells Work · H2Eau</title>',s,1)
s=s.replace('<link rel="manifest"','<link rel="manifest"')
if 'manifest.json' not in s: s=s.replace('<link rel="icon"','<link rel="manifest" href="manifest.json">\n<link rel="icon"',1)
sprite=w[w.index('<svg width="0" height="0"'):]; sprite=sprite[:sprite.index('</svg>')+6]
s=s.replace('<body>\n','<body>\n'+sprite+'\n',1)
js=re.search(r'<script>\n\(function\(\)\{(.*?)\n\}\)\(\);\n</script>',w,re.S).group(1)
js=js[:js.index('/* progress rail + story */')]
s=s.replace('\n</body>','\n<script>\n(function(){'+js+'\n})();\n</script>\n</body>',1)
open(ROOT+'learn/index.html','w').write(s)
print('learn',len(s),'emoji',emo.left(s))
# old pages kept, not lost
open(ROOT+'learn/topics.html','w').write(open('learn-index-orig.html').read())
open(ROOT+'learn/how-cells-work.html','w').write('<!doctype html><meta charset="utf-8"><title>How Cells Work · H2Eau</title><meta http-equiv="refresh" content="0; url=index.html"><link rel="canonical" href="index.html"><p>This page moved to <a href="index.html">Learn: How Cells Work</a>.</p>')
