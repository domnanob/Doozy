import os
from lib import *
S={}
# 01 Welcome
b=f'<circle cx="195" cy="300" r="190" fill="url(#glow)"/>'
b+=logo(24,64,36,True,24)
b+=r(290,66,76,32,16,C['surface'],C['border'])+ic('globe',300,73,18,C['ts'])+t(324,87,'EN ▾',13,800,C['tp'])
# illustration: big ring with floating badges
b+=ring(195,290,92,0.72,C['greenl'],18,'#ffffff',0.08,True,40)
b+=t(195,322,'GOAL PROGRESS',10.5,800,C['ts'],'middle',extra='letter-spacing="1"')
b+=r(40,190,112,40,20,C['elev'])+t(96,215,'🔥 7 days',14,800,C['gold'],'middle')
b+=r(246,360,118,40,20,C['elev'])+t(305,385,'✅ +1 task',14,800,C['greenl'],'middle')
b+=r(258,176,92,40,20,C['elev'])+t(304,201,'🎁 Reward',13,800,C['tp'],'middle')
b+=r(36,372,108,40,20,C['elev'])+t(90,397,'🏆 Level up',13,800,C['viol'],'middle')
b+=confetti(20,140,70,200,8,7)+confetti(300,210,70,150,8,8)
b+=h(195,492,'Turn your goals',34,C['tp'],'middle',700)+h(195,530,'into achievements.',34,C['tp'],'middle',700)
b+=f'<rect x="88" y="538" width="214" height="8" rx="4" fill="{C["vio"]}" fill-opacity="0.45"/>'
b+=t(195,578,'Set a goal, break it into tasks and pick a reward.',15,500,C['ts'],'middle')+t(195,600,'Every tick fills your ring. Every win gets a party. 🎉',15,500,C['ts'],'middle')
b+=btn(24,640,342,'Create account')+btn(24,704,342,'I already have an account','secondary')
b+=t(195,790,'By continuing you agree to our Terms and Privacy Policy.',11.5,600,C['tm'],'middle')
S['01-welcome']=phone(b)
# 02 Register
b=topbar('',left='back')
b+=h(24,152,'Create your account ✨',28,C['tp'],'start',700)+t(24,180,'Takes 30 seconds. Your first win is close!',15,500,C['ts'])
b+=field(24,214,342,'Display name','Bálint',icon='user')
b+=field(24,296,342,'Email address','balint@example.com',state='ok',trail='check')
b+=field(24,378,342,'Password','••••••••••',icon='key',state='focus',trail='eye')
reqs=[('At least 8 characters',True),('One number',True),('One uppercase letter',False)]
for i,(q,ok) in enumerate(reqs):
    y=458+i*22
    b+=(f'<circle cx="32" cy="{y}" r="7" fill="{C["green"]}"/>'+ic('check',26,y-6,12,C['bg'],3.5)) if ok else f'<circle cx="32" cy="{y}" r="6" fill="none" stroke="{C["tm"]}" stroke-width="2"/>'
    b+=t(46,y+4.5,q,12.5,700,C['greenl'] if ok else C['tm'])
b+=field(24,530,342,'Confirm password','••••••••',icon='key',state='error',note='Passwords don’t match yet.')
b+=cb(24,636,True,22)+f'<text x="56" y="652" font-family="{BODY}" font-size="13.5" font-weight="600" fill="{C["ts"]}">I agree to the <tspan font-weight="800" fill="{C["viol"]}">Terms</tspan> and <tspan font-weight="800" fill="{C["viol"]}">Privacy Policy</tspan></text>'
b+=btn(24,690,342,'Create account')
b+=f'<text x="195" y="786" text-anchor="middle" font-family="{BODY}" font-size="14" font-weight="600" fill="{C["ts"]}">Already have an account? <tspan font-weight="800" fill="{C["viol"]}">Sign in</tspan></text>'
S['02-registration']=phone(b)
# 03 Login
b=f'<circle cx="195" cy="210" r="150" fill="url(#glow)"/>'+topbar('',left='back')
b+=logo(155,150,80,False)
b+=h(195,290,'Welcome back! 👋',28,C['tp'],'middle',700)+t(195,318,'Your streak missed you.',15,500,C['ts'],'middle')
b+=field(24,356,342,'Email address','balint@example.com')
b+=field(24,438,342,'Password','••••••••••',icon='key',trail='eye',state='error',note='Wrong email or password. Try again?')
b+=toggle(24,546,True)+t(84,565,'Remember me',14,700,C['tp'])+t(366,565,'Forgot password?',14,800,C['viol'],'end')
b+=btn(24,604,342,'Sign in')
b+=f'<text x="195" y="700" text-anchor="middle" font-family="{BODY}" font-size="14" font-weight="600" fill="{C["ts"]}">New to Doozy? <tspan font-weight="800" fill="{C["viol"]}">Create account</tspan></text>'
S['03-login']=phone(b)
# 04 Onboarding preferences
b=''
for i in range(3): b+=r(24+i*118,64,108,6,3,C['vio'] if i<2 else C['elev'])
b+=t(24,96,'STEP 2 OF 3',11,800,C['viol'],extra='letter-spacing="1"')+t(366,96,'Skip',14,800,C['tm'],'end')
b+=h(24,140,'Make it yours 🎨',28,C['tp'],'start',700)+t(24,168,'You can change all of this later in Settings.',15,500,C['ts'])
b+=t(24,214,'Language',15,800,C['tp'])+seg(24,226,342,['🇬🇧 English','🇭🇺 Magyar'],0,50)
b+=t(24,314,'Week starts on',15,800,C['tp'])+seg(24,326,342,['Monday','Sunday'],0,50)
b+=t(24,414,'Reminders',15,800,C['tp'])
for i,(ttl,sub,on) in enumerate([('Daily nudge','A gentle push at 9:00 to plan your day',True),('Deadline alerts','When a task is due tomorrow',True),('Celebrations','Tell me when I hit a streak milestone',False)]):
    y=428+i*78
    b+=r(24,y,342,68,18,C['surface'])+t(42,y+29,ttl,15,800,C['tp'])+t(42,y+50,sub,12.5,600,C['tm'])+toggle(300,y+20,on)
b+=btn(24,700,342,'Continue')
S['04-onboarding-preferences']=phone(b)
# 04b onboarding first goal
b=f'<circle cx="195" cy="300" r="170" fill="url(#glowg)"/>'
for i in range(3): b+=r(24+i*118,64,108,6,3,C['vio'])
b+=t(24,96,'STEP 3 OF 3',11,800,C['viol'],extra='letter-spacing="1"')+t(366,96,'Skip',14,800,C['tm'],'end')
b+=f'<circle cx="195" cy="270" r="88" fill="{C["surface"]}"/>'+t(195,300,'🎯',84,400,C['tp'],'middle')+confetti(60,150,270,230,20,11)
b+=h(195,410,'Ready for your first goal?',26,C['tp'],'middle',700)
b+=t(195,440,'Big or small, it all counts. Here are some ideas:',15,500,C['ts'],'middle')
ideas=[('🏃','Run a half marathon'),('📚','Read 12 books this year'),('💰','Save for a trip to Lisbon')]
for i,(e,s) in enumerate(ideas):
    y=466+i*64; b+=r(24,y,342,54,18,C['surface'],C['border'])+t(52,y+35,e,20,400,C['tp'],'middle')+t(76,y+33,s,15,700,C['tp'])+ic('plus',334,y+15,22,C['viol'])
b+=btn(24,680,342,'Create my first goal')+btn(24,742,342,'Maybe later','ghost',44)
S['04b-onboarding-first-goal']=phone(b)
# 05b Home empty state
b=t(24,92,'Good morning! ☀️',26,800,C['tp'],head=True)+t(24,116,'Tuesday, 1 December',14,600,C['ts'])
b+=f'<circle cx="340" cy="94" r="22" fill="url(#vio)"/>'+h(340,101,'B',18,'#fff','middle',700)
b+=f'<circle cx="195" cy="330" r="150" fill="url(#glow)"/>'
b+=f'<circle cx="195" cy="320" r="96" fill="none" stroke="{C["elev"]}" stroke-width="16" stroke-dasharray="6 10"/>'+t(195,350,'🌱',80,400,C['tp'],'middle')
b+=h(195,470,'Your journey starts here',24,C['tp'],'middle',700)
for i,l in enumerate(['A goal is something you want to achieve.','Break it into tasks, tick them off,','and unlock the reward you picked. 🎁']): b+=t(195,502+i*22,l,15,500,C['ts'],'middle')
b+=btn(48,590,294,'Create your first goal','primary',56,'plus')
b+=r(24,676,342,64,18,C['surface'])+t(44,703,'💡 Tip',13,800,C['gold'])+t(44,724,'Start small: “Drink 2L of water today” counts!',13,600,C['ts'])
S['05b-home-empty']=phone(b,nav='Home')
# 06 Goals overview
b=h(24,100,'My Goals',30,C['tp'],'start',700)+r(278,70,44,44,14,C['surface'])+ic('search',288,80,24)+r(326,70,44,44,14,C['surface'])+ic('sort',336,80,24)
x=24
for lbl,a in [('All',True),('Active',False),('Completed',False),('Overdue',False)]:
    s,w=chip(x,130,lbl,a); b+=s; x+=w+8
b+=t(24,198,'4 goals · sorted by deadline',13,700,C['tm'])+t(366,198,'Deadline ▾',13,800,C['viol'],'end')
b+=goalcard(24,214,342,'Run a half marathon','Custom goal · Health','🏃',0.68,'15 Mar 2027 · 104 days left','11 / 16 tasks','Headphones')
b+=goalcard(24,376,342,'Learn Spanish basics','Custom goal · Education','🇪🇸',0.35,'Due in 3 days','7 / 20 tasks',None,'gold',None)
b+=goalcard(24,538,342,'Renew passport','Simple goal · Personal','🛂',0.0,'Was due 28 Nov','0 / 1 task',None,'vioh',('OVERDUE',C['red']))
b+=r(24,700,342,52,22,C['surface'])+t(48,731,'📗',16)+t(76,731,'Read 12 books',15,700,C['tm'])+t(342,731,'COMPLETED ✓',11,800,C['green'],'end',extra='letter-spacing="0.5"')
S['06-goals-overview']=phone(b,nav='Goals')
# 07a Create goal type
b=topbar('New goal',left='x')
for i in range(5): b+=r(24+i*70,124,62,6,3,C['vio'] if i<1 else C['elev'])
b+=t(24,156,'STEP 1 OF 5 · TYPE',11,800,C['viol'],extra='letter-spacing="1"')
b+=h(24,198,'What kind of goal?',26,C['tp'],'start',700)
# simple
b+=r(24,224,342,196,24,C['surface'],C['border'],1.5)+r(44,244,56,56,18,C['elev'])+t(72,281,'⚡',28,400,C['tp'],'middle')
b+=h(44,336,'Simple goal',20,C['tp'],'start',600)+t(44,362,'One task, one deadline. Perfect for',14,600,C['ts'])+t(44,382,'quick wins like “Book a dentist visit”.',14,600,C['ts'])
b+=f'<circle cx="340" cy="252" r="12" fill="none" stroke="{C["tm"]}" stroke-width="2"/>'
# custom selected
b+=r(24,436,342,220,24,C['surface'],C['vio'],2.5,extra='filter="url(#sh)"')+r(44,456,56,56,18,'url(#vio)')+t(72,493,'🚀',28,400,C['tp'],'middle')
b+=f'<circle cx="340" cy="464" r="12" fill="{C["vio"]}"/>'+ic('check',332,456,16,'#fff',3.5)
b+=h(44,548,'Custom goal',20,C['tp'],'start',600)+t(44,574,'A bigger adventure made of many tasks,',14,600,C['ts'])+t(44,594,'with progress tracking and a reward.',14,600,C['ts'])
b+=r(44,612,120,26,13,C['gold'],extra='fill-opacity="0.16"')+t(104,630,'🎁 Reward ready',11.5,800,C['gold'],'middle')
b+=btn(24,700,342,'Next: details')
S['07a-create-goal-type']=phone(b)
# 07b Create goal tasks
b=topbar('New goal',left='back')
for i in range(5): b+=r(24+i*70,124,62,6,3,C['vio'] if i<3 else C['elev'])
b+=t(24,156,'STEP 3 OF 5 · TASKS',11,800,C['viol'],extra='letter-spacing="1"')
b+=h(24,198,'Break it down 🧩',26,C['tp'],'start',700)+t(24,224,'Run a half marathon · by 15 Mar 2027',14,700,C['ts'])
tl=[('Buy running shoes','12 Dec','Medium'),('First 5 km run','15 Dec','High'),('10 km long run','10 Jan','High'),('15 km long run','14 Feb','Medium'),('Register for the race','1 Mar','Low')]
for i,(n,d,p) in enumerate(tl):
    y=244+i*70
    b+=r(24,y,342,60,18,C['surface'])+ic('grip',34,y+18,24,C['tm'])+h(70,y+36,str(i+1),16,C['viol'],'middle',700)
    b+=t(90,y+27,n,15,700,C['tp'])+ic('calendar',90,y+36,14,C['tm'])+t(108,y+48,d,12.5,700,C['tm'])
    b+=ptag(366-24-len(p)*7.6-40,y+19,p)+ic('more',332,y+18,22,C['tm'])
b+=r(24,598,342,54,18,'none',C['vio'],2,extra='stroke-dasharray="6 6"')+ic('plus',120,613,24,C['viol'])+t(152,631,'Add a task',15,800,C['viol'])
b+=t(195,680,'Drag ⋮⋮ to reorder · task deadlines stay before the goal’s',12,600,C['tm'],'middle')
b+=btn(24,700,164,'Back','secondary')+btn(202,700,164,'Next: reward')
S['07b-create-goal-tasks']=phone(b)
# 07c reward step
b=topbar('New goal',left='back')
for i in range(5): b+=r(24+i*70,124,62,6,3,C['vio'] if i<4 else C['elev'])
b+=t(24,156,'STEP 4 OF 5 · REWARD (OPTIONAL)',11,800,C['viol'],extra='letter-spacing="1"')
b+=h(24,198,'Treat yourself 🎁',26,C['tp'],'start',700)+t(24,224,'What will you get when you cross the finish line?',14,600,C['ts'])
b+=f'<circle cx="195" cy="330" r="110" fill="url(#glowg)"/>'+r(115,252,160,150,30,'url(#gold)',extra='filter="url(#shg)"')+t(195,350,'🎧',72,400,C['tp'],'middle')+r(239,262,28,28,14,C['bg'])+ic('edit',245,268,16,C['gold'])
b+=field(24,426,342,'Reward','New noise-cancelling headphones',icon='gift',state='focus')
b+=field(24,508,342,'Note to future me (optional)','You earned every kilometre. 💪',icon='note')
b+=t(24,604,'Value (optional)',13,600,C['ts'])+r(24,614,164,50,14,C['surface'],C['border'])+t(44,645,'€ 250',15,700,C['tp'])
b+=btn(24,700,164,'Skip','secondary')+btn(202,700,164,'Review')
S['07c-create-goal-reward']=phone(b)
# 08b goal completed
b=f'<rect width="390" height="844" fill="url(#night)"/><circle cx="195" cy="290" r="200" fill="url(#glowg)"/>'+confetti(10,120,80,280,14,21)+confetti(300,120,80,280,14,22)+confetti(110,80,170,60,10,23)
b+=topbar('',left='x',right='more')
b+=ring(195,276,104,1.0,C['gold'],20,'#ffffff',0.1,False)+t(195,306,'🏆',86,400,C['tp'],'middle')
b+=t(195,420,'GOAL COMPLETE',12,800,C['gold'],'middle',extra='letter-spacing="2"')
b+=h(195,460,'You did it, Bálint! 🎉',30,C['tp'],'middle',700)
b+=t(195,490,'Run a half marathon · finished 14 Mar 2027',14,700,C['ts'],'middle')
for i,(v,l) in enumerate([('16/16','tasks'),('98','days'),('21🔥','best streak')]):
    x=24+i*118; b+=r(x,516,106,74,20,C['surface'])+h(x+53,552,v,22,C['tp'],'middle',700)+t(x+53,574,l,12,700,C['tm'],'middle')
b+=r(24,608,342,84,22,C['surface'],C['gold'],2)+r(40,622,56,56,18,'url(#gold)')+t(68,660,'🎧',28,400,C['tp'],'middle')
b+=t(110,640,'REWARD UNLOCKED',10.5,800,C['gold'],extra='letter-spacing="1"')+h(110,664,'New headphones',18,C['tp'],'start',600)+ic('unlock',326,638,24,C['gold'])
b+=btn(24,710,342,'Claim my reward','reward')+t(195,800,'Archive goal',14,800,C['tm'],'middle')
S['08b-goal-completed']=phone(b,bg='#14121C')
# 09 Task details
b=topbar('Task',left='back',right='more')
b+=r(24,128,342,170,26,C['surface'])
b+=cb(44,150,False,30)+h(88,173,'15 km long run',22,C['tp'],'start',600)
b+=r(88,190,180,26,13,C['vio'],extra='fill-opacity="0.16"')+t(102,207,'🏃 Run a half marathon ›',12,800,C['viol'])
b+=t(44,246,'Easy pace, 6:30/km. Water + a gel at km 10.',14,600,C['ts'])+t(44,268,'Route: Margaret Island loop × 3.',14,600,C['ts'])
rows=[('calendar','Deadline','Sat, 14 Feb · in 75 days',None),('flag','Priority',None,'Medium'),('target','Parent goal','Run a half marathon',None),('clock','Created','30 Nov 2026',None)]
for i,(icn,l,v,p) in enumerate(rows):
    y=316+i*58
    b+=r(24,y,342,50,16,C['surface'])+ic(icn,40,y+13,22,C['viol'])+t(74,y+31,l,14,700,C['ts'])
    b+=ptag(366-16-len(p)*7.6-24,y+14,p) if p else t(350,y+31,v,14,800,C['tp'],'end')
b+=t(24,566,'HISTORY',11,800,C['tm'],extra='letter-spacing="1"')
for i,(e,s,d) in enumerate([('✏️','Deadline moved from 7 Feb','2 Dec'),('➕','Task created','30 Nov')]):
    y=584+i*34; b+=t(28,y+16,e,14)+t(54,y+16,s,13.5,600,C['ts'])+t(366,y+16,d,12.5,700,C['tm'],'end')
b+=btn(24,664,342,'Mark as complete','success',54,'check')
b+=btn(24,730,164,'Edit','secondary',48)+btn(202,730,164,'Delete','danger',48)
S['09-task-details']=phone(b)
# 11 Rewards
b=r(326,70,44,44,14,C['surface'])+ic('x',336,80,24)+h(24,100,'Rewards',30,C['tp'],'start',700)+t(24,126,'Your treasure chest 🧰',15,600,C['ts'])
b+=r(24,146,342,96,24,'url(#gold)',extra='filter="url(#shg)"')+t(44,180,'READY TO CLAIM',11,800,C['bg'],extra='letter-spacing="1" fill-opacity="0.75"')
b+=h(44,210,'Weekend spa day 🧖',20,C['bg'],'start',700)+t(44,230,'Goal: Finish Q4 report',12.5,700,'#4A2A06')+r(262,180,86,36,18,C['bg'])+t(305,203,'Claim',14,800,C['gold'],'middle')
b+=t(24,276,'LOCKED · KEEP GOING',11,800,C['tm'],extra='letter-spacing="1"')
for i,(e,n,g,p) in enumerate([('🎧','Headphones','Half marathon',0.68),('✈️','Lisbon trip','Save €1,200',0.42),('🎮','New game','Learn Spanish',0.35),('🍕','Pizza night','Clean the garage',0.8)]):
    x=24+(i%2)*177; y=290+(i//2)*168
    b+=r(x,y,165,156,22,C['surface'])+r(x+14,y+14,52,52,16,C['elev'])+t(x+40,y+50,e,26,400,C['tp'],'middle')+ic('lock',x+127,y+18,22,C['tm'])
    b+=h(x+14,y+92,n,16,C['tp'],'start',600)+t(x+14,y+112,g,12,700,C['tm'])+bar(x+14,y+128,137,p,'gold',8)
b+=t(24,656,'CLAIMED',11,800,C['tm'],extra='letter-spacing="1"')
b+=r(24,670,342,64,18,C['surface'])+t(52,708,'👟',22,400,C['tp'],'middle')+t(76,698,'Running shoes',15,700,C['tp'])+t(76,718,'Claimed 3 Nov · Walk 100 km',12,700,C['tm'])+t(350,708,'✓',18,800,C['green'],'end')
S['11-rewards']=phone(b,nav=None)
# 12 Profile & settings
b=r(0,0,390,250,0,'url(#night)')+h(24,100,'Profile',30,C['tp'],'start',700)+r(326,70,44,44,14,C['surface'])+ic('bell',336,80,24)
b+=f'<circle cx="64" cy="168" r="40" fill="url(#vio)"/>'+h(64,181,'B',36,'#fff','middle',700)+f'<circle cx="94" cy="198" r="13" fill="{C["gold"]}" stroke="{C["bg"]}" stroke-width="3"/>'+t(94,203,'7',12,800,C['bg'],'middle')
b+=h(122,162,'Bálint',22,C['tp'],'start',600)+t(122,186,'Member since Nov 2026',13,700,C['tm'])
for i,(v,l) in enumerate([('7🔥','day streak'),('3','goals done'),('42','tasks done')]):
    x=24+i*118; b+=r(x,224,106,70,20,C['surface'])+h(x+53,258,v,20,C['tp'],'middle',700)+t(x+53,280,l,12,700,C['tm'],'middle')
b+=t(24,330,'SETTINGS',11,800,C['tm'],extra='letter-spacing="1"')
b+=r(24,344,342,72,18,C['surface'])+ic('globe',40,358,22,C['viol'])+t(74,374,'Language · Nyelv',15,700,C['tp'])+seg(74,384,276,['🇬🇧 English','🇭🇺 Magyar'],0,28).replace('font-size="14"','font-size="12"')
items=[('moon','Theme','Dark',None),('calendar','Week starts on','Monday',None),('bell','Notifications',None,True),('gift','Rewards & achievements','',None),('key','Account & privacy','',None)]
for i,(icn,l,v,tg) in enumerate(items):
    y=426+i*56
    b+=r(24,y,342,48,16,C['surface'])+ic(icn,40,y+12,22,C['viol'])+t(74,y+29,l,15,700,C['tp'])
    if tg is not None: b+=toggle(304,y+10,tg)
    else: b+=(t(326,y+29,v,14,700,C['tm'],'end') if v else '')+ic('chevron',332,y+12,22,C['tm'])
b+=ic('logout',24,712,20,C['red'])+t(52,728,'Sign out',15,800,C['red'])+t(366,728,'v1.0 · Made with 💜',12,700,C['tm'],'end')
S['12-profile-settings']=phone(b,nav='Profile')
import os
out=os.path.join(os.path.dirname(__file__),'..','mobile'); os.makedirs(out,exist_ok=True)
for k,v in S.items(): open(f'{out}/{k}.svg','w').write(v)
print(len(S))
