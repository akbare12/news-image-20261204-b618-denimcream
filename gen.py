#!/usr/bin/env python3
"""Render the denim-and-cream Friday 4 December 2026 news image (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
DENIM = (29, 58, 95)
DENIM_D = (18, 38, 66)
DENIM_L = (52, 92, 138)
CREAM = (243, 233, 210)
PAPER = (251, 246, 233)
INK = (26, 35, 50)
RUST = (194, 84, 43)
TEAL = (42, 127, 127)
MUSTARD = (217, 164, 65)
GREY = (92, 102, 118)
LAND = (116, 138, 164)
LAND2 = (140, 160, 150)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"]


def font(size, bold=False):
    names = (["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"] if bold
             else ["DejaVuSans.ttf", "LiberationSans-Regular.ttf"])
    for d in FONT_DIRS:
        for n in names:
            p = d + n
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_box(draw, x, y, w, text, fnt, fill, leading, max_lines=9):
    for line in wrap(draw, text, fnt, w)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, x, y, num, fill=RUST, r=13):
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill)
    f = font(13 if num < 10 else 11, True)
    t = str(num)
    tw = draw.textlength(t, font=f)
    draw.text((x + r - tw / 2, y + r - 8), t, font=f, fill=(255, 255, 255))


HEROES = [
    (1, "INDONESIA · PAPUA — OFFICIAL", "64 DEAD AFTER PAPUA UNREST",
     "Police announced Friday: 62 dead in Papua plus 2 in Kendari, 69 injured and "
     "11,111 displaced; Wamena alone recorded 39 deaths. The main unrest was Dec 1–2. "
     "Reuters · AP"),
    (2, "RUSSIA · NUCLEAR WEAPONS SITE — OFFICIAL", "5 KILLED AT SAROV CENTRE",
     "Thursday-night blast disclosed Friday: a gunpowder charge exploded at a "
     "conventional ammunition facility. Fire put out, radiation normal, no public "
     "threat. Reuters · AP"),
    (5, "IRAN · HORMUZ — CLAIM, NOT VERIFIED", "IRGC: 3 TANKERS HIT MINES",
     "IRGC claimed Friday three tankers struck mines overnight and burned — two north "
     "of Khasab, one near Musandam. No ship names or casualties given. AP · Arab News"),
]

CARDS = [
    (3, "UKRAINE · WAR", "EXPLOSIVES PLANT HIT",
     "Kyiv: Sverdlov plant, Dzerzhinsk, struck overnight; Arsenal 53 targeted. Reuters · Ukraine GS"),
    (4, "GAZA · AID", "CAMPS: DISASTER ZONES",
     "Winter committee Fri urges move to higher ground; 22,500 tents hit Thu. Anadolu·ANTARA"),
    (6, "RUSSIA · UK/FRANCE", "TRANSCRIPT ROW GROWS",
     "UK envoy Casey: Burnham–Macron transcript fake; Paris summons Russian official. Reuters·AP"),
    (7, "UNITED STATES · JOBS", "PAYROLLS FALL 6,000",
     "Nov vs +90,000 forecast; jobless 4.1%→4.0% as workforce shrank. Oct revised +144,000. Reuters · BLS"),
    (8, "INDIA · RATES", "RBI HIKES 50 BP TO 6.00%",
     "MPC voted 5–1; Oct inflation 6.09%, above 6% ceiling. Calibrated tightening stays. RBI · Reuters"),
    (9, "MARKETS · CRYPTO", "BITCOIN TESTS $50,000",
     "About $51,100 Friday, lowest since Aug 2024; US spot BTC ETFs lost $715.6m Thu. CoinDesk · Reuters"),
    (10, "TECH · OPENAI", "REVENUE FLAT ~$50BN",
     "WSJ: annualised to Nov flat ~2 months, ~20% below Q4 target; Nvidia −4% early. WSJ·Investopedia"),
    (11, "SOUTH KOREA · COURTS", "YOON: 30→23 YEARS",
     "Seoul appeals court in North Korea drone / martial-law case; Kim 23 yrs, Yeo 10 yrs. Reuters · Yonhap"),
    (12, "NORTH KOREA · SUBMARINE", "SUB NEARS FINAL STAGE",
     "Seoul intel: 8,700-ton boat exterior in final construction; reactor unclear. Reuters·Yonhap"),
    (13, "SAUDI ARABIA · HOUTHI", "HOUTHI MISSILE STOPPED",
     "Air defence stops Houthi missile toward Riyadh Fri, 2nd straight night. Al Jazeera·SPA"),
]

ALSO = [
    (14, "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027–28 — OECD · Reuters"),
    (15, "EU duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex"),
    (16, "Mercosur leaders meet in Montevideo amid Milei–Lula tension — Reuters · CNA"),
    (17, "Abby Choi ex-husband + 2 ex-in-laws jailed for life, Hong Kong — AP · BBC"),
    (18, "Ethiopia parliament: amended constitution effective Dec 8 — Abay/Fana · EBC"),
    (19, "Paris: ~40 states target Russia 'shadow fleet', fuel-ship sanctions — Reuters · Le Monde"),
    (20, "Estonia: will close Baltic to Russia if it attacks EU/NATO — RND · DW"),
    (21, "Kyiv mourning day; power sometimes 700 MW of 1,600 MW needed — Reuters · SRN"),
    (22, "4 Syrian officers' bodies reach Damascus; died Thu in Saudi — SANA · MEE"),
    (23, "Trump: Putin unlikely at Florida G20 Dec 14–15; Russia sends senior official — AP · NYP"),
    (24, "Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters · AP"),
    (25, "Japan weighs ¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan — Reuters"),
    (26, "France to back EU Tesla assisted-driving authorisation; vote Dec 15 — Reuters"),
    (27, "6 EU public banks plan at least €500m defence infrastructure funds — Reuters · Euronext"),
    (28, "Tesla sends assisted-driving upgrade to some China models Friday — Reuters · CNC"),
    (29, "Kioxia files US listing draft; buyback up to 25%, ¥2.2tn — Reuters · Morningstar"),
    (30, "AirAsia carbon surcharge RM2–RM15 on intl flights from Jan 15 — Reuters · AFP"),
    (31, "Sensex +429.57 (0.52%) to 83,796.94; Nifty 25,698.90 — BusinessLine · TradeBrains"),
    (32, "STOXX 600 −0.25% to 654.91 at 08:00 GMT after 6 rises — Reuters · Sharecast"),
    (33, "Brent ~$93, gold ~$3,735/oz Friday amid US–Iran tension — Moneycontrol · BL"),
    (34, "Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254 — BBC · F1i"),
    (35, "Real Madrid extend captain Valverde to 30 June 2031 — Real Madrid · Reuters"),
    (36, "Andhra 204/5 beat Punjab 203/8; first Syed Mushtaq Ali final — IANS"),
    (37, "KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters · ESPNcricinfo"),
    (38, "Amarinder Singh quits BJP, rejoins Congress after 5 years — BusinessLine · Devdiscourse"),
    (39, "Esther Wanja Muthoni back in Kenya with baby; lashes verdict quashed Nov 28 — People Daily"),
    (40, "M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomon Is, 10 km deep — USGS"),
    (41, "Baroda 167/3 beat Vidarbha 162 by 7 wkts; final vs Andhra Sunday — Hollywoodbets"),
]

DATE_CHECK = [
    "González returns to Venezuela",
    "Carney: Canada misses 2030 emissions target; Bill C-39",
    "Kyiv mall attack kills 4",
    "Nepal: 3,915 missing declared dead",
    "WMO: strongest El Niño since 1950 warning",
    "Kim Jong Un ends China visit, flies home",
    "Jensen Huang Senate chip testimony",
    "500 Gaza stabilisation troops claim",
    "Drone hits CARE office, Nyala",
    "UBS: 3,302 billionaires, $19.7tn",
    "Europa Clipper Earth flyby 20:14 UTC",
    "One-tanker Hormuz claim (3-ship claim also Dec 1)",
    "Houthi debris injures 4 in Riyadh",
    "22,500 Gaza tents figure announced",
]

STATS = [
    ("64", "Papua-linked deaths announced"),
    ("−6,000", "US November payrolls"),
    ("6.00%", "India repo rate after hike"),
    ("$50k", "Bitcoin level tested"),
    ("23 yrs", "Yoon's reduced sentence"),
    ("8,700t", "N. Korea submarine"),
]

# Simplified continent outlines as (lon, lat) polygons.
LANDMASSES = [
    [(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,73),(-75,62),(-65,50),(-70,44),(-74,40),(-76,35),(-81,31),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-78,8),(-83,15),(-90,14),(-95,16),(-102,18),(-105,20),(-110,24),(-114,30),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
    [(-58,64),(-45,60),(-32,68),(-22,70),(-28,80),(-50,80),(-58,76)],
    [(-78,8),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-27),(-52,-33),(-58,-39),(-62,-41),(-65,-45),(-68,-50),(-69,-54),(-71,-54),(-73,-46),(-73,-37),(-71,-30),(-70,-20),(-75,-15),(-79,-8),(-80,-4),(-77,4)],
    [(-17,15),(-16,21),(-13,28),(-9,32),(-6,35),(3,37),(10,37),(15,32),(22,33),(30,31),(34,28),(38,22),(43,12),(51,12),(48,5),(42,-5),(40,-15),(36,-22),(33,-27),(26,-34),(19,-35),(17,-29),(15,-22),(13,-12),(9,-1),(9,4),(-8,5),(-13,8)],
    [(-9,37),(-9,43),(-2,44),(-5,48),(0,50),(5,53),(8,57),(14,55),(20,55),(24,60),(26,66),(31,70),
     (50,69),(70,72),(90,75),(110,74),(130,72),(150,70),(170,67),(178,65),(170,60),(160,55),
     (156,51),(142,50),(141,45),(140,40),(135,35),(129,33),(122,31),(120,25),(114,22),(110,20),
     (109,15),(107,9),(104,8),(101,6),(100,9),(98,15),(94,17),(91,22),(88,22),(86,20),(83,17),
     (80,13),(77,8),(75,12),(72,19),(68,23),(64,25),(59,25),(57,27),(54,26),(51,28),(48,30),
     (50,25),(55,24),(59,22),(55,17),(48,14),(43,12),(39,20),(35,28),(34,31),(36,36),(30,36),
     (27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(0,39),(-2,37)],
    [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(150,-22),(146,-19),(143,-15),(142,-11),(140,-17),(136,-15),(135,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
]
ISLANDS = [(-3,54,4),(138,37,3),(141,40,3),(100,0,5),(110,-3,5),(120,-2,4),(131,-3,5),(140,-4,6),(47,-19,3),(172,-42,3)]
PINS = {1:(140,-4),2:(52,60),3:(36,50),4:(33,29),5:(57,24),6:(0,50),7:(-99,39),8:(78,20),9:(-32,24),10:(-123,38),11:(121,31),12:(132,42),13:(46,23)}


def draw_map(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=CREAM)
    draw.text((x0 + 10, y0 + 6), "WHERE IT HAPPENED — 13 MAIN STORIES, NUMBERED PINS",
              font=font(11, True), fill=DENIM_D)
    mx0, my0, mx1, my1 = x0 + 8, y0 + 26, x1 - 8, y1 - 6

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (84 - lat) / 144 * (my1 - my0))

    for poly in LANDMASSES:
        draw.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND, outline=DENIM_L)
    for lon, lat, r in ISLANDS:
        cx, cy = proj(lon, lat)
        draw.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6],
                     fill=LAND2, outline=DENIM_L)
    for num, (lon, lat) in PINS.items():
        cx, cy = proj(lon, lat)
        badge(draw, cx - 10, cy - 10, num, fill=RUST if num in (1, 2, 5) else DENIM, r=10)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Left vertical denim masthead rail.
    d.rectangle([0, 0, 132, 986], fill=DENIM)
    d.rectangle([120, 0, 132, 986], fill=RUST)
    rail = Image.new("RGBA", (986, 126), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rail)
    rd.text((26, 14), "WORLD NEWS", font=font(44, True), fill=CREAM)
    rd.text((28, 66), "FRIDAY 4 DECEMBER 2026  ·  41 STORIES  ·  DATE-CHECKED",
            font=font(24, True), fill=MUSTARD)
    img.paste(rail.rotate(90, expand=True), (0, 0), rail.rotate(90, expand=True))
    d = ImageDraw.Draw(img)

    # Top-middle: ten main cards, 2 columns x 5 rows.
    gx, gy, gw, gh = 132, 0, 400, 364
    cw, ch = gw / 2, gh / 5
    for i, (num, tag, head, deck) in enumerate(CARDS):
        cx, cy = gx + (i % 2) * cw, gy + (i // 2) * ch
        dark = (i // 2) % 2 == 1
        d.rectangle([cx, cy, cx + cw, cy + ch],
                    fill=DENIM if dark else PAPER,
                    outline=(214, 202, 176))
        badge(d, cx + 6, cy + 4, num, fill=RUST if dark else TEAL, r=10)
        d.text((cx + 31, cy + 7), tag, font=font(9, True),
               fill=MUSTARD if dark else RUST)
        d.text((cx + 7, cy + 25), head, font=font(13, True),
               fill=CREAM if dark else INK)
        text_box(d, cx + 7, cy + 41, cw - 13, deck, font(10),
                 CREAM if dark else (52, 62, 78), 10, 3)

    # Top-right: three stacked heroes.
    hx, hw = 532, 492
    hh = 364 / 3
    for i, (num, tag, head, deck) in enumerate(HEROES):
        cy = i * hh
        bg = CREAM if i < 2 else (246, 220, 200)
        d.rectangle([hx, cy, hx + hw, cy + hh], fill=bg, outline=DENIM_L)
        badge(d, hx + 12, cy + 12, num, fill=RUST, r=16)
        d.text((hx + 52, cy + 15), tag, font=font(12, True), fill=RUST)
        d.text((hx + 14, cy + 38), head, font=font(23, True), fill=DENIM_D)
        text_box(d, hx + 14, cy + 66, hw - 28, deck, font(13), (52, 62, 78), 16, 3)

    # Middle: cream map + cream numbers strip.
    draw_map(d, 132, 364, 760, 584)
    d.rectangle([760, 364, 1024, 584], fill=PAPER, outline=(214, 202, 176))
    d.text((772, 372), "NUMBERS OF THE DAY", font=font(13, True), fill=DENIM_D)
    for i, (big, small) in enumerate(STATS):
        sx = 770 + (i % 3) * 86
        sy = 398 + (i // 3) * 92
        d.text((sx, sy), big, font=font(20, True), fill=RUST)
        text_box(d, sx, sy + 30, 80, small, font(11, True), INK, 13, 3)

    # Bottom-left: ALSO columns 14-41 on light ground.
    d.rectangle([132, 584, 752, 986], fill=PAPER, outline=(214, 202, 176))
    d.rectangle([132, 584, 752, 612], fill=RUST)
    d.text((142, 590), "ALSO TODAY — STORIES 14–41", font=font(14, True), fill=(255, 255, 255))
    cols = [ALSO[0:10], ALSO[10:19], ALSO[19:28]]
    for ci, col in enumerate(cols):
        cx = 140 + ci * 206
        for ri, (num, txt) in enumerate(col):
            cy = 616 + ri * 37
            d.text((cx, cy), str(num), font=font(11, True), fill=RUST)
            text_box(d, cx + 24, cy, 176, txt, font(10), INK, 11, 3)

    # Bottom-right: denim DATE CHECK quarantine box.
    d.rectangle([752, 584, 1024, 986], fill=DENIM_D)
    d.text((764, 592), "DATE CHECK", font=font(19, True), fill=MUSTARD)
    d.text((764, 616), "NOT Friday news — Thursday 3 Dec,", font=font(11, True), fill=CREAM)
    d.text((764, 630), "kept out of stories 1–41:", font=font(11, True), fill=CREAM)
    y = 652
    for item in DATE_CHECK:
        y = text_box(d, 764, y, 248, "• " + item, font(10), CREAM, 12, 2) + 3
    d.text((764, 962), "Friday developments only above.", font=font(10, True), fill=MUSTARD)

    # Ticker.
    d.rectangle([0, 986, 1024, 1024], fill=MUSTARD)
    d.text((12, 996),
           "FRI 4 DEC 2026  •  41 STORIES  •  HORMUZ = CLAIM  •  SAROV: RADIATION NORMAL  •  "
           "PAPUA: DEC 1–2  •  SOURCES ON EVERY STORY",
           font=font(13, True), fill=DENIM_D)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print(out, img.size)


if __name__ == "__main__":
    main()
