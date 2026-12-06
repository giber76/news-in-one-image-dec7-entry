#!/usr/bin/env python3
"""draw7.py — fresh renderer for Monday 7 December 2026 front page.

One 1024x1024 PNG newspaper front page. Pure Pillow, no network.
Layout (fresh design, "broadsheet with stat strip"):
  masthead -> lead feature + two stacked sub-features -> numbers strip
  -> 12 story cards (3 cols x 4 rows) -> IN BRIEF strip -> footer.
Every story sourced and dated in STORIES.md.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (22, 22, 22)
MUTED = (90, 86, 76)
NAVY = (20, 38, 74)
RED = (163, 18, 18)
TEAL = (14, 90, 82)
GOLD = (150, 110, 10)
RULE = (180, 172, 152)
CARD_BG = (255, 255, 255)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SERIF_R = lambda s: font("DejaVuSerif.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_MONO = lambda s: font("DejaVuSansMono.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            if draw.textlength(cur + " " + w, font=fnt) <= width:
                cur += " " + w
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def text_h(draw, lines, fnt, leading):
    return len(lines) * leading


def draw_wrapped(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "LEAD  •  GAZA  •  IDF / REUTERS  •  7 DEC",
    "headline": "Israel kills Hamas military chief in Gaza strike",
    "body": ("The Israeli military says it killed the head of Hamas's armed "
             "wing in an overnight strike on Gaza, as floodwater swamps the "
             "tent camps where displaced families are sheltering. Hamas has "
             "not confirmed the death; the strike is the sharpest blow to the "
             "group's command since the ceasefire began to fray."),
}

SUBS = [
    {
        "kicker": "UNITED STATES  •  US ARMY / AP  •  6 DEC",
        "headline": "US military executes Fort Hood gunman by firing squad",
        "body": ("First military execution since 1961: Fort Hood gunman "
                 "Nidal Hasan dies before a firing squad."),
    },
    {
        "kicker": "STRAIT OF HORMUZ  •  IRGC / REUTERS  •  6 DEC",
        "headline": "Five tankers ablaze in the world's busiest oil lane",
        "body": ("Iran says five tankers caught fire in the strait as "
                 "the US blockade escalates."),
    },
]

NUMBERS = [
    ("5", "tankers ablaze\nin the Hormuz strait"),
    ("600,000", "Russian troops killed\nin Ukraine, MI6 says"),
    ("54", "killed in attacks on\nfive Nigerian villages"),
    ("41", "elephants dead after\na Botswana pump failure"),
    ("6%", "India's repo rate after\nan RBI 50bp hike"),
    ("1.5%", "Japan's policy rate,\nset to rise Dec 17–18"),
]

CARDS = [
    ("UKRAINE", "Russian strikes kill 5, injure 40 in south-east Ukraine",
     "Overnight barrage hits homes and power; Kyiv wants more interceptors. (Reuters, 7 Dec)"),
    ("PAKISTAN", "Huge car bomb kills 8 at Reko Diq gold mine",
     "Militants storm the Balochistan mine camp; three foreigners among the dead. (AP, 6 Dec)"),
    ("AUSTRALIA", "Bondi Beach marks a year since the mass shooting",
     "Crowds gather at the Sydney beach to remember the victims, almost one year on. (BBC, 7 Dec)"),
    ("AUSTRALIA", "Surfer killed in shark attack off south-east coast",
     "Attack in waters off south-eastern Australia; nearby beaches closed. (BBC, 7 Dec)"),
    ("UNITED STATES", "Trump renames California forest for John Wayne",
     "The San Bernardino National Forest takes the film star's name. (BBC, 7 Dec)"),
    ("UNITED STATES", "Schumer to retire in 2028: 'time to pass the torch'",
     "The Senate Democrat will not seek re-election, opening a scramble for his seat. (7 Dec)"),
    ("JAPAN", "Bank of Japan set to lift its rate to 1.5%",
     "The central bank reportedly plans the hike at its December 17-18 meeting. (7 Dec)"),
    ("NEW ZEALAND", "Labour wins second recount; Luxon takes finance",
     "The acting PM takes the finance portfolio from Dec 9 as coalition talks drag on. (7 Dec)"),
    ("EUROPE", "Le Pen meets Meloni in Rome",
     "France's leader and Italy's PM discuss cooperation ahead of elections. (7 Dec)"),
    ("VATICAN", "Pope Leo condemns attacks on Ukrainian civilians",
     "The Pope urges Gaza flood relief and an end to strikes on civilians. (7 Dec)"),
    ("ESTONIA", "Estonia shuts every road crossing with Russia",
     "Tallinn cites months of sabotage and border incidents it blames on Moscow. (7 Dec)"),
    ("CARIBBEAN", "US strike sinks alleged drug boat, six killed",
     "US Southern Command says the strike hit a vessel carrying drugs. (7 Dec)"),
]

BRIEFS = [
    ("CHINA", "Beijing's reported space-weapon test alarms a US admiral."),
    ("BRITAIN", "MI6 chief accuses Russia of sabotage and cyber attacks."),
    ("MALAYSIA", "MH370 search resumes, families say, a decade on."),
    ("CRICKET", "India U-19 women complete a 5-0 T20 sweep of England."),
    ("GAMBIA", "Voters drop marbles into drums as Barrow seeks a third term."),
    ("MALAYSIA", "Three teachers to be charged Dec 7 over the SPM exam leak."),
]


def scene_gaza(d, x, y, w, h):
    """Abstract Gaza coast: dusk sky, sea, city blocks, crescent moon."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    d.rectangle([x, y, x + w, y + int(h * 0.55)], fill=(214, 168, 120))
    # sun
    d.ellipse([x + w - 52, y + 10, x + w - 18, y + 44], fill=(196, 90, 40))
    # sea
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(52, 96, 120))
    for i in range(3):
        yy = y + int(h * 0.62) + i * 12
        d.line([x + 8, yy, x + w - 8, yy], fill=(180, 210, 220), width=2)
    # city blocks on the shore
    import random
    rnd = random.Random(7)
    bx = x + 10
    while bx < x + w - 30:
        bw = rnd.randint(16, 30)
        bh = rnd.randint(14, 40)
        d.rectangle([bx, y + int(h * 0.55) - bh, bx + bw, y + int(h * 0.55)],
                    fill=(90, 70, 60))
        bx += bw + 5


def scene_execution(d, x, y, w, h):
    """Abstract courthouse: columns, flag band, gavel block."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 228, 232))
    d.rectangle([x, y, x + w, y + int(h * 0.2)], fill=(20, 38, 74))
    for i in range(5):
        cx = x + 14 + i * (w - 28) // 5
        d.rectangle([cx, y + int(h * 0.28), cx + 12, y + h - 4], fill=(120, 118, 110))
    d.rectangle([x + 8, y + h - 5, x + w - 8, y + h - 2], fill=(120, 118, 110))
    d.rectangle([x + 8, y + int(h * 0.2), x + w - 8, y + int(h * 0.28)], fill=(120, 118, 110))


def scene_hormuz(d, x, y, w, h):
    """Abstract strait: dark sea, tanker silhouettes, flame, waves."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 48, 66))
    d.rectangle([x, y, x + w, y + int(h * 0.4)], fill=(44, 66, 84))
    # tanker hulls
    d.rectangle([x + 12, y + int(h * 0.52), x + w - 40, y + int(h * 0.66)],
                fill=(40, 40, 42))
    d.rectangle([x + 30, y + int(h * 0.44), x + 70, y + int(h * 0.52)],
                fill=(60, 60, 62))
    # flames — small, apex stays inside the scene box
    for fx in (x + 40, x + 90, x + 150):
        top = y + int(h * 0.44)
        d.polygon([(fx, top), (fx + 8, top - 9), (fx + 16, top)], fill=(230, 120, 30))
        d.polygon([(fx + 4, top), (fx + 8, top - 4), (fx + 12, top)], fill=(250, 200, 60))
    yy = y + int(h * 0.82)
    d.line([x + 8, yy, x + w - 8, yy], fill=(90, 140, 160), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    x0, x1 = M, W - M
    y = 18

    # ---------------- masthead ----------------
    d.rectangle([x0, y, x1, y + 70], fill=NAVY)
    d.text((x0 + 16, y + 6), "THE WORLD IN ONE DAY",
           font=F_SERIF(32), fill=(247, 243, 234))
    d.text((x0 + 16, y + 44), "MONDAY 7 DECEMBER 2026  •  21 STORIES  •  EVERY STORY SOURCED",
           font=F_BOLD(12), fill=(200, 205, 220))
    d.text((x1 - 16, y + 10), "No. 341", font=F_MONO(13),
           fill=(200, 205, 220), anchor="ra")
    d.text((x1 - 16, y + 32), "PRICE: ONE GLANCE", font=F_MONO(11),
           fill=(200, 205, 220), anchor="ra")
    y += 70 + 8
    d.line([x0, y, x1, y], fill=RULE, width=2)
    y += 8

    # ---------------- lead row ----------------
    lead_h = 280
    lead_w = 600
    gap = 14
    sub_w = x1 - x0 - lead_w - gap
    # lead card
    d.rectangle([x0, y, x0 + lead_w, y + lead_h], outline=RULE, width=2, fill=CARD_BG)
    lx, ly = x0 + 14, y + 10
    d.text((lx, ly), LEAD["kicker"], font=F_BOLD(12), fill=RED)
    ly += 22
    lines = wrap(d, LEAD["headline"], F_SERIF(27), lead_w - 28)
    ly = draw_wrapped(d, lx, ly, lines, F_SERIF(27), INK, 32)
    ly += 6
    scene_gaza(d, lx, ly, lead_w - 28, 74)
    ly += 70 + 8
    blines = wrap(d, LEAD["body"], F_SANS(14), lead_w - 28)
    ly = draw_wrapped(d, lx, ly, blines, F_SANS(14), (40, 40, 40), 19)
    assert ly <= y + lead_h - 6, f"lead overflow {ly} > {y + lead_h - 6}"

    # sub-features, stacked
    sx = x0 + lead_w + gap
    sy = y
    sub_h = (lead_h - gap) // 2
    for i, sub in enumerate(SUBS):
        d.rectangle([sx, sy, sx + sub_w, sy + sub_h], outline=RULE, width=2, fill=CARD_BG)
        px, py = sx + 12, sy + 8
        d.text((px, py), sub["kicker"], font=F_BOLD(11), fill=TEAL)
        py += 20
        hl = wrap(d, sub["headline"], F_SERIF(17), sub_w - 24)
        py = draw_wrapped(d, px, py, hl, F_SERIF(17), INK, 20)
        py += 3
        scene = scene_execution if i == 0 else scene_hormuz
        scene(d, px, py, sub_w - 24, 22)
        py += 22 + 4
        bl = wrap(d, sub["body"], F_SANS(12), sub_w - 24)
        py = draw_wrapped(d, px, py, bl, F_SANS(12), (40, 40, 40), 15)
        assert py <= sy + sub_h - 4, f"sub {i} overflow {py} > {sy + sub_h - 4}"
        sy += sub_h + gap
    y += lead_h + 10

    # ---------------- numbers strip ----------------
    d.text((x0, y), "THE DAY IN NUMBERS", font=F_BOLD(12), fill=NAVY)
    y += 20
    ncols = 6
    cw = (x1 - x0 - (ncols - 1) * 8) // ncols
    nh = 70
    for i, (num, lab) in enumerate(NUMBERS):
        nx = x0 + i * (cw + 8)
        d.rectangle([nx, y, nx + cw, y + nh], fill=NAVY)
        d.text((nx + cw // 2, y + 6), num, font=F_BOLD(20),
               fill=(247, 243, 234), anchor="ma")
        ll = wrap(d, lab, F_SANS(10), cw - 12)
        ty = y + 34
        for ln in ll:
            d.text((nx + cw // 2, ty), ln, font=F_SANS(10),
                   fill=(200, 205, 220), anchor="ma")
            ty += 13
    y += nh + 12

    # ---------------- cards grid 3x4 ----------------
    d.text((x0, y), "AROUND THE WORLD", font=F_BOLD(12), fill=NAVY)
    y += 20
    cols, rows = 3, 4
    cg = 8
    card_w = (x1 - x0 - (cols - 1) * cg) // cols
    card_h = 92
    for r in range(rows):
        for c in range(cols):
            idx = r * cols + c
            tag, head, body = CARDS[idx]
            cx = x0 + c * (card_w + cg)
            cy = y + r * (card_h + cg)
            d.rectangle([cx, cy, cx + card_w, cy + card_h],
                        outline=RULE, width=1, fill=CARD_BG)
            px, py = cx + 10, cy + 8
            d.text((px, py), tag, font=F_BOLD(10), fill=RED)
            py += 16
            hl = wrap(d, head, F_BOLD(13), card_w - 20)
            py = draw_wrapped(d, px, py, hl, F_BOLD(13), INK, 16)
            py += 2
            bl = wrap(d, body, F_SANS(11), card_w - 20)
            py = draw_wrapped(d, px, py, bl, F_SANS(11), (60, 58, 52), 14)
            assert py <= cy + card_h - 4, f"card {idx} overflow {py} > {cy + card_h - 4}"
    y += rows * card_h + (rows - 1) * cg + 12

    # ---------------- in brief ----------------
    d.text((x0, y), "IN BRIEF", font=F_BOLD(12), fill=NAVY)
    y += 20
    bcols = 2
    bw = (x1 - x0 - 16) // bcols
    bh = 20
    for i, (tag, txt) in enumerate(BRIEFS):
        bx = x0 + (i % bcols) * (bw + 16)
        by = y + (i // bcols) * bh
        d.text((bx, by), tag + " — ", font=F_BOLD(10), fill=TEAL)
        tw = d.textlength(tag + " — ", font=F_BOLD(10))
        lines = wrap(d, txt, F_SANS(10), bw - tw)
        assert len(lines) == 1, f"brief {i} wraps to {len(lines)} lines"
        d.text((bx + tw, by), lines[0], font=F_SANS(10), fill=(40, 40, 40))
    y += (len(BRIEFS) // bcols) * bh + 8

    # ---------------- footer ----------------
    d.line([x0, y, x1, y], fill=RULE, width=2)
    y += 6
    d.text((x0, y), "Sources: BBC, Reuters, AP, IDF, US Army, IRGC — as reported 6-7 Dec 2026. All stories belong to Monday 7 Dec 2026 (UTC).",
           font=F_SANS(10), fill=MUTED)
    assert y <= H - 8, f"page overflow {y}"
    img.save("entry.png", optimize=True)
    print(f"saved entry.png {img.size}, y_end={y}")


if __name__ == "__main__":
    main()
