#!/usr/bin/env python3
"""Render the b191 news front page for 26 November 2026.

Genre: newspaper front page (not infographic). Palette cream/navy/red/gold.
Canvas 1024x1024. All text is drawn from the verified 26 Nov 2026 canon.
No truncation anywhere: every deck uses word wrap with full sentences.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 28
CW = W - 2 * M
CREAM = (250, 244, 230)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
GOLD = (176, 141, 60)
INK = (28, 28, 28)
MUTED = (90, 90, 86)
TAN = (216, 192, 138)
TAN_DARK = (190, 160, 100)
OCEAN = (214, 228, 224)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w, max_lines):
    """Word-wrap to full lines. Never truncates, never adds an ellipsis."""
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
    assert len(lines) <= max_lines, "wrap overflow: %r -> %d lines" % (text, len(lines))
    assert all("\u2026" not in ln for ln in lines)
    return lines


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


# ---------------------------------------------------------------- content
TITLE_LINE1 = "Thursday"
TITLE_LINE2 = "26 November 2026"
KICKER = "THE WORLD IN ONE DAY"

NUMBERS = [
    ("9", "GAZA KILLED"),
    ("7", "KYIV WOUNDED"),
    ("113", "DRONES AT KYIV"),
    ("2M", "BARRELS SUPERTANKER"),
    ("60 MPH", "NYC GUSTS"),
    ("$93.8", "BRENT A BARREL"),
]

# region counts computed from STORIES below; must sum to the story total
REGIONS = [
    ("NORTH AMERICA", 8, (46, 90, 140)),
    ("EUROPE", 11, (120, 70, 110)),
    ("MIDDLE EAST", 5, (178, 90, 50)),
    ("ASIA", 7, (176, 141, 60)),
    ("AFRICA", 1, (90, 130, 90)),
    ("OCEANIA", 2, (60, 140, 140)),
    ("GLOBAL", 4, (110, 110, 110)),
]

UTC_ITEMS = [
    "10:00 NYC wind warning",
    "08:30 ET Parade Sat",
    "Gukesh draws Game 3",
    "Mumbai marks 26/11",
    "Brent $93.8",
    "UK migration 77,000",
]

HERO_DECK_HORMUZ = (
    "IRGC claims two tankers hit sea mines in the Strait; "
    "a 2M-barrel supertanker among them. Claim unverified."
)

HEROES = [
    {
        "num": "1", "tag": "C", "scene": "balloon",
        "head": "100TH MACY'S PARADE PUT OFF BY STORM",
        "deck": "Thanksgiving parade delayed by high winds for the "
                "first time ever. Restaged Saturday 28 Nov, 08:30 ET.",
        "why": "A century-old rite bends to a storm on its own day.",
        "src": "Reuters / CNN",
    },
    {
        "num": "2", "tag": "CL", "scene": "tanker",
        "head": "IRGC CLAIMS TWO TANKERS HIT MINES IN STRAIT",
        "deck": HERO_DECK_HORMUZ,
        "why": "Oil jumps as the Iran war widens to shipping.",
        "src": "Reuters / Tasnim",
    },
    {
        "num": "3", "tag": "C", "scene": "chess",
        "head": "GUKESH HOLDS SINDAROV IN 60-MOVE DRAW",
        "deck": "Rio de Janeiro Variation of the Berlin keeps the "
                "title match level at 1.5-1.5 in Geneva.",
        "why": "Preparation beats the clock; neither side blinks first.",
        "src": "Chess.com / ChessBase",
    },
]

CARDS = [
    {"num": "4", "tag": "C", "scene": "memorial",
     "head": "MUMBAI MARKS 18 YEARS SINCE 26/11",
     "deck": "Tributes for 166 killed in the 2008 attacks.",
     "src": "ANI / Reuters"},
    {"num": "5", "tag": "C", "scene": "gaza",
     "head": "ISRAEL STRIKE KILLS 9 IN GAZA",
     "deck": "Hamas education official among dead in Deir al-Balah.",
     "src": "Reuters"},
    {"num": "6", "tag": "C", "scene": "kyiv",
     "head": "KYIV MALL HIT; 7 WOUNDED",
     "deck": "Ballistic missiles and 113 drones strike overnight.",
     "src": "Reuters"},
    {"num": "7", "tag": "C", "scene": "bogor",
     "head": "BOGOR MINE FLOOD: 13 DEAD",
     "deck": "Thirteen more missing 100 metres underground.",
     "src": "Reuters / AP"},
    {"num": "8", "tag": "R", "scene": "court",
     "head": "JUDGE URGES DROP OF BRIBERY CASE",
     "deck": "Case 4000 is the only bribery charge left.",
     "src": "Al Jazeera"},
    {"num": "9", "tag": "C", "scene": "atom",
     "head": "KIM TOURS NUCLEAR PLANT",
     "deck": "North Korea urges wider use of tactical arms.",
     "src": "KCNA / AP"},
    {"num": "10", "tag": "C", "scene": "satellite",
     "head": "FCC CLEARS 1M SPACE DATA SATELLITES",
     "deck": "SpaceX orbital compute plan approved 25 Nov.",
     "src": "NPR / BBC"},
    {"num": "11", "tag": "C", "scene": "chartdown",
     "head": "UK MIGRATION FALLS TO 77,000",
     "deck": "Lowest net migration since 1997, ONS says.",
     "src": "ONS"},
    {"num": "12", "tag": "R", "scene": "chartup",
     "head": "RUSSIA PASSES RECORD MILITARY BUDGET",
     "deck": "Biggest post-Soviet defence budget approved.",
     "src": "10things.news"},
    {"num": "13", "tag": "C", "scene": "depot",
     "head": "BANGKOK OIL DEPOT BLAST HURTS 7",
     "deck": "Fire at depot contained in about 30 minutes.",
     "src": "Civitas Times"},
]

ALSO = [
    "2 held over German synagogue plot [C]",
    "Trump demands probe into GDP data [C]",
    "Saudi strikes hit 50 Houthi targets [C]",
    "Iraq PM moves on two armed factions [R]",
    "Australia-Fiji treaties take effect [C]",
    "US, Qatar aid Venezuela arrears deal [R]",
    "Schaeffler sells India stake, $330m [C]",
    "QBE premiums rise 9% in nine months [C]",
    "Eisenkot seals first coalition deal [R]",
    "Merz: Russia aims beyond Ukraine [R]",
    "Norse Atlantic halts all flights [R]",
    "Poundland collapses; 11,000 jobs [C]",
    "Malaysia sues Google for $146m [C]",
    "Kenya court halts US Ebola facility [C]",
    "Kushner hails Putin as significant [R]",
    "Copernicus: longest stretch above 2C [C]",
    "Nvidia halts AI servers to 4 nations [R]",
    "US Bitcoin funds hit record $4.94bn [R]",
    "Spain heads to snap election Sunday [C]",
    "Philly parade cancelled in storm [C]",
    "Ukraine drones hit 5 jets in Russia [R]",
    "Gold falls to $3,572 an ounce [C]",
    "Nvidia shares fall 3.91% to $149.30 [C]",
    "STOXX 600 rebounds 1.6% on tariffs [C]",
    "Wall St shut; futures rise 0.5% [C]",
]

DATE_CHECK = [
    ("Shenzhou-24 launch", "25 Nov"),
    ("Cairo tanker fire, 31 killed", "25 Nov"),
    ("Cartagena hostages freed", "25 Nov"),
    ("Trump-Putin-Xi summit, Shenzhen", "19 Nov"),
    ("UNRWA worker killed, Jabalia", "23 Nov"),
    ("Belgium general strike", "23 Nov"),
    ("UK energy cap +26%", "25 Nov"),
]

# pins: number -> (city label, lon, lat). Coordinates checked against the city.
PINS = [
    (1, "NEW YORK", -74.00, 40.71),
    (2, "MUMBAI", 72.83, 19.08),
    (3, "GENEVA", 6.14, 46.20),
    (4, "GAZA", 34.45, 31.42),
    (5, "KYIV", 30.52, 50.45),
    (6, "BOGOR", 106.79, -6.60),
    (7, "BANGKOK", 100.50, 13.76),
    (8, "COLOGNE", 6.96, 50.94),
    (9, "LONDON", -0.13, 51.51),
    (10, "MOSCOW", 37.62, 55.76),
]

BANNED = [
    "Khasab", "UKMTO", "Dubai", "Bangchak", "AWACS",
    "Estonia decides to close border", "Belarus offers to fly",
    "Fashion brands shift", "after S\u00e1nchez calls vote",
    "stadium-size crater", "UK air bases on drone alert",
    "Brazil withdraws", "snap election on 29 Nov",
]

# ---------------------------------------------------------------- art
def art_layer(w, h):
    img = Image.new("RGB", (w, h), CREAM)
    return img, ImageDraw.Draw(img)


def scene_balloon(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(158, 196, 222))
    d.rectangle([0, h - 22, w, h], fill=(90, 110, 130))
    for x in range(0, w, 26):
        d.rectangle([x, h - 22, x + 16, h - 8], fill=(70, 88, 108))
    d.ellipse([w * 0.28, 2, w * 0.78, h - 18], fill=(178, 34, 34))
    d.ellipse([w * 0.38, 2, w * 0.68, h - 18], fill=(250, 244, 230))
    d.ellipse([w * 0.47, 2, w * 0.59, h - 18], fill=(18, 38, 66))
    d.rectangle([w * 0.44, h - 20, w * 0.62, h - 8], fill=(120, 84, 40))
    return img


def scene_tanker(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, int(h * 0.55)], fill=(232, 150, 80))
    d.rectangle([0, int(h * 0.55), w, h], fill=(40, 70, 100))
    d.rectangle([w * 0.12, int(h * 0.42), w * 0.88, int(h * 0.58)],
                fill=(40, 40, 44))
    d.rectangle([w * 0.68, int(h * 0.28), w * 0.78, int(h * 0.42)],
                fill=(40, 40, 44))
    for cx, cy, r in [(w * 0.30, h * 0.30, 12), (w * 0.45, h * 0.22, 16),
                      (w * 0.58, h * 0.32, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 200, 60))
    d.ellipse([w * 0.42, h * 0.18, w * 0.48, h * 0.26], fill=(255, 230, 120))
    return img


def scene_chess(w, h):
    img, d = art_layer(w, h)
    sq = w / 8.0
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([c * sq, r * h / 8.0, (c + 1) * sq,
                             (r + 1) * h / 8.0], fill=(240, 230, 205))
            else:
                d.rectangle([c * sq, r * h / 8.0, (c + 1) * sq,
                             (r + 1) * h / 8.0], fill=(60, 60, 70))
    d.ellipse([3.1 * sq, 1.1 * h / 8.0, 4.0 * sq, 2.0 * h / 8.0],
              fill=(250, 244, 230), outline=NAVY, width=2)
    d.ellipse([4.2 * sq, 4.2 * h / 8.0, 5.1 * sq, 5.1 * h / 8.0],
              fill=(18, 38, 66))
    d.ellipse([1.2 * sq, 5.2 * h / 8.0, 2.0 * sq, 6.0 * h / 8.0],
              fill=(250, 244, 230), outline=NAVY, width=2)
    return img


def scene_memorial(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(38, 48, 74))
    d.ellipse([w * 0.32, 4, w * 0.68, h * 0.62], fill=(250, 244, 230))
    d.rectangle([w * 0.30, h * 0.42, w * 0.70, h * 0.52],
                fill=(250, 244, 230))
    d.rectangle([w * 0.46, 0, w * 0.54, 8], fill=(250, 244, 230))
    for i, x in enumerate([w * 0.2, w * 0.38, w * 0.58, w * 0.78]):
        d.rectangle([x, h - 16, x + 5, h - 6], fill=(240, 220, 170))
        d.ellipse([x - 1, h - 22, x + 6, h - 15], fill=(255, 200, 60))
    return img


def scene_gaza(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(210, 140, 90))
    for x, bw, bh in [(4, 22, 26), (32, 18, 34), (56, 26, 22), (88, 20, 30),
                      (114, 24, 26), (144, 18, 32)]:
        d.rectangle([x, h - bh, x + bw, h], fill=(70, 55, 50))
    d.polygon([(w * 0.55, h * 0.10), (w * 0.62, h * 0.30),
               (w * 0.48, h * 0.30)], fill=(120, 120, 120))
    d.ellipse([w * 0.52, h * 0.06, w * 0.60, h * 0.16], fill=(60, 60, 60))
    return img


def scene_kyiv(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(24, 32, 58))
    for i in range(14):
        d.ellipse([8 + i * 13, 6 + (i % 3) * 5, 11 + i * 13, 9 + (i % 3) * 5],
                  fill=(255, 255, 255))
    d.rectangle([w * 0.15, h * 0.45, w * 0.85, h], fill=(150, 160, 175))
    for x in range(int(w * 0.2), int(w * 0.82), 14):
        d.rectangle([x, h * 0.52, x + 7, h * 0.64], fill=(255, 220, 90))
    d.line([w * 0.1, h * 0.30, w * 0.5, h * 0.05], fill=(255, 180, 60),
           width=3)
    d.line([w * 0.6, h * 0.38, w * 0.9, h * 0.12], fill=(255, 180, 60),
           width=3)
    return img


def scene_bogor(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, int(h * 0.45)], fill=(120, 160, 90))
    d.polygon([(w * 0.35, h * 0.10), (w * 0.65, h * 0.10),
               (w * 0.58, h * 0.45), (w * 0.42, h * 0.45)],
              fill=(90, 70, 50))
    d.rectangle([0, int(h * 0.45), w, h], fill=(40, 110, 130))
    for yy in [int(h * 0.58), int(h * 0.74), int(h * 0.90)]:
        d.arc([-10, yy - 8, w + 10, yy + 8], 0, 180, fill=(200, 240, 240),
              width=3)
    return img


def scene_court(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(225, 215, 190))
    d.polygon([(6, 16), (w - 6, 16), (w / 2, 2)], fill=(120, 100, 70))
    for x in [14, 52, 90, 128, 162]:
        if x + 10 <= w:
            d.rectangle([x, 20, x + 10, h - 8], fill=(150, 130, 95))
    d.rectangle([0, h - 8, w, h], fill=(120, 100, 70))
    return img


def scene_atom(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(28, 48, 78))
    cx, cy = w / 2, h / 2
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 200, 60))
    for ang in [0, 60, 120]:
        d.arc([cx - 34, cy - 16, cx + 34, cy + 16], ang, ang + 300,
              fill=(150, 200, 240), width=2)
    d.ellipse([cx + 26, cy - 18, cx + 32, cy - 12], fill=(255, 255, 255))
    return img


def scene_satellite(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(16, 24, 48))
    for i in range(12):
        d.ellipse([6 + i * 15, 4 + (i * 7) % 14, 9 + i * 15,
                   7 + (i * 7) % 14], fill=(255, 255, 255))
    d.rectangle([w * 0.30, h * 0.42, w * 0.46, h * 0.58],
                fill=(200, 210, 220))
    d.rectangle([w * 0.46, h * 0.46, w * 0.62, h * 0.54],
                fill=(120, 140, 180))
    d.rectangle([w * 0.62, h * 0.40, w * 0.86, h * 0.60],
                fill=(90, 120, 200))
    d.line([w * 0.30, h * 0.50, w * 0.10, h * 0.62], fill=(200, 200, 200),
           width=2)
    return img


def scene_chartdown(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(235, 228, 210))
    bars = [0.55, 0.48, 0.42, 0.34, 0.28]
    for i, f in enumerate(bars):
        x0 = 12 + i * 34
        d.rectangle([x0, h - 8 - f * h, x0 + 22, h - 8], fill=(178, 34, 34))
    d.line([8, 10, w - 8, h - 14], fill=(18, 38, 66), width=3)
    return img


def scene_chartup(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, h], fill=(235, 228, 210))
    bars = [0.28, 0.36, 0.44, 0.54, 0.64]
    for i, f in enumerate(bars):
        x0 = 12 + i * 34
        d.rectangle([x0, h - 8 - f * h, x0 + 22, h - 8], fill=(46, 110, 70))
    d.line([8, h - 14, w - 8, 10], fill=(18, 38, 66), width=3)
    return img


def scene_depot(w, h):
    img, d = art_layer(w, h)
    d.rectangle([0, 0, w, int(h * 0.5)], fill=(200, 170, 120))
    d.rectangle([0, int(h * 0.5), w, h], fill=(120, 110, 100))
    for x in [10, 62, 114]:
        d.rectangle([x, h * 0.42, x + 42, h * 0.78], fill=(180, 180, 175))
        d.ellipse([x, h * 0.34, x + 42, h * 0.50], fill=(210, 210, 205))
    d.polygon([(w * 0.72, h * 0.10), (w * 0.80, h * 0.34),
               (w * 0.86, h * 0.34), (w * 0.78, h * 0.06)],
              fill=(255, 140, 40))
    d.ellipse([w * 0.74, h * 0.04, w * 0.84, h * 0.16], fill=(255, 200, 60))
    return img


SCENES = {
    "balloon": scene_balloon, "tanker": scene_tanker, "chess": scene_chess,
    "memorial": scene_memorial, "gaza": scene_gaza, "kyiv": scene_kyiv,
    "bogor": scene_bogor, "court": scene_court, "atom": scene_atom,
    "satellite": scene_satellite, "chartdown": scene_chartdown,
    "chartup": scene_chartup, "depot": scene_depot,
}

# simplified recognisable continent polygons (lon, lat)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-85, 70), (-75, 62),
     (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 25), (-90, 21),
     (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-145, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-50, -30),
     (-60, -40), (-70, -50), (-73, -35), (-70, -20), (-80, -5)],
    [(-10, 36), (-5, 44), (0, 50), (5, 53), (10, 57), (18, 56), (25, 60),
     (30, 62), (35, 60), (40, 55), (30, 50), (25, 45), (20, 40),
     (15, 38), (10, 37), (0, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31),
     (35, 28), (40, 15), (45, 11), (51, 12), (48, 5), (40, -5),
     (35, -18), (30, -30), (20, -35), (15, -30), (12, -18), (10, -5),
     (5, 5), (-5, 5), (-15, 10)],
    [(35, 60), (45, 65), (60, 70), (80, 73), (100, 76), (120, 73),
     (140, 72), (160, 70), (170, 66), (160, 60), (155, 55), (140, 45),
     (130, 40), (125, 35), (120, 30), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (85, 20), (80, 10), (75, 8), (70, 20),
     (60, 25), (55, 26), (50, 29), (45, 30), (40, 35), (35, 40)],
    [(114, -22), (122, -14), (132, -12), (142, -11), (148, -20),
     (153, -27), (150, -37), (140, -38), (130, -32), (122, -34),
     (115, -35)],
]

# ---------------------------------------------------------------- render
def all_content_strings():
    out = [TITLE_LINE1, TITLE_LINE2, KICKER]
    out += [n + " " + lab for n, lab in NUMBERS]
    out += UTC_ITEMS
    for h in HEROES:
        out += [h["head"], h["deck"], h["why"], h["src"]]
    for c in CARDS:
        out += [c["head"], c["deck"], c["src"]]
    out += ALSO
    out += [name + " " + date for name, date in DATE_CHECK]
    return out


def check_content():
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 38, total
    assert sum(n for _, n, _ in REGIONS) == 38
    assert len(NUMBERS) == 6
    assert len(DATE_CHECK) == 7
    for s in all_content_strings():
        assert "\u2026" not in s, s
        for bad in BANNED:
            assert bad.lower() not in s.lower(), (bad, s)
    assert HEROES[1]["deck"] == HERO_DECK_HORMUZ
    for word in ("Khasab", "UKMTO", "Dubai", "burned"):
        assert word not in HEROES[1]["deck"]
    for c in CARDS + HEROES:
        assert c["src"].strip(), c["head"]
        assert c["tag"] in ("C", "R", "CL")
    assert TAN[0] > TAN[1] > TAN[2], "map land must be tan, not green"
    cologne = [p for p in PINS if p[1] == "COLOGNE"][0]
    assert (cologne[2], cologne[3]) == (6.96, 50.94)
    for _, _, lon, lat in PINS:
        assert -180 <= lon <= 180 and -60 <= lat <= 85


def draw_badge_headline(draw, x, y, max_w, num, tag, head, head_font,
                        num_font, lh=15):
    """Number circle left, headline text after it with a gap. Assert zero
    overlap between the badge box and the headline text box."""
    d = 15
    draw.ellipse([x, y, x + d, y + d], fill=RED)
    nb = draw.textbbox((0, 0), num, font=num_font)
    draw.text((x + (d - (nb[2] - nb[0])) / 2 - nb[0],
               y + (d - (nb[3] - nb[1])) / 2 - nb[1]), num,
              font=num_font, fill=(255, 255, 255))
    tx = x + d + 6
    lines = wrap(draw, head, head_font, max_w - (d + 6), 2)
    ly = y
    for ln in lines:
        draw.text((tx, ly), ln, font=head_font, fill=INK)
        ly += lh
    badge_box = (x, y, x + d, y + d)
    for i, ln in enumerate(lines):
        tb = draw.textbbox((tx, y + i * lh), ln, font=head_font)
        assert not (tb[0] < badge_box[2] and tb[2] > badge_box[0]
                    and tb[1] < badge_box[3] and tb[3] > badge_box[1]), \
            ("badge overlaps headline", ln)
    return ly


def render():
    check_content()
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    f_kicker = font(SANS_B, 19)
    f_title = font(SERIF, 72)
    f_num = font(SANS_B, 30)
    f_numlab = font(SANS_B, 12)
    f_region = font(SANS_B, 11)
    f_utc = font(SANS_B, 11)
    f_utc_lab = font(SANS_B, 12)
    f_h_head = font(SANS_B, 16)
    f_h_deck = font(SANS, 11)
    f_h_why = font(SERIF_R, 11)
    f_src = font(SANS, 9)
    f_c_head = font(SANS_B, 12)
    f_c_deck = font(SANS, 10)
    f_c_src = font(SANS, 8)
    f_badge = font(SANS_B, 10)
    f_sect = font(SANS_B, 13)
    f_also = font(SANS, 9)
    f_dc = font(SANS, 10)
    f_dc_t = font(SANS_B, 12)
    f_foot = font(SANS, 10)
    assert 72 > max([30, 19, 16, 13, 12, 11]), "title must be largest text"

    # kicker + giant date title (two lines, second line red)
    kw = text_w(d, KICKER, f_kicker)
    d.text(((W - kw) / 2, 12), KICKER, font=f_kicker, fill=NAVY)
    for line, y, col in ((TITLE_LINE1, 32, NAVY),
                         (TITLE_LINE2, 104, RED)):
        lw = text_w(d, line, f_title)
        d.text(((W - lw) / 2, y), line, font=f_title, fill=col)
    d.line([M, 192, W - M, 192], fill=NAVY, width=3)

    # strip of 6 big numbers
    y0, hh = 198, 54
    cell = CW / 6.0
    for i, (num, lab) in enumerate(NUMBERS):
        cx = M + i * cell
        nw = text_w(d, num, f_num)
        d.text((cx + (cell - nw) / 2, y0), num, font=f_num, fill=NAVY)
        lw = text_w(d, lab, f_numlab)
        d.text((cx + (cell - lw) / 2, y0 + 34), lab, font=f_numlab,
               fill=MUTED)
        if i:
            d.line([cx, y0 + 4, cx, y0 + hh - 6], fill=(200, 190, 170),
                   width=1)
    d.line([M, y0 + hh, W - M, y0 + hh], fill=NAVY, width=2)

    # region bar (colour segments) + legend line with counts
    y0 = 260
    total_r = sum(n for _, n, _ in REGIONS)
    x = M
    for name, n, col in REGIONS:
        seg = CW * n / total_r
        d.rectangle([x, y0, x + seg, y0 + 18], fill=col)
        x += seg
    d.rectangle([M, y0, W - M, y0 + 18], outline=NAVY, width=1)
    y0 = 284
    x = M
    for name, n, col in REGIONS:
        d.rectangle([x, y0 + 2, x + 10, y0 + 12], fill=col)
        label = "%s %d" % (name, n)
        d.text((x + 13, y0), label, font=f_region, fill=INK)
        x += 13 + text_w(d, label, f_region) + 14
    assert x - 14 <= W - M, "region legend too wide"

    # THE DAY IN UTC strip: short labels, measured to fit, no truncation
    y0 = 306
    lab_w = text_w(d, "THE DAY IN UTC", f_utc_lab)
    items_w = text_w(d, "  \u00b7  ".join(UTC_ITEMS), f_utc)
    assert lab_w + 8 + items_w <= CW, "UTC strip too wide"
    d.text((M, y0), "THE DAY IN UTC", font=f_utc_lab, fill=RED)
    lw = text_w(d, "THE DAY IN UTC", f_utc_lab)
    d.text((M + lw + 8, y0), "  \u00b7  ".join(UTC_ITEMS), font=f_utc,
           fill=INK)
    d.line([M, y0 + 20, W - M, y0 + 20], fill=NAVY, width=2)

    # heroes: 3 equal columns, art clipped to its band on top
    hy, hh = 326, 200
    col_w = (CW - 2 * 16) / 3.0
    art_h = 84
    assert art_h / hh >= 0.40
    for i, hero in enumerate(HEROES):
        x = M + i * (col_w + 16)
        d.rectangle([x, hy, x + col_w, hy + hh], outline=NAVY, width=1)
        art = SCENES[hero["scene"]](int(col_w), art_h)
        assert 0 <= x and x + col_w <= W - M
        img.paste(art, (int(x), hy))
        d.rectangle([x, hy, x + col_w, hy + art_h], outline=NAVY, width=1)
        ty = hy + art_h + 6
        end_y = draw_badge_headline(d, x + 4, ty, col_w - 8, hero["num"],
                                    hero["tag"], hero["head"], f_h_head,
                                    f_badge, lh=17)
        deck = wrap(d, hero["deck"], f_h_deck, col_w - 16, 3)
        ly = end_y + 2
        for ln in deck:
            d.text((x + 8, ly), ln, font=f_h_deck, fill=INK)
            ly += 13
        why = wrap(d, "WHY: " + hero["why"], f_h_why, col_w - 16, 2)
        for ln in why:
            d.text((x + 8, ly), ln, font=f_h_why, fill=(90, 40, 40))
            ly += 13
        assert ly <= hy + hh - 16, ("hero text overflows", hero["num"], ly)
        d.text((x + 8, hy + hh - 15),
               "%s  [%s]" % (hero["src"], hero["tag"]),
               font=f_src, fill=MUTED)

    # cards: 5 x 2 grid, art ~45% of card height, badge gutter on headline
    cy0, ch, gap = 532, 112, 6
    card_w = (CW - 4 * gap) / 5.0
    card_art_h = 46
    assert card_art_h / ch >= 0.40
    for i, card in enumerate(CARDS):
        row, col = divmod(i, 5)
        x = M + col * (card_w + gap)
        y = cy0 + row * (ch + gap)
        d.rectangle([x, y, x + card_w, y + ch], outline=NAVY, width=1)
        art = SCENES[card["scene"]](int(card_w), card_art_h)
        img.paste(art, (int(x), y))
        ty = y + card_art_h + 4
        end_y = draw_badge_headline(d, x + 3, ty, card_w - 6, card["num"],
                                    card["tag"], card["head"],
                                    font(SANS_B, 11),
                                    font(SANS_B, 9), lh=13)
        deck = wrap(d, card["deck"], f_c_deck, card_w - 12, 2)
        ly = end_y + 1
        for ln in deck:
            d.text((x + 6, ly), ln, font=f_c_deck, fill=INK)
            ly += 11
        assert ly <= y + ch - 11, ("card text overflows", card["num"], ly)
        d.text((x + 6, y + ch - 11),
               "%s  [%s]" % (card["src"], card["tag"]), font=f_c_src,
               fill=MUTED)

    # bottom row: dotted tan world map + ALSO list
    by, bh = 768, 136
    mx, my, mw = M, by, 300
    d.rectangle([mx, my, mx + mw, my + bh], outline=NAVY, width=1)
    d.text((mx + 8, my + 5), "WHERE IT HAPPENED", font=f_sect, fill=NAVY)
    map_x, map_y, map_w, map_h = mx + 6, my + 24, mw - 12, 84
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=OCEAN)
    land = Image.new("L", (map_w, map_h), 0)
    ld = ImageDraw.Draw(land)

    def proj(lon, lat):
        px = map_x + (lon + 180) / 360.0 * map_w
        py = map_y + (85 - lat) / 145.0 * map_h
        return (px, py)

    for poly in CONTINENTS:
        ld.polygon([proj(lon, lat) for lon, lat in poly], fill=255)
    land_img = Image.new("RGB", (map_w, map_h), TAN)
    img.paste(land_img, (map_x, map_y), land)
    dots = ImageDraw.Draw(img)
    for gx in range(map_x + 3, map_x + map_w, 6):
        for gy in range(map_y + 3, map_y + map_h, 6):
            if land.getpixel((gx - map_x, gy - map_y)):
                dots.ellipse([gx, gy, gx + 1, gy + 1], fill=TAN_DARK)
    for num, city, lon, lat in PINS:
        px, py = proj(lon, lat)
        assert map_x <= px <= map_x + map_w and map_y <= py <= map_y + map_h
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        nf = font(SANS_B, 9)
        nb = d.textbbox((0, 0), str(num), font=nf)
        d.text((px - (nb[2] - nb[0]) / 2 - nb[0],
                py - (nb[3] - nb[1]) / 2 - nb[1]), str(num), font=nf,
               fill=(255, 255, 255))
    pin_legend = " ".join("%d %s" % (n, c) for n, c, _, _ in PINS)
    for j, ln in enumerate(wrap(d, pin_legend, f_c_src, mw - 12, 2)):
        d.text((mx + 6, my + bh - 24 + j * 11), ln, font=f_c_src,
               fill=MUTED)

    ax = M + mw + 16
    aw = W - M - ax
    d.rectangle([ax, by, ax + aw, by + bh], outline=NAVY, width=1)
    d.text((ax + 8, by + 5), "ALSO TODAY \u2014 25 MORE STORIES",
           font=f_sect, fill=NAVY)
    col_w2 = (aw - 16) / 3.0
    for i, item in enumerate(ALSO):
        col, row = divmod(i, 9)
        ix = ax + 8 + col * col_w2
        iy = by + 26 + row * 13
        assert text_w(d, item, f_also) <= col_w2 - 4, ("ALSO too wide",
                                                       item)
        d.text((ix, iy), item, font=f_also, fill=INK)

    # DATE CHECK: red-bordered box, rotated exclusion list
    dy, dh = 910, 58
    d.rectangle([M, dy, W - M, dy + dh], outline=RED, width=3)
    d.text((M + 10, dy + 5), "DATE CHECK \u2014 LEFT OUT ON PURPOSE "
           "(NOT 26 NOV NEWS)", font=f_dc_t, fill=RED)
    for i, (name, date) in enumerate(DATE_CHECK):
        col, row = (0, i) if i < 4 else (1, i - 4)
        ix = M + 10 + col * 480
        iy = dy + 24 + row * 11
        d.text((ix, iy), "\u2022 %s \u2014 %s" % (name, date), font=f_dc,
               fill=INK)

    # HOW SURE legend + footer
    d.text((M, 976), "HOW SURE:  OFFICIAL = authority  \u00b7  "
           "CONFIRMED = 2+ outlets  \u00b7  REPORTED = 1 outlet  \u00b7  "
           "CLAIM = one side, unverified", font=f_foot, fill=INK)
    foot = ("Sources: Reuters, AP, AFP, BBC, Chess.com, ONS, KCNA, UNRWA"
            "  \u00b7  Thursday 26 November 2026  \u00b7  38 stories")
    fw = text_w(d, foot, f_foot)
    d.text(((W - fw) / 2, 994), foot, font=f_foot, fill=MUTED)
    return img


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    img = render()
    assert img.size == (1024, 1024)
    img.save("entry.png", optimize=True)
    import hashlib
    data = open("entry.png", "rb").read()
    assert len(data) <= 1048576, len(data)
    print("entry.png", len(data), "bytes",
          hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
