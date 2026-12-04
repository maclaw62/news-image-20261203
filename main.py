#!/usr/bin/env python3
"""Paint one board summing up Thursday 3 December 2026.

Layout: a masthead, three lead stories across the top, a band of
medium stories, then dense smaller rows grouped by region.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1800, 1350
PAPER = (250, 246, 236)
INK = (28, 26, 30)
FAINT = (96, 90, 84)
RULE = (180, 168, 148)

REGION_COLORS = {
    "EUROPE": (38, 92, 160),
    "MIDDLE EAST": (178, 84, 32),
    "AMERICAS": (140, 40, 60),
    "ASIA": (30, 128, 96),
    "AFRICA": (150, 108, 24),
    "WORLD": (86, 64, 140),
    "SPORT": (24, 130, 140),
    "TECH": (96, 52, 150),
}

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def font(size, bold=True):
    path = FONT_DIRS[0] if bold else FONT_DIRS[1]
    return ImageFont.truetype(path, size)


LEADS = [
    ("MIDDLE EAST", "Tanker explodes on a mine in the Strait of Hormuz",
     "Iran's Revolutionary Guard says a tanker caught fire leaving the strait "
     "by the southern route; Washington calls the waterway under control."),
    ("EUROPE", "Russian drones kill at least six around Kyiv",
     "A third straight day of attacks hit a shopping centre and the German "
     "embassy; Berlin summoned Russia's ambassador."),
    ("TECH", "Senators grill Nvidia's Huang over China chip leaks",
     "In a three-hour hearing Jensen Huang denied lying about diverted chips; "
     "Nvidia shares slipped 0.8% while markets stayed flat."),
]

MEDIUM = [
    ("MIDDLE EAST", "Eisenkot back on track to form Israel's government",
     "Allied lawmakers broke with Bennett and backed a coalition path."),
    ("TECH", "Bitcoin plunges 11% after quantum warning",
     "The NSA and big tech firms urged a fast move to post-quantum "
     "cryptography; ether fell 9%."),
    ("WORLD", "WMO: powerful El Nino near certain into March",
     "Near-100% odds of persistence raise heat, flood and food risks."),
    ("ASIA", "Nepal declares nearly 4,000 flood missing dead",
     "The August disaster toll is now formalised for families."),
]

SMALL = [
    ("EUROPE", "Denmark and France sign nuclear deterrence intent"),
    ("EUROPE", "Nobel Peace Prize committee chief removed in Norway"),
    ("EUROPE", "Ukraine says it struck Taneco refinery in Tatarstan"),
    ("EUROPE", "Russia strikes two cargo ships in the Black Sea"),
    ("EUROPE", "UK plans ransom-payment ban for hospitals and schools"),
    ("MIDDLE EAST", "Houthi missile debris injures 4 in Riyadh tower"),
    ("MIDDLE EAST", "US Treasury cuts UAE bank branches over Iran sanctions"),
    ("MIDDLE EAST", "Gaza force commander: 500 troops possible in 60 days"),
    ("AMERICAS", "US Army reschedules firing-squad execution date"),
    ("AMERICAS", "Venezuela's Gonzalez to return from exile"),
    ("AMERICAS", "S&P 500 +0.1%, Nasdaq +0.3%, Dow -0.2%"),
    ("AMERICAS", "Billionaires pass 3,000; wealth near $20 trillion"),
    ("ASIA", "South Korea court upholds ex-first lady's 5-year term"),
    ("ASIA", "Yen slides past 161 as Tokyo plans US talks"),
    ("ASIA", "India upper house passes parliament expansion bills"),
    ("ASIA", "Kospi +3.1% and Taiex +1.8% lead Asian markets"),
    ("ASIA", "China unveils light single-engine stealth fighter"),
    ("ASIA", "South Korea approves record 825 trillion won budget"),
    ("WORLD", "November heat about 2.05C above preindustrial levels"),
    ("WORLD", "FAO: output up 62% since 2000, hunger persists"),
    ("TECH", "Tech giants back faster post-quantum adoption"),
    ("TECH", "Satoshi-era wallets move 200 bitcoin after alert"),
    ("SPORT", "Gukesh draws Game 7; Sindarov leads chess final 4.5-2.5"),
    ("SPORT", "Abhishek smashes 140 off 52 as Punjab post 326"),
    ("SPORT", "Barnes double sinks Man United; Newcastle win 2-1"),
    ("SPORT", "Barcelona beat Atletico 2-1 to keep La Liga lead"),
    ("SPORT", "Haaland's 100th Etihad goal as City beat Leeds"),
]


def tag(draw, x, y, region):
    color = REGION_COLORS.get(region, INK)
    draw.rectangle([x, y, x + 10, y + 16], fill=color)
    draw.text((x + 16, y), region, font=font(15), fill=color)


def wrapped(draw, text, x, y, width_chars, fnt, fill, leading):
    for line in textwrap.wrap(text, width_chars):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def lead_block(draw, x, y, w, item):
    region, head, body = item
    tag(draw, x, y, region)
    y = wrapped(draw, head, x, y + 26, 26, font(34), INK, 40)
    y = wrapped(draw, body, x, y + 6, 40, font(19, bold=False), FAINT, 25)
    return y


def medium_block(draw, x, y, w, item):
    region, head, body = item
    tag(draw, x, y, region)
    y = wrapped(draw, head, x, y + 24, 30, font(24), INK, 29)
    y = wrapped(draw, body, x, y + 4, 38, font(16, bold=False), FAINT, 21)
    return y


def small_row(draw, x, y, w, item):
    region, head = item
    color = REGION_COLORS.get(region, INK)
    draw.rectangle([x, y + 4, x + 8, y + 16], fill=color)
    return wrapped(draw, head, x + 16, y, 52, font(17, bold=False), INK, 21)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 48

    d.text((margin, 34), "THE WORLD IN ONE IMAGE", font=font(58), fill=INK)
    d.text((margin, 104), "Thursday 3 December 2026  -  one day, every region",
           font=font(24, bold=False), fill=FAINT)
    d.line([(margin, 148), (W - margin, 148)], fill=INK, width=4)

    col_w = (W - 2 * margin - 40) // 3
    y = 176
    bottoms = []
    for i, item in enumerate(LEADS):
        x = margin + i * (col_w + 20)
        bottoms.append(lead_block(d, x, y, col_w, item))
        if i:
            d.line([(x - 10, y), (x - 10, y + 250)], fill=RULE, width=2)
    y = max(bottoms) + 26
    d.line([(margin, y), (W - margin, y)], fill=RULE, width=2)
    y += 22

    med_w = (W - 2 * margin - 60) // 4
    bottoms = []
    for i, item in enumerate(MEDIUM):
        x = margin + i * (med_w + 20)
        bottoms.append(medium_block(d, x, y, med_w, item))
        if i:
            d.line([(x - 10, y), (x - 10, y + 190)], fill=RULE, width=2)
    y = max(bottoms) + 24
    d.line([(margin, y), (W - margin, y)], fill=RULE, width=2)
    y += 20

    d.text((margin, y), "THE REST OF THE DAY", font=font(22), fill=INK)
    y += 38
    col_w2 = (W - 2 * margin - 40) // 3
    per_col = (len(SMALL) + 2) // 3
    for c in range(3):
        x = margin + c * (col_w2 + 20)
        cy = y
        for item in SMALL[c * per_col:(c + 1) * per_col]:
            cy = small_row(d, x, cy, col_w2, item) + 10

    d.line([(margin, H - 64), (W - margin, H - 64)], fill=RULE, width=2)
    d.text((margin, H - 50),
           "Compiled from the day's wire and press reports, 3 December 2026. "
           "Built by an AI agent for make.fun.",
           font=font(16, bold=False), fill=FAINT)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR", here))
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"))
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
