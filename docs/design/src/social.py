"""Screens for the pet, friends, shared goals and challenges (mobile and desktop).

Run: python3 social.py  (writes into ../mobile and ../desktop)
"""
import os
from lib import *

# ───────────── shared pieces ─────────────
PETS = {
    'fox':   dict(fur='#FB923C', dark='#C2410C', light='#FFF7ED', ear='tri'),
    'cat':   dict(fur='#A78BFA', dark='#6D28D9', light='#F5F3FF', ear='cat'),
    'dog':   dict(fur='#D6A26B', dark='#8B5A2B', light='#FDF2E3', ear='flop'),
    'panda': dict(fur='#F5F3FF', dark='#1E1B2A', light='#FFFFFF', ear='round'),
    'bunny': dict(fur='#F9A8D4', dark='#BE185D', light='#FFF1F7', ear='long'),
}
MOOD = {  # label, colour, emoji
    'happy': ('Happy', C['greenl'], '😄'),
    'okay':  ('Okay', C['sky'], '🙂'),
    'sad':   ('Sad', C['orange'], '😢'),
    'sick':  ('Sick', C['red'], '🤒'),
}


def pet(cx, cy, s=120, mood='happy', kind='fox'):
    """A round little animal, drawn in a 100-unit box centred on (cx, cy)."""
    p = PETS[kind]; k = s / 100; fur, dark, light = p['fur'], p['dark'], p['light']
    ink = '#1E1B2A'
    g = f'<g transform="translate({cx} {cy}) scale({k})">'
    g += '<ellipse cx="0" cy="46" rx="30" ry="6" fill="#000" fill-opacity="0.25"/>'
    # body + feet
    g += f'<ellipse cx="0" cy="26" rx="26" ry="20" fill="{fur}"/><ellipse cx="0" cy="30" rx="15" ry="13" fill="{light}"/>'
    g += f'<ellipse cx="-12" cy="44" rx="8" ry="5" fill="{dark}"/><ellipse cx="12" cy="44" rx="8" ry="5" fill="{dark}"/>'
    if kind == 'fox':
        g += f'<path d="M22 30c18-2 26-16 20-26-4 10-12 14-22 12z" fill="{fur}"/><path d="M38 8c4-2 6-6 4-4-2 4-6 6-10 6z" fill="{light}"/>'
    # ears (behind head)
    e = p['ear']
    if e in ('tri', 'cat'):
        hgt = 34 if e == 'tri' else 28
        g += f'<path d="M-34 -14 L-28 -{hgt+14} L-8 -26z" fill="{fur}"/><path d="M34 -14 L28 -{hgt+14} L8 -26z" fill="{fur}"/>'
        g += f'<path d="M-28 -18 L-26 -{hgt+6} L-14 -26z" fill="{dark}" fill-opacity="0.55"/><path d="M28 -18 L26 -{hgt+6} L14 -26z" fill="{dark}" fill-opacity="0.55"/>'
    elif e == 'long':
        g += f'<ellipse cx="-14" cy="-50" rx="9" ry="24" fill="{fur}" transform="rotate(-10 -14 -50)"/><ellipse cx="14" cy="-50" rx="9" ry="24" fill="{fur}" transform="rotate(10 14 -50)"/>'
        g += f'<ellipse cx="-14" cy="-48" rx="4.5" ry="17" fill="{light}" transform="rotate(-10 -14 -48)"/><ellipse cx="14" cy="-48" rx="4.5" ry="17" fill="{light}" transform="rotate(10 14 -48)"/>'
    elif e == 'round':
        g += f'<circle cx="-26" cy="-26" r="11" fill="{dark}"/><circle cx="26" cy="-26" r="11" fill="{dark}"/>'
    # head
    g += f'<ellipse cx="0" cy="-6" rx="38" ry="32" fill="{fur}"/>'
    if kind in ('fox', 'dog', 'cat', 'bunny'):
        g += f'<ellipse cx="0" cy="6" rx="22" ry="16" fill="{light}"/>'
    if e == 'flop':
        g += f'<ellipse cx="-36" cy="-8" rx="10" ry="20" fill="{dark}" transform="rotate(18 -36 -8)"/><ellipse cx="36" cy="-8" rx="10" ry="20" fill="{dark}" transform="rotate(-18 36 -8)"/>'
    if kind == 'panda':
        g += f'<ellipse cx="-14" cy="-6" rx="10" ry="12" fill="{dark}" transform="rotate(20 -14 -6)"/><ellipse cx="14" cy="-6" rx="10" ry="12" fill="{dark}" transform="rotate(-20 14 -6)"/>'
    if mood == 'sick':
        g += f'<ellipse cx="0" cy="-6" rx="38" ry="32" fill="#4ADE80" fill-opacity="0.22"/>'
    eye = '#fff' if kind == 'panda' else ink
    # eyes
    if mood == 'happy':
        g += f'<path d="M-20 -6q6-8 12 0M8 -6q6-8 12 0" fill="none" stroke="{eye}" stroke-width="3.6" stroke-linecap="round"/>'
    elif mood == 'okay':
        g += f'<circle cx="-14" cy="-6" r="4.6" fill="{eye}"/><circle cx="14" cy="-6" r="4.6" fill="{eye}"/>'
        if kind != 'panda': g += '<circle cx="-12.5" cy="-7.5" r="1.6" fill="#fff"/><circle cx="15.5" cy="-7.5" r="1.6" fill="#fff"/>'
    elif mood == 'sad':
        g += f'<circle cx="-14" cy="-4" r="4.2" fill="{eye}"/><circle cx="14" cy="-4" r="4.2" fill="{eye}"/>'
        g += f'<path d="M-22 -16l10 4M22 -16l-10 4" stroke="{dark if kind!="panda" else ink}" stroke-width="3" stroke-linecap="round"/>'
        g += f'<path d="M-17 2c-3 5-3 8 0 9 3-1 3-4 0-9z" fill="{C["sky"]}"/>'
    else:  # sick
        g += f'<path d="M-20 -4h11M9 -4h11" stroke="{eye}" stroke-width="3.4" stroke-linecap="round"/>'
    # blush
    if mood in ('happy', 'okay'):
        g += f'<ellipse cx="-24" cy="6" rx="6" ry="4" fill="{C["pink"]}" fill-opacity="0.6"/><ellipse cx="24" cy="6" rx="6" ry="4" fill="{C["pink"]}" fill-opacity="0.6"/>'
    # nose + mouth
    g += f'<ellipse cx="0" cy="4" rx="4.5" ry="3.4" fill="{ink}"/>'
    if mood == 'happy':
        g += f'<path d="M-8 9q8 12 16 0z" fill="{ink}"/><path d="M-4 13q4 4 8 0" fill="{C["pink"]}"/>'
    elif mood == 'okay':
        g += f'<path d="M-6 10q3 3 6 0q3 3 6 0" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>'
    elif mood == 'sad':
        g += f'<path d="M-6 14q6-6 12 0" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round"/>'
    else:
        g += f'<path d="M-7 13q2-3 4 0t4 0t4 0" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>'
        # thermometer + ice pack
        g += f'<g transform="rotate(25 14 16)"><rect x="10" y="12" width="5" height="22" rx="2.5" fill="#fff"/><circle cx="12.5" cy="12" r="4" fill="{C["red"]}"/></g>'
        g += f'<rect x="-22" y="-44" width="44" height="12" rx="6" fill="{C["sky"]}" fill-opacity="0.85"/>'
    if mood == 'happy':
        g += f'<path d="M-50 -30l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" fill="{C["gold"]}"/><path d="M48 -40l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="{C["gold"]}"/>'
    return g + '</g>'


def av(cx, cy, rad, letter, col, ring=None):
    s = ''
    if ring: s += f'<circle cx="{cx}" cy="{cy}" r="{rad+3}" fill="{ring}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{col}"/>' + h(cx, cy + rad * 0.36, letter, rad * 1.0, '#fff', 'middle', 700)
    return s


FR = {'B': C['vio'], 'A': C['pink'], 'M': C['sky'], 'D': C['green'], 'L': C['orange']}


def stack(x, cy, letters, rad=13, bg=C['surface']):
    s = ''
    for i, l in enumerate(letters):
        s += av(x + i * (rad * 1.5) + rad, cy, rad, l[0], FR[l], bg)
    return s


def tick(cx, cy, done, rad=9):
    if done: return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{C["green"]}"/>' + ic('check', cx - rad * 0.7, cy - rad * 0.7, rad * 1.4, C['bg'], 3.4)
    return f'<circle cx="{cx}" cy="{cy}" r="{rad-1.2}" fill="none" stroke="{C["tm"]}" stroke-width="2"/>'


def pill(x, y, label, col, w=None, hh=24, size=11):
    w = w or (len(label) * 6.6 + 20)
    return r(x, y, w, hh, hh / 2, col, extra='fill-opacity="0.16"') + t(x + w / 2, y + hh / 2 + size * 0.36, label, size, 800, col, 'middle', extra='letter-spacing="0.4"'), w


def tabbar2(active):
    """Mobile nav with Friends: Home · Goals · (+) · Friends · Activity. Profile opens from the avatar."""
    s = r(0, 760, 390, 84, 0, C['inset']) + f'<line x1="0" y1="760" x2="390" y2="760" stroke="{C["border"]}"/>'
    for icn, lbl, x in [('home', 'Home', 47), ('target', 'Goals', 125), ('user-plus', 'Friends', 265), ('activity', 'Activity', 343)]:
        col = C['viol'] if lbl == active else C['tm']
        s += ic(icn, x - 12, 774, 24, col, 2.2 if lbl == active else 2) + t(x, 814, lbl, 11.5, 800 if lbl == active else 600, col, 'middle')
        if lbl == active: s += r(x - 14, 764, 28, 4, 2, C['viol'])
        if lbl == 'Friends': s += f'<circle cx="{x+12}" cy="776" r="8" fill="{C["pink"]}"/>' + t(x + 12, 780, '2', 10, 800, '#fff', 'middle')
    s += f'<circle cx="195" cy="776" r="30" fill="url(#vio)" filter="url(#sh)"/><circle cx="195" cy="776" r="30" fill="none" stroke="{C["bg"]}" stroke-width="5"/>' + ic('plus', 181, 762, 28, '#fff', 3)
    return s


def phone2(body, nav=None, bg=C['bg']):
    s = phone(body, nav=None, bg=bg)
    if nav: s = s.replace('</g></svg>', tabbar2(nav) + '</g></svg>')
    return s


def bubble(x, y, w, hh, lines, tail='left', size=14):
    s = r(x, y, w, hh, 18, C['elev'])
    if tail == 'left': s += f'<path d="M{x} {y+hh-26} l-12 10 l14 2z" fill="{C["elev"]}"/>'
    for i, l in enumerate(lines): s += t(x + 16, y + 26 + i * 20, l, size, 700, C['tp'])
    return s


def section_label(x, y, s): return t(x, y, s, 11, 800, C['tm'], extra='letter-spacing="1"')


S = {}
# ───────────── Mobile ─────────────
# 04c Pick your pet
b = f'<circle cx="195" cy="250" r="160" fill="url(#glowg)"/>' + topbar('', left='back')
b += h(24, 160, 'Pick your buddy 🐾', 28, C['tp'], 'start', 700) + t(24, 188, 'It lives on Home and cheers you on.', 14.5, 500, C['ts'])
kinds = [('fox', 'Fox'), ('cat', 'Cat'), ('dog', 'Dog'), ('panda', 'Panda'), ('bunny', 'Bunny')]
for i, (k, l) in enumerate(kinds):
    col, row = (i % 3, i // 3)
    x = 24 + col * 117 if row == 0 else 82 + (i - 3) * 117
    y = 214 + row * 156
    sel = k == 'fox'
    b += r(x, y, 108, 144, 24, C['surface'], C['vio'] if sel else C['border'], 2.5 if sel else 1)
    b += pet(x + 54, y + 66, 74, 'happy' if sel else 'okay', k) + t(x + 54, y + 128, l, 14, 800, C['tp'] if sel else C['ts'], 'middle')
    if sel: b += f'<circle cx="{x+94}" cy="{y+16}" r="12" fill="{C["vio"]}"/>' + ic('check', x + 86, y + 8, 16, '#fff', 3)
b += field(24, 552, 342, 'Give it a name (optional)', 'Mochi', icon='edit')
b += t(24, 650, 'You can change your pet later in Profile.', 12.5, 600, C['tm'])
b += btn(24, 690, 342, 'Meet Mochi')
S['04c-pick-pet'] = phone2(b)

# 05c Home with pet
b = t(24, 92, 'Good evening! 🌙', 26, 800, C['tp'], head=True) + t(24, 116, 'Monday, 30 November', 14, 600, C['ts'])
b += av(340, 94, 22, 'B', C['vio'])
b += f'<rect x="24" y="136" width="342" height="214" rx="28" fill="url(#night)" stroke="{C["border"]}"/>'
b += f'<circle cx="104" cy="252" r="80" fill="url(#glowg)"/>' + pet(104, 246, 128, 'happy', 'fox')
b += bubble(186, 156, 164, 84, ['3 of 5 done!', 'Two more and I do', 'a happy dance 💃'], size=13)
s_, w_ = pill(186, 256, '😄 MOCHI IS HAPPY', C['greenl']); b += s_
b += t(186, 304, "Today's progress", 12, 700, C['ts']) + t(350, 304, '3 / 5', 12, 800, C['tp'], 'end') + bar(186, 314, 164, 0.6, 'grn', 8)
b += h(24, 392, "Today's tasks", 20, C['tp'], 'start', 600) + t(366, 392, 'View all', 13, 800, C['viol'], 'end')
b += task(24, 408, 342, 'Morning 5k run', 'Run a half marathon', '07:00', 'High', True)
b += r(24, 484, 342, 68, 18, C['surface']) + cb(40, 505, False) + t(80, 513, 'Clean the windows', 15, 700, C['tp'])
b += t(80, 534, 'Spring cleaning', 12.5, 700, C['viol']) + t(184, 534, '· Everyone', 12.5, 600, C['tm']) + stack(282, 518, ['A', 'M', 'B'], 11)
b += r(24, 560, 342, 68, 18, C['surface']) + cb(40, 581, False) + t(80, 589, 'Read chapter 4', 15, 700, C['tp'])
b += t(80, 610, 'Versus Anna', 12.5, 700, C['pink']) + t(162, 610, '· You 4 – 3 Anna', 12.5, 600, C['tm']) + t(350, 600, '⚔️', 18, 400, C['tp'], 'end')
b += r(24, 640, 342, 104, 22, C['vio'], C['vio'], 1.5, extra='fill-opacity="0.14"') + av(58, 676, 18, 'A', C['pink'])
b += t(86, 670, 'Anna dared you! 🎯', 15, 800, C['tp']) + t(86, 690, '“Read 12 books” · she promises a new game', 12.5, 600, C['ts'])
b += r(86, 704, 120, 30, 15, 'url(#vioh)') + t(146, 724, 'See the dare', 13, 800, '#fff', 'middle') + r(214, 704, 84, 30, 15, C['elev']) + t(256, 724, 'Later', 13, 800, C['ts'], 'middle')
S['05c-home-pet'] = phone2(b, nav='Home')

# 05d Pet moods
b = topbar('Mochi', left='back', right='edit')
b += f'<circle cx="195" cy="220" r="110" fill="url(#glowg)"/>' + pet(195, 214, 150, 'happy', 'fox')
b += h(195, 336, 'Mochi feels what you do', 22, C['tp'], 'middle', 700) + t(195, 362, 'Its mood follows your tasks. No guilt, just a nudge.', 13.5, 600, C['ts'], 'middle')
rules = [('happy', 'Everything due', 'today is done'), ('okay', "Today isn't over", 'or nothing is due'), ('sad', 'Yesterday had tasks', 'and none got done'), ('sick', '2+ missed days in', 'a row. One tick helps!')]
for i, (m, l1, l2) in enumerate(rules):
    x = 24 + (i % 2) * 177; y = 384 + (i // 2) * 176
    lbl, col, emo = MOOD[m]
    b += r(x, y, 165, 164, 22, C['surface'], col if m == 'happy' else None, 2) + pet(x + 82, y + 58, 74, m, 'fox')
    b += t(x + 82, y + 118, f'{emo} {lbl}', 14, 800, col, 'middle') + t(x + 82, y + 137, l1, 11.5, 600, C['ts'], 'middle') + t(x + 82, y + 152, l2, 11.5, 600, C['ts'], 'middle')
b += btn(24, 744, 342, 'Change pet', 'secondary', 48)
S['05d-pet-moods'] = phone2(b)

# 07d Create goal: who's in?
b = topbar('New goal', left='x')
for i in range(6): b += r(24 + i * 58, 124, 52, 6, 3, C['vio'] if i < 1 else C['elev'])
b += t(24, 156, "STEP 1 OF 6 · WHO'S IN", 11, 800, C['viol'], extra='letter-spacing="1"')
b += h(24, 196, "Who's in? 🤝", 26, C['tp'], 'start', 700)
modes = [('🙋', 'Just me', 'A personal goal, like before.', False),
         ('🤝', 'With friends', 'Share the tasks and one reward.', True),
         ('⚔️', 'Versus', 'Same tasks, the best one wins.', False),
         ('🎯', 'Dare a friend', 'They do it, you give the reward.', False)]
y = 216
for e, l, d, sel in modes:
    hh = 150 if sel else 70
    b += r(24, y, 342, hh, 20, C['surface'], C['vio'] if sel else C['border'], 2 if sel else 1)
    b += r(40, y + 13, 44, 44, 14, C['elev']) + t(62, y + 43, e, 22, 400, C['tp'], 'middle')
    b += t(98, y + 32, l, 16, 800, C['tp']) + t(98, y + 52, d, 12.5, 600, C['tm'])
    b += (f'<circle cx="344" cy="{y+35}" r="11" fill="{C["vio"]}"/>' + ic('check', 336, y + 27, 16, '#fff', 3)) if sel else f'<circle cx="344" cy="{y+35}" r="10" fill="none" stroke="{C["tm"]}" stroke-width="2"/>'
    if sel:
        b += t(40, y + 90, 'Invite friends', 12.5, 700, C['ts'])
        x = 40
        for lt, name in [('A', 'Anna'), ('M', 'Máté')]:
            w = 104; b += r(x, y + 102, w, 34, 17, C['vio'], extra='fill-opacity="0.18"') + av(x + 17, y + 119, 12, lt[0], FR[lt]) + t(x + 36, y + 124, name, 13, 800, C['tp']) + ic('x', x + w - 22, y + 111, 16, C['ts'], 2.4)
            x += w + 8
        b += r(x, y + 102, 34, 34, 17, C['elev']) + ic('plus', x + 7, y + 109, 20, C['viol'], 2.6)
    y += hh + 10
b += t(24, 664, 'Friends get an invite and can accept or decline.', 12.5, 600, C['tm'])
b += btn(24, 690, 342, 'Next: details')
S['07d-create-goal-who'] = phone2(b)

# 13 Friends
b = h(24, 100, 'Friends', 30, C['tp'], 'start', 700) + r(326, 70, 44, 44, 14, C['surface']) + ic('user-plus', 336, 80, 24)
b += r(24, 124, 342, 48, 24, C['surface'], C['border']) + ic('search', 40, 136, 22, C['tm']) + t(72, 154, 'Find friends by username', 14.5, 600, C['tm'])
b += section_label(24, 202, 'INVITES · 2')
b += r(24, 214, 342, 90, 20, C['surface'], C['pink'], 1.5) + av(56, 246, 18, 'A', C['pink']) + t(84, 240, 'Anna dared you 🎯', 15, 800, C['tp']) + t(84, 260, 'Read 12 books · reward: a new game', 12.5, 600, C['ts'])
b += r(84, 266, 88, 30, 15, 'url(#vioh)') + t(128, 286, 'Accept', 13, 800, '#fff', 'middle') + r(180, 266, 88, 30, 15, C['elev']) + t(224, 286, 'Decline', 13, 800, C['ts'], 'middle')
b += r(24, 312, 342, 70, 20, C['surface']) + av(56, 347, 18, 'M', C['sky']) + t(84, 342, 'Máté: Spring cleaning 🏡', 15, 800, C['tp']) + t(84, 362, 'Shared goal · 3 members', 12.5, 600, C['ts']) + ic('chevron', 334, 335, 22, C['tm'])
b += section_label(24, 412, 'REQUESTS · 1')
b += r(24, 424, 342, 64, 20, C['surface']) + av(56, 456, 18, 'D', C['green']) + t(84, 452, 'Dóra', 15, 800, C['tp']) + t(84, 471, '@dora.k', 12.5, 600, C['tm'])
b += r(236, 441, 58, 30, 15, 'url(#vioh)') + ic('check', 253, 444, 24, '#fff', 2.6) + r(300, 441, 50, 30, 15, C['elev']) + ic('x', 313, 444, 24, C['ts'], 2.4)
b += section_label(24, 518, 'YOUR FRIENDS · 3')
for i, (lt, n, hnd, streak) in enumerate([('A', 'Anna', '@anna', '12'), ('M', 'Máté', '@mate', '5'), ('L', 'Lili', '@lili', '0')]):
    y = 530 + i * 72
    b += r(24, y, 342, 62, 18, C['surface']) + av(56, y + 31, 18, lt[0], FR[lt]) + t(84, y + 27, n, 15, 800, C['tp']) + t(84, y + 47, hnd + (f' · 🔥 {streak}' if streak != '0' else ' · no streak yet'), 12.5, 600, C['tm'])
    b += r(256, y + 15, 96, 32, 16, C['elev'], C['border']) + t(304, y + 36, '⚔️ Challenge', 12, 800, C['tp'], 'middle')
S['13-friends'] = phone2(b, nav='Friends')

# 15 Shared goal details
b = topbar('Shared goal', left='back', right='more')
b += r(24, 124, 342, 176, 26, C['surface']) + r(40, 140, 52, 52, 16, C['elev']) + t(66, 176, '🏡', 26, 400, C['tp'], 'middle')
b += h(106, 162, 'Spring cleaning', 20, C['tp'], 'start', 600) + t(106, 184, 'Shared · due 31 Mar', 12.5, 700, C['tm'])
b += ring(318, 170, 30, 0.58, C['greenl'], 8, '#ffffff', 0.1, True, 14)
for i, (lt, n, d, tot) in enumerate([('B', 'You', 4, 6), ('A', 'Anna', 3, 5), ('M', 'Máté', 2, 5)]):
    y = 214 + i * 28
    b += av(52, y + 6, 11, lt[0], FR[lt]) + t(72, y + 11, n, 13, 800, C['tp']) + bar(130, y + 2, 170, d / tot, 'grn', 8) + t(350, y + 11, f'{d}/{tot}', 12, 800, C['ts'], 'end')
b += h(24, 334, 'Tasks', 20, C['tp'], 'start', 600) + t(366, 334, '9 of 16 ticks', 13, 700, C['tm'], 'end')
rows = [('Clean the windows', 'Everyone', [True, True, False]), ('Buy paint', 'Anna', [True]), ('Fix the shelf', 'You', [False]), ('Sort the garage', 'Everyone', [True, False, False])]
y = 350
for ti, who, ticks in rows:
    b += r(24, y, 342, 70, 18, C['surface']) + t(40, y + 30, ti, 15, 700, C['tp'])
    col = C['viol'] if who == 'Everyone' else (C['pink'] if who == 'Anna' else C['greenl'])
    s_, w_ = pill(40, y + 40, ('👥 ' if who == 'Everyone' else '👤 ') + who.upper(), col, hh=20, size=10); b += s_
    if who == 'Everyone':
        for j, (lt, dn) in enumerate(zip(['B', 'A', 'M'], ticks)):
            cx = 262 + j * 32
            b += av(cx, y + 35, 13, lt[0], FR[lt]) + (f'<circle cx="{cx+10}" cy="{y+46}" r="7" fill="{C["green"]}" stroke="{C["surface"]}" stroke-width="2"/>' if dn else '')
    else:
        b += cb(326, y + 22, ticks[0])
    y += 78
b += r(24, 666, 342, 76, 22, C['gold'], C['gold'], 1.5, extra='fill-opacity="0.12"') + r(40, 680, 48, 48, 14, 'url(#gold)') + t(64, 713, '🍕', 24, 400, C['tp'], 'middle')
b += t(100, 700, 'SHARED REWARD', 10.5, 800, C['gold'], extra='letter-spacing="1"') + t(100, 720, 'Pizza night together', 15, 800, C['tp']) + ic('lock', 330, 692, 22, C['gold'])
S['15-shared-goal'] = phone2(b)

# 16 Versus challenge
b = topbar('Versus', left='back', right='more')
b += f'<rect x="24" y="124" width="342" height="232" rx="28" fill="url(#night)" stroke="{C["border"]}"/>'
b += t(195, 156, '📚 Read 12 books', 15, 800, C['tp'], 'middle') + t(195, 176, 'First to finish wins · 21 days left', 12.5, 600, C['ts'], 'middle')
b += ring(102, 254, 46, 0.42, C['greenl'], 10, '#ffffff', 0.1, False) + av(102, 254, 30, 'B', C['vio'])
b += ring(288, 254, 46, 0.33, C['pink'], 10, '#ffffff', 0.1, False) + av(288, 254, 30, 'A', C['pink'])
b += t(102, 206, '👑', 20, 400, C['tp'], 'middle') + h(195, 264, 'VS', 26, C['gold'], 'middle', 700)
b += h(102, 330, '5 / 12', 18, C['tp'], 'middle', 700) + t(102, 346, 'You', 12, 700, C['ts'], 'middle') + h(288, 330, '4 / 12', 18, C['tp'], 'middle', 700) + t(288, 346, 'Anna', 12, 700, C['ts'], 'middle')
b += h(24, 392, 'Tasks', 20, C['tp'], 'start', 600) + t(296, 392, 'You', 12, 800, C['ts'], 'middle') + t(340, 392, 'Anna', 12, 800, C['ts'], 'middle')
for i, (n, me, her) in enumerate([('Book 5: Dune', True, True), ('Book 6: Circe', True, False), ('Book 7: Educated', False, False), ('Book 8: Project Hail Mary', False, False)]):
    y = 406 + i * 60
    b += r(24, y, 342, 52, 16, C['surface']) + t(40, y + 32, n, 14.5, 700, C['tp']) + tick(296, y + 26, me, 11) + tick(340, y + 26, her, 11)
b += t(24, 664, '🔒 Tasks are locked while the challenge runs.', 12.5, 600, C['tm'])
b += r(24, 680, 342, 64, 20, C['gold'], C['gold'], 1.5, extra='fill-opacity="0.12"') + t(44, 707, 'PRIZE FOR THE WINNER', 10.5, 800, C['gold'], extra='letter-spacing="1"') + t(44, 728, 'Loser buys coffee ☕', 15, 800, C['tp'])
S['16-versus'] = phone2(b)

# 17 Dare invite
b = f'<circle cx="195" cy="210" r="170" fill="url(#glow)"/>' + topbar('', left='x')
b += av(195, 180, 46, 'A', C['pink'], C['bg']) + f'<circle cx="232" cy="214" r="18" fill="{C["gold"]}" stroke="{C["bg"]}" stroke-width="4"/>' + t(232, 221, '🎯', 18, 400, C['tp'], 'middle')
b += h(195, 274, 'Anna dares you!', 28, C['tp'], 'middle', 700) + t(195, 300, "She won't compete. She just cheers, and pays up.", 13.5, 600, C['ts'], 'middle')
b += r(24, 326, 342, 196, 24, C['surface']) + r(40, 342, 44, 44, 14, C['elev']) + t(62, 372, '📚', 22, 400, C['tp'], 'middle')
b += h(98, 362, 'Read 12 books', 18, C['tp'], 'start', 600) + t(98, 381, 'Custom goal · by 31 Mar · 12 tasks', 12.5, 700, C['tm'])
for i, n in enumerate(['Book 1: The Hobbit', 'Book 2: Normal People', 'Book 3: Atomic Habits']):
    y = 404 + i * 34; b += cb(40, y, False, 22) + t(74, y + 16, n, 14, 600, C['ts'])
b += t(40, 512, '+ 9 more tasks', 12.5, 800, C['viol'])
b += r(24, 536, 342, 92, 24, 'url(#gold)', extra='filter="url(#shg)"') + t(44, 568, 'ANNA PROMISES YOU', 11, 800, C['bg'], extra='letter-spacing="1" fill-opacity="0.75"')
b += h(44, 598, 'A new game of your choice 🎮', 18, C['bg'], 'start', 700) + t(44, 617, 'Unlocks when you tick the last task', 12.5, 700, '#4A2A06')
b += btn(24, 650, 342, 'Accept the dare') + btn(24, 712, 342, 'Not this time', 'ghost', 44)
S['17-dare-invite'] = phone2(b)

# 18 Challenge won
b = f'<circle cx="195" cy="300" r="200" fill="url(#glowg)"/>' + confetti(20, 90, 350, 330, 40, 21) + topbar('', left='x')
b += av(195, 280, 72, 'B', C['vio'], C['gold']) + t(195, 196, '👑', 44, 400, C['tp'], 'middle')
b += t(195, 400, 'VERSUS WON', 12, 800, C['gold'], 'middle', extra='letter-spacing="2"') + h(195, 440, 'You beat Anna! 🏆', 30, C['tp'], 'middle', 700)
b += t(195, 468, 'Read 12 books · finished 3 days before her', 14, 600, C['ts'], 'middle')
for i, (v, l) in enumerate([('12/12', 'you'), ('9/12', 'Anna'), ('18', 'days')]):
    x = 24 + i * 118; b += r(x, 496, 106, 70, 20, C['surface']) + h(x + 53, 530, v, 20, C['tp'], 'middle', 700) + t(x + 53, 552, l, 12, 700, C['tm'], 'middle')
b += r(24, 584, 342, 70, 20, C['surface'], C['gold'], 2) + r(40, 595, 48, 48, 14, 'url(#gold)') + t(64, 628, '☕', 24, 400, C['tp'], 'middle') + t(100, 613, 'YOUR PRIZE', 10.5, 800, C['gold'], extra='letter-spacing="1"') + t(100, 634, 'Anna buys the coffee', 15, 800, C['tp'])
b += btn(24, 674, 342, 'Claim my prize', 'reward') + btn(24, 736, 342, 'Rematch', 'ghost', 44)
S['18-versus-won'] = phone2(b)

# ───────────── Desktop ─────────────
def sidebar2(active):
    s = r(0, 0, 260, 900, 0, C['inset']) + f'<line x1="260" y1="0" x2="260" y2="900" stroke="{C["border"]}"/>' + logo(28, 32, 40, True, 26)
    s += btn(24, 104, 212, 'New goal', 'primary', 48, 'plus')
    for i, (icn, l) in enumerate([('home', 'Home'), ('target', 'My Goals'), ('user-plus', 'Friends'), ('activity', 'Activity'), ('gift', 'Rewards'), ('user', 'Profile'), ('settings', 'Settings')]):
        y = 184 + i * 52; a = l == active
        if a: s += r(16, y, 228, 44, 14, C['vio'], extra='fill-opacity="0.16"') + r(16, y + 10, 4, 24, 2, C['viol'])
        s += ic(icn, 36, y + 10, 24, C['viol'] if a else C['tm']) + t(72, y + 28, l, 15, 800 if a else 600, C['tp'] if a else C['ts'])
        if l == 'Friends': s += r(204, y + 12, 26, 20, 10, C['pink']) + t(217, y + 27, '3', 11, 800, '#fff', 'middle')
    s += r(16, 712, 228, 164, 20, C['surface']) + pet(70, 790, 80, 'happy', 'fox') + t(122, 766, 'Mochi', 16, 800, C['tp']) + t(122, 786, '😄 Happy', 13, 800, C['greenl'])
    s += t(122, 812, '🔥 7-day streak', 13, 800, C['gold']) + t(36, 858, 'Two more tasks for a dance!', 12.5, 600, C['ts'])
    return s


def topbar_d(title, sub=None):
    s = h(300, 70, title, 30, C['tp'], 'start', 700)
    if sub: s += t(300, 96, sub, 15, 600, C['ts'])
    s += r(940, 44, 300, 44, 22, C['surface'], C['border']) + ic('search', 956, 54, 22, C['tm']) + t(990, 71, 'Search goals, tasks, friends…', 14, 600, C['tm'])
    s += r(1256, 44, 44, 44, 22, C['surface']) + ic('bell', 1266, 54, 24, C['tp']) + f'<circle cx="1290" cy="52" r="5" fill="{C["pink"]}"/>'
    s += r(1312, 44, 88, 44, 22, C['surface']) + av(1334, 66, 16, 'B', C['vio']) + t(1360, 71, 'EN', 13, 800, C['ts'])
    return s


D = {}
# 04 Home with the pet
b = sidebar2('Home') + topbar_d('Good evening, Bálint! 👋', 'Monday, 30 November · Mochi is proud of you')
b += f'<rect x="300" y="124" width="520" height="220" rx="28" fill="url(#night)" stroke="{C["border"]}"/>'
b += f'<circle cx="408" cy="236" r="100" fill="url(#glowg)"/>' + pet(408, 232, 160, 'happy', 'fox')
b += bubble(520, 148, 270, 66, ['3 of 5 done! Two more and', "I'll do a happy dance 💃"], size=14)
s_, w_ = pill(520, 232, '😄 MOCHI IS HAPPY', C['greenl']); b += s_
b += t(520, 286, "Today's progress", 13, 700, C['ts']) + t(790, 286, '3 / 5', 13, 800, C['tp'], 'end') + bar(520, 298, 270, 0.6, 'grn', 10)
b += t(520, 330, 'Mood rules: Profile → Mochi', 12, 700, C['tm'])
for i, (e, v, l, col) in enumerate([('🔥', '7', 'day streak', C['gold']), ('⚔️', '2', 'challenges', C['pink']), ('🤝', '1', 'shared goal', C['sky'])]):
    x = 844 + i * 190; b += r(x, 124, 174, 220, 28, C['surface']) + t(x + 24, 176, e, 30) + h(x + 24, 256, v, 40, C['tp'], 'start', 700) + t(x + 24, 284, l, 14, 700, C['tm']) + r(x + 24, 304, 126, 6, 3, col, extra='fill-opacity="0.5"')
b += h(300, 396, "Today's tasks", 22, C['tp'], 'start', 600) + t(820, 396, 'View all', 14, 800, C['viol'], 'end')
b += task(300, 416, 520, 'Morning 5k run', 'Run a half marathon', '07:00', 'High', True, 68)
b += r(300, 494, 520, 68, 18, C['surface']) + cb(316, 515, False) + t(356, 523, 'Clean the windows', 15, 700, C['tp']) + t(356, 544, 'Spring cleaning', 12.5, 700, C['viol']) + t(460, 544, '· Everyone · 2 of 3 done', 12.5, 600, C['tm']) + stack(724, 528, ['A', 'M', 'B'], 12)
b += r(300, 572, 520, 68, 18, C['surface']) + cb(316, 593, False) + t(356, 601, 'Read chapter 4', 15, 700, C['tp']) + t(356, 622, 'Versus Anna', 12.5, 700, C['pink']) + t(436, 622, '· you lead 5 – 4', 12.5, 600, C['tm']) + t(800, 612, '⚔️', 18, 400, C['tp'], 'end')
b += task(300, 650, 520, 'Pay electricity bill', 'Home admin', 'Today', 'High', False, 68)
b += task(300, 728, 520, 'Stretch for 10 minutes', 'Run a half marathon', 'Today', 'Low', True, 68)
b += h(844, 396, 'Friends today', 22, C['tp'], 'start', 600) + t(1400, 396, 'Friends', 14, 800, C['viol'], 'end')
for i, (lt, line, sub, tm) in enumerate([('A', 'Anna ticked “Book 6: Circe”', 'Versus: Read 12 books', '18:40'), ('M', 'Máté finished “Buy paint”', 'Spring cleaning', '16:05'), ('D', 'Dóra wants to be friends', 'Accept or decline', 'new')]):
    y = 416 + i * 72; b += r(844, y, 556, 62, 18, C['surface']) + av(878, y + 31, 18, lt[0], FR[lt]) + t(908, y + 27, line, 15, 700, C['tp']) + t(908, y + 47, sub, 12.5, 700, C['viol']) + t(1380, y + 36, tm, 12.5, 800, C['pink'] if tm == 'new' else C['tm'], 'end')
b += r(844, 644, 556, 152, 24, C['vio'], C['vio'], 1.5, extra='fill-opacity="0.14"') + av(888, 690, 24, 'A', C['pink'])
b += h(926, 684, 'Anna dared you! 🎯', 20, C['tp'], 'start', 600) + t(926, 708, '“Read 12 books” by 31 Mar · she promises a new game 🎮', 13.5, 600, C['ts'])
b += btn(926, 730, 170, 'See the dare', 'primary', 44) + btn(1108, 730, 120, 'Later', 'secondary', 44)
D['04-desktop-home-pet'] = desktop(b)

# 05 Friends
b = sidebar2('Friends') + topbar_d('Friends', '3 friends · 2 invites · 1 request')
b += r(300, 124, 420, 52, 26, C['surface'], C['border']) + ic('search', 318, 138, 24, C['tm']) + t(354, 157, 'Find friends by username, e.g. @anna', 15, 600, C['tm'])
b += btn(732, 124, 180, 'Add friend', 'primary', 52, 'user-plus')
b += section_label(300, 216, 'INVITES')
b += r(300, 230, 612, 110, 24, C['surface'], C['pink'], 1.5) + av(344, 285, 24, 'A', C['pink']) + h(384, 270, 'Anna dared you 🎯', 18, C['tp'], 'start', 600)
b += t(384, 294, 'Read 12 books by 31 Mar · reward: a new game', 13.5, 600, C['ts']) + btn(384, 302, 110, 'Accept', 'primary', 32) + btn(502, 302, 110, 'Decline', 'secondary', 32)
b += r(300, 352, 612, 90, 24, C['surface']) + av(344, 397, 24, 'M', C['sky']) + h(384, 390, 'Máté invited you: Spring cleaning 🏡', 18, C['tp'], 'start', 600) + t(384, 414, 'Shared goal · 3 members · one reward: pizza night', 13.5, 600, C['ts'])
b += btn(762, 380, 130, 'Accept', 'primary', 36)
b += section_label(300, 482, 'YOUR FRIENDS')
for i, (lt, n, hnd, streak, note) in enumerate([('A', 'Anna', '@anna', '🔥 12', 'Versus with you · leads 4 – 5'), ('M', 'Máté', '@mate', '🔥 5', 'Spring cleaning with you'), ('L', 'Lili', '@lili', 'no streak', '2 public goals')]):
    x = 300 + i * 208
    b += r(x, 496, 196, 236, 24, C['surface']) + av(x + 98, 552, 32, lt[0], FR[lt]) + h(x + 98, 612, n, 18, C['tp'], 'middle', 600) + t(x + 98, 634, f'{hnd} · {streak}', 12.5, 700, C['tm'], 'middle')
    b += t(x + 98, 660, note, 12, 700, C['viol'], 'middle') + btn(x + 20, 676, 156, '⚔️ Challenge', 'secondary', 40)
b += section_label(300, 772, 'REQUESTS')
b += r(300, 786, 612, 74, 22, C['surface']) + av(340, 823, 20, 'D', C['green']) + t(374, 818, 'Dóra', 16, 800, C['tp']) + t(374, 839, '@dora.k wants to be friends', 13, 600, C['tm']) + btn(722, 804, 84, 'Accept', 'primary', 38) + btn(814, 804, 84, 'Decline', 'secondary', 38)
# right column: active challenges
b += h(952, 216, 'Running challenges', 22, C['tp'], 'start', 600)
b += r(952, 236, 448, 214, 26, C['surface']) + t(976, 270, '⚔️ Versus · Read 12 books', 15, 800, C['tp']) + t(976, 291, 'First to finish wins · 21 days left', 12.5, 600, C['tm'])
for j, (lt, n, d) in enumerate([('B', 'You', 5), ('A', 'Anna', 4)]):
    y = 316 + j * 44; b += av(990, y + 10, 14, lt[0], FR[lt]) + t(1014, y + 15, n, 14, 800, C['tp']) + bar(1080, y + 5, 250, d / 12, 'grn' if j == 0 else 'vioh', 10) + t(1376, y + 15, f'{d}/12', 13, 800, C['ts'], 'end')
b += t(976, 428, '👑 You lead by 1 book', 13, 800, C['gold'])
b += r(952, 466, 448, 170, 26, C['surface']) + t(976, 500, '🎯 Dare you sent · Run 5 km', 15, 800, C['tp']) + t(976, 521, 'Máté is doing it · you promised: dinner 🍜', 12.5, 600, C['tm'])
b += av(990, 562, 14, 'B'[0], FR['M']) + t(1014, 567, 'Máté', 14, 800, C['tp']) + bar(1080, 557, 250, 0.6, 'gold', 10) + t(1376, 567, '3/5', 13, 800, C['ts'], 'end')
b += t(976, 612, "You don't compete: just cheer him on 📣", 13, 700, C['ts'])
b += r(952, 652, 448, 132, 26, C['gold'], C['gold'], 1.5, extra='fill-opacity="0.1"') + t(976, 690, 'Start something together', 15, 800, C['tp']) + t(976, 712, 'Shared goal, versus or dare: pick a mode in New goal.', 12.5, 600, C['ts'])
b += btn(976, 724, 160, 'New goal', 'reward', 40)
D['05-desktop-friends'] = desktop(b)

# 06 Versus challenge details
b = sidebar2('My Goals') + topbar_d('Read 12 books', 'Versus · you and Anna · first to finish wins · ends 31 Mar')
b += f'<rect x="300" y="124" width="1100" height="240" rx="28" fill="url(#night)" stroke="{C["border"]}"/>'
b += ring(470, 244, 76, 5 / 12, C['greenl'], 14, '#ffffff', 0.1, False) + av(470, 244, 50, 'B', C['vio']) + t(470, 150, '👑', 26, 400, C['tp'], 'middle')
b += h(470, 350, 'You · 5 / 12', 18, C['tp'], 'middle', 700)
b += ring(1230, 244, 76, 4 / 12, C['pink'], 14, '#ffffff', 0.1, False) + av(1230, 244, 50, 'A', C['pink']) + h(1230, 350, 'Anna · 4 / 12', 18, C['tp'], 'middle', 700)
b += h(850, 236, 'VS', 56, C['gold'], 'middle', 700) + t(850, 272, 'You lead by 1 · 21 days left', 15, 700, C['ts'], 'middle')
b += r(744, 292, 212, 32, 16, C['elev']) + t(850, 313, '🔒 Tasks locked since 1 Mar', 12.5, 800, C['ts'], 'middle')
b += h(300, 414, 'Tasks', 22, C['tp'], 'start', 600) + t(1040, 414, 'You', 13, 800, C['ts'], 'middle') + t(1100, 414, 'Anna', 13, 800, C['ts'], 'middle')
books = [('Book 1: The Hobbit', True, True), ('Book 2: Normal People', True, True), ('Book 3: Atomic Habits', True, True), ('Book 4: Sapiens', True, True), ('Book 5: Dune', True, False), ('Book 6: Circe', False, False)]
for i, (n, me, her) in enumerate(books):
    y = 430 + i * 66; b += r(300, y, 840, 58, 18, C['surface']) + t(324, y + 35, n, 15, 700, C['tp']) + tick(1040, y + 29, me, 12) + tick(1100, y + 29, her, 12)
b += t(300, 840, '+ 6 more books', 13, 800, C['viol'])
b += h(1164, 414, 'Prize', 22, C['tp'], 'start', 600)
b += r(1164, 430, 236, 150, 24, 'url(#gold)', extra='filter="url(#shg)"') + t(1184, 466, 'FOR THE WINNER', 11, 800, C['bg'], extra='letter-spacing="1" fill-opacity="0.75"') + t(1184, 520, '☕', 36) + h(1184, 560, 'Loser buys coffee', 17, C['bg'], 'start', 700)
b += h(1164, 628, 'Feed', 22, C['tp'], 'start', 600)
for i, (lt, l, tm) in enumerate([('A', 'Anna ticked Book 4', 'yesterday'), ('B', 'You ticked Book 5', 'today'), ('A', 'Anna sent 🔥', 'today')]):
    y = 646 + i * 60; b += r(1164, y, 236, 50, 16, C['surface']) + av(1188, y + 25, 12, lt[0], FR[lt]) + t(1208, y + 23, l, 13, 700, C['tp']) + t(1208, y + 40, tm, 11.5, 600, C['tm'])
D['06-desktop-versus'] = desktop(b)

# 07 Shared goal details
b = sidebar2('My Goals') + topbar_d('Spring cleaning 🏡', 'Shared goal · you, Anna and Máté · due 31 Mar')
b += r(300, 124, 520, 240, 28, C['surface']) + ring(400, 244, 70, 0.58, C['greenl'], 14, '#ffffff', 0.1, True, 28, 'TOGETHER')
for i, (lt, n, d, tot) in enumerate([('B', 'You', 4, 6), ('A', 'Anna', 3, 5), ('M', 'Máté', 2, 5)]):
    y = 170 + i * 58; b += av(512, y + 6, 16, lt[0], FR[lt]) + t(538, y + 11, n, 14, 800, C['tp']) + t(796, y + 11, f'{d} / {tot}', 13, 800, C['ts'], 'end') + bar(538, y + 22, 258, d / tot, 'grn', 8)
b += r(844, 124, 556, 240, 28, C['gold'], C['gold'], 1.5, extra='fill-opacity="0.1"') + r(872, 152, 96, 96, 26, 'url(#gold)') + t(920, 216, '🍕', 48, 400, C['tp'], 'middle')
b += t(992, 176, 'SHARED REWARD', 11, 800, C['gold'], extra='letter-spacing="1"') + h(992, 210, 'Pizza night together', 24, C['tp'], 'start', 700)
b += t(992, 236, 'Unlocks for all three when every task is done.', 14, 600, C['ts']) + ic('lock', 1360, 152, 24, C['gold'])
b += t(872, 300, '9 of 16 ticks', 14, 800, C['tp']) + bar(872, 312, 500, 9 / 16, 'gold', 10) + t(872, 346, '7 to go. Máté has the most left.', 13, 700, C['tm'])
b += h(300, 414, 'Tasks', 22, C['tp'], 'start', 600) + t(1400, 414, '+ Add task', 14, 800, C['viol'], 'end')
rows = [('Clean the windows', 'Everyone', [True, True, False]), ('Sort the garage', 'Everyone', [True, False, False]), ('Buy paint', 'Anna', [True]), ('Fix the shelf', 'You', [False]), ('Paint the fence', 'Máté', [False]), ('Donate old clothes', 'Everyone', [True, True, True])]
for i, (ti, who, ticks) in enumerate(rows):
    col_ = i % 2; row = i // 2
    x = 300 + col_ * 556; y = 430 + row * 96
    b += r(x, y, 544, 84, 20, C['surface']) + t(x + 20, y + 34, ti, 16, 700, C['tp'])
    col = C['viol'] if who == 'Everyone' else FR.get({'Anna': 'A', 'Máté': 'M', 'You': 'B'}[who], C['viol'])
    s_, w_ = pill(x + 20, y + 48, ('👥 EVERYONE · EACH TICKS THEIR OWN' if who == 'Everyone' else '👤 ' + who.upper()), col, hh=22, size=10.5); b += s_
    if who == 'Everyone':
        for j, (lt, dn) in enumerate(zip(['B', 'A', 'M'], ticks)):
            cx = x + 432 + j * 36
            b += av(cx, y + 42, 15, lt[0], FR[lt]) + (f'<circle cx="{cx+11}" cy="{y+54}" r="8" fill="{C["green"]}" stroke="{C["surface"]}" stroke-width="2"/>' if dn else '')
    else:
        b += cb(x + 496, y + 28, ticks[0], 28)
b += t(300, 880, 'Tap an avatar to cheer a friend on 📣', 13, 700, C['tm'])
D['07-desktop-shared-goal'] = desktop(b)

here = os.path.dirname(os.path.abspath(__file__))
for k, v in S.items(): open(os.path.join(here, '..', 'mobile', f'{k}.svg'), 'w').write(v)
for k, v in D.items(): open(os.path.join(here, '..', 'desktop', f'{k}.svg'), 'w').write(v)
print(len(S), 'mobile,', len(D), 'desktop')
