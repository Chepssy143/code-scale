"""Render Code & Scale Instagram Month 1 posts as PNGs + a Canva-editable PPTX."""

from __future__ import annotations

from collections import deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import nsmap, qn
from pptx.util import Emu, Inches, Pt
from lxml import etree

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
LOGO_SRC = REPO / "public" / "assets" / "img" / "code-scale-logo-round.png"
OUT_PNG = ROOT / "posts"
OUT_MARK = ROOT / "canva" / "logo-mark.png"
OUT_PPTX = ROOT / "canva" / "Code-and-Scale-Month-1-Canva.pptx"

BLACK = (10, 10, 10)
NAVY = (30, 79, 138)
NAVY_SOFT = (90, 150, 214)
WHITE = (255, 255, 255)
MUTED = (170, 178, 186)
LINE = (32, 40, 52)

W = H = 1080
PAD = 88
FONTS = Path(r"C:\Windows\Fonts")


def px_to_emu(n: float) -> Emu:
    return Emu(int(n * 914400 / 96))


def load_font(name: str, size: int) -> ImageFont.FreeTypeFont:
    path = FONTS / name
    return ImageFont.truetype(str(path), size)


def fonts():
    try:
        display = load_font("bahnschrift.ttf", 72)
        _ = display.getlength("CODE")
        display_name = "bahnschrift.ttf"
    except OSError:
        display_name = "segoeuib.ttf"
    return {
        "hero": load_font(display_name, 76),
        "hero2": load_font("segoeuib.ttf", 72),
        "title": load_font("segoeuib.ttf", 56),
        "title_sm": load_font("segoeuib.ttf", 44),
        "num": load_font("segoeuib.ttf", 92),
        "body": load_font("segoeui.ttf", 30),
        "body_sm": load_font("segoeui.ttf", 26),
        "label": load_font("segoeuib.ttf", 18),
        "word": load_font("segoeuib.ttf", 22),
        "name": load_font("segoeuib.ttf", 28),
        "role": load_font("segoeui.ttf", 22),
    }


def extract_mark(src: Path) -> Image.Image:
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    im = im.crop((0, 0, w, int(h * 0.68)))
    pix = im.load()
    width, height = im.size

    def is_bg(x: int, y: int) -> bool:
        r, g, b, _a = pix[x, y]
        return r > 242 and g > 242 and b > 242

    seen: set[tuple[int, int]] = set()
    q: deque[tuple[int, int]] = deque()
    for x in range(width):
        q.append((x, 0))
        q.append((x, height - 1))
    for y in range(height):
        q.append((0, y))
        q.append((width - 1, y))
    while q:
        x, y = q.popleft()
        if (x, y) in seen or x < 0 or y < 0 or x >= width or y >= height:
            continue
        seen.add((x, y))
        if not is_bg(x, y):
            continue
        pix[x, y] = (255, 255, 255, 0)
        q.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    return im


def canvas(size=(W, H)) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", size, BLACK)
    return img, ImageDraw.Draw(img)


def paste_mark(img: Image.Image, mark: Image.Image, xy: tuple[int, int], width: int) -> None:
    ratio = width / mark.width
    resized = mark.resize((width, int(mark.height * ratio)), Image.Resampling.LANCZOS)
    img.paste(resized, xy, resized)


def text_size(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=font)
    return box[2] - box[0], box[3] - box[1]


def draw_lines(draw, lines, font, fill, x, y, gap=10, align="left", max_w=None):
    cy = y
    for line in lines:
        tw, th = text_size(draw, line, font)
        tx = x
        if align == "center" and max_w is not None:
            tx = x + (max_w - tw) // 2
        draw.text((tx, cy), line, font=font, fill=fill)
        cy += th + gap
    return cy


def footer(draw, F, y=None):
    draw.text((PAD, H - 70), "CODE & SCALE", font=F["word"], fill=NAVY_SOFT)
    draw.text((W - PAD - 210, H - 70), "MONTREAL", font=F["word"], fill=MUTED)


def save(img: Image.Image, name: str) -> Path:
    OUT_PNG.mkdir(parents=True, exist_ok=True)
    path = OUT_PNG / name
    img.save(path, "PNG", optimize=True)
    return path


def post_01(mark, F):
    img, d = canvas()
    paste_mark(img, mark, ((W - 280) // 2, 150), 280)
    y = 480
    y = draw_lines(
        d,
        ["Websites that", "help you grow."],
        F["hero2"],
        WHITE,
        PAD,
        y,
        gap=6,
        align="center",
        max_w=W - PAD * 2,
    )
    d.text(((W - text_size(d, "MONTREAL", F["label"])[0]) // 2, y + 36), "MONTREAL", font=F["label"], fill=NAVY_SOFT)
    d.text(((W - text_size(d, "CODE & SCALE", F["word"])[0]) // 2, H - 90), "CODE & SCALE", font=F["word"], fill=NAVY_SOFT)
    return save(img, "01-intro.png")


def post_02(mark, F):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((PAD + 92, 74), "MEET THE TEAM", font=F["label"], fill=NAVY_SOFT)
    d.text((PAD, 150), "Two people.", font=F["title"], fill=WHITE)
    d.text((PAD, 214), "One studio.", font=F["title"], fill=WHITE)

    gap = 28
    col_w = (W - PAD * 2 - gap) // 2
    top = 320
    box_h = 520
    for i, (name, role, hint) in enumerate(
        [
            ("IMANE OUAHID", "Design & Development", "Drop Imane's photo here"),
            ("SARA LACHKAR", "Marketing & Clients", "Drop Sara's photo here"),
        ]
    ):
        x = PAD + i * (col_w + gap)
        d.rounded_rectangle([x, top, x + col_w, top + box_h], radius=18, fill=LINE)
        d.rounded_rectangle([x + 16, top + 16, x + col_w - 16, top + box_h - 140], radius=12, outline=NAVY, width=2)
        cx = x + col_w // 2
        tw = text_size(d, hint, F["body_sm"])[0]
        d.text((cx - tw // 2, top + 200), hint, font=F["body_sm"], fill=MUTED)
        d.text((x + 20, top + box_h - 108), name, font=F["name"], fill=WHITE)
        d.text((x + 20, top + box_h - 68), role, font=F["role"], fill=NAVY_SOFT)
    return save(img, "02-team.png")


def post_03_cover(mark, F):
    img, d = canvas()
    paste_mark(img, mark, ((W - 160) // 2, 160), 160)
    d.text(((W - text_size(d, "REEL COVER", F["label"])[0]) // 2, 360), "REEL COVER", font=F["label"], fill=NAVY_SOFT)
    draw_lines(
        d,
        ["A two-person", "studio in", "Montreal."],
        F["hero2"],
        WHITE,
        PAD,
        430,
        gap=4,
        align="center",
        max_w=W - PAD * 2,
    )
    d.text(((W - text_size(d, "CODE & SCALE", F["word"])[0]) // 2, H - 90), "CODE & SCALE", font=F["word"], fill=NAVY_SOFT)
    return save(img, "03-reel-cover.png")


def post_03_story(mark, F):
    img, d = canvas((1080, 1920))
    paste_mark(img, mark, ((1080 - 200) // 2, 420), 200)
    d.text(((1080 - text_size(d, "REEL", F["label"])[0]) // 2, 700), "REEL", font=F["label"], fill=NAVY_SOFT)
    draw_lines(
        d,
        ["A two-person", "studio in", "Montreal."],
        F["hero2"],
        WHITE,
        80,
        780,
        gap=8,
        align="center",
        max_w=920,
    )
    d.text(((1080 - text_size(d, "CODE & SCALE", F["word"])[0]) // 2, 1780), "CODE & SCALE", font=F["word"], fill=NAVY_SOFT)
    return save(img, "03-reel-cover-9x16.png")


def numbered_slide(mark, F, num, title_lines, body_lines, filename, extra=None):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((W - PAD - 80, 78), f"{num} / 06", font=F["label"], fill=MUTED)
    d.text((PAD, 200), num, font=F["num"], fill=NAVY)
    y = 320
    y = draw_lines(d, title_lines, F["title"], WHITE, PAD, y, gap=6)
    y += 28
    draw_lines(d, body_lines, F["body"], MUTED, PAD, y, gap=10)
    if extra:
        draw_lines(d, extra, F["body_sm"], WHITE, PAD, 860, gap=6)
    footer(d, F)
    return save(img, filename)


def post_04(mark, F):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((W - PAD - 80, 78), "01 / 06", font=F["label"], fill=MUTED)
    d.text((PAD, 220), "5 things your", font=F["hero2"], fill=WHITE)
    d.text((PAD, 304), "website needs", font=F["hero2"], fill=WHITE)
    d.text((PAD, 388), "if you want", font=F["hero2"], fill=WHITE)
    d.text((PAD, 472), "more clients.", font=F["hero2"], fill=NAVY_SOFT)
    d.text((PAD, 600), "Swipe  →", font=F["body"], fill=MUTED)
    footer(d, F)
    save(img, "04-1-cover.png")

    numbered_slide(
        mark, F, "01",
        ["It has to work", "on a phone."],
        ["Most of your customers", "will never open a laptop", "to find you."],
        "04-2-phone.png",
    )
    numbered_slide(
        mark, F, "02",
        ["A clear", "next step."],
        ["Call. Book. Order. Directions.", "If they have to hunt for it,", "they leave."],
        "04-3-cta.png",
    )
    numbered_slide(
        mark, F, "03",
        ["Proof you", "exist."],
        ["Real photos. Real hours.", "A name and a neighbourhood.", "Google can find you.", "Humans need to trust you."],
        "04-4-proof.png",
    )
    numbered_slide(
        mark, F, "04",
        ["Fast enough", "that nobody waits."],
        ["A pretty site that takes", "8 seconds to load", "is a closed sign."],
        "04-5-speed.png",
    )
    numbered_slide(
        mark, F, "05",
        ["It should match", "how you show up", "in person."],
        ["If your shop feels premium", "and your site feels like 2014,", "people notice."],
        "04-6-match.png",
        extra=['Need a second pair of eyes?', 'DM us “CHECK” for a free 15-min review.'],
    )


def post_05(mark, F):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((PAD, 170), "3 website mistakes", font=F["title_sm"], fill=WHITE)
    d.text((PAD, 228), "local businesses", font=F["title_sm"], fill=WHITE)
    d.text((PAD, 286), "still make.", font=F["title_sm"], fill=NAVY_SOFT)

    items = [
        ("01", "No phone number", "above the fold"),
        ("02", "Hours that are wrong", "or don’t match Google"),
        ("03", "A “Contact us”", "that goes nowhere"),
    ]
    y = 390
    for num, a, b in items:
        d.rounded_rectangle([PAD, y, W - PAD, y + 150], radius=16, fill=LINE)
        d.text((PAD + 28, y + 36), num, font=F["name"], fill=NAVY_SOFT)
        d.text((PAD + 110, y + 32), a, font=F["title_sm"], fill=WHITE)
        d.text((PAD + 110, y + 88), b, font=F["body"], fill=MUTED)
        y += 170
    footer(d, F)
    return save(img, "05-mistakes.png")


def post_06(mark, F):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((PAD, 170), "MYTH", font=F["label"], fill=NAVY_SOFT)
    draw_lines(d, ["I don’t need a", "website. I have", "Instagram."], F["title"], WHITE, PAD, 210, gap=4)
    d.rectangle([PAD, 470, W - PAD, 472], fill=NAVY)
    d.text((PAD, 510), "REALITY", font=F["label"], fill=NAVY_SOFT)
    draw_lines(d, ["Instagram is rented.", "Your website is yours."], F["title"], WHITE, PAD, 560, gap=4)
    footer(d, F)
    return save(img, "06-myth.png")


def post_07(mark, F):
    img, d = canvas()
    paste_mark(img, mark, ((W - 160) // 2, 120), 160)
    d.text(((W - text_size(d, "WHAT WE BUILD", F["label"])[0]) // 2, 320), "WHAT WE BUILD", font=F["label"], fill=NAVY_SOFT)
    draw_lines(
        d,
        ["Websites that", "get you booked."],
        F["hero2"],
        WHITE,
        PAD,
        380,
        gap=6,
        align="center",
        max_w=W - PAD * 2,
    )
    d.text(((W - text_size(d, "Design  ·  Development  ·  Care", F["body"])[0]) // 2, 620), "Design  ·  Development  ·  Care", font=F["body"], fill=MUTED)
    d.text(((W - text_size(d, "CODE & SCALE  ·  MONTREAL", F["word"])[0]) // 2, H - 90), "CODE & SCALE  ·  MONTREAL", font=F["word"], fill=NAVY_SOFT)
    return save(img, "07-services.png")


def post_08(mark, F):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((PAD, 170), "WE BUILD FOR", font=F["label"], fill=NAVY_SOFT)
    lines = ["Salons", "Restaurants", "Local shops", "Owners who are", "done guessing."]
    y = 230
    for i, line in enumerate(lines):
        color = WHITE if i < 4 else NAVY_SOFT
        d.text((PAD, y), line, font=F["hero2"], fill=color)
        y += 86
    d.text((PAD, 860), "If that’s you, say hi.", font=F["body"], fill=MUTED)
    footer(d, F)
    return save(img, "08-who.png")


def post_09(mark, F, shots: list[Path | None]):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((PAD, 170), "SAMPLE WORK", font=F["label"], fill=NAVY_SOFT)
    draw_lines(d, ["Lumière Salon", "Beauty & booking"], F["hero2"], WHITE, PAD, 230, gap=8)
    d.text((PAD, 470), "A studio sample — not a live client.", font=F["body"], fill=MUTED)
    d.text((PAD, 530), "Soft, premium, built around booking.", font=F["body"], fill=MUTED)
    footer(d, F)
    save(img, "09-1-cover.png")

    labels = [
        ("09-2-home.png", "Mobile-first home"),
        ("09-3-book.png", "Easy booking"),
    ]
    for i, (fname, caption) in enumerate(labels):
        img, d = canvas()
        paste_mark(img, mark, (PAD, 56), 72)
        d.text((PAD + 92, 74), "LUMIÈRE SALON", font=F["label"], fill=NAVY_SOFT)
        frame = [PAD, 160, W - PAD, 900]
        d.rounded_rectangle(frame, radius=20, fill=LINE)
        shot = shots[i] if i < len(shots) else None
        if shot and shot.exists():
            photo = Image.open(shot).convert("RGB")
            box_w, box_h = (W - PAD * 2 - 40), (700)
            photo.thumbnail((box_w, box_h), Image.Resampling.LANCZOS)
            px = PAD + 20 + (box_w - photo.width) // 2
            py = 180
            img.paste(photo, (px, py))
        else:
            d.text((PAD + 40, 480), "Paste Lumière screenshot in Canva", font=F["body"], fill=MUTED)
        d.text((PAD, 930), caption, font=F["body"], fill=WHITE)
        save(img, fname)

    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((PAD, 170), "WHAT CHANGED", font=F["label"], fill=NAVY_SOFT)
    for i, line in enumerate(["Clear services", "Easy booking", "A look that", "matches the chair."]):
        d.text((PAD, 240 + i * 90), line, font=F["hero2"], fill=WHITE)
    d.text((PAD, 820), "Want this for your studio?", font=F["body"], fill=MUTED)
    d.text((PAD, 870), "DM us  SALON", font=F["title_sm"], fill=NAVY_SOFT)
    footer(d, F)
    save(img, "09-4-changed.png")


def post_10(mark, F):
    img, d = canvas()
    paste_mark(img, mark, (PAD, 56), 72)
    d.text((PAD, 160), "QUICK QUESTION", font=F["label"], fill=NAVY_SOFT)
    draw_lines(d, ["What’s the most", "annoying thing", "about your", "website?"], F["title"], WHITE, PAD, 210, gap=4)
    opts = [("1", "Dated"), ("2", "Hard to book"), ("3", "Don’t have one"), ("4", "Invisible on Google")]
    y = 560
    for num, label in opts:
        d.ellipse([PAD, y, PAD + 48, y + 48], outline=NAVY, width=2)
        d.text((PAD + 14, y + 8), num, font=F["name"], fill=NAVY_SOFT)
        d.text((PAD + 70, y + 8), label, font=F["title_sm"], fill=WHITE)
        y += 80
    d.text((PAD, 930), "Vote in our Stories", font=F["body"], fill=MUTED)
    footer(d, F)
    return save(img, "10-poll.png")


def post_11_cover(mark, F):
    img, d = canvas()
    paste_mark(img, mark, ((W - 140) // 2, 140), 140)
    d.text(((W - text_size(d, "REEL COVER", F["label"])[0]) // 2, 320), "REEL COVER", font=F["label"], fill=NAVY_SOFT)
    draw_lines(
        d,
        ["Your Book button", "is probably in", "the wrong place."],
        F["title"],
        WHITE,
        PAD,
        390,
        gap=6,
        align="center",
        max_w=W - PAD * 2,
    )
    d.text(((W - text_size(d, "CODE & SCALE", F["word"])[0]) // 2, H - 90), "CODE & SCALE", font=F["word"], fill=NAVY_SOFT)
    return save(img, "11-reel-cover.png")


def post_11_story(mark, F):
    img, d = canvas((1080, 1920))
    paste_mark(img, mark, ((1080 - 180) // 2, 380), 180)
    d.text(((1080 - text_size(d, "REEL", F["label"])[0]) // 2, 620), "REEL", font=F["label"], fill=NAVY_SOFT)
    draw_lines(
        d,
        ["Your Book button", "is probably in", "the wrong place."],
        F["title"],
        WHITE,
        80,
        720,
        gap=8,
        align="center",
        max_w=920,
    )
    d.text(((1080 - text_size(d, "CODE & SCALE", F["word"])[0]) // 2, 1780), "CODE & SCALE", font=F["word"], fill=NAVY_SOFT)
    return save(img, "11-reel-cover-9x16.png")


def post_12(mark, F):
    img, d = canvas()
    paste_mark(img, mark, ((W - 150) // 2, 90), 150)
    d.text(((W - text_size(d, "MONTH 1", F["label"])[0]) // 2, 280), "MONTH 1", font=F["label"], fill=NAVY_SOFT)
    draw_lines(
        d,
        ["We’re taking", "2 new projects."],
        F["hero2"],
        WHITE,
        PAD,
        340,
        gap=6,
        align="center",
        max_w=W - PAD * 2,
    )
    draw_lines(
        d,
        ["Free 15-min website check", "for Montreal business owners."],
        F["body"],
        MUTED,
        PAD,
        560,
        gap=8,
        align="center",
        max_w=W - PAD * 2,
    )
    btn = "DM  CHECK"
    bw, bh = text_size(d, btn, F["title_sm"])
    bx = (W - bw) // 2
    d.rounded_rectangle([bx - 36, 700, bx + bw + 36, 790], radius=12, fill=NAVY)
    d.text((bx, 718), btn, font=F["title_sm"], fill=WHITE)
    d.text(((W - text_size(d, "CODE & SCALE", F["word"])[0]) // 2, H - 90), "CODE & SCALE", font=F["word"], fill=NAVY_SOFT)
    return save(img, "12-offer.png")


def set_run_font(run, name, size, color, bold=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(*color)
    rPr = run._r.get_or_add_rPr()
    latin = rPr.find(qn("a:latin"))
    if latin is None:
        latin = etree.SubElement(rPr, qn("a:latin"))
    latin.set("typeface", name)


def add_textbox(slide, x, y, w, h, lines, size=28, color=WHITE, bold=False, align="left", font="Arial"):
    box = slide.shapes.add_textbox(px_to_emu(x), px_to_emu(y), px_to_emu(w), px_to_emu(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    align_map = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align_map[align]
        p.space_after = Pt(4)
        run = p.add_run()
        run.text = line
        set_run_font(run, font, size, color, bold)
    return box


def add_logo(slide, mark_path: Path, x, y, width):
    im = Image.open(mark_path)
    ratio = im.height / im.width
    slide.shapes.add_picture(str(mark_path), px_to_emu(x), px_to_emu(y), px_to_emu(width), px_to_emu(width * ratio))


def paint_slide(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*BLACK)


def make_pptx(mark_path: Path, lumiere_shots: list[Path]):
    prs = Presentation()
    prs.slide_width = px_to_emu(1080)
    prs.slide_height = px_to_emu(1080)
    blank = prs.slide_layouts[6]

    def new():
        s = prs.slides.add_slide(blank)
        paint_slide(s)
        return s

    s = new()
    add_logo(s, mark_path, 400, 140, 280)
    add_textbox(s, 80, 470, 920, 220, ["Websites that", "help you grow."], 40, WHITE, True, "center")
    add_textbox(s, 80, 720, 920, 50, ["MONTREAL"], 14, NAVY, True, "center")
    add_textbox(s, 80, 980, 920, 40, ["CODE & SCALE"], 14, NAVY, True, "center")

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 170, 62, 400, 40, ["MEET THE TEAM"], 12, NAVY, True)
    add_textbox(s, 80, 140, 900, 140, ["Two people.", "One studio."], 32, WHITE, True)
    for i, (name, role, hint) in enumerate(
        [
            ("IMANE OUAHID", "Design & Development", "Click this box → replace with Imane’s photo"),
            ("SARA LACHKAR", "Marketing & Clients", "Click this box → replace with Sara’s photo"),
        ]
    ):
        x = 80 + i * 470
        shape = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px_to_emu(x), px_to_emu(320), px_to_emu(430), px_to_emu(520))
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(*LINE)
        shape.line.fill.background()
        photo = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px_to_emu(x + 20), px_to_emu(340), px_to_emu(390), px_to_emu(360))
        photo.fill.solid()
        photo.fill.fore_color.rgb = RGBColor(22, 28, 38)
        photo.line.color.rgb = RGBColor(*NAVY)
        add_textbox(s, x + 24, 500, 380, 80, [hint], 14, MUTED, False, "center")
        add_textbox(s, x + 24, 730, 380, 80, [name, role], 16, WHITE, True)

    s = new()
    add_logo(s, mark_path, 460, 140, 160)
    add_textbox(s, 80, 340, 920, 40, ["REEL COVER"], 12, NAVY, True, "center")
    add_textbox(s, 80, 420, 920, 280, ["A two-person", "studio in", "Montreal."], 36, WHITE, True, "center")
    add_textbox(s, 80, 980, 920, 40, ["CODE & SCALE"], 14, NAVY, True, "center")

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 80, 200, 920, 360, ["5 things your", "website needs", "if you want", "more clients."], 36, WHITE, True)
    add_textbox(s, 80, 620, 400, 40, ["Swipe  →"], 16, MUTED)
    add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)
    add_textbox(s, 700, 980, 300, 40, ["MONTREAL"], 14, MUTED, True, "right")

    carousel = [
        (["01"], ["It has to work", "on a phone."], ["Most of your customers will never open a laptop to find you."]),
        (["02"], ["A clear next step."], ["Call. Book. Order. Directions. If they have to hunt for it, they leave."]),
        (["03"], ["Proof you exist."], ["Real photos. Real hours. A name and a neighbourhood."]),
        (["04"], ["Fast enough that nobody waits."], ["A pretty site that takes 8 seconds to load is a closed sign."]),
        (["05"], ["It should match how you show up in person."], ['Need a second pair of eyes? DM us “CHECK” for a free 15-min review.']),
    ]
    for num, title, body in carousel:
        s = new()
        add_logo(s, mark_path, 80, 50, 72)
        add_textbox(s, 80, 180, 200, 80, num, 48, NAVY, True)
        add_textbox(s, 80, 300, 900, 220, title, 32, WHITE, True)
        add_textbox(s, 80, 540, 900, 200, body, 18, MUTED)
        add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 80, 150, 920, 140, ["3 website mistakes", "local businesses still make."], 28, WHITE, True)
    mistakes = [
        "01   No phone number above the fold",
        "02   Hours that are wrong",
        "03   A “Contact us” that goes nowhere",
    ]
    add_textbox(s, 80, 360, 920, 400, mistakes, 22, WHITE, True)
    add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 80, 160, 200, 40, ["MYTH"], 12, NAVY, True)
    add_textbox(s, 80, 210, 920, 200, ["I don’t need a website.", "I have Instagram."], 32, WHITE, True)
    add_textbox(s, 80, 500, 200, 40, ["REALITY"], 12, NAVY, True)
    add_textbox(s, 80, 550, 920, 180, ["Instagram is rented.", "Your website is yours."], 32, WHITE, True)
    add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)

    s = new()
    add_logo(s, mark_path, 460, 80, 160)
    add_textbox(s, 80, 280, 920, 40, ["WHAT WE BUILD"], 12, NAVY, True, "center")
    add_textbox(s, 80, 340, 920, 200, ["Websites that", "get you booked."], 36, WHITE, True, "center")
    add_textbox(s, 80, 600, 920, 40, ["Design  ·  Development  ·  Care"], 16, MUTED, False, "center")
    add_textbox(s, 80, 980, 920, 40, ["CODE & SCALE  ·  MONTREAL"], 14, NAVY, True, "center")

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 80, 150, 400, 40, ["WE BUILD FOR"], 12, NAVY, True)
    add_textbox(
        s, 80, 210, 920, 520,
        ["Salons", "Restaurants", "Local shops", "Owners who are", "done guessing."],
        36, WHITE, True,
    )
    add_textbox(s, 80, 800, 900, 40, ["If that’s you, say hi."], 16, MUTED)
    add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 80, 160, 400, 40, ["SAMPLE WORK"], 12, NAVY, True)
    add_textbox(s, 80, 220, 920, 200, ["Lumière Salon", "Beauty & booking"], 36, WHITE, True)
    add_textbox(s, 80, 480, 900, 80, ["A studio sample — not a live client."], 16, MUTED)
    add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)

    for caption, shot in [
        ("Mobile-first home", lumiere_shots[0] if lumiere_shots else None),
        ("Easy booking", lumiere_shots[1] if len(lumiere_shots) > 1 else None),
    ]:
        s = new()
        add_logo(s, mark_path, 80, 50, 72)
        add_textbox(s, 170, 62, 500, 40, ["LUMIÈRE SALON"], 12, NAVY, True)
        if shot and shot.exists():
            s.shapes.add_picture(str(shot), px_to_emu(180), px_to_emu(160), px_to_emu(720), px_to_emu(720))
        else:
            ph = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px_to_emu(80), px_to_emu(160), px_to_emu(920), px_to_emu(720))
            ph.fill.solid()
            ph.fill.fore_color.rgb = RGBColor(*LINE)
            add_textbox(s, 80, 480, 920, 40, ["Replace this with a Lumière screenshot"], 16, MUTED, False, "center")
        add_textbox(s, 80, 900, 920, 40, [caption], 16, WHITE, True, "center")

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 80, 160, 400, 40, ["WHAT CHANGED"], 12, NAVY, True)
    add_textbox(s, 80, 220, 920, 400, ["Clear services", "Easy booking", "A look that", "matches the chair."], 32, WHITE, True)
    add_textbox(s, 80, 720, 900, 80, ["Want this for your studio?  DM  SALON"], 18, NAVY_SOFT, True)
    add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)

    s = new()
    add_logo(s, mark_path, 80, 50, 72)
    add_textbox(s, 80, 150, 400, 40, ["QUICK QUESTION"], 12, NAVY, True)
    add_textbox(s, 80, 200, 920, 260, ["What’s the most annoying thing about your website?"], 28, WHITE, True)
    add_textbox(s, 80, 520, 900, 320, ["1  Dated", "2  Hard to book", "3  Don’t have one", "4  Invisible on Google"], 22, WHITE, True)
    add_textbox(s, 80, 880, 900, 40, ["Vote in our Stories"], 16, MUTED)
    add_textbox(s, 80, 980, 400, 40, ["CODE & SCALE"], 14, NAVY, True)

    s = new()
    add_logo(s, mark_path, 470, 120, 140)
    add_textbox(s, 80, 300, 920, 40, ["REEL COVER"], 12, NAVY, True, "center")
    add_textbox(s, 80, 380, 920, 280, ["Your Book button", "is probably in", "the wrong place."], 32, WHITE, True, "center")
    add_textbox(s, 80, 980, 920, 40, ["CODE & SCALE"], 14, NAVY, True, "center")

    s = new()
    add_logo(s, mark_path, 465, 80, 150)
    add_textbox(s, 80, 260, 920, 40, ["MONTH 1"], 12, NAVY, True, "center")
    add_textbox(s, 80, 320, 920, 180, ["We’re taking", "2 new projects."], 36, WHITE, True, "center")
    add_textbox(s, 80, 540, 920, 100, ["Free 15-min website check", "for Montreal business owners."], 16, MUTED, False, "center")
    btn = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, px_to_emu(340), px_to_emu(700), px_to_emu(400), px_to_emu(90))
    btn.fill.solid()
    btn.fill.fore_color.rgb = RGBColor(*NAVY)
    btn.line.fill.background()
    add_textbox(s, 340, 718, 400, 50, ["DM  CHECK"], 20, WHITE, True, "center")
    add_textbox(s, 80, 980, 920, 40, ["CODE & SCALE"], 14, NAVY, True, "center")

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    return OUT_PPTX


def capture_lumiere() -> list[Path]:
    return []


def main():
    OUT_PNG.mkdir(parents=True, exist_ok=True)
    (ROOT / "canva").mkdir(parents=True, exist_ok=True)
    mark = extract_mark(LOGO_SRC)
    mark.save(OUT_MARK)
    F = fonts()
    shots = capture_lumiere()

    post_01(mark, F)
    post_02(mark, F)
    post_03_cover(mark, F)
    post_03_story(mark, F)
    post_04(mark, F)
    post_05(mark, F)
    post_06(mark, F)
    post_07(mark, F)
    post_08(mark, F)
    post_09(mark, F, shots)
    post_10(mark, F)
    post_11_cover(mark, F)
    post_11_story(mark, F)
    post_12(mark, F)
    pptx = make_pptx(OUT_MARK, shots)
    print("PNG ->", OUT_PNG)
    print("PPTX ->", pptx)


if __name__ == "__main__":
    main()
