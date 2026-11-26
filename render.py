#!/usr/bin/env python3
"""Draw the 26 November 2026 morning-edition news front page.

Deterministic renderer: fixed story data from NOTES.md, fixed coordinates,
no clock, no randomness, no network. Writes poster.png beside this file.
Cutoff is 02:00 UTC; later-today fixtures are drawn hollow and labelled
as due today, with no scores or decisions claimed.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = Path(__file__).resolve().with_name("poster.png")

CREAM = (244, 239, 227)
PAPER = (251, 248, 240)
INK = (20, 33, 61)
NAVY = (16, 42, 78)
RED = (178, 43, 43)
TEAL = (18, 116, 118)
GOLD = (201, 154, 52)
SKY = (154, 197, 214)
MUTED = (91, 101, 117)
LIGHT_LINE = (205, 196, 178)
WHITE = (255, 255, 255)
BLACK = (12, 16, 24)
GREEN = (46, 140, 84)

FONT_PATHS = {
    "serif_bold": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def font(kind, size):
    return ImageFont.truetype(FONT_PATHS[kind], size)


F = {
    "mast": font("serif_bold", 57),
    "sub": font("sans_bold", 19),
    "kicker": font("sans_bold", 12),
    "badge": font("sans_bold", 15),
    "num_value": font("sans_bold", 25),
    "num_label": font("sans_bold", 10),
    "region": font("sans_bold", 13),
    "hero_sub": font("sans", 15),
    "card_sub": font("sans", 13),
    "panel_title": font("sans_bold", 15),
    "tiny": font("sans", 11),
    "tiny_bold": font("sans_bold", 11),
    "market": font("sans_bold", 15),
}


def text_w(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def draw_center(draw, cx, y, text, fnt, fill):
    draw.text((cx - text_w(draw, text, fnt) / 2, y), text, font=fnt, fill=fill)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else f"{current} {word}"
        if text_w(draw, trial, fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, x, y, text, fnt, fill, max_width, leading=4, max_lines=None):
    lines = wrap(draw, text, fnt, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    step = fnt.size + leading
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def panel(draw, box, fill=PAPER, outline=INK, width=2):
    draw.rounded_rectangle(box, radius=10, fill=fill, outline=outline, width=width)


def chip(draw, x, y, text, fill=RED):
    w = text_w(draw, text, F["kicker"]) + 18
    draw.rounded_rectangle((x, y, x + w, y + 24), radius=6, fill=fill)
    draw.text((x + 9, y + 5), text, font=F["kicker"], fill=WHITE)
    return w


def draw_header(draw):
    draw.rectangle((0, 0, W, H), fill=CREAM)
    draw.rectangle((14, 14, W - 14, H - 14), outline=INK, width=3)
    draw.line((28, 104, W - 28, 104), fill=RED, width=4)
    draw.text((30, 28), "WORLD NEWS - ONE DAY", font=F["kicker"], fill=RED)
    draw.text((30, 46), "MORNING EDITION", font=F["kicker"], fill=NAVY)
    draw_center(draw, W / 2, 20, "THE DAY IN FULL", F["mast"], INK)
    draw_center(draw, W / 2, 78, "Thursday 26 November 2026 - verified to 02:00 UTC", F["sub"], INK)
    draw.rounded_rectangle((856, 30, 994, 66), radius=8, fill=RED)
    draw_center(draw, 925, 39, "22 STORIES", F["badge"], WHITE)


def draw_number_strip(draw):
    box = (28, 114, 996, 168)
    draw.rounded_rectangle(box, radius=8, fill=NAVY)
    stats = [
        ("3.25%", "BANK OF KOREA RATE"),
        ("3.9%", "KOREA 2026 GROWTH FCST"),
        ("+1.8%", "KOSPI EARLY TRADE"),
        ("+1.4%", "NIKKEI EARLY TRADE"),
        ("168", "TAI PO DEAD, 1 YEAR ON"),
        ("02:00", "CUTOFF UTC"),
    ]
    cell_w = (box[2] - box[0]) / len(stats)
    for i, (value, label) in enumerate(stats):
        x = box[0] + i * cell_w
        if i:
            draw.line((x, box[1] + 8, x, box[3] - 8), fill=(80, 105, 145), width=2)
        draw_center(draw, x + cell_w / 2, box[1] + 5, value, F["num_value"], WHITE)
        label_font = F["num_label"] if text_w(draw, label, F["num_label"]) <= cell_w - 8 else font("sans_bold", 8)
        draw_center(draw, x + cell_w / 2, box[1] + 36, label, label_font, (205, 220, 240))


def draw_region_bar(draw):
    regions = [
        ("ASIA-PACIFIC 13", TEAL),
        ("EUROPE 4", NAVY),
        ("AMERICAS 3", RED),
        ("GLOBAL MKTS 2", GOLD),
        ("AFRICA / M.EAST 0*", (96, 74, 140)),
    ]
    x = 28
    y = 176
    w = 968 / len(regions)
    for label, color in regions:
        draw.rectangle((x, y, x + w - 4, y + 28), fill=color)
        draw_center(draw, x + (w - 4) / 2, y + 6, label, F["region"], WHITE)
        x += w


def draw_korea_hero(draw):
    box = (28, 212, 528, 500)
    panel(draw, box, fill=(24, 52, 92))
    x1, y1, x2, y2 = box
    # bank columns
    bx = x1 + 36
    draw.polygon([(bx, y1 + 52), (bx + 150, y1 + 22), (bx + 300, y1 + 52)], fill=(225, 230, 235))
    for i in range(5):
        cx = bx + 18 + i * 58
        draw.rectangle((cx, y1 + 58, cx + 22, y1 + 132), fill=(225, 230, 235))
    draw.rectangle((bx - 6, y1 + 132, bx + 306, y1 + 146), fill=(225, 230, 235))
    draw_center(draw, bx + 150, y1 + 150, "BANK OF KOREA", font("sans_bold", 13), WHITE)
    # rising chart line
    pts = [(x1 + 360, y1 + 140), (x1 + 395, y1 + 112), (x1 + 420, y1 + 122), (x1 + 460, y1 + 78)]
    draw.line(pts, fill=(120, 220, 150), width=6)
    draw.polygon([(x1 + 460, y1 + 62), (x1 + 478, y1 + 84), (x1 + 448, y1 + 86)], fill=(120, 220, 150))
    for px, py in pts:
        draw.ellipse((px - 6, py - 6, px + 6, py + 6), fill=WHITE, outline=(120, 220, 150), width=3)
    draw.text((x1 + 356, y1 + 150), "3.00% -> 3.25%", font=font("sans_bold", 16), fill=WHITE)
    chip(draw, x1 + 14, y1 + 14, "1-2  ASIA-PACIFIC", fill=TEAL)
    draw.rectangle((x1 + 2, y2 - 96, x2 - 2, y2 - 2), fill=PAPER)
    draw.text((x1 + 16, y2 - 88), "KOREA HIKES AS ASIA REBOUNDS", font=font("serif_bold", 22), fill=INK)
    draw_wrapped(
        draw,
        x1 + 16,
        y2 - 52,
        "Rate to 3.25%, growth forecast to 3.9%; Kospi +1.8%, Nikkei +1.4% early.",
        F["hero_sub"],
        MUTED,
        468,
        leading=3,
        max_lines=2,
    )


def draw_hongkong_hero(draw):
    box = (544, 212, 996, 500)
    panel(draw, box, fill=(38, 44, 66))
    x1, y1, x2, y2 = box
    # residential towers, one darkened
    for i, tx in enumerate([x1 + 36, x1 + 128, x1 + 220, x1 + 312]):
        dark = i == 1
        fill = (70, 74, 88) if dark else (110, 118, 138)
        draw.rectangle((tx, y1 + 44, tx + 72, y1 + 178), fill=fill, outline=WHITE, width=2)
        for r in range(6):
            for c in range(3):
                wx = tx + 10 + c * 20
                wy = y1 + 56 + r * 20
                lit = (r + c + i) % 3 == 0 and not dark
                draw.rectangle((wx, wy, wx + 12, wy + 12), fill=(250, 215, 130) if lit else (52, 58, 74))
    # candles
    for i in range(7):
        cx = x1 + 70 + i * 52
        cy = y1 + 168
        draw.ellipse((cx - 7, cy - 16, cx + 7, cy + 2), fill=(250, 205, 70))
        draw.rectangle((cx - 8, cy + 2, cx + 8, cy + 16), fill=(240, 240, 235))
    chip(draw, x1 + 14, y1 + 14, "8-9  ASIA-PACIFIC", fill=TEAL)
    draw.rectangle((x1 + 2, y2 - 96, x2 - 2, y2 - 2), fill=PAPER)
    draw.text((x1 + 16, y2 - 88), "HONG KONG REMEMBERS TAI PO", font=font("serif_bold", 21), fill=INK)
    draw_wrapped(
        draw,
        x1 + 16,
        y2 - 52,
        "First anniversary today: 168 dead, nearly 5,000 displaced; memorial sought.",
        F["hero_sub"],
        MUTED,
        420,
        leading=3,
        max_lines=2,
    )


def draw_card_base(draw, box, label, color):
    panel(draw, box, fill=PAPER)
    chip(draw, box[0] + 10, box[1] + 10, label, fill=color)


def draw_eu_card(draw):
    box = (28, 512, 340, 654)
    draw_card_base(draw, box, "13  EUROPE - DUE TODAY", NAVY)
    x1, y1, x2, y2 = box
    # circle of stars
    import math

    cx, cy = x1 + 80, y1 + 62
    for i in range(12):
        ang = 2 * math.pi * i / 12
        sx = cx + 30 * math.cos(ang)
        sy = cy + 30 * math.sin(ang)
        draw.ellipse((sx - 5, sy - 5, sx + 5, sy + 5), fill=GOLD)
    draw.text((x1 + 128, y1 + 44), "BRUSSELS", font=font("sans_bold", 16), fill=NAVY)
    draw.text((x1 + 128, y1 + 64), "08:15 CET arrivals", font=F["tiny_bold"], fill=MUTED)
    draw.text((x1 + 14, y1 + 86), "EU LEADERS MEET TODAY", font=font("serif_bold", 17), fill=INK)
    draw_wrapped(
        draw,
        x1 + 14,
        y1 + 110,
        "Budget 2028-34 + Ukraine 2027 funds. No decision yet.",
        F["card_sub"],
        MUTED,
        284,
        leading=2,
        max_lines=2,
    )


def draw_thanks_card(draw):
    box = (356, 512, 668, 654)
    draw_card_base(draw, box, "15-17  AMERICAS - TODAY", RED)
    x1, y1, x2, y2 = box
    # simple turkey silhouette + storm lines
    tx, ty = x1 + 70, y1 + 62
    for ang in (-50, -25, 0, 25):
        import math as _m

        ex = tx - 30 + 26 * _m.sin(_m.radians(ang))
        ey = ty - 26 - 10 * _m.cos(_m.radians(ang))
        draw.line((tx - 18, ty - 4, ex, ey), fill=(120, 74, 40), width=6)
    draw.ellipse((tx - 34, ty - 20, tx + 34, ty + 22), fill=(150, 96, 52))
    draw.ellipse((tx + 22, ty - 34, tx + 48, ty - 8), fill=(150, 96, 52))
    draw.polygon([(tx + 46, ty - 22), (tx + 62, ty - 17), (tx + 46, ty - 12)], fill=GOLD)
    for i in range(3):
        sx = x1 + 150 + i * 46
        draw.line((sx, y1 + 40, sx - 14, y1 + 78), fill=SKY, width=5)
    draw.text((x1 + 14, y1 + 86), "THANKSGIVING STORM DUE", font=font("serif_bold", 17), fill=INK)
    draw_wrapped(
        draw,
        x1 + 14,
        y1 + 110,
        "US markets shut; waivers cover today. NFL x3 tonight.",
        F["card_sub"],
        MUTED,
        284,
        leading=2,
        max_lines=2,
    )


def draw_tonight_card(draw):
    box = (684, 512, 996, 654)
    draw_card_base(draw, box, "14,18-19  TONIGHT", TEAL)
    x1, y1, x2, y2 = box
    # chessboard corner + ball
    bx, by = x1 + 18, y1 + 38
    for r in range(3):
        for c in range(4):
            col = INK if (r + c) % 2 else PAPER
            draw.rectangle((bx + c * 16, by + r * 16, bx + c * 16 + 16, by + r * 16 + 16), fill=col, outline=INK)
    draw.ellipse((x1 + 120, y1 + 40, x1 + 164, y1 + 84), fill=WHITE, outline=INK, width=3)
    draw.polygon([(x1 + 142, y1 + 52), (x1 + 152, y1 + 62), (x1 + 142, y1 + 72), (x1 + 132, y1 + 62)], fill=INK)
    draw.text((x1 + 178, y1 + 48), "NO SCORES YET", font=font("sans_bold", 14), fill=RED)
    draw.text((x1 + 14, y1 + 86), "CHESS + 36 MATCHES TONIGHT", font=font("serif_bold", 15), fill=INK)
    draw_wrapped(
        draw,
        x1 + 14,
        y1 + 110,
        "Game 3 at 14:00 UTC; Europa + Conference League later.",
        F["card_sub"],
        MUTED,
        284,
        leading=2,
        max_lines=2,
    )


def draw_timeline(draw):
    box = (28, 664, 996, 728)
    panel(draw, box, fill=PAPER)
    x1, y1, x2, y2 = box
    draw.text((x1 + 14, y1 + 24), "TODAY UTC", font=F["panel_title"], fill=INK)
    line_y = y1 + 38
    start_x, end_x = x1 + 150, x2 - 45
    draw.line((start_x, line_y, end_x, line_y), fill=INK, width=3)
    events = [
        (0.27, "00:16 Nikkei +1.3%", True, True),
        (1.27, "01:16 BOK hike", False, True),
        (7.25, "07:15 EU arrivals", True, False),
        (14.0, "14:00 chess G3", False, False),
        (17.75, "17:45 Europa", True, False),
    ]
    for hour, label, above, done in events:
        x = start_x + (hour / 20.0) * (end_x - start_x)
        if done:
            draw.ellipse((x - 7, line_y - 7, x + 7, line_y + 7), fill=RED, outline=WHITE, width=2)
        else:
            draw.ellipse((x - 7, line_y - 7, x + 7, line_y + 7), outline=RED, width=3, fill=PAPER)
        lines = label.split("\n")
        label_w = max(text_w(draw, line, F["tiny_bold"]) for line in lines)
        lx = min(max(x - label_w / 2, x1 + 145), x2 - label_w - 8)
        ly = y1 + 6 if above else y1 + 48
        for line in lines:
            draw.text((lx, ly), line, font=F["tiny_bold"], fill=INK)
            ly += 13


def draw_markets(draw):
    box = (28, 736, 996, 784)
    draw.rounded_rectangle(box, radius=8, fill=INK)
    x1, y1, x2, y2 = box
    draw.text((x1 + 16, y1 + 13), "MARKETS", font=F["panel_title"], fill=GOLD)
    draw.text((x1 + 118, y1 + 7), "25 Nov close: Dow +0.33%  -  S&P 500 -0.25%  -  Nasdaq -0.62%", font=F["market"], fill=WHITE)
    draw.text((x1 + 118, y1 + 28), "26 Nov early: Kospi +1.8%  -  Nikkei +1.4%  -  WTI $84  -  Brent $95", font=F["market"], fill=(205, 220, 240))


def pin(draw, x, y, number, color=RED):
    draw.ellipse((x - 10, y - 10, x + 10, y + 10), fill=color, outline=WHITE, width=2)
    label = str(number)
    fnt = font("sans_bold", 9 if len(label) > 1 else 10)
    draw.text((x - text_w(draw, label, fnt) / 2, y - 6), label, font=fnt, fill=WHITE)


def draw_map(draw):
    box = (28, 792, 328, 1000)
    panel(draw, box, fill=(231, 240, 243))
    x1, y1, x2, y2 = box
    draw.text((x1 + 14, y1 + 10), "MAP PINS", font=F["panel_title"], fill=INK)
    draw.polygon([(x1 + 28, y1 + 58), (x1 + 86, y1 + 42), (x1 + 112, y1 + 66), (x1 + 88, y1 + 96), (x1 + 48, y1 + 92)], fill=(222, 205, 164), outline=MUTED)
    draw.polygon([(x1 + 82, y1 + 104), (x1 + 112, y1 + 108), (x1 + 102, y1 + 150), (x1 + 78, y1 + 138)], fill=(222, 205, 164), outline=MUTED)
    draw.polygon([(x1 + 142, y1 + 52), (x1 + 176, y1 + 44), (x1 + 190, y1 + 66), (x1 + 160, y1 + 78), (x1 + 140, y1 + 68)], fill=(222, 205, 164), outline=MUTED)
    draw.polygon([(x1 + 154, y1 + 86), (x1 + 190, y1 + 82), (x1 + 198, y1 + 126), (x1 + 172, y1 + 150), (x1 + 150, y1 + 120)], fill=(222, 205, 164), outline=MUTED)
    draw.polygon([(x1 + 190, y1 + 48), (x1 + 268, y1 + 42), (x1 + 282, y1 + 76), (x1 + 238, y1 + 104), (x1 + 202, y1 + 82)], fill=(222, 205, 164), outline=MUTED)
    draw.polygon([(x1 + 244, y1 + 132), (x1 + 282, y1 + 128), (x1 + 288, y1 + 152), (x1 + 250, y1 + 158)], fill=(222, 205, 164), outline=MUTED)
    pin(draw, x1 + 72, y1 + 70, 15, NAVY)
    pin(draw, x1 + 158, y1 + 58, 13, NAVY)
    pin(draw, x1 + 208, y1 + 78, 1, TEAL)
    pin(draw, x1 + 238, y1 + 94, 8, TEAL)
    pin(draw, x1 + 232, y1 + 112, 10, TEAL)
    pin(draw, x1 + 260, y1 + 150, 6, TEAL)
    pin(draw, x1 + 196, y1 + 52, 14, NAVY)
    draw.text((x1 + 14, y2 - 24), "Pins keyed to story numbers.", font=F["tiny"], fill=MUTED)


def draw_also(draw):
    box = (344, 792, 734, 1000)
    panel(draw, box, fill=PAPER)
    x1, y1, x2, y2 = box
    draw.text((x1 + 14, y1 + 10), "ALSO TODAY", font=F["panel_title"], fill=INK)
    left = [
        "3 Asia gauge +0.7%",
        "6 Topix +0.9%, ASX +0.7%",
        "7 GIFT Nifty +0.60%",
        "10 India Constitution Day",
        "11 Delhi HC hearing today*",
        "12 Nagpur rally today*",
    ]
    right = [
        "20 Oil: WTI $84, Brent $95",
        "21 S&P futures +0.5%",
        "22 Kosdaq +1.62% early",
        "* Hollow = due later today",
        "Europe/US day still ahead",
        "Full-day update tonight",
    ]
    y = y1 + 36
    for item in left:
        draw.text((x1 + 14, y), item, font=F["tiny"], fill=INK)
        y += 14
    y = y1 + 36
    for item in right:
        draw.text((x1 + 202, y), item, font=F["tiny"], fill=INK)
        y += 14
    draw.line((x1 + 192, y1 + 36, x1 + 192, y2 - 14), fill=LIGHT_LINE, width=2)
    draw.text((x1 + 14, y2 - 40), "*Africa/M.East: none verified by 02:00 UTC.", font=F["tiny_bold"], fill=RED)


def draw_date_check(draw):
    box = (750, 792, 996, 1000)
    panel(draw, box, fill=(255, 248, 230), outline=RED)
    x1, y1, x2, y2 = box
    draw.text((x1 + 14, y1 + 10), "DATE CHECK", font=F["panel_title"], fill=RED)
    items = [
        "All counted stories: 26 Nov, by 02:00 UTC.",
        "Kyiv ballistic hit: late 25 Nov - excluded.",
        "Gaza 25 Nov toll 10 - excluded.",
        "Chess Game 2 draw: 25 Nov - excluded.",
        "US close/Beige Book: 25 Nov, labelled.",
        "Football scores online: predictions only.",
    ]
    y = y1 + 34
    for item in items:
        draw.ellipse((x1 + 14, y + 5, x1 + 20, y + 11), fill=RED)
        y = draw_wrapped(draw, x1 + 26, y, item, F["tiny"], INK, 204, leading=1, max_lines=2)
        y += 3


def main():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw_header(draw)
    draw_number_strip(draw)
    draw_region_bar(draw)
    draw_korea_hero(draw)
    draw_hongkong_hero(draw)
    draw_eu_card(draw)
    draw_thanks_card(draw)
    draw_tonight_card(draw)
    draw_timeline(draw)
    draw_markets(draw)
    draw_map(draw)
    draw_also(draw)
    draw_date_check(draw)
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
