# -*- coding: utf-8 -*-
"""Camino English icon set -> icons/*.svg
Style: navy line drawing over a pale-blue fill printed slightly off-register,
with one logo-blue accent per icon. 64x64 grid, 2.2 stroke.
Run:  python3 _build/english/icons.py   (from the repository root)"""
import os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'english', 'assets', 'icons')
os.makedirs(OUT, exist_ok=True)
G = json.load(open(os.path.join(HERE, 'glyphs.json'), encoding='utf-8'))

N, P, B, W = '#0b1f4b', '#cfe2fb', '#1d5bd8', '#ffffff'
SW = 2.2
OFF = 2.6


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">{body}</svg>\n'

def off(el):            # pale fill, printed off-register
    return f'<g transform="translate({OFF} {OFF})" fill="{P}" stroke="none">{el}</g>'

def ln(el, w=SW, c=N):  # line drawing
    return f'<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{el}</g>'

def fl(el, c=N):        # solid fill
    return f'<g fill="{c}" stroke="none">{el}</g>'

def solid(el, c=N):     # solid fill with matching outline (keeps size equal to outlined shapes)
    return f'<g fill="{c}" stroke="{c}" stroke-width="{SW}" stroke-linejoin="round">{el}</g>'

def both(el):
    return off(el) + ln(el)

def front(el):          # shape that hides what is behind it
    return fl(el, W) + off(el) + ln(el)

def glyph(ch, cx, cy, h, color):
    g = G[ch]; x0, y0, x1, y1 = g['bounds']
    s = h / (y1 - y0)
    tx = cx - (x0 + x1) / 2 * s
    ty = cy + (y0 + y1) / 2 * s
    return f'<path d="{g["d"]}" transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f} {-s:.5f})" fill="{color}"/>'

def bubble(x, y, w, h, r, tail='bl'):
    if tail == 'bl':
        return (f'<path d="M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}'
                f'H{x+r+9}L{x+r-1} {y+h+7}L{x+r} {y+h}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z"/>')
    return (f'<path d="M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}'
            f'L{x+w-r+1} {y+h+7}L{x+w-r-9} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z"/>')

def arc_pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)

ICONS = {}

# ---- practice: what lessons train -------------------------------------------
# 質問の意図を確かめる: question bubble under a magnifier
ICONS['intent'] = svg(
    both(bubble(5, 7, 38, 30, 9, 'bl')) +
    glyph('?', 24, 22, 15, N) +
    front('<circle cx="43" cy="40" r="10.5"/>') +
    ln('<path d="M38 36a6 6 0 0 1 6-2.6"/>', 2, B) +
    ln('<path d="M50.6 47.6 58 55"/>', 4.2))

# 考えを整理して伝える: scattered notes -> ordered bars (conclusion first)
ICONS['organize'] = svg(
    ln('<path d="M6 17l11-4M8 31l11 4M6 46l10-5"/>', 2.2) +
    ln('<path d="M23 32h9M29 28l4 4-4 4"/>', 2.4, B) +
    solid('<rect x="38" y="15" width="20" height="7" rx="2"/>') +
    both('<rect x="38" y="28.5" width="16" height="7" rx="2"/>') +
    both('<rect x="38" y="42" width="12" height="7" rx="2"/>'))

# 相手の反応に合わせて、言い方を変える: a speech bubble with tone sliders
ICONS['adapt'] = svg(
    both(bubble(7, 7, 50, 38, 10, 'br')) +
    ln('<path d="M21 15v22M32 15v22M43 15v22"/>', 1.6) +
    solid('<circle cx="21" cy="30" r="3.4"/>') +
    solid('<circle cx="32" cy="19.5" r="3.4"/>', B) +
    solid('<circle cx="43" cy="26" r="3.4"/>'))

# ---- features ----------------------------------------------------------------
# 場面から設計: a winding path (camino) to a map pin
ICONS['scene'] = svg(
    ln('<path d="M9 55c12 0 9-14 21-14 9 0 9-7 13-8"/>', 2.4, B).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="0.1 5.2"') +
    solid('<circle cx="9" cy="55" r="2.6"/>') +
    both('<path d="M45 5a11 11 0 0 1 11 11c0 8-11 19-11 19S34 24 34 16A11 11 0 0 1 45 5Z"/>') +
    solid('<circle cx="45" cy="16" r="4"/>', B))

# 伝わる順番: a logic tree, conclusion on top
ICONS['structure'] = svg(
    ln('<path d="M32 21v6M14 27h36M14 27v5M32 27v5M50 27v5"/>', 2) +
    solid('<rect x="21" y="8" width="22" height="13" rx="2.5"/>') +
    ln('<path d="M27 14.5h10"/>', 2.2, W) +
    both('<rect x="6" y="32" width="16" height="12" rx="2.5"/>') +
    both('<rect x="24" y="32" width="16" height="12" rx="2.5"/>') +
    both('<rect x="42" y="32" width="16" height="12" rx="2.5"/>') +
    ln('<path d="M10 52h8M28 52h8M46 52h8"/>', 2.2, B))

# 日本語で理解し、英語で実践: あ bubble -> A bubble
ICONS['japanese'] = svg(
    both(bubble(5, 8, 30, 24, 8, 'bl')) +
    glyph('あ', 20, 20, 14, N) +
    fl(bubble(27, 27, 31, 24, 8, 'br'), W) +
    solid(bubble(27, 27, 31, 24, 8, 'br')) +
    glyph('A', 42.5, 39, 12, W) +
    ln('<path d="M42 9c6 0 10 4 10 10M48.5 16.5 52 20l3.5-3.5"/>', 2.2, B))

# 話して終わりにしない: a loop around a speech bubble
_a1 = arc_pt(32, 32, 24, 200); _a2 = arc_pt(32, 32, 24, 330)
_b1 = arc_pt(32, 32, 24, 20); _b2 = arc_pt(32, 32, 24, 150)
ICONS['feedback'] = svg(
    ln(f'<path d="M{_a1[0]:.1f} {_a1[1]:.1f}A24 24 0 0 1 {_a2[0]:.1f} {_a2[1]:.1f}"/>', 2.4) +
    ln(f'<path d="M{_a2[0]-6:.1f} {_a2[1]-1.5:.1f}L{_a2[0]:.1f} {_a2[1]:.1f}l1.2-6.2"/>', 2.4) +
    ln(f'<path d="M{_b1[0]:.1f} {_b1[1]:.1f}A24 24 0 0 1 {_b2[0]:.1f} {_b2[1]:.1f}"/>', 2.4, B) +
    ln(f'<path d="M{_b2[0]+6:.1f} {_b2[1]+1.5:.1f}L{_b2[0]:.1f} {_b2[1]:.1f}l-1.2 6.2"/>', 2.4, B) +
    both(bubble(19, 21, 26, 18, 7, 'bl')) +
    solid('<circle cx="26" cy="30" r="1.9"/><circle cx="32" cy="30" r="1.9"/><circle cx="38" cy="30" r="1.9"/>'))

# 発音・アクセント: a voice wave, one stressed syllable
_bars = [(15, 6), (20, 11), (25, 8), (30, 24), (35, 13), (40, 9), (45, 15), (50, 7)]
ICONS['pronunciation'] = svg(
    both(bubble(5, 6, 54, 42, 11, 'bl')) +
    ''.join(ln(f'<path d="M{x} {27 - h/2:.1f}v{h}"/>', 3.4, B if x == 30 else N) for x, h in _bars))

# ---- lesson themes ------------------------------------------------------------
ICONS['meeting'] = svg(
    both('<rect x="11" y="28" width="42" height="16" rx="8"/>') +
    both('<circle cx="19" cy="18" r="4.5"/>') + both('<circle cx="45" cy="18" r="4.5"/>') +
    both('<circle cx="22" cy="54" r="4.5"/>') + both('<circle cx="42" cy="54" r="4.5"/>') +
    solid('<circle cx="32" cy="16" r="4.5"/>', B) +
    ln('<path d="M38.5 11.5a5 5 0 0 0-1-5M42.5 13a10 10 0 0 0-2.2-10"/>', 2, B) +
    ln('<path d="M20 36h24"/>', 1.6))

ICONS['interview'] = svg(
    both('<rect x="9" y="6" width="33" height="46" rx="3"/>') +
    solid('<rect x="14.5" y="12" width="9" height="11" rx="1.5"/>', B) +
    ln('<path d="M28 14h9M28 20h6M15 30h22M15 36h22M15 42h14"/>', 2) +
    solid(bubble(34, 35, 24, 17, 6, 'bl')) +
    fl('<circle cx="40.5" cy="43.5" r="1.8"/><circle cx="46" cy="43.5" r="1.8"/><circle cx="51.5" cy="43.5" r="1.8"/>', W))

def _glass(tx, ty, rot):
    bowl = '<path d="M-8 0H8L6.6 11.5Q0 18 -6.6 11.5Z"/>'
    wine = '<path d="M-7.3 6H7.3L6.6 11.5Q0 18 -6.6 11.5Z"/>'
    g = f'<g transform="translate({tx} {ty}) rotate({rot})">'
    return (g + off(bowl) + fl(wine, B) + ln(bowl) + ln('<path d="M0 16v13M-6 29h12"/>') + '</g>')
ICONS['networking'] = svg(
    _glass(24, 20, 16) + _glass(40, 20, -16) +
    ln('<path d="M32 4v5M24.5 7.5l3 3.5M39.5 7.5l-3 3.5"/>', 2.2, B))

ICONS['travel'] = svg(
    both('<rect x="9" y="22" width="36" height="30" rx="4.5"/>') +
    ln('<path d="M21 22v-5a2.5 2.5 0 0 1 2.5-2.5h7A2.5 2.5 0 0 1 33 17v5M18 22v30M36 22v30"/>') +
    solid('<circle cx="16" cy="56" r="2.2"/><circle cx="38" cy="56" r="2.2"/>') +
    ln('<path d="M33 18.5l13.5 9.5"/>', 1.6) +
    f'<g transform="translate(50 34) rotate(20)">' + solid('<path d="M-5 -7h10v15h-10z"/>', B) + fl('<circle cx="0" cy="-3.5" r="1.4"/>', W) + '</g>')

ICONS['friends'] = svg(
    both(bubble(5, 9, 31, 23, 9, 'bl')) +
    solid('<circle cx="15.5" cy="18.5" r="1.7"/><circle cx="25.5" cy="18.5" r="1.7"/>') +
    ln('<path d="M15 24.5q5.5 4.5 11 0"/>', 2.2) +
    fl(bubble(27, 27, 31, 23, 9, 'br'), W) + solid(bubble(27, 27, 31, 23, 9, 'br'), B) +
    fl('<circle cx="37.5" cy="36.5" r="1.7"/><circle cx="47.5" cy="36.5" r="1.7"/>', W) +
    ln('<path d="M37 42.5q5.5 4.5 11 0"/>', 2.2, W))

ICONS['exam'] = svg(
    both('<rect x="18" y="5" width="18" height="29" rx="9"/>') +
    ln('<path d="M22 14h4M22 20h4M22 26h4"/>', 2) +
    ln('<path d="M11 26a16 16 0 0 0 32 0M27 42v8M19 50h16"/>') +
    solid('<path d="M41 48l-3.5 10 5-2.5 2.5 4.5 2-9z"/><path d="M53 48l3.5 10-5-2.5-2.5 4.5-2-9z"/>') +
    solid('<circle cx="47" cy="44" r="9.5"/>', B) +
    ln('<path d="M42.5 44.2l3 3 5.8-6"/>', 2.4, W))

# ---- price -------------------------------------------------------------------
_e = arc_pt(32, 32, 18, -90 + 300)
ICONS['clock50'] = svg(
    off('<circle cx="32" cy="32" r="25"/>') + fl('<circle cx="32" cy="32" r="25"/>', W) +
    fl(f'<path d="M32 32V14A18 18 0 1 1 {_e[0]:.2f} {_e[1]:.2f}Z"/>', B) +
    ln('<circle cx="32" cy="32" r="25"/>', 2.4) +
    ln('<path d="M32 9.5v3M54.5 32h-3M32 54.5v-3M9.5 32h3"/>', 2.2) +
    ln(f'<path d="M32 32L{_e[0]:.2f} {_e[1]:.2f}"/>', 2.6, W) +
    ln('<path d="M32 32V14"/>', 2.6, W) +
    solid('<circle cx="32" cy="32" r="2.4"/>'))

_ticket = '<path d="M9 16h46a3 3 0 0 1 3 3v9a4 4 0 0 0 0 8v9a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3v-9a4 4 0 0 0 0-8v-9a3 3 0 0 1 3-3Z"/>'
ICONS['entry0'] = svg(
    both(_ticket) +
    ln('<path d="M20 20v24"/>', 2, B).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="0.1 4.4"') +
    glyph('¥', 33.5, 32, 15, N) + glyph('0', 45, 32, 15.5, N))

ICONS['book0'] = svg(
    both('<path d="M32 19C26 14.5 16 13.5 7 14.5V48c9-1 19 0 25 4.5Z"/>') +
    both('<path d="M32 19c6-4.5 16-5.5 25-4.5V48c-9-1-19 0-25 4.5Z"/>') +
    ln('<path d="M12 22c5-.5 10 0 15 2M12 29c5-.5 10 0 15 2M12 36c5-.5 10 0 15 2M37 24c5-2 10-2.5 15-2M37 31c5-2 10-2.5 15-2"/>', 1.6) +
    fl('<circle cx="49" cy="43" r="10.5"/>', W) + solid('<circle cx="49" cy="43" r="9.5"/>', B) +
    glyph('0', 49, 43, 11, W))

ICONS['online'] = svg(
    both('<rect x="9" y="10" width="46" height="31" rx="3.5"/>') +
    ln('<path d="M3 46h58l-3.5 6.5h-51z"/>') +
    solid('<circle cx="28" cy="21.5" r="5"/>', B) +
    solid('<path d="M18 36c1.5-5.5 5.5-8 10-8s8.5 2.5 10 8z"/>', B) +
    solid('<rect x="41" y="27" width="10" height="9" rx="1.5"/>') +
    fl('<circle cx="46" cy="30.5" r="1.8"/>', W))

def _tag(tx, ty, rot, accent=False):
    t = '<path d="M-7 -12h14v20l-7 7-7-7z"/>'
    g = f'<g transform="translate({tx} {ty}) rotate({rot})">'
    body = (fl(t, W) + off(t) + ln(t)) if not accent else (fl(t, W) + solid(t, B))
    hole = fl('<circle cx="0" cy="-6.5" r="2"/>', N if not accent else W)
    lines = ln('<path d="M-3 1h6"/>', 2, N if not accent else W)
    return g + body + hole + lines + '</g>'
ICONS['sameprice'] = svg(
    _tag(16, 26, -14) + _tag(48, 26, 14) + _tag(32, 24, 0, True) +
    ln('<path d="M18 52h28M18 57h28"/>', 2.4))

ICONS['form'] = svg(
    both('<rect x="8" y="5" width="34" height="48" rx="3.5"/>') +
    ln('<rect x="14" y="13" width="22" height="6" rx="1.5"/><rect x="14" y="24" width="22" height="6" rx="1.5"/><rect x="14" y="36" width="5" height="5" rx="1"/>', 1.8) +
    ln('<path d="M15 38.4l1.6 1.6 3.4-3.6"/>', 1.8, B) +
    ln('<path d="M23 38.5h12"/>', 1.8) +
    '<g transform="translate(49 37) rotate(38)">' + fl('<path d="M-3.6 -18h7.2v26l-3.6 6-3.6-6z"/>', W) +
    solid('<path d="M-3.6 -18h7.2v26h-7.2z"/>', B) + solid('<path d="M-3.6 8h7.2l-3.6 6z"/>') + '</g>')

ICONS['counseling'] = svg(
    both('<rect x="5" y="9" width="54" height="36" rx="4"/>') +
    ln('<path d="M32 9v36M32 45v7M23 52.5h18"/>') +
    solid('<circle cx="18.5" cy="22" r="4.6"/>') + solid('<path d="M9.5 38c1.3-5 4.8-7.6 9-7.6s7.7 2.6 9 7.6z"/>') +
    solid('<circle cx="45.5" cy="22" r="4.6"/>', B) + solid('<path d="M36.5 38c1.3-5 4.8-7.6 9-7.6s7.7 2.6 9 7.6z"/>', B))

_days = ''.join(f'<rect x="{x - 1.6}" y="{y - 1.6}" width="3.2" height="3.2" rx=".8"/>'
                for y in (30, 38, 46) for x in (15, 23, 31, 39, 47) if not (x == 39 and y == 38))
ICONS['calendar'] = svg(
    both('<rect x="7" y="11" width="50" height="44" rx="4.5"/>') +
    ln('<path d="M7 21.5h50M19 6v9M45 6v9"/>', 2.6) +
    fl(_days) +
    solid('<circle cx="39" cy="38" r="6"/>', B) +
    ln('<path d="M36 38.2l2.2 2.2 4-4.3"/>', 2.1, W))

# ---- daytime audience ----------------------------------------------------------
# 在宅勤務: laptop on a desk with a cup of coffee
ICONS['remote'] = svg(
    both('<rect x="7" y="14" width="36" height="24" rx="3"/>') +
    ln('<path d="M3 43h44l-3 5H6z"/>') +
    ln('<path d="M14 24h14M14 30h9"/>', 2, B) +
    both('<path d="M47 30h10v13a5 5 0 0 1-5 5h0a5 5 0 0 1-5-5z"/>') +
    ln('<path d="M57 33h1.5a3 3 0 0 1 0 6H57"/>', 2) +
    ln('<path d="M50 20c-1.5 2 1.5 3.5 0 6M54 20c-1.5 2 1.5 3.5 0 6"/>', 2, B))

# 子育て中: a school building, clock on its gable
ICONS['parent'] = svg(
    both('<path d="M8 28 32 12l24 16v25H8z"/>') +
    ln('<path d="M4 53h56"/>') +
    both('<rect x="27" y="39" width="10" height="14" rx="1.5"/>') +
    ln('<path d="M14 36h7v6h-7zM43 36h7v6h-7z"/>', 1.8) +
    fl('<circle cx="32" cy="26" r="6.5"/>', W) + solid('<circle cx="32" cy="26" r="6"/>', B) +
    ln('<path d="M32 22.6V26l2.6 1.6"/>', 1.8, W))

# 経営者・フリーランス: briefcase with a clock badge
ICONS['owner'] = svg(
    both('<rect x="5" y="20" width="40" height="30" rx="4"/>') +
    ln('<path d="M17 20v-4a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v4M5 32h40"/>') +
    solid('<rect x="21" y="29" width="8" height="6" rx="1.5"/>') +
    fl('<circle cx="47" cy="44" r="12"/>', W) + solid('<circle cx="47" cy="44" r="11"/>', B) +
    ln('<path d="M47 37.5V44l4.5 2.8"/>', 2.2, W))

# キャリアの準備: stairs with a flag at the top
ICONS['career'] = svg(
    both('<path d="M6 54V46h12v-9h12v-9h12v-9h14v35z"/>') +
    ln('<path d="M49 19V5"/>', 2.2) +
    solid('<path d="M49 5h11l-3 4 3 4H49z"/>', B) +
    fl('<circle cx="13" cy="41" r="2.4"/>', B))

# 担当講師は固定: one tutor, every lesson
ICONS['sametutor'] = svg(
    both('<circle cx="32" cy="22" r="10"/>') +
    both('<path d="M14 50c2.5-9 9.5-13.5 18-13.5S47.5 41 50 50z"/>') +
    ln('<path d="M8 33a25 25 0 0 1 5-14"/>', 2.2, B) +
    ln('<path d="M10 15.5 13 19l4-1.5"/>', 2.2, B) +
    ln('<path d="M56 31a25 25 0 0 1-5 14"/>', 2.2, B) +
    ln('<path d="M54 48.5 51 45l-4 1.5"/>', 2.2, B))

# 平日の日中: a clock with the 9:00-17:00 window marked
_d1 = arc_pt(32, 34, 21, -90 + 9 * 30)
_d2 = arc_pt(32, 34, 21, -90 + 17 * 30)
ICONS['daytime'] = svg(
    off('<circle cx="32" cy="34" r="24"/>') + fl('<circle cx="32" cy="34" r="24"/>', W) +
    fl(f'<path d="M32 34L{_d1[0]:.2f} {_d1[1]:.2f}A21 21 0 1 1 {_d2[0]:.2f} {_d2[1]:.2f}Z"/>', P) +
    ln(f'<path d="M{_d1[0]:.2f} {_d1[1]:.2f}A21 21 0 1 1 {_d2[0]:.2f} {_d2[1]:.2f}"/>', 3.2, B) +
    ln('<circle cx="32" cy="34" r="24"/>', 2.4) +
    ln('<path d="M32 34V20M32 34l9 5"/>', 2.6) +
    solid('<circle cx="32" cy="34" r="2.2"/>') +
    ln('<path d="M32 3v3.5M18 6.5l1.8 3M46 6.5l-1.8 3"/>', 2.2, B))

# 文化の違い: a globe with a speech bubble
ICONS['culture'] = svg(
    both('<circle cx="27" cy="34" r="20"/>') +
    ln('<path d="M7 34h40M27 14c-7 6-7 34 0 40M27 14c7 6 7 34 0 40M10 24h34M10 44h34"/>', 1.8) +
    fl('<path d="M38 6h20a3 3 0 0 1 3 3v11a3 3 0 0 1-3 3h-9l-6 5v-5h-5a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3z"/>', W) +
    solid('<path d="M38 6h20a3 3 0 0 1 3 3v11a3 3 0 0 1-3 3h-9l-6 5v-5h-5a3 3 0 0 1-3-3V9a3 3 0 0 1 3-3z"/>', B) +
    ln('<path d="M42 12.5h12M42 17h8"/>', 2, W))

for name, s in ICONS.items():
    open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8').write(s)
print(len(ICONS), 'icons:', ' '.join(ICONS))
