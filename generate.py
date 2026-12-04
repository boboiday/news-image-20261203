#!/usr/bin/env python3
"""Generate the dense newspaper front page for Thursday 3 December 2026.

Deterministic: fixed seed, no timestamps, no network. Renders entry.png
(1024x1024, cream paper) from the story data embedded below. All headlines
and summaries were written for this edition from the verified facts.
"""
import random
from PIL import Image, ImageDraw, ImageFont

random.seed(20261203)

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (179, 38, 30)
NAVY = (31, 58, 95)
GREY = (90, 86, 78)
LINE = (120, 112, 96)
SKY = (214, 230, 238)
SEA = (178, 205, 222)

FDIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FDIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS_C = lambda s: font("DejaVuSansCondensed.ttf", s)
SANS_CB = lambda s: font("DejaVuSansCondensed-Bold.ttf", s)


def wrap(d, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill=INK, leading=None, max_lines=None):
    if leading is None:
        leading = fnt.size + 2
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def person(d, x, y, s, shirt, skin=(232, 190, 150), hair=(40, 30, 22)):
    """Simple flat figure: head + torso, standing at (x, y) baseline."""
    r = s * 0.32
    d.ellipse([x - r, y - s * 1.9, x + r, y - s * 1.9 + 2 * r], fill=skin)
    d.pieslice([x - r * 1.05, y - s * 1.9, x + r * 1.05, y - s * 1.9 + 2 * r],
               180, 360, fill=hair)
    d.rounded_rectangle([x - s * 0.42, y - s * 1.25, x + s * 0.42, y],
                        radius=int(s * 0.12), fill=shirt)
    d.rectangle([x - s * 0.42, y, x - s * 0.10, y + s * 0.55], fill=(52, 52, 58))
    d.rectangle([x + s * 0.10, y, x + s * 0.42, y + s * 0.55], fill=(52, 52, 58))


# ---------------------------------------------------------------- data
DATE_LONG = "Thursday 3 December 2026"
KICKER = "THE WORLD ON ONE PAGE"
COUNT_LINE = "59 STORIES  ·  7 REGIONS  ·  13 FIELDS  ·  ALL FROM THIS THURSDAY"
FIELD_LINE = ("Conflict 9  ·  Politics 9  ·  Markets 5  ·  Technology 5  ·  Diplomacy 5  ·  "
              "Climate 5  ·  Economy 4  ·  Sport 3  ·  Crime 3  ·  Culture 3  ·  Science 3  ·  "
              "Weather 4  ·  Migration 1")

LEADS = [
    dict(num=1, badge="CLAIM · IRNA", cat="CONFLICT · STRAIT OF HORMUZ",
         headline="Tehran vows to break US blockade after tanker hits mine in Hormuz",
         summary=("Iran vows to break the US naval blockade after a tanker struck a sea mine "
                  "in the Strait of Hormuz; US forces intercept drones and Brent crude "
                  "jumps to $95.43 a barrel."),
         visual="ship", lat=26.5, lon=56.3, region="Middle East"),
    dict(num=2, badge="CONFIRMED · YONHAP", cat="DIPLOMACY · BEIJING",
         headline="Kim ends three-day state visit to China and takes the train home",
         summary=("Kim Jong Un ends his first state visit after talks, a banquet and tea "
                  "with Xi, and takes the train home via Tianjin; Seoul's spy agency "
                  "expects him back on Thursday."),
         visual="train", lat=39.9, lon=116.4, region="Asia"),
    dict(num=3, badge="CONFIRMED · AFP", cat="CLIMATE · GLOBAL",
         headline="November passes 2C of warming — a first for any month",
         summary=("Preliminary Copernicus data puts November 2.05C above pre-industrial "
                  "levels, the first month ever past 2C — but one month, not the "
                  "long-term Paris average."),
         visual="thermo", lat=51.45, lon=-0.97, region="Global"),
    dict(num=4, badge="CONFIRMED · REUTERS", cat="TECHNOLOGY · WASHINGTON",
         headline="Nvidia chief grilled in Senate over AI chips reaching China",
         summary=("Jensen Huang faces bipartisan questions on how advanced AI chips reached "
                  "China via Singapore-based Megaspeed; he says he did not believe it "
                  "was diverting chips."),
         visual="cyber", lat=38.9, lon=-77.0, region="Americas"),
    dict(num=5, badge="CONFIRMED · REUTERS", cat="MARKETS · NEW YORK",
         headline="Bitcoin dives 11% to a two-year low",
         summary=("Bitcoin falls 11.22% to $52,263, briefly dipping below $51,000, as $2.56bn "
                  "of positions are liquidated in a day; Ethereum slips to $1,610."),
         visual="chart_line", lat=40.7, lon=-74.0, region="Global"),
]

PICTURES = [
    dict(num=6, badge="CONFIRMED · AFP", cat="CONFLICT · RIYADH",
         headline="Houthi debris strikes Riyadh tower",
         summary="Houthi debris hits a Riyadh tower; four hurt.",
         visual="tower", lat=24.7, lon=46.7, region="Middle East"),
    dict(num=7, badge="CONFIRMED · KYIV INDEPENDENT", cat="CONFLICT · KYIV",
         headline="Russian attacks kill 33 in Ukraine",
         summary="33 killed and 124 injured in Russian attacks.",
         visual="strike", lat=50.45, lon=30.52, region="Europe"),
    dict(num=8, badge="REPORTED · DEMOCRACY NOW!", cat="WEATHER · GAZA",
         headline="Storm floods 20,000 tents in Gaza",
         summary="20,000 tents flood amid Gaza's health crisis.",
         visual="storm", lat=31.5, lon=34.45, region="Middle East"),
    dict(num=9, badge="CONFIRMED · REUTERS", cat="POLITICS · NEW DELHI",
         headline="India passes quota and seat laws",
         summary="Seats expand; more reserved for women.",
         visual="courthouse", lat=28.6, lon=77.2, region="Asia"),
    dict(num=10, badge="CONFIRMED · YONHAP", cat="POLITICS · SEOUL",
         headline="Korea marks martial-law anniversary",
         summary="Lee marks martial law's second anniversary.",
         visual="flags", lat=37.57, lon=126.98, region="Asia"),
    dict(num=11, badge="CONFIRMED · REUTERS", cat="POLITICS · WASHINGTON",
         headline="Trump signs sweeping permitting bill",
         summary="Signed into law on Thursday.",
         visual="summit", lat=38.9, lon=-77.0, region="Americas"),
    dict(num=12, badge="CONFIRMED · AP", cat="POLITICS · WASHINGTON",
         headline="Senate votes to free Epstein files",
         summary="Unanimous vote to force more releases.",
         visual="courthouse", lat=38.9, lon=-77.0, region="Americas"),
    dict(num=13, badge="REPORTED · CLOUDFLARE", cat="TECHNOLOGY · SAN FRANCISCO",
         headline="Tech warns AI nears breaking encryption",
         summary="Firms warn AI nears breaking encryption.",
         visual="cyber", lat=37.77, lon=-122.42, region="Global"),
    dict(num=14, badge="CONFIRMED · SALESFORCE", cat="MARKETS · SAN FRANCISCO",
         headline="Salesforce beats, then slides 4.9%",
         summary="Beats estimates, then slides 4.9% on guidance.",
         visual="chart_bar", lat=37.77, lon=-122.42, region="Americas"),
    dict(num=15, badge="REPORTED · DEMOCRACY NOW!", cat="MIGRATION · MAURITANIA",
         headline="224 migrants die off Mauritania",
         summary="Boat sinks en route to the Spanish islands.",
         visual="ship", lat=20.9, lon=-17.0, region="Africa"),
    dict(num=16, badge="CONFIRMED · AFP", cat="CLIMATE · PARIS",
         headline="France records its hottest year ever",
         summary="Hottest year ever: 15C average in 2026.",
         visual="thermo", lat=48.85, lon=2.35, region="Europe"),
    dict(num=17, badge="CONFIRMED · UN", cat="CONFLICT · NYALA",
         headline="Drone hits UN guesthouse in Darfur",
         summary="Drone hits guesthouse with UN staff inside.",
         visual="strike", lat=12.05, lon=24.88, region="Africa"),
    dict(num=18, badge="REPORTED · AFP", cat="CONFLICT · TIMIKA",
         headline="Papua riot death toll rises to 10",
         summary="Toll reaches 10; troops deploy in Timika.",
         visual="strike", lat=-4.55, lon=136.89, region="Oceania"),
    dict(num=19, badge="CONFIRMED · NASA", cat="SCIENCE · EARTH FLYBY",
         headline="Europa Clipper completes Earth flyby",
         summary="Passes 3,200 km off Africa at 20:14 UTC.",
         visual="spacecraft", lat=-5.0, lon=45.0, region="Global"),
    dict(num=20, badge="CONFIRMED · CNN", cat="WEATHER · NEPAL",
         headline="Nepal declares 3,915 flood missing dead",
         summary="3,915 missing in August floods counted dead.",
         visual="flood", lat=27.7, lon=85.3, region="Asia"),
    dict(num=21, badge="CONFIRMED · GEOSCIENCE AUSTRALIA", cat="WEATHER · QUEENSLAND",
         headline="M5.3 quake shakes Queensland coast",
         summary="Tremor off Mackay rattles 1,100 km of coast.",
         visual="quake", lat=-21.1, lon=149.2, region="Oceania"),
    dict(num=22, badge="CONFIRMED · DMC", cat="WEATHER · SRI LANKA",
         headline="Sri Lanka flood toll passes 350",
         summary="355 dead, 366 missing; 1.1m in shelters.",
         visual="flood", lat=6.9, lon=79.9, region="Asia"),
    dict(num=23, badge="CONFIRMED · US LABOR", cat="ECONOMY · WASHINGTON",
         headline="Jobless claims fall to 181,000, a 1969 low",
         summary="Claims fall to 181,000, lowest since 1969.",
         visual="jobs", lat=38.9, lon=-77.0, region="Americas"),
]

BRIEFS = [
    ("Americas", "Washington: Supreme Court justices appear sceptical of state bans on semiautomatic guns"),
    ("Americas", "Florida carries out its 21st execution of 2026"),
    ("Americas", "Washington: Trump administration proposes school-lunch rules to cut sugar, defines ultra-processed food"),
    ("Americas", "Trump says he is 'very happy' with Defence Secretary Hegseth, denies replacement reports"),
    ("Americas", "US appeals court clears way for Nidal Hasan's execution, overturning a stay"),
    ("Americas", "Washington: Trump AI task force meets signers of the administration's AI accord"),
    ("Americas", "Sanders calls AI a 'national emergency', seeks Ban Artificial Superintelligence Act"),
    ("Americas", "Ottawa: Carney concedes Canada will miss Trudeau-era climate targets"),
    ("Americas", "Poilievre travels to Washington to address Canadian American Business Council"),
    ("Americas", "Brazil: GDP contracts 0.4% in Q3, first quarterly fall since 2021"),
    ("Americas", "Cuba: residents brave the sea to scavenge a sunken cargo ship"),
    ("Europe", "Brussels: Commission says Meta failed to spot scam ads under Digital Services Act"),
    ("Europe", "Sheffield: three Britons charged over bid to enter MoD-linked Steelworks site"),
    ("Europe", "Moscow says it shot down 918 Ukrainian drones overnight, 66 near Moscow"),
    ("Europe", "Lugano: OSCE summit flares as Germany summons Russian ambassador over Kyiv embassy damage"),
    ("Europe", "Paris: France records its hottest year ever in 2026, 15C average"),
    ("Europe", "London: Tottenham draw 1-1 with Fulham, 60,616 in attendance"),
    ("Europe", "London: The Strokes to headline BST Hyde Park; Eagles' Sphere run passes 1m tickets"),
    ("Middle East", "Tehran demands US-Israeli aggression be 'categorically condemned' at UN"),
    ("Middle East", "Gaza: man dies of wounds as shelling and demolitions continue despite ceasefire"),
    ("Middle East", "Netanyahu lets Gaza reconstruction start before Hamas disarms"),
    ("Middle East", "Khartoum welcomes UAE exit from Quad mediation group with US, Saudi Arabia, Egypt"),
    ("Middle East", "Brent settles at $95.43, WTI $86.99, on Hormuz mine fears"),
    ("Asia", "Beijing: Caixin services activity expands faster in November, staffing falls"),
    ("Asia", "China unearths 'oldest complete' iron armour in 2,200-year-old Qin tomb"),
    ("Asia", "Seoul: China unlikely to have accepted North Korea's nuclear status, Yonhap reports"),
    ("Asia", "New Delhi: India and US hold 'positive' talks on a trade pact"),
    ("Asia", "Dhaka: Hasina says she will not return 16 Dec, but later in the month"),
    ("Asia", "Mumbai: Tech Mahindra to deploy Gemini Enterprise to 50,000 staff"),
    ("Asia", "Suphan Buri: gunman kills pregnant woman, wounds boy, 10, in mall shooting"),
    ("Africa", "Abuja: Nigeria rejects US pressure to delegitimise the ICC at The Hague"),
    ("Global", "UN: strongest El Nino ever recorded set to peak in Dec-Jan"),
    ("Global", "November breached 2C of warming, scientists alarmed, NPR reports"),
    ("Global", "Ethereum falls 2.11% to $1,610.25 as crypto liquidations pass $2.56bn"),
    ("Global", "Berlin: BSI urges quick move to quantum-safe cryptography; 8 tech firms back US guidance"),
    ("Global", "JWST finds most distant 'Little Red Dot', CW-LRD-z10, from the universe's first 500m years"),
]

TIMELINE = [
    ("Overnight", "Russia downs 918 drones overnight"),
    ("06:12", "Storm floods 20,000 Gaza tents"),
    ("09:40", "Houthi debris hits Riyadh tower"),
    ("11:05", "Huang testifies in the Senate"),
    ("13:28", "India passes delimitation bill"),
    ("15:47", "Senate votes on Epstein files"),
    ("17:20", "Trump signs permitting bill"),
    ("21:55", "Bitcoin plunges below $53,000"),
]

NUMBERS = [
    ("Brent crude, $/barrel", "$95.43"),
    ("Bitcoin plunge in 24h", "-11.2%"),
    ("November warming", "2.05C"),
    ("US jobless claims", "181,000"),
    ("Sri Lanka flood dead", "355"),
    ("Ukrainian drones downed", "918"),
]

REGION_COUNTS = [("AMERICAS", 16), ("EUROPE", 9), ("MIDDLE EAST", 8), ("ASIA", 12),
                 ("AFRICA", 3), ("OCEANIA", 2), ("GLOBAL", 9)]

DATE_CHECK_LEFT = ("Left out as older news: two tankers struck sea mines Tue night (1 Dec); "
                   "10 killed in Kyiv (2 Dec); Michael Caine, 93, and Warren Buffett, 96, died "
                   "(1 Dec); Drake's three albums released 15 May. Dropped as unverifiable: a "
                   "claim Iran threatened US AI data centres.")
DATE_CHECK_NEXT = ("Not yet: strongest El Nino on record set to peak Dec-Jan (WMO forecast); "
                   "US November jobs report due Fri 4 Dec.")

FOOTER_SOURCES = ("Reuters, AFP, AP, BBC, Al Jazeera, Yonhap, The Hindu, SBS News, Kyiv Independent, "
                  "Democracy Now!, NPR, CBS News, Deutsche Welle, Haaretz, UN/WMO, Caixin, Billboard, "
                  "ESPN, NASA, DMC, ADA Derana, Geoscience Australia, US Labor.")
FOOTER_LEGEND = ("Badges: CONFIRMED = 2+ outlets  ·  REPORTED = one outlet  ·  CLAIM = one side's claim. "
                 "Original drawings. First reported Thu 3 Dec 2026.")


# ---------------------------------------------------------------- scenes
def scene_ship(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    d.rectangle([x0, int(y0 + (y1 - y0) * 0.68), x1, y1], fill=SEA)
    # tanker hull + bridge tower
    d.polygon([(x0 + 8, y1 - 22), (x1 - 8, y1 - 22), (x1 - 18, y1 - 12),
               (x0 + 18, y1 - 12)], fill=(60, 60, 66))
    d.rectangle([x0 + 14, y1 - 44, x0 + 44, y1 - 22], fill=(200, 60, 40))
    d.rectangle([x0 + 20, y1 - 54, x0 + 38, y1 - 44], fill=(240, 240, 235))
    d.rectangle([x0 + 26, y1 - 70, x0 + 32, y1 - 54], fill=(60, 60, 66))
    # mine + blast spray
    mx, my = x1 - 26, y1 - 30
    d.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=INK)
    for dx, dy in [(-8, -4), (8, -4), (-6, 5), (7, 5), (0, -8)]:
        d.line([mx, my, mx + dx, my + dy], fill=INK, width=2)
    d.ellipse([mx - 12, my - 16, mx + 12, my - 2], outline=(255, 200, 60), width=2)
    d.line([x0 + 6, y1 - 8, x1 - 6, y1 - 8], fill=(255, 255, 255), width=2)


def scene_tower(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(232, 222, 200))
    cx = (x0 + x1) // 2
    # twin towers
    d.rectangle([cx - 26, y0 + 18, cx - 8, y1 - 6], fill=(90, 110, 130))
    d.rectangle([cx + 8, y0 + 26, cx + 26, y1 - 6], fill=(70, 90, 110))
    for yy in range(y0 + 24, y1 - 10, 7):
        d.rectangle([cx - 24, yy, cx - 10, yy + 3], fill=(220, 225, 230))
        d.rectangle([cx + 10, yy, cx + 24, yy + 3], fill=(200, 208, 215))
    # debris burst + smoke between towers
    d.ellipse([cx - 12, y0 + 6, cx + 12, y0 + 26], fill=(255, 170, 40))
    d.ellipse([cx - 6, y0 + 10, cx + 6, y0 + 22], fill=(255, 220, 90))
    for dx, dy in [(-16, 4), (16, 2), (-12, 12), (14, 12)]:
        d.line([cx, y0 + 16, cx + dx, y0 + 16 + dy], fill=INK, width=2)
    d.ellipse([cx - 30, y0 + 2, cx - 14, y0 + 16], fill=(120, 118, 112))
    d.ellipse([cx + 14, y0 + 2, cx + 30, y0 + 16], fill=(120, 118, 112))


def scene_cyber(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(24, 30, 44))
    # chip
    cw, ch = (x1 - x0) // 2, (y1 - y0) // 2
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.rectangle([cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2],
                fill=(40, 180, 120), outline=(120, 255, 190), width=2)
    d.rectangle([cx - cw // 4, cy - ch // 4, cx + cw // 4, cy + ch // 4],
                fill=(24, 30, 44), outline=(120, 255, 190))
    for i in range(4):
        px = cx - cw // 2 + 6 + i * (cw - 12) // 3
        d.line([px, cy - ch // 2, px, cy - ch // 2 - 6], fill=(120, 255, 190), width=2)
        d.line([px, cy + ch // 2, px, cy + ch // 2 + 6], fill=(120, 255, 190), width=2)
    # circuit dots + lock
    for gx, gy in [(x0 + 10, y0 + 8), (x1 - 14, y0 + 10), (x0 + 12, y1 - 12), (x1 - 12, y1 - 14)]:
        d.ellipse([gx - 3, gy - 3, gx + 3, gy + 3], fill=(255, 200, 60))
    lx, ly = x1 - 22, y1 - 24
    d.rectangle([lx - 6, ly, lx + 6, ly + 9], fill=(255, 200, 60))
    d.arc([lx - 5, ly - 7, lx + 5, ly + 1], 180, 360, fill=(255, 200, 60), width=2)


def scene_chart_line(d, x0, y0, x1, y1, down=True):
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    d.rectangle([x0, y0, x1, y1], outline=LINE)
    pts = []
    n = 7
    for i in range(n):
        px = x0 + 8 + i * (x1 - x0 - 16) // (n - 1)
        frac = i / (n - 1)
        py = y0 + 10 + int((y1 - y0 - 24) * (frac if down else 1 - frac) ** 1.4)
        pts.append((px, py))
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=RED, width=3)
    for p in pts:
        d.ellipse([p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2], fill=RED)
    d.line([x0 + 4, y1 - 8, x1 - 4, y1 - 8], fill=GREY, width=1)
    d.text((x0 + 6, y0 + 3), "BTC", font=SANS_B(8), fill=RED)


def scene_chart_bar(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    d.rectangle([x0, y0, x1, y1], outline=LINE)
    vals = [0.55, 0.8, 0.65, 1.0, 0.45]
    bw = (x1 - x0 - 14) // 5
    for i, v in enumerate(vals):
        bx = x0 + 7 + i * bw
        bh = int((y1 - y0 - 16) * v)
        col = RED if i == 4 else NAVY
        d.rectangle([bx, y1 - 6 - bh, bx + bw - 4, y1 - 6], fill=col)
    d.line([x0 + 4, y1 - 6, x1 - 4, y1 - 6], fill=GREY, width=1)


def scene_strike(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(58, 52, 48))
    # damaged building silhouettes
    d.polygon([(x0 + 6, y1 - 6), (x0 + 6, y0 + 22), (x0 + 26, y0 + 14),
               (x0 + 26, y1 - 6)], fill=(30, 28, 26))
    d.rectangle([x0 + 32, y0 + 30, x0 + 58, y1 - 6], fill=(40, 38, 34))
    for wy in range(y0 + 26, y1 - 12, 9):
        d.rectangle([x0 + 10, wy, x0 + 18, wy + 4], fill=(255, 200, 80))
    # blast + smoke
    bx, by = x1 - 22, y0 + 18
    d.ellipse([bx - 12, by - 10, bx + 12, by + 12], fill=(255, 170, 40))
    d.ellipse([bx - 6, by - 5, bx + 6, by + 6], fill=(255, 220, 90))
    d.ellipse([bx - 26, by - 22, bx - 8, by - 8], fill=(110, 105, 98))
    d.ellipse([bx + 4, by - 26, bx + 24, by - 10], fill=(110, 105, 98))
    d.line([x0 + 4, y1 - 4, x1 - 4, y1 - 4], fill=(255, 170, 40), width=2)


def scene_storm(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(70, 80, 95))
    # rain clouds
    d.ellipse([x0 + 6, y0 + 6, x0 + 34, y0 + 20], fill=(40, 44, 54))
    d.ellipse([x0 + 24, y0 + 2, x0 + 56, y0 + 18], fill=(52, 56, 68))
    d.ellipse([x1 - 40, y0 + 8, x1 - 8, y0 + 22], fill=(40, 44, 54))
    # rain streaks
    for i in range(9):
        rx = x0 + 6 + i * ((x1 - x0 - 12) // 8)
        d.line([rx, y0 + 24, rx - 3, y0 + 34], fill=(170, 200, 230), width=2)
    # flooded tents
    d.rectangle([x0, y0 + (y1 - y0) * 3 // 5, x1, y1], fill=(120, 150, 180))
    for tx in (x0 + 12, (x0 + x1) // 2 - 8, x1 - 34):
        d.polygon([(tx, y1 - 22), (tx + 10, y1 - 36), (tx + 20, y1 - 22)],
                  fill=(235, 225, 200), outline=(120, 100, 70))
    d.line([x0 + 4, y1 - 10, x1 - 4, y1 - 10], fill=(255, 255, 255), width=2)


def scene_courthouse(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    cx = (x0 + x1) // 2
    half = (x1 - x0) // 2 - 4
    # pediment + columns (scaled to box width)
    d.polygon([(cx - half, y0 + 16), (cx + half, y0 + 16), (cx, y0 + 4)],
              fill=(240, 235, 220))
    d.rectangle([cx - half, y0 + 16, cx + half, y0 + 20], fill=(200, 190, 170))
    for i in range(4):
        px = cx - half + 2 + i * ((2 * half - 8) // 3)
        d.rectangle([px, y0 + 20, px + 5, y1 - 14], fill=(245, 242, 235))
    d.rectangle([x0 + 6, y1 - 14, x1 - 6, y1 - 8], fill=(200, 190, 170))
    d.rectangle([x0 + 6, y1 - 8, x1 - 6, y1 - 4], fill=(170, 158, 135))
    # gavel
    d.line([x1 - 26, y0 + 8, x1 - 12, y0 + 20], fill=(120, 80, 40), width=3)
    d.rectangle([x1 - 28, y0 + 6, x1 - 18, y0 + 12], fill=(120, 80, 40))


def scene_flags(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # two figures shaking hands between flags
    d.line([x0 + 12, y0 + 8, x0 + 12, y1 - 8], fill=INK, width=2)
    d.line([x1 - 12, y0 + 8, x1 - 12, y1 - 8], fill=INK, width=2)
    d.polygon([(x0 + 12, y0 + 8), (x0 + 30, y0 + 13), (x0 + 12, y0 + 18)], fill=RED)
    d.polygon([(x1 - 12, y0 + 8), (x1 - 30, y0 + 13), (x1 - 12, y0 + 18)], fill=NAVY)
    d.ellipse([x0 + 14, y0 + 10, x0 + 18, y0 + 14], fill=(255, 255, 255))
    s = max(12, int((y1 - y0) * 0.36))
    person(d, (x0 + x1) // 2 - 12, y1 - 8, s, NAVY)
    person(d, (x0 + x1) // 2 + 12, y1 - 8, s, (120, 40, 40))
    d.line([(x0 + x1) // 2 - 6, y1 - 8 - int(s * 1.1), (x0 + x1) // 2 + 6,
            y1 - 8 - int(s * 1.1)], fill=(232, 190, 150), width=3)


def scene_summit(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(228, 220, 200))
    # flags
    d.line([x0 + 10, y0 + 6, x0 + 10, y0 + 20], fill=INK, width=2)
    d.polygon([(x0 + 10, y0 + 6), (x0 + 24, y0 + 10), (x0 + 10, y0 + 14)], fill=RED)
    d.line([x1 - 10, y0 + 6, x1 - 10, y0 + 20], fill=INK, width=2)
    d.polygon([(x1 - 10, y0 + 6), (x1 - 24, y0 + 10), (x1 - 10, y0 + 14)], fill=NAVY)
    # three seated figures (scaled to box), then the table over their legs
    s = max(12, int((y1 - y0) * 0.32))
    for i, shirt in enumerate([NAVY, RED, (40, 90, 60)]):
        px = x0 + 16 + i * ((x1 - x0 - 32) // 2)
        person(d, px, y1 - 14, s, shirt)
    d.rectangle([x0 + 8, y1 - 26, x1 - 8, y1 - 14], fill=(120, 70, 40))
    d.rectangle([x0 + 8, y1 - 14, x1 - 8, y1 - 8], fill=(90, 50, 30))


def scene_train(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # station roof + green train
    d.polygon([(x0 + 4, y0 + 10), (x1 - 4, y0 + 10), (x1 - 14, y0 + 2), (x0 + 14, y0 + 2)],
              fill=(150, 60, 50))
    d.rectangle([x0 + 8, y1 - 34, x1 - 8, y1 - 14], fill=(40, 110, 70))
    d.rectangle([x0 + 8, y1 - 40, x1 - 8, y1 - 34], fill=(30, 90, 58))
    for i in range(5):
        wx = x0 + 14 + i * ((x1 - x0 - 28) // 5)
        d.rectangle([wx, y1 - 30, wx + 12, y1 - 20], fill=(210, 235, 245))
    for i in range(4):
        wx = x0 + 16 + i * ((x1 - x0 - 32) // 4)
        d.ellipse([wx, y1 - 14, wx + 8, y1 - 6], fill=INK)
    # two figures on the platform + red carpet (scaled to box height)
    s = max(14, int((y1 - y0) * 0.27))
    person(d, x0 + 22, y1 - 30, s, NAVY)
    person(d, x0 + 40, y1 - 30, s, (120, 40, 40))
    d.rectangle([x0 + 8, y1 - 8, x1 - 8, y1 - 4], fill=RED)


def scene_thermo(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(250, 235, 220))
    # globe
    cx, cy, r = (x0 + x1) // 2 - 8, (y0 + y1) // 2, min(x1 - x0, y1 - y0) // 3
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 150, 200))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=2)
    d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=(60, 140, 80), width=3)
    d.ellipse([cx - r // 2, cy - r // 2, cx + 2, cy + r // 3], fill=(60, 140, 80))
    # thermometer + 2C label
    tx = x1 - 16
    d.rounded_rectangle([tx - 3, y0 + 8, tx + 3, y1 - 12], radius=3, fill=(255, 255, 255),
                        outline=RED, width=2)
    d.ellipse([tx - 6, y1 - 16, tx + 6, y1 - 4], fill=RED)
    d.rectangle([tx - 1, y0 + 14, tx + 1, y1 - 10], fill=RED)
    d.text((x0 + 6, y0 + 4), "+2.05C", font=SANS_B(10), fill=RED)


def scene_spacecraft(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(16, 20, 34))
    # stars
    for sx, sy in [(x0 + 8, y0 + 8), (x0 + 22, y0 + 16), (x1 - 14, y0 + 10),
                   (x1 - 26, y0 + 26), (x0 + 14, y1 - 12), (x1 - 10, y1 - 16)]:
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    # Earth arc bottom-left, kept inside the box
    d.ellipse([x0 - 2, y1 - 24, x0 + 30, y1 + 8], fill=(70, 130, 200))
    d.ellipse([x0 - 2, y1 - 24, x0 + 30, y1 + 8], outline=(140, 200, 240), width=2)
    # probe: gold body + panels + dish
    cx, cy = (x0 + x1) // 2 + 8, (y0 + y1) // 2 - 4
    d.rectangle([cx - 22, cy - 3, cx - 6, cy + 3], fill=(50, 90, 160))
    d.rectangle([cx - 6, cy - 6, cx + 8, cy + 6], fill=(230, 190, 60))
    d.rectangle([cx + 8, cy - 3, cx + 26, cy + 3], fill=(50, 90, 160))
    d.polygon([(cx + 26, cy - 8), (cx + 34, cy), (cx + 26, cy + 8)], fill=(240, 240, 235))
    d.line([cx - 6, cy + 6, cx - 2, cy + 14], fill=(200, 200, 200), width=2)
    d.text((x0 + 6, y0 + 4), "3,200 km", font=SANS_B(8), fill=(255, 255, 255))


def scene_flood(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(120, 130, 120))
    # mountain + houses half-submerged
    d.polygon([(x0, y0 + 20), (x0 + 26, y0 + 2), (x0 + 52, y0 + 20)], fill=(90, 100, 90))
    d.polygon([(x0 + 14, y0 + 20), (x0 + 26, y0 + 2), (x0 + 38, y0 + 20)], fill=(240, 240, 235))
    d.rectangle([x0, y0 + (y1 - y0) * 3 // 5, x1, y1], fill=(110, 140, 180))
    for hx in (x0 + 8, (x0 + x1) // 2 - 10, x1 - 30):
        d.rectangle([hx, y1 - 26, hx + 20, y1 - 12], fill=(200, 120, 60))
        d.polygon([(hx - 2, y1 - 26), (hx + 10, y1 - 36), (hx + 22, y1 - 26)],
                  fill=(140, 50, 40))
    d.line([x0 + 4, y1 - 8, x1 - 4, y1 - 8], fill=(255, 255, 255), width=2)
    d.line([x0 + 10, y1 - 14, x1 - 14, y1 - 14], fill=(200, 220, 240), width=1)


def scene_quake(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(232, 222, 200))
    # cracked ground + leaning houses
    d.polygon([(x0 + 4, y1 - 6), (x0 + 20, y1 - 30), (x0 + 34, y1 - 6)], fill=(150, 60, 50))
    d.polygon([(x0 + 36, y1 - 6), (x0 + 56, y1 - 34), (x0 + 72, y1 - 6)], fill=(170, 80, 60))
    d.line([x0 + 28, y1 - 6, x0 + 34, y1 - 22], fill=INK, width=2)
    d.line([x0 + 44, y1 - 6, x0 + 40, y1 - 18], fill=INK, width=2)
    # seismograph zigzag (scaled to box width)
    zx, zy = x0 + 6, y0 + 12
    step = max(4, (x1 - x0 - 14) // 7)
    pts = [(zx, zy + 6)]
    for i, dy in enumerate([0, -8, 8, -10, 10, -6, 6, 0]):
        pts.append((zx + 6 + i * step, zy + 6 + dy))
    d.line(pts, fill=RED, width=2)
    d.text((x1 - 34, y0 + 4), "M5.3", font=SANS_B(10), fill=RED)


def scene_jobs(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    d.rectangle([x0, y0, x1, y1], outline=LINE)
    # office block + down arrow + briefcase
    d.rectangle([x0 + 8, y0 + 14, x0 + 34, y1 - 6], fill=NAVY)
    for wy in range(y0 + 18, y1 - 10, 8):
        d.rectangle([x0 + 12, wy, x0 + 18, wy + 4], fill=(200, 215, 235))
        d.rectangle([x0 + 24, wy, x0 + 30, wy + 4], fill=(200, 215, 235))
    d.polygon([(x1 - 30, y0 + 8), (x1 - 18, y0 + 8), (x1 - 18, y0 + 22),
               (x1 - 12, y0 + 22), (x1 - 24, y0 + 36), (x1 - 36, y0 + 22),
               (x1 - 30, y0 + 22)], fill=(40, 140, 70))
    d.rectangle([x1 - 34, y1 - 20, x1 - 14, y1 - 8], fill=(120, 70, 40))
    d.rectangle([x1 - 30, y1 - 24, x1 - 18, y1 - 20], fill=(120, 70, 40))
    d.text((x0 + 6, y0 + 2), "181,000", font=SANS_B(9), fill=(40, 140, 70))


SCENES = {
    "ship": scene_ship, "tower": scene_tower, "cyber": scene_cyber,
    "chart_line": scene_chart_line, "chart_bar": scene_chart_bar,
    "strike": scene_strike, "storm": scene_storm, "courthouse": scene_courthouse,
    "flags": scene_flags, "summit": scene_summit, "train": scene_train,
    "thermo": scene_thermo, "spacecraft": scene_spacecraft, "flood": scene_flood,
    "quake": scene_quake, "jobs": scene_jobs,
}


def draw_scene(d, kind, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], outline=LINE)
    SCENES[kind](d, x0 + 1, y0 + 1, x1 - 1, y1 - 1)


# ---------------------------------------------------------------- world map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-80, 73),
     (-75, 62), (-65, 60), (-55, 52), (-60, 45), (-70, 42), (-75, 35), (-80, 32),
     (-85, 30), (-90, 30), (-97, 26), (-105, 20), (-95, 16), (-85, 12), (-80, 8),
     (-90, 14), (-105, 20), (-110, 23), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-58, 64), (-45, 60), (-30, 68), (-20, 70), (-30, 76), (-55, 76), (-60, 74)],
    [(-80, 8), (-75, 10), (-65, 10), (-60, 8), (-52, 5), (-50, 0), (-40, -5),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -45), (-70, -55),
     (-73, -40), (-72, -20), (-78, -5), (-81, 0)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (43, 11), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20),
     (32, -28), (25, -34), (18, -35), (15, -27), (12, -18), (9, -1), (9, 4),
     (-8, 5), (-15, 10)],
    [(0, 35), (10, 37), (15, 40), (20, 40), (28, 36), (30, 36), (36, 36),
     (43, 38), (48, 40), (50, 45), (55, 50), (60, 55), (65, 60), (70, 68),
     (75, 72), (90, 75), (110, 75), (130, 72), (150, 70), (170, 67), (180, 65),
     (178, 60), (162, 55), (158, 50), (142, 45), (140, 40), (130, 35), (127, 33),
     (120, 25), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 15), (77, 8), (75, 12), (72, 20), (66, 25), (60, 25), (55, 26),
     (50, 29), (48, 30), (44, 29), (40, 30), (36, 36), (30, 36), (26, 38),
     (22, 37), (18, 40), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 36),
     (-6, 36), (-9, 38), (-9, 43), (-2, 48), (-5, 50), (0, 50), (2, 52),
     (5, 55), (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 60),
     (30, 62), (25, 65), (20, 68), (15, 70), (12, 66), (5, 60)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10), (125, -8),
     (130, -3), (135, 0), (140, -2), (141, -8), (135, -8), (130, -5), (120, -2),
     (110, 0), (105, 2), (100, 5)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41), (143, 43),
     (145, 44), (142, 42), (140, 39), (137, 37), (133, 35)],
]


def project(lon, lat, x0, y0, x1, y1):
    px = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    py = y0 + (78.0 - lat) / 136.0 * (y1 - y0)
    return px, py


# ---------------------------------------------------------------- layout
def section_label(d, x, y, text):
    d.rectangle([x, y, x + 4, y + 11], fill=RED)
    d.text((x + 8, y - 1), text, font=SANS_B(11), fill=INK)
    return y + 15


def badge_line(d, x, y, story, width):
    """Returns y after the badge/category line."""
    bf = SANS_B(8)
    bw = d.textlength(story["badge"], font=bf) + 8
    d.rectangle([x, y, x + bw, y + 11], fill=RED if story["badge"].startswith("CLAIM") else NAVY)
    d.text((x + 4, y + 1), story["badge"], font=bf, fill=(255, 255, 255))
    d.text((x + bw + 5, y + 1), story["cat"], font=SANS_B(8), fill=GREY)
    return y + 14


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 16
    RX = W - MX

    # ---- masthead
    d.rectangle([0, 0, W, 5], fill=RED)
    d.text((MX, 12), KICKER, font=SANS_B(13), fill=RED)
    d.text((RX - d.textlength("No. 59", font=SANS_B(11)), 13), "No. 59",
           font=SANS_B(11), fill=GREY)
    d.text((MX, 26), DATE_LONG, font=SERIF_B(40), fill=INK)
    d.text((MX, 74), COUNT_LINE, font=SANS_B(12), fill=INK)
    d.text((MX, 90), FIELD_LINE, font=SANS(9), fill=GREY)
    d.line([MX, 106, RX, 106], fill=INK, width=2)

    # ---- UTC timeline strip
    y = 112
    d.text((MX, y), "THE DAY IN UTC", font=SANS_B(10), fill=RED)
    slot_w = (RX - MX) // 8
    for i, (t, label) in enumerate(TIMELINE):
        sx = MX + i * slot_w + 4
        d.line([sx - 2, y + 12, sx - 2, y + 34], fill=LINE, width=1)
        d.text((sx, y + 12), t, font=SANS_B(9), fill=RED)
        for j, ln in enumerate(wrap(d, label, SANS(8), slot_w - 10)):
            d.text((sx, y + 23 + j * 9), ln, font=SANS(8), fill=INK)
    d.line([MX, 152, RX, 152], fill=LINE, width=1)

    # ---- lead 1 (full width)
    y = 158
    lead = LEADS[0]
    scene_w, scene_h = 300, 96
    draw_scene(d, lead["visual"], MX, y, MX + scene_w, y + scene_h)
    tx = MX + scene_w + 10
    yy = badge_line(d, tx, y + 2, lead, RX - tx)
    yy = text_block(d, tx, yy + 1, wrap(d, lead["headline"], SANS_B(16), RX - tx),
                    SANS_B(16), leading=19, max_lines=2)
    text_block(d, tx, yy + 2, wrap(d, lead["summary"], SANS(11), RX - tx),
               SANS(11), leading=14, max_lines=3)
    y += 100

    # ---- leads 2-5 in a 2x2 grid
    cell_w = (RX - MX - 8) // 2
    cell_h = 64
    for i, st in enumerate(LEADS[1:]):
        cx = MX + (i % 2) * (cell_w + 8)
        cy = y + (i // 2) * (cell_h + 6)
        sw = 108
        draw_scene(d, st["visual"], cx, cy, cx + sw, cy + cell_h)
        tx = cx + sw + 7
        tw = cell_w - sw - 7
        yy = badge_line(d, tx, cy + 1, st, tw)
        yy = text_block(d, tx, yy, wrap(d, st["headline"], SANS_B(11), tw),
                        SANS_B(11), leading=13, max_lines=2)
        text_block(d, tx, yy, wrap(d, st["summary"], SANS(8), tw),
                   SANS(8), leading=10, max_lines=2)
    y += 2 * cell_h + 6 + 8

    # ---- picture stories: 6 columns x 3 rows
    y = section_label(d, MX, y, "IN PICTURES  ·  18 STORIES")
    pic_w = (RX - MX - 5 * 6) // 6
    pic_h = 70
    for i, st in enumerate(PICTURES):
        px = MX + (i % 6) * (pic_w + 6)
        py = y + (i // 6) * (pic_h + 6)
        d.text((px, py), "%d" % st["num"], font=SANS_B(10), fill=RED)
        d.text((px + 16, py), st["cat"], font=SANS_B(7), fill=GREY)
        sw = 52
        draw_scene(d, st["visual"], px, py + 13, px + sw, py + 13 + 50)
        tx = px + sw + 4
        tw = pic_w - sw - 4
        yy = text_block(d, tx, py + 13,
                        wrap(d, st["headline"], SANS_B(9), tw),
                        SANS_B(9), leading=11, max_lines=3)
        text_block(d, tx, yy + 1,
                   wrap(d, st["summary"], SANS(8), tw),
                   SANS(8), leading=10, max_lines=2)
    y += 3 * pic_h + 2 * 6 + 6

    # ---- world map + numbers
    y = section_label(d, MX, y, "WHERE IT HAPPENED")
    map_x0, map_y0 = MX, y
    map_x1, map_y1 = 640, y + 100
    d.rectangle([map_x0, map_y0, map_x1, map_y1], fill=(226, 234, 240))
    d.rectangle([map_x0, map_y0, map_x1, map_y1], outline=LINE)
    for poly in CONTINENTS:
        pts = [project(lon, lat, map_x0 + 4, map_y0 + 4, map_x1 - 4, map_y1 - 4)
               for lon, lat in poly]
        d.polygon(pts, fill=(196, 188, 164), outline=(120, 112, 96))
    # pins with jitter for shared coordinates; circles first, then numbers
    seen = {}
    pin_xy = []
    for st in LEADS + PICTURES:
        key = (st["lat"], st["lon"])
        k = seen.get(key, 0)
        seen[key] = k + 1
        px, py = project(st["lon"], st["lat"], map_x0 + 4, map_y0 + 4,
                         map_x1 - 4, map_y1 - 4)
        px += (k % 3 - 1) * 9
        py += (k // 3) * 9 - 4
        pin_xy.append((px, py, str(st["num"])))
    for px, py, num in pin_xy:
        r = 7
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255))
    for px, py, num in pin_xy:
        d.text((px - d.textlength(num, font=SANS_B(7)) / 2, py - 5),
               num, font=SANS_B(7), fill=(255, 255, 255))
    # region counts under the map
    rc = "   ".join("%s %d" % (name, n) for name, n in REGION_COUNTS)
    d.text((MX, map_y1 + 4), rc, font=SANS_B(9), fill=INK)
    # numbers panel (right of map)
    nx = 656
    d.text((nx, y - 1), "THE DAY IN NUMBERS", font=SANS_B(10), fill=RED)
    ny = y + 14
    for label, val in NUMBERS:
        d.text((nx, ny), val, font=SANS_B(14), fill=INK)
        d.text((nx + 92, ny + 3), label, font=SANS(9), fill=GREY)
        ny += 19
    y = map_y1 + 20

    # ---- briefs: 4 columns x 9 rows
    y = section_label(d, MX, y, "ALSO ON THURSDAY  ·  36 BRIEFS")
    col_w = (RX - MX - 3 * 10) // 4
    row_h = 17
    for i, (region, text) in enumerate(BRIEFS):
        col, row = divmod(i, 9)
        bx = MX + col * (col_w + 10)
        by = y + row * row_h
        num = 24 + i
        d.text((bx, by), "%d." % num, font=SANS_B(8), fill=RED)
        lines = wrap(d, text, SANS_C(8), col_w - 20)
        text_block(d, bx + 18, by, lines, SANS_C(8), leading=9, max_lines=2)
    y += 9 * row_h + 4

    # ---- date check box
    d.rectangle([MX, y, RX, y + 46], outline=RED, width=1)
    d.rectangle([MX, y, MX + 92, y + 13], fill=RED)
    d.text((MX + 5, y + 2), "DATE CHECK", font=SANS_B(9), fill=(255, 255, 255))
    yy = y + 16
    yy = text_block(d, MX + 5, yy, wrap(d, DATE_CHECK_LEFT, SANS(8), RX - MX - 10),
                    SANS(8), leading=10, max_lines=2)
    text_block(d, MX + 5, yy, wrap(d, DATE_CHECK_NEXT, SANS(8), RX - MX - 10),
               SANS(8), leading=10, max_lines=1)
    y += 52

    # ---- footer
    d.line([MX, y, RX, y], fill=INK, width=1)
    y += 4
    y = text_block(d, MX, y, wrap(d, "Sources: " + FOOTER_SOURCES, SANS(8), RX - MX),
                   SANS(8), leading=10, max_lines=2)
    text_block(d, MX, y, wrap(d, FOOTER_LEGEND, SANS(8), RX - MX),
               SANS(8), leading=10, max_lines=1)
    print("final y:", y)

    img.save("entry.png", optimize=True)
    return img


if __name__ == "__main__":
    render()
    print("rendered entry.png")
