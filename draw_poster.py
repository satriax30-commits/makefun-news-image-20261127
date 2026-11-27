# draw_poster.py — draws the 27 November 2026 world-news broadsheet poster.
# Local, free, deterministic: Python PIL only, no network, no clock, no randomness.
# Output: entry.png (1024x1024) beside this script.
# Every fact below comes from the verified 27 November 2026 news list supplied
# with the bounty brief; nothing else is added, no numbers invented.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (25, 25, 25)
SOFT = (255, 253, 246)
RED = (164, 31, 36)
NAVY = (30, 58, 95)
GOLD = (178, 106, 0)
GREEN = (46, 107, 52)
PURPLE = (107, 63, 160)
TEAL = (15, 118, 110)
GREY = (110, 105, 95)
RULE = (60, 55, 45)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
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


def draw_wrapped(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def tag_color(region):
    return {
        "MIDDLE EAST": RED,
        "EUROPE": NAVY,
        "AMERICAS": GREEN,
        "ASIA": GOLD,
        "AFRICA": PURPLE,
        "SPORT": TEAL,
    }[region]


# ---------------------------------------------------------------- icons
def icon_drone(d, x, y, s):
    """Quadcopter drone over a skyline, with an orange burst."""
    # skyline
    for i, (bx, bw, bh) in enumerate([(0, 14, 26), (16, 10, 34), (28, 16, 22), (46, 12, 30)]):
        d.rectangle([x + bx, y + s - bh, x + bx + bw, y + s], fill=(70, 70, 78))
    # burst
    cx, cy = x + s - 14, y + 12
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 4, 11
        a = math.radians(ang)
        d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
               fill=(230, 120, 20), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(230, 120, 20))
    # drone body
    dx, dy = x + 16, y + 14
    d.ellipse([dx - 6, dy - 3, dx + 6, dy + 3], fill=INK)
    for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        d.line([dx, dy, dx + sx * 12, dy + sy * 7], fill=INK, width=2)
        d.line([dx + sx * 12 - 5, dy + sy * 7, dx + sx * 12 + 5, dy + sy * 7],
               fill=INK, width=2)


def icon_smoke(d, x, y, s):
    """Skyline with a smoke column."""
    for bx, bw, bh in [(0, 16, 30), (18, 12, 40), (32, 18, 26), (52, 12, 34)]:
        d.rectangle([x + bx, y + s - bh, x + bx + bw, y + s], fill=(70, 70, 78))
    d.ellipse([x + 20, y + 2, x + 32, y + 14], fill=(140, 135, 125))
    d.ellipse([x + 24, y - 2, x + 38, y + 10], fill=(160, 155, 145))
    d.ellipse([x + 18, y + 10, x + 30, y + 20], fill=(120, 115, 105))


def icon_chart_down(d, x, y, s):
    """Descending bars with a down arrow."""
    bars = [(0, 34), (13, 27), (26, 20), (39, 12)]
    for bx, bh in bars:
        d.rectangle([x + bx, y + s - 6 - bh, x + bx + 9, y + s - 6], fill=NAVY)
    d.line([x + 2, y + 8, x + s - 4, y + s - 16], fill=RED, width=3)
    d.polygon([(x + s - 4, y + s - 16), (x + s - 14, y + s - 18), (x + s - 8, y + s - 6)],
              fill=RED)
    d.line([x, y + s - 4, x + s, y + s - 4], fill=INK, width=2)


def icon_tanker(d, x, y, s):
    """Capsized tanker hull on waves."""
    d.polygon([(x + 4, y + 26), (x + s - 6, y + 18), (x + s - 10, y + 34),
               (x + 10, y + 38)], fill=(90, 60, 40))
    d.rectangle([x + 34, y + 8, x + 44, y + 20], fill=(90, 60, 40))
    for i, wy in enumerate([44, 50]):
        for wx in range(0, s, 12):
            d.arc([x + wx, y + wy, x + wx + 12, y + wy + 8], 180, 360,
                  fill=(40, 90, 130), width=2)


def icon_storm(d, x, y, s):
    """Storm cloud, rain, lightning and a parade balloon."""
    d.ellipse([x + 30, y + 6, x + 56, y + 26], fill=(230, 180, 40))
    d.line([x + 43, y + 26, x + 43, y + 32], fill=(120, 90, 20), width=2)
    d.ellipse([x + 4, y + 18, x + 26, y + 34], fill=(90, 95, 105))
    d.ellipse([x + 18, y + 12, x + 42, y + 30], fill=(70, 75, 85))
    d.ellipse([x + 34, y + 20, x + 56, y + 34], fill=(90, 95, 105))
    d.polygon([(x + 22, y + 34), (x + 14, y + 46), (x + 22, y + 46),
               (x + 16, y + 56), (x + 28, y + 44)], fill=(230, 180, 40))
    for rx in (8, 20, 32, 44):
        d.line([x + rx, y + 44, x + rx - 3, y + 54], fill=(40, 90, 130), width=2)


def icon_missile(d, x, y, s):
    """Rocket climbing with flame."""
    d.polygon([(x + 26, y + 2), (x + 34, y + 14), (x + 26, y + 14)], fill=RED)
    d.rectangle([x + 26, y + 14, x + 34, y + 38], fill=INK)
    d.polygon([(x + 26, y + 38), (x + 18, y + 48), (x + 26, y + 44)], fill=RED)
    d.polygon([(x + 34, y + 38), (x + 42, y + 48), (x + 34, y + 44)], fill=RED)
    d.polygon([(x + 30, y + 44), (x + 26, y + 54), (x + 30, y + 50),
               (x + 34, y + 54)], fill=(230, 120, 20))
    d.ellipse([x + 28, y + 20, x + 32, y + 24], fill=PAPER)
    d.ellipse([x + 4, y + 8, x + 8, y + 12], fill=GOLD)
    d.ellipse([x + 48, y + 20, x + 52, y + 24], fill=GOLD)
    d.ellipse([x + 8, y + 32, x + 12, y + 36], fill=GOLD)


def icon_chess(d, x, y, s):
    """Mini chessboard with a knight piece."""
    cell = 13
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * cell, y + r * cell,
                             x + (c + 1) * cell, y + (r + 1) * cell], fill=INK)
    d.rectangle([x, y, x + 4 * cell, y + 4 * cell], outline=INK, width=2)
    d.ellipse([x + 30, y + 4, x + 50, y + 24], fill=RED)
    d.ellipse([x + 26, y + 20, x + 54, y + 30], fill=RED)
    d.rectangle([x + 24, y + 28, x + 56, y + 34], fill=RED)
    d.rectangle([x + 20, y + 34, x + 60, y + 40], fill=RED)


def icon_refinery(d, x, y, s):
    """Refinery towers with flame and smoke."""
    for bx, bw, bh in [(2, 12, 34), (18, 10, 44), (32, 14, 30)]:
        d.rectangle([x + bx, y + s - bh, x + bx + bw, y + s], fill=(70, 70, 78))
    d.polygon([(x + 20, y + 2), (x + 14, y + 16), (x + 20, y + 12),
               (x + 26, y + 16)], fill=(230, 120, 20))
    d.ellipse([x + 40, y + 2, x + 54, y + 14], fill=(140, 135, 125))
    d.ellipse([x + 44, y + 10, x + 58, y + 20], fill=(160, 155, 145))
    d.rectangle([x, y + s - 4, x + s, y + s], fill=(230, 120, 20))


def icon_court(d, x, y, s):
    """Courthouse pediment, columns and gavel."""
    d.polygon([(x + 4, y + 12), (x + 30, y + 2), (x + 56, y + 12)], fill=NAVY)
    for cx in (8, 24, 40):
        d.rectangle([x + cx, y + 14, x + cx + 6, y + 42], fill=NAVY)
    d.rectangle([x + 2, y + 42, x + 58, y + 48], fill=NAVY)
    d.rectangle([x + 44, y + 52, x + 58, y + 56], fill=INK)
    d.line([x + 46, y + 52, x + 52, y + 40], fill=INK, width=3)
    d.rectangle([x + 48, y + 34, x + 58, y + 42], fill=RED)


def icon_gdp(d, x, y, s):
    """Rising bars with a 4.3% label."""
    bars = [(0, 14), (13, 22), (26, 30), (39, 40)]
    for bx, bh in bars:
        d.rectangle([x + bx, y + s - 6 - bh, x + bx + 9, y + s - 6], fill=GREEN)
    d.line([x + 2, y + s - 12, x + s - 4, y + 6], fill=RED, width=3)
    d.polygon([(x + s - 4, y + 6), (x + s - 14, y + 4), (x + s - 8, y + 14)],
              fill=RED)
    d.line([x, y + s - 4, x + s, y + s - 4], fill=INK, width=2)


ICONS = {
    "drone": icon_drone,
    "smoke": icon_smoke,
    "chart_down": icon_chart_down,
    "tanker": icon_tanker,
    "storm": icon_storm,
    "missile": icon_missile,
    "chess": icon_chess,
    "refinery": icon_refinery,
    "court": icon_court,
    "gdp": icon_gdp,
}

# ---------------------------------------------------------------- stories
# (region, time, icon, kicker, headline, summary) — all first reported 27 Nov 2026.
LEAD = ("MIDDLE EAST", "01:00-04:00 UTC", "drone",
        "Drone strike in Kuwait kills two Italian workers; Iran denies blame",
        "Two Italian workers were killed in a drone attack in Kuwait in the "
        "early hours of Friday. Iran denied responsibility for the strike.")

STORIES = [
    ("MIDDLE EAST", "02:26 UTC", "smoke", "10 KILLED",
     "Hamas weighs reply after Israel kills 10 in Gaza",
     "Israel killed 10 people in Gaza; Hamas said it was weighing its response."),
    ("EUROPE", "27 NOV", "chart_down", "SINCE 1997",
     "UK net migration falls to lowest since 1997",
     "Net migration to Britain fell to its lowest since 1997, outside the pandemic."),
    ("EUROPE", "03:31 UTC", "tanker", "1 DEAD",
     "Diesel tanker capsizes off Ibiza; one dead",
     "A tanker with up to 7,000 tonnes of diesel capsized near Ibiza; one person died."),
    ("AMERICAS", "27 NOV", "storm", "500,000+ IN THE DARK",
     "Thanksgiving storm halts Macy's 100th parade",
     "A storm cut power to 500,000+ homes; about 80 million were travelling."),
    ("ASIA", "27 NOV", "missile", "MORE NUKES",
     "Kim vows more nukes, spurns Trump offer",
     "Kim Jong Un vowed to build more nuclear weapons after dismissing Trump's offer."),
    ("SPORT", "27 NOV", "chess", "GAME 3 · DRAW",
     "Gukesh-Sindarov draw in marathon Game 3",
     "Game 3 of the World Chess Championship ended in a marathon draw."),
    ("ASIA", "27 NOV", "refinery", "SEVERAL HURT",
     "Huge fire at Bangkok oil refinery; several hurt",
     "A large fire injured several people at a Bangkok refinery; Bangchak shut all units."),
    ("AFRICA", "27 NOV", "court", "REPORT SCRAPPED",
     "Ramaphosa wins bid to scrap impeachment report",
     "South Africa's president won a court bid to set aside the impeachment report."),
    ("AMERICAS", "27 NOV", "gdp", "4.3% GROWTH",
     "Trump calls GDP 'FAKE', demands probe",
     "Trump called for an inquiry after US growth was revised up to 4.3%."),
]

# ---------------------------------------------------------------- drawing
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 28  # side margin

# --- masthead
d.rectangle([MX, 22, W - MX, 26], fill=RULE)
d.text((W // 2, 34), "THE WORLD IN ONE DAY",
       font=font(SERIF, 26), fill=INK, anchor="ma")
d.text((W // 2, 66), "FRIDAY 27 NOVEMBER 2026",
       font=font(SERIF, 60), fill=INK, anchor="ma")
d.text((W // 2, 138),
       "10 STORIES  ·  6 REGIONS  ·  ALL FIRST REPORTED FRIDAY 27 NOVEMBER 2026",
       font=font(SANS_B, 16), fill=RED, anchor="ma")
d.rectangle([MX, 164, W - MX, 168], fill=INK)
d.rectangle([MX, 171, W - MX, 173], fill=INK)

# --- lead story panel
ly0, ly1 = 184, 372
d.rectangle([MX, ly0, W - MX, ly1], fill=SOFT, outline=RULE, width=1)
d.rectangle([MX, ly0, MX + 6, ly1], fill=RED)
# lead illustration: big skyline, large drone, orange burst
ix, iy = MX + 20, ly0 + 14
import math as _math
d.rectangle([ix, iy, ix + 240, iy + 160], fill=(226, 220, 205),
            outline=RULE, width=1)
for bx, bw, bh in [(8, 34, 62), (46, 26, 84), (76, 40, 56), (120, 30, 74),
                   (154, 36, 50), (194, 30, 66)]:
    d.rectangle([ix + bx, iy + 160 - bh, ix + bx + bw, iy + 160],
                fill=(70, 70, 78))
# orange burst, top right
cx, cy = ix + 196, iy + 34
for ang in range(0, 360, 30):
    a = _math.radians(ang)
    d.line([cx + 8 * _math.cos(a), cy + 8 * _math.sin(a),
            cx + 22 * _math.cos(a), cy + 22 * _math.sin(a)],
           fill=(230, 120, 20), width=4)
d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(230, 120, 20))
# large drone, upper left
dx, dy = ix + 62, iy + 44
d.ellipse([dx - 14, dy - 7, dx + 14, dy + 7], fill=INK)
for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
    d.line([dx, dy, dx + sx * 26, dy + sy * 15], fill=INK, width=3)
    d.line([dx + sx * 26 - 11, dy + sy * 15, dx + sx * 26 + 11, dy + sy * 15],
           fill=INK, width=3)
d.rectangle([ix + 84, iy + 130, ix + 156, iy + 152], fill=PAPER,
            outline=RULE, width=1)
d.text((ix + 120, iy + 141), "KUWAIT", font=font(SANS_B, 15),
       fill=INK, anchor="mm")
# lead text
tx = MX + 290
d.text((tx, ly0 + 16), "MIDDLE EAST  ·  LEAD STORY  ·  01:00-04:00 UTC",
       font=font(SANS_B, 15), fill=RED)
y = ly0 + 42
y = draw_wrapped(d, tx, y, wrap(d, LEAD[3], font(SANS_B, 29), W - MX - tx - 18),
                 font(SANS_B, 29), INK, 35)
y += 6
draw_wrapped(d, tx, y, wrap(d, LEAD[4], font(SANS, 17), W - MX - tx - 18),
             font(SANS, 17), (60, 55, 45), 23)

# --- 3x3 grid
gx0, gy0 = MX, 388
gap = 12
cw = (W - 2 * MX - 2 * gap) // 3
ch = 168
for i, (region, when, icon, kicker, head, summ) in enumerate(STORIES):
    r, c = divmod(i, 3)
    x0 = gx0 + c * (cw + gap)
    y0 = gy0 + r * (ch + gap)
    d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=SOFT, outline=RULE, width=1)
    d.rectangle([x0, y0, x0 + cw, y0 + 4], fill=tag_color(region))
    # icon box, top left
    ix, iy = x0 + 12, y0 + 14
    d.rectangle([ix, iy, ix + 58, iy + 58], fill=(232, 227, 212),
                outline=RULE, width=1)
    ICONS[icon](d, ix + 2, iy + 2, 54)
    # region + time, then the key-number kicker, right of the icon
    d.text((x0 + 82, y0 + 16), region, font=font(SANS_B, 13),
           fill=tag_color(region))
    d.text((x0 + cw - 12, y0 + 16), when, font=font(SANS_B, 13),
           fill=GREY, anchor="ra")
    d.text((x0 + 82, y0 + 40), kicker, font=font(SANS_B, 16),
           fill=tag_color(region))
    # headline, full width, 2 lines
    hy = y0 + 80
    hl = wrap(d, head, font(SANS_B, 17), cw - 24)
    hy = draw_wrapped(d, x0 + 12, hy, hl[:2], font(SANS_B, 17), INK, 21)
    # summary, full width, 2 lines
    sy = y0 + 126
    sl = wrap(d, summ, font(SANS, 13), cw - 24)
    draw_wrapped(d, x0 + 12, sy, sl[:2], font(SANS, 13), (60, 55, 45), 17)

# --- UTC timeline strip + footer
ty0 = 924
d.rectangle([MX, ty0, W - MX, ty0 + 2], fill=INK)
d.text((MX, ty0 + 12), "UTC TIMELINE",
       font=font(SANS_B, 14), fill=RED)
d.text((MX + 132, ty0 + 12),
       "01:00  Kuwait drone strike   ·   02:26  Gaza deaths   ·   03:31  Ibiza tanker capsizes",
       font=font(SANS, 15), fill=INK)
d.text((W // 2, 966),
       "Every event above was first reported on Friday 27 November 2026.",
       font=font(SERIF_R, 16), fill=INK, anchor="ma")
d.rectangle([MX, 996, W - MX, 1000], fill=RULE)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
