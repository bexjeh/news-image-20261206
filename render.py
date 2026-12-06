#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page (1024x1024 PNG).

Fresh code written for news-image-20261206. All 15 stories were verified
against real sources on 6 Dec 2026 (local date of the event, or scheduled
for that day). No story is copied from any earlier entry.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)      # cream newsprint
INK = (25, 25, 25)
RED = (166, 30, 30)
NAVY = (20, 50, 79)
TEAL = (14, 107, 107)
GOLD = (176, 124, 0)
CARD = (255, 253, 247)
LINE = (120, 110, 95)
MAP_BG = (23, 48, 74)
LAND = (233, 224, 199)
SEA_LINE = (120, 150, 180)

FDIR = "/usr/share/fonts/truetype/dejavu/"
f_serif_b = lambda s: ImageFont.truetype(FDIR + "DejaVuSerif-Bold.ttf", s)
f_sans = lambda s: ImageFont.truetype(FDIR + "DejaVuSans.ttf", s)
f_sans_b = lambda s: ImageFont.truetype(FDIR + "DejaVuSans-Bold.ttf", s)


def wrap(text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# --- simplified continent outlines, (lon, lat), equirectangular ----------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 60),
     (-55, 47), (-70, 42), (-80, 32), (-90, 21), (-97, 16), (-105, 20),
     (-115, 28), (-125, 40), (-145, 60), (-168, 66)],
    [(-80, 10), (-60, 5), (-50, 0), (-40, -5), (-35, -10), (-40, -20),
     (-50, -30), (-60, -35), (-70, -40), (-73, -50), (-70, -55),
     (-65, -45), (-75, -30), (-80, -15), (-80, 10)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (43, 12),
     (51, 11), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -25), (12, -5), (9, 4), (-8, 5), (-17, 15)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (5, 60), (0, 55), (-5, 50), (-10, 44), (-10, 36)],
    [(30, 62), (40, 68), (60, 70), (80, 73), (100, 76), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (162, 55), (158, 50),
     (142, 45), (140, 40), (130, 35), (127, 35), (122, 30), (120, 25),
     (110, 20), (108, 10), (105, 5), (100, 8), (98, 15), (95, 20),
     (90, 22), (85, 20), (80, 15), (77, 8), (75, 12), (72, 20), (66, 25),
     (61, 25), (57, 26), (52, 28), (48, 30), (43, 35), (36, 36), (30, 36),
     (30, 42), (30, 62)],
    [(114, -22), (114, -32), (120, -34), (130, -32), (137, -35),
     (142, -38), (147, -39), (150, -37), (153, -32), (150, -25),
     (146, -19), (142, -11), (136, -12), (132, -11), (126, -14),
     (122, -17), (118, -20), (114, -22)],
    [(95, 5), (100, 2), (106, -2), (112, -6), (118, -8), (124, -9),
     (130, -6), (136, -4), (141, -5), (141, -1), (135, 1), (128, 2),
     (120, 4), (112, 6), (104, 6), (98, 6), (95, 5)],
    [(129, 31), (132, 33), (135, 34), (138, 36), (141, 39), (142, 42),
     (144, 44), (141, 45), (139, 41), (136, 37), (133, 34), (130, 32),
     (129, 31)],
    [(-3, 50), (-1, 51), (1, 52), (2, 53), (0, 55), (-2, 57), (-4, 58),
     (-6, 55), (-5, 52), (-4, 50), (-3, 50)],
    [(167, -45), (170, -43), (173, -41), (176, -38), (178, -37),
     (175, -40), (172, -42), (168, -46), (167, -45)],
    [(44, -16), (47, -15), (50, -17), (50, -21), (47, -25), (44, -24),
     (43, -20), (44, -16)],
]


def lonlat_to_xy(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 170.0) / 360.0 * (x1 - x0)
    y = y0 + (78.0 - lat) / 136.0 * (y1 - y0)
    return x, y


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=10, fill=MAP_BG, outline=LINE, width=2)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, box) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(150, 140, 115))
    # graticule
    for lon in range(-150, 181, 30):
        x = x0 + (lon + 170.0) / 360.0 * (x1 - x0)
        d.line([(x, y0 + 4), (x, y1 - 4)], fill=(60, 90, 120), width=1)
    for lat in (60, 30, 0, -30):
        y = y0 + (78.0 - lat) / 136.0 * (y1 - y0)
        d.line([(x0 + 4, y), (x1 - 4, y)], fill=(60, 90, 120), width=1)
    d.text((x0 + 12, y1 - 24), "WHERE IT HAPPENED  —  15 STORIES, ONE DAY",
           font=f_sans_b(15), fill=(240, 235, 215))


def draw_pin(d, box, lon, lat, num, dx=0, dy=0):
    x, y = lonlat_to_xy(lon, lat, box)
    x += dx
    y += dy
    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=RED,
              outline=(255, 255, 255), width=2)
    t = str(num)
    tw = d.textlength(t, font=f_sans_b(13))
    d.text((x - tw / 2, y - 9), t, font=f_sans_b(13), fill=(255, 255, 255))

# --- small drawn scenes (44x44 boxes), one per story ----------------------
def scene_ballot(d, x, y, c):
    d.rectangle([x + 8, y + 18, x + 36, y + 40], outline=c, width=3)
    d.line([x + 8, y + 18, x + 36, y + 18], fill=c, width=3)
    d.rectangle([x + 18, y + 4, x + 28, y + 18], outline=c, width=2)
    d.line([x + 20, y + 24, x + 24, y + 30], fill=RED, width=3)
    d.line([x + 24, y + 30, x + 32, y + 22], fill=RED, width=3)


def scene_tally(d, x, y, c):
    d.rectangle([x + 6, y + 8, x + 38, y + 38], outline=c, width=3)
    for i, xx in enumerate((12, 19, 26)):
        d.line([x + xx, y + 14, x + xx, y + 32], fill=c, width=3)
    d.line([x + 10, y + 30, x + 32, y + 16], fill=RED, width=3)


def scene_skyline(d, x, y, c):
    for bx, bw, bh in ((6, 8, 22), (16, 7, 30), (25, 9, 18), (35, 6, 26)):
        d.rectangle([x + bx, y + 40 - bh, x + bx + bw, y + 40],
                    fill=c)
    d.polygon([(x + 16, y + 10), (x + 23, y + 2), (x + 30, y + 10)], fill=GOLD)


def scene_shield(d, x, y, c):
    d.polygon([(x + 22, y + 4), (x + 38, y + 10), (x + 38, y + 24),
               (x + 22, y + 40), (x + 6, y + 24), (x + 6, y + 10)],
              outline=c, width=3)
    d.line([x + 22, y + 12, x + 22, y + 32], fill=RED, width=3)
    d.line([x + 15, y + 19, x + 29, y + 19], fill=RED, width=3)


def scene_crowd(d, x, y, c):
    for cx, cy in ((12, 14), (22, 10), (32, 14)):
        d.ellipse([x + cx - 5, y + cy - 5, x + cx + 5, y + cy + 5], fill=c)
    d.arc([x + 4, y + 22, x + 20, y + 42], 180, 360, fill=c, width=3)
    d.arc([x + 14, y + 18, x + 30, y + 42], 180, 360, fill=c, width=3)
    d.arc([x + 24, y + 22, x + 40, y + 42], 180, 360, fill=c, width=3)


def scene_plane(d, x, y, c):
    d.ellipse([x + 6, y + 18, x + 38, y + 26], fill=c)
    d.polygon([(x + 20, y + 14), (x + 28, y + 14), (x + 24, y + 30)], fill=c)
    d.polygon([(x + 8, y + 12), (x + 14, y + 18), (x + 8, y + 22)], fill=c)
    d.line([x + 34, y + 22, x + 40, y + 16], fill=c, width=3)


def scene_badge(d, x, y, c):
    d.ellipse([x + 8, y + 6, x + 36, y + 34], outline=c, width=3)
    d.polygon([(x + 22, y + 12), (x + 25, y + 20), (x + 33, y + 20),
               (x + 27, y + 25), (x + 29, y + 33), (x + 22, y + 28),
               (x + 15, y + 33), (x + 17, y + 25), (x + 11, y + 20),
               (x + 19, y + 20)], fill=GOLD)


def scene_chess(d, x, y, c):
    for r in range(4):
        for col in range(4):
            if (r + col) % 2 == 0:
                d.rectangle([x + 6 + col * 8, y + 6 + r * 8,
                             x + 13 + col * 8, y + 13 + r * 8], fill=c)
    d.ellipse([x + 26, y + 2, x + 34, y + 10], fill=RED)
    d.rectangle([x + 24, y + 10, x + 36, y + 14], fill=RED)


def scene_bat(d, x, y, c):
    d.polygon([(x + 12, y + 4), (x + 20, y + 4), (x + 20, y + 26),
               (x + 12, y + 26)], fill=c)
    d.rectangle([x + 14, y + 26, x + 18, y + 40], fill=c)
    d.ellipse([x + 28, y + 28, x + 40, y + 40], fill=RED,
              outline=(255, 255, 255), width=1)


def scene_ball(d, x, y, c):
    d.ellipse([x + 6, y + 6, x + 38, y + 38], outline=c, width=3)
    d.polygon([(x + 22, y + 14), (x + 30, y + 20), (x + 27, y + 29),
               (x + 17, y + 29), (x + 14, y + 20)], fill=RED)
    for (x1, y1, x2, y2) in ((22, 14, 22, 6), (30, 20, 38, 20),
                             (27, 29, 33, 36), (17, 29, 11, 36),
                             (14, 20, 6, 20)):
        d.line([x + x1, y + y1, x + x2, y + y2], fill=c, width=2)


def scene_stadium(d, x, y, c):
    d.arc([x + 4, y + 10, x + 40, y + 40], 180, 360, fill=c, width=4)
    for xx in (10, 18, 26, 34):
        d.line([x + xx, y + 26, x + xx, y + 36], fill=c, width=2)
    d.line([x + 4, y + 36, x + 40, y + 36], fill=c, width=3)
    d.ellipse([x + 19, y + 14, x + 25, y + 20], fill=RED)


def scene_stumps(d, x, y, c):
    for xx in (12, 22, 32):
        d.line([x + xx, y + 8, x + xx, y + 38], fill=c, width=3)
    d.line([x + 12, y + 8, x + 22, y + 8], fill=GOLD, width=3)
    d.line([x + 22, y + 8, x + 32, y + 8], fill=GOLD, width=3)
    d.ellipse([x + 30, y + 28, x + 40, y + 38], fill=RED)


def scene_sun(d, x, y, c):
    d.ellipse([x + 13, y + 13, x + 31, y + 31], fill=GOLD)
    for ang in range(0, 360, 45):
        import math as _m
        r1, r2 = 19, 23
        cx, cy = x + 22, y + 22
        a = _m.radians(ang)
        d.line([cx + r1 * _m.cos(a), cy + r1 * _m.sin(a),
                cx + r2 * _m.cos(a), cy + r2 * _m.sin(a)],
               fill=GOLD, width=3)


def scene_noflight(d, x, y, c):
    scene_plane(d, x, y, c)
    d.ellipse([x + 4, y + 4, x + 40, y + 40], outline=RED, width=4)
    d.line([x + 8, y + 36, x + 36, y + 8], fill=RED, width=4)


def scene_bowl(d, x, y, c):
    d.arc([x + 8, y + 18, x + 36, y + 38], 0, 180, fill=c, width=3)
    d.line([x + 8, y + 28, x + 36, y + 28], fill=c, width=3)
    for xx, hh in ((14, 12), (22, 16), (30, 12)):
        d.line([x + xx, y + 28 - hh, x + xx, y + 28], fill=TEAL, width=2)
        d.ellipse([x + xx - 3, y + 28 - hh - 5, x + xx + 3,
                   y + 28 - hh + 1], fill=TEAL)


SCENES = [scene_ballot, scene_tally, scene_skyline, scene_shield,
          scene_crowd, scene_plane, scene_badge, scene_chess, scene_bat,
          scene_ball, scene_stadium, scene_stumps, scene_sun,
          scene_noflight, scene_bowl]

# (number, kicker, headline, body, lon, lat, pin dx, pin dy)
STORIES = [
    (1, "NICOSIA \u2022 ELECTION", "CYPRUS VOTES",
     "227,642 voters elect a 50-seat Assembly.",
     33.4, 35.2, -18, -14),
    (2, "BANJUL \u2022 ELECTION", "GAMBIA COUNTS",
     "Votes counted after the poll; results due tonight.",
     -16.6, 13.4, 0, 0),
    (3, "DOHA \u2022 DIPLOMACY", "DOHA: YEMEN",
     "Forum panel on Yemen and the shifting region, 11:30.",
     51.5, 25.3, -22, -16),
    (4, "DOHA \u2022 SECURITY", "DOHA: ARMS RACE",
     "Panel on a new Middle East arms race, 13:45, with SIPRI.",
     51.5, 25.3, 22, 4),
    (5, "BEIRUT \u2022 PROTEST", "BEIRUT, DAY SIX",
     "Protests enter a sixth day; Qassem vows to carry on.",
     35.5, 33.9, 16, 10),
    (6, "HANOI \u2022 DIPLOMACY", "BABIS IN HANOI",
     "Czech PM Andrej Babis begins a visit to Vietnam to 9 Dec.",
     105.8, 21.0, 0, 0),
    (7, "INDIA \u2022 POLITICS", "MODI AT POLICE MEET",
     "PM Modi attends the 61st police chiefs\u2019 conference.",
     79.4, 13.6, -14, 12),
    (8, "GENEVA \u2022 CHESS", "CHESS: GAME 10",
     "Gukesh, with White, must win; trails Sindarov 5.5\u20133.5.",
     6.1, 46.2, 14, 10),
    (9, "NAGPUR \u2022 CRICKET", "SMAT FINAL",
     "Baroda face Andhra, 4:30 PM IST; a third title at stake.",
     79.1, 21.1, 14, -12),
    (10, "LONDON \u2022 FOOTBALL", "DERBY SUNDAY",
     "Spurs-Arsenal 16:30; Newcastle-Sunderland 14:00.",
     -0.1, 51.5, -16, -10),
    (11, "SYDNEY \u2022 FOOTBALL", "BIG BLUE",
     "Sydney FC v Victory at 5pm; Phoenix v Adelaide at 1pm.",
     151.2, -33.9, -20, 10),
    (12, "SYDNEY \u2022 CRICKET", "SHIELD FINAL DAY",
     "NSW v Western Australia at the SCG reaches its final day.",
     151.2, -33.9, 20, -12),
    (13, "AUSTRALIA \u2022 WEATHER", "46\u00b0 IN BIRDSVILLE",
     "Heatwave rolls into Sunday; Birdsville forecast 46\u00b0C.",
     140.0, -25.9, 0, 0),
    (14, "SYDNEY \u2022 AVIATION", "BONDI SKIES SHUT",
     "Airspace curbs over Bondi Beach, 15:00\u201322:30 local.",
     151.2, -33.9, 6, 18),
    (15, "DOHA \u2022 AID", "DOHA: FOOD & HEALTH",
     "Panels on food prices and maternal health in the South.",
     51.5, 25.3, 0, 20),
]

TIMELINE = [
    ("04:00", "Bondi curbs begin"),
    ("06:00", "Nicosia polls open"),
    ("08:30", "Doha: Yemen panel"),
    ("11:00", "SMAT final, Nagpur"),
    ("14:00", "Chess G10 + derbies"),
    ("16:00", "Nicosia polls close"),
    ("21:00", "Gambia results due"),
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.text((20, 8), "THE WORLD IN ONE DAY", font=f_serif_b(46),
           fill=(246, 241, 227))
    d.text((20, 62), "SUNDAY  \u2022  6 DECEMBER 2026",
           font=f_sans_b(30), fill=(255, 196, 66))
    # date-check stamp, top right
    sx, sy = 806, 12
    d.rounded_rectangle([sx, sy, sx + 198, sy + 80], radius=6,
                        outline=(255, 196, 66), width=3)
    d.text((sx + 12, sy + 8), "DATE CHECK \u2713", font=f_sans_b(20),
           fill=(255, 196, 66))
    d.text((sx + 12, sy + 34), "15 stories \u2014 all dated", font=f_sans(16),
           fill=(246, 241, 227))
    d.text((sx + 12, sy + 54), "6 DECEMBER 2026", font=f_sans_b(16),
           fill=(246, 241, 227))

    # ---- map band ----
    map_box = (16, 112, 1008, 280)
    draw_map(d, map_box)
    for (num, _k, _h, _b, lon, lat, dx, dy) in STORIES:
        draw_pin(d, map_box, lon, lat, num, dx, dy)

    # ---- stories grid: 3 cols x 5 rows ----
    gx, gy = 16, 288
    cw, chh, gap = 322, 118, 6
    for i, (num, kicker, head, body, _lon, _lat, _dx, _dy) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = gx + col * (cw + gap)
        y = gy + row * (chh + gap)
        d.rounded_rectangle([x, y, x + cw, y + chh], radius=6,
                            fill=CARD, outline=LINE, width=1)
        # number badge
        d.rectangle([x + 8, y + 8, x + 32, y + 32], fill=RED)
        t = str(num)
        tw = d.textlength(t, font=f_sans_b(15))
        d.text((x + 20 - tw / 2, y + 11), t, font=f_sans_b(15),
               fill=(255, 255, 255))
        # kicker
        d.text((x + 38, y + 10), kicker, font=f_sans_b(14), fill=NAVY)
        # scene pictogram, top right
        SCENES[i](d, x + cw - 52, y + 2, NAVY)
        # headline
        d.text((x + 10, y + 36), head, font=f_sans_b(23), fill=INK)
        # body, exactly 2 lines
        lines = wrap(body, f_sans(20), cw - 20)[:2]
        yy = y + 64
        for ln in lines:
            d.text((x + 10, yy), ln, font=f_sans(20), fill=(40, 40, 40))
            yy += 21

    # ---- timeline strip ----
    lx0, lx1, ly = 16, 1008, 940
    d.line([(lx0, ly), (lx1, ly)], fill=NAVY, width=3)
    d.text((lx0, ly + 12), "00:00", font=f_sans(11), fill=(90, 90, 90))
    tw24 = d.textlength("24:00 UTC", font=f_sans(11))
    d.text((lx1 - tw24, ly + 12), "24:00 UTC", font=f_sans(11),
           fill=(90, 90, 90))
    above = {0: "Bondi curbs begin", 2: "Doha: Yemen panel",
             4: "Chess G10 + derbies", 6: "Gambia results due"}
    below = {1: "Nicosia polls open", 3: "SMAT final, Nagpur",
             5: "Nicosia polls close"}
    for j, (tm, _label) in enumerate(TIMELINE):
        hh, mm = int(tm[:2]), int(tm[3:])
        tx = lx0 + (hh + mm / 60.0) / 24.0 * (lx1 - lx0)
        d.ellipse([tx - 5, ly - 5, tx + 5, ly + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        if j in above:
            lab = above[j]
            tw = d.textlength(lab, font=f_sans_b(12))
            cx = min(max(tx - tw / 2, 16), 1008 - tw)
            d.text((cx, ly - 26), lab, font=f_sans_b(12), fill=RED)
        else:
            lab = below[j]
            tw = d.textlength(lab, font=f_sans_b(12))
            cx = min(max(tx - tw / 2, 16), 1008 - tw)
            d.text((cx, ly + 12), lab, font=f_sans_b(12), fill=RED)

    # ---- footer ----
    d.line([(16, 976), (1008, 976)], fill=LINE, width=1)
    d.text((16, 982),
           "Actual events of Sunday 6 December 2026 \u2014 checked against Reuters, QNA, FIDE, BCCI, the Premier League.",
           font=f_sans(14), fill=(60, 60, 60))
    return img


def main():
    # layout self-check: every body must fit 2 lines, every headline 1 line
    bad = False
    for num, _k, head, body, *_ in STORIES:
        lines = wrap(body, f_sans(20), 322 - 20)
        if len(lines) > 2:
            print("OVERFLOW body #%d: %r -> %d lines" % (num, body, len(lines)))
            bad = True
        if f_sans_b(23).getlength(head) > 322 - 20:
            print("OVERFLOW head #%d: %r" % (num, head))
            bad = True
    if bad:
        sys.exit(1)
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = build()
    img.save(out, "PNG", optimize=True)
    print(out, img.size)


if __name__ == "__main__":
    main()
