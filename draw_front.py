#!/usr/bin/env python3
"""Draw the front page for the make.fun news-image-20261127 entry.

Dense broadsheet: masthead, big date line, one large lead panel with a
simple flat illustration, four medium cards, and a 5-column grid of small
story cards. All stories are from Friday 27 November 2026.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 16

NAVY = (11, 42, 91)
RED = (180, 35, 24)
GOLD = (212, 160, 23)
INK = (18, 18, 18)
GREY = (110, 116, 124)
LINE = (216, 221, 227)
CARD_BG = (250, 251, 252)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_width, draw, max_lines=None):
    """Wrap text to max_width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
            if max_lines and len(lines) >= max_lines:
                break
    if cur and (max_lines is None or len(lines) < max_lines):
        lines.append(cur)
    if max_lines and len(lines) == max_lines and words:
        # More words remain than the allowed lines: mark the cut.
        joined = " ".join(lines)
        if len(joined.split()) < len(words):
            last = lines[-1]
            while last and draw.textlength(last + "\u2026", font=fnt) > max_width:
                last = last[:-1]
            lines[-1] = last + "\u2026"
    return lines


def trunc(text, fnt, max_width, draw):
    """Truncate a single line with an ellipsis so it fits max_width."""
    if draw.textlength(text, font=fnt) <= max_width:
        return text
    while text and draw.textlength(text + "\u2026", font=fnt) > max_width:
        text = text[:-1]
    return text + "\u2026"


def star_points(cx, cy, r_outer, r_inner, rotation=-90):
    pts = []
    for i in range(10):
        r = r_outer if i % 2 == 0 else r_inner
        ang = math.radians(rotation + i * 36)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def draw_lead_illustration(draw, x0, y0, x1, y1):
    """Broken circle of gold stars: the EU summit that ended with no deal."""
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2 - 6
    radius = 62
    # Ring of 12 stars, with the bottom one fallen out of place.
    for i in range(12):
        if i == 6:  # the fallen star, lying low and off-centre
            draw.polygon(
                star_points(cx - 58, y1 - 26, 14, 6, rotation=25),
                fill=GOLD, outline=(150, 110, 10),
            )
            continue
        ang = math.radians(-90 + i * 30)
        sx = cx + radius * math.cos(ang)
        sy = cy + radius * math.sin(ang)
        draw.polygon(star_points(sx, sy, 13, 5), fill=GOLD,
                     outline=(150, 110, 10))
    # Red crack across the ring.
    draw.line([(cx - 52, cy - 44), (cx - 12, cy - 6), (cx + 26, cy + 10),
               (cx + 54, cy + 46)], fill=RED, width=5)
    draw.text((cx, y1 - 2), "NO DEAL", font=font(SANS_BOLD, 20),
              fill=RED, anchor="mb")


# --- Story data: (section, headline, fact line) ---------------------------
# Section colours: left border of each small card.
SECTION_COLOURS = {
    "EUROPE": (11, 42, 91),
    "UKRAINE": (0, 102, 153),
    "MIDEAST": (150, 60, 20),
    "USA": (140, 20, 40),
    "ASIA": (0, 120, 100),
    "MARKETS": (40, 120, 40),
    "AFRICA": (180, 110, 0),
    "SPORT": (100, 50, 140),
}

LEAD = {
    "kicker": "EU SUMMIT \u2022 BRUSSELS",
    "headline": "EU summit ends with no deal on budget or Ukraine loan",
    "body": ("After 12+ hours of talks, leaders left the 2028\u20132034 budget and a "
             "\u20ac45bn loan for Ukraine undecided until December."),
}

MEDIUM = [
    ("GULF \u2022 STRAIT OF HORMUZ",
     "Two tankers hit mines off Hormuz",
     "Both exploded and caught fire; oil nears $97."),
    ("KUWAIT",
     "Kuwait drone kills two Italians",
     "Rheinmetall techs; Iran blamed."),
    ("UKRAINE",
     "Russia launches 155 drones",
     "110 downed; 1 killed in Zaporizhzhia."),
    ("UNITED STATES",
     "Trump post attacks foes, migrants",
     "Demands GDP probe; GDP revised to 4.3%."),
]

# Small cards, first half (Europe, Ukraine, Middle East).
SMALL = [
    ("EUROPE", "New ECB chief: de Cos",
     "To succeed Lagarde"),
    ("EUROPE", "Germany OKs record rise",
     "\u20ac210bn borrowing"),
    ("EUROPE", "Two held over synagogue plot",
     "Two suspects held"),
    ("EUROPE", "Estonia closes Russia border",
     "Road crossings shut"),
    ("EUROPE", "UK migration at 1997 low",
     "Lowest since 1997"),
    ("EUROPE", "Spain votes; right ahead",
     "S\u00e1nchez defies polls"),
    ("EUROPE", "Abascal nears kingmaker role",
     "Vox holds balance"),
    ("EUROPE", "EU proposes Quantum Act",
     "\u20ac50bn tech fund too"),
    ("UKRAINE", "Zelenskyy warns of strike",
     "Mass strike feared"),
    ("UKRAINE", "Trump warns Putin",
     "Urged: pull back"),
    ("UKRAINE", "Ukraine hits fuel plant",
     "Made Iskander fuel"),
    ("UKRAINE", "Ukraine hits Rostov refinery",
     "20 tanks destroyed"),
    ("UKRAINE", "Bear Trap frees 200 sq km",
     "14 settlements freed"),
    ("UKRAINE", "Nine Ukrainian children return",
     "2,875 returned"),
    ("UKRAINE", "Russia hits nine regions",
     "1 dead, 6 injured"),
    ("MIDEAST", "US disables ship off Iran",
     "In Gulf of Oman"),
    ("MIDEAST", "Houthi hit on Saudi refinery",
     "1 worker killed"),
    ("MIDEAST", "Houthis: 104 Saudi raids",
     "104 attacks claimed"),
    ("MIDEAST", "Iran fires shots at US F-16",
     "Escorting tankers"),
    ("MIDEAST", "Trump: Iran win 'at hand'",
     "Thanksgiving calls"),
    ("MIDEAST", "Gaza strike on Hamas son",
     "Al-Hayya survives"),
    ("MIDEAST", "Israel bombs Hamas depots",
     "Hit sites overnight"),
    ("MIDEAST", "Hamas weighs reply, 10 dead",
     "Strikes killed 10"),
    # Second half (USA, Asia, markets, Africa and Latin America, sport).
    ("USA", "Trump courts Democrats",
     "'Bipartisan' ties"),
    ("USA", "Nor'easter cuts power",
     "East Coast floods"),
    ("USA", "Black Friday: $12.9bn online",
     "Online up 9.2%"),
    ("USA", "CIA data exposed",
     "Unclassified taken"),
    ("ASIA", "Taiwan votes, jets circle",
     "30 jets, 26 crossed"),
    ("ASIA", "AI fakes target Taiwan election",
     "500+ fake videos"),
    ("ASIA", "China probes official",
     "Shanghai probe"),
    ("ASIA", "NZ coalition one seat short",
     "65 of 130 seats"),
    ("MARKETS", "Nvidia rebounds 4.7%",
     "Still 37% off record"),
    ("MARKETS", "Gold rebounds 4% to $3,708",
     "Futures jumped 4%"),
    ("MARKETS", "Brent nears $97 a barrel",
     "First gain in weeks"),
    ("MARKETS", "Nvidia halts AI shipments",
     "4 Asian states hit"),
    ("MARKETS", "1Password data in breach",
     "Data and code taken"),
    ("MARKETS", "EU climate overhaul plan",
     "After COP31 no-deal"),
    ("MARKETS", "World passes 2C, six days",
     "First time on record"),
    ("AFRICA", "Congo Ebola passes 12,000",
     "5,904 dead"),
    ("AFRICA", "UN flags hunger risk",
     "Famine risk in Sudan"),
    ("AFRICA", "Sudan drone strikes kill 19",
     "RSF hit Blue Nile"),
    ("AFRICA", "Cairo tanker fire kills 31",
     "19 injured"),
    ("AFRICA", "Venezuela lifts opposition ban",
     "2024 law barred foes"),
    ("SPORT", "Eagles edge Cowboys 39\u201338",
     "Thanksgiving thriller"),
    ("SPORT", "Forest stun Chelsea 3\u20132",
     "League shock"),
]


def build():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)

    # --- Masthead ---------------------------------------------------------
    title_f = font(SERIF_BOLD, 56)
    d.text((W // 2, 40), "THE WORLD IN ONE DAY", font=title_f,
           fill=NAVY, anchor="mm")
    d.line([(MARGIN, 66), (W - MARGIN, 66)], fill=NAVY, width=3)
    d.line([(MARGIN, 71), (W - MARGIN, 71)], fill=NAVY, width=1)

    # --- Date line --------------------------------------------------------
    date_f = font(SANS_BOLD, 40)
    d.text((W // 2, 96), "FRIDAY 27 NOVEMBER 2026", font=date_f,
           fill=RED, anchor="mm")

    # --- Lead panel -------------------------------------------------------
    ly0, ly1 = 116, 292
    d.rectangle([MARGIN, ly0, W - MARGIN, ly1], outline=LINE, width=2)
    d.rectangle([MARGIN, ly0, W - MARGIN, ly0 + 4], fill=NAVY)
    tx = MARGIN + 18
    tw = 668
    d.text((tx, ly0 + 14), LEAD["kicker"], font=font(SANS_BOLD, 17), fill=RED)
    hl_lines = wrap(LEAD["headline"], font(SANS_BOLD, 34), tw, d, max_lines=2)
    y = ly0 + 40
    for ln in hl_lines:
        d.text((tx, y), ln, font=font(SANS_BOLD, 34), fill=NAVY)
        y += 40
    body_lines = wrap(LEAD["body"], font(SANS, 19), tw, d, max_lines=2)
    y += 6
    for ln in body_lines:
        d.text((tx, y), ln, font=font(SANS, 19), fill=INK)
        y += 25
    # Illustration on the right of the lead panel.
    draw_lead_illustration(d, W - MARGIN - 296, ly0 + 8,
                           W - MARGIN - 8, ly1 - 8)

    # --- Medium cards -----------------------------------------------------
    my0, my1 = 300, 424
    cols, gap = 4, 8
    cw = (W - 2 * MARGIN - (cols - 1) * gap) // cols
    for i, (kicker, headline, body) in enumerate(MEDIUM):
        x0 = MARGIN + i * (cw + gap)
        x1 = x0 + cw
        d.rectangle([x0, my0, x1, my1], outline=LINE, width=1,
                    fill=CARD_BG)
        d.rectangle([x0, my0, x1, my0 + 4], fill=RED)
        d.text((x0 + 10, my0 + 12), kicker, font=font(SANS_BOLD, 14),
               fill=RED)
        hl = wrap(headline, font(SANS_BOLD, 20), cw - 20, d, max_lines=2)
        y = my0 + 34
        for ln in hl:
            d.text((x0 + 10, y), ln, font=font(SANS_BOLD, 20), fill=NAVY)
            y += 24
        bl = wrap(body, font(SANS, 16), cw - 20, d, max_lines=2)
        y += 2
        for ln in bl:
            d.text((x0 + 10, y), ln, font=font(SANS, 16), fill=INK)
            y += 20

    # --- Small grid -------------------------------------------------------
    gy0, gy1 = 432, 1016
    ncols, ngap = 5, 6
    sw = (W - 2 * MARGIN - (ncols - 1) * ngap) // ncols
    nrows = math.ceil(len(SMALL) / ncols)
    sh = (gy1 - gy0 - (nrows - 1) * 5) // nrows
    for idx, (section, headline, body) in enumerate(SMALL):
        r, c = divmod(idx, ncols)
        x0 = MARGIN + c * (sw + ngap)
        y0 = gy0 + r * (sh + 5)
        x1, y1 = x0 + sw, y0 + sh
        d.rectangle([x0, y0, x1, y1], outline=LINE, width=1, fill=CARD_BG)
        d.rectangle([x0, y0, x0 + 4, y1],
                    fill=SECTION_COLOURS.get(section, NAVY))
        ix = x0 + 11
        iw = sw - 18
        hl = wrap(headline, font(SANS_BOLD, 20), iw, d, max_lines=2)
        y = y0 + 3
        for ln in hl:
            d.text((ix, y), ln, font=font(SANS_BOLD, 20), fill=NAVY)
            y += 21
        d.text((ix, y), trunc(body, font(SANS, 16), iw, d),
               font=font(SANS, 16), fill=INK)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    build()
