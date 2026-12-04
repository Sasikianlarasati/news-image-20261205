#!/usr/bin/env python3
"""Draw the 5 Dec 2026 news-image entry, 1024x1024.

Fresh design for this edition: masthead with dateline, one lead panel
for the Kyiv strikes, eight numbered story tiles in two columns, and
an "also today" strip. Stories verified against live reporting on the
morning of 5 Dec 2026 (BBC/Reuters via digests, JagranJosh, Studmentor,
Mildgrim News, iHeart News Fix). The Kyiv strikes happened on Wed 3 Dec
but remain the lead story on every 5 Dec front page, with Germany's
ambassador summons and IRIS-T pledge on 4 Dec; the Sarov fire was the
evening of 3 Dec, likewise still front-page on 5 Dec.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (10, 15, 26)
PANEL = (20, 30, 50)
TILE = (24, 37, 60)
PAPER = (239, 241, 248)
MUTED = (165, 176, 195)
AMBER = (243, 184, 6)
RED = (229, 88, 47)
TEAL = (47, 197, 183)
BLUE = (92, 142, 240)
LILAC = (169, 131, 246)
GREEN = (86, 190, 110)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


F_KICK = font("DejaVuSans-Bold.ttf", 20)
F_DATE = font("DejaVuSans-Bold.ttf", 54)
F_DAY = font("DejaVuSans.ttf", 22)
F_TAG = font("DejaVuSans-Bold.ttf", 18)
F_LEAD = font("DejaVuSans-Bold.ttf", 29)
F_BODY = font("DejaVuSans.ttf", 19)
F_CHIP = font("DejaVuSans-Bold.ttf", 17)
F_NO = font("DejaVuSans-Bold.ttf", 16)
F_TTAG = font("DejaVuSans-Bold.ttf", 14)
F_THEAD = font("DejaVuSans-Bold.ttf", 19)
F_TBODY = font("DejaVuSans.ttf", 16)
F_ALSO_T = font("DejaVuSans-Bold.ttf", 15)
F_ALSO = font("DejaVuSans.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 13)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def wrap(text, face, width):
    lines = []
    for part in text.split("\n"):
        line = ""
        for word in part.split():
            cand = (line + " " + word).strip()
            if d.textlength(cand, font=face) <= width:
                line = cand
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def block(x, y, rows, face, colour, gap):
    for row in rows:
        d.text((x, y), row, font=face, fill=colour)
        y += gap
    return y


# ---------- masthead ----------
d.text((36, 22), "THE WORLD IN ONE PAGE", font=F_KICK, fill=AMBER)
d.text((36, 48), "5 DECEMBER 2026", font=F_DATE, fill=PAPER)
day = "SATURDAY"
d.text((W - 36 - d.textlength(day, font=F_DAY), 34), day,
       font=F_DAY, fill=MUTED)
d.text((W - 36 - d.textlength("make.fun · news-image-20261205",
       font=F_FOOT), 64), "make.fun · news-image-20261205",
       font=F_FOOT, fill=MUTED)
d.rectangle([0, 104, W, 107], fill=AMBER)

# ---------- lead: Kyiv ----------
LX, LY, LW, LH = 36, 124, 952, 168
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=14, fill=PANEL)
d.rectangle([LX, LY + 14, LX + 6, LY + LH - 14], fill=AMBER)
d.text((LX + 26, LY + 13), "LEAD  •  KYIV", font=F_TAG, fill=AMBER)
head = "Russian strikes kill 25 across Ukraine"
y = block(LX + 26, LY + 40, wrap(head, F_LEAD, LW - 52),
          F_LEAD, PAPER, 35)
body = ("Drones hit Kyiv's historic centre: the German embassy and the "
        "National Opera are damaged, an 80-year-old orchestra musician is "
        "among the dead. Berlin summons Russia's ambassador and rushes "
        "IRIS-T missiles to Ukraine.")
block(LX + 26, y + 5, wrap(body, F_BODY, LW - 52), F_BODY, MUTED, 25)
chip = "25 DEAD"
cw = d.textlength(chip, font=F_CHIP) + 28
d.rounded_rectangle([LX + LW - cw - 16, LY + 13, LX + LW - 16, LY + 41],
                    radius=8, fill=AMBER)
d.text((LX + LW - cw - 2, LY + 17), chip, font=F_CHIP, fill=BG)

# ---------- eight tiles ----------
stories = [
    ("SAROV", RED,
     "Fire kills 5 at nuclear centre",
     "A fire at Russia's largest nuclear research centre in Sarov kills "
     "five staff; officials say there is no radiation risk."),
    ("GAZA", LILAC,
     "Winter rains flood Gaza camps",
     "Torrential rain floods displacement camps across Gaza, worsening "
     "conditions for families already living in tents."),
    ("INDIA", GREEN,
     "RBI hikes repo rate to 6%",
     "India's central bank raises its policy rate by 50 basis points to "
     "6% in an attempt to tame inflation."),
    ("HORN OF AFRICA", AMBER,
     "UN seeks $2.8bn to avert famine",
     "The UN appeals for $2.8 billion in humanitarian aid to tackle "
     "hunger and the risk of famine in the Horn of Africa."),
    ("CHINA", BLUE,
     "Kim ends state visit to China",
     "North Korea's Kim Jong Un concludes his visit to Beijing after "
     "talks with President Xi Jinping on closer ties."),
    ("BRUSSELS", TEAL,
     "Germany seeks Ukraine aid lock-in",
     "Berlin proposes an EU budget mechanism to fund Ukraine beyond the "
     "€100bn already earmarked, as the war nears five years."),
    ("CHESS", BLUE,
     "Gukesh draws Game 7 of final",
     "World champion D Gukesh holds a tough draw against Javokhir "
     "Sindarov in Game 7 of the World Chess Championship."),
    ("LONDON", AMBER,
     "AI titans meet at the Palace",
     "Nvidia, OpenAI and Anthropic chiefs join King Charles at "
     "Buckingham Palace to unveil principles for responsible AI."),
]
TX, TY = 36, 304
TW, TH, TG = 466, 118, 20
for i, (tag, colour, head, body) in enumerate(stories, start=1):
    tx = TX + (i - 1) % 2 * (TW + TG)
    ty = TY + (i - 1) // 2 * (TH + 11)
    d.rounded_rectangle([tx, ty, tx + TW, ty + TH], radius=12, fill=TILE)
    d.rectangle([tx, ty + 12, tx + 5, ty + TH - 12], fill=colour)
    d.text((tx + 18, ty + 9), f"{i:02d}", font=F_NO, fill=colour)
    d.text((tx + 52, ty + 9), tag, font=F_TTAG, fill=colour)
    y = block(tx + 18, ty + 33, wrap(head, F_THEAD, TW - 36),
              F_THEAD, PAPER, 23)
    block(tx + 18, y + 3, wrap(body, F_TBODY, TW - 36),
          F_TBODY, MUTED, 20)

# ---------- also today ----------
AX, AY, AW = 36, 824, 952
d.text((AX, AY), "ALSO TODAY", font=F_ALSO_T, fill=AMBER)
items = [
    "Philippine Vice President Sara Duterte testifies in her Senate impeachment trial.",
    "WMO warns a powerful El Niño could run into 2027, raising heat, flood and drought risks.",
    "Macron urges French firms not to cut hiring of young people because of AI.",
]
y = AY + 25
for item in items:
    d.text((AX, y), "•", font=F_ALSO, fill=AMBER)
    y = block(AX + 18, y, wrap(item, F_ALSO, AW - 18), F_ALSO, MUTED, 20)
    y += 3
d.rectangle([0, 1004, W, H], fill=(13, 22, 40))
d.text((36, 1007), "Sources: BBC  •  Reuters  •  The Hindu  •  Mildgrim News",
       font=F_FOOT, fill=MUTED)

OUT = "/home/hatch/workspace/makefun/news-image-20261205/entry.png"
img.save(OUT)
print("saved", OUT, img.size)
