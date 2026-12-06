#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page.

Fresh authoring for news-image-20261206: a newspaper front page that sums up
Sunday 6 December 2026 in one 1024x1024 image. Every headline and deck below
was written from real reporting of the day (see README.md for the story list).
Run: python3 draw_news.py  ->  writes entry.png next to this file.
Only Pillow + the DejaVu fonts shipped with the OS are used; no network.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (158, 27, 32)
GRAY = (96, 90, 82)
LIGHT_RULE = (190, 182, 168)
GOLD = (176, 124, 24)
NAVY = (28, 58, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, path, size, width, max_lines):
    """Largest font size (<= size) whose wrap fits in max_lines; returns (font, lines)."""
    for s in range(size, 11, -1):
        fnt = font(path, s)
        lines = wrap(draw, text, fnt, width)
        if len(lines) <= max_lines:
            return fnt, lines
    fnt = font(path, 12)
    return fnt, wrap(draw, text, fnt, width)[:max_lines]


def para(draw, x, y, text, path, size, width, max_lines, fill=INK, leading=None):
    """Draw a wrapped paragraph; returns the y just below it."""
    fnt, lines = fit_lines(draw, text, path, size, width, max_lines)
    step = leading or int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def rule(draw, x, y, width, fill=INK, w=2):
    draw.line([(x, y), (x + width, y)], fill=fill, width=w)


def kicker(draw, x, y, text, size=17):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + int(size * 1.5)


def story(draw, x, y, width, kick, head, deck, head_size=30, deck_size=18,
          head_lines=3, deck_lines=3, icon=None):
    """One story block: kicker, headline, deck. Returns y below the block."""
    if icon:
        icon(draw, x + width - 58, y + 2)
    y = kicker(draw, x, y, kick)
    y = para(draw, x, y + 2, head, SERIF_B, head_size, width - (64 if icon else 0),
             head_lines, leading=int(head_size * 1.12))
    y = para(draw, x, y + 6, deck, SANS, deck_size, width, deck_lines,
             fill=(58, 54, 48))
    return y


# ---- tiny geometric icons, drawn with PIL primitives ----
def icon_flame(d, x, y):
    d.polygon([(x + 29, y + 4), (x + 52, y + 34), (x + 40, y + 30),
               (x + 46, y + 52), (x + 12, y + 52), (x + 18, y + 30),
               (x + 6, y + 34)], fill=(214, 92, 20))
    d.polygon([(x + 29, y + 28), (x + 40, y + 52), (x + 18, y + 52)], fill=(245, 176, 66))


def icon_mountain(d, x, y):
    d.polygon([(x + 4, y + 52), (x + 24, y + 12), (x + 44, y + 52)], fill=(110, 96, 78))
    d.polygon([(x + 24, y + 12), (x + 32, y + 26), (x + 20, y + 30)], fill=(247, 242, 231))
    d.polygon([(x + 34, y + 52), (x + 48, y + 24), (x + 56, y + 52)], fill=(140, 126, 106))


def icon_jet(d, x, y):
    d.polygon([(x + 4, y + 30), (x + 44, y + 14), (x + 54, y + 26),
               (x + 34, y + 32), (x + 30, y + 44), (x + 22, y + 36),
               (x + 8, y + 40)], fill=NAVY)
    d.polygon([(x + 6, y + 44), (x + 16, y + 40), (x + 22, y + 52)], fill=(150, 160, 190))


def icon_dome(d, x, y):
    d.rectangle([x + 6, y + 44, x + 52, y + 52], fill=(70, 70, 70))
    d.rectangle([x + 12, y + 34, x + 46, y + 44], fill=(70, 70, 70))
    d.pieslice([x + 14, y + 8, x + 44, y + 38], 180, 360, fill=(70, 70, 70))
    d.rectangle([x + 27, y + 2, x + 31, y + 10], fill=(70, 70, 70))


def icon_gavel(d, x, y):
    d.polygon([(x + 10, y + 18), (x + 34, y + 6), (x + 40, y + 16),
               (x + 16, y + 28)], fill=(96, 70, 40))
    d.line([(x + 22, y + 30), (x + 42, y + 50)], fill=(96, 70, 40), width=6)
    d.rectangle([x + 8, y + 48, x + 30, y + 54], fill=(96, 70, 40))


def icon_chart(d, x, y):
    d.rectangle([x + 8, y + 30, x + 18, y + 52], fill=(158, 27, 32))
    d.rectangle([x + 24, y + 18, x + 34, y + 52], fill=(158, 27, 32))
    d.rectangle([x + 40, y + 38, x + 50, y + 52], fill=(158, 27, 32))
    d.line([(x + 4, y + 10), (x + 54, y + 44)], fill=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36                      # outer margin
    CW = W - 2 * M              # content width

    # frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, H - 17], outline=LIGHT_RULE, width=1)

    y = 30
    # masthead
    fnt = font(SERIF_B, 84)
    title = "THE WORLD"
    d.text(((W - d.textlength(title, font=fnt)) / 2, y), title, font=fnt, fill=INK)
    y += 96
    rule(d, M, y, CW, w=4)
    y += 12
    fnt = font(SANS_B, 28)
    date = "SUNDAY 6 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=fnt)) / 2, y), date, font=fnt, fill=RED)
    y += 38
    fnt = font(SERIF, 20)
    sub = "The day's world news — the stories that mattered most"
    d.text(((W - d.textlength(sub, font=fnt)) / 2, y), sub, font=fnt, fill=GRAY)
    y += 32
    rule(d, M, y, CW, w=2)
    y += 16

    # ---- lead story: Fort Hood execution ----
    lead_top = y
    lx = M + 22
    y = kicker(d, lx, y, "UNITED STATES  •  FORT HOOD, TEXAS", size=18)
    y = para(d, lx, y + 4, "Fort Hood gunman executed by firing squad",
             SERIF_B, 42, CW - 22, 2, leading=48)
    y = para(d, lx, y + 8,
             "Nidal Hasan, the former Army major who killed 13 people in the 2009 rampage, "
             "was put to death on Saturday — the US military's first execution in decades.",
             SANS, 19, CW - 22, 2, fill=(58, 54, 48))
    d.rectangle([M, lead_top, M + 8, y - 6], fill=RED)
    y += 12
    rule(d, M, y, CW, w=2)
    y += 14

    # ---- two-column rows ----
    col_w = (CW - 24) // 2
    x2 = M + col_w + 24

    def row(y0, left, right, height):
        story(d, M, y0, col_w, *left)
        story(d, x2, y0, col_w, *right)
        d.line([(x2 - 12, y0), (x2 - 12, y0 + height)], fill=LIGHT_RULE, width=1)
        return y0 + height

    y = row(y, (
        "ASIA  •  FUJIAN, CHINA",
        "Tunnel fire kills 26 on China expressway",
        "A truck blaze in an expressway tunnel in Fujian killed 26 people, "
        "state media said.",
        28, 17, 2, 2, icon_flame,
    ), (
        "ASIA  •  BALOCHISTAN, PAKISTAN",
        "Eight killed in attack on Pakistan gold mine",
        "Militants struck the Reko Diq mining camp, killing eight — including "
        "Australian and South African nationals — and seizing hostages.",
        28, 17, 2, 2, icon_mountain,
    ), 150)
    rule(d, M, y + 6, CW, fill=LIGHT_RULE, w=1)
    y += 20

    y = row(y, (
        "MIDDLE EAST  •  STRAIT OF HORMUZ",
        "US F-16 down near Hormuz; pilot rescued",
        "A US fighter jet crashed near the Strait of Hormuz and its pilot was "
        "rescued. Iran says it seized a US naval drone vessel.",
        28, 17, 2, 2, icon_jet,
    ), (
        "UNITED STATES  •  WASHINGTON",
        "Trump names Waltz his press secretary",
        "President Trump picked UN ambassador Mike Waltz — of the Signal-chat "
        "affair — as press secretary, starting 1 January 2027.",
        28, 17, 2, 2, icon_dome,
    ), 150)
    rule(d, M, y + 6, CW, fill=LIGHT_RULE, w=1)
    y += 20

    # ---- full-width story: Ukraine / MI6 ----
    y = kicker(d, M, y, "WAR IN UKRAINE  •  LONDON", size=17)
    y = para(d, M, y + 2, "600,000 Russian troops killed, says MI6 chief",
             SERIF_B, 34, CW, 1, leading=38)
    y = para(d, M, y + 6,
             "Britain's spy chief put Russian war dead past 600,000 and warned of potentially "
             "catastrophic risks from AI if the West fails to act now.",
             SANS, 18, CW, 2, fill=(58, 54, 48))
    y += 8
    rule(d, M, y, CW, w=2)
    y += 10

    # ---- also today ticker ----
    fnt = font(SANS_B, 17)
    d.text((M, y), "ALSO TODAY", font=fnt, fill=RED)
    y += 22
    ticker = ("Bolton jailed for six months  •  Gaza tent camps flood in heavy rain  •  "
              "23 migrants drown as boat sinks off Tunisia  •  Bitcoin falls below $41,000  •  "
              "Gukesh draws Game 8 of the World Chess Championship  •  Chelsea beat Liverpool 3–0")
    y = para(d, M, y, ticker, SANS, 17, CW, 2, fill=(58, 54, 48), leading=23)
    y += 8
    rule(d, M, y, CW, w=2)
    y += 6
    fnt = font(SANS, 15)
    foot = "THE WORLD  •  Sunday 6 December 2026"
    d.text(((W - d.textlength(foot, font=fnt)) / 2, y), foot, font=fnt, fill=GRAY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
