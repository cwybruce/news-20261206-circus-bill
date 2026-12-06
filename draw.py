#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261206: CIRCUS BILL.

A vintage big-top programme poster: the day's news as circus acts.
Deep red + cream + gold. 1024x1024, 40 dated stories, every item
dated "6 DEC 2026". All facts from ~/workspace/makefun/news-20261206-list.md.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
RED = (139, 26, 26)        # deep circus red
DARK_RED = (92, 14, 14)
CREAM = (247, 238, 220)
CREAM2 = (240, 228, 202)
GOLD = (201, 162, 39)
GOLD_LT = (222, 184, 84)
INK = (43, 26, 18)
RED_TX = (150, 30, 30)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star(d, cx, cy, r, color, rot=-90):
    pts = []
    for i in range(10):
        ang = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def tent(d, cx, base_y, w, h, color):
    """Small circus-tent glyph: striped triangle roof + pole + flag."""
    d.polygon([(cx - w / 2, base_y), (cx + w / 2, base_y), (cx, base_y - h)],
              fill=color)
    d.line([(cx, base_y - h), (cx, base_y - h - 12)], fill=color, width=2)
    d.polygon([(cx, base_y - h - 12), (cx + 12, base_y - h - 8),
               (cx, base_y - h - 4)], fill=GOLD_LT)
    d.line([(cx, base_y), (cx, base_y + 8)], fill=color, width=2)


LEAD_HEAD = "HEGSETH: FUND TRUMP'S $1.5 TRILLION PENTAGON BUDGET"
LEAD_BODY = ("US defence secretary speaks at the Reagan National Defense Forum, "
             "Simi Valley, California \u2014 the 2027 ask vs $901bn approved for 2026.")

# (act title, emblem, stories) — every story ends with the date.
ACTS = [
    ("ACT I \u2014 DEFENCE & SECURITY", "star", [
        "UK spy chief: Britain faces hard work against Russian disinformation amplified by AI",
        "Estonia closes its road border with Russia, cutting a remaining overland route to the EU",
        "Two dead as Russian forces pummel Kyiv",
        "Houthis announce targeting sites on Saudi Arabia's Farasan Island",
        "At least 30 killed in attacks in Nigeria's Plateau state; 50+ across central Nigeria",
        "Netherlands court jails a Syrian man for 12 years for an ISIS leadership role",
        "EU and NATO allies urge Russia to start Ukraine peace talks as soon as possible",
        "China-linked hackers used AI to compromise US agencies, NYT reports",
    ]),
    ("ACT II \u2014 POLITICS & POWER", "diamond", [
        "Trump names Mike Waltz, US ambassador to the UN, as new White House press secretary",
        "US Senate passes the Epstein Files Transparency Act II by unanimous consent",
        "Tories reportedly plan radical overhaul of UK pensions",
        "France's Melenchon confronts conservative Lisnard as the presidential race heats up",
        "Ethiopia's Abiy set to become head of state after major constitutional changes",
        "Belarus plans an amnesty reuniting women with families, excluding political prisoners",
        "Protesters march in London demanding AI regulation, unified across the spectrum",
        "Israeli police arrest eight settlers over Taybeh church arson, then release them",
    ]),
    ("ACT III \u2014 TRAGEDY & REMEMBRANCE", "circle", [
        "Australia marks near-anniversary of Bondi Beach attack; PM calls weekend very difficult",
        "Militants storm Reko Diq copper-gold mine in Pakistan; eight killed, ~30 staff held hostage",
        "Fort Hood witnesses describe Nidal Hasan's final moments; rights groups call it barbaric",
        "26 killed in China after a truck catches fire in an expressway tunnel",
        "23 African migrants die after a boat sinks off Tunisia in a Mediterranean crossing",
        "One dead, four hurt in blast in southern France",
        "Indiana reports the state's first measles-related death amid an ongoing outbreak",
        "British businessman released after 18 years' imprisonment in Dubai",
    ]),
    ("ACT IV \u2014 SCIENCE, TECH & AI", "triangle", [
        "WWF: 940 species new to science found across six East African countries, 2015\u20132025",
        "Eight tech giants endorse accelerated migration to post-quantum cryptography",
        "Bank of England / FCA report warns on AI-accelerated financial contagion",
        "DeepSeek sets safety conditions for releasing its most powerful models",
        "White House meets SpaceX, Google, Meta, NVIDIA, OpenAI and Anthropic on AI safety",
        "Amazon unveils Ergo open-weight model, Trainium3SR chip and AWS Greenlight",
        "Former NASA contractor pleads guilty over bid to sell a lunar rover wheel on Facebook",
        "Greece's tax website briefly down after a cyberattack",
    ]),
    ("ACT V \u2014 SPORT & SPECTACLE", "crescent", [
        "Ghana and South Africa edge closer to the 2027 Women's World Cup after playoff wins",
        "Judd Trump to face new world No. 1 Wu Yize in the UK Championship snooker final",
        "No. 1 Houston beats Texas State 73\u201351; Mercy Miller scores a career-high 36",
        "SMU edges DePaul 61\u201357 after squandering a big lead",
        "F1 2026 season finale weekend continues in Abu Dhabi",
        "South-east Australia faces major bushfire risk in a heatwave",
        "Nepal flood survivors still struggling months after August's flash floods",
    ]),
]

DATE = "6 DEC 2026"
N_STORIES = 1 + sum(len(a[2]) for a in ACTS)  # 40


def emblem(d, kind, cx, cy, r, color):
    if kind == "star":
        star(d, cx, cy, r, color)
    elif kind == "diamond":
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=color)
    elif kind == "circle":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    elif kind == "triangle":
        d.polygon([(cx, cy - r), (cx + r, cy + r * 0.8), (cx - r, cy + r * 0.8)], fill=color)
    else:  # crescent
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
        d.ellipse([cx - r * 0.35, cy - r, cx + r * 1.15, cy + r], fill=CREAM2)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- outer gold frame ----
    d.rectangle([10, 10, 1013, 1013], outline=GOLD, width=4)
    d.rectangle([18, 18, 1005, 1005], outline=GOLD, width=1)

    # ---- header band: deep red ----
    d.rectangle([18, 18, 1005, 124], fill=RED)
    f_title = font(F_SERIF_B, 42)
    f_date = font(F_SANS_B, 21)
    f_sub = font(F_SANS, 16)
    d.text((512, 28), "THE WORLD'S NEWS", font=f_title, fill=GOLD_LT, anchor="ma")
    d.text((512, 78), "\u2605  SUNDAY 6 DECEMBER 2026  \u2605", font=f_date,
           fill=(255, 244, 214), anchor="ma")
    d.text((512, 103), "ONE DAY UNDER THE BIG TOP  \u2014  A CIRCUS BILL OF THE DAY'S NEWS",
           font=f_sub, fill=(232, 205, 150), anchor="ma")
    tent(d, 120, 108, 64, 46, GOLD)
    tent(d, 904, 108, 64, 46, GOLD)
    # bunting triangles along bottom of header
    for x in range(24, 1000, 32):
        d.polygon([(x, 124), (x + 32, 124), (x + 16, 140)],
                  fill=GOLD if (x // 32) % 2 == 0 else DARK_RED)

    # ---- ringmaster's opening (lead story) ----
    ly0, ly1 = 148, 256
    d.rectangle([24, ly0, 1000, ly1], fill=CREAM2, outline=RED, width=2)
    d.rectangle([28, ly0 + 4, 996, ly1 - 4], outline=GOLD, width=1)
    f_label = font(F_SANS_B, 14)
    d.text((512, ly0 + 8), "\u2605  THE RINGMASTER'S OPENING  \u2605", font=f_label,
           fill=RED_TX, anchor="ma")
    f_lead = font(F_SERIF_B, 21)
    lines = wrap(d, LEAD_HEAD, f_lead, 940)
    y = ly0 + 32
    for ln in lines:
        d.text((512, y), ln, font=f_lead, fill=INK, anchor="ma")
        y += 26
    f_body = font(F_SANS, 15)
    blines = wrap(d, LEAD_BODY + "  \u2014  " + DATE, f_body, 900)
    for ln in blines:
        d.text((512, y + 2), ln, font=f_body, fill=(74, 48, 32), anchor="ma")
        y += 20
    star(d, 48, ly0 + 16, 11, GOLD)
    star(d, 976, ly0 + 16, 11, GOLD)

    # ---- acts ----
    f_banner = font(F_SANS_B, 16)
    f_story = font(F_SANS, 13)
    y = 264
    ACT_H = 144  # banner 26 + 4 rows * 29
    for title, kind, stories in ACTS:
        # banner strip
        d.rectangle([24, y, 1000, y + 26], fill=RED)
        d.text((36, y + 4), title, font=f_banner, fill=GOLD_LT, anchor="la")
        d.text((988, y + 4), f"{len(stories)} STORIES", font=f_banner,
               fill=(232, 205, 150), anchor="ra")
        # rows: 2 columns x 4 rows
        row_y = y + 30
        for i, s in enumerate(stories):
            col = i % 2
            row = i // 2
            x0 = 30 + col * 496
            cy = row_y + row * 29
            emblem(d, kind, x0 + 8, cy + 7, 7, GOLD)
            text = s + "  \u2014  " + DATE
            lines = wrap(d, text, f_story, 452)
            # draw up to 2 lines
            ly = cy - 2
            for ln in lines[:2]:
                d.text((x0 + 22, ly), ln, font=f_story, fill=INK, anchor="la")
                ly += 14
        y += ACT_H

    # ---- footer ----
    f_foot = font(F_SANS_B, 12)
    d.text((512, 992), f"\u2605  {N_STORIES} STORIES  \u00b7  EVERY ITEM DATED {DATE}  \u2605",
           font=f_foot, fill=RED_TX, anchor="ma")

    img.save("entry.png", optimize=True)
    print(f"saved entry.png, {N_STORIES} stories")


if __name__ == "__main__":
    main()
