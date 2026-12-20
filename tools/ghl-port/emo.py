import re, urllib.parse
P = {
 'bulb':'<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
 'drop':'<path d="M12 3c3.5 4.4 6 7.6 6 11a6 6 0 0 1-12 0c0-3.4 2.5-6.6 6-11z"/><path d="M9.5 15.5a2.6 2.6 0 0 0 2.5 2"/>',
 'micro':'<path d="M6 21h12M9 17h6M12 17v4"/><path d="M10 3h4v9h-4z"/><path d="M14 9a5 5 0 0 1 0 8"/>',
 'wave':'<path d="M3 9c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/><path d="M3 15c2-2 4-2 6 0s4 2 6 0 4-2 6 0"/>',
 'leaf':'<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19 13 11"/>',
 'alert':'<path d="M12 4 2.5 20h19z"/><path d="M12 10v4M12 17.2v.3"/>',
 'bolt':'<path d="M13 3 5 13.5h6L10 21l8-10.5h-6z"/>',
 'home':'<path d="M4 11 12 4l8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-5h4v5"/>',
 'x':'<path d="M6 6l12 12M18 6 6 18"/>',
 'run':'<circle cx="13.5" cy="4.5" r="1.8"/><path d="M8 21l3-6 2.5 2.5V21M6.5 11.5l3-3.5h4l2.5 3.5 2.5.5M11 15l1.5-7"/>',
 'flower':'<circle cx="12" cy="10" r="2.5"/><path d="M12 7.5C12 4 9 3 9 5.5 9 7 10.5 8 12 7.5zM12 7.5c0-3.5 3-4.5 3-2 0 1.5-1.5 2.5-3 2zM9.6 11.2c-3 1-3.6 4-1.4 3.6 1.3-.3 2-1.8 1.4-3.6zM14.4 11.2c3 1 3.6 4 1.4 3.6-1.3-.3-2-1.8-1.4-3.6z"/><path d="M12 12.5V21"/>',
 'shield':'<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
 'globe':'<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.7 3.5 5.5 3.5 8.5s-1 5.8-3.5 8.5c-2.5-2.7-3.5-5.5-3.5-8.5s1-5.8 3.5-8.5z"/>',
 'target':'<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>',
 'heart':'<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
 'clip':'<rect x="5" y="4.5" width="14" height="16.5" rx="2"/><path d="M9 3h6v3H9zM8.5 11h7M8.5 15h5"/>',
 'film':'<rect x="3.5" y="5" width="17" height="14" rx="2"/><path d="M7.5 5v14M16.5 5v14M3.5 9.5h4M3.5 14.5h4M16.5 9.5h4M16.5 14.5h4"/>',
 'phone':'<path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2 2A16.5 16.5 0 0 1 4.5 5.5a2 2 0 0 1 2-2z"/>',
 'cube':'<path d="M12 3 20 7.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
 'pill':'<rect x="3" y="8.5" width="18" height="7" rx="3.5" transform="rotate(-35 12 12)"/><path d="M9.5 8.7l4.6 6.6"/>',
 'spark':'<path d="M12 3c.6 4.6 2.4 6.4 7 7-4.6.6-6.4 2.4-7 7-.6-4.6-2.4-6.4-7-7 4.6-.6 6.4-2.4 7-7z"/>',
 'search':'<circle cx="11" cy="11" r="7"/><path d="M20.5 20.5 16 16"/>',
 'calc':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8.5 11.5h.01M12 11.5h.01M15.5 11.5h.01M8.5 15h.01M12 15h.01M15.5 15h.01M8.5 18h.01M12 18h.01"/>',
 'tap':'<path d="M4 9h9a4 4 0 0 1 4 4v1"/><path d="M4 6v6M8 9V6h3"/><path d="M17 17c1.2 1.5 1.8 2.4 1.8 3a1.8 1.8 0 0 1-3.6 0c0-.6.6-1.5 1.8-3z"/>',
 'battery':'<rect x="3" y="7.5" width="16" height="9" rx="2"/><path d="M21 10.5v3M6.5 10.5v3M10 10.5v3"/>',
 'metal':'<path d="M4 17l3-9h10l3 9z"/><path d="M8 13h8"/>',
 'tv':'<rect x="3" y="5.5" width="18" height="12" rx="2"/><path d="M8 21h8M10 3.5l2 2 2-2"/>',
 'recycle':'<path d="M7 19H4.5L7 14.5M17 19h2.5L17 14.5M9.5 5.5 12 3l2.5 4.5"/><path d="M7 19h10M5.5 12 9.5 5.5M18.5 12 14.5 7.5"/>',
 'sprout':'<path d="M12 21v-9"/><path d="M12 12C12 8 9 6 5 6c0 4 3 6 7 6zM12 10c0-3.5 2.5-5.5 7-5.5 0 3.5-2.5 5.5-7 5.5z"/>',
 'flame':'<path d="M12 21c-3.9 0-6.5-2.6-6.5-6.2 0-3.6 3-5.6 3.8-9.8 2.2 1.4 3.2 3.4 3.2 5.5 1-.6 1.7-1.7 1.9-3 2 1.8 4.1 4.2 4.1 7.3 0 3.6-2.6 6.2-6.5 6.2z"/>',
 'scale':'<path d="M12 4v16M7 20h10M4 7h16"/><path d="M6.5 7 3.5 13a3 3 0 0 0 6 0zM17.5 7l-3 6a3 3 0 0 0 6 0z"/>',
 'flask':'<path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7 15h10"/>',
}
E = {'💡':'bulb','💧':'drop','🔬':'micro','🌊':'wave','🌿':'leaf','⚠':'alert','⚡':'bolt','🏠':'home','❌':'x','🏃':'run','🌸':'flower','🛡':'shield','🌎':'globe','🌍':'globe','🌏':'globe','🎯':'target','💙':'heart','📋':'clip','🎞':'film','🎬':'film','📞':'phone','🧊':'cube','💊':'pill','✨':'spark','🔍':'search','🧮':'calc','🚰':'tap','🔋':'battery','☠':'alert','🔩':'metal','📺':'tv','♻':'recycle','🌱':'sprout','🔥':'flame','⚖':'scale','⚗':'flask','☢':'alert'}
def css():
    out=['.ei{display:inline-block;width:1em;height:1em;vertical-align:-.14em;background:currentColor;-webkit-mask:var(--m) center/contain no-repeat;mask:var(--m) center/contain no-repeat}']
    for k,v in P.items():
        svg="<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'>"+v.replace('"',"'")+"</svg>"
        out.append('.ei-%s{--m:url("data:image/svg+xml,%s")}'%(k,urllib.parse.quote(svg,safe=" =':/,.-")))
    return '\n'.join(out)+'\n'
def sweep(s):
    def ent(m):
        cp=int(m.group(1),16) if m.group(1) else int(m.group(2)); ch=chr(cp)
        return ch if ch in E else m.group(0)
    s=re.sub(r'&#x([0-9a-fA-F]+);|&#(\d+);',ent,s)
    s=s.replace('&#65039;','').replace('&#xFE0F;','')
    for ch,name in E.items():
        s=re.sub(re.escape(ch)+'\ufe0f?','<i class=ei-%s></i>'%name,s)
    return s
def left(s):
    return sorted(set(re.findall(r'[\U0001F000-\U0001FAFF\u2600-\u26FF\u2B50]',s)))
