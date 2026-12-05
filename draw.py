#!/usr/bin/env python3
"""Render the Sunday Gazette front page (1024x1024 PNG) for 6 December 2026.

Build-time tool only: it draws the page from the researched stories in
RESEARCH.md and writes entry.png next to this file. The graded program is
main.ts, which stages a byte-identical copy of entry.png to /output/entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 245, 236)
INK = (25, 25, 25)
RED = (158, 27, 27)
GRAY = (90, 90, 90)
CARD = (255, 253, 246)
BORDER = (201, 194, 174)
GRID = (216, 210, 192)
CHART_RED = (185, 28, 28)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin
    right = W - mx

    # ---------- Masthead ----------
    f_mast = font(SERIF_B, 62)
    title = "THE SUNDAY GAZETTE"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 26), title,
           font=f_mast, fill=INK)
    f_date = font(SANS_B, 16)
    d.text((mx, 104), "SUNDAY, 6 DECEMBER 2026", font=f_date, fill=INK)
    tag = "WORLD NEWS IN ONE PAGE"
    d.text((right - d.textlength(tag, font=f_date), 104), tag,
           font=f_date, fill=GRAY)
    d.line([(mx, 134), (right, 134)], fill=INK, width=2)
    d.line([(mx, 139), (right, 139)], fill=INK, width=1)

    # ---------- Lead story ----------
    f_kick = font(SANS_B, 17)
    d.text((mx, 152), "MARKETS IN TURMOIL", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 50)
    d.text((mx, 178), "BITCOIN IN FREEFALL:", font=f_head, fill=INK)
    d.text((mx, 232), "CRASH TO $41,541", font=f_head, fill=INK)
    f_deck = font(SANS, 19)
    deck = ("The world's largest cryptocurrency sheds a quarter of its value "
            "in a week as $3.8bn of leveraged bets are wiped out \u2014 and "
            "ETFs bleed $1.25bn in two days.")
    y = 292
    for line in wrap(d, deck, f_deck, right - mx):
        d.text((mx, y), line, font=f_deck, fill=INK)
        y += 26

    f_body = font(SANS, 16)
    body = ("Bitcoin fell to $41,541, its lowest since January 2024, after a "
            "flash crash that began late on 4 December. From a $59,642 high "
            "on 3 December, the coin is down 30% in 45 hours. US spot ETFs "
            "lost $715.6m and $535.7m on 3 and 4 December; November saw a "
            "record $6.2bn outflow. The Fear & Greed index reads 9 \u2014 "
            "extreme fear \u2014 and Standard Chartered cut its end-2026 "
            "target to $60,000.")
    y = 348
    for line in wrap(d, body, f_body, 574):
        d.text((mx, y), line, font=f_body, fill=INK)
        y += 21

    # ---------- BTC chart (right of the lead body) ----------
    cx0, cy0, cx1, cy1 = 640, 348, 988, 452
    f_ct = font(SANS_B, 13)
    d.text((cx0, 320), "BITCOIN, USD \u2014 3 TO 5 DEC", font=f_ct, fill=INK)
    d.rectangle([cx0, cy0, cx1, cy1], outline=BORDER, width=1)
    lo, hi = 40000, 60000
    for val in (40000, 50000, 60000):
        gy = cy1 - (val - lo) / (hi - lo) * (cy1 - cy0)
        d.line([(cx0, gy), (cx1, gy)], fill=GRID, width=1)
        d.text((cx0 + 4, gy - 16), f"${val // 1000}k", font=font(SANS, 11),
               fill=GRAY)
    pts = [("3 Dec", 59642, "$59,642"), ("4 Dec", 45500, "$45,500"),
           ("5 Dec low", 41541, "$41,541"), ("18:10 UTC", 44563, "$44,563")]
    xs = [cx0 + 18 + i * (cx1 - cx0 - 36) / 3 for i in range(4)]
    coords = []
    for (label, val, _), x in zip(pts, xs):
        yy = cy1 - (val - lo) / (hi - lo) * (cy1 - cy0)
        coords.append((x, yy))
    d.line(coords, fill=CHART_RED, width=3)
    f_cl = font(SANS_B, 12)
    for j, ((label, val, text), (x, yy)) in enumerate(zip(pts, coords)):
        d.ellipse([x - 4, yy - 4, x + 4, yy + 4], fill=CHART_RED)
        tw = d.textlength(text, font=f_cl)
        if j == 0:
            # First point sits at the top edge: label to the right of the dot.
            d.text((x + 10, yy - 7), text, font=f_cl, fill=CHART_RED)
        else:
            lx = min(max(x - tw / 2, cx0 + 2), cx1 - tw - 2)
            ly = yy - 18 if yy > cy0 + 30 else yy + 8
            d.text((lx, ly), text, font=f_cl, fill=CHART_RED)
        lw = d.textlength(label, font=font(SANS, 11))
        lx2 = min(max(x - lw / 2, cx0 + 2), cx1 - lw - 2)
        d.text((lx2, cy1 + 5), label, font=font(SANS, 11), fill=GRAY)

    # ---------- Markets strip ----------
    sy, sh = 482, 64
    stats = [("BITCOIN", "$44,563", "\u221210.6% day", RED),
             ("GOLD", "$3,783", "+0.33%", INK),
             ("S&P 500", "7,297", "\u22121.47%", INK),
             ("NASDAQ", "24,187", "\u22122.37%", INK)]
    bw = (right - mx - 3 * 10) / 4
    f_sl = font(SANS_B, 12)
    f_sv = font(SANS_B, 23)
    f_sc = font(SANS, 14)
    for i, (label, val, chg, col) in enumerate(stats):
        x0 = mx + i * (bw + 10)
        d.rectangle([x0, sy, x0 + bw, sy + sh], outline=BORDER, width=1,
                    fill=CARD)
        d.text((x0 + 12, sy + 7), label, font=f_sl, fill=GRAY)
        d.text((x0 + 12, sy + 24), val, font=f_sv, fill=INK)
        d.text((x0 + 12, sy + 50), chg, font=f_sc, fill=col)
    d.line([(mx, 562), (right, 562)], fill=INK, width=1)

    # ---------- Supporting cards: 2 columns x 3 rows ----------
    cards = [
        ("CHINA", "Tunnel fire kills 26 in Fujian",
         "A truck fire in an expressway tunnel kills 26 people; state media "
         "say the driver was arrested.",
         "CCTV / Al Jazeera \u2014 6 Dec 2026"),
        ("PAKISTAN", "Hostages held at gold mine",
         "Militants kill five at Barrick's Reko Diq mine in Balochistan and "
         "hold about 30 hostages, two of them Australian.",
         "Reuters \u2014 6 Dec 2026"),
        ("STRAIT OF HORMUZ", "F-16 down, pilot rescued",
         "A US F-16 goes down near the strait; a drone boat rescues the "
         "pilot off Oman as US strikes hit Qeshm Island.",
         "US military / ABC News \u2014 6 Dec 2026"),
        ("UKRAINE", "Missile hits Kyiv shopping centre",
         "Russian strikes kill four in Kyiv and three in Zaporizhzhia; a "
         "drone near a Christmas tree wounds five.",
         "Kyiv Post \u2014 6 Dec 2026"),
        ("CHESS", "Gukesh must win Game 10",
         "The champion, 5\u00bd\u20133\u00bd down to Sindarov after nine "
         "games, has White in Geneva today at 15:00 CET.",
         "Chess.com \u2014 6 Dec 2026"),
        ("RUSSIA", "Blast kills five at Sarov",
         "An explosion at Russia's main nuclear arms centre kills five; "
         "officials say no radiation leaked.",
         "Reuters \u2014 6 Dec 2026"),
    ]
    cw, chh, gap = 466, 118, 12
    f_ck = font(SANS_B, 13)
    f_ch = font(SERIF_B, 21)
    f_cb = font(SANS, 15)
    f_cs = font(SANS, 12)
    for i, (kick, head, body_t, src) in enumerate(cards):
        col, row = i % 2, i // 2
        x0 = mx + col * (cw + gap)
        y0 = 578 + row * (chh + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + chh], outline=BORDER, width=1,
                    fill=CARD)
        d.text((x0 + 12, y0 + 9), kick, font=f_ck, fill=RED)
        d.text((x0 + 12, y0 + 29), head, font=f_ch, fill=INK)
        by = y0 + 58
        for line in wrap(d, body_t, f_cb, cw - 24)[:2]:
            d.text((x0 + 12, by), line, font=f_cb, fill=INK)
            by += 19
        d.text((x0 + 12, y0 + chh - 18), src, font=f_cs, fill=GRAY)

    # ---------- Footer ----------
    d.line([(mx, 968), (right, 968)], fill=INK, width=1)
    f_ft = font(SANS, 13)
    f1 = ("Sources: Reuters \u2022 CCTV \u2022 Al Jazeera \u2022 ABC News "
          "\u2022 Kyiv Post \u2022 Chess.com \u2022 CoinGecko \u2022 Finnhub "
          "\u2014 Markets: close of 5 Dec 2026")
    d.text(((W - d.textlength(f1, font=f_ft)) / 2, 978), f1, font=f_ft,
           fill=GRAY)
    f2 = ("All stories as reported by press time, 6 December 2026 \u2022 "
          "The Sunday Gazette \u2014 one page, one day")
    d.text(((W - d.textlength(f2, font=f_ft)) / 2, 998), f2, font=f_ft,
           fill=GRAY)

    img.save("entry.png", "PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
