from common import *
import emo,os
s=open(LIVE+'uses-netlify.html').read()
css='\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,flags=re.S))
body=s[s.index('<body>')+6:s.rindex('</body>')]
def scope(css,sc):
    out=[];i=0
    # tokenise top-level rules, recurse into @media
    def walk(c):
        res='';k=0
        while k<len(c):
            a=c.find('{',k)
            if a<0: res+=c[k:];break
            sel=c[k:a].strip(); depth=1;b=a+1
            while depth: depth+= {'{':1,'}':-1}.get(c[b],0); b+=1
            inner=c[a+1:b-1]
            if sel.startswith('@media') or sel.startswith('@supports'): res+=sel+'{'+walk(inner)+'}\n'
            elif sel.startswith('@'): res+=sel+'{'+inner+'}\n'
            else:
                parts=[]
                for p in sel.split(','):
                    p=p.strip()
                    if p in('html','body',':root'): parts.append(sc)
                    elif p.startswith('html ') or p.startswith('body '): parts.append(sc+' '+p.split(' ',1)[1])
                    else: parts.append(sc+' '+p)
                res+=','.join(parts)+'{'+inner+'}\n'
            k=b
        return res
    return walk(css)
sc=scope(re.sub(r'/\*.*?\*/','',css,flags=re.S),'.ug')
# sticky pH nav sits under our sticky site header
sc=sc.replace('.ug .pnav{','.ug .pnav{top:68px!important;')
body=body.replace('https://stopdrinkingacid.com/waterhub','../learn/index.html')
body=emo.sweep(body)
fonts='<link href="https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700;900&family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&display=swap" rel="stylesheet">'
extra=GHL_RESET.replace('.ghl','.ug')+fonts+'<style>\n'+sc+'</style>'
out=head('../','The H2Eau Guide · Every Setting, Every Use','Every water setting and every use: drinking, cooking, skin, beauty, cleaning, garden and more. Tap any pill to learn what it does, why it works and how to use it.',extra)
out+=header('../','Uses')+'\n<div class="ug">\n'+body+'\n</div>\n'+footer('../')+'\n</body>\n</html>\n'
os.makedirs(ROOT+'uses',exist_ok=True); open(ROOT+'uses/index.html','w').write(out)
print(len(out),emo.left(out)); print(sc[:900])
