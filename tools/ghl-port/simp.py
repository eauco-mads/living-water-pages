from common import *
import emo
P='../'
s=strip_wrapper(open(LIVE+'how-cells-work-P1O8Vp9g4i.html').read())
s=cut(s,'<!-- NAV -->','<!-- ═══════════════════════════════ HERO')
s=rep(s,'<button onclick="openQuiz()" style="background:#FDBB89;color:#066664;font-family:\'Lato\',Helvetica,sans-serif;font-size:15px;font-weight:700;padding:14px 28px;border-radius:100px;border:none;cursor:pointer;">Take the quiz &rarr;</button>',
 '<a href="index.html" style="display:inline-block;background:#FDBB89;color:#066664;font-family:\'Lato\',Helvetica,sans-serif;font-size:15px;font-weight:700;padding:14px 28px;border-radius:100px;text-decoration:none;">Read the full story &rarr;</a>')
s=rep(s,'<button onclick="openHub()" style="background:transparent;color:#fff;font-family:\'Lato\',Helvetica,sans-serif;font-size:14px;font-weight:700;padding:13px 24px;border-radius:100px;border:1.5px solid rgba(255,255,255,.4);cursor:pointer;">Explore the Water Hub</button>',
 '<a href="../whats-in-my-tap/index.html" style="display:inline-block;background:transparent;color:#fff;font-family:\'Lato\',Helvetica,sans-serif;font-size:14px;font-weight:700;padding:13px 24px;border-radius:100px;border:1.5px solid rgba(255,255,255,.4);text-decoration:none;">What\'s in my tap?</a>')
s=rep(s,'<button onclick="openQuiz()" style="background:#FDBB89;color:#066664;font-family:\'Lato\',Helvetica,sans-serif;font-size:15px;font-weight:700;padding:15px 32px;border-radius:100px;border:none;cursor:pointer;width:100%;max-width:340px;">Take the quiz &rarr; find your path</button>',
 '<a href="%s" target="_blank" rel="noopener" style="display:block;background:#FDBB89;color:#066664;font-family:\'Lato\',Helvetica,sans-serif;font-size:15px;font-weight:700;padding:15px 32px;border-radius:100px;text-decoration:none;width:100%%;max-width:340px;">Book a free call with Maddie &rarr;</a>'%CAL)
s=rep(s,'<button onclick="openHub()" style="background:transparent;color:#fff;font-family:\'Lato\',Helvetica,sans-serif;font-size:14px;font-weight:700;padding:13px 28px;border-radius:100px;border:1.5px solid rgba(255,255,255,.4);cursor:pointer;width:100%;max-width:340px;">Explore the Water Hub</button>',
 '<a href="../uses/index.html" style="display:block;background:transparent;color:#fff;font-family:\'Lato\',Helvetica,sans-serif;font-size:14px;font-weight:700;padding:13px 28px;border-radius:100px;border:1.5px solid rgba(255,255,255,.4);text-decoration:none;width:100%;max-width:340px;">Explore the uses</a>')
LM={'/whats-in-my-water':P+'whats-in-my-tap/index.html','/athletes':'athletes.html','/fertility':'fertility.html','/gut-skin':'gut-skin.html','/inflammation':'inflammation.html','/energy':'energy.html','/cancer-healing-help':'index.html#cells-compare','/planet':'planet.html','/and-heal':P+'index.html'}
for a,b in LM.items(): s=s.replace('href="%s"'%a,'href="%s"'%b)
i=s.index('<!-- FOOTER -->'); j=s.index('<!-- DISCLAIMER -->'); s=s[:i]+s[j:]
bad=[x for x in ['openQuiz()','openHub()','leadconnector','members.eaucohub','href="/'] if x in s.split('<script')[-1] or x in re.sub(r'<script.*?</script>','',s,flags=re.S)]
print('leftover',bad)
s=emo.sweep(s)
out=head(P,'The Science, Simplified · H2Eau Learn','Your body runs on electricity. Your water determines the charge. A 5-minute, plain-language guide to your cells, hydration, oxidative stress and molecular hydrogen.',GHL_RESET)
out+=header(P,'Learn')+'\n<div class="ghl">\n'+s+'\n</div>\n'+footer(P)+'\n</body>\n</html>\n'
open(ROOT+'learn/science-simplified.html','w').write(out); print(len(out),emo.left(out))
