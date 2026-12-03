#!/usr/bin/env python3
"""Draw a newspaper front page summing up the world news of
Thursday 3 December 2026, and save it as entry.png (1024x1024).

Everything is drawn with Pillow primitives: no photos, no network,
no external assets. Deterministic: same input, same bytes.

Stories (all checked against live wire reports on 3 Dec 2026):
- LEAD: Russian drone strikes kill at least 24 across Ukraine on
  Wednesday; the German embassy is damaged in central Kyiv, a bus
  station in Kharkiv is hit (6 dead there); interior minister:
  24 dead, 90 injured nationwide (AFP via Arab News; Reuters).
- CHINA-NORTH KOREA: Kim Jong Un heads home after a historic state
  visit to China, the first by a North Korean leader since 1982;
  Xi and Kim agree to deepen ties (AP; Yonhap via Free Malaysia
  Today, 3 Dec).
- UNITED STATES: Senate unanimously passes the second Epstein Files
  Transparency Act (voice vote Wednesday, 11:47 a.m. ET); House
  passed it 419-4 on Tuesday; it lets survivors, state attorneys
  general and Congress sue the Justice Dept. over withheld files,
  and goes to Trump (AP; USA Today).
- SYRIA: Trump clears Syria to receive US military assistance;
  determination dated 20 Nov, published in the Federal Register
  on Wednesday; a step towards normal ties after Assad's fall
  (Reuters; AFP).
- INDIA: Lok Sabha votes 363-166 on Tuesday to expand parliament
  from 543 seats to as many as 850, with a third of seats reserved
  for women; Rajya Sabha must still pass it (AFP; WSJ).
- UNITED STATES: Supreme Court hears 2+ hours of argument on
  Wednesday over AR-15 bans in Connecticut and Cook County, Ill.;
  four conservatives lean to strike them down, three liberals to
  uphold; Barrett and Roberts look pivotal; bans in about a dozen
  states at stake (AP; CNN).
- SPORT: Mitchell Marsh hits 105 off 58, a second straight T20I
  hundred; Australia beat England by 33 runs in Canberra (164 v
  131); England take the series 3-2 (Reuters; ESPNcricinfo).
- ALSO: Trump urges Congress to pass a $1.5 trillion defence
  budget, "cannot be cut" (Truth Social, Wednesday); Pentagon
  confirms China tested a space weapon in late October (AP).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 243, 233)
INK = (22, 22, 22)
NAVY = (20, 33, 61)
GOLD = (198, 154, 52)
RED = (178, 34, 34)
GREY = (90, 90, 90)
NIGHT = (16, 24, 48)
FIRE = (232, 116, 28)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=4):
    """Draw wrapped text, return y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def rule(draw, x, y, w, color=INK, thick=2):
    draw.rectangle([x, y, x + w, y + thick - 1], fill=color)


def icon_train(d, x, y, s):
    """Armoured train: locomotive and carriage on rails."""
    d.rectangle([x, y, x + s, y + s], fill=(20, 33, 61))
    # rails
    d.rectangle([x + s * 0.08, y + s * 0.80, x + s * 0.92, y + s * 0.84],
                fill=(250, 250, 245))
    d.rectangle([x + s * 0.08, y + s * 0.88, x + s * 0.92, y + s * 0.92],
                fill=(250, 250, 245))
    # locomotive body
    d.rectangle([x + s * 0.12, y + s * 0.34, x + s * 0.58, y + s * 0.78],
                fill=(178, 34, 34))
    d.polygon([(x + s * 0.58, y + s * 0.34), (x + s * 0.72, y + s * 0.48),
               (x + s * 0.72, y + s * 0.78), (x + s * 0.58, y + s * 0.78)],
              fill=(178, 34, 34))
    # carriage
    d.rectangle([x + s * 0.74, y + s * 0.42, x + s * 0.90, y + s * 0.78],
                fill=(250, 204, 21))
    # windows
    for wx in (0.18, 0.32, 0.46):
        d.rectangle([x + s * wx, y + s * 0.42, x + s * (wx + 0.08),
                     y + s * 0.54], fill=(250, 250, 245))
    d.rectangle([x + s * 0.78, y + s * 0.48, x + s * 0.86, y + s * 0.58],
                fill=(20, 33, 61))
    # wheels
    for wx in (0.20, 0.42, 0.62, 0.82):
        d.ellipse([x + s * wx - 6, y + s * 0.76, x + s * wx + 6,
                   y + s * 0.76 + 12], fill=(22, 22, 22))
    # chimney smoke
    d.ellipse([x + s * 0.60, y + s * 0.16, x + s * 0.70, y + s * 0.26],
              fill=(250, 250, 245))
    d.ellipse([x + s * 0.68, y + s * 0.10, x + s * 0.76, y + s * 0.18],
              fill=(200, 200, 195))


def icon_document(d, x, y, s):
    """A legal document with a seal."""
    d.rectangle([x, y, x + s, y + s], fill=(52, 68, 96))
    d.rectangle([x + s * 0.24, y + s * 0.12, x + s * 0.76, y + s * 0.88],
                fill=(250, 250, 245))
    # folded corner
    d.polygon([(x + s * 0.62, y + s * 0.12), (x + s * 0.76, y + s * 0.12),
               (x + s * 0.76, y + s * 0.26)], fill=(200, 200, 195))
    # text lines
    for i, ly in enumerate((0.30, 0.40, 0.50, 0.60)):
        w = 0.40 if i < 3 else 0.28
        d.rectangle([x + s * 0.30, y + s * ly, x + s * (0.30 + w),
                     y + s * ly + 4], fill=(90, 90, 90))
    # red seal
    d.ellipse([x + s * 0.56, y + s * 0.68, x + s * 0.74, y + s * 0.86],
              fill=(178, 34, 34))
    d.ellipse([x + s * 0.61, y + s * 0.73, x + s * 0.69, y + s * 0.81],
              fill=(250, 250, 245))


def icon_flag(d, x, y, s):
    """Syria's green-white-black flag with three red stars."""
    d.rectangle([x, y, x + s, y + s], fill=(20, 33, 61))
    fx, fy, fw, fh = x + s * 0.10, y + s * 0.26, s * 0.80, s * 0.48
    d.rectangle([fx, fy, fx + fw, fy + fh / 3], fill=(0, 122, 61))
    d.rectangle([fx, fy + fh / 3, fx + fw, fy + 2 * fh / 3],
                fill=(250, 250, 245))
    d.rectangle([fx, fy + 2 * fh / 3, fx + fw, fy + fh], fill=(22, 22, 22))
    # three red stars on the white band
    for sx in (0.28, 0.50, 0.72):
        cx, cy, r = x + s * sx, fy + fh / 2, 7
        d.polygon([(cx, cy - r), (cx + r * 0.3, cy - r * 0.3),
                   (cx + r, cy), (cx + r * 0.3, cy + r * 0.3),
                   (cx, cy + r), (cx - r * 0.3, cy + r * 0.3),
                   (cx - r, cy), (cx - r * 0.3, cy - r * 0.3)],
                  fill=(178, 34, 34))
    # flagpole
    d.rectangle([x + s * 0.08, y + s * 0.14, x + s * 0.11, y + s * 0.86],
                fill=(250, 204, 21))


def icon_parliament(d, x, y, s):
    """A parliament building: dome and columns."""
    d.rectangle([x, y, x + s, y + s], fill=(96, 62, 32))
    # dome
    d.pieslice([x + s * 0.30, y + s * 0.10, x + s * 0.70, y + s * 0.50],
               180, 360, fill=(250, 250, 245))
    d.rectangle([x + s * 0.48, y + s * 0.04, x + s * 0.52, y + s * 0.12],
                fill=(250, 204, 21))
    # base and columns
    d.rectangle([x + s * 0.16, y + s * 0.50, x + s * 0.84, y + s * 0.56],
                fill=(250, 250, 245))
    for cx in (0.24, 0.38, 0.52, 0.66):
        d.rectangle([x + s * cx, y + s * 0.56, x + s * (cx + 0.06),
                     y + s * 0.80], fill=(250, 250, 245))
    d.rectangle([x + s * 0.12, y + s * 0.80, x + s * 0.88, y + s * 0.86],
                fill=(250, 250, 245))


def icon_scales(d, x, y, s):
    """Scales of justice."""
    d.rectangle([x, y, x + s, y + s], fill=(38, 84, 66))
    # central pillar and beam
    d.rectangle([x + s * 0.48, y + s * 0.18, x + s * 0.52, y + s * 0.78],
                fill=(250, 250, 245))
    d.rectangle([x + s * 0.16, y + s * 0.24, x + s * 0.84, y + s * 0.28],
                fill=(250, 250, 245))
    d.ellipse([x + s * 0.45, y + s * 0.12, x + s * 0.55, y + s * 0.22],
              fill=(250, 204, 21))
    # pans
    for px in (0.16, 0.68):
        d.line([x + s * (px + 0.08), y + s * 0.28,
                x + s * (px + 0.02), y + s * 0.46], fill=(250, 250, 245),
               width=3)
        d.line([x + s * (px + 0.08), y + s * 0.28,
                x + s * (px + 0.14), y + s * 0.46], fill=(250, 250, 245),
               width=3)
        d.pieslice([x + s * px, y + s * 0.42, x + s * (px + 0.16),
                    y + s * 0.60], 0, 180, fill=(250, 204, 21))
    # base
    d.rectangle([x + s * 0.36, y + s * 0.78, x + s * 0.64, y + s * 0.84],
                fill=(250, 250, 245))


def icon_cricket(d, x, y, s):
    """Cricket bat striking a red ball."""
    d.rectangle([x, y, x + s, y + s], fill=(20, 33, 61))
    # bat
    d.polygon([(x + s * 0.30, y + s * 0.78), (x + s * 0.52, y + s * 0.78),
               (x + s * 0.62, y + s * 0.30), (x + s * 0.44, y + s * 0.24)],
              fill=(222, 184, 135))
    d.rectangle([x + s * 0.50, y + s * 0.10, x + s * 0.58, y + s * 0.28],
                fill=(178, 34, 34))
    # ball
    d.ellipse([x + s * 0.66, y + s * 0.12, x + s * 0.86, y + s * 0.32],
              fill=(178, 34, 34))
    d.arc([x + s * 0.66, y + s * 0.12, x + s * 0.86, y + s * 0.32],
          200, 340, fill=(250, 250, 245), width=3)
    # stumps
    for sx in (0.16, 0.24, 0.32):
        d.rectangle([x + s * sx, y + s * 0.62, x + s * (sx + 0.04),
                     y + s * 0.84], fill=(250, 204, 21))
    # motion lines
    for ly in (0.40, 0.50):
        d.line([x + s * 0.68, y + s * ly, x + s * 0.88, y + s * ly],
               fill=(250, 250, 245), width=3)


def kyiv_scene(d, x, y, w, h):
    """Lead illustration: night over central Kyiv - a drone strike
    sets cars ablaze outside the German embassy, by the opera house."""
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    # stars
    for sx, sy in ((0.06, 0.12), (0.20, 0.06), (0.34, 0.16), (0.52, 0.08),
                   (0.66, 0.14), (0.80, 0.05), (0.92, 0.18), (0.44, 0.04)):
        d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2,
                   y + h * sy + 2], fill=(250, 250, 245))
    # moon
    d.ellipse([x + w * 0.88 - 16, y + 12, x + w * 0.88 + 16, y + 44],
              fill=(247, 243, 233))
    # distant skyline
    for bx, bw, bh in ((0.00, 0.09, 0.30), (0.10, 0.07, 0.42),
                       (0.18, 0.11, 0.26), (0.70, 0.08, 0.36),
                       (0.79, 0.10, 0.24), (0.90, 0.10, 0.32)):
        d.rectangle([x + w * bx, y + h * (0.88 - bh), x + w * (bx + bw),
                     y + h * 0.88], fill=(30, 42, 72))
    # opera house: pale block with arched windows, left of centre
    ox, oy, ow, oh = x + w * 0.06, y + h * 0.42, w * 0.30, h * 0.46
    d.rectangle([ox, oy, ox + ow, oy + oh], fill=(214, 204, 184))
    d.polygon([(ox, oy), (ox + ow * 0.5, oy - h * 0.10), (ox + ow, oy)],
              fill=(178, 34, 34))
    for i in range(4):
        wx = ox + ow * (0.12 + i * 0.21)
        d.pieslice([wx, oy + oh * 0.18, wx + ow * 0.12, oy + oh * 0.42],
                   180, 360, fill=(52, 68, 96))
        d.rectangle([wx, oy + oh * 0.30, wx + ow * 0.12, oy + oh * 0.62],
                    fill=(52, 68, 96))
    # embassy: dark block with a flag, right of centre
    ex, ey, ew, eh = x + w * 0.56, y + h * 0.46, w * 0.26, h * 0.42
    d.rectangle([ex, ey, ex + ew, ey + eh], fill=(38, 50, 74))
    for wy in (0.14, 0.34, 0.54):
        for wx in (0.12, 0.38, 0.64):
            d.rectangle([ex + ew * wx, ey + eh * wy,
                         ex + ew * (wx + 0.16), ey + eh * (wy + 0.14)],
                        fill=(250, 204, 21))
    # German flag on the embassy roof
    d.rectangle([ex + ew * 0.44, ey - h * 0.16, ex + ew * 0.46, ey],
                fill=(250, 250, 245))
    d.rectangle([ex + ew * 0.46, ey - h * 0.16, ex + ew * 0.62,
                 ey - h * 0.115], fill=(22, 22, 22))
    d.rectangle([ex + ew * 0.46, ey - h * 0.115, ex + ew * 0.62,
                 ey - h * 0.07], fill=(178, 34, 34))
    d.rectangle([ex + ew * 0.46, ey - h * 0.07, ex + ew * 0.62,
                 ey - h * 0.025], fill=(250, 204, 21))
    # explosion glow between the buildings
    gx, gy = x + w * 0.44, y + h * 0.72
    for r, col in ((46, (232, 116, 28)), (32, (250, 160, 60)),
                   (18, (250, 204, 21))):
        d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=col)
    # smoke rising
    d.ellipse([gx - 26, gy - 66, gx + 6, gy - 34], fill=(90, 90, 90))
    d.ellipse([gx - 6, gy - 88, gx + 26, gy - 56], fill=(120, 120, 120))
    # burning cars on the street
    for cx in (0.40, 0.50):
        carx = x + w * cx
        d.rectangle([carx, y + h * 0.82, carx + 34, y + h * 0.82 + 12],
                    fill=(178, 34, 34))
        d.ellipse([carx + 8, y + h * 0.78, carx + 20, y + h * 0.82 + 6],
                  fill=FIRE)
    # drone silhouettes in the sky
    for dx, dy, s in ((0.24, 0.22, 26), (0.62, 0.12, 20), (0.76, 0.26, 16)):
        cx, cy = x + w * dx, y + h * dy
        d.ellipse([cx - s * 0.5, cy - 4, cx + s * 0.5, cy + 4],
                  fill=(22, 22, 22))
        d.ellipse([cx - s * 0.7, cy - 8, cx - s * 0.3, cy - 2],
                  fill=(90, 90, 90))
        d.ellipse([cx + s * 0.3, cy - 8, cx + s * 0.7, cy - 2],
                  fill=(90, 90, 90))
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(232, 116, 28))
    # street
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(24, 24, 26))


def story_card(d, x, y, w, h, kicker, headline, summary, icon, color):
    d.rectangle([x, y, x + w, y + h], outline=(190, 185, 172), width=2)
    icon(d, x + 10, y + 10, h - 20)
    tx = x + h + 6
    tw = w - h - 16
    d.text((tx, y + 8), kicker, font=font(SANS_B, 15), fill=color)
    yy = para(d, tx, y + 30, headline, font(SERIF_B, 21), tw, leading=2)
    para(d, tx, yy + 2, summary, font(SANS, 15), tw, fill=(60, 60, 60), leading=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)

    # ---- Masthead ----
    d.rectangle([28, 28, W - 28, 138], fill=NAVY)
    d.text((W // 2, 40), "THE WORLD TODAY", font=font(SERIF_B, 58),
           fill=(250, 248, 240), anchor="ma")
    d.text((W // 2, 106), "THURSDAY  ·  3 DECEMBER 2026", font=font(SANS_B, 24),
           fill=GOLD, anchor="ma")
    rule(d, 28, 146, W - 56, GOLD, 3)

    # ---- Lead story ----
    d.text((28, 160), "LEAD STORY  ·  UKRAINE", font=font(SANS_B, 19), fill=RED)
    para(d, 28, 184, "KYIV HIT AS 24 KILLED",
         font(SERIF_B, 44), W - 56, leading=2)
    para(d, 28, 238,
         "Russian drones strike the German embassy and a crowded "
         "Kharkiv bus station",
         font(SANS, 20), W - 56, fill=(50, 50, 50), leading=3)
    kyiv_scene(d, 28, 272, W - 56, 128)
    d.text((28, 404), "Central Kyiv after a drone struck near the German embassy "
           "and the National Opera",
           font=font(SANS, 13), fill=GREY)
    para(d, 28, 422,
         "Ukraine's interior minister put the toll at 24 dead and 90 "
         "injured nationwide; 10 were killed in the Kyiv region and "
         "6 at the Kharkiv bus station. No embassy staff were hurt.",
         font(SANS, 16), W - 56, fill=(50, 50, 50), leading=3)

    rule(d, 28, 478, W - 56, INK, 2)
    rule(d, 28, 483, W - 56, INK, 1)

    # ---- Story grid: 2 columns x 3 rows ----
    cards = [
        ("CHINA - NORTH KOREA", "KIM HEADS HOME AFTER HISTORIC VISIT",
         "First state visit by a North Korean leader since 1982 "
         "ends; Xi and Kim agree to deepen ties",
         icon_train, (20, 33, 61)),
        ("UNITED STATES", "SENATE SENDS EPSTEIN BILL TO TRUMP",
         "Unanimous vote lets survivors, states and Congress sue "
         "over withheld files; House passed it 419-4",
         icon_document, (52, 68, 96)),
        ("SYRIA", "TRUMP CLEARS SYRIA FOR US ARMS AID",
         "Eligibility published in the Federal Register; a step "
         "to normal ties after Assad's fall in 2024",
         icon_flag, (0, 122, 61)),
        ("INDIA", "INDIA VOTES TO EXPAND PARLIAMENT",
         "Lok Sabha votes 363-166 to lift seats from 543 to as "
         "many as 850; a third reserved for women",
         icon_parliament, (96, 62, 32)),
        ("UNITED STATES", "COURT SPLIT ON AR-15 BANS",
         "Justices hear 2 hours of argument; Barrett and Roberts "
         "look pivotal; bans in a dozen states at stake",
         icon_scales, (38, 84, 66)),
        ("SPORT", "MARSH TON LIFTS AUSTRALIA",
         "Marsh hits 105 off 58, a second straight T20I hundred; "
         "Australia win by 33 runs; England take series 3-2",
         icon_cricket, (20, 33, 61)),
    ]
    cw, ch, gap = 474, 132, 12
    x0, y0 = 28, 500
    for i, (kick, head, summ, icon, color) in enumerate(cards):
        cx = x0 + (i % 2) * (cw + gap)
        cy = y0 + (i // 2) * (ch + gap)
        story_card(d, cx, cy, cw, ch, kick, head, summ, icon, color)

    # ---- Footer ----
    rule(d, 28, 950, W - 56, INK, 2)
    d.text((28, 960),
           "ALSO: Trump urges Congress to pass a $1.5 trillion defence "
           "budget - 'cannot be cut'",
           font=font(SANS_B, 14), fill=INK)
    d.text((28, 986), "One day's news, in one picture  ·  Wire reports, 3 December 2026",
           font=font(SANS, 13), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
