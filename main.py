#!/usr/bin/env python3
"""THE DREAM LAUNDRY, No. 24 - a shopfront drawn by program.

The building is a front-loading washing machine: bad dreams go in the
big round drum, come out washed, and hang on the line to dry. Drawn
with Pillow at 2x and downscaled to the 600x800 portrait the brief
asks for. If Pillow is unavailable where this runs, the bundled
entry.png (the same picture) is copied out instead.
"""
import math
import os
import random
import shutil
import sys

W, H, S = 600, 800, 2  # final size, supersample factor

# palette
INK = (26, 24, 54)
SKY_TOP = (24, 22, 68)
SKY_BOT = (38, 92, 120)
CREAM = (252, 243, 222)
MINT = (168, 230, 207)
TEAL = (23, 140, 140)
CORAL = (255, 107, 107)
CORAL_D = (214, 72, 82)
GOLD = (255, 201, 71)
LILAC = (178, 160, 240)
PINK = (255, 183, 213)
WHITE = (255, 255, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw(path):
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (W * S, H * S), SKY_TOP)
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(24)

    def X(v):
        return v * S

    def box(x0, y0, x1, y1):
        return [X(x0), X(y0), X(x1), X(y1)]

    def font(size, bold=True):
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
        for base in ("/usr/share/fonts/truetype/dejavu/", ""):
            try:
                return ImageFont.truetype(base + name, int(size * S))
            except OSError:
                continue
        return ImageFont.load_default()

    def text(cx, cy, s, size, fill, bold=True, spacing=0):
        f = font(size, bold)
        if spacing:
            widths = [d.textlength(ch, font=f) for ch in s]
            total = sum(widths) + spacing * S * (len(s) - 1)
            x = X(cx) - total / 2
            for ch, w in zip(s, widths):
                d.text((x, X(cy)), ch, font=f, fill=fill, anchor="lm")
                x += w + spacing * S
        else:
            d.text((X(cx), X(cy)), s, font=f, fill=fill, anchor="mm")

    def star(cx, cy, r, fill):
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((X(cx + rad * math.cos(ang)), X(cy + rad * math.sin(ang))))
        d.polygon(pts, fill=fill)

    def crescent(cx, cy, r, fill, cut):
        d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=fill)
        d.ellipse(box(cx - r * 0.25, cy - r * 1.05, cx + r * 1.35, cy + r * 0.75), fill=cut)

    # ---- sky -------------------------------------------------------
    for y in range(H):
        d.line([(0, X(y)), (X(W), X(y))], fill=lerp(SKY_TOP, SKY_BOT, y / H), width=S)
    for _ in range(90):
        sx, sy = rng.uniform(8, W - 8), rng.uniform(8, 430)
        r = rng.uniform(0.8, 2.2)
        d.ellipse(box(sx - r, sy - r, sx + r, sy + r), fill=(255, 255, 240, rng.randint(90, 230)))
    for _ in range(14):
        star(rng.uniform(20, W - 20), rng.uniform(20, 380), rng.uniform(4, 8), (255, 230, 160, 200))
    crescent(538, 46, 25, GOLD, lerp(SKY_TOP, SKY_BOT, 46 / H))
    star(496, 30, 8, GOLD)

    # ---- pavement --------------------------------------------------
    d.rectangle(box(0, 688, W, H), fill=(52, 54, 96))
    d.rectangle(box(0, 688, W, 700), fill=(86, 90, 140))
    for x in range(0, W + 1, 75):
        d.line([(X(x), X(700)), (X(x - 26), X(H))], fill=(40, 42, 78), width=3 * S)
    d.line([(0, X(742)), (X(W), X(742))], fill=(40, 42, 78), width=3 * S)
    d.ellipse(box(70, 682, 530, 716), fill=(20, 20, 48, 120))  # building shadow

    # ---- the washing-machine building ------------------------------
    bx0, by0, bx1, by1 = 92, 196, 508, 692
    # body
    d.rounded_rectangle(box(bx0, by0, bx1, by1), radius=X(46), fill=CREAM, outline=INK, width=5 * S)
    d.rounded_rectangle(box(bx0, by0, bx1, by0 + 128), radius=X(46), fill=MINT)
    d.rectangle(box(bx0, by0 + 82, bx1, by0 + 128), fill=MINT)
    d.line([(X(bx0), X(by0 + 128)), (X(bx1), X(by0 + 128))], fill=INK, width=5 * S)
    # side shading + feet
    d.rounded_rectangle(box(bx1 - 34, by0 + 140, bx1 - 8, by1 - 26), radius=X(12), fill=(238, 222, 192))
    for fx in (bx0 + 34, bx1 - 58):
        d.rounded_rectangle(box(fx, by1 - 6, fx + 26, by1 + 14), radius=X(6), fill=INK)

    # control panel: dial, buttons, display
    d.ellipse(box(126, 224, 196, 294), fill=WHITE, outline=INK, width=5 * S)
    d.ellipse(box(148, 246, 174, 272), fill=CORAL, outline=INK, width=4 * S)
    for i in range(12):
        a = i * math.pi / 6
        d.line([(X(161 + 27 * math.cos(a)), X(259 + 27 * math.sin(a))),
                (X(161 + 33 * math.cos(a)), X(259 + 33 * math.sin(a)))], fill=INK, width=3 * S)
    d.line([(X(161), X(259)), (X(161 + 24 * math.cos(-0.9)), X(259 + 24 * math.sin(-0.9)))],
           fill=INK, width=5 * S)
    for i, col in enumerate((CORAL, GOLD, TEAL, LILAC)):
        cx = 232 + i * 40
        d.ellipse(box(cx - 13, 246, cx + 13, 272), fill=col, outline=INK, width=4 * S)
    d.rounded_rectangle(box(396, 232, 482, 286), radius=X(12), fill=INK)
    text(439, 259, "Zzz", 30, MINT)

    # ---- the drum window: a galaxy of dreams being washed ----------
    dcx, dcy, dr = 252, 478, 128
    d.ellipse(box(dcx - dr - 16, dcy - dr - 16, dcx + dr + 16, dcy + dr + 16),
              fill=CORAL, outline=INK, width=5 * S)
    d.ellipse(box(dcx - dr, dcy - dr, dcx + dr, dcy + dr), fill=(30, 28, 84), outline=INK, width=5 * S)
    # swirl of dream-water
    for i in range(46):
        t = i / 46
        ang = t * math.pi * 5.2 + 0.6
        rad = 8 + t * (dr - 26)
        px, py = dcx + rad * math.cos(ang), dcy + rad * math.sin(ang) * 0.96
        r = 3 + 9 * t
        col = lerp((80, 200, 255), (255, 140, 200), t)
        d.ellipse(box(px - r, py - r, px + r, py + r), fill=col + (205,))
    for _ in range(34):
        a, rad = rng.uniform(0, 6.28), rng.uniform(14, dr - 18)
        sx, sy = dcx + rad * math.cos(a), dcy + rad * math.sin(a)
        r = rng.uniform(1.2, 3.2)
        d.ellipse(box(sx - r, sy - r, sx + r, sy + r), fill=(255, 255, 245, 235))
    crescent(dcx - 6, dcy - 8, 44, GOLD, (30, 28, 84))
    # sleeping face on the moon
    d.arc(box(dcx - 38, dcy - 22, dcx - 14, dcy + 2), 15, 165, fill=INK, width=4 * S)
    d.arc(box(dcx - 30, dcy + 8, dcx - 8, dcy + 26), 15, 165, fill=INK, width=4 * S)
    d.ellipse(box(dcx - 44, dcy + 2, dcx - 28, dcy + 14), fill=(255, 150, 150, 200))
    star(dcx + 62, dcy - 66, 13, GOLD)
    star(dcx + 84, dcy + 30, 10, PINK)
    star(dcx - 88, dcy + 58, 11, MINT)
    # soap foam along the top of the drum
    for fx, fr in ((-86, 17), (-52, 22), (-14, 18), (24, 23), (60, 17), (90, 13)):
        fy = dcy - dr + 26 + abs(fx) * 0.22
        d.ellipse(box(dcx + fx - fr, fy - fr, dcx + fx + fr, fy + fr),
                  fill=(240, 250, 255, 235), outline=(190, 225, 255, 255), width=2 * S)
    # glass shine
    d.arc(box(dcx - dr + 14, dcy - dr + 14, dcx + dr - 14, dcy + dr - 14),
          120, 215, fill=(255, 255, 255, 170), width=10 * S)
    # drum handle
    d.rounded_rectangle(box(dcx + dr - 6, dcy - 34, dcx + dr + 22, dcy + 34),
                        radius=X(12), fill=GOLD, outline=INK, width=4 * S)

    # ---- door with the number --------------------------------------
    dx0, dy0, dx1, dy1 = 404, 392, 492, 692
    d.rounded_rectangle(box(dx0 - 8, dy0 - 8, dx1 + 8, dy1), radius=X(40), fill=CORAL_D)
    d.rounded_rectangle(box(dx0, dy0, dx1, dy1), radius=X(36), fill=TEAL, outline=INK, width=5 * S)
    d.rectangle(box(dx0, dy1 - 60, dx1, dy1), fill=TEAL)
    # round door window with a washed dream inside
    d.ellipse(box(422, 420, 474, 472), fill=(190, 240, 255), outline=INK, width=4 * S)
    star(448, 446, 15, GOLD)
    d.arc(box(424, 422, 472, 470), 120, 210, fill=(255, 255, 255, 190), width=5 * S)
    # number plaque
    d.rounded_rectangle(box(410, 492, 486, 548), radius=X(14), fill=CREAM, outline=INK, width=4 * S)
    text(448, 520, "No. 24", 20, INK)
    text(448, 578, "OPEN", 18, CREAM, spacing=3)
    text(448, 604, "ALL NIGHT", 12, MINT, spacing=1)
    d.ellipse(box(414, 626, 434, 646), fill=GOLD, outline=INK, width=4 * S)  # knob

    # detergent drawer + price tag under the drum
    d.rounded_rectangle(box(126, 626, 378, 668), radius=X(12), fill=WHITE, outline=INK, width=4 * S)
    text(222, 647, "BAD DREAMS WASHED", 15, INK)
    for i in range(3):
        cx = 330 + i * 17
        d.ellipse(box(cx - 7, 640, cx + 7, 654), fill=GOLD, outline=INK, width=3 * S)

    # ---- sign --------------------------------------------------------
    d.rounded_rectangle(box(58, 104, 542, 200), radius=X(30), fill=INK, outline=GOLD, width=5 * S)
    text(300, 142, "THE DREAM LAUNDRY", 35, CREAM, spacing=1)
    text(300, 178, "WE WASH BAD DREAMS WHILE YOU SLEEP", 15, MINT, spacing=2)
    # sign posts into the roof
    for px in (150, 438):
        d.rectangle(box(px, 190, px + 12, 214), fill=INK)

    # ---- laundry line: washed dreams drying -------------------------
    d.line([(X(36), X(38)), (X(300), X(56)), (X(470), X(34))], fill=(255, 255, 255, 200), width=3 * S)
    # pillowcase
    d.polygon([(X(84), X(42)), (X(142), X(48)), (X(139), X(96)), (X(88), X(92))],
              fill=PINK, outline=INK)
    star(113, 69, 11, WHITE)
    # sheet with a moon
    d.polygon([(X(182), X(52)), (X(252), X(56)), (X(249), X(102)), (X(186), X(99))],
              fill=WHITE, outline=INK)
    crescent(217, 78, 15, GOLD, WHITE)
    # little sock of a dream
    d.polygon([(X(300), X(55)), (X(326), X(53)), (X(324), X(82)), (X(346), X(92)),
               (X(341), X(107)), (X(302), X(97))], fill=MINT, outline=INK)
    for px, py in ((84, 42), (142, 48), (182, 52), (252, 56), (300, 55), (326, 53)):
        d.rectangle(box(px - 3, py - 10, px + 3, py + 4), fill=GOLD, outline=INK)

    # ---- bubbles drifting up -----------------------------------------
    for bx, by, br in ((70, 560, 16), (52, 500, 11), (84, 448, 8), (536, 520, 14),
                       (552, 452, 9), (528, 392, 7), (120, 330, 9), (492, 318, 8)):
        d.ellipse(box(bx - br, by - br, bx + br, by + br),
                  fill=(190, 235, 255, 70), outline=(255, 255, 255, 220), width=3 * S)
        d.arc(box(bx - br + 3, by - br + 3, bx + br - 3, by + br - 3),
              110, 200, fill=(255, 255, 255, 230), width=3 * S)

    # ---- planters + step ----------------------------------------------
    for px in (104, 516):
        d.polygon([(X(px), X(692)), (X(px + 44), X(692)), (X(px + 38), X(724)), (X(px + 6), X(724))],
                  fill=CORAL, outline=INK)
        for a in (-0.9, -0.45, 0, 0.45, 0.9):
            ex, ey = px + 22 + 26 * math.sin(a), 692 - 30 * math.cos(a)
            d.line([(X(px + 22), X(694)), (X(ex), X(ey))], fill=(46, 160, 113), width=5 * S)
            d.ellipse(box(ex - 8, ey - 8, ex + 8, ey + 8), fill=(72, 199, 142), outline=INK)
    d.rounded_rectangle(box(396, 692, 500, 708), radius=X(6), fill=(86, 90, 140), outline=INK, width=3 * S)

    img = img.resize((W, H), Image.LANCZOS)
    img.save(path, "PNG", optimize=True)
    return path


def main():
    out = "/output/entry.png" if os.path.isdir("/output") else "entry.png"
    try:
        draw(out)
    except ImportError:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"), out)
    print("wrote", out)


if __name__ == "__main__":
    sys.exit(main())
