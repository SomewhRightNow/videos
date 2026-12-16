"""CHRISTMAS 1926 (Four Generations Ago, video 1). One warm cork wall, left to right through the day:
cold open (candle tree) -> morning (stocking, orange) -> the tree (lights, lead tinsel) -> presents
(toys, Pooh) -> dinner -> prohibition (poison, Bellevue) -> evening (radio, national tree) -> close.
All photos: Library of Congress (see credits.md). Times come from the voice (doc.L / doc.W).
"""
from engine import HILITE, BigText, Card, Counter, Film, PenMark, Print, Stamp, StringLine

CREAM = (244, 238, 226)
INK = (30, 26, 22)
RED = (176, 24, 20)
GOLD = (226, 178, 72)

A, B, C, D, E_, F, G, Z = 0, 9500, 19500, 29000, 38500, 48500, 60000, 75000   # cluster centres (x)


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="wall")
    cam, foc, cue, shot = film.cam, film.focus, film.cue, film.shot

    def label_text(text, x, y, t, size=230, out=None, bar=HILITE, rgb=INK):
        return film.add(BigText(text, x, y, size, t, t_out=out, bar=bar, bar_h=0.92, rgb=rgb, shadow=False, type_on=0.45))

    # ===================================================== COLD OPEN (1-3)
    p01 = film.add(Print("P01", A, 250, 2500, rot=-1.4, t_in=L(1) - 0.2))
    label_text("DECEMBER 24, 1926", A, -1900, L(1) + 0.3, size=300)
    cx, cy = doc.on(p01, 0.45, 0.22)
    film.add(PenMark("ellipse", cx, cy, 1500, 700, t_in=W(1, "candles") - 0.25, dur=0.5, width=24, seed=2, rot=-3, rgb=RED))
    film.add(BigText("TREE FIRES", A + 2900, -700, 420, W(2, "fires") - 0.1, rgb=CREAM, hit=0.5))
    film.add(BigText("EVERY DECEMBER", A + 2900, -150, 170, W(2, "December"), rgb=GOLD, grunge=False))
    film.add(Print("P03", A + 3300, 1700, 2300, rot=1.8, t_in=L(3) - 0.1, label="FAMILY CHRISTMAS DINNER, 1921", label_t=L(3) + 0.5))
    title_t = W(3, "four") - 0.1
    film.add(BigText("CHRISTMAS 1926", A + 1500, -3300, 720, title_t, rgb=CREAM, hit=0.8))
    film.add(BigText("FOUR GENERATIONS AGO", A + 1500, -2650, 220, title_t + 0.4, rgb=GOLD, grunge=False))
    cue("boom", title_t, 0.5)

    cam(0.0, A, 0, 1.05, -0.8)
    foc(0.0, A, 0, 1700, 0.5)
    cam(L(1) + 1.2, A, -500, 0.78, -0.4)
    foc(L(1) + 1.2, A, -500, 2000, 0.5)
    shot(W(1, "candles") + 0.1, cx, cy + 150, 1.15, -1.0)
    shot(L(2) + 0.4, A + 2000, -300, 0.62, 0.0, strength=0.45)
    shot(E(2) - 0.2, A + 2500, -400, 0.66, 0.3, strength=0.45)
    shot(L(3) + 0.4, A + 3300, 1600, 0.82, 0.8)
    shot(title_t + 0.6, A + 1500, -1200, 0.36, 0.0, strength=0.25)
    shot(E(3) + 0.6, A + 1600, -1300, 0.34, -0.2, strength=0.25)

    # ===================================================== MORNING (4-8)
    film.add(StringLine((A + 3300, 2900), (B - 1600, -1500), t_in=L(4) - 0.2, dur=0.8, sag=0.04, width=14))
    film.add(Print("P04", B, -2100, 4200, rot=-0.8, t_in=L(4) - 0.1, label="'TWAS THE NIGHT BEFORE CHRISTMAS, 1925", label_t=L(4) + 0.6))
    label_text("CHRISTMAS MORNING", B, -3500, W(4, "morning") - 0.1, size=230)
    p05 = film.add(Print("P05", B - 1500, 1300, 1800, rot=1.5, t_in=W(5, "orange") - 0.25))
    film.add(BigText("AN ORANGE", B - 1500, -250, 360, W(5, "orange"), rgb=CREAM, hit=0.6))
    ox, oy = doc.on(p05, 0.5, 0.35)
    film.add(PenMark("ellipse", ox, oy, 1100, 900, t_in=W(6, "orange") - 0.2, dur=0.45, width=22, seed=6, rgb=RED))
    film.add(BigText("A SMALL LUXURY", B - 1500, 3150, 190, W(6, "luxury") - 0.2, rgb=GOLD, grunge=False))
    film.add(Print("P06", B + 700, 1250, 1400, rot=-2.0, t_in=L(7) - 0.1))
    label_text("SINCE 1908", B + 700, 2650, W(7, "selling"), size=210)
    film.add(Print("P07", B + 3100, 700, 1900, rot=2.2, t_in=L(8) - 0.1, label="CHRISTMAS DOLLS, 1919", label_t=W(8, "toy")))
    film.add(BigText("NUTS · CANDY · ONE TOY", B + 3100, 2250, 170, W(8, "nuts") - 0.1, rgb=CREAM, grunge=False))

    shot(L(4) + 0.5, B - 300, -1800, 0.55, 0.0, strength=0.4)
    shot(E(4), B, -2000, 0.62, -0.3, strength=0.45)
    shot(W(5, "orange") + 0.25, B - 1500, 700, 0.62, 0.6)
    shot(W(6, "orange") + 0.1, ox, oy, 0.95, 0.9)
    shot(W(6, "luxury"), B - 1500, 1600, 0.6, 0.6)
    shot(L(7) + 0.4, B + 700, 1500, 0.75, -0.6)
    shot(E(7), B + 650, 1700, 0.78, -0.8)
    shot(L(8) + 0.4, B + 3100, 900, 0.72, 0.8)
    shot(E(8) + 0.2, B + 3000, 1100, 0.68, 1.0)

    # ===================================================== THE TREE (9-13)
    p02 = film.add(Print("P02", C, 0, 2600, rot=-1.0, t_in=L(9) - 0.6, label="THE DICKEY FAMILY TREE, 1923", label_t=L(9) + 0.4))
    film.add(Print("P08", C + 2900, -1500, 1700, rot=2.0, t_in=L(10) - 0.05))
    label_text("1919 · READY-MADE LIGHTS", C + 2900, 0, W(10, "General") - 0.1, size=190)
    film.add(Print("P09", C + 3000, 2000, 2200, rot=-1.6, t_in=W(11, "farms") - 0.3, label="FARMHOUSE KITCHEN, 1925", label_t=W(11, "farms") + 0.3))
    film.add(BigText("NO ELECTRICITY", C + 3000, 3600, 260, W(11, "electricity") - 0.1, rgb=CREAM, hit=0.4))
    tx, ty = doc.on(p02, 0.55, 0.3)
    film.add(Stamp("LEAD", tx, ty, size=420, rot=-10, t_in=W(12, "lead") - 0.05))
    film.add(BigText("NEVER TARNISHES", C, -2050, 230, W(13, "tarnishes") - 0.2, rgb=CREAM, grunge=False))
    film.add(BigText("NOBODY WORRIED", C, -1650, 170, W(13, "dangerou") - 0.3, rgb=GOLD, grunge=False))
    cue("riser", L(9) - 1.0, 0.35, dur=0.9)

    shot(L(9) + 0.3, C, -100, 0.6, -0.4)
    shot(E(9) + 0.2, C, 100, 0.66, -0.6)
    shot(W(10, "General") + 0.3, C + 2900, -900, 0.72, 0.6)
    shot(E(10) - 0.2, C + 2900, -800, 0.75, 0.8)
    shot(W(11, "farms") + 0.2, C + 3000, 2300, 0.66, -0.6)
    shot(E(11) - 0.2, C + 2950, 2500, 0.68, -0.4)
    shot(L(12) + 0.5, tx, ty, 0.95, -0.8)
    shot(W(12, "lead") + 0.2, tx, ty, 1.05, -1.0)
    shot(L(13) + 0.4, C, -700, 0.62, -0.4)
    shot(E(13), C, -600, 0.6, -0.2)

    # ===================================================== PRESENTS (14-19)
    film.add(StringLine((C + 1300, 1300), (D - 2400, -2000), t_in=L(14) - 0.3, dur=0.8, sag=0.04, width=14))
    film.add(Print("P10", D - 1200, -1000, 2500, rot=1.2, t_in=L(14) - 0.15, label="TOY DEPARTMENT, 1924", label_t=W(14, "new")))
    film.add(Print("P11", D + 1500, 1100, 2300, rot=-1.8, t_in=W(15, "box") - 0.2))
    label_text("TINKERTOY · LINCOLN LOGS", D + 1500, 2850, W(15, "Tinkertoys") - 0.05, size=190)
    film.add(BigText("ELECTRIC TRAIN", D - 1300, 1200, 330, W(16, "train") - 0.15, rgb=CREAM, hit=0.4))
    film.add(Stamp("A DREAM", D - 1300, 1900, size=260, rot=-6, t_in=W(16, "dream") - 0.05))
    film.add(Card(D + 4600, -900, 2300, 2900, W(17, "book") - 0.2, title="WINNIE-THE-POOH",
                  lines=["A. A. MILNE", "", "FIRST EDITION", "1926"], rgb=(236, 226, 204), text_rgb=INK, accent=RED,
                  title_size=175, body_size=150))
    label_text("OCTOBER 14, 1926", D + 4600, -2800, W(18, "ten") - 0.1, size=200)
    film.add(Counter(D + 4600, 1750, 620, 150000, W(19, "hundred") - 0.1, dur=1.2, caption="U.S. COPIES IN 1926"))

    shot(L(14) + 0.3, D - 1200, -900, 0.66, 0.4)
    shot(E(14), D - 1150, -800, 0.7, 0.6)
    shot(W(15, "box") + 0.2, D + 1500, 1400, 0.66, -0.6)
    shot(E(15) - 0.1, D + 1500, 1700, 0.62, -0.4)
    shot(W(16, "train") + 0.1, D - 1300, 1500, 0.72, 0.3)
    shot(E(16), D - 1300, 1600, 0.75, 0.5)
    shot(L(17) + 0.3, D + 4600, -900, 0.66, 0.6)
    shot(W(18, "Winnie") + 0.1, D + 4600, -1300, 0.74, 0.8)
    shot(W(19, "hundred") + 0.3, D + 4600, 1300, 0.68, 0.4)
    shot(E(19) + 0.1, D + 4600, 1400, 0.7, 0.2)

    # ===================================================== DINNER (20-25)
    film.add(Print("P12", E_ - 1300, -600, 2300, rot=-1.5, t_in=L(20) - 0.25, label="CHRISTMAS DINNER PARTY, 1919", label_t=L(20) + 0.6))
    film.add(Card(E_ + 1800, -700, 2600, 3000, L(21) - 0.1, title="CHRISTMAS DINNER",
                  lines=["Roast turkey or goose", "Oyster dressing", "Cranberry sauce", "Candied sweet potatoes", "", "(recreation)"],
                  rgb=(240, 232, 214), text_rgb=INK, accent=RED, title_size=210, body_size=135))
    film.add(PenMark("strike", E_ + 1460, -1455, 1550, 0, t_in=W(22, "expensive") - 0.2, dur=0.35, width=26, rgb=RED))
    label_text("CHICKEN IT WAS", E_ + 1800, 1300, W(22, "Chicken") - 0.05, size=230)
    film.add(BigText("PLUM PUDDING", E_ + 300, 2650, 380, W(23, "plum") - 0.15, rgb=CREAM, hit=0.4))
    film.add(BigText("BUTTER · SUGAR · BRANDY", E_ + 300, 3250, 180, W(24, "butter"), rgb=GOLD, grunge=False))
    film.add(PenMark("underline", E_ + 1250, 3330, 1100, 30, t_in=W(24, "brandy") - 0.15, dur=0.35, width=24, rgb=RED))

    shot(L(20) + 0.3, E_ - 1300, -500, 0.66, -0.4)
    shot(E(20), E_ - 1250, -500, 0.7, -0.6)
    shot(L(21) + 0.4, E_ + 1800, -700, 0.72, 0.4)
    shot(E(21) - 0.3, E_ + 1800, -500, 0.75, 0.6)
    shot(W(22, "expensive") + 0.1, E_ + 1800, 0, 0.62, 0.3)
    shot(W(23, "plum") + 0.2, E_ + 300, 2700, 0.72, -0.3)
    shot(W(24, "brandy") + 0.2, E_ + 900, 3100, 0.85, -0.5)
    cue("riser", L(25) - 0.2, 0.5, dur=2.6)
    shot(L(25) + 1.2, E_ + 3500, 1000, 0.42, 0.0, strength=0.75)
    shot(E(25) + 0.3, E_ + 5000, 400, 0.4, 0.3, strength=0.8)

    # ===================================================== PROHIBITION (26-32)
    film.add(Print("P13", F - 1500, -1000, 2600, rot=1.4, t_in=L(26) - 0.2, label="RAID, WASHINGTON, 1923", label_t=W(26, "illegal")))
    label_text("PROHIBITION · SINCE 1920", F - 1500, -2700, W(26, "Prohibition") - 0.1, size=210, bar=RED, rgb=CREAM)
    film.add(Print("P14", F + 1500, -900, 2400, rot=-1.6, t_in=L(27) - 0.1))
    film.add(Stamp("ILLEGAL", F + 1500, -700, size=330, rot=-8, t_in=W(27, "against") - 0.05))
    film.add(Print("P15", F - 600, 1900, 2300, rot=-1.0, t_in=L(28) - 0.15, label="SEIZED LIQUOR, 1922", label_t=W(28, "smuggled")))
    film.add(BigText("SMUGGLED", F - 600, 3600, 300, W(28, "smuggled") - 0.05, rgb=CREAM, hit=0.4))
    film.add(Print("P18", F + 2100, 1900, 2000, rot=1.8, t_in=L(29) - 0.1))
    film.add(Print("P16", F + 5000, -900, 2500, rot=-1.2, t_in=L(30) - 0.15,
                   label="POISONOUS LIQUORS, CHICAGO, 1924", label_t=W(30, "industrial")))
    film.add(Stamp("POISON", F + 5000, -800, size=380, rot=9, t_in=W(30, "poisoned") - 0.05))
    film.add(Print("P17", F + 5200, 2200, 1700, rot=1.6, t_in=L(31) - 0.1, label="BELLEVUE HOSPITAL, NEW YORK", label_t=W(31, "Bellevue")))
    label_text("DEC 24, 1926", F + 7000, 1500, W(31, "Christmas") + 0.1, size=200)
    film.add(BigText("DOZENS DEAD", F + 7000, 2600, 330, W(32, "dozens") - 0.1, rgb=(230, 70, 60), hit=0.6))
    film.add(BigText("IN ONE WEEK", F + 7000, 3100, 170, W(32, "dozens") + 0.3, rgb=CREAM, grunge=False))
    for k in range(3):
        cue("heartbeat", L(32) + 0.2 + k * 1.1, 0.5)

    shot(L(26) + 0.4, F - 1500, -1300, 0.6, 0.5)
    shot(E(26), F - 1500, -1200, 0.66, 0.7)
    shot(L(27) + 0.4, F + 1500, -900, 0.7, -0.4)
    shot(E(27), F + 1500, -800, 0.74, -0.6)
    shot(L(28) + 0.3, F - 600, 2300, 0.68, -0.3)
    shot(E(28), F - 600, 2500, 0.7, -0.2)
    shot(L(29) + 0.4, F + 2100, 1900, 0.62, 0.6, strength=0.7)
    shot(E(29) - 0.1, F + 2150, 2000, 0.66, 0.8, strength=0.7)
    shot(L(30) + 0.3, F + 5000, -900, 0.66, -0.4)
    shot(W(30, "poisoned") + 0.15, F + 5000, -800, 0.8, -0.6)
    shot(L(31) + 0.4, F + 5800, 2000, 0.58, 0.4)
    shot(W(31, "Bellevue"), F + 5300, 2200, 0.7, 0.6)
    shot(L(32) + 0.4, F + 6600, 2600, 0.62, 0.2, strength=0.65)
    shot(E(32), F + 6800, 2700, 0.66, 0.0, strength=0.65)

    # ===================================================== EVENING (33-38)
    cue("riser", L(33) - 0.9, 0.3, dur=0.8)
    film.add(Print("P19", G - 1500, -1100, 2400, rot=-1.2, t_in=L(33) - 0.2))
    film.add(Print("P20", G + 1300, -1000, 2400, rot=1.4, t_in=L(34) - 0.1, label="LISTENING IN, c. 1925", label_t=W(34, "radio") - 0.4))
    label_text("THE RADIO", G + 1300, -2550, W(34, "radio") - 0.1, size=300)
    film.add(Print("P21", G, 1700, 2300, rot=-1.8, t_in=L(35) - 0.1))
    film.add(BigText("MILLIONS OF HOMES", G, 3300, 230, W(35, "millions") - 0.1, rgb=CREAM, grunge=False))
    film.add(Print("P22", G + 4700, -1100, 2200, rot=1.0, t_in=L(36) - 0.1, label="THE NATIONAL CHRISTMAS TREE, 1923", label_t=L(36) + 0.7))
    label_text("WASHINGTON, D.C.", G + 4700, -2650, W(36, "Washington"), size=220)
    film.add(Print("P23", G + 7300, -800, 1800, rot=-1.8, t_in=L(37) - 0.1, label="CALVIN COOLIDGE", label_t=W(37, "Coolidge")))
    film.add(BigText("1923", G + 7300, -2400, 420, W(37, "nineteen"), rgb=CREAM, hit=0.5))
    film.add(Print("P24", G + 5000, 2000, 1600, rot=2.0, t_in=L(38) - 0.1))
    film.add(Counter(G + 7400, 1700, 560, 2500, W(38, "twenty") - 0.1, dur=1.1, caption="ELECTRIC BULBS"))
    film.add(BigText("48-FOOT FIR · VERMONT", G + 7400, 2650, 160, W(38, "forty") - 0.1, rgb=GOLD, grunge=False))

    shot(L(33) + 0.4, G - 1500, -1000, 0.62, -0.4)
    shot(E(33), G - 1400, -900, 0.66, -0.2)
    shot(L(34) + 0.4, G + 1300, -1100, 0.68, 0.5)
    shot(E(34), G + 1300, -1400, 0.7, 0.7)
    shot(L(35) + 0.4, G, 1900, 0.66, -0.6)
    shot(E(35), G, 2200, 0.64, -0.4)
    shot(L(36) + 0.4, G + 4700, -1300, 0.68, 0.5)
    shot(L(37) + 0.4, G + 7300, -1000, 0.7, -0.5)
    shot(E(37), G + 7300, -1200, 0.72, -0.7)
    shot(L(38) + 0.3, G + 6200, 1900, 0.6, 0.3)
    shot(E(38), G + 6400, 2000, 0.62, 0.5)

    # ===================================================== CLOSE (39-41)
    # 39: the day in four hits, at the closing wall
    for k, (word, txt, rgb) in enumerate((("orange", "AN ORANGE", CREAM), ("Candles", "CANDLES", CREAM),
                                          ("Lead", "LEAD", GOLD), ("Poison", "POISON", (230, 70, 60)))):
        film.add(BigText(txt, Z - 2600 + k * 1750, -900 + (k % 2) * 420, 420, W(39, word) - 0.08, t_out=L(40) - 0.25, rgb=rgb, hit=0.45))
    shot(L(39) + 0.2, Z - 200, -700, 0.5, -0.3, strength=0.25)
    shot(E(39) - 0.2, Z + 200, -650, 0.53, 0.2, strength=0.25)
    film.add(Print("P25", Z, 300, 2700, rot=-1.0, t_in=L(40) + 0.05, label="THE COOLIDGES AT CHRISTMAS, 1925", label_t=L(40) + 0.8))
    film.add(Print("P26", Z + 3100, 500, 2000, rot=2.0, t_in=W(40, "waiting") - 0.3))
    film.add(BigText("FOUR GENERATIONS AGO", Z + 1300, -2350, 520, L(41) - 0.2, rgb=CREAM, hit=0.6))
    label_text("WHAT WOULD YOU MISS MOST?", Z + 1300, -1650, W(41, "miss") - 0.1, size=230)
    shot(L(40) + 0.6, Z, 300, 0.62, -0.3)
    shot(W(40, "hundred"), Z + 1300, 300, 0.45, 0.0, strength=0.35)
    shot(L(41) + 0.6, Z + 1300, -900, 0.42, 0.0, strength=0.3)
    cam(film.duration, Z + 1300, -700, 0.36, 0.0)
    foc(film.duration, Z + 1300, -700, 6000, 0.25)

    film.fade_in, film.fade_out = 0.6, 2.4
    return film
