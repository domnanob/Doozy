from xml.sax.saxutils import escape as esc
C=dict(bg='#14121C',surface='#1E1B2A',elev='#2A2639',inset='#0F0D16',border='#352F48',tp='#F5F3FF',ts='#B4AECB',tm='#7C7594',
 vio='#8B5CF6',viol='#A78BFA',pur='#A855F7',viod='#6D28D9',green='#22C55E',greenl='#4ADE80',gold='#FBBF24',orange='#FB923C',red='#F43F5E',sky='#38BDF8',pink='#F472B6')
HEAD="'Fredoka','Baloo 2','Nunito','Segoe UI',Helvetica,Arial,sans-serif"
BODY="'Nunito','Segoe UI','Inter',Helvetica,Arial,sans-serif"
DEFS='''<defs>
<linearGradient id="vio" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8B5CF6"/><stop offset="1" stop-color="#C084FC"/></linearGradient>
<linearGradient id="vioh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8B5CF6"/><stop offset="1" stop-color="#A855F7"/></linearGradient>
<linearGradient id="grn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22C55E"/><stop offset="1" stop-color="#A3E635"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBBF24"/><stop offset="1" stop-color="#FB923C"/></linearGradient>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241E38"/><stop offset="1" stop-color="#14121C"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#8B5CF6" stop-opacity="0.45"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/></radialGradient>
<radialGradient id="glowg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FBBF24" stop-opacity="0.45"/><stop offset="1" stop-color="#FBBF24" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#8B5CF6" flood-opacity="0.45"/></filter>
<filter id="shg" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#FBBF24" flood-opacity="0.45"/></filter>
</defs>'''
ICON={
'home':'<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
'target':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
'activity':'<path d="M3 12h4l3-8 4 16 3-8h4"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
'gift':'<rect x="3" y="8" width="18" height="5" rx="1"/><path d="M5 13v8h14v-8M12 8v13M12 8S10.5 3 8 4s-.5 4 4 4zm0 0s1.5-5 4-4 .5 4-4 4z"/>',
'settings':'<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
'plus':'<path d="M12 5v14M5 12h14"/>','check':'<path d="m5 12.5 4.5 4.5L19 7.5"/>',
'bell':'<path d="M6 16V11a6 6 0 1 1 12 0v5l2 2H4zM10 21h4"/>',
'calendar':'<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
'chevron':'<path d="m9 6 6 6-6 6"/>','back':'<path d="m15 6-6 6 6 6"/>',
'more':'<circle cx="5" cy="12" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="19" cy="12" r="1.2"/>',
'flame':'<path d="M12 3s5 4.5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-4 1.5-4s.5 2.5 2.5 2.5C11 8 12 3 12 3z"/>',
'trophy':'<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 6H4a3 3 0 0 0 4 4M16 6h4a3 3 0 0 1-4 4M12 13v4M9 21h6"/>',
'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
'unlock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 7.5-2"/>',
'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
'search':'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>','sort':'<path d="M7 4v16M3 8l4-4 4 4M17 20V4M13 16l4 4 4-4"/>',
'edit':'<path d="M4 20h4L19 9l-4-4L4 16zM14 6l4 4"/>','eye':'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
'mail':'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>','moon':'<path d="M20 14A8 8 0 1 1 10 4a6 6 0 0 0 10 10z"/>',
'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>','star':'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
'grip':'<circle cx="9" cy="6" r="1"/><circle cx="15" cy="6" r="1"/><circle cx="9" cy="12" r="1"/><circle cx="15" cy="12" r="1"/><circle cx="9" cy="18" r="1"/><circle cx="15" cy="18" r="1"/>',
'logout':'<path d="M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10"/>','trash':'<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
'archive':'<rect x="3" y="4" width="18" height="5" rx="1"/><path d="M5 9v11h14V9M10 13h4"/>','x':'<path d="M6 6l12 12M18 6 6 18"/>',
'flag':'<path d="M5 21V4h11l-2 4 2 4H5"/>','list':'<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>','repeat':'<path d="M4 12a8 8 0 0 1 14-5l2 2M20 12a8 8 0 0 1-14 5l-2-2M20 4v5h-5M4 20v-5h5"/>',
'user-plus':'<circle cx="10" cy="8" r="4"/><path d="M3 21c1.5-4 4-6 7-6s5.5 2 7 6M19 8v6M16 11h6"/>','key':'<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M16 7l3 3"/>',
'sparkle':'<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>','note':'<path d="M5 4h14v16H5zM9 9h6M9 13h6M9 17h3"/>',
}
def ic(name,x,y,s=24,col=C['tp'],sw=2):
    k=s/24
    return f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</g>'
def t(x,y,s,size=15,w=400,fill=C['tp'],anchor='start',head=False,extra=''):
    fam=HEAD if head else BODY
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
def h(x,y,s,size=26,fill=C['tp'],anchor='start',w=600): return t(x,y,s,size,w,fill,anchor,head=True)
def r(x,y,w,hh,rx=16,fill=C['surface'],stroke=None,sw=1,extra=''):
    st=f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="{rx}" fill="{fill}"{st} {extra}/>'
def btn(x,y,w,label,v='primary',hh=52,icon=None):
    fills={'primary':'url(#vioh)','secondary':C['elev'],'ghost':'none','reward':'url(#gold)','success':C['green'],'danger':'none'}
    col={'primary':'#fff','secondary':C['tp'],'ghost':C['viol'],'reward':C['bg'],'success':'#fff','danger':C['red']}[v]
    filt={'primary':' filter="url(#sh)"','reward':' filter="url(#shg)"'}.get(v,'')
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="{hh/2}" fill="{fills[v]}"{filt}'+(f' stroke="{C["border"]}" stroke-width="1.5"' if v=='secondary' else '')+(f' stroke="{C["red"]}" stroke-opacity="0.5" stroke-width="1.5"' if v=='danger' else '')+'/>'
    if icon:
        s+=ic(icon,x+w/2-len(label)*4.6-14,y+hh/2-10,20,col,2.4)
        s+=t(x+w/2+12,y+hh/2+6,label,16,800,col,'middle')
    else: s+=t(x+w/2,y+hh/2+6,label,16,800,col,'middle')
    return s
def field(x,y,w,label,value,icon='mail',state='default',ph=False,note=None,trail=None):
    sc={'default':C['border'],'focus':C['vio'],'error':C['red'],'ok':C['green']}[state]
    s=t(x,y,label,13,600,C['ts'])
    s+=r(x,y+10,w,50,14,C['surface'],sc,2 if state!='default' else 1)
    if icon: s+=ic(icon,x+16,y+25,20,C['red'] if state=='error' else C['tm'])
    s+=t(x+(48 if icon else 16),y+41,value,15,400 if ph else 600,C['tm'] if ph else C['tp'])
    if trail: s+=ic(trail,x+w-38,y+25,20,C['tm'])
    if note: s+=t(x,y+80,note,12.5,600,C['red'] if state=='error' else C['tm'])
    return s
def cb(x,y,done,s=26):
    if done: return r(x,y,s,s,s*0.32,C['green'])+ic('check',x+s*0.15,y+s*0.15,s*0.7,C['bg'],3.2)
    return r(x+1.25,y+1.25,s-2.5,s-2.5,s*0.3,'none',C['viol'],2.5)
def ptag(x,y,level):
    col={'High':C['red'],'Medium':C['orange'],'Low':C['sky']}[level]
    w=24+len(level)*7.6
    return r(x,y,w,22,11,col,extra='fill-opacity="0.16"')+f'<circle cx="{x+11}" cy="{y+11}" r="4" fill="{col}"/>'+t(x+19,y+15.5,level.upper(),10.5,800,col,extra='letter-spacing="0.6"')
def chip(x,y,label,active=False):
    w=30+len(label)*8
    return (r(x,y,w,36,18,C['vio']) if active else r(x,y,w,36,18,C['surface'],C['border'])) + t(x+w/2,y+23,label,14,700,'#fff' if active else C['ts'],'middle'), w
def bar(x,y,w,pct,grad='vioh',hh=10):
    return r(x,y,w,hh,hh/2,C['elev'])+r(x,y,max(hh,w*pct),hh,hh/2,f'url(#{grad})')
def ring(cx,cy,rad,pct,col=C['greenl'],sw=10,track='#ffffff',to=0.12,label=True,size=20,sub=None):
    import math
    c=2*math.pi*rad
    s=f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="{track}" stroke-opacity="{to}" stroke-width="{sw}"/>'
    s+=f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{c*pct:.1f} {c:.1f}" stroke-linecap="round" transform="rotate(-90 {cx} {cy})"/>'
    if label: s+=h(cx,cy+size*0.35 - (8 if sub else 0),f'{round(pct*100)}%',size,C['tp'],'middle',700)
    if sub: s+=t(cx,cy+size*0.35+12,sub,11,700,C['ts'],'middle')
    return s
def status(w=390,time='9:41'):
    return t(32,38,time,15,700,'#fff')+r(w-60,27,26,12,3,'none','#fff',1.5)+r(w-58,29,18,8,1.5,'#fff')+f'<circle cx="{w-80}" cy="33" r="3" fill="#fff"/><circle cx="{w-92}" cy="33" r="3" fill="#fff" fill-opacity="0.6"/>'
def tabbar(active,fab=True):
    s=r(0,760,390,84,0,C['inset'])+f'<line x1="0" y1="760" x2="390" y2="760" stroke="{C["border"]}"/>'
    items=[('home','Home',47),('target','Goals',125),('activity','Activity',265),('user','Profile',343)]
    for icn,lbl,x in items:
        col=C['viol'] if lbl==active else C['tm']
        s+=ic(icn,x-12,774,24,col,2.2 if lbl==active else 2)+t(x,814,lbl,11.5,800 if lbl==active else 600,col,'middle')
        if lbl==active: s+=r(x-14,764,28,4,2,C['viol'])
    if fab: s+=f'<circle cx="195" cy="776" r="30" fill="url(#vio)" filter="url(#sh)"/><circle cx="195" cy="776" r="30" fill="none" stroke="{C["bg"]}" stroke-width="5"/>'+ic('plus',181,762,28,'#fff',3)
    s+=r(128,830,134,5,2.5,'#fff',extra='fill-opacity="0.6"')
    return s
def phone(body,nav=None,fab=True,bg=C['bg']):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="390" height="844" viewBox="0 0 390 844">{DEFS}'
    s+=f'<clipPath id="ph"><rect width="390" height="844" rx="44"/></clipPath><g clip-path="url(#ph)"><rect width="390" height="844" fill="{bg}"/>'
    s+=body+status()
    s+=tabbar(nav,fab) if nav else r(128,830,134,5,2.5,'#fff',extra='fill-opacity="0.6"')
    return s+'</g></svg>'
def desktop(body,w=1440,hh=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{hh}" viewBox="0 0 {w} {hh}">{DEFS}<clipPath id="dk"><rect width="{w}" height="{hh}" rx="20"/></clipPath><g clip-path="url(#dk)"><rect width="{w}" height="{hh}" fill="{C["bg"]}"/>{body}</g></svg>'
def logo(x,y,s=40,word=True,size=24):
    k=s/40
    g=f'<g transform="translate({x} {y}) scale({k})"><rect width="40" height="40" rx="13" fill="url(#vio)"/><path d="M11 21l6 6 12-13" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="8" r="5" fill="{C["gold"]}" stroke="{C["bg"]}" stroke-width="2.5"/></g>'
    if word: g+=h(x+s+10,y+s*0.72,'doozy',size,C['tp'],'start',700)
    return g
def confetti(x0,y0,w,hh,n=28,seed=3):
    import random; R=random.Random(seed); cols=[C['vio'],C['gold'],C['green'],C['pink'],C['sky'],C['orange']]
    s=''
    for i in range(n):
        x=x0+R.random()*w; y=y0+R.random()*hh; c=R.choice(cols); k=R.randint(0,2); rot=R.randint(0,180)
        if k==0: s+=f'<rect x="{x:.0f}" y="{y:.0f}" width="8" height="4" rx="1.5" fill="{c}" transform="rotate({rot} {x:.0f} {y:.0f})"/>'
        elif k==1: s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.2" fill="{c}"/>'
        else: s+=f'<path d="M{x:.0f} {y:.0f} l5 -6 l5 6" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" transform="rotate({rot} {x:.0f} {y:.0f})"/>'
    return s
def task(x,y,w,title,goal,due,pri,done=False,hh=68,duecol=None):
    s=r(x,y,w,hh,18,C['surface'])
    s+=cb(x+16,y+hh/2-13,done)
    s+=t(x+56,y+29,title,15,700,C['tm'] if done else C['tp'],extra='text-decoration="line-through"' if done else '')
    s+=t(x+56,y+50,goal,12.5,700,C['viol'])
    gw=len(goal)*6.6
    s+=t(x+56+gw+6,y+50,'· '+due,12.5,600,duecol or C['tm'])
    if pri and not done: s+=ptag(x+w-24-len(pri)*7.6-14,y+hh/2-11,pri)
    if done: s+=t(x+w-16,y+hh/2+5,'+1 🔥',12,800,C['gold'],'end')
    return s
def goalcard(x,y,w,title,typ,emoji,pct,due,tasks,reward=None,grad='vioh',status=None,hh=150):
    s=r(x,y,w,hh,22,C['surface'])
    s+=r(x+16,y+16,44,44,14,C['elev'])+t(x+38,y+46,emoji,22,400,C['tp'],'middle')
    s+=h(x+72,y+36,title,17,C['tp'],'start',600)
    s+=t(x+72,y+56,typ,12.5,700,C['tm'])
    if status:
        lbl,col=status; sw=len(lbl)*7.4+20
        s+=r(x+w-16-sw,y+18,sw,24,12,col,extra='fill-opacity="0.16"')+t(x+w-16-sw/2,y+34.5,lbl,11,800,col,'middle',extra='letter-spacing="0.5"')
    else: s+=ic('more',x+w-40,y+20,24,C['tm'])
    s+=h(x+w-16,y+94,f'{round(pct*100)}%',20,C['tp'],'end',700)
    s+=t(x+16,y+94,f'{tasks}',13,700,C['ts'])
    s+=bar(x+16,y+104,w-32,pct,grad)
    s+=ic('calendar',x+16,y+124,16,C['tm'])+t(x+38,y+137,due,12.5,700,C['red'] if status and status[0]=='OVERDUE' else C['tm'])
    if reward: s+=t(x+w-16,y+137,'🎁 '+reward,12.5,800,C['gold'],'end')
    return s
def topbar(title,left='back',right=None,y=64):
    s=''
    if left: s+=r(20,y,44,44,14,C['surface'])+ic(left,30,y+10,24,C['tp'])
    s+=h(195,y+29,title,18,C['tp'],'middle',600)
    if right: s+=r(326,y,44,44,14,C['surface'])+ic(right,336,y+10,24,C['tp'])
    return s
def toggle(x,y,on):
    return (r(x,y,48,28,14,C['vio'])+f'<circle cx="{x+34}" cy="{y+14}" r="10" fill="#fff"/>') if on else (r(x,y,48,28,14,C['elev'])+f'<circle cx="{x+14}" cy="{y+14}" r="10" fill="{C["tm"]}"/>')
def seg(x,y,w,opts,active,hh=44):
    s=r(x,y,w,hh,hh/2,C['inset'],C['border']); n=len(opts); sw=(w-8)/n
    for i,o in enumerate(opts):
        if i==active: s+=r(x+4+i*sw,y+4,sw,hh-8,(hh-8)/2,'url(#vioh)')
        s+=t(x+4+i*sw+sw/2,y+hh/2+5,o,14,800 if i==active else 600,'#fff' if i==active else C['ts'],'middle')
    return s
