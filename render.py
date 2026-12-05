#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page and save it as entry.png.

Stdlib + Pillow. No network. Deterministic: same input always produces the
same PNG bytes (fixed fonts, fixed layout, no timestamps, no randomness).
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 242, 231)
INK = (26, 32, 54)
NAVY = (24, 38, 74)
RED = (178, 34, 34)
GOLD = (184, 134, 11)
TEAL = (14, 110, 110)
WHITE = (255, 255, 255)
GREY = (90, 92, 102)
RULE = (26, 32, 54)

TILE_COLORS = [
    (233, 214, 196),
    (205, 226, 222),
    (226, 214, 232),
    (221, 231, 205),
    (246, 226, 190),
    (214, 226, 240),
    (240, 214, 214),
    (220, 230, 222),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrapped(draw, text, fnt, max_width):
    """Greedy word wrap returning a list of lines that fit max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, y, text, fnt, fill, width=WIDTH):
    draw.text((width / 2, y), text, font=fnt, fill=fill, anchor="ma")


def draw_tile(draw, box, color, tag, headline, detail):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=color, outline=RULE, width=1)
    pad = 12
    tx = x0 + pad
    ty = y0 + pad
    tag_font = font(SANS_BOLD, 15)
    head_font = font(SERIF, 21)
    body_font = font(SANS, 15)
    draw.text((tx, ty), tag, font=tag_font, fill=RED)
    ty += 24
    for line in wrapped(draw, headline, head_font, x1 - x0 - 2 * pad):
        draw.text((tx, ty), line, font=head_font, fill=INK)
        ty += 25
    ty += 4
    for line in wrapped(draw, detail, body_font, x1 - x0 - 2 * pad):
        draw.text((tx, ty), line, font=body_font, fill=GREY)
        ty += 19


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)

    # Outer double border.
    draw.rectangle([14, 14, WIDTH - 15, HEIGHT - 15], outline=RULE, width=3)
    draw.rectangle([22, 22, WIDTH - 23, HEIGHT - 23], outline=RULE, width=1)

    # Masthead.
    draw_centered(draw, 34, "THE WORLD TODAY", font(SERIF, 66), NAVY)
    draw_centered(
        draw, 116, "SATURDAY 5 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE",
        font(SANS_BOLD, 19), GOLD,
    )
    draw.line([40, 152, WIDTH - 40, 152], fill=RULE, width=3)
    draw.line([40, 158, WIDTH - 40, 158], fill=RULE, width=1)

    # Lead story panel.
    lead = (40, 176, WIDTH - 40, 418)
    draw.rounded_rectangle(lead, radius=12, fill=NAVY)
    draw.text((64, 196), "LEAD  •  UKRAINE", font=font(SANS_BOLD, 18), fill=(255, 214, 90))
    draw.text((64, 222), "Kyiv strikes kill 25", font=font(SERIF, 56), fill=WHITE)
    draw.text(
        (64, 292),
        "Russian drones hit the German embassy",
        font=font(SERIF_REG, 26), fill=(226, 230, 240),
    )
    draw.text(
        (64, 326),
        "and the National Opera in Kyiv.",
        font=font(SERIF_REG, 26), fill=(226, 230, 240),
    )
    draw.text(
        (64, 372),
        "Berlin summons the envoy and rushes IRIS-T missiles.",
        font=font(SANS, 18), fill=(178, 196, 224),
    )

    # Eight story tiles: 4 columns x 2 rows.
    tiles = [
        ("RUSSIA", "Sarov fire kills 5",
         "Blaze at the nuclear centre in Sarov leaves five dead."),
        ("GAZA", "Gaza floods",
         "Winter rains swamp camps; families wade through water."),
        ("INDIA", "RBI hikes rate to 6%",
         "Reserve Bank lifts the repo rate as inflation bites."),
        ("AFRICA", "UN seeks $2.8bn",
         "Appeal to fight famine across the Horn of Africa."),
        ("CHINA", "Kim ends China visit",
         "North Korea's leader wraps up his trip to Beijing."),
        ("EUROPE", "Germany locks in EU aid",
         "Berlin pushes a long-term Ukraine aid deal in the EU."),
        ("CHESS", "Gukesh draws Game 7",
         "World champion holds the line in the title match."),
        ("BRITAIN", "AI titans at the Palace",
         "Tech chiefs meet King Charles at Buckingham Palace."),
    ]
    margin = 40
    gap = 12
    tile_w = (WIDTH - 2 * margin - 3 * gap) // 4
    tile_h = 176
    top = 436
    for i, (tag, head, detail) in enumerate(tiles):
        col = i % 4
        row = i // 4
        x0 = margin + col * (tile_w + gap)
        y0 = top + row * (tile_h + gap)
        draw_tile(draw, (x0, y0, x0 + tile_w, y0 + tile_h),
                  TILE_COLORS[i], tag, head, detail)

    # Also-today strip.
    strip_y = 436 + 2 * tile_h + gap + 16
    draw.rounded_rectangle(
        [40, strip_y, WIDTH - 40, strip_y + 92], radius=10,
        fill=(232, 228, 214), outline=RULE, width=1,
    )
    draw.text((64, strip_y + 12), "ALSO TODAY", font=font(SANS_BOLD, 17), fill=RED)
    draw.text(
        (64, strip_y + 38),
        "Markets steady after the rate call  •  Storms lash the Med  •  ",
        font=font(SANS, 17), fill=INK,
    )
    draw.text(
        (64, strip_y + 62),
        "Space launch scrubbed by high winds  •  Museums open late",
        font=font(SANS, 17), fill=INK,
    )

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {WIDTH}x{HEIGHT}")


if __name__ == "__main__":
    main()
