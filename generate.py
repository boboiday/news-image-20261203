#!/usr/bin/env python3
"""Generate the front page for Thursday 3 December 2026.

Dense newspaper front page, 1024x1024, cream paper. All story data is
embedded below (52 stories first reported Thu 3 Dec 2026) so the build is
fully deterministic: fixed seed, no timestamps, no network, no randomness
from system time. Run: python3 generate.py -> writes entry.png next to it.
"""
import json
import os
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

# --- palette ---
PAPER = (247, 241, 222)
INK = (26, 26, 26)
RED = (169, 22, 22)
BLUE = (30, 58, 95)
MUTED = (107, 98, 82)
RULE = (26, 26, 26)
SKY = (207, 227, 238)
SEA = (176, 208, 224)
LAND = (232, 214, 172)
GREEN = (46, 110, 64)
GOLD = (176, 132, 32)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False, serif=False):
    path = SERIF_B if (serif and bold) else SERIF if serif else SANS_B if bold else SANS
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill=INK, leading=None, max_lines=None):
    if max_lines is not None:
        lines = lines[:max_lines]
    lh = leading if leading is not None else fnt.size + 2
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


# --- embedded story data (52 stories, first reported Thu 3 Dec 2026) ---
LEADS = [
    {"num": 1, "badge": "CLAIM \u00b7 IRNA", "cat": "CONFLICT \u00b7 STRAIT OF HORMUZ",
     "headline": "Iran vows to break US naval blockade as Hormuz mines sink oil rally fears",
     "summary": "Tehran vows to break the US naval blockade after a tanker hit a sea mine in the Strait; US forces intercept drones and Brent crude jumps to $95.43.",
     "visual": "ship", "lat": 26.5, "lon": 56.3},
    {"num": 2, "badge": "CONFIRMED \u00b7 AFP", "cat": "CONFLICT \u00b7 RIYADH",
     "headline": "Houthi missile debris tears into Riyadh tower",
     "summary": "Debris from an intercepted Houthi missile hits the Taawanyah Tower in central Riyadh, the first strike to reach the capital's centre; four people hurt.",
     "visual": "tower", "lat": 24.7, "lon": 46.7},
    {"num": 3, "badge": "CONFIRMED \u00b7 REUTERS", "cat": "TECHNOLOGY \u00b7 WASHINGTON",
     "headline": "Nvidia's Huang grilled in Senate over chips reaching China",
     "summary": "Jensen Huang faces bipartisan questioning on how advanced AI chips reached China via Singapore-based Megaspeed; he says he did not believe it was diverting chips.",
     "visual": "cyber", "lat": 38.9, "lon": -77.0},
    {"num": 4, "badge": "CONFIRMED \u00b7 REUTERS", "cat": "MARKETS \u00b7 NEW YORK",
     "headline": "Bitcoin plunges 11% to a two-year low",
     "summary": "Bitcoin falls 11.22% to $52,263, briefly below $51,000, as $2.56bn of positions are liquidated in 24 hours; Ethereum slips to $1,610.",
     "visual": "chart_line", "lat": 40.7, "lon": -74.0},
]

PICTURES = [
    {"num": 5, "badge": "CONFIRMED \u00b7 KYIV INDEPENDENT", "cat": "CONFLICT \u00b7 KYIV",
     "headline": "Russian attacks kill 33 across Ukraine",
     "summary": "33 killed, 124 injured in a day of attacks, including an opera bassist.",
     "visual": "strike", "lat": 50.45, "lon": 30.52},
    {"num": 6, "badge": "REPORTED \u00b7 DEMOCRACY NOW!", "cat": "WEATHER \u00b7 GAZA",
     "headline": "Storm floods 20,000 tents in Gaza",
     "summary": "A storm floods 20,000 tents sheltering displaced Palestinians.",
     "visual": "storm", "lat": 31.5, "lon": 34.45},
    {"num": 7, "badge": "CONFIRMED \u00b7 REUTERS", "cat": "POLITICS \u00b7 NEW DELHI",
     "headline": "India passes delimitation and women's quota",
     "summary": "Parliament approves seat expansion and a women's quota.",
     "visual": "courthouse", "lat": 28.6, "lon": 77.2},
    {"num": 8, "badge": "CONFIRMED \u00b7 YONHAP", "cat": "POLITICS \u00b7 SEOUL",
     "headline": "Korea marks martial-law anniversary",
     "summary": "Lee marks the 2024 declaration anniversary; budget passes.",
     "visual": "flags", "lat": 37.57, "lon": 126.98},
    {"num": 9, "badge": "CONFIRMED \u00b7 REUTERS", "cat": "POLITICS \u00b7 WASHINGTON",
     "headline": "Trump signs sweeping permitting bill",
     "summary": "Trump signs the energy and infrastructure permitting bill.",
     "visual": "summit", "lat": 38.9, "lon": -77.0},
    {"num": 10, "badge": "CONFIRMED \u00b7 AP", "cat": "POLITICS \u00b7 WASHINGTON",
     "headline": "Senate votes to release more Epstein files",
     "summary": "Senate votes unanimously to force release of more files.",
     "visual": "courthouse", "lat": 38.9, "lon": -77.0},
    {"num": 11, "badge": "REPORTED \u00b7 CLOUDFLARE", "cat": "TECHNOLOGY \u00b7 SAN FRANCISCO",
     "headline": "Big tech warns AI nears breaking encryption",
     "summary": "Top tech firms warn AI nears breaking common encryption.",
     "visual": "cyber", "lat": 37.77, "lon": -122.42},
    {"num": 12, "badge": "CONFIRMED \u00b7 SALESFORCE", "cat": "MARKETS \u00b7 SAN FRANCISCO",
     "headline": "Salesforce beats, then slides 4.9%",
     "summary": "Revenue up 13% to $11.63bn; weak Q4 guidance hits shares.",
     "visual": "chart_bar", "lat": 37.77, "lon": -122.42},
    {"num": 13, "badge": "REPORTED \u00b7 DEMOCRACY NOW!", "cat": "MIGRATION \u00b7 MAURITANIA",
     "headline": "224 migrants die in shipwreck off Mauritania",
     "summary": "At least 224 migrants die as their boat sinks off Mauritania.",
     "visual": "ship", "lat": 20.9, "lon": -17.0},
    {"num": 14, "badge": "CONFIRMED \u00b7 AFP", "cat": "CLIMATE \u00b7 PARIS",
     "headline": "France records its hottest year ever",
     "summary": "France records its hottest year ever in 2026, averaging 15C.",
     "visual": "storm", "lat": 48.85, "lon": 2.35},
    {"num": 15, "badge": "CONFIRMED \u00b7 UN", "cat": "CONFLICT \u00b7 NYALA",
     "headline": "Drone hits UN guesthouse in Darfur",
     "summary": "A drone hits a guesthouse in Nyala while UN and NGO staff are inside.",
     "visual": "strike", "lat": 12.05, "lon": 24.88},
    {"num": 16, "badge": "REPORTED \u00b7 AFP", "cat": "CONFLICT \u00b7 TIMIKA",
     "headline": "Papua riot death toll rises to 10",
     "summary": "Death toll from Papua riots rises to 10; troops deploy in Timika.",
     "visual": "strike", "lat": -4.55, "lon": 136.89},
]

BRIEFS = [
    (17, "Washington: Supreme Court justices appear sceptical of state bans on semiautomatic guns"),
    (18, "Florida carries out its 21st execution of 2026"),
    (19, "Washington: Trump administration proposes school-lunch rules to cut sugar, defines ultra-processed food"),
    (20, "Trump says he is 'very happy' with Defence Secretary Hegseth, denies replacement reports"),
    (21, "US appeals court clears way for Nidal Hasan's execution, overturning a stay"),
    (22, "Washington: Trump AI task force meets signers of the administration's AI accord"),
    (23, "Sanders calls AI a 'national emergency', seeks Ban Artificial Superintelligence Act"),
    (24, "Ottawa: Carney concedes Canada will miss Trudeau-era climate targets"),
    (25, "Poilievre travels to Washington to address Canadian American Business Council"),
    (26, "Brazil: GDP contracts 0.4% in Q3, first quarterly fall since 2021"),
    (27, "Cuba: residents brave the sea to scavenge a sunken cargo ship"),
    (28, "Brussels: Commission says Meta failed to spot scam ads under Digital Services Act"),
    (29, "Sheffield: three Britons charged over bid to enter MoD-linked Steelworks site"),
    (30, "Moscow says it shot down 918 Ukrainian drones overnight, 66 near Moscow"),
    (31, "Lugano: OSCE summit flares as Germany summons Russian ambassador over Kyiv embassy damage"),
    (32, "Paris: France records its hottest year ever in 2026, 15C average"),
    (33, "London: Tottenham draw 1-1 with Fulham, 60,616 in attendance"),
    (34, "London: The Strokes to headline BST Hyde Park; Eagles' Sphere run passes 1m tickets"),
    (35, "Tehran demands US-Israeli aggression be 'categorically condemned' at UN"),
    (36, "Gaza: man dies of wounds as shelling and demolitions continue despite ceasefire"),
    (37, "Netanyahu lets Gaza reconstruction start before Hamas disarms"),
    (38, "Khartoum welcomes UAE exit from Quad mediation group with US, Saudi Arabia, Egypt"),
    (39, "Brent settles at $95.43, WTI $86.99, on Hormuz mine fears"),
    (40, "Beijing: Caixin services activity expands faster in November, staffing falls"),
    (41, "China unearths 'oldest complete' iron armour in 2,200-year-old Qin tomb"),
    (42, "Seoul: China unlikely to have accepted North Korea's nuclear status, Yonhap reports"),
    (43, "New Delhi: India and US hold 'positive' talks on a trade pact"),
    (44, "Dhaka: Hasina says she will not return 16 Dec, but later in the month"),
    (45, "Mumbai: Tech Mahindra to deploy Gemini Enterprise to 50,000 staff"),
    (46, "Suphan Buri: gunman kills pregnant woman, wounds boy, 10, in mall shooting"),
    (47, "Abuja: Nigeria rejects US pressure to delegitimise the ICC at The Hague"),
    (48, "UN: strongest El Nino ever recorded set to peak in Dec-Jan"),
    (49, "November breached 2C of warming, scientists alarmed, NPR reports"),
    (50, "Ethereum falls 2.11% to $1,610.25 as crypto liquidations pass $2.56bn"),
    (51, "Berlin: BSI urges quick move to quantum-safe cryptography; 8 tech firms back US guidance"),
    (52, "JWST finds most distant 'Little Red Dot', CW-LRD-z10, from the universe's first 500m years"),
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
    ("$95.43", "Brent crude, $/barrel"),
    ("-11.2%", "Bitcoin plunge in 24h"),
    ("224", "Migrants dead off Mauritania"),
    ("33", "Killed in Russian attacks"),
    ("918", "Ukrainian drones shot down"),
    ("825tn", "South Korea budget, won"),
]

DATE_CHECK_LEFT = ("Left out as older news: tankers struck sea mines (Tue 1 Dec) \u00b7 "
                   "10 killed in Kyiv (2 Dec) \u00b7 Michael Caine, 93, and Warren Buffett, 96, died (1 Dec) \u00b7 "
                   "Drake's three albums released (15 May).")
DATE_CHECK_NOTYET = ("Not yet: strongest El Nino on record set to peak Dec-Jan (WMO forecast) \u00b7 "
                     "US November jobs report due Fri 4 Dec.")
FOOTER_SOURCES = ("Sources: Reuters, AFP, AP, BBC, Al Jazeera, Yonhap, The Hindu, SBS News, Kyiv Independent, "
                  "Democracy Now!, NPR, CBS News, Deutsche Welle, Haaretz, UN/WMO, Caixin, Billboard, ESPN. "
                  "First reported Thu 3 Dec 2026.")
FOOTER_LEGEND = ("Badges: CONFIRMED = 2+ outlets \u00b7 REPORTED = one outlet \u00b7 CLAIM = one side's claim \u00b7 "
                 "FORECAST = expected. Original drawings. 52 stories.")


# --- detailed flat-vector scene illustrations ---
# Each scene draws a small recognisable scene (sky, ground, buildings,
# people, objects) inside its box, never just symmetric shapes.

def person(d, x, y, s, shirt, skin=(214, 178, 140)):
    """Simple standing figure: head, torso, legs. s = height in px."""
    r = s * 0.16
    d.ellipse([x - r, y, x + r, y + 2 * r], fill=skin, outline=INK)
    d.rounded_rectangle([x - s * 0.22, y + 2 * r, x + s * 0.22, y + s * 0.62],
                        radius=2, fill=shirt, outline=INK)
    d.line([x - s * 0.2, y + s * 0.62, x - s * 0.2, y + s], fill=INK, width=2)
    d.line([x + s * 0.2, y + s * 0.62, x + s * 0.2, y + s], fill=INK, width=2)
    d.line([x - s * 0.22, y + s * 0.3, x - s * 0.38, y + s * 0.5], fill=shirt, width=2)
    d.line([x + s * 0.22, y + s * 0.3, x + s * 0.38, y + s * 0.5], fill=shirt, width=2)


def scene_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 26, y + 6, x + w - 6, y + 26], fill=(240, 200, 90))  # sun
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
    for i in range(4):  # waves
        wx = x + 6 + i * (w // 4)
        d.arc([wx, y + int(h * 0.66), wx + 22, y + int(h * 0.66) + 10], 180, 360, fill=(255, 255, 255), width=2)
    # tanker hull
    hx, hy = x + int(w * 0.12), y + int(h * 0.42)
    d.polygon([(hx, hy), (hx + int(w * 0.78), hy), (hx + int(w * 0.72), hy + 22),
               (hx + 6, hy + 22)], fill=(150, 40, 30), outline=INK)
    d.rectangle([hx + 8, hy - 14, hx + int(w * 0.3), hy], fill=(210, 210, 205), outline=INK)
    d.rectangle([hx + int(w * 0.55), hy - 10, hx + int(w * 0.68), hy], fill=(230, 225, 200), outline=INK)
    for i in range(3):  # containers
        cx = hx + int(w * 0.34) + i * 16
        d.rectangle([cx, hy - 12, cx + 14, hy], fill=[(60, 110, 160), (200, 120, 40), (70, 130, 70)][i], outline=INK)
    d.line([hx + int(w * 0.7), hy - 10, hx + int(w * 0.7), hy - 26], fill=INK, width=2)  # mast
    # mine in the water + smoke plume (kept inside the box)
    mx, my = x + int(w * 0.82), y + int(h * 0.78)
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(40, 40, 40), outline=INK)
    for a, b in [(-9, 0), (9, 0), (0, -9), (0, 9), (-6, -6), (6, 6)]:
        d.line([mx + a, my + b, mx + a * 1.8, my + b * 1.8], fill=INK, width=2)
    for i, r in enumerate([4, 6, 8]):
        cx = hx + int(w * 0.4)
        cy = hy - 14 - i * 8
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 120))


def scene_tower(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 8, y + 6, x + 24, y + 22], fill=(240, 200, 90))
    # street + small buildings
    d.rectangle([x, y + int(h * 0.78), x + w, y + h], fill=(150, 150, 145))
    d.rectangle([x + 4, y + int(h * 0.6), x + int(w * 0.2), y + int(h * 0.78)], fill=(120, 110, 100), outline=INK)
    d.rectangle([x + int(w * 0.82), y + int(h * 0.55), x + w - 4, y + int(h * 0.78)], fill=(110, 100, 95), outline=INK)
    # Taawanyah-style tower: tall slab with stepped crown
    tx, tw = x + int(w * 0.36), int(w * 0.3)
    d.rectangle([tx, y + int(h * 0.14), tx + tw, y + int(h * 0.78)], fill=(200, 205, 215), outline=INK)
    d.rectangle([tx + 4, y + int(h * 0.06), tx + tw - 4, y + int(h * 0.14)], fill=(180, 185, 200), outline=INK)
    for r in range(7):
        wy = y + int(h * 0.18) + r * 9
        for c in range(3):
            d.rectangle([tx + 5 + c * 11, wy, tx + 12 + c * 11, wy + 5], fill=(90, 120, 160))
    # impact burst + debris + smoke
    bx, by = tx + tw // 2, y + int(h * 0.3)
    for ang in range(0, 360, 30):
        import math
        ex = bx + int(16 * math.cos(math.radians(ang)))
        ey = by + int(16 * math.sin(math.radians(ang)))
        d.line([bx, by, ex, ey], fill=(220, 120, 30), width=3)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(255, 170, 60), outline=INK)
    for i, r in enumerate([4, 5, 6]):
        cx, cy = bx, by - 10 - i * 6
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(110, 110, 110))
    for dx, dy in [(14, 22), (-16, 30), (20, 38)]:
        d.rectangle([bx + dx, by + dy, bx + dx + 4, by + dy + 4], fill=(60, 60, 60))
    person(d, x + int(w * 0.12), y + int(h * 0.82), 14, (60, 110, 160))
    person(d, x + int(w * 0.9), y + int(h * 0.82), 14, (170, 60, 60))


def scene_cyber(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 54))
    # circuit traces
    for i in range(5):
        ty = y + 8 + i * (h // 6)
        d.line([x + 6, ty, x + w - 6, ty], fill=(70, 140, 180), width=1)
        d.ellipse([x + 6, ty - 3, x + 12, ty + 3], fill=(90, 200, 140))
    # chip in the centre
    cx, cy, cw, chh = x + w // 2 - 20, y + h // 2 - 16, 40, 32
    for i in range(4):
        d.line([cx + 6 + i * 10, cy - 8, cx + 6 + i * 10, cy], fill=(200, 200, 200), width=2)
        d.line([cx + 6 + i * 10, cy + chh, cx + 6 + i * 10, cy + chh + 8], fill=(200, 200, 200), width=2)
    d.rectangle([cx, cy, cx + cw, cy + chh], fill=(30, 90, 140), outline=(220, 220, 220), width=2)
    d.rectangle([cx + 10, cy + 8, cx + cw - 10, cy + chh - 8], fill=(180, 220, 240))
    d.text((cx + 15, cy + 11), "AI", font=font(11, bold=True), fill=INK)
    # shield + keyhole
    sx, sy = x + w - 30, y + h - 30
    d.polygon([(sx, sy), (sx + 18, sy), (sx + 18, sy + 12), (sx + 9, sy + 20), (sx, sy + 12)],
              fill=(240, 200, 60), outline=INK)
    d.ellipse([sx + 6, sy + 6, sx + 12, sy + 12], fill=INK)
    # binary digits
    for i, t in enumerate(["101", "010", "110"]):
        d.text((x + 8, y + h - 14 - i * 12), t, font=font(9), fill=(120, 200, 160))


def scene_chart_line(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    d.rectangle([x, y, x + w, y + h], outline=(180, 180, 170))
    # gridlines
    for i in range(1, 4):
        gy = y + i * h // 4
        d.line([x + 6, gy, x + w - 6, gy], fill=(220, 220, 210), width=1)
    # plunging red line
    pts = [(x + 8, y + 18), (x + int(w * 0.3), y + 26), (x + int(w * 0.5), y + 34),
           (x + int(w * 0.68), y + int(h * 0.55)), (x + int(w * 0.85), y + int(h * 0.78)),
           (x + w - 8, y + h - 14)]
    d.line(pts, fill=RED, width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=INK)
    d.text((x + 8, y + h - 22), "$52,263", font=font(11, bold=True), fill=RED)
    d.text((x + w - 46, y + 6), "-11.2%", font=font(11, bold=True), fill=RED)
    d.line([x + 6, y + h - 8, x + w - 6, y + h - 8], fill=INK, width=1)


def scene_chart_bar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    d.rectangle([x, y, x + w, y + h], outline=(180, 180, 170))
    bars = [("Q1", 30, GREEN), ("Q2", 44, GREEN), ("Q3", 58, GREEN), ("Q4", 34, RED)]
    bw = (w - 20) // 4
    for i, (lab, bh, col) in enumerate(bars):
        bx = x + 10 + i * bw
        d.rectangle([bx, y + h - 18 - bh, bx + bw - 6, y + h - 18], fill=col, outline=INK)
        d.text((bx + 1, y + h - 15), lab, font=font(8), fill=INK)
    d.text((x + 8, y + 4), "$11.63bn", font=font(11, bold=True), fill=INK)
    d.text((x + w - 44, y + 4), "-4.9%", font=font(11, bold=True), fill=RED)
    # down arrow
    ax, ay = x + w - 22, y + int(h * 0.45)
    d.line([ax, ay, ax, ay + 18], fill=RED, width=3)
    d.polygon([(ax - 6, ay + 12), (ax + 6, ay + 12), (ax, ay + 22)], fill=RED)


def scene_strike(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 60, 70))
    d.ellipse([x + w - 24, y + 6, x + w - 8, y + 22], fill=(230, 220, 180))
    # skyline
    base = y + int(h * 0.75)
    for i, bh in enumerate([26, 40, 30, 48, 22]):
        bx = x + 4 + i * (w // 5)
        d.rectangle([bx, base - bh, bx + w // 5 - 4, base], fill=(40, 40, 48), outline=(90, 90, 100))
        for wy in range(base - bh + 5, base - 4, 9):
            d.rectangle([bx + 4, wy, bx + 8, wy + 4], fill=(240, 200, 90))
    d.rectangle([x, base, x + w, y + h], fill=(90, 88, 84))
    # explosion burst over the skyline
    import math
    bx, by = x + int(w * 0.55), y + int(h * 0.35)
    for ang in range(0, 360, 24):
        ex = bx + int(20 * math.cos(math.radians(ang)))
        ey = by + int(20 * math.sin(math.radians(ang)))
        d.line([bx, by, ex, ey], fill=(255, 140, 40), width=3)
    d.ellipse([bx - 11, by - 11, bx + 11, by + 11], fill=(255, 190, 80), outline=INK)
    for i, r in enumerate([3, 4, 5]):
        cx, cy = bx, by - 6 - i * 4
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 70, 70))
    person(d, x + int(w * 0.12), base + 4, 16, (170, 60, 60))
    person(d, x + int(w * 0.85), base + 4, 16, (60, 110, 160))


def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 130, 145))
    # clouds
    for cx, cy, cr in [(20, 14, 12), (38, 10, 15), (w - 30, 16, 13), (w - 48, 10, 10)]:
        d.ellipse([x + cx - cr, y + cy - cr // 2, x + cx + cr, y + cy + cr // 2], fill=(230, 230, 230))
    # rain streaks
    for i in range(9):
        rx = x + 6 + i * (w // 9)
        d.line([rx, y + 34, rx - 4, y + 48], fill=(200, 220, 240), width=2)
    # flood water
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(90, 130, 170))
    for i in range(3):
        wx = x + 8 + i * (w // 3)
        d.arc([wx, y + int(h * 0.7), wx + 20, y + int(h * 0.7) + 8], 180, 360, fill=(255, 255, 255), width=2)
    # tents
    for i, tx in enumerate([12, w // 2 - 8, w - 34]):
        d.polygon([(x + tx, y + int(h * 0.62)), (x + tx + 12, y + int(h * 0.38)),
                   (x + tx + 24, y + int(h * 0.62))], fill=[(220, 180, 90), (190, 90, 70), (90, 140, 110)][i],
                  outline=INK)
        d.line([x + tx + 12, y + int(h * 0.38), x + tx + 12, y + int(h * 0.62)], fill=INK, width=1)
    person(d, x + int(w * 0.42), y + int(h * 0.68), 15, (60, 110, 160))


def scene_courthouse(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + 8, y + 6, x + 22, y + 20], fill=(240, 200, 90))
    # steps + base
    base = y + int(h * 0.8)
    for i in range(3):
        d.rectangle([x + 6, base + i * 4, x + w - 6, base + i * 4 + 4], fill=(170, 165, 155), outline=INK)
    # columns
    cx0, cw = x + int(w * 0.14), int(w * 0.1)
    for i in range(4):
        cx = cx0 + i * (w - 2 * int(w * 0.14) - cw) // 3
        d.rectangle([cx, y + int(h * 0.34), cx + cw, base], fill=(235, 230, 215), outline=INK)
        d.rectangle([cx - 2, y + int(h * 0.3), cx + cw + 2, y + int(h * 0.34)], fill=(220, 215, 200), outline=INK)
    # pediment
    d.polygon([(x + 6, y + int(h * 0.3)), (x + w // 2, y + int(h * 0.12)), (x + w - 6, y + int(h * 0.3))],
              fill=(225, 220, 205), outline=INK)
    d.ellipse([x + w // 2 - 6, y + int(h * 0.17), x + w // 2 + 6, y + int(h * 0.17) + 12], fill=(200, 170, 60), outline=INK)
    # door + gavel
    d.rectangle([x + w // 2 - 9, base - 22, x + w // 2 + 9, base], fill=(90, 60, 40), outline=INK)
    d.line([x + w - 24, base - 8, x + w - 10, base - 16], fill=(120, 80, 40), width=3)
    d.rectangle([x + w - 26, base - 14, x + w - 18, base - 8], fill=(120, 80, 40), outline=INK)
    # flag
    d.line([x + w - 8, y + 6, x + w - 8, y + int(h * 0.12)], fill=INK, width=2)
    d.polygon([(x + w - 8, y + 6), (x + w - 8 + 14, y + 9), (x + w - 8, y + 12)], fill=RED)


def scene_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + int(h * 0.75), x + w, y + h], fill=(120, 160, 100))
    # three flag poles with distinct flags
    flag_cols = [(200, 60, 60), (60, 110, 170), (240, 200, 60)]
    for i, col in enumerate(flag_cols):
        px = x + 14 + i * (w // 3)
        d.line([px, y + 10, px, y + int(h * 0.75)], fill=INK, width=2)
        d.polygon([(px, y + 10), (px + 24, y + 15), (px, y + 20)], fill=col, outline=INK)
        d.ellipse([px + 8, y + 13, px + 12, y + 17], fill=(255, 255, 255))
    # crowd figures at the base
    for i, shirt in enumerate([(170, 60, 60), (60, 110, 160), (60, 130, 80), (200, 140, 50)]):
        person(d, x + 12 + i * (w // 4), y + int(h * 0.78), 16, shirt)
    d.text((x + 6, y + h - 12), "825tn won", font=font(9, bold=True), fill=INK)


def scene_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 205))
    # window + curtains
    d.rectangle([x + 8, y + 6, x + w - 8, y + int(h * 0.4)], fill=SKY, outline=INK)
    d.rectangle([x + 8, y + 6, x + 18, y + int(h * 0.4)], fill=(170, 40, 40))
    d.rectangle([x + w - 18, y + 6, x + w - 8, y + int(h * 0.4)], fill=(170, 40, 40))
    # table
    ty = y + int(h * 0.62)
    d.rectangle([x + 10, ty, x + w - 10, ty + 8], fill=(120, 80, 40), outline=INK)
    d.rectangle([x + 16, ty + 8, x + 20, y + h - 4], fill=(100, 65, 30))
    d.rectangle([x + w - 20, ty + 8, x + w - 16, y + h - 4], fill=(100, 65, 30))
    # documents + pen
    d.rectangle([x + w // 2 - 12, ty - 6, x + w // 2 + 12, ty], fill=(255, 255, 255), outline=INK)
    d.line([x + w // 2 - 8, ty - 4, x + w // 2 + 8, ty - 4], fill=INK, width=1)
    # three seated figures behind the table
    for i, shirt in enumerate([(170, 60, 60), (60, 110, 160), (60, 130, 80)]):
        fx = x + int(w * 0.2) + i * int(w * 0.3)
        d.ellipse([fx - 8, ty - 26, fx + 8, ty - 10], fill=(214, 178, 140), outline=INK)
        d.rounded_rectangle([fx - 12, ty - 10, fx + 12, ty], radius=3, fill=shirt, outline=INK)
    # small flags on the table
    for i, col in enumerate([(200, 60, 60), (60, 110, 170)]):
        fx = x + 16 + i * 18
        d.line([fx, ty - 16, fx, ty], fill=INK, width=2)
        d.polygon([(fx, ty - 16), (fx + 12, ty - 13), (fx, ty - 10)], fill=col, outline=INK)


SCENES = {"ship": scene_ship, "tower": scene_tower, "cyber": scene_cyber,
          "chart_line": scene_chart_line, "chart_bar": scene_chart_bar,
          "strike": scene_strike, "storm": scene_storm, "courthouse": scene_courthouse,
          "flags": scene_flags, "summit": scene_summit}


# --- world map (coarse continent outlines, equirectangular) ---
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 62),
     (-60, 55), (-55, 47), (-70, 42), (-75, 35), (-80, 25), (-90, 20), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 48), (-140, 60), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-40, -10), (-35, -20), (-40, -30),
     (-50, -35), (-60, -40), (-70, -45), (-75, -30), (-75, -15), (-80, -5)],
    [(-10, 36), (-5, 44), (0, 50), (5, 58), (10, 60), (18, 56), (25, 60), (30, 65),
     (35, 68), (40, 60), (30, 55), (25, 50), (20, 45), (15, 40), (10, 38), (0, 36)],
    [(-10, 35), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 20), (45, 11),
     (50, 10), (45, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -25),
     (12, -15), (10, -5), (5, 5), (-5, 5), (-15, 10), (-17, 15)],
    [(40, 68), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72), (160, 70), (170, 66),
     (160, 60), (150, 55), (140, 45), (130, 40), (127, 35), (120, 30), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 10), (75, 8), (70, 20),
     (60, 25), (55, 28), (50, 30), (45, 35), (40, 40)],
    [(113, -22), (120, -15), (130, -12), (135, -12), (142, -11), (150, -20), (153, -27),
     (150, -37), (140, -38), (130, -32), (120, -35), (114, -30)],
]


def project(lon, lat, x, y, w, h):
    px = x + (lon + 180.0) / 360.0 * w
    py = y + (90.0 - lat) / 180.0 * h
    return px, py


def draw_map(d, x, y, w, h, stories):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 240), outline=INK)
    for cont in CONTINENTS:
        pts = [project(lon, lat, x, y, w, h) for lon, lat in cont]
        d.polygon(pts, fill=LAND, outline=(120, 100, 70))
    # pins; nudge duplicates, then repel overlapping pins so numbers stay readable
    seen = {}
    pts = []
    for s in stories:
        key = (round(s["lat"], 1), round(s["lon"], 1))
        n = seen.get(key, 0)
        seen[key] = n + 1
        px, py = project(s["lon"], s["lat"], x, y, w, h)
        px += (n % 2) * 10 - (n // 2) * 10
        py += (n // 2) * 10 - (n % 2) * 6
        pts.append([px, py])
    for _ in range(30):
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[i][0] - pts[j][0]
                dy = pts[i][1] - pts[j][1]
                dist = (dx * dx + dy * dy) ** 0.5
                if dist < 19:
                    if dist < 0.5:
                        dx, dy, dist = 1.0, 0.5, 1.1
                    push = (19 - dist) / 2.0
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] += ux * push
                    pts[i][1] += uy * push
                    pts[j][0] -= ux * push
                    pts[j][1] -= uy * push
                    pts[i][0] = min(max(pts[i][0], x + 9), x + w - 9)
                    pts[i][1] = min(max(pts[i][1], y + 9), y + h - 9)
                    pts[j][0] = min(max(pts[j][0], x + 9), x + w - 9)
                    pts[j][1] = min(max(pts[j][1], y + 9), y + h - 9)
    for s, (px, py) in zip(stories, pts):
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        tf = font(8, bold=True)
        tw = d.textlength(str(s["num"]), font=tf)
        d.text((px - tw / 2, py - 5), str(s["num"]), font=tf, fill=(255, 255, 255))


def section_head(d, text, x, y, w):
    f = font(11, bold=True)
    d.text((x, y), text, font=f, fill=RED)
    d.line([x + d.textlength(text, font=f) + 8, y + 6, x + w, y + 6], fill=RULE, width=1)
    return y + 16


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 14
    CW = W - 2 * MX

    # ---------- masthead ----------
    y = 6
    kf = font(13, bold=True)
    kicker = "T H E   W O R L D   O N   O N E   P A G E"
    d.text(((W - d.textlength(kicker, font=kf)) / 2, y), kicker, font=kf, fill=RED)
    y += 16
    df = font(44, bold=True, serif=True)
    date_txt = "Thursday 3 December 2026"
    d.text(((W - d.textlength(date_txt, font=df)) / 2, y), date_txt, font=df, fill=INK)
    y += 50
    cf = font(13, bold=True)
    count_txt = "52 STORIES  \u00b7  7 REGIONS  \u00b7  13 FIELDS  \u00b7  EVERY ONE FIRST REPORTED THIS THURSDAY"
    d.text(((W - d.textlength(count_txt, font=cf)) / 2, y), count_txt, font=cf, fill=INK)
    y += 18
    d.line([MX, y, W - MX, y], fill=RULE, width=2)
    d.line([MX, y + 3, W - MX, y + 3], fill=RULE, width=1)
    y += 6

    # ---------- UTC timeline strip ----------
    y = section_head(d, "THE DAY IN UTC", MX, y, CW)
    col_w = CW / len(TIMELINE)
    tf = font(11, bold=True)
    lf = font(9)
    for i, (t, label) in enumerate(TIMELINE):
        cx = MX + i * col_w
        d.text((cx + 2, y), t, font=tf, fill=RED)
        draw_lines(d, wrap(d, label, lf, col_w - 6), cx + 2, y + 13, lf, leading=11, max_lines=2)
        if i:
            d.line([cx, y, cx, y + 30], fill=(200, 190, 170), width=1)
    y += 36
    d.line([MX, y, W - MX, y], fill=RULE, width=1)
    y += 4

    # ---------- 4 leads, 2x2 ----------
    y = section_head(d, "THE DAY'S LEADS", MX, y, CW)
    lead_w = (CW - 8) // 2
    lead_h = 112
    for idx, s in enumerate(LEADS):
        lx = MX + (idx % 2) * (lead_w + 8)
        ly = y + (idx // 2) * (lead_h + 6)
        d.rectangle([lx, ly, lx + lead_w, ly + lead_h], outline=(190, 180, 160), width=1)
        SCENES[s["visual"]](d, lx + 2, ly + 2, 150, lead_h - 4)
        d.rectangle([lx + 2, ly + 2, lx + 152, ly + lead_h - 2], outline=INK, width=1)
        tx = lx + 160
        tw = lead_w - 168
        d.text((tx, ly + 3), str(s["num"]), font=font(16, bold=True, serif=True), fill=RED)
        d.text((tx + 20, ly + 5), s["cat"], font=font(9, bold=True), fill=RED)
        hf = font(15, bold=True, serif=True)
        hy = draw_lines(d, wrap(d, s["headline"], hf, tw), tx, ly + 22, hf, leading=17, max_lines=3)
        sf = font(10)
        sy = draw_lines(d, wrap(d, s["summary"], sf, tw), tx, hy + 1, sf, leading=11, max_lines=3)
        d.text((tx, ly + lead_h - 12), s["badge"], font=font(8, bold=True), fill=MUTED)
    y += 2 * lead_h + 6 + 4

    # ---------- 12 picture stories, 4x3 ----------
    y = section_head(d, "PICTURE STORIES  \u00b7  5\u201316", MX, y, CW)
    pic_w = (CW - 3 * 8) // 4
    pic_h = 70
    for idx, s in enumerate(PICTURES):
        px = MX + (idx % 4) * (pic_w + 8)
        py = y + (idx // 4) * (pic_h + 5)
        d.rectangle([px, py, px + pic_w, py + pic_h], outline=(190, 180, 160), width=1)
        SCENES[s["visual"]](d, px + 2, py + 2, 62, pic_h - 4)
        d.rectangle([px + 2, py + 2, px + 64, py + pic_h - 2], outline=INK, width=1)
        tx = px + 70
        tw = pic_w - 76
        d.text((tx, py + 2), str(s["num"]), font=font(12, bold=True, serif=True), fill=RED)
        d.text((tx + 18, py + 4), s["cat"], font=font(8, bold=True), fill=RED)
        hf = font(11, bold=True, serif=True)
        hy = draw_lines(d, wrap(d, s["headline"], hf, tw), tx, py + 16, hf, leading=12, max_lines=2)
        sf = font(9)
        draw_lines(d, wrap(d, s["summary"], sf, tw), tx, hy, sf, leading=9, max_lines=2)
        d.text((tx, py + pic_h - 11), s["badge"], font=font(7, bold=True), fill=MUTED)
    y += 3 * pic_h + 2 * 5 + 4

    # ---------- map + numbers ----------
    map_head = "WHERE IT HAPPENED  \u00b7  1\u201316 PINNED"
    counts_txt = "Americas 4 \u00b7 M. East 3 \u00b7 Europe 2 \u00b7 Asia 2 \u00b7 Africa 2 \u00b7 Oceania 1 \u00b7 Global 2"
    hf = font(11, bold=True)
    d.text((MX, y), map_head, font=hf, fill=RED)
    hx = MX + d.textlength(map_head, font=hf) + 10
    d.text((hx, y + 1), counts_txt, font=font(9), fill=MUTED)
    cx_end = hx + d.textlength(counts_txt, font=font(9)) + 8
    d.line([cx_end, y + 6, MX + 620, y + 6], fill=RULE, width=1)
    y += 16
    map_x, map_y, map_w, map_h = MX, y, 620, 64
    draw_map(d, map_x, map_y, map_w, map_h, LEADS + PICTURES)
    # numbers panel, right of the map: 3 cols x 2 rows
    nx = map_x + map_w + 12
    d.text((nx, map_y - 16), "THE DAY IN NUMBERS", font=font(11, bold=True), fill=RED)
    for i, (val, lab) in enumerate(NUMBERS):
        col = i % 3
        row = i // 3
        bx = nx + col * 122
        by = map_y + row * 33
        d.text((bx, by), val, font=font(14, bold=True, serif=True), fill=RED)
        draw_lines(d, wrap(d, lab, font(8), 116), bx, by + 16, font(8), leading=9, max_lines=2)
    y = map_y + map_h + 4

    # ---------- briefs, 3 columns x 12 rows ----------
    y = section_head(d, "ALSO ON THURSDAY  \u00b7  17\u201352", MX, y, CW)
    col_w = (CW - 2 * 10) // 3
    row_h = 17
    bf = font(9)
    nf = font(9, bold=True)
    for idx, (num, text) in enumerate(BRIEFS):
        col = idx // 12
        row = idx % 12
        bx = MX + col * (col_w + 10)
        by = y + row * row_h
        d.text((bx, by), str(num), font=nf, fill=RED)
        nw = d.textlength(str(num), font=nf)
        draw_lines(d, wrap(d, text, bf, col_w - nw - 5), bx + nw + 4, by, bf, leading=9, max_lines=2)
    y += 12 * row_h + 3

    # ---------- date check ----------
    d.rectangle([MX, y, W - MX, y + 36], outline=RED, width=1)
    d.text((MX + 6, y + 3), "DATE CHECK", font=font(10, bold=True), fill=RED)
    df2 = font(9)
    ly = draw_lines(d, wrap(d, DATE_CHECK_LEFT, df2, CW - 12), MX + 6, y + 15, df2, leading=10, max_lines=1)
    draw_lines(d, wrap(d, DATE_CHECK_NOTYET, df2, CW - 12), MX + 6, ly, df2, leading=10, max_lines=1)
    y += 39

    # ---------- footer ----------
    d.line([MX, y, W - MX, y], fill=RULE, width=1)
    y += 4
    ff = font(8)
    y = draw_lines(d, wrap(d, FOOTER_SOURCES, ff, CW), MX, y, ff, leading=10)
    draw_lines(d, wrap(d, FOOTER_LEGEND, ff, CW), MX, y, ff, leading=10)

    img.save(OUT, "PNG", optimize=True)
    print("wrote %s (%dx%d)" % (OUT, W, H))


if __name__ == "__main__":
    main()
