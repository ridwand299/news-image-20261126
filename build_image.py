"""news-image-20261126 v2, Thu 26 Nov 2026 — make.fun bounty entry.
Round 3 resubmission: same 36 verified stories as v1, rebuilt to the
top-10 formula — 13 illustrated scenes (3 big + 10 small), 8 regions,
a status label (CONFIRMED / CLAIM / OFFICIAL) and a source on every
illustrated story, and a world map with 13 numbered pins.
36 stories, all dated Thu 26 Nov 2026 (happened or first reported,
UTC); other days' news appears only in the DATE CHECK box.
Careful dates: US Section 301 tariffs were announced Wed 25 Nov; the
Macy's parade postponement decision was Wed 25 Nov (the storm itself
hit 26 Nov); Netanyahu trial judges' suggestion was Wed 25 Nov;
Poundland entered administration Wed 25 Nov; Huawei verdict Mon 24
Nov; Jensen Huang returned Mon 23 Nov; Shenzhou-24 launched Tue 25
Nov; UCL night was Wed 25 Nov evening UTC. None of those is counted
in the 36.
Deterministic, offline, Pillow only. 1024x1024.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (253, 246, 227)
INK = (17, 17, 17)
RED = (185, 28, 28)
NAVY = (20, 40, 80)
GREY = (90, 90, 90)
YEL = (255, 220, 0)
ORG = (255, 140, 0)

def font(name, size):
    paths = {
        "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    }
    try:
        return ImageFont.truetype(paths[name], size)
    except Exception:
        return ImageFont.load_default()

def wrap(d, text, f, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text_block(d, x, y, text, f, fill, max_w, max_lines=3, lh=None):
    lh = lh or int(f.size * 1.25)
    lines = wrap(d, text, f, max_w)[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y

def scene(d, x, y, w, h, kind):
    """One small code-drawn illustration inside a navy box (x,y,w,h)."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "flame":  # memorial candle flame
        d.polygon([(cx, y+8), (cx+9, y+26), (cx+5, y+26), (cx+10, y+38), (cx-10, y+38), (cx-5, y+26), (cx-9, y+26)], fill=ORG)
        d.polygon([(cx, y+16), (cx+5, y+28), (cx-5, y+28)], fill=YEL)
        d.rectangle([cx-8, y+38, cx+8, y+44], fill=(255, 255, 255))
    elif kind == "drone":  # quadcopter
        d.rectangle([cx-12, cy-6, cx+12, cy+6], fill=(200, 210, 230))
        for sx, sy in ((-18, -12), (18, -12), (-18, 12), (18, 12)):
            d.ellipse([cx+sx-7, cy+sy-2, cx+sx+7, cy+sy+2], fill=(150, 160, 180))
        d.ellipse([cx-3, cy-3, cx+3, cy+3], fill=RED)
    elif kind == "burst":  # explosion starburst
        import math
        for k in range(8):
            a = math.radians(k * 45)
            ex, ey = cx + int(20 * math.cos(a)), cy + int(16 * math.sin(a))
            d.line([(cx, cy), (ex, ey)], fill=ORG, width=4)
        d.ellipse([cx-7, cy-7, cx+7, cy+7], fill=YEL)
    elif kind == "ship":  # tanker with flame
        d.polygon([(cx-28, cy+8), (cx+28, cy+8), (cx+20, cy+18), (cx-20, cy+18)], fill=(150, 160, 180))
        d.rectangle([cx-6, cy-6, cx+6, cy+8], fill=(200, 210, 230))
        d.polygon([(cx+14, cy-16), (cx+20, cy-4), (cx+8, cy-4)], fill=ORG)
    elif kind == "euro":  # euro coin
        d.ellipse([cx-18, cy-18, cx+18, cy+18], fill=YEL)
        d.text((cx, cy), "€", font=font("sans_b", 26), fill=NAVY, anchor="mm")
    elif kind == "tower":  # refinery tower + flame
        d.rectangle([cx-16, cy-4, cx-8, cy+18], fill=(150, 160, 180))
        d.rectangle([cx+8, cy-12, cx+16, cy+18], fill=(200, 210, 230))
        d.polygon([(cx+12, cy-24), (cx+17, cy-12), (cx+7, cy-12)], fill=ORG)
        d.rectangle([cx-22, cy+18, cx+22, cy+20], fill=(150, 160, 180))
    elif kind == "ballot":  # ballot box
        d.rectangle([cx-18, cy-6, cx+18, cy+18], fill=(200, 210, 230))
        d.rectangle([cx-10, cy-12, cx+10, cy-6], fill=(150, 160, 180))
        d.text((cx, cy+4), "✓", font=font("sans_b", 16), fill=NAVY, anchor="mm")
    elif kind == "virus":  # virus with spikes
        import math
        for k in range(10):
            a = math.radians(k * 36)
            ex, ey = cx + int(20 * math.cos(a)), cy + int(20 * math.sin(a))
            d.line([(cx, cy), (ex, ey)], fill=(150, 200, 150), width=3)
        d.ellipse([cx-13, cy-13, cx+13, cy+13], fill=(90, 160, 90))
        d.ellipse([cx-4, cy-4, cx+4, cy+4], fill=YEL)
    elif kind == "chart":  # rising bars
        for i, bh in enumerate((12, 20, 28)):
            bx = cx - 24 + i * 16
            d.rectangle([bx, cy + 16 - bh, bx + 12, cy + 16], fill=(120, 200, 120))
        d.line([(cx-28, cy+16), (cx+28, cy+16)], fill=(255, 255, 255), width=2)
    elif kind == "court":  # courthouse columns
        d.polygon([(cx-24, cy-18), (cx+24, cy-18), (cx, cy-26)], fill=(200, 210, 230))
        for i in (-16, 0, 16):
            d.rectangle([cx+i-3, cy-16, cx+i+3, cy+16], fill=(255, 255, 255))
        d.rectangle([cx-26, cy+16, cx+26, cy+20], fill=(200, 210, 230))

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# --- top strip ---
d.rectangle([0, 0, W, 22], fill=NAVY)
d.text((12, 4), "THE WORLD IN ONE DAY", font=font("sans_b", 11), fill=(255, 255, 255))
d.text((W-12, 4), "36 STORIES  •  8 REGIONS  •  EVERY ONE DATED THURSDAY 26 NOVEMBER 2026", font=font("sans_b", 11), fill=(255, 255, 255), anchor="ra")

# --- headline ---
d.text((512, 30), "Thursday 26 November 2026", font=font("serif_b", 44), fill=INK, anchor="ma")
d.text((512, 80), "STORMS BLACK OUT THANKSGIVING", font=font("serif_b", 26), fill=RED, anchor="ma")
d.text((512, 114), "Gukesh–Sindarov draw at 1.5–1.5  •  EU split over Ukraine loan  •  Kuwait drone kills 2 Italians", font=font("serif", 12), fill=INK, anchor="ma")
d.line([24, 136, 1000, 136], fill=INK, width=2)

# --- numbers strip ---
nums = [("800k+", "US customers lose power"), ("31", "dead in Cairo tanker fire"), ("12,000", "Ebola cases in DR Congo"), ("112", "Russian drones overnight"), ("+2.08%", "DAX, US markets shut"), ("60", "moves in Gukesh draw")]
x = 24
for n, lab in nums:
    d.text((x+78, 144), n, font=font("sans_b", 20), fill=RED, anchor="ma")
    d.text((x+78, 168), lab, font=font("sans", 9), fill=GREY, anchor="ma")
    x += 163
d.line([24, 186, 1000, 186], fill=INK, width=1)

# --- UTC timeline strip ---
d.rectangle([24, 194, 1000, 224], fill=NAVY)
d.text((36, 200), "UTC TIMELINE:", font=font("sans_b", 11), fill=YEL)
d.text((150, 200), "14:00 Gukesh–Sindarov Game 3 begins, Geneva  •  15:00 NYC high-wind warning in force", font=font("sans", 10), fill=(255, 255, 255))
d.text((150, 212), "Evening EU summit ends, no budget deal  •  Overnight 112 Russian drones fired at Ukraine", font=font("sans", 10), fill=(255, 255, 255))

# --- region bar: 8 regions, recount of the same 36 stories ---
d.rectangle([24, 230, 1000, 248], fill=NAVY)
d.text((512, 233), "NORTH AMERICA 4  •  LATIN AMERICA 2  •  EUROPE 11  •  MIDDLE EAST 6  •  AFRICA 5  •  SOUTH ASIA 1  •  ASIA-PACIFIC 5  •  WORLD 2", font=font("sans_b", 9), fill=(255, 255, 255), anchor="ma")

# --- 3 lead stories (same as v1) ---
leads = [
    ("1  NEW YORK, USA  •  STORM  •  CONFIRMED", "Storms black out Thanksgiving", "800,000+ customers lose power on both US coasts; 1,000+ flights cancelled or delayed. Macy's 100th parade moves to Sat 28 Nov, 08:30 ET. (UPI / CNN / NWS)", "storm"),
    ("2  GENEVA  •  CHESS  •  CONFIRMED", "Gukesh–Sindarov: 60-move Berlin draw", "Game 3 lasts 4h49m; Sindarov down to 8 seconds before the time control. Match level 1.5–1.5 after three draws; rest day Fri. (Guardian / FIDE)", "chess"),
    ("3  BRUSSELS  •  EU  •  CONFIRMED", "EU leaders clash over budget, Ukraine loan", "No deal on 2028–34 budget; Germany wants cuts, Slovakia, Hungary, Czechia resist $49bn Ukraine loan. Talks resume 17 Dec. (Al Jazeera / Guardian)", "stars"),
]
y0 = 256
for i, (kicker, head, body, art) in enumerate(leads):
    x = 24 + i*324
    d.rectangle([x, y0, x+308, y0+62], fill=NAVY)
    if art == "storm":  # storm cloud + rain + lightning
        d.ellipse([x+60, y0+8, x+150, y0+34], fill=(120, 130, 150))
        d.ellipse([x+130, y0+4, x+220, y0+32], fill=(150, 160, 180))
        d.ellipse([x+200, y0+12, x+270, y0+34], fill=(120, 130, 150))
        for rx in (90, 130, 170, 210, 250):
            d.line([(x+rx, y0+38), (x+rx-4, y0+52)], fill=(90, 140, 200), width=2)
        d.polygon([(x+160, y0+34), (x+148, y0+52), (x+158, y0+52), (x+146, y0+62), (x+168, y0+40)], fill=YEL)
    elif art == "chess":  # chessboard
        for r in range(4):
            for c in range(8):
                if (r + c) % 2 == 0:
                    d.rectangle([x+34+c*30, y0+6+r*14, x+34+c*30+30, y0+6+r*14+14], fill=(255, 255, 255))
        d.rectangle([x+124, y0+4, x+184, y0+22], fill=NAVY)
        d.text((x+154, y0+6), "1.5–1.5", font=font("sans_b", 12), fill=YEL, anchor="ma")
    else:  # EU stars circle
        import math
        cx, cy = x+154, y0+31
        for k in range(12):
            a = math.radians(k*30 - 90)
            sx, sy = cx + int(52*math.cos(a)), cy + int(24*math.sin(a))
            d.ellipse([sx-3, sy-3, sx+3, sy+3], fill=YEL)
        d.text((cx, cy-7), "€49bn", font=font("sans_b", 12), fill=(255, 255, 255), anchor="ma")
    d.text((x, y0+68), kicker, font=font("sans_b", 9), fill=RED)
    yy = text_block(d, x, y0+84, head, font("sans_b", 15), INK, 308, 2, 18)
    text_block(d, x, yy+2, body, font("sans", 10), (60, 60, 60), 308, 3, 13)

# --- 10 small ILLUSTRATED cards, 5 x 2: each with a scene, a status label and a source ---
cards = [
    ("4  MUMBAI", "26/11: 18 years on", "Envoys of France, Israel, US honour 2008 victims.", "CONFIRMED • PTI", "flame"),
    ("5  KUWAIT CITY", "Drone kills 2 Italians", "2 Rheinmetall technicians killed; Kuwait blames Iran, Tehran denies.", "CLAIM • BBC", "drone"),
    ("6  GAZA", "Strikes kill 9 in Gaza", "Hamas deputy minister among 9 killed; 19 dead in 48 hrs.", "CONFIRMED • BBC", "burst"),
    ("7  CAIRO", "Tanker fire toll rises to 31", "31 dead, 21 hurt; driver, 21, detained.", "CONFIRMED • Al Jazeera", "ship"),
    ("8  FRANKFURT", "ECB picks Hernandez de Cos", "Succeeds Lagarde Feb 2027; first Spaniard in job.", "OFFICIAL • France 24", "euro"),
    ("9  JAZAN, SAUDI", "Houthis hit Jazan refinery", "Nepali worker killed; Saudi says it hit 50 targets.", "CLAIM • Al Jazeera", "tower"),
    ("10  BISSAU", "Junta delays vote to 2028", "Junta postpones elections to 2028, extends rule.", "OFFICIAL • AP", "ballot"),
    ("11  DR CONGO", "Ebola passes 12,000 cases", "About 5,900 dead; second-largest outbreak on record.", "CONFIRMED • CBC / NPR", "virus"),
    ("12  MARKETS", "Europe rallies, US shut", "DAX +2.08%, FTSE +1.75%; Brent $96.57. US shut.", "CONFIRMED • Reuters", "chart"),
    ("13  PARIS", "Depardieu to stand trial", "French cinema star ordered to stand trial for rape and sexual assault.", "CONFIRMED • AP", "court"),
]
y1 = 424
for idx, (kicker, head, body, tag, art) in enumerate(cards):
    row, col = divmod(idx, 5)
    x = 24 + col*196
    y = y1 + row*130
    d.rectangle([x, y, x+186, y+124], fill=(255, 255, 255), outline=(200, 190, 170))
    d.rectangle([x, y, x+186, y+52], fill=NAVY)
    scene(d, x, y, 186, 52, art)
    d.text((x+6, y+56), kicker, font=font("sans_b", 8), fill=NAVY)
    text_block(d, x+6, y+68, head, font("sans_b", 10), INK, 174, 2, 12)
    text_block(d, x+6, y+92, body, font("sans", 8), (70, 70, 70), 174, 2, 10)
    d.text((x+6, y+112), tag, font=font("sans_b", 7), fill=RED)

# --- also list, 23 more, two columns ---
y2 = 686
d.text((24, y2), "ALSO ON THURSDAY 26 NOVEMBER  —  23 MORE STORIES", font=font("sans_b", 11), fill=RED)
d.line([24, y2+16, 1000, y2+16], fill=RED, width=1)
also_left = [
    "14  Kim vows more nuclear weapons",
    "15  UK net migration falls to 77,000",
    "16  Bogor mine flood: 13 dead, 13 missing",
    "17  Germany arrests 2 synagogue-plot suspects",
    "18  Ibiza tanker capsizes, 1 crew dead",
    "19  Sudan drone attacks kill at least 15",
    "20  HIV jab lenacapavir reaches Africa",
    "21  GAO: Pentagon stockpiles take years to rebuild",
    "22  FinCEN confirms internal cyber breach",
    "23  Russia fires 112 drones; Ukraine downs 87",
    "24  Bangkok oil blast injures 9",
    "25  Mexico president blasts DEA over fentanyl",
]
also_right = [
    "26  FAA ground stop at Miami, FedEx overrun",
    "27  US bombers pulled from UK base",
    "28  Switzerland's first AI-agent cyberattacks",
    "29  Philippines commissions 3 patrol vessels",
    "30  Taiwan jails navy spy for 6 years",
    "31  US–Venezuela counter-cartel pact in force",
    "32  Iran asserts tighter Hormuz controls",
    "33  Eisenkot seals coalition deal in Israel",
    "34  Israel kills Hamas official Abu Nada",
    "35  Brent $96.57, +2.07% as Gulf threats rise",
    "36  Trump urges Putin to pull back",
]
yy = y2+22
for t in also_left:
    d.text((24, yy), t, font=font("sans", 9), fill=INK)
    yy += 11
yy = y2+22
for t in also_right:
    d.text((512, yy), t, font=font("sans", 9), fill=INK)
    yy += 11

# --- map box (13 numbered pins, one per illustrated story) + date check ---
y3 = 848
d.rectangle([24, y3, 380, y3+112], fill=(220, 235, 245), outline=NAVY)
d.text((32, y3+4), "WHERE IT HAPPENED — pins 1–13 mark the illustrated stories", font=font("sans_b", 8), fill=NAVY)
d.ellipse([45, y3+30, 145, y3+76], fill=(200, 210, 180))
d.ellipse([160, y3+28, 285, y3+80], fill=(200, 210, 180))
d.ellipse([295, y3+48, 365, y3+90], fill=(200, 210, 180))
for (px, py, n) in [(95, y3+55, "1"), (200, y3+38, "2"), (225, y3+48, "3"), (325, y3+58, "4"), (255, y3+60, "5"), (268, y3+48, "6"), (240, y3+76, "7"), (195, y3+30, "8"), (262, y3+70, "9"), (175, y3+70, "10"), (200, y3+78, "11"), (215, y3+28, "12"), (185, y3+45, "13")]:
    d.ellipse([px-6, py-6, px+6, py+6], fill=RED)
    d.text((px, py), n, font=font("sans_b", 7), fill=(255, 255, 255), anchor="mm")
d.text((32, y3+96), "World map, schematic — drawn in code.", font=font("sans", 8), fill=GREY)

d.rectangle([392, y3, 1000, y3+112], outline=RED, width=2)
d.text((404, y3+6), "DATE CHECK — READ THIS FIRST", font=font("sans_b", 11), fill=RED)
dc = "Every story 1-36 happened or was first reported on Thu 26 Nov 2026 (UTC). Left out as other days' news: US Section 301 tariffs on 14 partners (announced Wed 25 Nov); Macy's parade postponement decision (Wed 25 Nov — the storm itself hit 26 Nov); Netanyahu trial judges' bribery suggestion (Wed 25 Nov); Poundland into administration (Wed 25 Nov); Huawei guilty verdict (Mon 24 Nov); Jensen Huang back as Nvidia CEO (Mon 23 Nov); Shenzhou-24 launch (Tue 25 Nov); KOSPI -6.16% (Tue 25 Nov); Champions League night — Barca 4-1 Sabah, Liverpool 3-0 Brugge (Wed 25 Nov evening UTC). IRGC and Houthi claims are labelled as claims, not verified facts."
text_block(d, 404, y3+24, dc, font("sans", 10), INK, 584, 6, 13)

# --- footer ---
d.text((24, 968), "Sources: Reuters, AP, BBC, Guardian, UPI, FIDE, wires 26 Nov. Scenes are drawn illustrations, not photographs.", font=font("sans", 8), fill=GREY)
d.text((24, 980), "HOW SURE — CONFIRMED: verified by wires. CLAIM: one side's claim, unverified. OFFICIAL: announced by an authority.", font=font("sans", 8), fill=GREY)
d.rectangle([0, 996, W, H], fill=NAVY)
d.text((512, 1004), "36 STORIES  •  8 REGIONS  •  13 ILLUSTRATED SCENES  •  THURSDAY 26 NOVEMBER 2026", font=font("sans_b", 10), fill=(255, 255, 255), anchor="ma")

out = Path("/home/hatch/workspace/goals/make-fun-competition-participation/files/news-image-20261126/entry.png")
img.save(out, format="PNG", optimize=True)
print(out, out.stat().st_size)
