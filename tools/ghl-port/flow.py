# One simple path (12/26/2026): Start Here -> Check Your Water -> Learn -> Talk with me
from common import *
def edit(rel,fn):
    f=ROOT+rel; s=open(f).read(); s2=fn(s)
    if s2!=s: open(f,'w').write(s2); print('updated',rel)
    else: print('unchanged',rel)

TAP='whats-in-my-tap/index.html'

def home(s):
    # hero: drop the second "learn" link so the only hero button is Check your water
    s=rep(s,'''    <a href="learn/index.html" style="background:transparent;color:rgba(177,233,232,.65);font-family:'Lato',Helvetica,sans-serif;font-size:13px;font-weight:600;text-decoration:underline;padding:0;margin-bottom:52px;display:block;width:100%;text-align:center;">Ready to take the full dive? Learn how your cells work →</a>''',
      '''    <div style="margin-bottom:52px;"></div>''')
    # "Before you go further" box: start with your own water
    s=rep(s,'''The free tools below show you what's in your water. The cells page explains what your water is doing <em>inside you</em> — and why the upgrade makes sense at a biological level. If you want the full picture first, start there.''',
      '''Start with your own water. The free lookup shows what's in your tap by zip code. Then the cells page explains what your water is doing <em>inside you</em>, and why the upgrade makes sense at a biological level.''')
    s=rep(s,'''<a href="learn/index.html" style="display:inline-block;background:#FDBB89;color:#066664;font-family:'Lato',Helvetica,sans-serif;font-size:14px;font-weight:700;padding:12px 26px;border-radius:100px;text-decoration:none;"><i class=ei-micro></i> Understand how your cells work first →</a>
    <p style="font-size:11px;color:rgba(177,233,232,.35);margin:12px 0 0;">Free to read · ~20 min · 8 chapters · no account needed</p>''',
      '''<a href="whats-in-my-tap/index.html" style="display:inline-block;background:#FDBB89;color:#066664;font-family:'Lato',Helvetica,sans-serif;font-size:14px;font-weight:700;padding:12px 26px;border-radius:100px;text-decoration:none;"><i class=ei-micro></i> See what's in your water →</a>
    <p style="font-size:11px;color:rgba(177,233,232,.35);margin:12px 0 0;">Free · by zip code · no email required</p>''')
    s=rep(s,'<a href="learn/index.html" class="eau-btn-outline">Read the full cell science →</a>',
            '<a href="whats-in-my-tap/index.html" class="eau-btn-outline">See what\'s in your water →</a>')
    s=rep(s,'''<p style="font-size:14px;font-weight:700;color:#fff;margin:0 0 4px;">Want the full cellular biology?</p>
              <p style="font-size:12px;color:rgba(177,233,232,.7);margin:0;">8 chapters · free · the science behind why this changes everything</p>''',
      '''<p style="font-size:14px;font-weight:700;color:#fff;margin:0 0 4px;">What's in your glass right now?</p>
              <p style="font-size:12px;color:rgba(177,233,232,.7);margin:0;">Free · by zip code · no email required</p>''')
    s=rep(s,'''<a href="learn/index.html" style="display:inline-block;background:#FDBB89;color:#066664;font-family:'Lato',Helvetica,sans-serif;font-size:13px;font-weight:700;padding:10px 22px;border-radius:100px;text-decoration:none;white-space:nowrap;">Read the cell overview →</a>''',
      '''<a href="whats-in-my-tap/index.html" style="display:inline-block;background:#FDBB89;color:#066664;font-family:'Lato',Helvetica,sans-serif;font-size:13px;font-weight:700;padding:10px 22px;border-radius:100px;text-decoration:none;white-space:nowrap;">Look up my water →</a>''')
    # tools section: calculator button stays on the Check Your Water page
    s=rep(s,'<a href="calculator/index.html" class="eau-btn-teal" style="display:block;text-align:center;">Run the calculation →</a>',
            '<a href="whats-in-my-tap/index.html#calc" class="eau-btn-teal" style="display:block;text-align:center;">Run the calculation →</a>')
    # branches: Uses card is for owners now (Uses lives in the footer)
    s=cut(s,'      <a href="uses/index.html" class="eau-branch-card">','\n    </div>\n\n    <div style="text-align:center;">\n      <button onclick="openBook()"')
    # final "Your next step" block -> the same 3 steps as the site
    a=s.index('    <!-- Step 1 -->'); b=s.index('    <!-- Step 4 -->')
    card='''    <!-- Step %d -->
    <div style="background:#fff;border-radius:16px;padding:24px;margin-bottom:14px;border:1.5px solid #cde8e8;text-align:left;display:flex;gap:18px;align-items:flex-start;">
      <div style="background:#066664;color:#fff;font-size:14px;font-weight:700;min-width:36px;height:36px;border-radius:50%%;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:2px;">%d</div>
      <div style="flex:1;">
        <div style="font-size:15px;font-weight:700;color:#066664;margin-bottom:4px;">%s</div>
        <p style="font-size:13px;color:#2a4a49;line-height:1.6;margin:0 0 14px;">%s</p>
        <a href="%s" class="%s" style="font-size:13px;padding:10px 22px;">%s</a>
      </div>
    </div>

'''
    steps=(card%(1,1,"See what's in your water, and what it's costing you","Look up your tap water by zip code and run the bottled water numbers. Free, and no email required.",TAP,'eau-btn-primary',"Check your water →")+
           card%(2,2,"Understand what your water is doing inside you","The free, plain-language guide to your cells, with interactive pieces you can tap through. No account needed.",'learn/index.html','eau-btn-teal',"Learn how your cells work →"))
    s=s[:a]+steps+s[b:]
    s=rep(s,'<!-- Step 4 -->','<!-- Step 3 -->')
    s=rep(s,'min-width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:2px;">4</div>',
            'min-width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:2px;">3</div>')
    s=rep(s,'Ready to get your machine — or want a personalised plan first?','Talk with me')
    s=rep(s,'Go straight to checkout, or book a free call with Maddie first. Let\'s chat','Book a free call and we\'ll look at your water, your home and your budget together. Let\'s chat')
    s=rep(s,'''<a href="https://maddiegalloway.buysite.cc" target="_blank" rel="noopener" class="eau-btn-outline" style="font-size:13px;padding:10px 20px;color:#B1E9E8;border-color:rgba(177,233,232,.4);">Go to checkout →</a>''',
            '''<a href="https://ig.me/m/h2eau.co" target="_blank" rel="noopener" class="eau-btn-outline" style="font-size:13px;padding:10px 20px;color:#B1E9E8;border-color:rgba(177,233,232,.4);">Message me on Instagram</a>''')
    s=cut(s,'''        <div style="margin-top:14px;background:rgba(255,255,255,.05);border-radius:8px;padding:12px 16px;border-left:3px solid rgba(253,187,137,.4);">''','''        <p style="font-size:11px;color:rgba(177,233,232,.35);margin:8px 0 0;">Free call''')
    s=rep(s,'''<p style="font-size:11px;color:rgba(177,233,232,.35);margin:8px 0 0;">Free call · no obligation · on your timeline</p>''',
            '''<p style="font-size:11px;color:rgba(177,233,232,.35);margin:8px 0 0;">Free call · no obligation · on your timeline · already decided? <a href="https://maddiegalloway.buysite.cc" target="_blank" rel="noopener" style="color:rgba(177,233,232,.6);">Go to checkout</a></p>''')
    return s

def tap(s):
    # calculator card on this page gets an anchor so "Run the calculation" lands here
    s=rep(s,'''    <div style="margin-top:20px;">
      <a href="../calculator/index.html"''','''    <div id="calc" style="margin-top:20px;">
      <a href="../calculator/index.html"''')
    # branch nav -> one clear next step (Learn), topics kept small underneath
    s=rep(s,'''    <h3 style="font-size:18px;font-weight:700;color:#066664;margin:0 0 16px;">Explore the branches</h3>''',
      '''    <p style="font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#50A19F;margin:0 0 10px;">Your next step</p>
    <h3 style="font-size:24px;font-weight:700;color:#066664;margin:0 0 10px;">Now see what your water is doing inside you.</h3>
    <p style="font-size:15px;color:#2a4a49;line-height:1.7;margin:0 auto 18px;max-width:520px;">How your cells work, in plain language, with interactive pieces you can tap through. Free, no account needed.</p>
    <a href="../learn/index.html" style="display:inline-block;background:#066664;color:#fff;font-size:15px;font-weight:700;padding:14px 30px;border-radius:100px;text-decoration:none;margin-bottom:28px;">Learn how your cells work →</a>
    <p style="font-size:13px;color:#5a8080;margin:0 0 12px;">Or go straight to a topic:</p>''')
    return s

def learn(s):
    return rep(s,'''  <h2 class="cta-title" style="color:#fff">Now see what this means for <em>your</em> water.</h2>
  <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:24px">
    <a class="btn-primary" href="../whats-in-my-tap/index.html">See what's in your tap</a>
    <a class="btn-secondary" href="../uses/index.html">Explore the uses</a>
  </div>''','''  <h2 class="cta-title" style="color:#fff">Let's talk about <em>your</em> water.</h2>
  <p style="color:rgba(255,255,255,.8);max-width:520px;margin:14px auto 0">A free 30-minute call. We'll look at your water, your home and your budget together. Zero down and financing questions welcome.</p>
  <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:24px">
    <a class="btn-primary" href="%s" target="_blank" rel="noopener">Book a free call</a>
    <a class="btn-secondary" href="https://ig.me/m/h2eau.co" target="_blank" rel="noopener">Message me on Instagram</a>
  </div>
  <p style="margin:18px 0 0;font-size:14px"><a href="../whats-in-my-tap/index.html" style="color:rgba(255,255,255,.75)">Haven't checked your water yet? See what's in your tap</a></p>'''%CAL)

def calc(s):
    return rep(s,'''    <div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:12px;">
      <button onclick="openBook()"''','''    <div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:12px;">
      <a href="../whats-in-my-tap/index.html" style="display:inline-block;background:#fff;color:#066664;font-family:'Lato',Helvetica,sans-serif;font-size:14px;font-weight:700;padding:12px 24px;border-radius:100px;text-decoration:none;">See what's in your tap water →</a>
      <button onclick="openBook()"''')

def biz(s):
    return rep(s,'''<section class="band-mist">
  <div class="wrap narrow center">
    <p class="eyebrow">Let's talk</p>''','''<section class="band-paper">
  <div class="wrap narrow center">
    <p class="eyebrow">No storefront? No problem.</p>
    <h2>Earn with it on your own.</h2>
    <p class="lead">Some people share water from home, online, or with the people they already know. If that sounds more like you, start here.</p>
    <div class="btn-row"><a class="btn btn-ghost" href="earn.html">See how earning works</a></div>
  </div>
</section>

<section class="band-mist">
  <div class="wrap narrow center">
    <p class="eyebrow">Let's talk</p>''')

edit('index.html',home); edit(TAP,tap); edit('learn/index.html',learn); edit('calculator/index.html',calc); edit('business.html',biz)
