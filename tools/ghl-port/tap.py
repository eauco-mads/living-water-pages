from common import *
import emo
P='../'
main=strip_wrapper(open(LIVE+'whats-in-my-water-cNlouDBV7N.html').read())
calc=strip_wrapper(open(LIVE+'wimw-calc.html').read())
# --- main block: drop GHL nav, mobile menu and GHL modals
i=main.index('<nav style="background:#066664'); j=main.index('<!-- SECTION 1 — HERO -->')
main=main[:i]+main[j:]
main=rep(main,'href="#UPLOAD_URL_PLASTICS_PDF" target="_blank"','href="https://www.iatp.org/documents/smart-plastics-guide-healthier-food-uses-plastics" target="_blank" rel="noopener"')
# --- calc block pieces
def sec(s,a,b): i=s.index(a); j=s.index(b,i); return s[i:j]
S5=sec(calc,'<!-- SECTION 5','<!-- SECTION 6')
S678=sec(calc,'<!-- SECTION 6','<!-- BRANCH NAV')
BR=sec(calc,'<!-- BRANCH NAV','<footer')
calcjs=re.search(r'<script>(.*?)</script>',calc,re.S).group(1)
# water report modal: GHL form -> our form (Google Sheet + email to Maddie)
i=S678.index('<iframe'); j=S678.index('</iframe>',i)+9
FORM='''<form id="reportForm" style="display:flex;flex-direction:column;gap:10px;font-family:'Lato',Helvetica,sans-serif;">
        <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0">
        <input name="name" type="text" placeholder="First name" autocomplete="given-name" style="padding:13px 16px;border:2px solid #cde8e8;border-radius:12px;font:15px Lato,Helvetica,sans-serif;">
        <input name="email" type="email" required placeholder="Email" autocomplete="email" style="padding:13px 16px;border:2px solid #cde8e8;border-radius:12px;font:15px Lato,Helvetica,sans-serif;">
        <input name="zip" type="text" inputmode="numeric" maxlength="5" required placeholder="Zip code" style="padding:13px 16px;border:2px solid #cde8e8;border-radius:12px;font:15px Lato,Helvetica,sans-serif;">
        <textarea name="concerns" rows="3" placeholder="Your biggest health or water concerns (optional)" style="padding:13px 16px;border:2px solid #cde8e8;border-radius:12px;font:15px Lato,Helvetica,sans-serif;resize:vertical;"></textarea>
        <button type="submit" style="background:#FDBB89;color:#066664;border:none;border-radius:100px;padding:14px 24px;font:700 15px Lato,Helvetica,sans-serif;cursor:pointer;">Send me my water report →</button>
        <p style="font-size:11px;color:#85C7C7;margin:0;text-align:center;">Educational only · No spam · Maddie replies personally</p>
      </form>
      <p id="reportDone" style="display:none;font-family:'Lato',Helvetica,sans-serif;font-size:15px;font-weight:700;color:#066664;text-align:center;padding:20px 10px;">Got it! Maddie will look up your water and email you within 48 hours.</p>'''
S678=S678[:i]+FORM+S678[j:]
S678=S678.replace('<script src="https://link.msgsndr.com/js/form_embed.js"></script>','')
S678=S678.replace('Payment plans and financing questions welcome on the call','Zero down and financing questions welcome on the call').replace('Payment plans welcome.','Zero down and financing questions welcome.')
LM={'/athletes':P+'learn/athletes.html','/fertility':P+'learn/fertility.html','/gut-skin':P+'learn/gut-skin.html','/inflammation':P+'learn/inflammation.html','/energy':P+'learn/energy.html','/cancer-healing-help':P+'learn/index.html#cells-compare','/planet':P+'learn/planet.html','/and-heal':P+'index.html'}
for a,b in LM.items(): BR=BR.replace('href="%s"'%a,'href="%s"'%b)
BR=BR.replace('Back to hub','Back to home')
REPORTJS='''<script>
function openBook(){window.open('%s','_blank','noopener');}
function closeModal(id){var m=document.getElementById(id);if(m){m.style.display='none';document.body.style.overflow='';}}
document.addEventListener('DOMContentLoaded',function(){
  var f=document.getElementById('reportForm');if(!f)return;
  f.addEventListener('submit',function(e){e.preventDefault();
    var d=new FormData(f),zip=(d.get('zip')||'').trim();
    var interest='WATER REPORT REQUEST | zip: '+zip+' | concerns: '+((d.get('concerns')||'').trim()||'none given');
    var body=new URLSearchParams({email:(d.get('email')||'').trim(),name:(d.get('name')||'').trim(),page:document.title,interest:interest,website:d.get('website')||''});
    var finish=function(){f.style.display='none';document.getElementById('reportDone').style.display='block';};
    if(typeof SUBSCRIBE_URL!=='undefined'&&SUBSCRIBE_URL){fetch(SUBSCRIBE_URL,{method:'POST',mode:'no-cors',body:body}).finally(finish);}
    else{location.href='mailto:maddie@elevatealign.com?subject='+encodeURIComponent('Water report request')+'&body='+encodeURIComponent(interest+'\\n'+body.get('name')+' '+body.get('email'));finish();}
  });
});
</script>'''%CAL
def page(fname,title,desc,cur,body,js=''):
    out=head(P,title,desc,GHL_RESET+'<script src="../learn/save.js" defer></script>')
    out+=header(P,cur)+'\n<div class="ghl">\n'+emo.sweep(body)+'\n</div>\n'+footer(P)+'\n'+REPORTJS+js+'\n</body>\n</html>\n'
    os.makedirs(ROOT+fname,exist_ok=True); open(ROOT+fname+'/index.html','w').write(out)
    print(fname,len(out),'emoji left',emo.left(out),'ghl left',[x for x in ['leadconnector','msgsndr','members.eaucohub','healingh2eau','stopdrinkingacid.com'] if x in out])
import os
# ---------- WHAT'S IN MY TAP (water report) ----------
tapbody=main.replace('href="#calcSection"','href="../calculator/index.html"')
tapbody=rep(tapbody,'onkeypress="if(event.key===\'Enter\')lookupZip()"','onkeypress="if(event.key===\'Enter\')lookupZip()" inputmode="numeric"')
tapbody+=S678+BR
page('whats-in-my-tap',"What's In My Tap Water? Free Water Report · H2Eau","The EPA tracks 320+ contaminants. Your utility is only required to limit 92. Look up your tap water by zip code for free, and get a personal water report from Maddie.","What's In My Tap",tapbody)
# ---------- CALCULATOR ----------
# accuracy fixes: drop unsourced state averages, add how-you-buy, editable price, show the math, honest comparisons
i=S5.index('<!-- State selector -->'); j=S5.index('<!-- Brand selector -->')
lab=re.search(r'<label style="[^"]*">',S5[i:j]).group(0); sel=re.search(r'<select id="wState"[^>]*>',S5[i:j]).group(0)
wrapdiv=re.search(r'<div style="[^"]*">',S5[i+len('<!-- State selector -->'):j]).group(0)
BUY=wrapdiv+'\n          '+lab+'How do you usually buy it?</label>\n          '+sel.replace('id="wState" onchange="onStateChange()"','id="wBuy" onchange="setBrandPrice()"')+'''
            <option value="case">Cases or multipacks (24-pack, 35-pack...)</option>
            <option value="single">Single bottles (gas station, store cooler, restaurant)</option>
          </select>
        </div>
        '''
S5=S5[:i]+BUY+S5[j:]
S5=rep(S5,'<p id="stateNote"','<p id="stateNote" hidden')
S5=rep(S5,'Select your brand — we handle the pricing','Select your brand and we fill in a typical price. Change it to what you actually pay.')
S5=rep(S5,'<input id="wPrice" type="hidden" value="0">','''<div style="margin:0 0 20px;">
          <label for="wPrice" style="display:block;font-size:13px;font-weight:700;color:#066664;margin:0 0 8px;">Price per 16.9 oz bottle</label>
          <div style="display:flex;align-items:center;gap:8px;"><span style="font-weight:700;color:#066664;">$</span><input id="wPrice" type="number" min="0" step="0.01" value="" placeholder="0.00" inputmode="decimal" oninput="calcBottledWater()" style="width:120px;padding:11px 14px;border:2px solid #cde8e8;border-radius:12px;font:16px Lato,Helvetica,sans-serif;color:#066664;"></div>
          <p style="font-size:11px;color:#85C7C7;margin:6px 0 0;">Buy gallon jugs or bigger bottles? A gallon is about 7.5 bottles, so a $1.50 gallon is about $0.20 a bottle.</p>
        </div>''')
S5=rep(S5,'<div id="rB30" style="font-size:20px;font-weight:700;color:#066664;">—</div><div style="font-size:11px;color:#85C7C7;margin-top:3px;">bottles over 30 years</div>','<div id="r10yr" style="font-size:20px;font-weight:700;color:#066664;">—</div><div style="font-size:11px;color:#85C7C7;margin-top:3px;">over 10 years</div>')
S5=rep(S5,'<div style="font-size:13px;color:#85C7C7;margin-top:4px;">per year on bottled water</div>','<div style="font-size:13px;color:#85C7C7;margin-top:4px;">per year on bottled water</div><div id="rMath" style="font-size:12px;color:#50A19F;margin-top:10px;line-height:1.5;"></div>')
S5=rep(S5,'Compare your options (vs. bottled water)','What you could save each year instead')
S5=rep(S5,'🌱 Find a free local spring</div>','🌱 Free local spring<br><span style="font-size:11px;color:#85C7C7;">about $100/yr in gas and glass jugs</span></div>')
S5=rep(S5,'🧊 Pitcher filter (Brita, etc.)</div>','🧊 Pitcher filter (Brita, etc.)<br><span style="font-size:11px;color:#85C7C7;">about $30 pitcher + $80/yr filters</span></div>')
S5=rep(S5,'💧 Under-sink RO system</div>','💧 Under-sink RO system<br><span style="font-size:11px;color:#85C7C7;">about $300 to install + $100/yr filters</span></div>')
S5=rep(S5,'⚡ Pre-filter + H₂ Ionizer</div>','⚡ Pre-filter + H₂ Ionizer<br><span style="font-size:11px;color:#85C7C7;font-weight:400;">one-time investment + about $120/yr filters</span></div>')
S5+='''<p style="max-width:980px;margin:-28px auto 0;padding:0 24px 40px;background:#f4fafa;font-size:11px;color:#7a9a9a;line-height:1.7;text-align:center;font-family:'Lato',Helvetica,sans-serif;">Estimates only. Brand prices are typical U.S. store prices for a 16.9 oz bottle and vary by store and region. Savings are your yearly bottled water cost minus each option's ongoing yearly cost, after any one-time setup. <a href="#" onclick="openBook();return false;" style="color:#066664;font-weight:700;">Want your real break-even on an ionizer? Ask me.</a></p>'''
NEWJS='''<script>
var brandPrices={ /* typical US price per 16.9 oz bottle: [in a case/multipack, as a single bottle] */
  generic:[0.20,0.50],aquafina:[0.30,0.89],dasani:[0.30,0.89],nestle:[0.22,0.79],
  polandspring:[0.30,1.09],deerpark:[0.27,0.99],crystalgeyser:[0.25,0.89],
  fiji:[1.25,1.59],evian:[1.15,1.89],icelandic:[1.00,1.49],mountainvalley:[1.75,1.79],waiakea:[1.10,1.39],
  smartwater:[1.00,1.29],lifewtr:[0.95,1.49],liquideath:[1.20,1.49],voss:[1.50,1.99],
  essentia:[1.10,1.39],core:[0.95,1.29],evamor:[1.15,1.29]};
function money(n){return '$'+Math.round(n).toLocaleString('en-US');}
function setBrandPrice(){var b=brandPrices[document.getElementById('wBrand').value];var single=document.getElementById('wBuy').value==='single';
  document.getElementById('wPrice').value=b?(single?b[1]:b[0]).toFixed(2):'';calcBottledWater();}
function calcBottledWater(){
  var price=parseFloat(document.getElementById('wPrice').value)||0,bpd=+document.getElementById('wBPD').value||2,ppl=+document.getElementById('wPPL').value||2;
  var rA=document.getElementById('rAnnual'),ids=['rMonthly','r5yr','r10yr','rBpy','cSpring','cPitcher','cRO','cH2'];
  if(!price){rA.textContent='Select a brand above';rA.style.fontSize='22px';rA.style.color='#50A19F';document.getElementById('rMath').textContent='';ids.forEach(function(id){document.getElementById(id).textContent='—';});return;}
  var annual=price*bpd*ppl*365;
  rA.textContent=money(annual);rA.style.fontSize='52px';rA.style.color='#066664';
  document.getElementById('rMath').textContent='$'+price.toFixed(2)+' a bottle × '+bpd+' a day × '+ppl+(ppl>1?' people':' person')+' × 365 days';
  document.getElementById('rMonthly').textContent=money(annual/12);
  document.getElementById('r5yr').textContent=money(annual*5);
  document.getElementById('r10yr').textContent=money(annual*10);
  document.getElementById('rBpy').textContent=Math.round(bpd*ppl*365).toLocaleString('en-US');
  function save(id,yearly,after){var v=annual-yearly;document.getElementById(id).textContent=v>0?'Save '+money(v)+'/yr'+(after?' after setup':''):'Similar cost';}
  save('cSpring',100);save('cPitcher',80);save('cRO',100,true);save('cH2',120,true);}
document.addEventListener('DOMContentLoaded',calcBottledWater);
</script>'''
S8=sec(S678,'<!-- SECTION 8','<!-- BRANCH NAV') if '<!-- BRANCH NAV' in S678 else S678[S678.index('<!-- SECTION 8'):]
calcbody=S5+'''<section style="background:#fff;padding:44px 24px;text-align:center;font-family:'Lato',Helvetica,sans-serif;"><div style="max-width:620px;margin:0 auto;"><p style="font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#50A19F;margin:0 0 8px;">Next</p><h2 style="font-size:24px;font-weight:700;color:#066664;margin:0 0 10px;">Now see what's in the water you're paying for.</h2><p style="font-size:14px;color:#2a4a49;line-height:1.7;margin:0 0 18px;">Look up your tap water by zip code. Free, no email needed.</p><a href="../whats-in-my-tap/index.html" style="display:inline-block;background:#066664;color:#fff;font-size:15px;font-weight:700;padding:14px 28px;border-radius:100px;text-decoration:none;">What's in my tap? →</a></div></section>'''+S8
page('calculator','Bottled Water Cost Calculator · H2Eau','How much is bottled water really costing you? Pick your brand, run your real numbers, and see your 1, 5 and 10-year cost and what you could save instead.','Water Calculator',calcbody,NEWJS)
