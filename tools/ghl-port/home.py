from common import *
import emo
s=strip_wrapper(open(LIVE+'home-main.html').read())
# GHL nav + mobile menu -> replaced by site header
s=cut(s,'<!-- ══ NAV ══ -->','<!-- ══ QUIZ MODAL ══ -->')
# quiz + hub modals (GHL widgets)
s=cut(s,'<!-- ══ QUIZ MODAL ══ -->','<!-- ══ BOOK MODAL ══ -->')
# booking modal: GHL calendar -> Google appointment link
s=rep(s,'Payment plans &amp; financing questions welcome','Zero down &amp; financing questions welcome')
s=rep(s,"Not sure if this fits your budget? That's exactly what this call is for. Payment plans available.","Not sure if this fits your budget? That's exactly what this call is for. Let's chat about zero down if that's something you're looking for, or I'll help you with different financing options.")
s=rep(s,'<iframe src="https://api.leadconnectorhq.com/widget/booking/IEtLeJcU0wKb3SXtJN80" style="width:100%;min-height:580px;border:none;border-radius:12px;" scrolling="no"></iframe>',
 '<div style="text-align:center;padding:22px 16px 10px;font-family:\'Lato\',Helvetica,sans-serif;"><p style="color:rgba(255,255,255,.85);font-size:14px;line-height:1.6;margin:0 0 18px;">A relaxed, free 30-minute call. Pick any open time that works for you.</p><a href="%s" target="_blank" rel="noopener" class="eau-btn-primary" style="font-size:15px;">See open times →</a></div>'%CAL)
# documentary modal + section 12: GHL form -> our signup (Google Sheet)
docform='<div style="padding:6px 16px 8px;">'+subform('Water film / documentary','Notify me',dark=True)+'</div>'
i=s.index('<!-- ══ DOCUMENTARY MODAL ══ -->'); j=s.index('<iframe src="https://api.leadconnectorhq.com/widget/form/EYhWpD7R61NZ3ib8Xga4"',i); k=s.index('</iframe>',j)+9
s=s[:j]+docform+s[k:]
j=s.index('<iframe src="https://api.leadconnectorhq.com/widget/form/EYhWpD7R61NZ3ib8Xga4"'); k=s.index('</iframe>',j)+9
s=s[:j]+subform('Water film / documentary','Notify me')+s[k:]
# hero
s=rep(s,'<button onclick="openQuiz()" class="eau-btn-primary" style="font-size:16px;padding:16px 32px;">Find your path — take the 2 min quiz →</button>',
 '<a href="whats-in-my-tap/index.html" class="eau-btn-primary" style="font-size:16px;padding:16px 32px;">Find out what\'s in your water →</a>')
s=rep(s,'margin:0 0 14px;">7 questions · free · no email required to start</p>','margin:0 0 14px;">Free · by zip code · no email required</p>')
s=rep(s,'<a href="https://healingh2eau.co" target="_blank" rel="noopener" style="background:transparent;color:rgba(177,233,232,.65);','<a href="learn/index.html" style="background:transparent;color:rgba(177,233,232,.65);')
s=rep(s,'Ready to take the full dive? Register for Water Hub →','Ready to take the full dive? Learn how your cells work →')
# start-here video slot (hidden until START_VIDEO is set)
s=rep(s,'<!-- ══════════════════════════════════\n  S2 — STATS BAR','''<div id="startVid" style="display:none;background:#1a2240;padding:8px 24px 56px;text-align:center;font-family:'Lato',Helvetica,sans-serif;"><div style="max-width:760px;margin:0 auto;"><p style="font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#FDBB89;margin:0 0 14px;">Start here · 2 minutes</p><div id="startVidFrame" style="position:relative;padding-top:56.25%;border-radius:16px;overflow:hidden;background:#000;"></div></div></div>
<!-- ══════════════════════════════════
  S2 — STATS BAR''')
# documentary banner: becomes "Watch now" when FILM_URL is set
s=rep(s,"""<button onclick="document.getElementById('eauDocModal').style.display='flex';document.body.style.overflow='hidden';" style="background:rgba(253,187,137,.15)""","""<button id="docBtn" onclick="docClick()" style="background:rgba(253,187,137,.15)""")
s=rep(s,'>Documentary — dropping soon</span>','><span id="docKicker">Documentary — dropping soon</span></span>')
# film modal
s=rep(s,'<!-- ══ DOCUMENTARY MODAL ══ -->','''<div id="eauFilmModal" style="display:none;position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(26,34,64,.93);z-index:99999;justify-content:center;align-items:center;padding:20px;box-sizing:border-box;"><div style="width:100%;max-width:900px;"><div style="text-align:right;margin-bottom:8px;"><button onclick="closeFilm()" style="background:rgba(255,255,255,.18);border:none;color:#fff;font-size:22px;font-weight:700;width:36px;height:36px;border-radius:50%;cursor:pointer;line-height:1;">×</button></div><div id="filmFrame" style="position:relative;padding-top:56.25%;border-radius:16px;overflow:hidden;background:#000;"></div></div></div>
<!-- ══ DOCUMENTARY MODAL ══ -->''')
# bridge + tools
s=rep(s,'<a href="https://stopdrinkingacid.com/whats-in-my-water" class="eau-btn-teal" style="display:block;text-align:center;">Look up my water →</a>','<a href="whats-in-my-tap/index.html" class="eau-btn-teal" style="display:block;text-align:center;">Look up my water →</a>')
s=rep(s,'<a href="https://stopdrinkingacid.com/whats-in-my-water" class="eau-btn-teal" style="display:block;text-align:center;">Run the calculation →</a>','<a href="calculator/index.html" class="eau-btn-teal" style="display:block;text-align:center;">Run the calculation →</a>')
# branches
s=rep(s,'<button onclick="openQuiz()" class="eau-btn-primary" style="font-size:15px;">Not sure which is yours? Take the quiz →</button>','<button onclick="openBook()" class="eau-btn-primary" style="font-size:15px;">Not sure which is yours? Let\'s talk it through →</button>')
s=rep(s,'margin:10px 0 0;">7 questions · free · no email required to start</p>','margin:10px 0 0;">Free 30-minute call · no pressure</p>')
# final CTA steps
s=rep(s,'margin-bottom:4px;">Take the quiz — find your branch</div>','margin-bottom:4px;">Understand what your water is doing inside you</div>')
s=rep(s,'7 questions about your health and goals. We route you to the right branch and personalise everything from there.','The free, plain-language guide to your cells, with interactive pieces you can tap through. No account needed.')
s=rep(s,'<button onclick="openQuiz()" class="eau-btn-primary" style="font-size:13px;padding:10px 22px;">Take the 2-min quiz →</button>','<a href="learn/index.html" class="eau-btn-primary" style="font-size:13px;padding:10px 22px;">Learn how your cells work →</a>')
s=rep(s,'<a href="https://stopdrinkingacid.com/whats-in-my-water" class="eau-btn-outline"','<a href="calculator/index.html" class="eau-btn-outline"')
s=rep(s,'margin-bottom:4px;">Go deeper in the Water Hub</div>','margin-bottom:4px;">See everything your water can do</div>')
s=rep(s,"Free account. Full science, machine recommendations, branch protocols and Maddie's documentary — all in one place.",'The H2Eau Guide: every water type and every use, from drinking and cooking to skin, beauty, cleaning and garden.')
s=rep(s,'<a href="https://healingh2eau.co" target="_blank" rel="noopener" class="eau-btn-teal" style="font-size:13px;padding:10px 20px;">Register for Water Hub →</a>','<a href="uses/index.html" class="eau-btn-teal" style="font-size:13px;padding:10px 20px;">Explore the uses →</a>')
s=rep(s,'Go straight to checkout, or book a free call with Maddie first. Payment plans and financial assistance available — we can make it work for almost any budget. No pressure.',"Go straight to checkout, or book a free call with Maddie first. Let's chat about zero down if that's something you're looking for, or I'll help you with different financing options. No pressure.")
s=rep(s,'<button onclick="openQuiz()" class="eau-btn-primary" style="font-size:13px;padding:10px 22px;">Take the quiz — get your personalised recommendation →</button>',
 '<button onclick="openBook()" class="eau-btn-primary" style="font-size:13px;padding:10px 22px;">Book a free call with Maddie →</button><a href="%s" target="_blank" rel="noopener" class="eau-btn-outline" style="font-size:13px;padding:10px 20px;color:#B1E9E8;border-color:rgba(177,233,232,.4);">Go to checkout →</a>'%SHOP)
i=s.index('<strong style="color:rgba(255,255,255,.8);">Want to talk it through?</strong>'); j=s.index('</p>',i)
s=s[:i]+'<strong style="color:rgba(255,255,255,.8);">Want to talk it through?</strong> Book a free call and we\'ll go over your specific situation, your water and your budget. No pitch, just answers.'+s[j:]
s=rep(s,'Quiz first → personalised report → book a call if you want one · no obligation','Free call · no obligation · on your timeline')
# quiz CTA section: kept for later, not shown
i=s.index('<!-- ══════════════════════════════════════════════\n     SECTION 11'); j=s.index('<!-- ══════════════════════════════════════════════\n     SECTION 12')
s=s[:i]+'<template data-later="quiz">\n'+s[i:j]+'</template>\n'+s[j:]
# footer + global links
s=s.replace('https://assets.cdn.filesafe.space/UoEoLVrsEQizsJhdQmGX/media/69e515c938381eafa8961806.png','img/eauco-hub-logo.png')
s=rep(s,'<a href="https://members.eaucohub.com" style="color:rgba(177,233,232,.5);font-size:12px;text-decoration:none;">Member Login</a>','<a href="uses/index.html" style="color:rgba(177,233,232,.5);font-size:12px;text-decoration:none;">Uses</a>')
s=rep(s,'<a href="https://healingh2eau.co" target="_blank" rel="noopener" style="color:rgba(177,233,232,.5);font-size:12px;text-decoration:none;">Register for Water Hub</a>','<a href="%s" target="_blank" rel="noopener" style="color:rgba(177,233,232,.5);font-size:12px;text-decoration:none;">Shop</a>'%SHOP)
LM={'https://stopdrinkingacid.com/how-cells-work':'learn/index.html','https://stopdrinkingacid.com/whats-in-my-water':'whats-in-my-tap/index.html',
 'https://stopdrinkingacid.com/uses':'uses/index.html','https://stopdrinkingacid.com/and-heal':'index.html',
 'https://stopdrinkingacid.com/cancer-healing-help':'learn/index.html#cells-compare','https://stopdrinkingacid.com/planet':'learn/planet.html'}
for b in ['athletes','energy','fertility','gut-skin','inflammation']: LM['https://stopdrinkingacid.com/'+b]='learn/%s.html'%b
for a,b in LM.items(): s=s.replace('"'+a+'"','"'+b+'"')
# cost calculator footer link
s=s.replace('<a href="whats-in-my-tap/index.html" style="color:rgba(177,233,232,.5);font-size:12px;text-decoration:none;">Cost Calculator</a>','<a href="calculator/index.html" style="color:rgba(177,233,232,.5);font-size:12px;text-decoration:none;">Cost Calculator</a>')
s=rep(s,'This site is not a part of the Facebook website','Maddie Galloway / ElevateAlign is an independent distributor of Enagic USA, Inc. and is not employed by or acting on behalf of Enagic USA, Inc. This site is not a part of the Facebook website')
assert 'leadconnector' not in s.split('<template')[0] and 'healingh2eau.co' not in s and 'members.eaucohub' not in s and 'stopdrinkingacid.com/' not in s.replace('<template','').split('</template>')[-1] , 'GHL leftovers'
s=emo.sweep(s)
SCRIPT='''<script>
/* ===== Paste video links here when they're ready (YouTube, Vimeo or .mp4). Until then they stay hidden. ===== */
var START_VIDEO = '';  // the 2-minute "how to use this site" video
var FILM_URL    = '';  // the water film / documentary
function embed(u){var yt=u.match(/(?:youtu\\.be\\/|v=|shorts\\/|embed\\/)([\\w-]{11})/),vm=u.match(/vimeo\\.com\\/(?:video\\/)?(\\d+)/),st='position:absolute;inset:0;width:100%;height:100%;border:0';
  if(yt)return '<iframe src="https://www.youtube.com/embed/'+yt[1]+'?rel=0" style="'+st+'" allow="fullscreen; picture-in-picture" allowfullscreen></iframe>';
  if(vm)return '<iframe src="https://player.vimeo.com/video/'+vm[1]+'" style="'+st+'" allow="fullscreen; picture-in-picture" allowfullscreen></iframe>';
  return '<video controls playsinline preload="metadata" src="'+u+'" style="'+st+'"></video>';}
function docClick(){if(FILM_URL){document.getElementById('filmFrame').innerHTML=embed(FILM_URL);document.getElementById('eauFilmModal').style.display='flex';document.body.style.overflow='hidden';}else{document.getElementById('eauDocModal').style.display='flex';document.body.style.overflow='hidden';}}
function closeFilm(){document.getElementById('eauFilmModal').style.display='none';document.getElementById('filmFrame').innerHTML='';document.body.style.overflow='';}
document.addEventListener('DOMContentLoaded',function(){
  if(START_VIDEO){document.getElementById('startVidFrame').innerHTML=embed(START_VIDEO);document.getElementById('startVid').style.display='block';}
  if(FILM_URL){document.getElementById('docKicker').textContent='The water film · now playing';document.getElementById('docBtn').textContent='Watch now →';}
  var wl=document.getElementById('wl');function closeWl(){wl.classList.remove('show');try{localStorage.setItem('h2eau_welcomed','1')}catch(e){}}
  var seen=null;try{seen=localStorage.getItem('h2eau_welcomed')}catch(e){}
  if(!seen&&!location.hash)setTimeout(function(){wl.classList.add('show')},700);
  document.getElementById('wlX').onclick=closeWl;document.getElementById('wlGo').onclick=closeWl;
  wl.addEventListener('click',function(e){if(e.target===wl)closeWl()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeWl();closeFilm();}});
});
</script>'''
POP='''<div class="wl" id="wl" role="dialog" aria-modal="true" aria-labelledby="wlTitle">
  <div class="wl-card">
    <button class="wl-x" id="wlX" aria-label="Close">&times;</button>
    <svg class="wl-art" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="56" fill="#E6F4F3"/><path d="M60 22c17 21 30 37 30 54a30 30 0 0 1-60 0c0-17 13-33 30-54z" fill="#50A19F"/><path d="M48 80a13 13 0 0 0 9 10" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M22 34l4 4M98 34l-4 4M60 6v6M14 64h6M100 64h6" stroke="#FDBB89" stroke-width="3" stroke-linecap="round"/></svg>
    <h2 id="wlTitle">Celebrating you</h2>
    <p>for looking further into your water. That's a beautiful act of care for yourself.</p>
    <p>Take your time going through everything. There's no rush and nothing to memorize.</p>
    <div class="wl-btns">
      <button class="btn btn-main" id="wlGo">Start exploring</button>
      <button class="btn btn-ghost" data-save="saveHow1">Bookmark this page so you can come back</button>
    </div>
    <div class="save-how" id="saveHow1"></div>
  </div>
</div>'''
POPCSS='<style>'+re.search(r'/\* welcome popup \*/(.*?)/\* forms \*/',open(ROOT+'journey.css').read(),re.S).group(1)+'</style>'
out=head('','Eau Co Hub · Your water is the one thing affecting everything','Fatigue, inflammation, brain fog, skin issues: what if the water you drink every day was quietly working against you? Free tools, the science, and a real person to talk to.',GHL_RESET+POPCSS+'<script src="learn/save.js" defer></script>')
out+=header('','Start Here')+'\n<div class="ghl">\n'+s+'\n</div>\n'+POP+'\n'+SCRIPT+'\n</body>\n</html>\n'
open(ROOT+'index.html','w').write(out)
print('home ok',len(out),'emoji left',emo.left(out))
