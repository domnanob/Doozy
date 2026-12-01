import os
from lib import *
def sidebar(active):
    s=r(0,0,260,900,0,C['inset'])+f'<line x1="260" y1="0" x2="260" y2="900" stroke="{C["border"]}"/>'+logo(28,32,40,True,26)
    s+=btn(24,104,212,'New goal','primary',48,'plus')
    for i,(icn,l) in enumerate([('home','Home'),('target','My Goals'),('activity','Activity'),('gift','Rewards'),('user','Profile'),('settings','Settings')]):
        y=184+i*52; a=l==active
        if a: s+=r(16,y,228,44,14,C['vio'],extra='fill-opacity="0.16"')+r(16,y+10,4,24,2,C['viol'])
        s+=ic(icn,36,y+10,24,C['viol'] if a else C['tm'])+t(72,y+28,l,15,800 if a else 600,C['tp'] if a else C['ts'])
    s+=r(16,712,228,164,20,C['surface'])+t(36,746,'🔥 7-day streak',16,800,C['gold'])
    for i,d in enumerate('MTWTFSS'):
        x=36+i*28; on=i<2 or i>3
        s+=r(x,762,22,22,7,C['gold'] if on else C['elev'],extra='' if on else '')+t(x+11,777,d,10.5,800,C['bg'] if on else C['tm'],'middle')
    s+=t(36,812,'Best: 21 days',13,700,C['tm'])+t(36,850,'Complete 1 task today to',12.5,600,C['ts'])+t(36,866,'keep it alive!',12.5,600,C['ts'])
    return s
def topbar_d(title,sub=None):
    s=h(300,70,title,30,C['tp'],'start',700)
    if sub: s+=t(300,96,sub,15,600,C['ts'])
    s+=r(940,44,300,44,22,C['surface'],C['border'])+ic('search',956,54,22,C['tm'])+t(990,71,'Search goals and tasks…',14,600,C['tm'])
    s+=r(1256,44,44,44,22,C['surface'])+ic('bell',1266,54,24,C['tp'])+f'<circle cx="1290" cy="52" r="5" fill="{C["pink"]}"/>'
    s+=r(1312,44,88,44,22,C['surface'])+f'<circle cx="1334" cy="66" r="16" fill="url(#vio)"/>'+h(1334,72,'B',15,'#fff','middle',700)+t(1360,71,'EN',13,800,C['ts'])
    return s
D={}
# Home
b=sidebar('Home')+topbar_d('Good evening, Bálint! 👋','Monday, 30 November · “Small steps, big wins.”')
b+=f'<rect x="300" y="124" width="520" height="200" rx="28" fill="url(#vio)" filter="url(#sh)"/>'+confetti(620,140,120,60,8,4)
b+=t(332,168,"TODAY'S PROGRESS",12,800,'#EDE9FE',extra='letter-spacing="1"')+h(332,226,'3 / 5 tasks',44,'#fff','start',700)+t(332,256,'Two more and today is a perfect day ✨',15,600,'#F5F3FF')
b+=r(332,276,150,30,15,'#ffffff',extra='fill-opacity="0.18"')+t(407,296,'+2 to perfect day',12.5,800,'#fff','middle')
b+=ring(722,224,66,0.6,C['greenl'],14,'#ffffff',0.22,True,26)
for i,(e,v,l,col) in enumerate([('🔥','7','day streak',C['gold']),('🎯','3','active goals',C['viol']),('🏆','12','achievements',C['greenl'])]):
    x=844+i*190; b+=r(x,124,174,200,28,C['surface'])+t(x+24,176,e,30)+h(x+24,250,v,40,C['tp'],'start',700)+t(x+24,278,l,14,700,C['tm'])+r(x+24,296,126,6,3,col,extra='fill-opacity="0.5"')
# tasks
b+=h(300,376,"Today's tasks",22,C['tp'],'start',600)+t(820,376,'View all',14,800,C['viol'],'end')
tasks=[('Morning 5k run','Run a half marathon','07:00','High',True),('Read chapter 4','Learn Spanish basics','Today 20:00','Medium',False),('Pay electricity bill','Home admin','Today','High',False),('Stretch for 10 minutes','Run a half marathon','Today','Low',True),('Duolingo lesson','Learn Spanish basics','Today','Low',True)]
for i,(n,g,d,p,dn) in enumerate(tasks):
    b+=task(300,396+i*78,520,n,g,d,p,dn,68)
# right column
b+=h(844,376,'Upcoming deadlines',22,C['tp'],'start',600)
for i,(dd,mm,n,g,col) in enumerate([('02','DEC','Submit Q4 report','Career',C['red']),('05','DEC','Book a dentist visit','Health',C['orange']),('12','DEC','Buy running shoes','Run a half marathon',C['sky'])]):
    y=396+i*72; b+=r(844,y,556,62,18,C['surface'])+r(860,y+10,42,42,12,col,extra='fill-opacity="0.16"')+h(881,y+31,dd,16,col,'middle',700)+t(881,y+46,mm,9.5,800,col,'middle')
    b+=t(918,y+28,n,15,700,C['tp'])+t(918,y+48,g,12.5,700,C['viol'])+ic('chevron',1364,y+19,24,C['tm'])
b+=h(844,644,'Active goals',22,C['tp'],'start',600)+t(1400,644,'See all',14,800,C['viol'],'end')
for i,(e,n,pct,due,gr) in enumerate([('🏃','Run a half marathon',0.68,'104 days left','vioh'),('🇪🇸','Learn Spanish basics',0.35,'3 days left','gold')]):
    x=844+i*286; b+=r(x,664,270,200,24,C['surface'])+r(x+20,x*0+684,44,44,14,C['elev'])+t(x+42,714,e,22,400,C['tp'],'middle')
    b+=ring(x+206,722,34,pct,C['greenl'] if i==0 else C['gold'],8,'#ffffff',0.1,True,15)
    b+=h(x+20,790,n,17,C['tp'],'start',600)+t(x+20,812,due,13,700,C['tm'])+bar(x+20,832,230,pct,gr,8)
D['01-desktop-home']=desktop(b)
# Goals
b=sidebar('My Goals')+topbar_d('My Goals','4 active · 1 overdue · 3 completed')
x=300
for lbl,a in [('All',True),('Active',False),('Completed',False),('Overdue',False),('Archived',False)]:
    s,w=chip(x,124,lbl,a); b+=s; x+=w+10
b+=r(1180,120,220,44,22,C['surface'],C['border'])+ic('sort',1196,130,22,C['tm'])+t(1228,147,'Sort: Deadline ▾',14,700,C['tp'])
cards=[('Run a half marathon','Custom goal · Health and fitness','🏃',0.68,'15 Mar 2027 · 104 days left','11 / 16 tasks','Headphones','vioh',None),
('Learn Spanish basics','Custom goal · Education','🇪🇸',0.35,'Due in 3 days','7 / 20 tasks','New game','gold',None),
('Renew passport','Simple goal · Personal development','🛂',0.0,'Was due 28 Nov','0 / 1 task',None,'vioh',('OVERDUE',C['red'])),
('Save for a trip to Lisbon','Custom goal · Finance','✈️',0.42,'1 Jun 2027 · 182 days left','5 / 12 tasks','Lisbon trip','vioh',None),
('Clean the garage','Custom goal · Home','🧹',0.8,'Due in 9 days','4 / 5 tasks','Pizza night','grn',None),
('Read 12 books','Custom goal · Personal development','📗',1.0,'Finished 20 Nov','12 / 12 tasks','Kindle','grn',('COMPLETED',C['green']))]
for i,c in enumerate(cards):
    x=300+(i%3)*372; y=188+(i//3)*176
    b+=goalcard(x,y,356,*c,hh=160)
b+=r(300,552,1100,150,28,'none',C['vio'],2,extra='stroke-dasharray="8 8"')+f'<circle cx="398" cy="627" r="40" fill="url(#vio)" filter="url(#sh)"/>'+ic('plus',380,609,36,'#fff',3)
b+=h(462,618,'Dream up something new ✨',22,C['tp'],'start',600)+t(462,646,'Simple goal for a quick win, or a custom goal with tasks and a reward.',15,600,C['ts'])
b+=btn(1150,601,220,'Create goal')
b+=t(300,752,'Tip: hover a card for Edit · Archive · Delete. Overdue goals float to the top when sorted by deadline.',13,600,C['tm'])
D['02-desktop-goals']=desktop(b)
# Goal details
b=sidebar('My Goals')+t(300,60,'My Goals  ›  Run a half marathon',14,700,C['tm'])
b+=r(300,84,700,250,28,C['surface'])+r(324,108,64,64,20,'url(#vio)')+t(356,152,'🏃',32,400,C['tp'],'middle')
b+=h(408,138,'Run a half marathon',28,C['tp'],'start',700)
b+=r(408,152,128,26,13,C['green'],extra='fill-opacity="0.16"')+t(472,169.5,'ACTIVE',11,800,C['green'],'middle',extra='letter-spacing="0.6"')+t(548,170,'Health and fitness · Custom goal',13,700,C['tm'])
b+=r(904,108,72,40,20,C['elev'])+ic('edit',916,116,22,C['tp'])+ic('more',944,116,22,C['tp'])
b+=ring(410,262,52,0.68,C['greenl'],14,'#ffffff',0.1,True,22)
for i,(v,l) in enumerate([('11 / 16','tasks done'),('104','days left'),('15 Mar','deadline')]):
    x=500+i*160; b+=h(x,256,v,26,C['tp'],'start',700)+t(x,282,l,13,700,C['tm'])
b+=r(1024,84,376,250,28,C['surface'],C['gold'],1.5)+f'<circle cx="1212" cy="170" r="70" fill="url(#glowg)"/>'+r(1172,120,80,80,24,'url(#gold)')+t(1212,174,'🎧',40,400,C['tp'],'middle')+r(1240,112,26,26,13,C['bg'])+ic('lock',1245,117,16,C['gold'])
b+=t(1212,230,'REWARD · LOCKED',11,800,C['gold'],'middle',extra='letter-spacing="1"')+h(1212,258,'New headphones',20,C['tp'],'middle',600)+t(1212,282,'5 tasks to go! You’ve got this. 💪',13,700,C['ts'],'middle')+bar(1064,302,296,0.68,'gold',8)
b+=h(300,384,'Tasks',22,C['tp'],'start',600)
x=380
for lbl,a in [('All',True),('To do',False),('Done',False)]:
    s,w=chip(x,358,lbl,a); b+=s; x+=w+8
b+=btn(860,354,140,'Add task','secondary',40,'plus')
tl=[('First 5 km run','Done 3 Nov','High',True),('Buy running shoes','Due 12 Dec','Medium',False),('10 km long run','Due 10 Jan','High',False),('15 km long run','Due 14 Feb','Medium',False),('Register for the race','Due 1 Mar','Low',False)]
for i,(n,d,p,dn) in enumerate(tl):
    y=408+i*76; b+=r(300,y,700,66,18,C['surface'])+ic('grip',314,y+21,24,C['tm'])+cb(348,y+20,dn)+t(390,y+39,n,15,700,C['tm'] if dn else C['tp'],extra='text-decoration="line-through"' if dn else '')
    b+=ic('calendar',640,y+24,16,C['tm'])+t(662,y+37,d,13,700,C['green'] if dn else C['tm'])+(ptag(860,y+22,p) if not dn else t(940,y+38,'✓ +1',13,800,C['green'],'end'))+ic('more',956,y+21,24,C['tm'])
b+=h(1024,384,'Activity',22,C['tp'],'start',600)
b+=r(1024,408,376,214,24,C['surface'])
import random; R=random.Random(5)
for wk in range(7):
    for d in range(7):
        v=R.random(); col=C['green'] if v>0.55 else (C['viod'] if v>0.3 else C['elev']); op='1' if v>0.75 else '0.6'
        b+=r(1046+wk*30,428+d*24,22,18,6,col,extra=f'fill-opacity="{op}"')
b+=t(1270,450,'This week',13,700,C['tm'])+h(1270,482,'+6 tasks',22,C['tp'],'start',700)+t(1270,508,'best week yet 🚀',13,700,C['greenl'])
b+=t(1270,560,'Completion',13,700,C['tm'])+h(1270,592,'4 / 5 on time',17,C['tp'],'start',600)
b+=r(1024,640,376,126,24,C['surface'])+t(1048,676,'📝 Notes',15,800,C['tp'])+t(1048,704,'Long runs on Saturdays. Rest day after.',13.5,600,C['ts'])+t(1048,726,'Target pace: 6:00/km by March.',13.5,600,C['ts'])
D['03-desktop-goal-details']=desktop(b)
import os
out=os.path.join(os.path.dirname(__file__),'..','desktop'); os.makedirs(out,exist_ok=True)
for k,v in D.items(): open(f'{out}/{k}.svg','w').write(v)
print(len(D))
