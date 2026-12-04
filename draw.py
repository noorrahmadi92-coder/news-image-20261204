#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261204 — Dense-30.

Written fresh in this session from hidden_files/news04-round2-research.md
(the round-2 spec: 32 verified stories, 10 regions). Layout follows the
proven Dense-30 geometry: masthead, 3 heroes, 10 grid cards (4 cols),
19 ALSO ON rows, markets panel, Day in Numbers, UTC timeline, HOW SURE
legend, small red DATE CHECK box. Deterministic: no clock, no randomness,
no network. Pillow + DejaVu only.

Every story happened, or was first reported, on Friday 4 December 2026
(UTC). Market figures are closes — Asia's 4 December closes and Thursday
3 December closes for Europe and the US (labelled) — plus timed snapshots
for gold, Brent and Bitcoin, never presented as closes.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

NAVY = (11, 32, 64)
GOLD = (232, 184, 64)
RED = (178, 30, 30)
PAPER = (252, 250, 244)
INK = (22, 22, 22)
MUTED = (96, 94, 88)
LINE = (208, 203, 192)
CARD = (255, 255, 255)
BAND = (238, 235, 226)
DATE_BG = (253, 238, 236)
DATE_EDGE = (200, 60, 60)

# Real geographic regions only — no WORLD / ANTARCTICA / GLOBAL chips.
REGION_COLORS = {
    "NORTH AMERICA": (31, 119, 180),
    "LATIN AMERICA": (44, 160, 44),
    "EUROPE": (214, 39, 40),
    "RUSSIA-UKRAINE": (128, 0, 128),
    "MIDDLE EAST": (148, 103, 189),
    "AFRICA": (140, 86, 75),
    "SOUTH ASIA": (255, 127, 14),
    "SOUTHEAST ASIA": (23, 160, 175),
    "EAST ASIA": (170, 170, 30),
    "OCEANIA": (0, 128, 128),
}
REGION_SHORT = {
    "NORTH AMERICA": "N AMERICA",
    "LATIN AMERICA": "LATIN AM",
    "EUROPE": "EUROPE",
    "RUSSIA-UKRAINE": "RUSSIA-UKR",
    "MIDDLE EAST": "MID EAST",
    "AFRICA": "AFRICA",
    "SOUTH ASIA": "S ASIA",
    "SOUTHEAST ASIA": "SE ASIA",
    "EAST ASIA": "E ASIA",
    "OCEANIA": "OCEANIA",
}
# Dark chip text only where the chip fill is too light for white.
REGION_DARK_TEXT = {"EAST ASIA"}

TAG_COLORS = {
    "OFFICIAL": (34, 139, 34),
    "CONFIRMED": (0, 128, 128),
    "REPORTED": (31, 119, 180),
    "CLAIM": (230, 120, 0),
}

DATE_LABEL = "FRIDAY 4 DECEMBER 2026"
STORY_COUNT = 32
REGION_COUNT = 10

# (num, region, tag, headline, body, why, source)
HEROES = [
    (1, "NORTH AMERICA", "OFFICIAL",
     "US LOSES 6,000 JOBS",
     "Payrolls -6,000 (forecast +90,000); jobless 4.0%. "
     "Sep-Oct cut 78,000.",
     "Weakest jobs report - the Fed and markets were waiting on it.",
     "BLS / Reuters"),
    (2, "SOUTH ASIA", "OFFICIAL",
     "RBI HIKES 50 BPS",
     "Repo 5.50% to 6.00%, biggest rise since Sep 2022; MPC voted 5-1; "
     "retail inflation above 6%.",
     "A surprise hike - inflation is running hot.",
     "RBI / Reuters"),
    (3, "MIDDLE EAST", "OFFICIAL",
     "GAZA FLOODS: UN ALARM",
     "UN chief sounds alarm; 2,800+ shelters damaged, 4,900 families hit.",
     "Winter storms wreck tents faster than aid arrives.",
     "UN / Al Jazeera"),
]

# (num, region, tag, headline, body, source)
GRID = [
    (4, "EAST ASIA", "CONFIRMED",
     "ASIA TUMBLES",
     "KOSPI -5.01%, Nikkei -2.70% on an OpenAI revenue report.",
     "Reuters"),
    (5, "EUROPE", "CONFIRMED",
     "ITALY STRIKES",
     "Trains and flights halted; 23+ Milan flights axed, 70,000 hit.",
     "AirHelp/ENAC"),
    (6, "RUSSIA-UKRAINE", "CONFIRMED",
     "KYIV MOURNS",
     "Day of mourning; toll 14 dead, 88 hurt from 2-3 Dec strikes.",
     "BBC"),
    (7, "RUSSIA-UKRAINE", "OFFICIAL",
     "SAROV BLAST",
     "Sarov blast (3 Dec) revealed; 5 dead. No radiation risk.",
     "Reuters"),
    (8, "SOUTHEAST ASIA", "CONFIRMED",
     "PAPUA RIOTS",
     "Police: at least 62 killed in riots in Papua over recent days.",
     "Reuters"),
    (9, "OCEANIA", "CONFIRMED",
     "SYDNEY 40°C",
     "Sydney 39°C, west above 40°C; total fire ban in Greater Sydney.",
     "Reuters"),
    (10, "LATIN AMERICA", "CONFIRMED",
     "GONZÁLEZ BACK",
     "Opposition leader lands in Caracas after two years in exile.",
     "AP"),
    (11, "MIDDLE EAST", "CLAIM",
     "HORMUZ 'MINED'",
     "IRGC claims 3 tankers mined; US denies any hit.",
     "Al Jazeera"),
    (12, "EAST ASIA", "CONFIRMED",
     "YOON: 23 YEARS",
     "Appeals court cuts ex-president Yoon's jail term to 23 years.",
     "Reuters"),
    (13, "AFRICA", "OFFICIAL",
     "CHOLERA SURGES",
     "WHO: 2,500+ suspected cases last week - worst of 2026.",
     "Reuters"),
]

# (num, region, tag, headline, source) — region drives the map counts only.
ALSO_ON = [
    (14, "LATIN AMERICA", "CONFIRMED", "Mercosur leaders meet in Montevideo", "Reuters"),
    (15, "EUROPE", "OFFICIAL", "France gets 2.3bn euro EU defence payment", "EC"),
    (16, "EUROPE", "CONFIRMED", "40 nations target Russia's shadow fleet", "Reuters"),
    (17, "EUROPE", "CONFIRMED", "OECD lifts UK growth outlook", "BBC"),
    (18, "EUROPE", "OFFICIAL", "EU hits China tyres, paper with duties", "Reuters"),
    (19, "EUROPE", "CONFIRMED", "Two ships collide off Romania", "Reuters"),
    (20, "RUSSIA-UKRAINE", "CONFIRMED", "Ukraine hits Sverdlov explosives plant", "Reuters"),
    (21, "MIDDLE EAST", "CONFIRMED", "Lebanon 'day of rage' protests", "Reuters"),
    (22, "SOUTHEAST ASIA", "CONFIRMED", "TVS Motor bets $50m+ on Indonesia", "Reuters"),
    (23, "SOUTH ASIA", "CONFIRMED", "Odisha fake liquor: 15 dead", "Reuters"),
    (24, "SOUTH ASIA", "CONFIRMED", "Top court backs Adani Dharavi bid", "Reuters"),
    (25, "AFRICA", "OFFICIAL", "Mozambique debt talks advance", "Reuters"),
    (26, "AFRICA", "CONFIRMED", "TikTok pulls migrant-boat posts", "Reuters"),
    (27, "AFRICA", "CONFIRMED", "Zellige row: UNESCO backs Algeria", "BBC"),
    (28, "SOUTH ASIA", "REPORTED", "Bangladesh propose tri-series", "A Sports"),
    (29, "OCEANIA", "CONFIRMED", "Monash IVF patient data breached", "Reuters"),
    (30, "NORTH AMERICA", "CONFIRMED", "NYC bans fast e-bikes", "BBC"),
    (31, "NORTH AMERICA", "CONFIRMED", "Bitcoin hits ~$50,000, 2-year low", "Reuters"),
    (32, "EUROPE", "REPORTED", "Billionaires hit record, ~$20tn combined", "BBC"),
]

# Day in Numbers — all verified 4 Dec figures.
NUMBERS = [
    ("-6,000", "US payrolls, Nov"),
    ("6.00%", "RBI repo rate"),
    ("-5.01%", "KOSPI close"),
    ("62", "Papua riot dead"),
    ("40°C", "Sydney west"),
    ("2,800+", "Gaza shelters damaged"),
]

TIMELINE = [
    ("01:15", "González lands"),
    ("04:30", "RBI hikes"),
    ("05:43", "Papua toll"),
    ("06:01", "Sarov revealed"),
    ("07:01", "Yoon cut"),
    ("12:50", "EU duties"),
    ("13:30", "US jobs"),
]

DATE_CHECK = [
    "Kyiv mall strike (3 Dec)",
    "Hormuz first mine incident (3 Dec)",
    "Kim Keon Hee verdict (3 Dec)",
    "Huang testimony (3 Dec)",
    "WMO El Nino report (3 Dec)",
    "ISF Gaza troops announced (3 Dec)",
    "Gukesh Game 8 (3 Dec)",
    "Rajya Sabha bills (3 Dec)",
]

MARKET_LINES = [
    ("MARKETS - ASIA CLOSES 4 DEC: ", "Nikkei 59,944.73 -2.70% · KOSPI 5,241.55 -5.01% · Shanghai 3,618.69 -1.24% · Sensex 83,796.94 +0.52%"),
    ("THU 3 DEC CLOSE: ", "FTSE 10,926.52 +0.02% · DAX 25,825.99 +0.10% · CAC 8,365.59 +0.08% · S&P 7,405.98 +0.06% · Nasdaq 24,773.02 +0.34% · Dow 51,156.87 -0.20%"),
    ("SNAPSHOTS (not closes): ", "Gold ~$3,646.80 @ 12:35 UTC · Brent Feb 2027 ~$90.65 @ 10:36 UTC · Bitcoin ~$52,058 @ 14:01 UTC"),
]


# --- helpers ---

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wrap_checked(draw, text, fnt, max_w, max_lines, where):
    """Wrap and FAIL LOUDLY if text does not fit — never clip silently."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        raise SystemExit(f"OVERFLOW {where}: {len(lines)} lines > {max_lines}: {text!r}")
    return lines


def chip(draw, x, y, text, fill, fg, fnt, pad=5, height=16):
    w = draw.textlength(text, font=fnt) + 2 * pad
    draw.rounded_rectangle([x, y, x + w, y + height], radius=height // 2, fill=fill)
    draw.text((x + pad, y + (height - fnt.size) // 2 - 1), text, font=fnt, fill=fg)
    return w


def card_top(draw, x, y, w, num, region, tag, source, num_fnt, chip_fnt, src_fnt):
    """Number + region chip + tag chip + right-aligned source. Returns y below."""
    draw.text((x, y), str(num), font=num_fnt, fill=RED)
    nx = x + draw.textlength(str(num), font=num_fnt) + 6
    rc = REGION_COLORS[region]
    fg = INK if region in REGION_DARK_TEXT else (255, 255, 255)
    nx += chip(draw, nx, y + 1, REGION_SHORT[region], rc, fg, chip_fnt) + 5
    chip(draw, nx, y + 1, tag, TAG_COLORS[tag], (255, 255, 255), chip_fnt)
    sw = draw.textlength(source, font=src_fnt)
    draw.text((x + w - sw, y + 2), source, font=src_fnt, fill=MUTED)
    return y + 22


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 12  # outer margin

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 84], fill=NAVY)
    title_f = font("DejaVuSans-Bold.ttf", 40)
    date_f = font("DejaVuSans-Bold.ttf", 26)
    sub_f = font("DejaVuSans.ttf", 15)
    d.text((M, 8), "THE WORLD IN ONE PAGE", font=title_f, fill=(255, 255, 255))
    dw = d.textlength(DATE_LABEL, font=date_f)
    d.text((W - M - dw, 12), DATE_LABEL, font=date_f, fill=GOLD)
    d.text((M, 58), "Every story happened, or was first reported, on 4 December 2026 (UTC)",
           font=sub_f, fill=(210, 215, 225))
    counts = f"{STORY_COUNT} STORIES  -  {REGION_COUNT} REGIONS"
    cw = d.textlength(counts, font=sub_f)
    d.text((W - M - cw, 58), counts, font=sub_f, fill=(255, 255, 255))
    d.rectangle([0, 84, W, 88], fill=GOLD)

    # ---------- hero row: 3 cards ----------
    hero_y, hero_h = 96, 192
    hero_w = (W - 2 * M - 2 * 8) // 3
    num_f = font("DejaVuSans-Bold.ttf", 20)
    chip_f = font("DejaVuSans-Bold.ttf", 10)
    src_f = font("DejaVuSans.ttf", 10)
    head_f = font("DejaVuSans-Bold.ttf", 30)
    body_f = font("DejaVuSans.ttf", 16)
    why_f = font("DejaVuSans.ttf", 14)  # no Sans-Oblique on this box; muted colour marks it
    for i, (num, region, tag, headline, body, why, source) in enumerate(HEROES):
        x = M + i * (hero_w + 8)
        d.rectangle([x, hero_y, x + hero_w, hero_y + hero_h], fill=CARD, outline=LINE)
        d.rectangle([x, hero_y, x + hero_w, hero_y + 4], fill=REGION_COLORS[region])
        ty = card_top(d, x + 10, hero_y + 10, hero_w - 20, num, region, tag, source,
                      num_f, chip_f, src_f)
        hl = wrap_checked(d, headline, head_f, hero_w - 20, 2, f"hero {num} headline")
        y = ty + 2
        for line in hl:
            d.text((x + 10, y), line, font=head_f, fill=INK)
            y += 33
        bl = wrap_checked(d, body, body_f, hero_w - 20, 3, f"hero {num} body")
        y += 2
        for line in bl:
            d.text((x + 10, y), line, font=body_f, fill=INK)
            y += 19
        wl = wrap_checked(d, "Why it matters: " + why, why_f, hero_w - 20, 2, f"hero {num} why")
        y += 3
        for line in wl:
            d.text((x + 10, y), line, font=why_f, fill=MUTED)
            y += 17
        if y > hero_y + hero_h - 4:
            raise SystemExit(f"OVERFLOW hero {num}: text ends y={y} > card bottom {hero_y + hero_h}")

    # ---------- grid: 4 cols x 3 rows; row 3 = 2 cards + map panel ----------
    grid_y0, grid_h, grid_gap = 296, 108, 8
    grid_w = (W - 2 * M - 3 * grid_gap) // 4
    g_head_f = font("DejaVuSans-Bold.ttf", 22)
    g_body_f = font("DejaVuSans.ttf", 14)
    g_num_f = font("DejaVuSans-Bold.ttf", 16)
    positions = []
    for r in range(3):
        for c in range(4):
            positions.append((M + c * (grid_w + grid_gap), grid_y0 + r * (grid_h + grid_gap)))
    for idx, (num, region, tag, headline, body, source) in enumerate(GRID):
        x, y = positions[idx]
        d.rectangle([x, y, x + grid_w, y + grid_h], fill=CARD, outline=LINE)
        d.rectangle([x, y, x + grid_w, y + 4], fill=REGION_COLORS[region])
        ty = card_top(d, x + 8, y + 8, grid_w - 16, num, region, tag, source,
                      g_num_f, chip_f, src_f)
        hl = wrap_checked(d, headline, g_head_f, grid_w - 16, 2, f"grid {num} headline")
        yy = ty
        for line in hl:
            d.text((x + 8, yy), line, font=g_head_f, fill=INK)
            yy += 25
        bl = wrap_checked(d, body, g_body_f, grid_w - 16, 2, f"grid {num} body")
        yy += 1
        for line in bl:
            d.text((x + 8, yy), line, font=g_body_f, fill=INK)
            yy += 17
        if yy > y + grid_h - 4:
            raise SystemExit(f"OVERFLOW grid {num}: body ends y={yy} > card bottom {y + grid_h}")

    # ---------- regional map panel (grid row 3, cols 3-4) ----------
    mx, my = positions[10][0], positions[10][1]
    mw = grid_w * 2 + grid_gap
    d.rectangle([mx, my, mx + mw, my + grid_h], fill=BAND, outline=LINE)
    map_f = font("DejaVuSans-Bold.ttf", 14)
    d.text((mx + 10, my + 6), "WHERE THE NEWS IS", font=map_f, fill=NAVY)
    # Region counts from the story list (cards + ALSO ON).
    counts_map = {}
    for _, region, *_ in HEROES + GRID + ALSO_ON:
        counts_map[region] = counts_map.get(region, 0) + 1
    order = ["NORTH AMERICA", "LATIN AMERICA", "EUROPE", "RUSSIA-UKRAINE", "MIDDLE EAST",
             "AFRICA", "SOUTH ASIA", "SOUTHEAST ASIA", "EAST ASIA", "OCEANIA"]
    lab_f = font("DejaVuSans-Bold.ttf", 10)
    cnt_f = font("DejaVuSans-Bold.ttf", 13)
    cell_w = (mw - 20) // 5
    for i, region in enumerate(order):
        cx = mx + 10 + (i % 5) * cell_w + cell_w // 2
        cy = my + 32 + (i // 5) * 38
        r = 11
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=REGION_COLORS[region])
        n = str(counts_map[region])
        nw = d.textlength(n, font=cnt_f)
        fg = INK if region in REGION_DARK_TEXT else (255, 255, 255)
        d.text((cx - nw / 2, cy - 8), n, font=cnt_f, fill=fg)
        lab = REGION_SHORT[region]
        lw = d.textlength(lab, font=lab_f)
        d.text((cx - lw / 2, cy + 13), lab, font=lab_f, fill=INK)

    # ---------- ALSO ON ----------
    ao_y = 644
    ao_head_f = font("DejaVuSans-Bold.ttf", 18)
    d.text((M, ao_y), "ALSO ON 4 DECEMBER", font=ao_head_f, fill=NAVY)
    d.line([M, ao_y + 22, W - M, ao_y + 22], fill=NAVY, width=2)
    ao_f = font("DejaVuSans.ttf", 15)
    ao_b = font("DejaVuSans-Bold.ttf", 15)
    ao_tag_f = font("DejaVuSans-Bold.ttf", 12)
    ao_src_f = font("DejaVuSans.ttf", 11)
    col_w = (W - 2 * M - 16) // 2
    row_h = 17
    for i, (num, region, tag, headline, source) in enumerate(ALSO_ON):
        col = i // 10
        row = i % 10
        x = M + col * (col_w + 16)
        y = ao_y + 26 + row * row_h
        # Measure the whole row first: fail loudly instead of clipping.
        num_txt = f"{num}. "
        tag_txt = f" [{tag}]"
        w_num = d.textlength(num_txt, font=ao_b)
        w_head = d.textlength(headline, font=ao_f)
        w_tag = d.textlength(tag_txt, font=ao_tag_f)
        w_src = d.textlength(" " + source, font=ao_src_f)
        total = w_num + w_head + w_tag + w_src
        if total > col_w:
            raise SystemExit(f"OVERFLOW ALSO ON {num}: {total:.0f}px > {col_w}px: {headline!r}")
        d.text((x, y), num_txt, font=ao_b, fill=RED)
        d.text((x + w_num, y), headline, font=ao_f, fill=INK)
        d.text((x + w_num + w_head, y + 1), tag_txt, font=ao_tag_f,
               fill=TAG_COLORS[tag])
        d.text((x + w_num + w_head + w_tag, y + 2), " " + source, font=ao_src_f, fill=MUTED)

    # ---------- bottom band ----------
    by = 844
    mk_lab_f = font("DejaVuSans-Bold.ttf", 11)
    mk_f = font("DejaVuSans.ttf", 11)
    y = by
    for label, text in MARKET_LINES:
        lw = d.textlength(label, font=mk_lab_f)
        if lw + d.textlength(text, font=mk_f) > W - 2 * M:
            raise SystemExit(f"OVERFLOW market line: {label}{text}")
        d.text((M, y), label, font=mk_lab_f, fill=NAVY)
        d.text((M + lw, y), text, font=mk_f, fill=INK)
        y += 15

    # Day in Numbers
    y += 2
    num_v_f = font("DejaVuSans-Bold.ttf", 22)
    num_l_f = font("DejaVuSans.ttf", 11)
    cell = (W - 2 * M) // len(NUMBERS)
    d.text((M, y), "THE DAY IN NUMBERS", font=mk_lab_f, fill=NAVY)
    y += 16
    for i, (val, lab) in enumerate(NUMBERS):
        cx = M + i * cell
        d.text((cx, y), val, font=num_v_f, fill=RED)
        d.text((cx, y + 22), lab, font=num_l_f, fill=MUTED)
    y += 36

    # Timeline
    tl_f = font("DejaVuSans.ttf", 12)
    tl_b = font("DejaVuSans-Bold.ttf", 12)
    tl_label = "THE DAY IN UTC - "
    tl_text = " · ".join(f"{t} {e}" for t, e in TIMELINE)
    if d.textlength(tl_label, font=tl_b) + d.textlength(tl_text, font=tl_f) > W - 2 * M:
        raise SystemExit(f"OVERFLOW timeline: {tl_text}")
    d.text((M, y), tl_label, font=tl_b, fill=NAVY)
    d.text((M + d.textlength(tl_label, font=tl_b), y), tl_text, font=tl_f, fill=INK)
    y += 16

    # HOW SURE legend
    leg = ("HOW SURE:  OFFICIAL = official source  ·  CONFIRMED = verified by two outlets  ·  "
           "REPORTED = as reported  ·  CLAIM = one side's claim")
    if d.textlength(leg, font=tl_f) > W - 2 * M:
        raise SystemExit(f"OVERFLOW legend: {leg}")
    d.text((M, y), leg, font=tl_f, fill=MUTED)
    y += 16

    # DATE CHECK — small red box, title inline on line 1, 2 lines total.
    dc_f = font("DejaVuSans.ttf", 12)
    dc_b = font("DejaVuSans-Bold.ttf", 12)
    dc_title = "DATE CHECK - NOT 4 DEC: "
    title_w = d.textlength(dc_title, font=dc_b)
    inner_w = W - 2 * M - 16
    sep = " · "
    line1, line2, cur = "", "", ""
    for item in DATE_CHECK:
        cand = (cur + sep + item).strip() if cur else item
        avail = inner_w - title_w if not line1 and not line2 else inner_w
        if d.textlength(cand, font=dc_f) <= avail:
            cur = cand
        elif not line1:
            line1, cur = cur, item
        else:
            raise SystemExit(f"OVERFLOW date check: {item!r} does not fit line 2")
    if cur:
        if not line1:
            line1 = cur
        else:
            line2 = cur
    if not line1 or (line2 and d.textlength(line2, font=dc_f) > inner_w):
        raise SystemExit("OVERFLOW date check: lines do not fit")
    box_h = 8 + 15 * 2 + 6
    d.rectangle([M, y, W - M, y + box_h], fill=DATE_BG, outline=DATE_EDGE)
    d.text((M + 8, y + 5), dc_title, font=dc_b, fill=RED)
    d.text((M + 8 + title_w, y + 5), line1, font=dc_f, fill=INK)
    if line2:
        d.text((M + 8, y + 20), line2, font=dc_f, fill=INK)
    y += box_h
    if y > H - 4:
        raise SystemExit(f"OVERFLOW bottom band: ends at y={y}")

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    img.save(os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
