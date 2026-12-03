#!/usr/bin/env python3
"""Draw a 1024x1024 newspaper front page summing up 3 December 2026.

All stories are the verified events of Thursday 3 December 2026 named in
the brief. Output is deterministic: fixed text, fonts and layout, no
clock, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
GREY = (96, 92, 84)
RED = (146, 22, 22)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

MARGIN = 40
CONTENT = W - 2 * MARGIN


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, width, leading, fill=INK):
    for line in wrap(d, text, font, width):
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def hrule(d, x, y, w, weight=2, fill=INK):
    d.rectangle([x, y, x + w, y + weight - 1], fill=fill)


def centred(d, y, text, font, fill=INK):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
    return y


def story(d, x, y, width, kicker, headline, body):
    y = para(d, x, y, kicker, f(SANS_B, 15), width, 20, fill=RED)
    y = para(d, x, y + 2, headline, f(SERIF_B, 23), width, 28)
    y = para(d, x, y + 4, body, f(SANS, 15), width, 19, fill=(52, 50, 46))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=2)

    # Masthead.
    centred(d, 34, "THE WORLD TODAY", f(SERIF_B, 74))
    centred(d, 122, "THURSDAY  ·  3 DECEMBER 2026", f(SANS_B, 20), fill=GREY)
    hrule(d, MARGIN, 156, CONTENT, 3)
    hrule(d, MARGIN, 162, CONTENT, 1)

    # Lead story: Ukraine.
    y = 178
    y = para(d, MARGIN, y, "UKRAINE  —  LEAD STORY", f(SANS_B, 16), CONTENT, 20, fill=RED)
    y = para(d, MARGIN, y + 4, "Russian drone strikes kill at least 24 across Ukraine",
             f(SERIF_B, 52), CONTENT, 58)
    y = para(d, MARGIN, y + 6,
             "German embassy damaged in central Kyiv; six killed at a Kharkiv "
             "bus station. 24 dead, 90 injured.",
             f(SERIF, 21), CONTENT, 27)
    y = para(d, MARGIN, y + 8,
             "The German embassy in central Kyiv was damaged, and six people "
             "were killed at a bus station in Kharkiv. Officials reported 24 "
             "people dead and 90 injured across the country.",
             f(SANS, 16), CONTENT, 21)
    hrule(d, MARGIN, y + 12, CONTENT, 2)

    # Six side stories in two columns.
    col_w = (CONTENT - 40) // 2
    left_x = MARGIN
    right_x = MARGIN + col_w + 40
    top = y + 28

    left = [
        ("CHINA", "Kim heads home after historic China visit",
         "First state visit by a North Korean leader since 1982. "
         "Xi and Kim agree to deepen ties."),
        ("UNITED STATES", "Senate passes Epstein files bill unanimously",
         "The second Epstein Files Transparency Act clears the Senate. "
         "The House passed it 419-4."),
        ("SYRIA", "Trump clears Syria for US military aid",
         "Determination dated 20 November, published in the Federal "
         "Register on Wednesday."),
    ]
    right = [
        ("INDIA", "India votes to expand parliament to 850 seats",
         "The Lok Sabha votes 363-166 to expand parliament from 543 seats "
         "to as many as 850. A third of seats are reserved for women."),
        ("UNITED STATES", "Supreme Court hears AR-15 ban arguments",
         "More than two hours of argument. Justices Barrett and Roberts "
         "look pivotal."),
        ("SPORT", "Marsh hits second straight T20I hundred",
         "Mitchell Marsh hits 105 off 58 as Australia beat England by 33 "
         "runs in Canberra. England take the series 3-2."),
    ]

    ly = top
    for kicker, headline, body in left:
        ly = story(d, left_x, ly, col_w, kicker, headline, body)
        ly += 14
    ry = top
    for kicker, headline, body in right:
        ry = story(d, right_x, ry, col_w, kicker, headline, body)
        ry += 14

    # Footer: defence budget. All three lines are placed relative to the
    # rule so the kicker, headline and dateline can never overlap.
    foot = max(ly, ry) + 4
    hrule(d, MARGIN, foot, CONTENT, 2)
    centred(d, foot + 12, "DEFENCE BUDGET", f(SANS_B, 15), fill=RED)
    centred(d, foot + 32,
            "Trump urges Congress to pass a $1.5 trillion defence budget",
            f(SERIF_B, 20))
    centred(d, foot + 62, "THE WORLD TODAY  ·  THURSDAY, 3 DECEMBER 2026",
            f(SANS, 13), fill=GREY)

    img.save("entry.png")


if __name__ == "__main__":
    main()
