import math, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT, OUT = sys.argv[1], sys.argv[2]
NAVY, INK, LIGHT, WHITE = "#1E4F8A", "#15233A", "#8DB2E6", "#FFFFFF"

def mark_body(bg=True):
    s = []
    if bg:
        s.append(f'<rect width="512" height="512" rx="116" fill="{NAVY}"/>')
    fg = WHITE if bg else NAVY
    bar = LIGHT if bg else "#4A7CC4"
    lb = "M164 128 C126 128 120 146 120 176 L120 222 C120 244 110 256 90 256 C110 256 120 268 120 290 L120 336 C120 366 126 384 164 384"
    rb = "M348 128 C386 128 392 146 392 176 L392 222 C392 244 402 256 422 256 C402 256 392 268 392 290 L392 336 C392 366 386 384 348 384"
    s.append(f'<g fill="none" stroke="{fg}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"><path d="{lb}"/><path d="{rb}"/></g>')
    bottom = 344
    for x, h in [(184, 64), (236, 104), (288, 150)]:
        s.append(f'<rect x="{x}" y="{bottom-h}" width="40" height="{h}" rx="9" fill="{bar}"/>')
    pts = [(178, 300), (236, 246), (272, 270), (322, 206)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    s.append(f'<path d="{d}" fill="none" stroke="{fg}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>')
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    tip = (x2 + 34 * math.cos(ang), y2 + 34 * math.sin(ang))
    w = 30
    base = (x2 - 6 * math.cos(ang), y2 - 6 * math.sin(ang))
    px, py = -math.sin(ang), math.cos(ang)
    a = (base[0] + w * px, base[1] + w * py); b = (base[0] - w * px, base[1] - w * py)
    s.append(f'<path d="M{tip[0]:.1f} {tip[1]:.1f} L{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} Z" fill="{fg}" stroke="{fg}" stroke-width="6" stroke-linejoin="round"/>')
    return "\n  ".join(s)

def svg(w, h, body, title="Code &amp; Scale"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">\n  <title>{title}</title>\n  {body}\n</svg>\n'

font = TTFont(FONT)
font = instantiateVariableFont(font, {"wght": 700})
gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm
hmtx = font["hmtx"]
def text_paths(text, size, x0, baseline, colors):
    scale = size / upm; x = x0; out = []
    for i, ch in enumerate(text):
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (scale, 0, 0, -scale, x, baseline))
        gs[g].draw(tp)
        d = pen.getCommands()
        if d:
            out.append(f'<path d="{d}" fill="{colors(i, ch)}"/>')
        x += hmtx[g][0] * scale + size * 0.01
    return out, x

def lockup(dark=False):
    ink = WHITE if dark else INK
    amp = LIGHT if dark else NAVY
    text = "Code & Scale"
    body = [f'<g transform="scale(0.25)">' + mark_body(True) + '</g>']
    paths, xend = text_paths(text, 62, 152, 86, lambda i, ch: amp if ch == "&" else ink)
    body += paths
    return svg(int(xend + 8), 128, "\n  ".join(body))

def stacked():
    body = ['<g transform="translate(184 40) scale(0.5)">' + mark_body(True) + '</g>']
    paths, xend = text_paths("Code & Scale", 76, 0, 390, lambda i, ch: NAVY if ch == "&" else INK)
    # center text
    off = (624 - xend) / 2
    body.append(f'<g transform="translate({off:.1f} 0)">' + "".join(paths) + '</g>')
    return svg(624, 440, "\n  ".join(body))

open(f"{OUT}/code-and-scale-mark.svg", "w").write(svg(512, 512, mark_body(True)))
open(f"{OUT}/code-and-scale-mark-outline.svg", "w").write(svg(512, 512, mark_body(False)))
open(f"{OUT}/code-and-scale-logo.svg", "w").write(lockup(False))
open(f"{OUT}/code-and-scale-logo-white.svg", "w").write(lockup(True))
open(f"{OUT}/code-and-scale-logo-stacked.svg", "w").write(stacked())
print("done")
