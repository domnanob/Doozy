"""Screens for the pet, friends, shared goals and challenges (mobile and desktop).

Run: python3 social.py  (writes into ../mobile and ../desktop)
"""
import os
from lib import *

# ───────────── shared pieces ─────────────
PETS = {
    'corgi': dict(fur='#E98B3A', dark='#A8521B', light='#FFFBF5', ear='corgi'),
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


def pet(cx, cy, s=120, mood='happy', kind='corgi'):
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
    elif e == 'corgi':
        g += f'<path d="M-36 -10 Q-46 -52 -30 -66 Q-14 -50 -8 -28z" fill="{fur}"/><path d="M36 -10 Q46 -52 30 -66 Q14 -50 8 -28z" fill="{fur}"/>'
        g += f'<path d="M-31 -18 Q-38 -46 -29 -56 Q-18 -44 -15 -28z" fill="#F9A8D4" fill-opacity="0.75"/><path d="M31 -18 Q38 -46 29 -56 Q18 -44 15 -28z" fill="#F9A8D4" fill-opacity="0.75"/>'
    elif e == 'long':
        g += f'<ellipse cx="-14" cy="-50" rx="9" ry="24" fill="{fur}" transform="rotate(-10 -14 -50)"/><ellipse cx="14" cy="-50" rx="9" ry="24" fill="{fur}" transform="rotate(10 14 -50)"/>'
        g += f'<ellipse cx="-14" cy="-48" rx="4.5" ry="17" fill="{light}" transform="rotate(-10 -14 -48)"/><ellipse cx="14" cy="-48" rx="4.5" ry="17" fill="{light}" transform="rotate(10 14 -48)"/>'
    elif e == 'round':
        g += f'<circle cx="-26" cy="-26" r="11" fill="{dark}"/><circle cx="26" cy="-26" r="11" fill="{dark}"/>'
    # head
    g += f'<ellipse cx="0" cy="-6" rx="38" ry="32" fill="{fur}"/>'
    if kind in ('fox', 'dog', 'cat', 'bunny'):
        g += f'<ellipse cx="0" cy="6" rx="22" ry="16" fill="{light}"/>'
    if kind == 'corgi':
        g += f'<path d="M-5 -37 Q0 -40 5 -37 L8 -8 Q22 -6 24 8 Q20 24 0 24 Q-20 24 -24 8 Q-22 -6 -8 -8z" fill="{light}"/>'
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
        g += f'<path d="M-23 -11l10 -5M23 -11l-10 -5" stroke="{dark if kind!="panda" else ink}" stroke-width="3" stroke-linecap="round"/>'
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
kinds = [('corgi', 'Corgi'), ('fox', 'Fox'), ('cat', 'Cat'), ('dog', 'Dog'), ('panda', 'Panda'), ('bunny', 'Bunny')]
for i, (k, l) in enumerate(kinds):
    col, row = (i % 3, i // 3)
    x = 24 + col * 117
    y = 214 + row * 156
    sel = k == 'corgi'
    b += r(x, y, 108, 144, 24, C['surface'], C['vio'] if sel else C['border'], 2.5 if sel else 1)
    b += pet(x + 54, y + 66, 74, 'happy' if sel else 'okay', k) + t(x + 54, y + 128, l, 14, 800, C['tp'] if sel else C['ts'], 'middle')
    if sel: b += f'<circle cx="{x+94}" cy="{y+16}" r="12" fill="{C["vio"]}"/>' + ic('check', x + 86, y + 8, 16, '#fff', 3)
b += field(24, 552, 342, 'Give it a name (optional)', 'Mochi', icon='edit')
b += t(24, 650, 'You can change your pet later in Profile.', 12.5, 600, C['tm'])
b += btn(24, 690, 342, 'Meet Mochi')
S['04c-pick-pet'] = phone2(b)

# 05 Home: the pet is the centre of the screen
def room(w, hh, mood='happy', x0=0, y0=0, floor=None, rx=0):
    """Mochi's room: wall, window, shelf with trophies, floor and rug. Mood changes the light and the weather."""
    floor = floor or y0 + hh * 0.66
    sad = mood in ('sad', 'sick')
    wall_top, wall_bot = ('#2A2340', '#1B1729') if sad else ('#3B2A63', '#24193F')
    s = f'<defs><linearGradient id="wall{mood}{w}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wall_top}"/><stop offset="1" stop-color="{wall_bot}"/></linearGradient>'
    s += f'<linearGradient id="floor{mood}{w}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{"#2A2236" if sad else "#4A2F5E"}"/><stop offset="1" stop-color="{"#1A1624" if sad else "#2B1D3D"}"/></linearGradient>'
    s += f'<clipPath id="rc{mood}{w}"><rect x="{x0}" y="{y0}" width="{w}" height="{hh}" rx="{rx}"/></clipPath></defs><g clip-path="url(#rc{mood}{w})">'
    s += f'<rect x="{x0}" y="{y0}" width="{w}" height="{hh}" fill="url(#wall{mood}{w})"/>'
    # wallpaper dots
    for i in range(int(w // 46) + 1):
        for j in range(int((floor - y0) // 46)):
            s += f'<circle cx="{x0 + 23 + i*46 + (j % 2)*23}" cy="{y0 + 30 + j*46}" r="2.2" fill="#fff" fill-opacity="0.05"/>'
    # window
    wx, wy, ww, wh = x0 + w - 150, y0 + 80, 112, 120
    s += r(wx - 6, wy - 6, ww + 12, wh + 12, 18, '#4C3B73' if not sad else '#352C4A')
    s += r(wx, wy, ww, wh, 14, '#151033' if not sad else '#1A1D2B')
    if sad:
        s += f'<ellipse cx="{wx+40}" cy="{wy+34}" rx="34" ry="16" fill="#4B5563"/><ellipse cx="{wx+70}" cy="{wy+30}" rx="28" ry="14" fill="#6B7280"/>'
        for k in range(9):
            rx_ = wx + 14 + (k * 13) % (ww - 20); ry_ = wy + 56 + (k * 17) % 50
            s += f'<line x1="{rx_}" y1="{ry_}" x2="{rx_-4}" y2="{ry_+12}" stroke="{C["sky"]}" stroke-width="2" stroke-linecap="round" stroke-opacity="0.7"/>'
    else:
        s += f'<circle cx="{wx+78}" cy="{wy+34}" r="16" fill="{C["gold"]}"/><circle cx="{wx+86}" cy="{wy+28}" r="14" fill="#151033"/>'
        for (sx, sy) in [(20, 24), (44, 60), (26, 92), (90, 84), (64, 104)]:
            s += f'<path d="M{wx+sx} {wy+sy-4}l1.5 3 3 1.5-3 1.5-1.5 3-1.5-3-3-1.5 3-1.5z" fill="#fff" fill-opacity="0.85"/>'
    s += f'<line x1="{wx+ww/2}" y1="{wy}" x2="{wx+ww/2}" y2="{wy+wh}" stroke="#4C3B73" stroke-width="5"/><line x1="{wx}" y1="{wy+wh/2}" x2="{wx+ww}" y2="{wy+wh/2}" stroke="#4C3B73" stroke-width="5"/>'
    # shelf with trophies (achievements)
    sx0, sy0 = x0 + 26, y0 + 150
    s += r(sx0, sy0, 128, 10, 5, '#6B4E9B' if not sad else '#3F3557')
    s += t(sx0 + 18, sy0 - 4, '🏆', 26) + t(sx0 + 56, sy0 - 4, '👟', 24) + t(sx0 + 92, sy0 - 4, '📗', 24)
    # lamp glow
    if not sad: s += f'<circle cx="{x0 + w/2}" cy="{floor - 60}" r="{min(w, 600)*0.45}" fill="url(#glowg)"/>'
    # floor + rug
    s += f'<rect x="{x0}" y="{floor}" width="{w}" height="{y0 + hh - floor}" fill="url(#floor{mood}{w})"/>'
    s += f'<line x1="{x0}" y1="{floor}" x2="{x0+w}" y2="{floor}" stroke="#000" stroke-opacity="0.25" stroke-width="3"/>'
    s += f'<ellipse cx="{x0 + w/2}" cy="{floor + 46}" rx="{min(w*0.38, 230)}" ry="30" fill="{C["vio"] if not sad else "#3F3557"}" fill-opacity="{0.55 if not sad else 0.6}"/>'
    s += f'<ellipse cx="{x0 + w/2}" cy="{floor + 46}" rx="{min(w*0.38, 230) - 14}" ry="20" fill="none" stroke="#fff" stroke-opacity="0.18" stroke-width="2" stroke-dasharray="6 6"/>'
    # food bowl + ball (fun props)
    s += f'<ellipse cx="{x0 + 50}" cy="{floor + 70}" rx="26" ry="9" fill="{C["sky"]}"/><path d="M{x0+26} {floor+66}q24 18 48 0z" fill="#0EA5E9"/>'
    s += f'<circle cx="{x0 + w - 52}" cy="{floor + 62}" r="15" fill="{C["pink"]}"/><path d="M{x0+w-66} {floor+60}q14 -8 28 4" stroke="#fff" stroke-width="3" fill="none" stroke-opacity="0.7"/>'
    return s + '</g>'


def paws(x, y, n_done, n_all, size=30, gap=8):
    """Today's tasks as simple checks: green when done, an empty ring when not."""
    s = ''
    for i in range(n_all):
        cx = x + i * (size + gap) + size / 2
        if i < n_done: s += f'<circle cx="{cx}" cy="{y}" r="{size/2}" fill="{C["green"]}"/>' + ic('check', cx - size * 0.32, y - size * 0.32, size * 0.64, C['bg'], 3.4)
        else: s += f'<circle cx="{cx}" cy="{y}" r="{size/2 - 1.5}" fill="none" stroke="{C["border"]}" stroke-width="2.5"/>'
    return s


def side_btn(cx, cy, emoji, label, badge=None):
    s = f'<circle cx="{cx}" cy="{cy}" r="26" fill="{C["inset"]}" fill-opacity="0.75" stroke="{C["border"]}" stroke-width="1.5"/>' + t(cx, cy + 8, emoji, 22, 400, C['tp'], 'middle')
    s += t(cx, cy + 44, label, 11, 800, C['tp'], 'middle')
    if badge: s += f'<circle cx="{cx+20}" cy="{cy-20}" r="9" fill="{C["pink"]}"/>' + t(cx + 20, cy - 16, badge, 10.5, 800, '#fff', 'middle')
    return s


def hud(mood, streak='7'):
    lbl, col, emo = MOOD[mood]
    s = r(16, 54, 214, 52, 26, C['inset'], extra='fill-opacity="0.7"') + av(42, 80, 18, 'B', C['vio'])
    s += t(70, 76, 'Mochi', 15, 800, C['tp']) + t(70, 95, f'{emo} {lbl}', 12.5, 800, col)
    s += r(156, 66, 64, 28, 14, C['gold'], extra='fill-opacity="0.18"') + t(188, 85, f'🔥 {streak}', 13, 800, C['gold'], 'middle')
    s += r(318, 54, 52, 52, 26, C['inset'], extra='fill-opacity="0.7"') + ic('bell', 332, 68, 24, C['tp']) + f'<circle cx="358" cy="64" r="5" fill="{C["pink"]}"/>'
    return s


def sheet(y, title, sub, rows, cta=None):
    s = f'<path d="M0 {y+28}q0-28 28-28h334q28 0 28 28V760H0z" fill="{C["bg"]}"/>' + r(171, y + 10, 48, 5, 2.5, C['border'])
    s += h(24, y + 44, title, 18, C['tp'], 'start', 600) + t(366, y + 44, sub, 12.5, 800, C['viol'], 'end')
    for i, (ti, g, done, extra) in enumerate(rows):
        yy = y + 58 + i * 58
        s += r(16, yy, 358, 50, 16, C['surface']) + cb(30, yy + 12, done) + t(68, yy + 22, ti, 14, 700, C['tm'] if done else C['tp'], extra='text-decoration="line-through"' if done else '')
        s += t(68, yy + 39, g, 11.5, 700, C['viol']) + (t(360, yy + 30, extra, 11.5, 800, C['gold'] if done else C['tm'], 'end') if extra else '')
    if cta: s += cta
    return s


# 05c Home: happy
b = room(390, 760, 'happy', floor=440) + hud('happy') + confetti(40, 200, 310, 120, 14, 31)
b += pet(195, 400, 230, 'happy', 'corgi')
b += f'<path d="M150 236 l-10 18 l22 -8z" fill="#fff"/>' + r(46, 172, 220, 66, 22, '#fff')
b += t(66, 198, '3 of 5 done! 🎉', 14, 800, C['bg']) + t(66, 219, 'Two more and I do a dance!', 12.5, 700, '#4B3F6B')
b += side_btn(340, 268, '🎁', 'Rewards', '1') + side_btn(340, 350, '👕', 'Style 🔒')
b += side_btn(50, 268, '📣', 'Cheers', '2') + side_btn(50, 350, '🏆', 'Shelf')
b += r(70, 509, 250, 50, 25, C['inset'], extra='fill-opacity="0.8"') + paws(84, 534, 3, 5, 30, 14)
b += sheet(572, 'Next up', '2 left today', [('Clean the windows', 'Spring cleaning · with Anna, Máté', False, '👥'), ('Read chapter 4', 'Versus Anna · you lead 5 – 4', False, '⚔️')])
S['05c-home-pet'] = phone2(b, nav='Home')

# 05e Home: sad (missed yesterday)
b = room(390, 760, 'sad', floor=440) + hud('sad', '0')
b += pet(195, 400, 230, 'sad', 'corgi')
b += f'<path d="M150 236 l-10 18 l22 -8z" fill="#fff"/>' + r(46, 172, 240, 66, 22, '#fff')
b += t(66, 198, 'We missed yesterday… 🥺', 14, 800, C['bg']) + t(66, 219, 'One task would cheer me up!', 12.5, 700, '#4B3F6B')
b += side_btn(340, 268, '🎁', 'Rewards') + side_btn(340, 350, '👕', 'Style 🔒') + side_btn(50, 268, '📣', 'Cheers') + side_btn(50, 350, '🏆', 'Shelf')
b += r(70, 509, 250, 50, 25, C['inset'], extra='fill-opacity="0.8"') + paws(84, 534, 0, 5, 30, 14)
b += sheet(572, 'Make Mochi smile', '0 of 5 today', [('Stretch for 10 minutes', 'Run a half marathon · 2 minutes!', False, 'quick win'), ('Duolingo lesson', 'Learn Spanish basics', False, '')])
S['05e-home-pet-sad'] = phone2(b, nav='Home')

# 05b Home: empty (new user), replaces the old empty state
b = room(390, 760, 'happy', floor=440) + hud('okay', '0')
b += pet(195, 400, 230, 'okay', 'corgi') + t(290, 350, '👋', 34, 400, C['tp'], 'middle')
b += f'<path d="M150 236 l-10 18 l22 -8z" fill="#fff"/>' + r(40, 172, 270, 66, 22, '#fff')
b += t(60, 198, "Hi! I'm Mochi, your buddy.", 14, 800, C['bg']) + t(60, 219, 'Give us a goal and we grow together!', 12.5, 700, '#4B3F6B')
b += f'<path d="M0 628q0-28 28-28h334q28 0 28 28V760H0z" fill="{C["bg"]}"/>' + r(171, 610, 48, 5, 2.5, C['border'])
b += h(195, 650, 'Your journey starts here', 20, C['tp'], 'middle', 700) + t(195, 674, 'Break a goal into tasks. Every tick makes Mochi happier.', 12.5, 600, C['ts'], 'middle')
b += btn(48, 690, 294, 'Create your first goal', 'primary', 52, 'plus')
S['05b-home-empty'] = phone2(b, nav='Home')

# 05d Pet moods
b = topbar('Mochi', left='back', right='edit')
b += f'<circle cx="195" cy="220" r="110" fill="url(#glowg)"/>' + pet(195, 214, 150, 'happy', 'corgi')
b += h(195, 336, 'Mochi feels what you do', 22, C['tp'], 'middle', 700) + t(195, 362, 'Its mood follows your tasks. No guilt, just a nudge.', 13.5, 600, C['ts'], 'middle')
rules = [('happy', 'Everything due', 'today is done'), ('okay', "Today isn't over", 'or nothing is due'), ('sad', 'Yesterday had tasks', 'and none got done'), ('sick', '2+ missed days in', 'a row. One tick helps!')]
for i, (m, l1, l2) in enumerate(rules):
    x = 24 + (i % 2) * 177; y = 384 + (i // 2) * 176
    lbl, col, emo = MOOD[m]
    b += r(x, y, 165, 164, 22, C['surface'], col if m == 'happy' else None, 2) + pet(x + 82, y + 58, 74, m, 'corgi')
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
def sidebar2(active, pet_card=True):
    s = r(0, 0, 260, 900, 0, C['inset']) + f'<line x1="260" y1="0" x2="260" y2="900" stroke="{C["border"]}"/>' + logo(28, 32, 40, True, 26)
    s += btn(24, 104, 212, 'New goal', 'primary', 48, 'plus')
    for i, (icn, l) in enumerate([('home', 'Home'), ('target', 'My Goals'), ('user-plus', 'Friends'), ('activity', 'Activity'), ('gift', 'Rewards'), ('user', 'Profile'), ('settings', 'Settings')]):
        y = 184 + i * 52; a = l == active
        if a: s += r(16, y, 228, 44, 14, C['vio'], extra='fill-opacity="0.16"') + r(16, y + 10, 4, 24, 2, C['viol'])
        s += ic(icn, 36, y + 10, 24, C['viol'] if a else C['tm']) + t(72, y + 28, l, 15, 800 if a else 600, C['tp'] if a else C['ts'])
        if l == 'Friends': s += r(204, y + 12, 26, 20, 10, C['pink']) + t(217, y + 27, '3', 11, 800, '#fff', 'middle')
    if not pet_card:
        s += r(16, 712, 228, 164, 20, C['surface']) + t(36, 746, '🔥 7-day streak', 16, 800, C['gold']) + t(36, 772, 'Best: 21 days', 13, 700, C['tm']) + t(36, 812, 'Mochi is happy today.', 12.5, 600, C['ts']) + t(36, 832, 'Keep it up!', 12.5, 600, C['ts'])
        return s
    s += r(16, 712, 228, 164, 20, C['surface']) + pet(70, 790, 80, 'happy', 'corgi') + t(122, 766, 'Mochi', 16, 800, C['tp']) + t(122, 786, '😄 Happy', 13, 800, C['greenl'])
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
# 01 Home with the pet in focus (replaces the old desktop Home)
b = sidebar2('Home', pet_card=False) + topbar_d('Good evening, Bálint! 👋', 'Monday, 30 November · Mochi is proud of you')
b += room(700, 640, 'happy', x0=300, y0=124, floor=124 + 400, rx=32) + confetti(380, 220, 520, 120, 16, 41)
b += pet(650, 470, 300, 'happy', 'corgi')
b += r(330, 148, 210, 52, 26, C['inset'], extra='fill-opacity="0.75"') + t(356, 172, 'Mochi', 15, 800, C['tp']) + t(356, 190, '😄 Happy · 🔥 7 days', 12, 800, C['greenl'])
b += f'<path d="M610 300 l-12 20 l26 -10z" fill="#fff"/>' + r(490, 230, 270, 72, 24, '#fff')
b += t(512, 260, '3 of 5 done! 🎉', 16, 800, C['bg']) + t(512, 284, 'Two more and I do a happy dance!', 13.5, 700, '#4B3F6B')
b += side_btn(950, 380, '🎁', 'Rewards', '1') + side_btn(950, 466, '👕', 'Style 🔒') + side_btn(350, 380, '📣', 'Cheers', '2') + side_btn(350, 466, '🏆', 'Shelf')
b += r(470, 690, 360, 56, 28, C['inset'], extra='fill-opacity="0.8"') + paws(490, 718, 3, 5, 34, 32)
b += h(1024, 148, "Today's tasks", 22, C['tp'], 'start', 600) + t(1400, 148, '3 / 5', 14, 800, C['greenl'], 'end')
rows = [('Morning 5k run', 'Run a half marathon', True, ''), ('Clean the windows', 'Spring cleaning · with Anna, Máté', False, '👥'), ('Read chapter 4', 'Versus Anna · you lead 5 – 4', False, '⚔️'), ('Pay electricity bill', 'Home admin', False, ''), ('Stretch for 10 minutes', 'Run a half marathon', True, '')]
for i, (ti, g, done, extra) in enumerate(rows):
    y = 166 + i * 66
    b += r(1024, y, 376, 58, 18, C['surface']) + cb(1040, y + 16, done) + t(1080, y + 26, ti, 14.5, 700, C['tm'] if done else C['tp'], extra='text-decoration="line-through"' if done else '')
    b += t(1080, y + 45, g, 12, 700, C['viol']) + t(1384, y + 36, '+1 ✓' if done else extra, 12.5, 800, C['greenl'] if done else C['tp'], 'end')
b += h(1024, 530, 'Friends', 22, C['tp'], 'start', 600)
for i, (lt, line, sub) in enumerate([('A', 'Anna ticked “Book 6: Circe”', 'Versus: Read 12 books'), ('M', 'Máté sent Mochi a cheer 📣', 'Spring cleaning')]):
    y = 546 + i * 64; b += r(1024, y, 376, 56, 18, C['surface']) + av(1052, y + 28, 16, lt[0], FR[lt]) + t(1078, y + 24, line, 13.5, 700, C['tp']) + t(1078, y + 42, sub, 12, 700, C['viol'])
b += r(1024, 682, 376, 82, 20, C['vio'], C['vio'], 1.5, extra='fill-opacity="0.14"') + av(1054, 723, 18, 'A', C['pink'])
b += t(1082, 716, 'Anna dared you! 🎯', 15, 800, C['tp']) + t(1082, 736, '“Read 12 books” · a new game 🎮', 12.5, 600, C['ts']) + r(1300, 707, 84, 32, 16, 'url(#vioh)') + t(1342, 728, 'See it', 13, 800, '#fff', 'middle')
D['01-desktop-home'] = desktop(b)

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


# README banner with the corgi
def banner():
    v = '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" font-family="\'Segoe UI\',\'Inter\',Helvetica,Arial,sans-serif">'
    v += DEFS.replace('<defs>', '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1A1625"/><stop offset="1" stop-color="#2A1B47"/></linearGradient><linearGradient id="vioB" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8B5CF6"/><stop offset="1" stop-color="#C084FC"/></linearGradient>')
    v += '<rect width="1200" height="360" rx="28" fill="url(#bg)"/><circle cx="1080" cy="60" r="120" fill="#8B5CF6" opacity="0.12"/><circle cx="960" cy="330" r="90" fill="#22C55E" opacity="0.08"/>'
    v += confetti(780, 40, 400, 280, 22, 52)
    v += '<g transform="translate(90 105)"><rect width="150" height="150" rx="40" fill="url(#vioB)"/><path d="M42 80 L66 104 L110 52" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="128" cy="22" r="18" fill="url(#gold)"/><path d="M128 12 l3 6 7 1 -5 5 1 7 -6 -3 -6 3 1 -7 -5 -5 7 -1z" fill="#fff"/></g>'
    v += '<text x="280" y="190" font-size="96" font-weight="800" fill="#fff" letter-spacing="-2">Doozy</text>'
    v += '<text x="284" y="238" font-size="30" font-weight="600" fill="#C4B5FD">Milestone tracking app</text>'
    v += '<text x="284" y="282" font-size="22" fill="#A1A1AA">Turn your goals into achievements, with a buddy. 🐶</text>'
    # corgi on a rug inside a progress ring
    v += '<circle cx="1000" cy="186" r="118" fill="url(#glowg)"/>'
    v += ring(1000, 186, 112, 0.75, C['greenl'], 12, '#ffffff', 0.08, False)
    v += '<ellipse cx="1000" cy="262" rx="78" ry="14" fill="#8B5CF6" fill-opacity="0.5"/>'
    v += pet(1000, 196, 150, 'happy', 'corgi')
    v += r(1056, 52, 116, 40, 20, '#fff') + '<path d="M1072 90 l-6 12 l16 -6z" fill="#fff"/>' + t(1114, 78, '3 of 4! 🎉', 15, 800, C['bg'], 'middle')
    return v + '</svg>'

here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, '..', '..', 'images', 'banner.svg'), 'w').write(banner())
for k, v in S.items(): open(os.path.join(here, '..', 'mobile', f'{k}.svg'), 'w').write(v)
for k, v in D.items(): open(os.path.join(here, '..', 'desktop', f'{k}.svg'), 'w').write(v)
print(len(S), 'mobile,', len(D), 'desktop')
