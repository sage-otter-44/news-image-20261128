#!/usr/bin/env python3
"""Draw the news-image-20261128 entry: a 1024x1024 broadsheet of 28 Nov 2026 world news.

All 50 stories were verified against reporting dated Saturday 28 November 2026
(see research notes in ../news-image-20261128-research/). The program that ships
(main.py) only copies the rendered entry.png; this script is the build source.
Run: python3 draw_news_image.py  ->  entry.png (1024x1024, <= 1 MiB)
"""
import json
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
ENTRY = "/home/hatch/workspace/makefun/news-image-20261128-entry/entry.png"
GEOJSON = "/home/hatch/workspace/makefun/news-image-20261128-research/ne_land.geojson"

# ---- palette: newsprint ----
PAPER = (247, 243, 232)
INK = (26, 26, 26)
MUTED = (90, 84, 70)
RED = (176, 30, 36)
NAVY = (31, 58, 95)
GOLD = (184, 134, 11)
OCEAN = (199, 216, 230)
LAND = (217, 207, 168)
LAND_EDGE = (138, 122, 82)
RULE = (26, 26, 26)
FIELD_COLORS = {  # medium-item field dots
    "politics": (176, 30, 36), "tech": (31, 90, 160), "markets": (34, 120, 60),
    "sport": (210, 110, 20), "science": (110, 60, 140), "culture": (190, 60, 120),
    "world": (90, 84, 70),
}

F_DIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(F_DIR + name, size)

F_TITLE = font("DejaVuSerif-Bold.ttf", 42)
F_TITLE_SM = font("DejaVuSerif-Bold.ttf", 20)
F_MAST_SUB = font("DejaVuSans-Bold.ttf", 13)
F_TL_TIME = font("DejaVuSans-Bold.ttf", 13)
F_TL_TXT = font("DejaVuSans.ttf", 10)
F_BIG_H = font("DejaVuSerif-Bold.ttf", 17)
F_BIG_T = font("DejaVuSans.ttf", 11)
F_CHIP = font("DejaVuSans-Bold.ttf", 9)
F_SRC = font("DejaVuSans.ttf", 9)
F_MED_N = font("DejaVuSans-Bold.ttf", 13)
F_MED_H = font("DejaVuSans-Bold.ttf", 12)
F_MED_S = font("DejaVuSans.ttf", 9)
F_MAP_T = font("DejaVuSans-Bold.ttf", 12)
F_PIN = font("DejaVuSans-Bold.ttf", 10)
F_LEG = font("DejaVuSans.ttf", 10)
F_LIST = font("DejaVuSans.ttf", 11)
F_LIST_N = font("DejaVuSans-Bold.ttf", 11)
F_DC_T = font("DejaVuSans-Bold.ttf", 11)
F_DC = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 9)

def wrap(draw, text, f, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def trunc(draw, text, f, width):
    if draw.textlength(text, font=f) <= width:
        return text
    while text and draw.textlength(text + "…", font=f) > width:
        text = text[:-1]
    return text + "…"

# ---- the 50 stories (all verified 28 Nov 2026) ----
BIG = [
    ("US BLOCKADE ON IRAN TIGHTENS",
     "US forces disable another ship breaching the naval blockade of Iranian ports.",
     "CONFIRMED", "AP", "sea"),
    ("ZELENSKYY: PRESS PUTIN HARDER",
     "Zelenskyy rebukes Trump over \u2018friend\u2019 Putin remark; urges harder US pressure.",
     "CONFIRMED", "AP / Guardian", "dome"),
    ("RIEMANN \u2018PROVED\u2019 BY AI?",
     "Alp\u00f6ge: he and Claude proved Riemann in 17m lines of Lean code.",
     "CLAIM", "AIBriefs", "math"),
    ("BLACK FRIDAY: $13.1BN ONLINE",
     "US online Black Friday sales hit $13.1bn, Adobe data shows.",
     "CONFIRMED", "Reuters", "shop"),
]

MEDIUM = [
    (5, "Kyiv's laser downs a Russian drone \u2014 a first", "Independent", "politics"),
    (6, "Ukraine hits Russian ship off Libya", "Reuters", "politics"),
    (7, "Israeli strike kills two MSF staff in Gaza", "Wash. Post", "world"),
    (8, "Taiwan votes: DPP best in a decade", "Guardian", "politics"),
    (9, "OpenAI ships GPT-6.2 Astra and Sol", "AIBriefs", "tech"),
    (10, "Gemini 4 Neon sets Day-1 usage record", "AIBriefs", "tech"),
    (11, "Amazon buys AI firm Decart for $7.5bn", "AP", "tech"),
    (12, "Long March 6A lofts Yaogan 50-04", "SpaceNexus", "science"),
    (13, "Leeds 3\u20130 Coventry: Longstaff double", "Leeds Utd", "sport"),
    (14, "NBA: Heat edge Knicks 108\u2013105 in Cup play", "ESPN", "sport"),
    (15, "El Ni\u00f1o deluges flood Peru and Ecuador", "Al Jazeera", "world"),
    (16, "Macy's 100th parade marches, a day late", "AP", "culture"),
]

LIST = [
    (17, "Israel unity-government talks stall", "Al Jazeera"),
    (18, "Kyiv wants Kushner replaced in US-led peace talks", "Politico"),
    (19, "Ukraine hits Russian drone base in Berdiansk", "Ukrainska Pravda"),
    (20, "Ukraine's deep strikes grow in scale and scope", "NYT"),
    (21, "Gaza war grinds on; clinic-killing claims disputed", "plain.news"),
    (22, "Spain votes tomorrow; PP leads polls, may need Vox", "Guardian"),
    (23, "Albania: violence at student-led anti-government protest", "Yahoo"),
    (24, "Myanmar: three airstrikes in three days leave scores dead", "AFP"),
    (25, "US stocks slide into a correction", "Motley Fool"),
    (26, "Google launches Gemini 4 Hydrogen for coding", "AIBriefs"),
    (27, "Inkling 2 Mini tops HF trending at 79.2% SWE-bench", "AIBriefs"),
    (28, "OpenAI chief scientist pitches perplexity as AI speed limit", "AIBriefs"),
    (29, "Drones \u2018swarmed\u2019 US base at RAF Lakenheath in November", "Guardian"),
    (30, "US military repelled drones at UK airbase, FT reports", "CNBC"),
    (31, "UK police watch far-right group posing as security guards", "Guardian"),
    (32, "Pharmacies offer child flu jabs for first time after surge", "Sky"),
    (33, "UK pensions department hit by cyberattack", "Reuters"),
    (34, "Rayner summons housebuilders over cladding", "Sky"),
    (35, "HMV saviour Putman plots bid for TG Jones", "Sky"),
    (36, "NASA rolls toward Northrop Grumman CRS-25 launch", "NASA"),
    (37, "Deepest explosive eruption found in Pacific trench", "Japan Times"),
    (38, "Rivalry Week: Michigan at No. 21 Ohio State, noon ET", "FOX"),
    (39, "NBA: Hawks 87\u201386 Celtics; 76ers 111\u201387 Pacers; Raptors 124\u2013100 Nets", "ESPN"),
    (40, "CNN poll: what Democratic voters want from Congress", "CNN"),
    (41, "Trump sticks to agenda after midterm rebuke", "USNews"),
    (42, "AI and concentrated tech power pose \u2018hostage-like\u2019 risks", "plain.news"),
    (43, "Black Friday isn't dead, but different as AI and online grow", "Forbes"),
    (44, "Best Black Friday weekend sales live", "USA Today"),
    (45, "Oregon visits Washington in rivalry finale", "NBC"),
    (46, "Minnesota\u2013Wisconsin battle for the Axe", "NBC"),
    (47, "India's cities log poor air quality readings", "NDTV Profit"),
    (48, "Latin America defence monitor: the week in review", "Rio Times"),
    (49, "Texas at Texas A&M renews rivalry on Saturday", "ESPN"),
    (50, "Africa Today: Saturday's top headlines across the continent", "AfricaFrontPage"),
]

TIMELINE = [
    ("08:00", "Taiwan votes; DPP set for best result in a decade"),
    ("09:37", "Ukraine strikes Russian ship off Libya"),
    ("13:30", "Macy's 100th parade steps off in New York"),
    ("15:00", "Leeds v Coventry kick off at Elland Road"),
    ("17:00", "Michigan v Ohio State kick off, noon ET"),
    ("LATE", "Adobe: Black Friday online sales $13.1bn"),
]

PINS = [  # (pin no, lon, lat, place, story)
    (1, 13.0, 32.5, "Off Libya", "ship strike"),
    (2, 34.5, 31.5, "Gaza", "MSF clinic"),
    (3, 30.5, 50.5, "Kyiv", "laser downs drone"),
    (4, 121.5, 25.0, "Taipei", "local elections"),
    (5, -77.0, -12.0, "Peru coast", "El Ni\u00f1o floods"),
    (6, 0.5, 52.4, "Lakenheath, UK", "drone swarm"),
    (7, -74.0, 40.7, "New York", "100th parade"),
    (8, 98.5, 39.7, "Jiuquan, China", "Yaogan 50-04"),
]

DATE_CHECK = ("DATE CHECK \u2014 Left out on purpose: Jamaica 3\u20130 Costa Rica (Fri 27 Nov) \u00b7 "
              "Dow's best week since 2022 (Fri 27 Nov) \u00b7 Oil near $97 (Thu 27 Nov) \u00b7 "
              "FCC/ABC ruling (Thu 26 Nov) \u00b7 Thanksgiving (Thu 26 Nov). "
              "Not yet: Spain votes Sun 29 Nov. All 50 stories happened or were first reported on Sat 28 Nov 2026.")
FOOTER = ("Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 Guardian \u00b7 NYT \u00b7 Washington Post \u00b7 Al Jazeera \u00b7 BBC \u00b7 ESPN \u00b7 "
          "NASA \u00b7 AIBriefs \u00b7 plain.news \u2014 All 50 items verified against reporting dated 28 November 2026.")

# ---- scene panels for the four big stories (schematic, drawn) ----
def draw_scene(d, box, kind):
    x0, y0, x1, y1 = box
    if kind == "sea":  # tanker on waves, blockade
        d.rectangle(box, fill=(31, 58, 95))
        for wy in (y1 - 26, y1 - 16, y1 - 7):
            for wx in range(x0, x1, 26):
                d.arc([wx, wy, wx + 26, wy + 12], 180, 360, fill=(150, 190, 220), width=2)
        d.rectangle([x0 + 60, y1 - 62, x0 + 200, y1 - 30], fill=(20, 20, 20))  # hull
        d.rectangle([x0 + 80, y1 - 88, x0 + 130, y1 - 62], fill=(20, 20, 20))  # bridge
        d.rectangle([x0 + 132, y1 - 76, x0 + 176, y1 - 62], fill=(176, 30, 36))  # container
        d.rectangle([x0 + 60, y1 - 62, x0 + 200, y1 - 58], fill=(184, 134, 11))
        d.text((x0 + 8, y0 + 6), "MEDITERRANEAN \u00b7 OFF LIBYA", font=F_CHIP, fill=(255, 255, 255))
    elif kind == "dome":  # capitol dome over UA flag band
        d.rectangle(box, fill=(232, 220, 192))
        # flag band across the bottom of the panel
        d.rectangle([x0, y1 - 12, x1, y1 - 6], fill=(0, 87, 184))   # UA blue
        d.rectangle([x0, y1 - 6, x1, y1], fill=(255, 213, 0))       # UA yellow
        # dome: wide half-ellipse, drum, colonnade, base
        d.pieslice([x0 + 78, y0 + 14, x0 + 172, y0 + 66], 180, 360, fill=INK)
        d.rectangle([x0 + 122, y0 + 8, x0 + 128, y0 + 20], fill=INK)
        d.ellipse([x0 + 120, y0 + 4, x0 + 130, y0 + 12], fill=INK)
        d.rectangle([x0 + 86, y0 + 62, x0 + 164, y0 + 84], fill=INK)  # drum + base
        for cx in range(x0 + 94, x0 + 158, 12):
            d.rectangle([cx, y0 + 66, cx + 5, y0 + 80], fill=PAPER)
        d.text((x0 + 8, y0 + 6), "KYIV \u2014 WASHINGTON", font=F_CHIP, fill=INK)
    elif kind == "math":  # chalkboard: zeta zeros
        d.rectangle(box, fill=(24, 40, 32))
        d.text((x0 + 12, y0 + 12), "\u03b6(s) = 0 \u21d2 Re(s) = \u00bd", font=font("DejaVuSerif-Bold.ttf", 20), fill=(240, 240, 220))
        d.text((x0 + 12, y0 + 46), "~17,000,000 lines of Lean", font=font("DejaVuSans-Bold.ttf", 13), fill=(150, 220, 160))
        d.text((x0 + 12, y0 + 68), "certified Sat \u00b7 claim, not yet proved", font=F_CHIP, fill=(200, 200, 180))
    elif kind == "shop":  # shopping bags + big number
        d.rectangle(box, fill=(176, 30, 36))
        for bx, bh in ((x0 + 22, 62), (x0 + 92, 78), (x0 + 168, 58)):
            d.rectangle([bx, y1 - bh, bx + 56, y1 - 8], fill=(247, 243, 232))
            d.arc([bx + 12, y1 - bh - 16, bx + 44, y1 - bh + 8], 180, 360, fill=(247, 243, 232), width=3)
        d.text((x0 + 8, y0 + 6), "US ONLINE \u00b7 ADOBE ANALYTICS", font=F_CHIP, fill=(255, 255, 255))

def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=OCEAN, outline=RULE, width=1)
    # equirectangular: lon -180..180 -> x, lat 83..-58 -> y
    def proj(lon, lat):
        px = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
        py = y0 + (83.0 - lat) / (83.0 + 58.0) * (y1 - y0)
        return px, py
    data = json.load(open(GEOJSON))
    for feat in data["features"]:
        for poly in feat["geometry"]["coordinates"]:
            # split ring at dateline jumps
            rings, cur = [], []
            for lon, lat in poly:
                if cur and abs(lon - cur[-1][0]) > 180:
                    rings.append(cur); cur = []
                cur.append((lon, lat))
            if cur:
                rings.append(cur)
            for ring in rings:
                pts = [proj(lon, lat) for lon, lat in ring if lat > -60]
                if len(pts) >= 3:
                    d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    # graticule
    for lon in range(-150, 181, 30):
        px = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
        d.line([(px, y0), (px, y1)], fill=(255, 255, 255), width=1)
    for lat in (-30, 0, 30, 60):
        py = y0 + (83.0 - lat) / 141.0 * (y1 - y0)
        d.line([(x0, py), (x1, py)], fill=(255, 255, 255), width=1)
    # pins
    for num, lon, lat, place, story in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        tw = d.textlength(str(num), font=F_PIN)
        d.text((px - tw / 2, py - 7), str(num), font=F_PIN, fill=(255, 255, 255))

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 10  # margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 86], fill=INK)
    d.text((M, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=PAPER)
    d.text((M, 58), "SATURDAY 28 NOVEMBER 2026", font=F_TITLE_SM, fill=(255, 213, 0))
    sub = "50 STORIES \u00b7 7 REGIONS \u00b7 9 FIELDS"
    tw = d.textlength(sub, font=F_MAST_SUB)
    d.text((W - M - tw, 60), sub, font=F_MAST_SUB, fill=(210, 210, 200))
    d.line([(0, 88), (W, 88)], fill=RED, width=3)

    # ---- UTC timeline ----
    d.text((M, 94), "THE DAY IN UTC", font=F_CHIP, fill=RED)
    slot_w = (W - 2 * M - 130) // 6
    for i, (t, txt) in enumerate(TIMELINE):
        x = M + 130 + i * slot_w
        d.text((x, 94), t, font=F_TL_TIME, fill=INK)
        for j, line in enumerate(wrap(d, txt, F_TL_TXT, slot_w - 8)[:2]):
            d.text((x, 110 + j * 12), line, font=F_TL_TXT, fill=MUTED)
    d.line([(0, 150), (W, 150)], fill=RULE, width=1)

    # ---- four big stories, one row ----
    y = 156
    col_w = (W - 2 * M - 3 * 8) // 4
    for i, (head, deck, chip, src, kind) in enumerate(BIG):
        x = M + i * (col_w + 8)
        d.rectangle([x, y, x + col_w, y + 192], outline=RULE, width=1)
        draw_scene(d, (x + 1, y + 1, x + col_w - 1, y + 92), kind)
        hy = y + 98
        for j, line in enumerate(wrap(d, head, F_BIG_H, col_w - 12)):
            d.text((x + 6, hy + j * 20), line, font=F_BIG_H, fill=INK)
        ty = hy + len(wrap(d, head, F_BIG_H, col_w - 12)) * 20 + 2
        for j, line in enumerate(wrap(d, deck, F_BIG_T, col_w - 12)[:2]):
            d.text((x + 6, ty + j * 13), line, font=F_BIG_T, fill=MUTED)
        chip_fill = RED if chip == "CLAIM" else NAVY
        cw = d.textlength(chip, font=F_CHIP) + 10
        d.rectangle([x + 6, y + 192 - 20, x + 6 + cw, y + 192 - 8], fill=chip_fill)
        d.text((x + 11, y + 192 - 19), chip, font=F_CHIP, fill=(255, 255, 255))
        d.text((x + 6 + cw + 6, y + 192 - 19), "\u2014 " + src, font=F_SRC, fill=MUTED)
    y = 156 + 192 + 8

    # ---- medium stories 5-16, two columns ----
    d.text((M, y), "THE REST OF THE FRONT PAGE \u2014 5 TO 16", font=F_CHIP, fill=RED)
    # field key for the coloured dots on items 5-16 (dots drawn in field colours)
    _fields = [("politics", "politics"), ("tech", "tech"), ("markets", "markets"),
               ("sport", "sport"), ("science", "science"), ("culture", "culture")]
    _lx = W - M
    for _name, _key in reversed(_fields):
        _tw = d.textlength(_name, font=F_SRC)
        _lx -= _tw + 16
        d.ellipse([_lx, y + 1, _lx + 8, y + 9], fill=FIELD_COLORS[_key])
        d.text((_lx + 11, y), _name, font=F_SRC, fill=MUTED)
        _lx -= 5
    y += 16
    med_col_w = (W - 2 * M - 8) // 2
    for idx, (num, head, src, field) in enumerate(MEDIUM):
        col = idx % 2
        row = idx // 2
        x = M + col * (med_col_w + 8)
        ry = y + row * 24
        d.ellipse([x, ry + 2, x + 10, ry + 12], fill=FIELD_COLORS[field])
        d.text((x + 16, ry), f"{num}.", font=F_MED_N, fill=INK)
        hw = med_col_w - 16 - 34
        d.text((x + 40, ry), trunc(d, head, F_MED_H, hw - 60), font=F_MED_H, fill=INK)
        sw = d.textlength("\u2014 " + src, font=F_MED_S)
        d.text((x + med_col_w - sw - 4, ry + 1), "\u2014 " + src, font=F_MED_S, fill=MUTED)
        d.line([(x, ry + 21), (x + med_col_w, ry + 21)], fill=(200, 192, 170), width=1)
    y += 6 * 24 + 6

    # ---- world map + pin legend ----
    d.text((M, y), "WHERE IT HAPPENED", font=F_CHIP, fill=RED)
    map_y = y + 16
    map_h = 160
    draw_map(d, (M, map_y, M + 660, map_y + map_h))
    lx = M + 672
    d.text((lx, map_y), "PIN KEY", font=F_MAP_T, fill=INK)
    for i, (num, lon, lat, place, story) in enumerate(PINS):
        py = map_y + 22 + i * 17
        d.ellipse([lx, py, lx + 14, py + 14], fill=RED)
        tw = d.textlength(str(num), font=F_PIN)
        d.text((lx + 7 - tw / 2, py + 1), str(num), font=F_PIN, fill=(255, 255, 255))
        d.text((lx + 20, py + 1), f"{place} \u2014 {story}", font=F_LEG, fill=INK)
    y = map_y + map_h + 8

    # ---- list 17-50, two columns ----
    d.text((M, y), "THE REST OF THE DAY \u2014 17 TO 50", font=F_CHIP, fill=RED)
    y += 16
    list_col_w = (W - 2 * M - 8) // 2
    row_h = 14
    for idx, (num, head, src) in enumerate(LIST):
        col = idx % 2
        row = idx // 2
        x = M + col * (list_col_w + 8)
        ry = y + row * row_h
        d.text((x, ry), f"{num}.", font=F_LIST_N, fill=INK)
        hw = list_col_w - 30 - d.textlength(" \u2014 " + src, font=F_SRC) - 4
        d.text((x + 28, ry), trunc(d, head, F_LIST, hw), font=F_LIST, fill=INK)
        sw = d.textlength("\u2014 " + src, font=F_SRC)
        d.text((x + list_col_w - sw, ry), "\u2014 " + src, font=F_SRC, fill=MUTED)
    y += 17 * row_h + 6

    # ---- DATE CHECK + footer ----
    d.rectangle([M, y, W - M, y + 44], fill=(232, 220, 192), outline=RULE, width=1)
    for j, line in enumerate(wrap(d, DATE_CHECK, F_DC, W - 2 * M - 12)):
        d.text((M + 6, y + 4 + j * 13), line, font=F_DC, fill=INK)
    fy = y + 48
    d.text((M, fy), FOOTER, font=F_FOOT, fill=MUTED)

    img.save(ENTRY, optimize=True)
    import os
    print("saved", ENTRY, os.path.getsize(ENTRY), "bytes,", img.size)

if __name__ == "__main__":
    main()
