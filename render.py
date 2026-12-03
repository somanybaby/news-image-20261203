#!/usr/bin/env python3
"""Daily news infographic renderer for news-image-20261203.

Draws "THE WORLD IN ONE DAY — Thursday, December 3, 2026" as a 1024x1024
PNG with PIL only: no network, no external assets, fully deterministic
(fixed layout, fixed pseudo-random seeds). Run: python3 render.py
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (11, 18, 32)
PANEL = (19, 30, 51)
PANEL_EDGE = (43, 62, 102)
INK = (242, 239, 230)
MUTED = (159, 176, 204)
FAINT = (110, 128, 160)
GOLD = (232, 179, 60)
RED = (228, 87, 46)
TEAL = (46, 196, 182)
VIOLET = (155, 126, 222)
SKY = (78, 168, 222)
GREEN = (107, 203, 119)
AMBER = (242, 169, 59)
ROSE = (239, 111, 108)
CREAM_PANEL = (240, 234, 216)
DARK_INK = (24, 30, 44)
SUB_INK = (70, 76, 92)

FDIR = "/usr/share/fonts/truetype/noto/"
F_SERIF_BLACK = FDIR + "NotoSerif-Black.ttf"
F_BLACK = FDIR + "NotoSans-Black.ttf"
F_XBOLD = FDIR + "NotoSans-ExtraBold.ttf"
F_BOLD = FDIR + "NotoSans-Bold.ttf"
F_SEMI = FDIR + "NotoSans-SemiBold.ttf"
F_REG = FDIR + "NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, fnt):
    return draw.textbbox((0, 0), s, font=fnt)[2]


def wrap(draw, s, fnt, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(draw, t, fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, fill=PANEL, edge=PANEL_EDGE, radius=10):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=edge, width=1)


def tag(draw, x, y, s, color):
    f = font(F_XBOLD, 15)
    w = text_w(draw, s, f) + 18
    draw.rounded_rectangle([x, y, x + w, y + 24], radius=4, fill=color)
    draw.text((x + 9, y + 4), s, font=f, fill=(10, 14, 24))
    return x + w


def body_lines(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def draw_header(draw):
    draw.rectangle([0, 0, W, 6], fill=GOLD)
    f_date = font(F_XBOLD, 19)
    s = "THURSDAY · DECEMBER 3, 2026 · WORLD EDITION"
    draw.text(((W - text_w(draw, s, f_date)) / 2, 18), s, font=f_date, fill=GOLD)
    f_title = font(F_SERIF_BLACK, 56)
    t = "THE WORLD IN ONE DAY"
    draw.text(((W - text_w(draw, t, f_title)) / 2, 42), t, font=f_title, fill=INK)
    f_sub = font(F_SEMI, 18)
    sub = "A summit in Beijing, a legend lost, drones over Kyiv — and 2.8 billion stars charted."
    draw.text(((W - text_w(draw, sub, f_sub)) / 2, 108), sub, font=f_sub, fill=MUTED)


def draw_hall(draw, x, y, w, h):
    """Stylised Great Hall: pediment, columns, steps; two flag chips above."""
    cx = x + w // 2
    draw.polygon([(x + 8, y + 32), (cx, y + 4), (x + w - 8, y + 32)], fill=(214, 196, 160))
    draw.rectangle([x + 8, y + 32, x + w - 8, y + 40], fill=(190, 168, 128))
    col_w, gap = 14, 16
    n = 7
    total = n * col_w + (n - 1) * gap
    sx = cx - total // 2
    for i in range(n):
        cx0 = sx + i * (col_w + gap)
        draw.rectangle([cx0, y + 46, cx0 + col_w, y + h - 24], fill=(226, 214, 184))
        draw.rectangle([cx0 - 2, y + 42, cx0 + col_w + 2, y + 48], fill=(190, 168, 128))
    draw.rectangle([x + 4, y + h - 22, x + w - 4, y + h - 14], fill=(170, 150, 112))
    draw.rectangle([x, y + h - 12, x + w, y + h - 4], fill=(140, 122, 88))
    for fx, kind in [(x + 14, "cn"), (x + w - 62, "kp")]:
        draw.line([fx, y - 8, fx, y + 42], fill=(200, 205, 215), width=3)
        if kind == "cn":
            draw.rectangle([fx + 3, y - 8, fx + 45, y + 18], fill=(222, 41, 16))
            draw.ellipse([fx + 8, y - 4, fx + 16, y + 4], fill=(255, 222, 0))
            for dx, dy in [(20, -5), (24, 0), (24, 6), (20, 10)]:
                draw.ellipse([fx + dx, y + dy, fx + dx + 4, y + dy + 4], fill=(255, 222, 0))
        else:
            draw.rectangle([fx + 3, y - 8, fx + 45, y + 18], fill=(2, 79, 165))
            draw.rectangle([fx + 3, y - 1, fx + 45, y + 11], fill=(237, 28, 39))
            draw.rectangle([fx + 3, y - 1, fx + 45, y + 1], fill=(255, 255, 255))
            draw.rectangle([fx + 3, y + 9, fx + 45, y + 11], fill=(255, 255, 255))
            draw.ellipse([fx + 7, y + 1, fx + 15, y + 9], fill=(255, 255, 255))


def draw_hero(draw):
    panel(draw, [16, 142, 1008, 338])
    draw.rectangle([16, 142, 22, 338], fill=GOLD)
    tag(draw, 36, 156, "BEIJING SUMMIT", GOLD)
    f_h = font(F_SERIF_BLACK, 30)
    draw.text((36, 188), "Xi rolls out the red carpet for Kim", font=f_h, fill=INK)
    f_b = font(F_REG, 17)
    lines = wrap(draw, "Kim Jong Un's first state visit to China. Xi pledged \"steadfast "
                       "support\" for Pyongyang \"no matter how the international situation "
                       "may change\"; denuclearisation went unmentioned.", f_b, 590)
    body_lines(draw, 36, 232, lines, f_b, MUTED, 22)
    f_n = font(F_BLACK, 30)
    draw.text((36, 304), "44 YEARS", font=f_n, fill=GOLD)
    f_c = font(F_SEMI, 14)
    draw.text((36 + text_w(draw, "44 YEARS", f_n) + 14, 316),
              "since a North Korean leader last made a state visit to China", font=f_c, fill=MUTED)
    draw_hall(draw, 656, 196, 322, 120)


def draw_chart(draw, x, y, w, h, color):
    draw.line([x, y + h, x + w, y + h], fill=(150, 140, 115), width=2)
    draw.line([x, y, x, y + h], fill=(150, 140, 115), width=2)
    pts = [(x + 6, y + h - 8), (x + w * 0.3, y + h - 16), (x + w * 0.55, y + h - 12),
           (x + w * 0.78, y + h * 0.45), (x + w - 8, y + 8)]
    draw.line(pts, fill=color, width=4)
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=color)
    draw.polygon([(x + w - 8, y + 2), (x + w - 20, y + 12), (x + w - 6, y + 16)], fill=color)


def draw_buffett(draw):
    panel(draw, [16, 346, 504, 570], fill=CREAM_PANEL, edge=(200, 190, 160))
    tag(draw, 36, 360, "OBITUARY · 1930-2026", (60, 60, 60))
    f_h = font(F_SERIF_BLACK, 30)
    draw.text((36, 390), "Warren Buffett, 96", font=f_h, fill=DARK_INK)
    f_b = font(F_REG, 16)
    lines = wrap(draw, "The \"Oracle of Omaha\" died peacefully on Dec 1. Tributes poured "
                       "in from Obama, Gates and Dimon.", f_b, 276)
    body_lines(draw, 36, 430, lines, f_b, SUB_INK, 20)
    f_s = font(F_BLACK, 24)
    draw.text((36, 500), "$20M to $1.2T", font=f_s, fill=(146, 96, 10))
    f_c = font(F_SEMI, 14)
    draw.text((36, 530), "Berkshire's value, 1965 to today", font=f_c, fill=SUB_INK)
    draw.text((36, 548), "$72B+ given to charity", font=f_c, fill=SUB_INK)
    draw_chart(draw, 336, 400, 148, 106, (146, 96, 10))
    draw.text((336, 512), "+5,500,000%", font=font(F_BOLD, 15), fill=(146, 96, 10))
    draw.text((336, 531), "share price 1964-2025", font=font(F_REG, 13), fill=SUB_INK)


def draw_drone(draw, cx, cy, s, color):
    draw.line([cx - s, cy - s, cx + s, cy + s], fill=color, width=4)
    draw.line([cx - s, cy + s, cx + s, cy - s], fill=color, width=4)
    for dx, dy in [(-s, -s), (s, -s), (-s, s), (s, s)]:
        draw.ellipse([cx + dx - 9, cy + dy - 4, cx + dx + 9, cy + dy + 4], outline=color, width=3)
    draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)


def draw_skyline(draw, x, y, w):
    import random
    rng = random.Random(20261203)
    bx = x
    base = y + 58
    while bx < x + w - 14:
        bw = rng.randint(14, 26)
        bh = rng.randint(20, 56)
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(52, 66, 96))
        for wy in range(base - bh + 6, base - 6, 9):
            for wx in range(bx + 3, bx + bw - 4, 7):
                if rng.random() < 0.45:
                    draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(232, 197, 110))
        bx += bw + 3
    draw.rectangle([x, base, x + w, base + 3], fill=FAINT)


def draw_kyiv(draw):
    panel(draw, [520, 346, 1008, 570])
    draw.rectangle([520, 346, 526, 570], fill=RED)
    tag(draw, 540, 360, "UKRAINE WAR", RED)
    f_h = font(F_SERIF_BLACK, 29)
    draw.text((540, 390), "Drones hit Kyiv's heart", font=f_h, fill=INK)
    f_b = font(F_REG, 16)
    lines = wrap(draw, "Russian strikes killed at least 24 and wounded 90 across Ukraine, "
                       "damaging the German embassy and the National Opera. NATO ministers "
                       "met in Brussels; Rubio warned the war could spread.", f_b, 300)
    body_lines(draw, 540, 428, lines, f_b, MUTED, 20)
    f_s = font(F_BLACK, 26)
    draw.text((540, 534), "24+ dead · 90 hurt", font=f_s, fill=ROSE)
    draw_drone(draw, 912, 442, 24, ROSE)
    draw_drone(draw, 868, 484, 15, (200, 120, 110))
    draw_skyline(draw, 848, 496, 140)


def draw_chip(draw, x, y, s, color):
    draw.rounded_rectangle([x, y, x + s, y + s], radius=6, outline=color, width=3)
    draw.rectangle([x + s * 0.3, y + s * 0.3, x + s * 0.7, y + s * 0.7], outline=color, width=2)
    for i in range(4):
        p = x + s * (0.18 + i * 0.21)
        draw.line([p, y - 8, p, y], fill=color, width=3)
        draw.line([p, y + s, p, y + s + 8], fill=color, width=3)
        draw.line([x - 8, p - x + y, x, p - x + y], fill=color, width=3)
        draw.line([x + s, p - x + y, x + s + 8, p - x + y], fill=color, width=3)


def draw_nvidia(draw):
    panel(draw, [16, 578, 336, 762])
    tag(draw, 32, 590, "TECH · CAPITOL HILL", TEAL)
    f_h = font(F_SERIF_BLACK, 24)
    draw.text((32, 618), "Nvidia in the dock", font=f_h, fill=INK)
    f_b = font(F_REG, 15)
    lines = wrap(draw, "Nvidia's top lawyer testified on alleged chip smuggling to China. "
                       "Huang defends the sales.", f_b, 272)
    body_lines(draw, 32, 650, lines, f_b, MUTED, 20)
    f_s = font(F_BLACK, 19)
    draw.text((32, 722), "DEC 17", font=f_s, fill=TEAL)
    draw.text((32 + text_w(draw, "DEC 17", f_s) + 10, 725), "next hearing",
              font=font(F_REG, 14), fill=MUTED)
    draw_chip(draw, 256, 712, 42, TEAL)


def draw_barrel(draw, x, y, w, h, color):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, outline=color, width=3)
    for fy in (0.25, 0.5, 0.75):
        draw.line([x + 3, y + h * fy, x + w - 3, y + h * fy], fill=color, width=2)
    draw.polygon([(x + w / 2, y + h * 0.3), (x + w * 0.36, y + h * 0.52),
                  (x + w * 0.64, y + h * 0.52)], fill=color)
    draw.ellipse([x + w * 0.36, y + h * 0.42, x + w * 0.64, y + h * 0.66], fill=color)


def draw_oil(draw):
    panel(draw, [352, 578, 672, 762])
    tag(draw, 368, 590, "ENERGY · HORMUZ", AMBER)
    f_h = font(F_SERIF_BLACK, 24)
    draw.text((368, 618), "Oil climbs on attacks", font=f_h, fill=INK)
    f_n = font(F_BLACK, 34)
    draw.text((368, 646), "$95.53", font=f_n, fill=AMBER)
    draw.text((368 + text_w(draw, "$95.53", f_n) + 10, 660), "Brent, 3rd day up",
              font=font(F_SEMI, 15), fill=MUTED)
    f_b = font(F_REG, 15)
    lines = wrap(draw, "Tankers struck mines near Hormuz; Iran threatens energy sites. "
                       "Goldman: $105.", f_b, 216)
    body_lines(draw, 368, 690, lines, f_b, MUTED, 20)
    draw_barrel(draw, 598, 692, 50, 62, AMBER)


def draw_boat(draw, x, y, w, color):
    hull_y = y + 30
    draw.polygon([(x, hull_y), (x + w, hull_y), (x + w - 16, hull_y + 20), (x + 16, hull_y + 20)],
                 fill=color)
    draw.line([x + w * 0.5, hull_y, x + w * 0.5, y - 4], fill=color, width=3)
    draw.polygon([(x + w * 0.5 + 3, y - 2), (x + w * 0.5 + 3, hull_y - 3),
                  (x + w * 0.5 + 24, hull_y - 3)], fill=(240, 234, 216))
    import math
    for row, yy in enumerate([hull_y + 24, hull_y + 31]):
        pts = [(x + i, yy + 3 * math.sin(i / 9.0 + row)) for i in range(0, w, 4)]
        draw.line(pts, fill=SKY, width=2)


def draw_boat_panel(draw):
    panel(draw, [688, 578, 1008, 762])
    tag(draw, 704, 590, "MIGRATION · ATLANTIC", SKY)
    f_h = font(F_SERIF_BLACK, 24)
    draw.text((704, 618), "224 dead off Mauritania", font=f_h, fill=INK)
    f_b = font(F_REG, 15)
    lines = wrap(draw, "A Senegalese boat bound for the Canary Islands capsized near "
                       "Nouadhibou. IOM: 870+ deaths on the route in 2026.", f_b, 272)
    body_lines(draw, 704, 650, lines, f_b, MUTED, 20)
    f_s = font(F_BLACK, 18)
    draw.text((704, 722), "171 of 395 survived", font=f_s, fill=SKY)
    draw_boat(draw, 916, 700, 76, SKY)


def draw_galaxy(draw, cx, cy, r):
    import math, random
    rng = random.Random(7)
    for i in range(260):
        t = rng.random()
        ang = t * 4.2 + rng.uniform(-0.25, 0.25)
        rad = 4 + t * r
        for sgn in (0, math.pi):
            px = cx + rad * math.cos(ang + sgn) * 1.25
            py = cy + rad * math.sin(ang + sgn) * 0.55
            px += rng.uniform(-3, 3)
            py += rng.uniform(-2, 2)
            b = int(120 + 135 * (1 - t))
            draw.point((px, py), fill=(b, b - 10, 255))
    draw.ellipse([cx - 7, cy - 4, cx + 7, cy + 4], fill=(255, 240, 200))


def draw_gaia(draw):
    panel(draw, [16, 770, 336, 946])
    tag(draw, 32, 782, "SPACE · ESA", VIOLET)
    f_h = font(F_SERIF_BLACK, 23)
    draw.text((32, 810), "2.8 billion stars, mapped", font=f_h, fill=INK)
    f_b = font(F_REG, 15)
    lines = wrap(draw, "Gaia's Data Release 4 charts nearly 2 billion stars in 3D — "
                       "1.5 trillion observations, 23 dormant black holes.", f_b, 272)
    body_lines(draw, 32, 842, lines, f_b, MUTED, 20)
    f_s = font(F_BLACK, 19)
    draw.text((32, 912), "1.5 TRILLION", font=f_s, fill=VIOLET)
    draw.text((32, 933), "observations released", font=font(F_REG, 13), fill=MUTED)
    draw_galaxy(draw, 272, 920, 30)


def draw_dome(draw, x, y, w, h, color):
    cx = x + w // 2
    draw.pieslice([x + 5, y, x + w - 5, y + h * 1.05], 180, 360, fill=color)
    draw.rectangle([cx - 2, y - 7, cx + 2, y + 3], fill=color)
    draw.ellipse([cx - 4, y - 12, cx + 4, y - 4], fill=color)
    base = y + int(h * 0.52)
    for i in range(6):
        bx = x + 7 + i * (w - 14) // 6
        draw.rectangle([bx, base, bx + 6, y + h - 5], fill=(226, 214, 184))
    draw.rectangle([x, y + h - 5, x + w, y + h], fill=color)


def draw_india(draw):
    panel(draw, [352, 770, 672, 946])
    tag(draw, 368, 782, "INDIA · PARLIAMENT", GREEN)
    f_h = font(F_SERIF_BLACK, 23)
    draw.text((368, 810), "Reserved seats for women", font=f_h, fill=INK)
    f_b = font(F_REG, 15)
    lines = wrap(draw, "The Lok Sabha passed the Women's Reservation Bill by a "
                       "two-thirds majority; parliament grows 50%.", f_b, 272)
    body_lines(draw, 368, 842, lines, f_b, MUTED, 20)
    f_s = font(F_BLACK, 19)
    draw.text((368, 916), "33%", font=f_s, fill=GREEN)
    draw.text((368 + text_w(draw, "33%", f_s) + 10, 919), "of seats reserved",
              font=font(F_REG, 14), fill=MUTED)
    draw_dome(draw, 592, 894, 68, 50, GREEN)


def draw_washington(draw):
    panel(draw, [688, 770, 1008, 946])
    tag(draw, 704, 782, "WASHINGTON", ROSE)
    f_h = font(F_SERIF_BLACK, 23)
    draw.text((704, 810), "Washington moves", font=f_h, fill=INK)
    f_b = font(F_REG, 14)
    items = [
        "Senate unanimously passes Epstein-files bill",
        "Trump urges $1.5T defence budget",
        "Pentagon: China tested a space weapon",
        "US military aid to Syria authorised",
    ]
    y = 846
    for it in items:
        draw.ellipse([704, y + 5, 711, y + 12], fill=ROSE)
        lines = wrap(draw, it, f_b, 264)
        y = body_lines(draw, 720, y, lines, f_b, MUTED, 18) + 3


def draw_strip(draw):
    panel(draw, [16, 954, 1008, 990], fill=(24, 34, 56))
    f = font(F_SEMI, 15)
    s = ("Yen ¥160/$ weakest since July · BTC below $60,000 · AUS beat ENG by 33 runs, "
         "Marsh 105 · Chess: Sindarov 4.5-2.5 Gukesh")
    draw.text(((W - text_w(draw, s, f)) / 2, 964), s, font=f, fill=INK)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_hero(d)
    draw_buffett(d)
    draw_kyiv(d)
    draw_nvidia(d)
    draw_oil(d)
    draw_boat_panel(d)
    draw_gaia(d)
    draw_india(d)
    draw_washington(d)
    draw_strip(d)
    f = font(F_REG, 12)
    s = "Sources: Reuters · AP · AFP · ESA · IOM · Berkshire Hathaway · KCNA/Xinhua — compiled Dec 3, 2026"
    d.text(((W - text_w(d, s, f)) / 2, 1002), s, font=f, fill=FAINT)
    img.save("entry.png", format="PNG", optimize=False)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
