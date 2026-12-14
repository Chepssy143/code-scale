"""Draw one SVG cover per portfolio project, in that project's own colours.

Each cover is a simple browser (or phone) mockup with the project's real
headline, so no card reuses another card's picture.
Run: python3 scripts/portfolio/make_covers.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parents[2] / "public" / "assets" / "img" / "portfolio"

# slug, url label, background, surface, ink, accent, headline lines, layout
COVERS = [
    ("brasa", "brasa-kitchen.ca", "#140f0c", "#2a211c", "#e8dcc8", "#d9772a",
     ["Fire, salt,", "and slow evenings."], "site"),
    ("summit", "summit-home.ca", "#f7f4ef", "#0f2744", "#0f2744", "#d4a24c",
     ["Reliable home services,", "right when you need them."], "site-band"),
    ("nova-chen", "novachen.studio", "#faf9f7", "#ece8e2", "#111111", "#c45c3e",
     ["I shape brands that", "feel inevitable."], "site"),
    ("flowbase", "flowbase.app", "#0a0a12", "#12121f", "#e8e8f0", "#6366f1",
     ["Your team's work,", "finally in one flow."], "site"),
    ("lumiere", "lumiere-salon.ca", "#fdf8f6", "#f5ebe6", "#2d2420", "#a67c6d",
     ["Where elegance", "meets expertise."], "site"),
    ("aether-pro", "aether.audio", "#fafafa", "#eeeeee", "#111111", "#111111",
     ["Aether Pro", "Wireless headphones"], "product"),
    ("northline", "northline.studio", "#0d0d0d", "#1a1a1a", "#f5f5f5", "#ff3366",
     ["We design digital", "experiences that convert."], "site"),
    ("design-forward", "designforward.events", "#0a0a0f", "#15151c", "#ffffff", "#00ff88",
     ["DESIGN FORWARD", "2026 · Conference"], "event"),
    ("lien", "Lien", "#f3eadf", "#eadccb", "#2a1c16", "#d97868",
     ["Lien", "Shared widgets"], "app"),
    ("quiet-bloom", "the-quiet-bloom", "#fcf5f7", "#ffffff", "#3a2d3c", "#a281b3",
     ["The Quiet Bloom", "Blog, journal & coding log"], "site"),
    ("fermia", "fermia · dashboard", "#10181a", "#18242a", "#e6f2ef", "#3ccf91",
     ["Fermia", "Smart fermentation lab"], "dashboard"),
    ("rose-safran", "rose-et-safran", "#f8efe4", "#fffdf8", "#3d2b24", "#c45c6a",
     ["Rose & Safran", "122 Moroccan recipes"], "site"),
    ("elden-archives", "elden-ring-archives", "#090807", "#15120e", "#ebe2d2", "#e4c48a",
     ["The Elden Ring Archives", "Lore & completionist guide"], "site"),
]

W, H = 700, 480
FONT = "Syne, 'Helvetica Neue', Arial, sans-serif"


def text(x, y, s, size, fill, weight=600, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def browser(url, bg, surface, ink, accent):
    return [
        f'<rect width="{W}" height="{H}" rx="18" fill="{bg}"/>',
        f'<path d="M18 0h{W-36}a18 18 0 0 1 18 18v26H0V18A18 18 0 0 1 18 0z" fill="{surface}"/>',
        '<circle cx="26" cy="22" r="6" fill="#ff5f57"/>',
        '<circle cx="46" cy="22" r="6" fill="#febc2e"/>',
        '<circle cx="66" cy="22" r="6" fill="#28c840"/>',
        f'<rect x="200" y="11" width="300" height="22" rx="11" fill="{bg}" opacity=".7"/>',
        text(350, 27, url, 12, ink, 500, "middle"),
    ]


def cover(slug, url, bg, surface, ink, accent, lines, layout):
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    if layout == "app":
        p.append(f'<rect width="{W}" height="{H}" rx="18" fill="{surface}"/>')
        # phone
        p.append(f'<rect x="250" y="40" width="200" height="400" rx="30" fill="{ink}"/>')
        p.append(f'<rect x="262" y="52" width="176" height="376" rx="22" fill="{bg}"/>')
        p.append(text(350, 96, lines[0], 26, ink, 600, "middle"))
        tiles = [(274, 120, accent), (354, 120, "#6f845f"), (274, 210, "#f0c7bb"), (354, 210, accent)]
        for x, y, c in tiles:
            p.append(f'<rect x="{x}" y="{y}" width="72" height="80" rx="14" fill="{c}" opacity=".85"/>')
        p.append(f'<rect x="274" y="302" width="152" height="54" rx="14" fill="{surface}"/>')
        p.append(f'<circle cx="300" cy="329" r="12" fill="{accent}"/>')
        p.append(f'<rect x="320" y="322" width="90" height="8" rx="4" fill="{ink}" opacity=".35"/>')
        p.append(text(350, 400, lines[1], 13, ink, 500, "middle"))
        # side screens
        for x in (70, 500):
            p.append(f'<rect x="{x}" y="120" width="130" height="240" rx="18" fill="{bg}" opacity=".7"/>')
            p.append(f'<rect x="{x+16}" y="140" width="98" height="60" rx="10" fill="{accent}" opacity=".5"/>')
            p.append(f'<rect x="{x+16}" y="212" width="98" height="8" rx="4" fill="{ink}" opacity=".25"/>')
            p.append(f'<rect x="{x+16}" y="228" width="70" height="8" rx="4" fill="{ink}" opacity=".25"/>')
        p.append('</svg>')
        return "\n".join(p)

    p += browser(url, bg, surface, ink, accent)
    if layout == "site-band":
        p.append(f'<rect x="0" y="44" width="{W}" height="250" fill="{surface}"/>')
        p.append(text(48, 150, lines[0], 34, "#ffffff"))
        p.append(text(48, 194, lines[1], 34, "#ffffff"))
        p.append(f'<rect x="48" y="224" width="150" height="40" rx="6" fill="{accent}"/>')
        for i in range(3):
            x = 48 + i * 208
            p.append(f'<rect x="{x}" y="320" width="188" height="120" rx="10" fill="#ffffff"/>')
            p.append(f'<rect x="{x+16}" y="338" width="34" height="34" rx="8" fill="{accent}" opacity=".8"/>')
            p.append(f'<rect x="{x+16}" y="388" width="130" height="8" rx="4" fill="{ink}" opacity=".3"/>')
            p.append(f'<rect x="{x+16}" y="404" width="100" height="8" rx="4" fill="{ink}" opacity=".2"/>')
    elif layout == "product":
        p.append(f'<rect x="48" y="84" width="300" height="300" rx="16" fill="{surface}"/>')
        p.append(f'<circle cx="198" cy="234" r="90" fill="none" stroke="{ink}" stroke-width="18"/>')
        p.append(f'<rect x="96" y="214" width="40" height="80" rx="16" fill="{ink}"/>')
        p.append(f'<rect x="260" y="214" width="40" height="80" rx="16" fill="{ink}"/>')
        for i in range(3):
            p.append(f'<rect x="{48 + i*104}" y="398" width="92" height="56" rx="10" fill="{surface}"/>')
        p.append(text(390, 140, lines[0], 40, ink))
        p.append(text(390, 174, lines[1], 18, ink, 500))
        for i, c in enumerate(("#111111", "#c9c9c9", "#c7a77d")):
            p.append(f'<circle cx="{404 + i*34}" cy="214" r="12" fill="{c}" stroke="#999" stroke-width="1"/>')
        p.append(f'<rect x="390" y="250" width="220" height="48" rx="24" fill="{accent}"/>')
        p.append(text(500, 280, "Add to cart", 16, "#ffffff", 600, "middle"))
    elif layout == "event":
        p.append(text(48, 150, lines[0], 52, ink, 700))
        p.append(text(48, 190, lines[1], 20, accent, 500))
        for i, lab in enumerate(("DAYS", "HRS", "MIN")):
            x = 48 + i * 120
            p.append(f'<rect x="{x}" y="222" width="104" height="90" rx="12" fill="{surface}"/>')
            p.append(text(x + 52, 270, ("42", "08", "15")[i], 34, accent, 700, "middle"))
            p.append(text(x + 52, 296, lab, 12, ink, 500, "middle"))
        p.append(f'<rect x="48" y="350" width="200" height="48" rx="24" fill="{accent}"/>')
        p.append(f'<rect x="440" y="222" width="212" height="210" rx="12" fill="{surface}"/>')
        for i in range(4):
            p.append(f'<rect x="460" y="{246 + i*44}" width="{150 - i*12}" height="10" rx="5" fill="{ink}" opacity=".35"/>')
    elif layout == "dashboard":
        p.append(text(48, 104, lines[0], 32, ink))
        p.append(text(48, 132, lines[1], 15, ink, 500))
        labels = (("Temp", "38.5°"), ("Humidity", "61%"), ("Air", "OK"))
        for i, (lab, val) in enumerate(labels):
            x = 48 + i * 208
            p.append(f'<rect x="{x}" y="160" width="188" height="100" rx="12" fill="{surface}"/>')
            p.append(text(x + 18, 192, lab, 14, ink, 500))
            p.append(text(x + 18, 238, val, 34, accent, 700))
        p.append(f'<rect x="48" y="280" width="604" height="160" rx="12" fill="{surface}"/>')
        pts = " ".join(f"{68 + i*48},{400 - (i*37 % 90) - i*4}" for i in range(12))
        p.append(f'<polyline points="{pts}" fill="none" stroke="{accent}" stroke-width="4" stroke-linejoin="round"/>')
    else:  # site
        p.append(text(48, 160, lines[0], 38, ink))
        p.append(text(48, 206, lines[1], 38, ink))
        p.append(f'<rect x="48" y="236" width="160" height="44" rx="22" fill="{accent}"/>')
        p.append(f'<rect x="222" y="236" width="130" height="44" rx="22" fill="none" stroke="{ink}" stroke-opacity=".4" stroke-width="2"/>')
        for i in range(3):
            x = 48 + i * 208
            p.append(f'<rect x="{x}" y="316" width="188" height="124" rx="12" fill="{surface}"/>')
            p.append(f'<rect x="{x+16}" y="334" width="156" height="50" rx="8" fill="{accent}" opacity="{0.35 + i*0.2:.2f}"/>')
            p.append(f'<rect x="{x+16}" y="398" width="120" height="8" rx="4" fill="{ink}" opacity=".35"/>')
            p.append(f'<rect x="{x+16}" y="414" width="90" height="8" rx="4" fill="{ink}" opacity=".25"/>')
    p.append('</svg>')
    return "\n".join(p)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for c in COVERS:
        (OUT / f"{c[0]}.svg").write_text(cover(*c), encoding="utf-8")
    print(f"wrote {len(COVERS)} covers to {OUT}")


if __name__ == "__main__":
    main()
