#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

All stories were checked against public news sources (Reuters, BBC,
AP, AFP) and happened or were first reported on 3 December 2026.
The script draws everything with Pillow primitives; no photos,
no copied artwork, no network.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 244, 236)
INK = (20, 20, 24)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
GOLD = (212, 160, 23)
GREY = (90, 90, 96)
CARD = (255, 255, 255)
RULE = (200, 196, 188)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def tag(draw, x, y, label, color):
    f = font(SANS_B, 17)
    w = int(draw.textlength(label, font=f)) + 18
    draw.rounded_rectangle([x, y, x + w, y + 26], radius=4, fill=color)
    draw.text((x + 9, y + 4), label, font=f, fill=(255, 255, 255))
    return w


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 120], fill=NAVY)
    d.rectangle([0, 120, W, 126], fill=RED)
    title_f = font(SERIF_B, 58)
    d.text((24, 12), "THE WORLD TODAY", font=title_f, fill=(255, 255, 255))
    date_f = font(SANS_B, 30)
    d.text((24, 78), "THURSDAY  3  DECEMBER  2026", font=date_f, fill=GOLD)
    sub_f = font(SANS, 20)
    right = "One day's world news, in one page"
    rw = d.textlength(right, font=sub_f)
    d.text((W - 24 - rw, 84), right, font=sub_f, fill=(200, 205, 220))

    # ---- Lead story: Ukraine ----
    lx, ly, lw = 24, 140, 976
    d.rectangle([lx, ly, lx + lw, ly + 200], fill=CARD, outline=RULE, width=2)
    d.rectangle([lx, ly, lx + 10, ly + 200], fill=RED)
    tag(d, lx + 28, ly + 14, "UKRAINE  •  LEAD", RED)
    y = draw_text_block(
        d, lx + 28, ly + 46,
        "Russian strikes kill at least 25 across Ukraine",
        font(SANS_B, 40), INK, lw - 56, 46)
    draw_text_block(
        d, lx + 28, y + 4,
        "Missiles hit a bus station in Kharkiv and damaged Germany's embassy "
        "in Kyiv, officials say, as NATO foreign ministers meet in Brussels.",
        font(SANS, 21), (50, 50, 56), lw - 56, 27)

    # ---- Story cards: 2 columns x 3 rows ----
    stories = [
        ("ASIA", (150, 90, 20),
         "Kim meets Xi in Beijing on first state visit",
         "North Korea's leader pledges closer ties with China after talks "
         "in Beijing."),
        ("NATO", (20, 90, 140),
         "Rubio warns war could spread into NATO states",
         "The US secretary of state warns the war risks spilling over as "
         "allies meet."),
        ("WEST BANK", (120, 60, 140),
         "Israel demolishes six settler outposts",
         "Troops act after arson attacks on churches drew condemnation, in "
         "a rare crackdown."),
        ("GAZA", (20, 120, 120),
         "Heavy rain floods tents of displaced Gazans",
         "Storms swamp makeshift shelters, deepening hardship for families "
         "already displaced."),
        ("SYRIA", (140, 90, 30),
         "Trump clears Syria for US military aid",
         "Washington authorises military help for Damascus, a further step "
         "to normalise ties."),
        ("UK – EU", (30, 100, 160),
         "UK and EU agree food and youth mobility deal",
         "The pact covers food exports, youth mobility and carbon emissions; "
         "fees talks go on."),
    ]
    gx, gy = 24, 352
    cw, chh, gap = 476, 190, 24
    for i, (label, color, head, body) in enumerate(stories):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (chh + 12)
        d.rectangle([cx, cy, cx + cw, cy + chh], fill=CARD, outline=RULE, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 6], fill=color)
        tag(d, cx + 18, cy + 18, label, color)
        y = draw_text_block(d, cx + 18, cy + 52, head,
                            font(SANS_B, 27), INK, cw - 36, 31)
        draw_text_block(d, cx + 18, y + 4, body,
                        font(SANS, 20), (60, 60, 66), cw - 36, 24)

    # ---- Footer ----
    fy = 956
    d.line([24, fy, W - 24, fy], fill=RULE, width=2)
    foot_f = font(SANS, 18)
    d.text((24, fy + 12),
           "Sources: Reuters, BBC, AP, AFP  •  All stories reported on 3 December 2026",
           font=foot_f, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
