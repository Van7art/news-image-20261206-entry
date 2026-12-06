# Draws three candidate front-page images for the news-image-20261206 entry.
# Each variant is a picture-editor style summary of Sunday 6 December 2026 world
# news, researched from live news sources on the afternoon of 6 Dec 2026 (WITA).
# All artwork is drawn here with PIL primitives; all text is set with DejaVu.
# Run: python3 draw_variants.py  -> writes variants/v1.png, v2.png, v3.png
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "variants")
os.makedirs(OUT, exist_ok=True)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FSR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Word-wrap text to lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, max_w, fill, leading=None):
    """Draw wrapped paragraph; return y below the last line."""
    lh = leading or int(f.size * 1.25)
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def rule(d, x0, y, x1, color, w=2):
    d.line([(x0, y), (x1, y)], fill=color, width=w)


# ---------------------------------------------------------------- illustrations
def ill_mine(d, x0, y0, x1, y1):
    """Reko Diq mine camp in the Balochistan desert: mountains, headframe, tents."""
    d.rectangle([x0, y0, x1, y1], fill=(0xE8, 0xD9, 0xB0))
    d.ellipse([x1 - 70, y0 + 12, x1 - 18, y0 + 64], fill=(0xF2, 0xC8, 0x4B))
    d.polygon([(x0, y1 - 90), (x0 + 120, y0 + 55), (x0 + 250, y1 - 90)], fill=(0xA8, 0x7A, 0x4A))
    d.polygon([(x0 + 180, y1 - 90), (x0 + 330, y0 + 70), (x1, y1 - 90)], fill=(0x8F, 0x68, 0x3E))
    d.rectangle([x0, y1 - 90, x1, y1], fill=(0xC9, 0x9A, 0x5E))
    # mine headframe
    hx = x0 + 90
    d.line([(hx, y1 - 90), (hx + 26, y1 - 185)], fill=(0x33, 0x2A, 0x1E), width=6)
    d.line([(hx + 52, y1 - 90), (hx + 26, y1 - 185)], fill=(0x33, 0x2A, 0x1E), width=6)
    d.line([(hx + 6, y1 - 130), (hx + 46, y1 - 130)], fill=(0x33, 0x2A, 0x1E), width=4)
    d.line([(hx, y1 - 90), (hx + 52, y1 - 150)], fill=(0x33, 0x2A, 0x1E), width=3)
    d.rectangle([hx + 18, y1 - 200, hx + 34, y1 - 182], fill=(0x33, 0x2A, 0x1E))
    # tents
    for tx in (x0 + 260, x0 + 330):
        d.polygon([(tx, y1 - 90), (tx + 22, y1 - 128), (tx + 44, y1 - 90)], fill=(0xF5, 0xEF, 0xDC))
        d.line([(tx, y1 - 90), (tx + 22, y1 - 128), (tx + 44, y1 - 90)], fill=(0x7A, 0x5C, 0x36), width=2)


def ill_jet(d, x0, y0, x1, y1):
    """F-16 over the sea near Hormuz; small unmanned rescue boat below."""
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) * 2 // 3], fill=(0x9F, 0xC3, 0xE8))
    d.rectangle([x0, y0 + (y1 - y0) * 2 // 3, x1, y1], fill=(0x1E, 0x4A, 0x6E))
    d.ellipse([x0 + 30, y0 + 14, x0 + 78, y0 + 50], fill=(0xFF, 0xF3, 0xC4))
    cx, cy = (x0 + x1) // 2, y0 + (y1 - y0) // 3
    # jet silhouette, flying right
    d.polygon([(cx - 90, cy), (cx - 30, cy - 12), (cx + 70, cy - 4), (cx + 95, cy),
               (cx + 70, cy + 4), (cx - 30, cy + 12)], fill=(0x3A, 0x44, 0x4E))
    d.polygon([(cx - 20, cy - 10), (cx + 10, cy - 42), (cx + 30, cy - 10)], fill=(0x3A, 0x44, 0x4E))
    d.polygon([(cx - 20, cy + 10), (cx + 5, cy + 34), (cx + 28, cy + 10)], fill=(0x3A, 0x44, 0x4E))
    d.polygon([(cx - 88, cy - 2), (cx - 60, cy - 26), (cx - 48, cy - 2)], fill=(0x3A, 0x44, 0x4E))
    # smoke trail
    d.line([(cx - 95, cy), (x0 + 8, cy + 14)], fill=(0xFF, 0xFF, 0xFF), width=4)
    # rescue boat
    bx, by = x0 + (x1 - x0) // 4, y1 - 34
    d.polygon([(bx, by), (bx + 64, by), (bx + 54, by + 16), (bx + 8, by + 16)], fill=(0xE8, 0x6A, 0x1B))
    d.line([(bx + 32, by), (bx + 32, by - 22)], fill=(0x33, 0x33, 0x33), width=3)
    d.ellipse([bx + 28, by - 28, bx + 36, by - 20], fill=(0xFF, 0xD9, 0x00))
    d.arc([bx - 20, by + 8, bx + 84, by + 34], 0, 180, fill=(0xFF, 0xFF, 0xFF), width=3)


def ill_city(d, x0, y0, x1, y1):
    """Gaza City skyline with smoke columns."""
    d.rectangle([x0, y0, x1, y1], fill=(0xE9, 0xDF, 0xCE))
    d.ellipse([x1 - 64, y0 + 10, x1 - 16, y0 + 58], fill=(0xF2, 0xC8, 0x4B))
    heights = [120, 70, 150, 95, 130, 80, 160, 100]
    w = (x1 - x0) // len(heights)
    for i, h in enumerate(heights):
        bx0 = x0 + i * w + 4
        d.rectangle([bx0, y1 - h, bx0 + w - 8, y1], fill=(0x6E, 0x66, 0x5C))
        for wy in range(y1 - h + 12, y1 - 8, 22):
            if w >= 30:
                d.rectangle([bx0 + 6, wy, bx0 + w - 14, wy + 10], fill=(0xF5, 0xE9, 0x9B))
    # smoke
    for sx, sy, r in ((x0 + 60, y0 + 60, 26), (x0 + 150, y0 + 30, 32), (x0 + 250, y0 + 70, 22)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(0x8A, 0x85, 0x7C))
    d.polygon([(x0 + 300, y0 + 96), (x0 + 316, y0 + 66), (x0 + 332, y0 + 96)], fill=(0xD8, 0x4A, 0x1F))


def ill_dam(d, x0, y0, x1, y1):
    """Kaniv hydro dam on the Dnipro: concrete wall, spillway, blast."""
    d.rectangle([x0, y0, x1, y1], fill=(0xBF, 0xD8, 0xE8))
    d.rectangle([x0, y1 - 70, x1, y1], fill=(0x2E, 0x6B, 0x9E))
    d.polygon([(x0, y1 - 70), (x1, y1 - 70), (x1, y1 - 130), (x0, y1 - 110)], fill=(0x9A, 0x97, 0x8E))
    for i in range(6):
        sx = x0 + 20 + i * ((x1 - x0 - 40) // 5)
        d.line([(sx, y1 - 118), (sx - 8, y1 - 66)], fill=(0xFF, 0xFF, 0xFF), width=4)
    # blast
    bx, by = (x0 + x1) // 2 + 60, y0 + 46
    for r, c in ((34, (0xE8, 0x6A, 0x1B)), (22, (0xF2, 0xC8, 0x4B)), (12, (0xFF, 0xF3, 0xC4))):
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=c)
    d.ellipse([bx - 46, by - 10, bx - 20, by + 16], fill=(0x5A, 0x55, 0x4C))
    d.ellipse([bx + 20, by - 14, bx + 48, by + 12], fill=(0x5A, 0x55, 0x4C))


def ill_court(d, x0, y0, x1, y1):
    """US courthouse with columns and flag."""
    d.rectangle([x0, y0, x1, y1], fill=(0xDD, 0xE5, 0xEE))
    d.rectangle([x0 + 30, y1 - 96, x1 - 30, y1 - 20], fill=(0xE8, 0xE0, 0xCC))
    d.polygon([(x0 + 16, y1 - 96), ((x0 + x1) // 2, y1 - 150), (x1 - 16, y1 - 96)], fill=(0xB8, 0x3A, 0x2E))
    for i in range(4):
        cx = x0 + 62 + i * ((x1 - x0 - 124) // 3)
        d.rectangle([cx - 9, y1 - 92, cx + 9, y1 - 24], fill=(0xFF, 0xFF, 0xFF))
    d.rectangle([x0 + 30, y1 - 24, x1 - 30, y1 - 16], fill=(0x8A, 0x7F, 0x6E))
    # flag
    fx = x1 - 52
    d.line([(fx, y0 + 18), (fx, y1 - 150)], fill=(0x33, 0x33, 0x33), width=3)
    for i in range(7):
        d.rectangle([fx, y0 + 18 + i * 6, fx + 34, y0 + 24 + i * 6],
                    fill=(0xB2, 0x22, 0x34) if i % 2 == 0 else (0xFF, 0xFF, 0xFF))
    d.rectangle([fx, y0 + 18, fx + 15, y0 + 38], fill=(0x3C, 0x3B, 0x6E))


def ill_vote(d, x0, y0, x1, y1):
    """Gambia's marble ballot: glass marbles dropping into a drum."""
    d.rectangle([x0, y0, x1, y1], fill=(0xF3, 0xE9, 0xD2))
    cx = (x0 + x1) // 2
    d.rectangle([cx - 52, y1 - 110, cx + 52, y1 - 14], fill=(0x7A, 0x8A, 0x99))
    d.ellipse([cx - 52, y1 - 122, cx + 52, y1 - 98], fill=(0x9A, 0xAA, 0xB8))
    d.ellipse([cx - 52, y1 - 26, cx + 52, y1 - 2], fill=(0x5A, 0x6A, 0x78))
    d.rectangle([cx - 52, y1 - 110, cx + 52, y1 - 14], outline=(0x33, 0x33, 0x33), width=2)
    d.line([(cx - 52, y1 - 110), (cx - 52, y1 - 14)], fill=(0x33, 0x33, 0x33), width=2)
    d.line([(cx + 52, y1 - 110), (cx + 52, y1 - 14)], fill=(0x33, 0x33, 0x33), width=2)
    for (mx, my, c) in ((cx - 70, y0 + 22, (0x1E, 0x6B, 0xB8)), (cx + 8, y0 + 44, (0xC8, 0x39, 0x2E)),
                        (cx + 62, y0 + 18, (0x2E, 0x8B, 0x57)), (cx - 6, y0 + 78, (0xE8, 0xA3, 0x1B))):
        d.ellipse([mx - 13, my - 13, mx + 13, my + 13], fill=c, outline=(0xFF, 0xFF, 0xFF), width=2)
        d.ellipse([mx - 7, my - 9, mx - 1, my - 3], fill=(0xFF, 0xFF, 0xFF))


def ill_globe(d, cx, cy, r):
    """Simple globe: blue disc, green land blobs, orbit ring."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0x2E, 0x6B, 0x9E))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(0xFF, 0xFF, 0xFF), width=3)
    blobs = [(-38, -30, 34, 22), (28, -44, 26, 18), (-8, 8, 40, 26), (42, 26, 22, 16), (-52, 34, 20, 14)]
    for bx, by, bw, bh in blobs:
        d.ellipse([cx + bx - bw // 2, cy + by - bh // 2, cx + bx + bw // 2, cy + by + bh // 2],
                  fill=(0x3E, 0x9E, 0x5F))
    d.arc([cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16], 200, 340, fill=(0xF2, 0xC8, 0x4B), width=4)


# ---------------------------------------------------------------- variant 1
def variant1():
    W = H = 1024
    ink = (0x1A, 0x1A, 0x1A)
    red = (0xB3, 0x20, 0x2C)
    img = Image.new("RGB", (W, H), (0xF7, 0xF3, 0xEA))
    d = ImageDraw.Draw(img)
    # masthead
    rule(d, 16, 14, W - 16, red, 4)
    t = "THE WORLD IN ONE DAY"
    f = font(FSB, 62)
    d.text(((W - d.textlength(t, font=f)) // 2, 26), t, font=f, fill=ink)
    f2 = font(FB, 25)
    s = "SUNDAY, 6 DECEMBER 2026  •  WORLD NEWS, AS REPORTED TODAY"
    d.text(((W - d.textlength(s, font=f2)) // 2, 108), s, font=f2, fill=red)
    rule(d, 16, 146, W - 16, ink, 3)
    rule(d, 16, 152, W - 16, ink, 1)
    # lead story
    y0 = 168
    ill_mine(d, 16, y0, 470, y0 + 300)
    d.text((492, y0 + 6), "PAKISTAN  •  REKO DIQ", font=font(FB, 21), fill=red)
    y = para(d, 492, y0 + 36, "EIGHT HOSTAGES KILLED IN ATTACK ON PAKISTAN MINE",
             font(FB, 40), 500, ink, leading=46)
    y = para(d, 492, y + 8,
             "Baloch gunmen stormed the Reko Diq copper-gold camp in Balochistan. "
             "An Australian, two South Africans and five Pakistanis are among the dead. "
             "The army says all seven attackers were killed.",
             font(FR, 22), 500, ink, leading=28)
    rule(d, 16, y0 + 316, W - 16, ink, 2)
    # middle row: two panels
    y1 = y0 + 332
    panels = [
        (16, 492, ill_jet, "STRAIT OF HORMUZ",
         "F-16 DOWN NEAR HORMUZ; PILOT RESCUED BY DRONE BOAT",
         "A US jet went down off Oman on Friday. The Air Force is probing friendly "
         "fire, as Iran reports five tankers ablaze."),
        (532, 1008, ill_city, "GAZA",
         "ISRAEL SAYS HAMAS MILITARY CHIEF KILLED IN GAZA",
         "Israel announces the killing of Hamas's military chief. Strikes also hit "
         "a Gaza City apartment, killing three Palestinians."),
    ]
    for x0, x1, ill, kick, head, deck in panels:
        ill(d, x0, y1, x1, y1 + 118)
        d.text((x0, y1 + 128), kick, font=font(FB, 19), fill=red)
        yy = para(d, x0, y1 + 152, head, font(FB, 26), x1 - x0, ink, leading=30)
        para(d, x0, yy + 4, deck, font(FR, 19), x1 - x0, ink, leading=24)
    rule(d, 16, y1 + 250, W - 16, ink, 2)
    # bottom row: three panels
    y2 = y1 + 266
    small = [
        (16, 338, ill_dam, "UKRAINE",
         "12 KILLED AS RUSSIA HITS KANIV DAM",
         "Strikes target the Kaniv hydro plant. Drones hit people by a Christmas tree in Zaporizhzhia."),
        (351, 673, ill_court, "UNITED STATES",
         "US MILITARY EXECUTES HASAN BY FIRING SQUAD",
         "Fort Hood gunman Nidal Hasan is put to death in Texas — the first US military execution in 65 years."),
        (686, 1008, ill_vote, "GAMBIA",
         "GAMBIA VOTES WITH MARBLES",
         "President Barrow seeks a third term as voters drop glass marbles into drums. Results due today."),
    ]
    for x0, x1, ill, kick, head, deck in small:
        ill(d, x0, y2, x1, y2 + 96)
        d.text((x0, y2 + 104), kick, font=font(FB, 17), fill=red)
        yy = para(d, x0, y2 + 126, head, font(FB, 22), x1 - x0, ink, leading=26)
        para(d, x0, yy + 4, deck, font(FR, 17), x1 - x0, ink, leading=21)
    rule(d, 16, y2 + 246, W - 16, ink, 2)
    para(d, 16, y2 + 256,
         "ALSO TODAY:  China tunnel fire kills 26  •  Papua unrest toll reaches 62  •  "
         "Gaia maps two billion stars  •  Hadjar takes maiden F1 pole in Abu Dhabi",
         font(FB, 17), W - 32, ink, leading=22)
    img.save(os.path.join(OUT, "v1.png"), optimize=True)


# ---------------------------------------------------------------- variant 2
def variant2():
    W = H = 1024
    navy = (0x0E, 0x1E, 0x33)
    card = (0x16, 0x28, 0x3F)
    img = Image.new("RGB", (W, H), navy)
    d = ImageDraw.Draw(img)
    ill_globe(d, 92, 86, 58)
    t = "THE WORLD TODAY"
    f = font(FSB, 56)
    d.text((176, 34), t, font=f, fill=(0xFF, 0xFF, 0xFF))
    s = "SUNDAY, 6 DECEMBER 2026"
    d.text((176, 104), s, font=font(FB, 26), fill=(0xF2, 0xC8, 0x4B))
    d.text((176, 140), "Six stories that defined the day, around the globe.",
           font=font(FR, 20), fill=(0xC8, 0xD2, 0xDE))
    rule(d, 16, 176, W - 16, (0xF2, 0xC8, 0x4B), 3)
    cards = [
        (ill_mine, "PAKISTAN", "Eight hostages killed in mine attack",
         "Baloch gunmen stormed the Reko Diq camp. An Australian, two South Africans "
         "and five Pakistanis died; all seven attackers were killed.", (0xB3, 0x20, 0x2C)),
        (ill_jet, "STRAIT OF HORMUZ", "F-16 down; pilot saved by drone boat",
         "A US jet went down off Oman. The Air Force is probing friendly fire as Iran "
         "reports five tankers ablaze.", (0x2E, 0x6B, 0x9E)),
        (ill_city, "GAZA", "Israel says Hamas military chief killed",
         "Israel announces the killing of Hamas's military chief; strikes also hit a "
         "Gaza City apartment.", (0xE8, 0x6A, 0x1B)),
        (ill_dam, "UKRAINE", "12 killed as Russia hits Kaniv dam",
         "Strikes target the Kaniv hydro plant. Drones hit people by a Christmas tree "
         "in Zaporizhzhia.", (0x3E, 0x9E, 0x5F)),
        (ill_court, "UNITED STATES", "Hasan executed by firing squad",
         "Fort Hood gunman Nidal Hasan is put to death in Texas — the first US military "
         "execution in 65 years.", (0x7A, 0x5C, 0xA8)),
        (ill_vote, "GAMBIA", "Gambia votes with marbles",
         "President Barrow seeks a third term as voters drop glass marbles into drums. "
         "Results due today.", (0xC8, 0x39, 0x2E)),
    ]
    gx, gy, cw, ch, gap = 16, 196, 488, 252, 16
    for i, (ill, kick, head, deck, accent) in enumerate(cards):
        x0 = gx + (i % 2) * (cw + gap)
        y0 = gy + (i // 2) * (ch + gap)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=12, fill=card)
        d.rectangle([x0, y0, x0 + cw, y0 + 6], fill=accent)
        ill(d, x0 + 12, y0 + 16, x0 + 148, y0 + 116)
        d.text((x0 + 172, y0 + 18), kick, font=font(FB, 18), fill=accent if accent != (0x2E, 0x6B, 0x9E) else (0x7F, 0xB3, 0xE8))
        yy = para(d, x0 + 172, y0 + 44, head, font(FB, 23), cw - 184, (0xFF, 0xFF, 0xFF), leading=27)
        para(d, x0 + 12, y0 + 128, deck, font(FR, 18), cw - 24, (0xD8, 0xDE, 0xE6), leading=23)
    para(d, 16, 980,
         "ALSO TODAY: China tunnel fire kills 26 • Papua toll reaches 62 • Gaia maps two billion stars • Hadjar takes maiden F1 pole",
         font(FB, 16), W - 32, (0xC8, 0xD2, 0xDE), leading=20)
    img.save(os.path.join(OUT, "v2.png"), optimize=True)


# ---------------------------------------------------------------- variant 3
def variant3():
    W = H = 1024
    ink = (0x1A, 0x1A, 0x1A)
    red = (0xB3, 0x20, 0x2C)
    img = Image.new("RGB", (W, H), (0xFF, 0xFF, 0xFF))
    d = ImageDraw.Draw(img)
    # big top illustration: jet over the sea
    ill_jet(d, 0, 0, W, 400)
    # clouds for depth
    for (cx, cy, s) in ((150, 90, 26), (830, 70, 30), (640, 150, 22), (330, 60, 18)):
        d.ellipse([cx - s, cy - s // 2, cx + s, cy + s // 2], fill=(0xFF, 0xFF, 0xFF))
        d.ellipse([cx - s // 2, cy - s // 2 - 8, cx + s // 2, cy + s // 2 - 8], fill=(0xFF, 0xFF, 0xFF))
    # caption chip naming the scene
    cap = "STRAIT OF HORMUZ — F-16 DOWN OFF OMAN; PILOT RESCUED BY DRONE BOAT"
    cf = font(FB, 18)
    cw = d.textlength(cap, font=cf)
    d.rectangle([16, 278, 16 + cw + 20, 278 + 30], fill=(0x0E, 0x1E, 0x33))
    d.text((26, 283), cap, font=cf, fill=(0xFF, 0xFF, 0xFF))
    d.rectangle([0, 400, W, 404], fill=red)
    d.rectangle([0, 404, W, 470], fill=ink)
    t = "SUNDAY'S WORLD"
    f = font(FSB, 58)
    d.text(((W - d.textlength(t, font=f)) // 2, 412), t, font=f, fill=(0xFF, 0xFF, 0xFF))
    s = "6 DECEMBER 2026  •  THE DAY'S NEWS IN ONE IMAGE"
    d.text(((W - d.textlength(s, font=font(FB, 20))) // 2, 470), s,
           font=font(FB, 20), fill=red)
    stories = [
        ("1", "PAKISTAN — Eight hostages killed in mine attack",
         "Baloch gunmen stormed the Reko Diq copper-gold camp. An Australian, two South Africans and five Pakistanis died; all seven attackers were killed."),
        ("2", "HORMUZ — F-16 down; pilot rescued by drone boat",
         "A US jet went down off Oman on Friday. The Air Force is probing friendly fire as Iran reports five tankers ablaze."),
        ("3", "GAZA — Israel says Hamas military chief killed",
         "Israel announces the killing; strikes also hit a Gaza City apartment, killing three Palestinians."),
        ("4", "UKRAINE — 12 killed as Russia hits Kaniv dam",
         "Strikes target the Kaniv hydro plant; drones hit people by a Christmas tree in Zaporizhzhia."),
        ("5", "UNITED STATES — Hasan executed by firing squad",
         "Fort Hood gunman Nidal Hasan is put to death in Texas — the first US military execution in 65 years."),
        ("6", "GAMBIA — A nation votes with marbles",
         "President Barrow seeks a third term as voters drop glass marbles into drums. Results due today."),
    ]
    y = 516
    for num, head, deck in stories:
        d.ellipse([16, y, 58, y + 42], fill=red)
        nt = num
        nf = font(FB, 24)
        d.text((37 - d.textlength(nt, font=nf) // 2, y + 8), nt, font=nf, fill=(0xFF, 0xFF, 0xFF))
        yy = para(d, 74, y, head, font(FB, 23), W - 90, ink, leading=27)
        yy = para(d, 74, yy + 2, deck, font(FR, 18), W - 90, (0x44, 0x44, 0x44), leading=22)
        y = yy + 12
        if num != "6":
            rule(d, 74, y - 4, W - 16, (0xDD, 0xDD, 0xDD), 1)
    rule(d, 16, y + 2, W - 16, ink, 2)
    para(d, 16, y + 12,
         "ALSO TODAY: China tunnel fire kills 26 • Papua toll reaches 62 • Gaia maps two billion stars • Hadjar takes maiden F1 pole in Abu Dhabi",
         font(FB, 16), W - 32, ink, leading=20)
    img.save(os.path.join(OUT, "v3.png"), optimize=True)


variant1()
variant2()
variant3()
for name in ("v1.png", "v2.png", "v3.png"):
    p = os.path.join(OUT, name)
    im = Image.open(p)
    print(name, im.size, os.path.getsize(p), "bytes")
