#!/usr/bin/env python3
"""Draws the MAKRENS Consulting MC mark and exports every asset in consulting/brand/.
Original construction (stroked paths, no font). The wordmark in the lockup is converted to outlines from the
site's own Lato files so the SVG does not depend on an installed font. Run: python3 tools/build-mc-assets.py"""
import subprocess, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), '..', 'consulting', 'brand')
FONTS = os.path.join(os.path.dirname(__file__), '..', 'fonts')
NAVY, TEAL, TEAL_DARKBG = '#1C2024', '#A8401A', '#E8956A'
# Cap height 56 (y 4..60 including stroke). M: upright stems and a centred V. C: open ring, opening on the right.
M = 'M8 60V8L30 40L52 8V60'
C = 'M108.4 16.6A24 24 0 1 0 108.4 47.4'
def mark(m, c, extra=''):
    return (f'<g fill="none" stroke-width="8" stroke-linejoin="round" stroke-linecap="butt" {extra}>'
            f'<path d="{M}" stroke="{m}"/><path d="{C}" stroke="{c}"/></g>')
def svg(body, vb, title=None, w=None, h=None):
    t = f'<title>{title}</title>' if title else ''
    size = f' width="{w}" height="{h}"' if w else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size} role="img" aria-label="{title or ""}">{t}{body}</svg>' if title else f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size} aria-hidden="true">{body}</svg>'
def write(name, text):
    with open(os.path.join(OUT, name), 'w') as f: f.write(text)

VB = '0 0 122 64'
write('mc-mark.svg', svg(mark(NAVY, TEAL), VB, 'MAKRENS Consulting MC mark'))
write('mc-mono.svg', svg(mark('#1C2024', '#1C2024'), VB, 'MAKRENS Consulting MC mark, one colour'))
write('mc-reversed.svg', svg(f'<rect width="122" height="64" fill="{NAVY}"/>' + mark('#FFFFFF', '#FFFFFF'), VB, 'MAKRENS Consulting MC mark, reversed'))

def outline(fontfile, text, size, x, y, tracking=0):
    f = TTFont(os.path.join(FONTS, fontfile)); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
    s = size / upm; d = []; cx = x
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs); gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        d.append(pen.getCommands()); cx += gs[g].width * s + tracking
    return ' '.join(d), cx

# Lockup: mark on the left, MAKRENS above Consulting on the right.
d1, e1 = outline('lato-latin-700-normal.woff2', 'MAKRENS', 22, 138, 30, 3.2)
d2, e2 = outline('lato-latin-400-normal.woff2', 'Consulting', 22, 138, 58, 0.6)
W = int(max(e1, e2)) + 6
def lockup(ink, c, bg=None):
    body = (f'<rect width="{W}" height="64" fill="{bg}"/>' if bg else '') + mark(ink, c) + f'<path d="{d1}" fill="{ink}"/><path d="{d2}" fill="{ink}"/>'
    return body
write('mc-lockup.svg', svg(lockup(NAVY, TEAL), f'0 0 {W} 64', 'MAKRENS Consulting'))
write('mc-lockup-reversed.svg', svg(lockup('#FFFFFF', '#FFFFFF', NAVY), f'0 0 {W} 64', 'MAKRENS Consulting'))

# Square master for favicon / app icon: navy tile, white M, pale teal C, clear area >= one stroke.
sq = f'<rect width="128" height="128" rx="22" fill="{NAVY}"/><g transform="translate(3 32) scale(1)">' + mark('#FFFFFF', '#E8956A') + '</g>'
write('mc-square.svg', svg(sq, '0 0 128 128', 'MC'))
write('favicon.svg', svg(sq, '0 0 128 128', 'MC'))

for size in (256, 512):
    subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), os.path.join(OUT, 'mc-square.svg'), '-o', os.path.join(OUT, f'mc-{size}.png')], check=True)
subprocess.run(['rsvg-convert', '-h', '256', os.path.join(OUT, 'mc-lockup.svg'), '-o', os.path.join(OUT, 'mc-lockup-256h.png')], check=True)
im = Image.open(os.path.join(OUT, 'mc-512.png')).convert('RGBA')
im.save(os.path.join(OUT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
for s in (32, 180):
    im.resize((s, s), Image.LANCZOS).save(os.path.join(OUT, f'favicon-{s}.png' if s == 32 else 'apple-touch-icon.png'))
print('lockup width', W)
