#!/usr/bin/env python3
"""Draw the Melody in Frame remake entry image: entry.png, 1024x1024.

Remake presentation (different from the first entry): a full-bleed ivory
concert poster instead of a dark gallery wall. A navy header band carries
"Your Melody", an oversized treble staff fills the middle of the page with
large note heads, every note name sits in a navy pill directly under its
note so the tune reads at a glance, and the Melody No (Prelude Pass number)
is printed huge on a gold ticket stub at the foot. Drawn with PIL only --
no randomness, no network, same bytes on every run.

Change MELODY / MELODY_NO to the notes and number on your own Your Melody
section, then re-run:  python3 render.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# The eight notes of the prelude, as (label, staff step, sharp flag).
# Treble staff: step 0 is the bottom line (E4); each step is a half-space,
# so step 8 is the top line (F5) and step 10 sits on a ledger line above.
MELODY = [
    ("D5", 6, False),
    ("F#5", 8, True),
    ("A5", 10, False),
    ("B5", 11, False),
    ("A5", 10, False),
    ("F#5", 8, True),
    ("E5", 7, False),
    ("D5", 6, False),
]
MELODY_NO = "77"  # Prelude Pass number

SIZE = 1024
IVORY = (250, 246, 236)
NAVY = (24, 34, 64)
NAVY_DEEP = (16, 24, 48)
INK = (26, 24, 32)
GOLD = (176, 140, 52)
GOLD_LIGHT = (222, 190, 110)
FAINT = (105, 98, 88)
STAFF_GREY = (60, 58, 62)
WHITE = (255, 255, 255)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def text_c(draw, cx, y, s, font, fill, spacing=0):
    """Centred text at (cx, y); spacing adds tracking in pixels."""
    if spacing:
        widths = [draw.textlength(ch, font=font) for ch in s]
        x = cx - (sum(widths) + spacing * (len(s) - 1)) / 2
        for ch, w in zip(s, widths):
            draw.text((x, y), ch, font=font, fill=fill)
            x += w + spacing
    else:
        draw.text((cx - draw.textlength(s, font=font) / 2, y), s, font=font, fill=fill)


def head_sprite():
    """One tilted note head, larger than the first entry's, on a tile."""
    tile = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    d.ellipse([26, 36, 70, 60], fill=INK + (255,))
    return tile.rotate(-16, resample=Image.BICUBIC)


def draw_frame(draw):
    draw.rectangle([24, 24, SIZE - 24, SIZE - 24], outline=NAVY, width=4)
    draw.rectangle([38, 38, SIZE - 38, SIZE - 38], outline=GOLD, width=2)


def draw_header(draw):
    # Navy band across the top, inside the frame.
    draw.rectangle([38, 38, SIZE - 38, 196], fill=NAVY)
    cx = SIZE // 2
    text_c(draw, cx, 58, "SYMPHONY  PRELUDE", fnt(SANS_BOLD, 30), GOLD_LIGHT, spacing=8)
    text_c(draw, cx, 98, "Your Melody", fnt(SERIF_BOLD, 76), WHITE)
    # Thin gold rule under the band.
    draw.line([38, 196, SIZE - 38, 196], fill=GOLD, width=3)


def draw_staff(img, draw):
    left, right = 120, SIZE - 120
    gap = 26                    # distance between staff lines (oversized)
    bottom = 536                # bottom line (E4)
    top = bottom - 4 * gap      # top line (F5)
    half = gap / 2              # one diatonic step

    for i in range(5):
        y = bottom - i * gap
        draw.line([left, y, right, y], fill=STAFF_GREY, width=3)

    count = len(MELODY)
    span = right - left - 140
    xs = [left + 70 + i * span / (count - 1) for i in range(count)]

    # Bar line after the fourth note; final thin-thick bar at the right.
    mid = (xs[3] + xs[4]) / 2
    draw.line([mid, top, mid, bottom], fill=STAFF_GREY, width=3)
    draw.line([right - 16, top, right - 16, bottom], fill=STAFF_GREY, width=3)
    draw.line([right - 5, top, right - 5, bottom], fill=STAFF_GREY, width=8)

    head = head_sprite()
    stem = 92
    sharp_font = fnt(SERIF_BOLD, 46)
    for (label, step, sharp), x in zip(MELODY, xs):
        y = bottom - step * half
        s = 10
        while s <= step:        # ledger lines above the staff
            ly = bottom - s * half
            draw.line([x - 34, ly, x + 34, ly], fill=STAFF_GREY, width=3)
            s += 2
        if sharp:
            draw.text((x - 58, y - 28), "#", font=sharp_font, fill=INK)
        if step > 4:            # stem down on the left for high notes
            draw.line([x - 19, y, x - 19, y + stem], fill=INK, width=4)
        else:                   # stem up on the right for low notes
            draw.line([x + 19, y, x + 19, y - stem], fill=INK, width=4)
        img.paste(head, (int(x - 48), int(y - 48)), head)
        draw = ImageDraw.Draw(img, "RGBA")

    # Note names in navy pills, one under each note head.
    pill_y = bottom + 56
    pill_font = fnt(SANS_BOLD, 30)
    for (label, _, _), x in zip(MELODY, xs):
        w = draw.textlength(label, font=pill_font) + 28
        draw.rounded_rectangle([x - w / 2, pill_y, x + w / 2, pill_y + 46],
                               radius=23, fill=NAVY)
        text_c(draw, x, pill_y + 6, label, pill_font, WHITE)
    text_c(draw, SIZE // 2, pill_y + 66, "eight notes  ·  D major",
           fnt(SERIF, 26), FAINT)
    return draw


def draw_ticket(draw):
    # Gold ticket stub at the foot with the Melody No printed huge.
    y0, y1 = 764, 946
    draw.rectangle([38, y0, SIZE - 38, y1], fill=GOLD_LIGHT)
    draw.rectangle([38, y0, SIZE - 38, y1], outline=GOLD, width=3)
    # Perforation dashes down the left third, like a torn ticket.
    px = 300
    y = y0 + 14
    while y < y1 - 14:
        draw.line([px, y, px, y + 12], fill=NAVY_DEEP, width=3)
        y += 24
    cx_left = (38 + px) // 2
    cx_right = (px + SIZE - 38) // 2
    text_c(draw, cx_left, y0 + 34, "PRELUDE", fnt(SANS_BOLD, 26), NAVY_DEEP, spacing=4)
    text_c(draw, cx_left, y0 + 68, "PASS", fnt(SANS_BOLD, 26), NAVY_DEEP, spacing=4)
    text_c(draw, cx_left, y0 + 106, "Season 1", fnt(SERIF, 24), NAVY_DEEP)
    text_c(draw, cx_right, y0 + 22, "MELODY No", fnt(SANS_BOLD, 30), NAVY_DEEP, spacing=6)
    text_c(draw, cx_right, y0 + 58, MELODY_NO, fnt(SERIF_BOLD, 104), NAVY_DEEP)


def main():
    img = Image.new("RGB", (SIZE, SIZE), IVORY)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_frame(draw)
    draw_header(draw)
    draw = draw_staff(img, draw)
    draw_ticket(draw)
    text_c(draw, SIZE // 2, 958, "Rhapsody No. 1  ·  Prelude",
           fnt(SANS, 20), FAINT, spacing=3)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
