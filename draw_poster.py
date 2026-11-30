#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up the world news of
Sunday, 29 November 2026.

Rendered programmatically with PIL so every letter is crisp rendered text
(no AI-generated imagery, no garbled words). Deterministic: same fonts +
same code -> same bytes.

Stories (all happened or were first reported on 29 Nov 2026; see README.md):
  * Spain: People's Party + Vox win a majority; PM Sanchez concedes defeat
  * Iran says two tankers hit mines in the Strait of Hormuz; Pakistan sends
    troops to Saudi Arabia after Houthi strikes
  * Russia says it downed 1,246 Ukrainian drones overnight; strikes kill 10+
  * Magnitude 5.0 quake off Manhattan Beach, California; 90+ aftershocks
  * Black Friday online sales hit a record $13.1bn (Adobe); US regulators
    close United Fidelity Bank ($5.9bn), biggest US bank failure since 2024
  * WHO: worldwide measles deaths fall to a historic low
  * Israel: Eisenkot breaks off unity talks with Netanyahu
  * Sport: France 40-34 South Africa, first Nations Championship;
    Italy win a fourth straight Davis Cup
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 52
CW = W - 2 * MARGIN  # 920

PAPER = (250, 247, 240)
INK = (18, 18, 18)
BODY = (38, 38, 38)
GRAY = (92, 92, 92)
RED = (166, 25, 46)
HAIR = (196, 190, 176)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def draw_tracked(draw, cx, y, s, f, fill, tracking=5):
    widths = [draw.textlength(ch, font=f) for ch in s]
    total = sum(widths) + tracking * (len(s) - 1)
    x = cx - total / 2
    for ch, w in zip(s, widths):
        draw.text((x, y), ch, font=f, fill=fill)
        x += w + tracking


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- frame ---------------------------------------------------------------------
d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=5)
d.rectangle([26, 26, W - 27, H - 27], outline=INK, width=1)

# ---- masthead (y 38..196) ---------------------------------------------------------
y = 38
f_title = font(SERIF_B, 50)
title = "THE WORLD IN ONE DAY"
d.text(((W - text_w(d, title, f_title)) / 2, y), title, font=f_title, fill=INK)
y += 62
d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=2)
y += 8
draw_tracked(d, W / 2, y, "SUNDAY, 29 NOVEMBER 2026", font(SANS_B, 34), RED)
y += 46
d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=5)
y += 3
d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=1)
y += 7
f_src = font(SANS, 19)
src = ("Reports: Reuters · AP · BBC · Financial Times · "
       "Al Jazeera · The Guardian")
d.text(((W - text_w(d, src, f_src)) / 2, y), src, font=f_src, fill=GRAY)
y += 26
assert y <= 200, y

# ---- main story: Spain, two columns (y ~204..404) ----------------------------------
LEFT_W = 480
RX = MARGIN + LEFT_W + 28
RW = W - MARGIN - RX  # right column width
top = y
# left: giant two-line headline
size = 84
while text_w(d, "SPAIN SWINGS", font(SERIF_B, size)) > LEFT_W:
    size -= 2
f_big = font(SERIF_B, size)
d.text((MARGIN, top + 6), "SPAIN SWINGS", font=f_big, fill=INK)
d.text((MARGIN, top + 6 + size + 10), "RIGHT", font=f_big, fill=INK)
# right: kicker, summary, flag stripe
ry = top
d.text((RX, ry), "SPAIN  ·  GENERAL ELECTION", font=font(SANS_B, 22), fill=RED)
ry += 30
f_sub = font(SERIF, 24)
sub = ("The People's Party and far-right Vox win a majority in the snap "
       "election; Sánchez concedes, ending eight years in power.")
sub_lines = wrap(d, sub, f_sub, RW)
assert len(sub_lines) <= 4, sub_lines
for line in sub_lines:
    d.text((RX, ry), line, font=f_sub, fill=INK)
    ry += 30
ry += 8
d.rectangle([RX, ry, RX + 220, ry + 7], fill=(170, 21, 27))
d.rectangle([RX, ry + 7, RX + 220, ry + 19], fill=(241, 191, 0))
d.rectangle([RX, ry + 19, RX + 220, ry + 26], fill=(170, 21, 27))
y = top + 200
d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=2)
y += 14

# ---- story grid: 2 rows x 2 columns (y ~418..828) -----------------------------------
GUTTER = 36
COL_W = (CW - GUTTER) // 2
f_kick2 = font(SANS_B, 21)
f_head2 = font(SERIF_B, 31)
f_body2 = font(SANS, 23)


def cell(x, cy, kick, head, body):
    d.rectangle([x, cy + 3, x + 13, cy + 16], fill=RED)
    d.text((x + 23, cy), kick, font=f_kick2, fill=RED)
    hy = cy + 28
    head_lines = wrap(d, head, f_head2, COL_W)
    assert len(head_lines) <= 2, (head, head_lines)
    for line in head_lines:
        d.text((x, hy), line, font=f_head2, fill=INK)
        hy += 36
    by = hy + 4
    body_lines = wrap(d, body, f_body2, COL_W)
    assert len(body_lines) <= 3, (body, body_lines)
    for line in body_lines:
        d.text((x, by), line, font=f_body2, fill=BODY)
        by += 28
    return by


rows = [
    [("MIDDLE EAST", "Iran Says Two Tankers Hit Mines in Hormuz",
      "Tehran reports the blasts amid a US blockade. Pakistan sends "
      "troops after Houthi strikes."),
     ("UKRAINE WAR", "Russia Downs 1,246 Drones in One Night",
      "Moscow claims one of the war's largest drone barrages; strikes "
      "kill 10+ in Kharkiv and Odesa.")],
    [("UNITED STATES", "90+ Aftershocks After Quake off Los Angeles",
      "Magnitude 5.0 quake off Manhattan Beach rattles Los Angeles. "
      "No major damage reported."),
     ("ECONOMY", "Black Friday Sales Hit Record $13.1bn",
      "Online sales jump 11% to a record, Adobe says. A $5.9bn bank "
      "failure is the biggest since 2024.")],
]
for row in rows:
    ends = [cell(MARGIN + i * (COL_W + GUTTER), y, *s) for i, s in enumerate(row)]
    y = max(ends) + 13
    d.line([MARGIN, y, W - MARGIN, y], fill=HAIR, width=1)
    y += 13
assert y <= 836, y

# ---- briefs row: health + Israel (y ~842..918) ---------------------------------------
f_kick3 = font(SANS_B, 20)
f_head3 = font(SERIF_B, 25)
f_body3 = font(SANS, 20)


def brief(x, kick, head, body):
    d.rectangle([x, cy + 2, x + 12, cy + 14], fill=RED)
    d.text((x + 21, cy), kick, font=f_kick3, fill=RED)
    hy = cy + 26
    head_lines = wrap(d, head, f_head3, COL_W)
    assert len(head_lines) == 1, (head, head_lines)
    d.text((x, hy), head_lines[0], font=f_head3, fill=INK)
    by = hy + 33
    body_lines = wrap(d, body, f_body3, COL_W)
    assert len(body_lines) == 1, (body, body_lines)
    d.text((x, by), body_lines[0], font=f_body3, fill=BODY)
    return by + 24


cy = y
ends = [
    brief(MARGIN, "HEALTH", "Measles Deaths: Historic Low",
          "Lowest level ever recorded, the WHO says."),
    brief(MARGIN + COL_W + GUTTER, "ISRAEL", "Unity Talks Collapse",
          "Eisenkot breaks off Netanyahu's offer."),
]
y = max(ends) + 10
assert y <= 926, y

# ---- sport band (y ~930..992) ----------------------------------------------------------
band_h = 62
d.rectangle([MARGIN, y, W - MARGIN, y + band_h], fill=INK)
f_sport = font(SANS_B, 23)
sport = [
    "SPORT  France beat world champions South Africa 40–34",
    "First Nations Championship · Italy: 4th straight Davis Cup",
]
for line in sport:
    assert text_w(d, line, f_sport) <= CW - 40, line
sy = y + 6
for line in sport:
    d.text((MARGIN + 20, sy), line, font=f_sport, fill=PAPER)
    sy += 29
y += band_h
assert y <= 994, y
img.save("entry.png", format="PNG")
print(f"wrote entry.png, layout ends at y={y}")
