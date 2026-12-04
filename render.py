#!/usr/bin/env python3
"""Render the front page for 4 December 2026 as a 1024x1024 PNG.

Draws a newspaper front page, "THE WORLD IN ONE DAY", with one lead
story (record El Nino) and five more real stories reported on 4 Dec 2026.
Everything is drawn with Pillow primitives; no external images.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
INK = (26, 26, 26)
PAPER = (251, 243, 220)
RED = (178, 34, 34)
BLUE = (29, 111, 168)
SKY = (191, 227, 240)
OCEAN = (29, 111, 168)
SUN = (232, 126, 32)
CREAM = (255, 248, 231)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, lines, fnt, fill, spacing=4):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def lead_art(draw, x0, y0, x1, y1):
    """Sun over a hot Pacific, with a thermometer reading +3.6 C."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=3)
    # ocean
    draw.rectangle([x0, y0 + 190, x1, y1], fill=OCEAN)
    # sun with rays
    cx, cy, r = x0 + 110, y0 + 78, 58
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        x2 = cx + int(math.cos(a) * (r + 26))
        y2 = cy + int(math.sin(a) * (r + 26))
        x3 = cx + int(math.cos(a) * (r + 8))
        y3 = cy + int(math.sin(a) * (r + 8))
        draw.line([x3, y3, x2, y2], fill=SUN, width=7)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN, outline=(178, 90, 10), width=3)
    # waves
    for wy, ww in [(y0 + 215, 90), (y0 + 250, 120), (y0 + 282, 80)]:
        for k in range(4):
            wx = x0 + 20 + k * 118
            draw.arc([wx, wy, wx + ww, wy + 34], 180, 360, fill=(255, 255, 255), width=6)
    # thermometer
    tx = x1 - 78
    draw.rounded_rectangle([tx, y0 + 30, tx + 34, y1 - 46], radius=17, fill=(255, 255, 255), outline=INK, width=3)
    draw.rounded_rectangle([tx + 6, y0 + 42, tx + 28, y1 - 58], radius=11, fill=(230, 230, 230))
    draw.rounded_rectangle([tx + 6, y0 + 42, tx + 28, y0 + 118], radius=11, fill=(214, 48, 49))
    draw.ellipse([tx - 8, y1 - 72, tx + 42, y1 - 22], fill=(214, 48, 49), outline=INK, width=3)
    draw.text((tx - 108, y0 + 150), "+3.6°C", font=font(SANS_B, 22), fill=INK)
    # caption strip
    draw.rectangle([x0, y1 - 30, x1, y1], fill=INK)
    draw.text((x0 + 12, y1 - 25), "PACIFIC SEAS RUN 3.6 C ABOVE NORMAL", font=font(SANS_B, 15), fill=(255, 255, 255))


def icon_chip(draw, x0, y0, s):
    draw.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=14, fill=(24, 38, 64))
    for i in range(4):
        px = x0 + 22 + i * 24
        draw.line([px, y0 + 6, px, y0 + 20], fill=(120, 200, 120), width=4)
        draw.line([px, y0 + s - 20, px, y0 + s - 6], fill=(120, 200, 120), width=4)
        py = y0 + 22 + i * 24
        draw.line([x0 + 6, py, x0 + 20, py], fill=(120, 200, 120), width=4)
        draw.line([x0 + s - 20, py, x0 + s - 6, py], fill=(120, 200, 120), width=4)
    draw.rounded_rectangle([x0 + 28, y0 + 28, x0 + s - 28, y0 + s - 28], radius=8, fill=(34, 160, 90), outline=(255, 255, 255), width=3)
    draw.text((x0 + 42, y0 + 44), "AI", font=font(SANS_B, 26), fill=(255, 255, 255))


def icon_parliament(draw, x0, y0, s):
    draw.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=14, fill=(255, 236, 200))
    # tricolour stripe
    draw.rectangle([x0 + 14, y0 + 12, x0 + s - 14, y0 + 20], fill=(255, 153, 51))
    draw.rectangle([x0 + 14, y0 + 20, x0 + s - 14, y0 + 28], fill=(255, 255, 255))
    draw.rectangle([x0 + 14, y0 + 28, x0 + s - 14, y0 + 36], fill=(19, 136, 8))
    # dome
    cx = x0 + s // 2
    draw.pieslice([cx - 26, y0 + 34, cx + 26, y0 + 86], 180, 360, fill=(178, 34, 34))
    draw.rectangle([cx - 30, y0 + 58, cx + 30, y0 + 66], fill=(178, 34, 34))
    # columns
    for i in range(4):
        px = x0 + 22 + i * 24
        draw.rectangle([px, y0 + 66, px + 10, y0 + 96], fill=(120, 90, 60))
    draw.rectangle([x0 + 14, y0 + 96, x0 + s - 14, y0 + 104], fill=(120, 90, 60))


def icon_globe(draw, x0, y0, s):
    draw.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=14, fill=(224, 238, 244))
    cx, cy, r = x0 + s // 2, y0 + s // 2 + 4, 38
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 160, 200), outline=INK, width=3)
    draw.arc([cx - r, cy - 16, cx + r, cy + 16], 0, 360, fill=(255, 255, 255), width=3)
    draw.arc([cx - 16, cy - r, cx + 16, cy + r], 0, 360, fill=(255, 255, 255), width=3)
    # broken chain link: two arcs pulled apart
    draw.arc([x0 + 14, y0 + 12, x0 + 44, y0 + 42], 90, 330, fill=RED, width=6)
    draw.arc([x0 + s - 44, y0 + s - 42, x0 + s - 14, y0 + s - 12], 270, 150, fill=RED, width=6)


def icon_bowl(draw, x0, y0, s):
    draw.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=14, fill=(255, 240, 180))
    # wheat stalks
    for i, wx in enumerate([x0 + 34, x0 + 55, x0 + 76]):
        draw.line([wx, y0 + 62, wx, y0 + 18], fill=(176, 124, 32), width=4)
        for dy in (22, 34, 46):
            draw.ellipse([wx - 8, y0 + dy, wx + 8, y0 + dy + 12], fill=(212, 160, 48))
    # bowl
    draw.pieslice([x0 + 18, y0 + 58, x0 + s - 18, y0 + 108], 0, 180, fill=(178, 34, 34), outline=INK, width=2)
    draw.rectangle([x0 + 14, y0 + 56, x0 + s - 14, y0 + 64], fill=(120, 40, 40))


def icon_quake(draw, x0, y0, s):
    draw.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=14, fill=(214, 226, 232))
    # tilted building
    draw.polygon([(x0 + 24, y0 + 78), (x0 + 34, y0 + 30), (x0 + 62, y0 + 36), (x0 + 54, y0 + 78)], fill=(90, 110, 130), outline=INK)
    draw.polygon([(x0 + 66, y0 + 78), (x0 + 72, y0 + 48), (x0 + 92, y0 + 52), (x0 + 88, y0 + 78)], fill=(120, 140, 160), outline=INK)
    # crack in the ground
    pts = [(x0 + 8, y0 + 82), (x0 + 30, y0 + 92), (x0 + 48, y0 + 82), (x0 + 70, y0 + 94), (x0 + 92, y0 + 84), (x0 + s - 8, y0 + 92)]
    draw.line(pts, fill=RED, width=5, joint="curve")
    # seismograph line
    pts2 = [(x0 + 10, y0 + 16), (x0 + 30, y0 + 16), (x0 + 36, y0 + 6), (x0 + 44, y0 + 24), (x0 + 52, y0 + 10), (x0 + 60, y0 + 20), (x0 + 70, y0 + 16), (x0 + s - 10, y0 + 16)]
    draw.line(pts2, fill=INK, width=3, joint="curve")


STORIES = [
    ("TECH", "SENATE GRILLS NVIDIA CHIEF",
     "Jensen Huang faces three hours of bipartisan fire over chips reaching China and his affair with an alleged spy.",
     icon_chip),
    ("INDIA", "INDIA CLEARS WOMEN'S QUOTA",
     "Parliament passes bills for a 33% women's quota and a bigger Lok Sabha of 850 seats from 2029.",
     icon_parliament),
    ("SUDAN", "UAE QUITS SUDAN PEACE GROUP",
     "The Emirates walk out of the Quad on Sudan, citing splits over how to end the war.",
     icon_globe),
    ("AID", "UN SEEKS $2.8BN TO FIGHT HUNGER",
     "The UN appeals for billions as famine threatens the Horn of Africa.",
     icon_bowl),
    ("QUAKE", "5.5 QUAKE SHAKES TURKEY",
     "A magnitude 5.5 tremor hits Corum province, felt in Ankara; homes damaged, no deaths reported.",
     icon_quake),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # border
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)

    # masthead
    title = font(SERIF_B, 56)
    d.text((W // 2, 26), "THE WORLD IN ONE DAY", font=title, fill=INK, anchor="ma")
    date_f = font(SANS_B, 22)
    d.text((W // 2, 100), "F R I D A Y  •  4  D E C E M B E R  2 0 2 6", font=date_f, fill=RED, anchor="ma")
    d.line([28, 140, W - 28, 140], fill=INK, width=3)
    d.line([28, 146, W - 28, 146], fill=INK, width=1)

    # lead story
    lead_art(d, 28, 160, 500, 470)
    tx = 522
    d.text((tx, 168), "CLIMATE  •  LEAD STORY", font=font(SANS_B, 18), fill=RED)
    head = font(SANS_B, 38)
    lines = wrap(d, "STRONGEST EL NIÑO ON RECORD", head, 996 - tx)
    draw_text_block(d, tx, 198, lines, head, INK, spacing=2)
    body = font(SANS, 19)
    blurb = ("The UN weather agency says the 2026–27 El Niño is the strongest "
             "since modern records began in 1950. Pacific seas are running 3.6°C "
             "above normal, November was the first month ever more than 2°C above "
             "pre-industrial levels, and the heat is set to last into 2027.")
    blines = wrap(d, blurb, body, 996 - tx)
    draw_text_block(d, tx, 292, blines, body, INK, spacing=5)
    d.text((tx, 440), "— World Meteorological Organization", font=font(SANS_B, 15), fill=(90, 90, 90))

    # divider
    d.line([28, 486, W - 28, 486], fill=INK, width=2)

    # grid of five stories + sources box
    cw, ch, gap = 476, 150, 12
    gx, gy = 28, 498
    cells = []
    for i in range(6):
        row, col = divmod(i, 2)
        cells.append((gx + col * (cw + gap), gy + row * (ch + gap)))
    for (kicker, headline, summary, icon), (cx0, cy0) in zip(STORIES, cells[:5]):
        d.rectangle([cx0, cy0, cx0 + cw, cy0 + ch], outline=(150, 130, 100), width=1)
        icon(d, cx0 + 12, cy0 + 12, 126)
        tx2 = cx0 + 150
        d.text((tx2, cy0 + 12), kicker, font=font(SANS_B, 15), fill=RED)
        hf = font(SANS_B, 20)
        hlines = wrap(d, headline, hf, cw - 162)[:2]
        draw_text_block(d, tx2, cy0 + 34, hlines, hf, INK, spacing=1)
        bf = font(SANS, 14)
        blines = wrap(d, summary, bf, cw - 162)[:4]
        draw_text_block(d, tx2, cy0 + 34 + len(hlines) * 21 + 6, blines, bf, (60, 60, 60), spacing=2)
    # sources box
    sx0, sy0 = cells[5]
    d.rectangle([sx0, sy0, sx0 + cw, sy0 + ch], fill=(232, 220, 190), outline=INK, width=2)
    d.text((sx0 + 16, sy0 + 14), "READ ON", font=font(SANS_B, 15), fill=RED)
    sf = font(SANS, 15)
    slines = wrap(d, "Sources: WMO, USA Today, The Hindu BusinessLine, Reuters, Jagran Josh. All stories reported on 4 December 2026.", sf, cw - 32)
    draw_text_block(d, sx0 + 16, sy0 + 38, slines, sf, INK, spacing=4)

    # footer
    d.text((W // 2, 980), "One day. One page. The whole world.", font=font(SANS_B, 14), fill=(90, 90, 90), anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
