import re,sys
def extract(s,bid):
    start=s.index('id="%s__custom-code"'%bid); start=s.rindex('<div',0,start)
    i=start; depth=0
    tok=re.compile(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<div\b|</div>',re.S|re.I)
    for m in tok.finditer(s,start):
        t=m.group(0).lower()
        if t.startswith('<div'): depth+=1
        elif t=='</div>':
            depth-=1
            if depth==0: return s[start:m.end()]
    raise Exception('unbalanced')
if __name__=='__main__':
    f,bid,out=sys.argv[1:4]
    s=open(f,encoding='utf-8').read(); b=extract(s,bid); open(out,'w').write(b); print(out,len(b))
