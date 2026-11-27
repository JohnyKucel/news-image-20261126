#!/usr/bin/env python3
"""Pre-render every tile of the 26 Nov 2026 broadsheet into assets/.

Pillow only. This is the ONLY build step that draws text or shapes.
main.py (stdlib only) merely pastes these tiles onto the page, so the
final PNG is deterministic. Run from the repo root:
    python3 build_assets.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")

PAPER = (241, 236, 224, 255)
INK = (17, 17, 17, 255)
RED = (176, 30, 30, 255)
TEAL = (62, 107, 94, 255)
SAND = (201, 168, 106, 255)
SKY = (222, 210, 182, 255)
SMOKE = (120, 116, 108, 255)
FAINT = (90, 84, 72, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tile(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, width, leading):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, color=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def save(img, name):
    img.save(os.path.join(ASSETS, name), "PNG")
    print("wrote", name, img.size)


# ---------------------------------------------------------------- content
COLS = [
    ("AMERICAS", [
        ("US proposes tariffs on 14 partners",
         "Duties up to 40% on China; Beijing, Brussels object."),
        ("Storms paralyse Thanksgiving travel",
         "800,000+ without power; parade postponed to Saturday."),
        ("Judges block Trump on citizenship and ABC",
         "Birthright limits struck down; FCC rebuked."),
        ("Mexico president blasts DEA tip lines",
         "Sheinbaum: 1.4m fake fentanyl pills went unseized."),
        ("Argentina bans money-printing for the state",
         "Congress bars the bank from funding state bills."),
        ("Venezuela to lift ban on opposition figures",
         "Gonzalez returns from exile; Machado stays barred."),
    ]),
    ("EUROPE", [
        ("EU summit stalls on budget and Ukraine loan",
         "EUR 1.78tn budget, EUR 45bn loan unresolved."),
        ("Spain's Hernandez de Cos to lead ECB",
         "Ex-Bank of Spain chief succeeds Lagarde in Feb 2027."),
        ("Russia hits Kyiv; Ukraine claims laser kill",
         "113 drones, missiles wound seven; laser kill claimed."),
        ("Ukraine hits Russian oil sites and airfield",
         "N. Korea pauses aid to Moscow, Kyiv intelligence says."),
        ("Depardieu ordered to stand trial",
         "Court rejects bid to stop 2018 case; no date set."),
    ]),
    ("MIDDLE EAST", [
        ("Drones kill two Italians in Kuwait",
         "Iran blamed; Tehran denies, offers joint inquiry."),
        ("Israeli strikes kill 10 in Gaza",
         "Ceasefire frays; 19 die in 48 hours, ministry says."),
        ("Houthis hit Saudi refinery; worker killed",
         "Nepalese worker dies in Jazan fire."),
        ("Judges urge dropping Netanyahu bribery charge",
         "PM says trial 'has fallen apart'."),
        ("Iraq asserts control over Kurdish oil",
         "Court backs Baghdad; crossings shut, protests flare."),
    ]),
    ("AFRICA", [
        ("Congo Ebola toll passes 12,000 cases",
         "Nearly 5,900 dead; second-largest outbreak on record."),
        ("Cairo tanker fire kills 31",
         "Driver held after 110 km/h confession; 27 vehicles charred."),
        ("Guinea-Bissau junta delays vote to 2028",
         "Vote delayed two years, a year after the takeover."),
        ("Drone strikes kill 15 in Sudan's Blue Nile",
         "Food agency warns hunger worsens as war rages."),
        ("Twice-yearly HIV jab reaches Africa cheaper",
         "Lenacapavir, nearly 100% effective, arrives cheaper."),
    ]),
    ("SOUTH ASIA", [
        ("Mumbai marks 18 years since 26/11",
         "166 killed in 2008; city remembers on high alert."),
        ("Garment workers clash over minimum wage",
         "140 factories shut; unions demand 18,000 taka."),
    ]),
    ("ASIA-PACIFIC", [
        ("Kim vows more nuclear weapons",
         "Kim tours uranium sites, ignoring Trump's overture."),
        ("Blast and fire hit Bangkok refinery",
         "Nine hurt, three critically, at Bangchak plant."),
        ("Flood at illegal gold mine kills 13",
         "Thirteen still missing 100 metres down in Pongkor."),
        ("Hong Kong exports jump 65.6%",
         "Fastest since 1956, driven by AI electronics."),
        ("First Pakistani astronaut reaches Tiangong",
         "Zeeshan Ali begins a five-day science mission."),
    ]),
    ("CRYPTO", [
        ("Crypto rebounds above $60,000",
         "Bitcoin reclaims the level; fear stays extreme."),
        ("Bitcoin ETFs bleed $5.39bn in November",
         "Worst month on record; outflows run seven days."),
        ("Solana nears record losing run",
         "Down 25.7% in Nov; ETF outflows hit $164m."),
        ("SBI and SMFG launch Solana venture in Japan",
         "Tokenised assets, yen stablecoins; SOL jumps ~6%."),
    ]),
    ("MARKETS & CULTURE", [
        ("Nasdaq nears bear market as AI sells off",
         "Nvidia faces governance warnings on Huang saga."),
        ("Huawei guilty of stealing US trade secrets",
         "Guilty on 10 of 12 counts, including bank fraud."),
        ("FCC clears SpaceX plan for a million satellites",
         "Space data centres approved despite debris fears."),
    ]),
]

# four columns, balanced by item count (9 / 9 / 9 / 8 = 35 stories)
def _slice(region, a, b):
    name, items = COLS[region]
    return (name, items[a:b])

COLUMNS = [
    [COLS[0], _slice(1, 0, 3)],
    [_slice(1, 3, 5), COLS[2], _slice(3, 0, 2)],
    [_slice(3, 2, 5), COLS[4], _slice(5, 0, 4)],
    [_slice(5, 4, 5), COLS[6], COLS[7]],
]

STATS = [
    ("12,000+", "Ebola cases in Congo"),
    ("$5.39bn", "Bitcoin ETF outflows"),
    ("800,000+", "without power in US storms"),
    ("113", "drones fired at Kyiv"),
    ("HK$764.5bn", "Hong Kong exports"),
    ("31", "dead in Cairo tanker fire"),
]

TIMELINE = [
    ("OVERNIGHT", "Kyiv under fire"),
    ("MORNING", "Cairo toll confirmed"),
    ("MIDDAY", "EU summit stalls"),
    ("AFTERNOON", "Kuwait attack confirmed"),
    ("EVENING", "ETF record set"),
]

# ---------------------------------------------------------------- tiles
def build_masthead():
    img = tile(972, 78)
    d = ImageDraw.Draw(img)
    f_ear = font(SANS_B, 11)
    d.text((0, 30), "ONE DAY  ·  ONE WORLD", font=f_ear, fill=INK)
    d.text((0, 46), "EST. 2026 — ALL THE NEWS", font=font(SANS, 10), fill=FAINT)
    f_title = font(SERIF, 70)
    tw = d.textlength("THE WORLD", font=f_title)
    d.text(((972 - tw) / 2, 2), "THE WORLD", font=f_title, fill=INK)
    d.text((972 - 210, 30), "THURSDAY 26 NOVEMBER 2026", font=f_ear, fill=INK)
    d.text((972 - 210, 46), "LONDON  ·  NEW YORK  ·  KUWAIT", font=font(SANS, 10), fill=FAINT)
    rule(d, 0, 74, 972, INK, 3)
    rule(d, 0, 77, 972, INK, 1)
    save(img, "t_masthead.png")


def build_headline():
    img = tile(972, 108)
    d = ImageDraw.Draw(img)
    f_kick = font(SANS_B, 13)
    d.text((0, 0), "DRONE WAR IN THE GULF  —  LEAD STORY", font=f_kick, fill=RED)
    f_h = font(SERIF, 35)
    y = para(d, 0, 20, "Drones kill two Italians in Kuwait; Iran blamed, Tehran denies",
             f_h, INK, 972, 38)
    f_sub = font(SERIF_I, 14)
    d.text((0, 92), "Two Rheinmetall Italia technicians dead at an air-defence station — four wounded, flights diverted",
           font=f_sub, fill=FAINT)
    save(img, "t_headline.png")


def build_stats():
    img = tile(972, 46)
    d = ImageDraw.Draw(img)
    cw = 972 // 6
    for i, (num, label) in enumerate(STATS):
        x = i * cw + 6
        d.text((x, 2), num, font=font(SERIF, 19), fill=RED)
        d.text((x, 26), label, font=font(SANS, 9), fill=FAINT)
        if i:
            rule(d, i * cw, 4, i * cw, (200, 192, 172, 255), 1)
    save(img, "t_stats.png")


def build_columns():
    f_reg = font(SANS_B, 11)
    f_head = font(SANS_B, 10)
    f_deck = font(SANS, 9)
    colw = 229
    for ci, groups in enumerate(COLUMNS):
        img = tile(colw, 420)
        d = ImageDraw.Draw(img)
        y = 0
        for name, items in groups:
            d.text((0, y), name, font=f_reg, fill=RED)
            rule(d, 0, y + 15, colw, INK, 2)
            y += 22
            for head, deck in items:
                y = para(d, 0, y, head, f_head, INK, colw, 12)
                deck_lines = wrap(d, deck, f_deck, colw)
                d.text((0, y + 1), deck_lines[0], font=f_deck, fill=FAINT)
                y += 12
                if len(deck_lines) > 1:
                    d.text((0, y + 1), deck_lines[1], font=f_deck, fill=FAINT)
                    y += 12
                y += 7
            y += 5
        save(img, "t_col%d.png" % ci)


def build_crypto():
    img = tile(972, 40)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 971, 39], fill=RED)
    d.text((12, 5), "CRYPTO NEWS", font=font(SANS_B, 15), fill=(255, 255, 255, 255))
    f_p = font(SANS_B, 12)
    f_w = font(SANS, 11)
    parts = [("BTC", "$60,442  +1.23%"), ("ETH", "$1,699  +1.15%"),
             ("SOL", "$71.29  +2.15%"), ("XRP", "$0.954  +2.74%")]
    x = 170
    for sym, val in parts:
        d.text((x, 12), sym, font=f_p, fill=(255, 255, 255, 255))
        x += d.textlength(sym, font=f_p) + 6
        d.text((x, 12), val, font=f_w, fill=(255, 255, 255, 255))
        x += d.textlength(val, font=f_w) + 22
    d.text((x, 5), "FEAR & GREED  11 — EXTREME FEAR", font=font(SANS_B, 13),
           fill=(255, 235, 180, 255))
    save(img, "t_crypto.png")


def build_footer():
    img = tile(972, 16)
    d = ImageDraw.Draw(img)
    d.text((0, 1), "Sources: CNN · BBC · Reuters · AP · Al Jazeera · Farside Investors · CoinGecko · Hong Kong Census Dept. — All stories dated 26 November 2026 unless noted.",
           font=font(SANS, 9), fill=FAINT)
    d.text((972 - 118, 1), "THE WORLD  ·  PAGE 1", font=font(SANS_B, 9), fill=INK)
    save(img, "t_footer.png")

# ---------------------------------------------------------------- hero
def adult_figure(d, x, y, h, shirt, pants, pose="stand"):
    """Flat 2D adult figure, head ~1/7 of height. y = feet."""
    head_r = max(4, h // 14)
    hy = y - h + head_r
    d.ellipse([x - head_r, hy - head_r, x + head_r, hy + head_r], fill=(232, 196, 160, 255))
    helmet = (255, 255, 255, 255) if shirt == (30, 90, 140, 255) else (240, 200, 60, 255)
    d.pieslice([x - head_r - 1, hy - head_r - 2, x + head_r + 1, hy + 1],
               180, 360, fill=helmet)
    d.rectangle([x - head_r - 2, hy - 1, x + head_r + 2, hy + 1], fill=helmet)
    torso_h = h * 3 // 7
    d.rectangle([x - 7, hy + head_r, x + 7, hy + head_r + torso_h], fill=shirt)
    leg_y = hy + head_r + torso_h
    if pose == "stand":
        d.rectangle([x - 7, leg_y, x - 1, y], fill=pants)
        d.rectangle([x + 1, leg_y, x + 7, y], fill=pants)
    elif pose == "point":
        d.rectangle([x - 7, leg_y, x - 1, y], fill=pants)
        d.rectangle([x + 1, leg_y, x + 7, y], fill=pants)
        d.line([(x + 7, hy + head_r + 6), (x + 22, hy - 14)], fill=shirt, width=4)
    else:  # crouch
        d.rectangle([x - 8, leg_y - 4, x + 8, y - 6], fill=pants)
        d.rectangle([x - 2, y - 6, x + 8, y], fill=pants)


def radar_station(d, x, base_y, tilt=0, damaged=False):
    d.rectangle([x - 4, base_y - 62, x + 4, base_y], fill=INK)
    d.rectangle([x - 26, base_y - 8, x + 26, base_y], fill=INK)
    cx, cy = x, base_y - 78
    d.arc([cx - 26, cy - 26, cx + 26, cy + 26], 180, 360, fill=TEAL, width=6)
    d.line([(cx - 26, cy), (cx + 26, cy)], fill=TEAL, width=3)
    d.line([(cx, cy), (cx + 20, cy - 26)], fill=TEAL, width=3)
    d.ellipse([cx + 17, cy - 29, cx + 23, cy - 23], fill=TEAL)
    if damaged:
        d.line([(cx - 20, cy - 20), (cx - 34, cy - 34)], fill=INK, width=3)
        d.line([(cx + 10, cy - 10), (cx + 22, cy - 26)], fill=INK, width=3)


def build_hero_before():
    img = tile(480, 158)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 479, 157], fill=SKY)
    d.ellipse([388, 14, 428, 54], fill=(240, 200, 90, 255))
    d.rectangle([0, 100, 479, 118], fill=(140, 170, 165, 255))
    for wx in range(10, 470, 34):
        d.arc([wx, 104, wx + 22, 114], 180, 360, fill=(90, 130, 120, 255), width=2)
    d.rectangle([0, 118, 479, 157], fill=(168, 178, 150, 255))
    d.rectangle([0, 118, 479, 124], fill=TEAL)
    radar_station(d, 90, 118)
    d.rectangle([290, 92, 420, 118], fill=(250, 246, 236, 255))
    d.rectangle([290, 92, 420, 98], fill=RED)
    d.text((298, 102), "AIR-DEFENCE STATION", font=font(SANS_B, 8), fill=INK)
    adult_figure(d, 175, 118, 56, (30, 90, 140, 255), (50, 50, 50, 255), "stand")
    adult_figure(d, 215, 118, 56, (200, 120, 40, 255), (50, 50, 50, 255), "point")
    d.rectangle([160, 104, 232, 110], fill=(90, 70, 50, 255))
    d.rectangle([164, 110, 168, 118], fill=(90, 70, 50, 255))
    d.rectangle([224, 110, 228, 118], fill=(90, 70, 50, 255))
    for bx in (20, 440, 455):
        d.ellipse([bx, 108, bx + 18, 118], fill=(110, 130, 90, 255))
    d.rectangle([445, 60, 447, 118], fill=INK)
    d.rectangle([447, 60, 477, 70], fill=(0, 140, 70, 255))
    d.rectangle([447, 70, 477, 80], fill=(255, 255, 255, 255))
    d.rectangle([447, 80, 477, 90], fill=RED)
    d.text((14, 8), "BEFORE — DAWN, CALM", font=font(SANS_B, 11), fill=INK)
    d.text((14, 138), "Two Italian technicians on duty; the radar sweeps a quiet Gulf sky.",
           font=font(SANS, 10), fill=INK)
    save(img, "illo_before.png")


def build_hero_after():
    img = tile(480, 158)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 479, 157], fill=(196, 188, 172, 255))
    for sx, sy, sw, sh in ((70, 6, 60, 46), (95, 34, 70, 50), (300, 10, 64, 48),
                           (325, 38, 74, 52), (180, 20, 44, 34)):
        d.ellipse([sx, sy, sx + sw, sy + sh], fill=SMOKE)
    d.ellipse([108, 78, 138, 100], fill=(90, 86, 80, 255))
    d.ellipse([338, 82, 368, 104], fill=(90, 86, 80, 255))
    d.polygon([(118, 100), (128, 88), (138, 100)], fill=(220, 110, 40, 255))
    d.polygon([(300, 104), (316, 88), (330, 104)], fill=(230, 120, 40, 255))
    d.polygon([(308, 104), (316, 94), (324, 104)], fill=(250, 190, 60, 255))
    for dx, dy in ((250, 44), (300, 30)):
        d.rectangle([dx - 7, dy - 2, dx + 7, dy + 3], fill=INK)
        d.line([(dx - 12, dy - 6), (dx + 12, dy - 6)], fill=INK, width=2)
        d.line([(dx - 4, dy + 3), (dx - 4, dy + 8)], fill=INK, width=2)
        d.line([(dx + 4, dy + 3), (dx + 4, dy + 8)], fill=INK, width=2)
    d.rectangle([0, 118, 479, 157], fill=(120, 110, 96, 255))
    radar_station(d, 90, 118, damaged=True)
    d.polygon([(290, 104), (420, 112), (420, 118), (290, 118)], fill=(90, 82, 70, 255))
    d.rectangle([290, 98, 420, 104], fill=RED)
    for dx, dy in ((380, 130), (400, 140), (360, 145), (420, 128), (340, 132)):
        d.rectangle([dx, dy, dx + 5, dy + 3], fill=INK)
    adult_figure(d, 175, 118, 56, (30, 90, 140, 255), (50, 50, 50, 255), "point")
    adult_figure(d, 215, 118, 54, (200, 120, 40, 255), (50, 50, 50, 255), "crouch")
    d.polygon([(430, 30), (462, 36), (430, 42), (436, 36)], fill=INK)
    for i in range(4):
        d.ellipse([424 - i * 11, 34, 428 - i * 11, 38], fill=INK)
    d.rectangle([0, 0, 479, 22], fill=RED)
    d.text((14, 4), "AFTER — SMOKE, DEBRIS, FLIGHTS DIVERTED", font=font(SANS_B, 11),
           fill=(255, 255, 255, 255))
    d.text((14, 138), "Intercepted drones fall; two dead, four wounded. Iran denies any role.",
           font=font(SANS, 10), fill=(255, 255, 255, 255))
    save(img, "illo_after.png")


def build_map():
    img = tile(500, 66)
    d = ImageDraw.Draw(img)
    d.text((0, 0), "WORLD MAP — WHERE THE DAY HAPPENED", font=font(SANS_B, 10), fill=INK)
    for gx in range(0, 500, 50):
        d.line([(gx, 14), (gx, 54)], fill=(214, 206, 188, 255), width=1)
    for gy in (24, 40):
        d.line([(0, gy), (500, gy)], fill=(214, 206, 188, 255), width=1)
    land = (150, 158, 140, 255)
    d.polygon([(28, 22), (60, 18), (95, 20), (105, 28), (88, 38), (70, 44),
               (45, 40), (28, 32)], fill=land)                     # N America
    d.polygon([(78, 46), (98, 44), (102, 52), (92, 64), (80, 58)], fill=land)
    d.polygon([(218, 20), (242, 16), (248, 24), (236, 32), (222, 30)], fill=land)
    d.polygon([(228, 34), (252, 32), (262, 42), (252, 60), (236, 56), (228, 44)],
              fill=land)                                            # Africa
    d.polygon([(255, 18), (300, 14), (350, 18), (360, 28), (340, 40),
               (310, 44), (280, 40), (258, 28)], fill=land)         # Asia
    d.polygon([(378, 50), (402, 48), (406, 58), (388, 64), (378, 58)], fill=land)
    dots = [(302, 36), (240, 24), (258, 34), (244, 48), (332, 38), (312, 40)]
    for x, y in dots:
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=RED)
    d.text((0, 56), "●  KUWAIT   ●  KYIV   ●  GAZA   ●  CONGO   ●  BANGKOK   ●  MUMBAI",
           font=font(SANS_B, 8), fill=RED)
    save(img, "t_map.png")


def build_datecheck():
    img = tile(456, 66)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 455, 65], outline=RED, width=2)
    d.text((8, 4), "DATE CHECK — WHAT 26 NOVEMBER WAS NOT", font=font(SANS_B, 10), fill=RED)
    para(d, 8, 20, "COP31 collapsed 22 Nov, not today  ·  Macy's parade postponed, not cancelled  ·  Depardieu faces trial, not convicted  ·  BTC was ~$60,442, not $93,000.",
         font(SANS, 9), INK, 440, 12)
    save(img, "t_datecheck.png")


def build_timeline():
    img = tile(972, 22)
    d = ImageDraw.Draw(img)
    rule(d, 0, 10, 972, (200, 192, 172, 255), 1)
    x = 0
    for i, (when, what) in enumerate(TIMELINE):
        d.ellipse([x, 6, x + 8, 14], fill=RED)
        d.text((x + 12, 2), when + " — " + what, font=font(SANS_B, 9), fill=INK)
        x += 200
    save(img, "t_timeline.png")


def build_stamp():
    img = tile(110, 110)
    d = ImageDraw.Draw(img)
    d.ellipse([6, 6, 103, 103], outline=RED, width=4)
    d.ellipse([14, 14, 95, 95], outline=RED, width=2)
    d.text((55, 30), "26 NOV", font=font(SANS_B, 15), fill=RED, anchor="ma")
    d.text((55, 48), "2026", font=font(SANS_B, 15), fill=RED, anchor="ma")
    d.text((55, 68), "ONE DAY", font=font(SANS_B, 9), fill=RED, anchor="ma")
    save(img, "t_stamp.png")


def build_rule_v():
    img = tile(1, 420)
    d = ImageDraw.Draw(img)
    d.line([(0, 0), (0, 419)], fill=(200, 192, 172, 255), width=1)
    save(img, "t_rule_v.png")


def build_grain():
    import random
    rnd = random.Random(20261126)
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    px = img.load()
    for y in range(256):
        for x in range(256):
            if rnd.random() < 0.05:
                px[x, y] = (0, 0, 0, 18)
    save(img, "grain_256.png")


def main():
    os.makedirs(ASSETS, exist_ok=True)
    build_masthead()
    build_headline()
    build_stats()
    build_columns()
    build_crypto()
    build_footer()
    build_hero_before()
    build_hero_after()
    build_map()
    build_datecheck()
    build_timeline()
    build_stamp()
    build_rule_v()
    build_grain()
    print("assets done")


if __name__ == "__main__":
    main()
