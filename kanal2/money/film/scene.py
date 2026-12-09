"""If Every Country Is in Debt, Where Did All The Money Come From?  (night look, gold = money, red = debt)

One board, clusters left to right, one per section. Every hit is timed with doc.W on the spoken word.
Charts and ledgers are drawn in code from cited figures (facts.md); photos are CC0 (Art Institute of Chicago).
"""
import math

import skia

import engine
from engine import (Card, Film, GeoMap, Item, PenMark, Print, RegionFill, Route, Stamp,
                    draw_text, ease_in_out, ease_out_back, ease_out_cubic, paint, ramp, text_width)

class BigText(engine.BigText):
    def __init__(self, text, x, y, size, *a, **k):
        super().__init__(text, x, y, size * 1.35, *a, **k)


class Counter(engine.Counter):
    def __init__(self, x, y, size, *a, **k):
        super().__init__(x, y, size * 1.3, *a, **k)


GOLD = (238, 188, 72)
RED = (226, 66, 54)
WHITE = (244, 242, 236)
MUTE = (150, 160, 180)
CARD = (22, 28, 42)
CARD2 = (30, 38, 56)
GREEN = (96, 196, 136)

MAP_NIGHT = dict(sheet=(14, 18, 28), water=(16, 24, 40), land=(54, 62, 80), border=(92, 104, 126), relief=0.10,
                 neighbor=(40, 46, 60), neighbor_line=(70, 78, 96), dark=(30, 34, 44), dark_line=(50, 56, 70), frame=(70, 80, 100))


# ---------------------------------------------------------------- custom items
class Box(Item):
    """Generic: subclasses set self.x, self.y, self.R (half-size for culling)."""
    R = 4000

    def bounds(self, res):
        return skia.Rect.MakeLTRB(self.x - self.R, self.y - self.R, self.x + self.R, self.y + self.R)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def panel(c, x, y, w, h, a, rgb=CARD, r=40):
    rr = rrect(x, y, w, h, r)
    c.save(); c.translate(0, 26); c.drawRRect(rr, paint((0, 0, 0), 0.45 * a, blur=50)); c.restore()
    c.drawRRect(rr, paint(rgb, 0.96 * a))
    c.drawRRect(rr, paint((255, 255, 255), 0.08 * a, stroke=4))


class RollCounter(Box):
    """Shows `start` from t_in, rolls to `value` at t_roll. fmt: callable(v) -> str."""
    z = 70

    def __init__(self, x, y, size, start, value, t_in, t_roll, dur=1.6, fmt=None, caption=None, rgb=WHITE, t_out=None, cap_rgb=MUTE):
        super().__init__(t_in, t_out)
        self.x, self.y, self.size, self.start, self.value, self.t_roll, self.dur = x, y, size * 1.3, start, value, t_roll, dur
        self.fmt = fmt or (lambda v: f"${v:,.0f}")
        self.caption, self.rgb, self.cap_rgb = caption, rgb, cap_rgb
        self.R = size * 8

    def cues(self):
        return [("ticks", self.t_roll, 0.6, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.35) * self.fade(t)
        if a <= 0:
            return
        u = ease_out_cubic(ramp(t, self.t_roll, self.dur))
        v = self.start + (self.value - self.start) * u
        draw_text(c, res, self.fmt(v), self.x, self.y + 10, self.size, "cond", (0, 0, 0), 0.5 * a, 0.03, "center")
        draw_text(c, res, self.fmt(v), self.x, self.y, self.size, "cond", self.rgb, a, 0.03, "center")
        if self.caption:
            draw_text(c, res, self.caption, self.x, self.y + self.size * 0.45, self.size * 0.2, "label", self.cap_rgb, 0.9 * a, 0.12, "center")


class Pie(Box):
    """Donut that sweeps in; slices = [(share, rgb, (big, small) label, t_label)]; highlight = (index, t)."""
    z = 30

    def __init__(self, x, y, r, t_in, slices, title=None, highlight=None, t_out=None, dur=1.2):
        super().__init__(t_in, t_out)
        self.x, self.y, self.r, self.slices, self.title, self.hl, self.dur = x, y, r, slices, title, highlight, dur
        self.R = r * 2.6

    def cues(self):
        return [("whoosh", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        sweep = ease_in_out(ramp(t, self.t_in, self.dur))
        total = sum(s[0] for s in self.slices)
        ang = -90.0
        rect = skia.Rect.MakeXYWH(self.x - self.r, self.y - self.r, 2 * self.r, 2 * self.r)
        c.drawCircle(self.x, self.y, self.r, paint((255, 255, 255), 0.05 * a))
        for i, (share, rgb, label, tl) in enumerate(self.slices):
            span = 360.0 * share / total
            pop = 0.0
            if self.hl and self.hl[0] == i:
                pop = ease_out_back(ramp(t, self.hl[1], 0.5)) * self.r * 0.12
            mid = math.radians(ang + span / 2)
            ox, oy = math.cos(mid) * pop, math.sin(mid) * pop
            p = skia.Path(); p.moveTo(self.x + ox, self.y + oy)
            p.arcTo(rect.makeOffset(ox, oy), ang, max(0.01, span * sweep), False); p.close()
            c.drawPath(p, paint(rgb, 0.95 * a))
            c.drawPath(p, paint((10, 12, 20), a, stroke=14))
            la = ramp(t, tl, 0.4) * a
            if la > 0 and label:
                lx = self.x + math.cos(mid) * self.r * 1.5 + ox * 2
                ly = self.y + math.sin(mid) * self.r * 1.5 + oy * 2
                big, name = label
                draw_text(c, res, big, lx, ly, self.r * 0.34, "cond", rgb, la, 0.02, "center")
                draw_text(c, res, name, lx, ly + self.r * 0.2, self.r * 0.11, "label", WHITE, la * 0.9, 0.1, "center")
            ang += span
        c.drawCircle(self.x, self.y, self.r * 0.5, paint((10, 13, 22), a))
        if self.title:
            draw_text(c, res, self.title, self.x, self.y + self.r * 2.1, self.r * 0.1, "label", MUTE, a, 0.14, "center")


class Bars(Box):
    """Horizontal bars; rows = [(label, value, rgb, t)]."""
    z = 30

    def __init__(self, x, y, w, row_h, rows, vmax, t_in, fmt, title=None, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.w, self.rh, self.rows, self.vmax, self.fmt, self.title = x, y, w, row_h, rows, vmax, fmt, title
        self.R = w

    def cues(self):
        return [("pop", r[3], 0.5, {}) for r in self.rows]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.4) * self.fade(t)
        if a <= 0:
            return
        H = self.rh * (len(self.rows) + 1.0)
        top = self.y - H / 2
        panel(c, self.x - self.w / 2, top - self.rh * 0.3, self.w, H + self.rh * 0.5, a)
        lab_w = self.w * 0.26
        x0 = self.x - self.w / 2 + lab_w
        bw_max = self.w * 0.5
        if self.title:
            draw_text(c, res, self.title, self.x, top + self.rh * 0.35, self.rh * 0.24, "label", MUTE, a, 0.12, "center")
        for i, (label, v, rgb, tr) in enumerate(self.rows):
            ra = ramp(t, tr, 0.3) * a
            if ra <= 0:
                continue
            yy = top + self.rh * (i + 1.2)
            draw_text(c, res, label, x0 - self.rh * 0.25, yy + self.rh * 0.17, self.rh * 0.42, "cond", WHITE, ra, 0.03, "right")
            u = ease_out_cubic(ramp(t, tr, 0.9))
            bw = bw_max * v / self.vmax * u
            c.drawRRect(rrect(x0, yy - self.rh * 0.3, max(1, bw), self.rh * 0.6, 14), paint(rgb, ra))
            draw_text(c, res, self.fmt(v * u), x0 + bw + self.rh * 0.25, yy + self.rh * 0.17, self.rh * 0.42, "cond", rgb, ra, 0.03)


class LineChart(Box):
    """Line through labelled points, drawn on from t_in over dur."""
    z = 30

    def __init__(self, x, y, w, h, pts, vmax, t_in, dur, fmt, title=None, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.w, self.h, self.pts, self.vmax, self.dur, self.fmt, self.title = x, y, w, h, pts, vmax, dur, fmt, title
        self.R = w

    def cues(self):
        return [("whoosh", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in - 0.6, 0.4) * self.fade(t)
        if a <= 0:
            return
        panel(c, self.x - self.w / 2, self.y - self.h / 2, self.w, self.h, a)
        px0, px1 = self.x - self.w * 0.36, self.x + self.w * 0.36
        py0, py1 = self.y + self.h * 0.3, self.y - self.h * 0.3
        if self.title:
            draw_text(c, res, self.title, self.x, self.y - self.h * 0.38, self.h * 0.055, "label", MUTE, a, 0.12, "center")
        c.drawLine(px0, py0, px1, py0, paint(MUTE, 0.5 * a, stroke=5))
        n = len(self.pts)
        P = [(px0 + (px1 - px0) * i / (n - 1), py0 + (py1 - py0) * v / self.vmax) for i, (_, v) in enumerate(self.pts)]
        u = ease_in_out(ramp(t, self.t_in, self.dur))
        seg = u * (n - 1)
        path = skia.Path(); path.moveTo(*P[0])
        for i in range(1, n):
            f = max(0.0, min(1.0, seg - (i - 1)))
            if f <= 0:
                break
            path.lineTo(P[i - 1][0] + (P[i][0] - P[i - 1][0]) * f, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * f)
        c.drawPath(path, paint(GOLD, a, stroke=36))
        for i, ((lab, v), (qx, qy)) in enumerate(zip(self.pts, P)):
            da = a * ramp(seg, i - 0.05, 0.3)
            if da <= 0:
                continue
            c.drawCircle(qx, qy, 34, paint(GOLD, da))
            c.drawCircle(qx, qy, 16, paint(CARD, da))
            draw_text(c, res, self.fmt(v), qx, qy - 90, self.h * 0.09, "cond", WHITE, da, 0.02, "center")
            draw_text(c, res, lab, qx, py0 + self.h * 0.1, self.h * 0.05, "label", MUTE, da, 0.1, "center")


class Phone(Box):
    """A phone showing account lines (illustration): rows = [((name, amount), rgb, t)]."""
    z = 30

    def __init__(self, x, y, h, t_in, rows, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.h, self.rows = x, y, h, rows
        self.R = h

    def cues(self):
        return [("pop", self.t_in, 0.6, {})] + [("click", r[2], 0.4, {}) for r in self.rows]

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.5), 1.1)
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        H = self.h; W = H * 0.66
        c.save(); c.translate(self.x, self.y + (1 - u) * 200)
        c.drawRRect(rrect(-W / 2 - 30, -H / 2 - 30, W + 60, H + 60, 120), paint((8, 9, 14), a))
        c.drawRRect(rrect(-W / 2 - 30, -H / 2 - 30, W + 60, H + 60, 120), paint((120, 130, 150), 0.5 * a, stroke=8))
        c.drawRRect(rrect(-W / 2, -H / 2, W, H, 90), paint((18, 24, 38), a))
        draw_text(c, res, "MY ACCOUNT", 0, -H / 2 + H * 0.1, H * 0.038, "label", MUTE, a, 0.16, "center")
        for i, ((name, amt), rgb, tr) in enumerate(self.rows):
            ra = ramp(t, tr, 0.3) * a
            if ra <= 0:
                continue
            yy = -H / 2 + H * (0.26 + 0.17 * i)
            c.drawRRect(rrect(-W * 0.43, yy - H * 0.065, W * 0.86, H * 0.13, 30), paint((255, 255, 255), 0.06 * ra))
            draw_text(c, res, name, -W * 0.37, yy + H * 0.014, H * 0.036, "label", WHITE, ra, 0.08)
            draw_text(c, res, amt, W * 0.37, yy + H * 0.022, H * 0.06, "cond", rgb, ra, 0.02, "right")
        c.restore()


class Press(Box):
    """A printing press (drawn) pushing notes out to the right: the myth."""
    z = 20

    def __init__(self, x, y, t_in, t0, t1, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.t0, self.t1 = x, y, t0, t1
        self.R = 5000

    def cues(self):
        return [("pop", self.t_in, 0.6, {})] + [("snip", self.t0 + i * 0.35, 0.3, {}) for i in range(int((self.t1 - self.t0) / 0.35))]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        x, y = self.x, self.y
        panel(c, x - 1300, y - 1000, 2200, 2000, a, CARD2, 30)
        for k in range(2):  # rollers
            cy = y - 260 + k * 520
            c.drawCircle(x + 600, cy, 230, paint((70, 80, 100), a))
            ang = t * 300 * (1 if k else -1)
            c.drawLine(x + 600, cy, x + 600 + 200 * math.cos(math.radians(ang)), cy + 200 * math.sin(math.radians(ang)), paint(MUTE, a, stroke=16))
        draw_text(c, res, "PRINTING PRESS", x - 200, y + 1300, 170, "cond", MUTE, a, 0.12, "center")
        if t < self.t0:
            return
        n = int((min(t, self.t1) - self.t0) / 0.35) + 1
        for i in range(n):
            tt = self.t0 + i * 0.35
            u = ease_out_cubic(ramp(t, tt, 0.8))
            nx = x + 900 + u * (1600 + (i % 4) * 160)
            ny = y + (i % 5 - 2) * 40 + u * (i % 3 - 1) * 320
            rot = (i * 37 % 21 - 10) * u
            c.save(); c.translate(nx, ny); c.rotate(rot)
            c.drawRRect(rrect(-420, -200, 840, 400, 16), paint((70, 132, 96), a))
            c.drawRRect(rrect(-380, -160, 760, 320, 12), paint((210, 232, 214), 0.6 * a, stroke=8))
            draw_text(c, res, "100", 0, 60, 170, "cond", (230, 244, 232), a, 0.02, "center")
            c.restore()


class Receipt(Box):
    """A goldsmith's paper receipt (illustration, generic wording)."""
    z = 25

    def __init__(self, x, y, t_in, w=1500, rot=0.0, t_out=None, move=None, sound=True):
        super().__init__(t_in, t_out)
        self.x, self.y, self.w, self.rot, self.move, self.sound = x, y, w, rot, move, sound
        self.R = w * 1.5 + (abs(move[0]) + abs(move[1]) if move else 0)

    def cues(self):
        return [("slide", self.t_in, 0.5, {})] if self.sound else []

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.6))
        a = ramp(t, self.t_in, 0.2) * self.fade(t)
        if a <= 0:
            return
        x, y = self.x, self.y
        if self.move:
            x -= self.move[0] * (1 - u); y -= self.move[1] * (1 - u)
        W, H = self.w, self.w * 0.62
        c.save(); c.translate(x, y); c.rotate(self.rot)
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 14, -H / 2 + 26, W, H), paint((0, 0, 0), 0.5 * a, blur=30))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint((232, 220, 192), a))
        c.drawRect(skia.Rect.MakeXYWH(-W / 2 + W * 0.04, -H / 2 + W * 0.04, W * 0.92, H - W * 0.08), paint((120, 90, 50), 0.6 * a, stroke=W * 0.006))
        draw_text(c, res, "RECEIPT", 0, -H * 0.2, W * 0.1, "serif", (60, 40, 22), a, 0.2, "center")
        draw_text(c, res, "£100 in gold", 0, H * 0.1, W * 0.12, "serif", (40, 30, 22), a, 0.0, "center")
        c.drawLine(-W * 0.3, H * 0.26, W * 0.3, H * 0.26, paint((120, 90, 50), 0.6 * a, stroke=4))
        c.restore()


class Vault(Box):
    """A vault with a fixed pile of gold; receipts multiply around it between t0 and t1."""
    z = 22

    def __init__(self, x, y, t_in, t0, t1, n=14, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.t0, self.t1, self.n = x, y, t0, t1, n
        self.R = 6000
        self.spots = [(-3000, -1300), (3000, -1200), (-3200, 400), (3100, 600), (-2800, 2000), (2900, 2100), (-1300, -2300),
                      (1500, -2300), (-4300, -500), (4300, -300), (-1000, 2700), (1200, 2700), (-4200, 1500), (4200, 1500)]

    def cues(self):
        return [("pop", self.t_in, 0.7, {})] + [("slide", self.t0 + (self.t1 - self.t0) * i / self.n, 0.25, {}) for i in range(self.n)]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.4) * self.fade(t)
        if a <= 0:
            return
        x, y = self.x, self.y
        panel(c, x - 1700, y - 1500, 3400, 3000, a, (36, 40, 52), 30)
        c.drawCircle(x, y - 900, 160, paint(MUTE, 0.5 * a, stroke=14))
        draw_text(c, res, "VAULT", x, y + 1320, 160, "cond", MUTE, a, 0.2, "center")
        for r in range(3):  # a fixed pile of bars
            for k in range(3 - r):
                bx = x + (k - (2 - r) / 2) * 620
                by = y + 700 - r * 290
                c.drawRRect(rrect(bx - 280, by - 130, 560, 260, 20), paint(GOLD, a))
                c.drawRRect(rrect(bx - 220, by - 100, 440, 140, 14), paint((255, 230, 150), 0.35 * a))
        k = 0 if t < self.t0 else min(self.n, int((t - self.t0) / max(0.01, self.t1 - self.t0) * self.n) + 1)
        for i in range(k):
            sx, sy = self.spots[i % len(self.spots)]
            ti = self.t0 + (self.t1 - self.t0) * i / self.n
            u = ease_out_back(ramp(t, ti, 0.4), 1.3)
            W, H = 1100 * u, 680 * u
            if W < 2:
                continue
            c.save(); c.translate(x + sx, y + sy); c.rotate((i * 53) % 17 - 8)
            c.drawRect(skia.Rect.MakeXYWH(-W / 2 + 10, -H / 2 + 20, W, H), paint((0, 0, 0), 0.45 * a, blur=20))
            c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint((232, 220, 192), a))
            draw_text(c, res, "RECEIPT £100", 0, H * 0.1, H * 0.2, "serif", (40, 30, 22), a, 0.0, "center")
            c.restore()


class TAccount(Box):
    """The bank's books: ASSETS | LIABILITIES, one entry each, typed on at their words."""
    z = 30

    def __init__(self, x, y, w, h, t_in, left, right, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.w, self.h, self.left, self.right = x, y, w, h, left, right
        self.R = w

    def cues(self):
        return [("pop", self.t_in, 0.7, {}), ("pencil", self.left[2], 0.6, {"dur": 0.8}), ("pencil", self.right[2], 0.6, {"dur": 0.8})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.4) * self.fade(t)
        if a <= 0:
            return
        x, y, W, H = self.x, self.y, self.w, self.h
        panel(c, x - W / 2, y - H / 2, W, H, a, (232, 226, 212), 24)
        ink = (34, 32, 30)
        draw_text(c, res, "THE BANK'S BOOKS", x, y - H / 2 + H * 0.15, H * 0.075, "label", ink, a, 0.16, "center")
        c.drawLine(x - W * 0.44, y - H * 0.2, x + W * 0.44, y - H * 0.2, paint(ink, a, stroke=10))
        c.drawLine(x, y - H * 0.2, x, y + H * 0.4, paint(ink, a, stroke=10))
        draw_text(c, res, "ASSETS", x - W * 0.22, y - H * 0.25, H * 0.065, "label", (90, 86, 80), a, 0.14, "center")
        draw_text(c, res, "LIABILITIES", x + W * 0.22, y - H * 0.25, H * 0.065, "label", (90, 86, 80), a, 0.14, "center")
        for (l1, l2, tt, rgb), sx in ((self.left, -1), (self.right, 1)):
            u = ramp(t, tt, 0.9)
            if u <= 0:
                continue
            cx = x + sx * W * 0.22
            draw_text(c, res, l1, cx, y + H * 0.04, H * 0.075, "labelm", ink, a, 0.0, "center", reveal=len(l1) * u + 0.99)
            col = tuple(int(v * 0.8) for v in rgb)
            draw_text(c, res, l2, cx, y + H * 0.27, H * 0.16, "cond", col, a * ramp(t, tt + 0.5, 0.3), 0.02, "center")


class Mirror(Box):
    """A glowing vertical line between twins."""
    z = 18

    def __init__(self, x, y, h, t_in, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.h = x, y, h
        self.R = h

    def draw(self, c, res, t):
        u = ease_in_out(ramp(t, self.t_in, 0.8)) * self.fade(t)
        if u <= 0:
            return
        h = self.h / 2 * u
        c.drawLine(self.x, self.y - h, self.x, self.y + h, paint((200, 220, 255), 0.35 * u, stroke=60, blur=40))
        c.drawLine(self.x, self.y - h, self.x, self.y + h, paint((235, 242, 255), 0.95 * u, stroke=12))


class GoldLink(Box):
    """GOLD -- chain -- $ ; the chain snaps at t_break."""
    z = 30

    def __init__(self, x, y, t_in, t_break, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.tb = x, y, t_break
        self.R = 5000

    def cues(self):
        return [("pop", self.t_in, 0.6, {}), ("impact", self.tb, 1.0, {})]

    def shakes(self):
        return [(self.tb + 0.05, 16, 0.35)]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.4) * self.fade(t)
        if a <= 0:
            return
        x, y = self.x, self.y
        c.drawRRect(rrect(x - 3200, y - 520, 1700, 1040, 60), paint(GOLD, a))
        c.drawRRect(rrect(x - 3050, y - 400, 1400, 600, 40), paint((255, 232, 160), 0.35 * a))
        draw_text(c, res, "GOLD", x - 2350, y + 150, 380, "cond", (70, 46, 8), a, 0.06, "center")
        c.drawCircle(x + 2350, y, 640, paint(GREEN, a))
        c.drawCircle(x + 2350, y, 560, paint((255, 255, 255), 0.25 * a, stroke=14))
        draw_text(c, res, "$", x + 2350, y + 230, 680, "cond", (14, 44, 26), a, 0.0, "center")
        b = ease_out_cubic(ramp(t, self.tb, 0.6))
        n = 9
        for i in range(n):
            lx = x - 1400 + i * 2800 / (n - 1)
            side = -1 if lx < x else 1
            off = side * b * 500
            drop = b * 380 * max(0.0, 1 - abs(lx - x) / 1600)
            c.save(); c.translate(lx + off, y + drop); c.rotate(side * b * 18)
            if i % 2:
                c.drawRRect(rrect(-200, -60, 400, 120, 60), paint((200, 204, 214), a, stroke=40))
            else:
                c.drawRRect(rrect(-200, -110, 400, 220, 110), paint((200, 204, 214), a, stroke=40))
            c.restore()
        if 0 < b < 1:
            c.drawCircle(x, y, 300 + 900 * b, paint((255, 240, 200), 0.6 * (1 - b), blur=80))


class Coin(Box):
    """A spinning gold coin drawn in code."""
    z = 30

    def __init__(self, x, y, r, t_in, t_out=None):
        super().__init__(t_in, t_out)
        self.x, self.y, self.r = x, y, r
        self.R = r * 2

    def cues(self):
        return [("shimmer", self.t_in, 0.6, {})]

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.4) * self.fade(t)
        if a <= 0:
            return
        sx = math.cos((t - self.t_in) * 2.4)
        c.drawOval(skia.Rect.MakeXYWH(self.x - self.r * 0.9, self.y + self.r * 1.15, self.r * 1.8, self.r * 0.3), paint((0, 0, 0), 0.5 * a, blur=40))
        c.save(); c.translate(self.x, self.y); c.scale(max(0.04, abs(sx)), 1)
        c.drawCircle(0, 0, self.r, paint((176, 128, 36), a))
        c.drawCircle(0, 0, self.r * 0.93, paint(GOLD if sx > 0 else (226, 172, 60), a))
        c.drawCircle(0, 0, self.r * 0.78, paint((255, 236, 170), 0.35 * a, stroke=self.r * 0.04))
        draw_text(c, res, "$", 0, self.r * 0.36, self.r * 1.05, "cond", (120, 80, 16), a, 0.0, "center")
        c.restore()


class Pill(Box):
    z = 80

    def __init__(self, text, x, y, size, t_in, rgb=(212, 30, 30), t_out=None):
        super().__init__(t_in, t_out)
        self.text, self.x, self.y, self.size, self.rgb = text, x, y, size, rgb
        self.R = size * 8

    def cues(self):
        return [("pop", self.t_in, 0.8, {})]

    def draw(self, c, res, t):
        u = ease_out_back(ramp(t, self.t_in, 0.45), 1.6)
        a = ramp(t, self.t_in, 0.15) * self.fade(t)
        if a <= 0:
            return
        tw = text_width(res, self.text, self.size, "label", 0.06)
        W, H = tw + self.size * 1.6, self.size * 1.8
        c.save(); c.translate(self.x, self.y); c.scale(0.7 + 0.3 * u, 0.7 + 0.3 * u)
        c.drawRRect(rrect(-W / 2, -H / 2, W, H, H / 2), paint(self.rgb, a))
        draw_text(c, res, self.text, 0, self.size * 0.36, self.size, "label", WHITE, a, 0.06, "center")
        c.restore()



# ---------------------------------------------------------------- moving footage
import functools, os, pathlib
CLIPS = pathlib.Path(__file__).resolve().parent / "assets" / "prep" / "clips"


@functools.lru_cache(maxsize=48)
def _frame(path):
    return skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(str(path)))


class Clip(Box):
    """Archive film playing in a frame: frames pre-extracted to assets/prep/clips/<key>/f_00001.jpg at 24 fps.
    Plays from t_in for its length (holds the last frame after). Light Ken Burns push while it plays."""
    z = 15

    def __init__(self, key, x, y, w, t_in, t_out=None, rot=0.0, label=None, speed=1.0, push=0.06, border=True, dim=0.0, z=None, dim_from=None):
        super().__init__(t_in, t_out, z)
        self.dim = dim
        self.dim_from = dim_from
        self.key, self.x, self.y, self.w, self.rot, self.label, self.speed, self.push = key, x, y, w, rot, label, speed, push
        d = CLIPS / key
        self.files = sorted(d.glob("f_*.jpg"))
        if not self.files:
            raise SystemExit(f"clip {key} has no frames in {d}")
        im = _frame(self.files[0])
        self.aspect = im.width() / im.height()
        self.h = w / self.aspect
        self.border = border
        self.R = w * 0.9

    def cues(self):
        return [("click", self.t_in, 0.5, {})]

    def draw(self, c, res, t):
        u = ease_out_cubic(ramp(t, self.t_in, 0.5))
        a = ramp(t, self.t_in, 0.25) * self.fade(t)
        if a <= 0:
            return
        i = int(max(0.0, t - self.t_in) * 24 * self.speed)
        img = _frame(self.files[min(i, len(self.files) - 1)])
        W, H = self.w, self.h
        s = 0.94 + 0.06 * u
        c.save(); c.translate(self.x, self.y); c.rotate(self.rot); c.scale(s, s)
        if self.border:
            b = W * 0.018
            c.drawRect(skia.Rect.MakeXYWH(-W / 2 - b + 20, -H / 2 - b + 40, W + 2 * b, H + 2 * b), paint((0, 0, 0), 0.6 * a, blur=60))
            c.drawRect(skia.Rect.MakeXYWH(-W / 2 - b, -H / 2 - b, W + 2 * b, H + 2 * b), paint((12, 12, 14), a))
        # slow push inside the frame so even a still shot keeps moving
        z = 1 + self.push * min(1.0, max(0.0, t - self.t_in) / 8.0)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H))
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        c.drawImageRect(img, skia.Rect.MakeXYWH(-W * z / 2, -H * z / 2, W * z, H * z), skia.SamplingOptions(skia.FilterMode.kLinear), p)
        if self.dim:
            dk = self.dim * (ramp(t, self.dim_from, 0.6) if self.dim_from is not None else 1.0)
            if dk > 0:
                c.drawRect(skia.Rect.MakeXYWH(-W / 2, -H / 2, W, H), paint((6, 8, 14), dk * a))
        c.restore()
        if self.label:
            la = ramp(t, self.t_in + 0.4, 0.4) * a
            draw_text(c, res, self.label, -W / 2, H / 2 + W * 0.045, W * 0.026, "label", MUTE, la, 0.12)
        c.restore()


class Dust(Item):
    """Slow drifting gold specks around a cluster, so the board never sits still."""
    z = 5

    def __init__(self, x, y, w, h, n=70, seed=3, rgb=GOLD, t_in=0.0, t_out=None):
        super().__init__(t_in, t_out)
        import random
        r = random.Random(seed)
        self.x, self.y, self.w, self.h, self.rgb = x, y, w, h, rgb
        self.p = [(r.uniform(-w / 2, w / 2), r.uniform(-h / 2, h / 2), r.uniform(8, 26), r.uniform(40, 140), r.uniform(0, 6.28)) for _ in range(n)]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 400, self.y - self.h / 2 - 400, self.w + 800, self.h + 800)

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 1.0) * self.fade(t)
        if a <= 0:
            return
        for (px, py, r, sp, ph) in self.p:
            yy = (py - t * sp + self.h / 2) % self.h - self.h / 2
            xx = px + 120 * math.sin(t * 0.3 + ph)
            tw = 0.35 + 0.35 * math.sin(t * 1.3 + ph * 3)
            c.drawCircle(self.x + xx, self.y + yy, r, paint(self.rgb, a * tw * 0.5, blur=r * 0.8))


class NoteRain(Item):
    """Banknote-shaped cards tumbling down through a region between t0 and t1 (generic, no real design)."""
    z = 40

    def __init__(self, x, y, w, h, t0, t1, n=40, seed=5, rgb=(70, 132, 96)):
        super().__init__(t0, None)
        import random
        r = random.Random(seed)
        self.x, self.y, self.w, self.h, self.t0, self.t1, self.rgb = x, y, w, h, t0, t1, rgb
        self.p = [(r.uniform(-w / 2, w / 2), r.uniform(0, t1 - t0 - 1.5), r.uniform(700, 1300), r.uniform(-60, 60), r.uniform(0, 6.28), r.uniform(0.6, 1.1)) for _ in range(n)]

    def bounds(self, res):
        return skia.Rect.MakeXYWH(self.x - self.w / 2 - 800, self.y - self.h / 2 - 1500, self.w + 1600, self.h + 3000)

    def draw(self, c, res, t):
        if t < self.t0 or t > self.t1 + 0.5:
            return
        a = min(1.0, (self.t1 + 0.5 - t) / 0.6)
        for (px, delay, vy, spin, ph, sc) in self.p:
            tt = t - self.t0 - delay
            if tt < 0:
                continue
            yy = self.y - self.h / 2 - 800 + tt * vy
            if yy > self.y + self.h / 2 + 800:
                continue
            xx = self.x + px + 260 * math.sin(tt * 2 + ph)
            c.save(); c.translate(xx, yy); c.rotate(tt * spin + ph * 30); c.scale(sc * max(0.15, abs(math.cos(tt * 2.5 + ph))), sc)
            c.drawRRect(rrect(-300, -140, 600, 280, 12), paint(self.rgb, 0.9 * a))
            c.drawRRect(rrect(-270, -112, 540, 224, 10), paint((210, 232, 214), 0.5 * a, stroke=6))
            c.drawCircle(0, 0, 70, paint((210, 232, 214), 0.45 * a, stroke=6))
            c.restore()

# ---------------------------------------------------------------- the film
def T(v):
    return f"${v:,.1f}T"


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night")
    add = film.add
    keys = []

    def shot(t, x, y, z, radius=None, strength=0.55):
        keys.append((t, x, y, z, radius, strength))

    res = doc.res()

    def dark_card(x, y, w, h, t, title, lines=(), accent=GOLD, ts=None, bs=None, t_out=None):
        ts = ts or h * 0.28
        bs = (bs or h * 0.14) * 1.35
        need = max([text_width(res, title, ts, "label")] + [text_width(res, ln, bs, "labelm") for ln in lines])
        w = max(w, need / 0.8)
        h = h + (bs * 0.5 * len(lines))
        return add(Card(x, y, w, h, t, title=title, lines=lines, rgb=CARD, text_rgb=WHITE, accent=accent,
                        title_size=ts, body_size=bs, t_out=t_out))

    # ============ 0  COLD OPEN (x = 0) ============
    X = 0
    add(RollCounter(X, -3500, 640, 0, 365.5e12, L(1) - 0.2, L(1) - 0.1, dur=2.6,
                    caption="WHAT THE WORLD OWES · IIF, 2026", rgb=WHITE))
    for word, dx in (("governments", -3500), ("companies", 0), ("families", 3500)):
        dark_card(X + dx, -1950, 3100, 760, W(2, word) - 0.1, word.upper(), accent=RED, ts=260)
    add(Clip("dollars", X, -3000, 9400, 0.0, t_out=L(3) - 0.3, dim=0.55, z=4, border=False, push=0.12, speed=0.5))
    add(NoteRain(X, -3000, 9000, 5000, L(2) - 0.5, L(3) + 0.2, n=26))
    world = doc.map("world")
    import math as _m
    for name, rings in world["regions"].items():   # rings crossing the 180th meridian: unwrap so no stripe spans the map
        fixed = []
        for r in rings:
            xs = [q[0] for q in r]
            if max(xs) - min(xs) > _m.pi:
                r = [[q[0] + 2 * _m.pi if q[0] < 0 else q[0], q[1]] for q in r]
            fixed.append(r)
        world["regions"][name] = fixed
    K = 2600
    gm = add(GeoMap(world, K, origin=(X, 0.227 * K + 2700), look=MAP_NIGHT))
    names = sorted(world["regions"], key=lambda n: gm.region_paths[n].getBounds().centerX())
    bands = 8
    for b in range(bands):
        grp = names[b * len(names) // bands:(b + 1) * len(names) // bands]
        add(RegionFill(gm, grp, RED, L(3) + 0.15 + b * 0.22, alpha=0.82, sfx=(b % 3 == 0)))
    film.cue("riser", L(3) - 0.6, 0.5, dur=1.0)

    shot(0.0, X, -3550, 0.46)
    shot(L(1) + 1.6, X, -3450, 0.40)
    shot(L(2), X, -2800, 0.42)
    shot(E(2), X, -2500, 0.40)
    shot(L(3) + 0.4, X, 2600, 0.225, radius=12000, strength=0.2)
    shot(E(3) + 0.2, X, 2650, 0.235, radius=12000, strength=0.2)

    # ============ Q  THE QUESTION (x = 20000) ============
    X = 20000
    add(BigText("THE QUESTION NOBODY ASKS", X, -1500, 340, L(4), rgb=MUTE, grunge=False, type_on=0.6))
    add(BigText("IF EVERYONE OWES MONEY…", X, -350, 440, L(5), rgb=WHITE, grunge=False))
    add(BigText("WHO HAS IT?", X, 1050, 1000, W(5, "who"), rgb=GOLD, hit=0.9))
    add(Coin(X, 3000, 700, L(6)))
    add(BigText("WHERE DID IT COME FROM?", X, 4500, 420, W(6, "where"), rgb=WHITE, grunge=False))
    add(BigText("“THE GOVERNMENT PRINTS IT”", X, 6000, 400, W(7, "government"), rgb=MUTE, grunge=False))
    add(Stamp("NOT QUITE", X + 2300, 6150, 260, rot=-7, t_in=W(8, "not")))

    shot(L(4) - 0.2, X, -900, 0.46)
    shot(W(5, "who") - 0.1, X, 0, 0.42)
    shot(L(6) - 0.1, X, 3400, 0.46)
    shot(L(7), X, 5600, 0.46)
    shot(W(8, "stranger"), X + 500, 5800, 0.52)
    shot(E(8), X + 300, 5700, 0.5)

    # ============ 1  PRINTING PRESS MYTH (x = 36000) ============
    X = 36000
    add(Clip("treasury", X - 1500, -300, 5200, L(9) - 0.2, t_out=W(11, "salary") + 0.5, label="U.S. TREASURY, 1933 · UNIVERSAL NEWSREEL"))
    add(PenMark("strike", X - 1500, -300, 6000, 0, t_in=W(10, "actually"), dur=0.35, width=40, rgb=RED, t_out=W(11, "salary") + 0.5))
    add(Phone(X, 3300, 3000, L(11) - 0.2, [(("SALARY", "+$3,200"), GREEN, W(11, "salary")),
                                            (("RENT", "–$1,450"), RED, W(11, "rent")),
                                            (("BALANCE", "$1,750"), WHITE, E(11) - 0.2)]))
    pie_x = X + 7000
    add(Pie(pie_x, 1200, 1500, W(12, "ninety"), [(97, GOLD, ("97%", "BANK DEPOSITS"), W(12, "deposits")),
                                                 (3, GREEN, ("3%", "NOTES & COINS"), L(13))],
            title="UK MONEY · BANK OF ENGLAND, 2014", highlight=(1, L(13) + 0.1)))
    add(BigText("WHO TYPES THE NUMBERS IN?", pie_x, -2500, 520, W(14, "who"), rgb=GOLD, hit=0.6))

    shot(L(9) - 0.3, X - 1200, -300, 0.5)
    shot(E(9), X - 600, -200, 0.46)
    shot(L(10), X - 500, 0, 0.42)
    shot(L(11) + 0.2, X, 3300, 0.58)
    shot(E(11), X, 3200, 0.55)
    shot(L(12) + 0.4, pie_x, 1300, 0.36)
    shot(L(13), pie_x, 700, 0.40)
    shot(L(14), pie_x, -300, 0.36)
    shot(E(15), pie_x, -300, 0.35)

    # ============ 1b  GOLDSMITH'S TRICK (x = 54000) ============
    X = 56000
    LX = 47800
    add(Clip("sat_london", LX, -800, 4800, L(16) - 0.3, t_out=L(17) + 0.6, border=False, push=0.0))
    add(BigText("LONDON · 1600s", LX, 120, 380, W(16, "london"), rgb=GOLD, rules=True, hit=0.6, grunge=False, t_out=L(17) + 0.4))
    add(Print("GOLDSMITH", X - 1800, 400, 2300, rot=-2, t_in=L(17) + 0.2, pin=False, label="REMBRANDT · THE GOLDSMITH · 1655"))
    add(Clip("goldpour", X + 1500, -300, 2900, W(17, "gold") - 0.3, t_out=W(18, "vaults") - 0.3, speed=0.4, rot=2))
    add(Clip("vaultdoor", X + 1500, -300, 2900, W(18, "vaults") - 0.4, rot=-1, label="BANK VAULT · 1947 FILM"))
    add(Clip("papernote", X + 2000, 3900, 3600, W(20, "ancestors") - 0.4, rot=1, label="PAPER MONEY, 1700s"))
    add(Receipt(X + 1500, 1700, W(18, "receipt") - 0.2, w=1700, rot=-3))
    add(Receipt(X + 5000, -900, W(19, "receipts") - 0.4, w=1200, rot=6, move=(3500, -2600)))
    add(Receipt(X + 5200, 1200, W(19, "receipts"), w=1200, rot=-5, move=(3700, -500)))
    add(Route((X + 2500, 1500), (X + 4300, -800), W(19, "paying") - 0.3, dur=0.6, rgb=GOLD, width=16))
    add(Route((X + 2500, 1900), (X + 4500, 1300), W(19, "paying"), dur=0.6, rgb=GOLD, width=16))
    add(BigText("THE PAPER BECAME MONEY", X + 2000, -2700, 560, L(20), rgb=WHITE, hit=0.5))

    shot(L(16) - 0.3, LX, -800, 0.80, radius=9000, strength=0.1)
    shot(E(16), LX, -800, 0.80, radius=9000, strength=0.1)
    shot(L(17) + 0.3, X - 400, 300, 0.42)
    shot(L(18) + 0.5, X + 400, 800, 0.44)
    shot(L(19) + 0.6, X + 2800, 400, 0.40)
    shot(L(20), X + 2200, -900, 0.38)
    shot(W(20, "ancestors") - 0.2, X + 2000, 3300, 0.46)

    VX = X + 15000
    add(Clip("gold3d", VX - 6500, 5200, 4800, L(21) - 0.3, t_out=L(22) + 0.6, border=False, push=0.03))
    add(Vault(VX, 400, L(22) - 0.3, W(22, "receipts"), E(22) - 0.4))
    add(BigText("THE GOLD NEVER MOVED", VX, -3000, 460, W(22, "never"), rgb=GOLD, grunge=False, t_out=L(23)))
    add(BigText("LENDING MORE THAN YOU HOLD", VX, -3000, 540, L(23) + 0.2, rgb=GOLD, hit=0.7))
    shot(L(21) - 0.3, VX - 6500, 5200, 0.80, radius=9000, strength=0.1)
    shot(E(21) - 0.2, VX - 6500, 5200, 0.80, radius=9000, strength=0.1)
    shot(L(22) + 0.4, VX, 200, 0.36)
    shot(E(22), VX, -300, 0.33)
    shot(E(23), VX, -500, 0.33)

    BX = VX + 15000
    add(BigText("1694", BX, -1900, 1200, W(24, "sixteen"), rgb=GOLD, hit=1.0))
    dark_card(BX, 0, 5000, 1000, W(24, "william") - 0.1, "WILLIAM III", ["Needs money for a war with France"], ts=280, bs=150)
    add(Counter(BX, 2100, 640, 1_200_000, W(25, "one"), dur=1.2, prefix="£", caption="LENT TO THE KING'S GOVERNMENT", rgb=WHITE))
    add(Print("BOE", BX + 6000, 0, 3200, rot=2, t_in=W(26, "bank") - 0.3, pin=False, label="BANK OF ENGLAND, 1891"))
    add(Stamp("DEBT, FROM DAY ONE", BX + 6000, 2700, 220, rot=-6, t_in=L(28) + 0.1))
    shot(L(24) - 0.3, BX, -700, 0.42)
    shot(L(25) + 0.2, BX, 800, 0.40)
    shot(L(26) - 0.2, BX + 6000, 300, 0.46)
    shot(L(27) + 0.4, BX + 3200, 400, 0.33)
    shot(L(28), BX + 6000, 1300, 0.42)
    shot(E(28), BX + 6000, 1200, 0.40)

    # ============ 2  THE LOAN THAT CREATES MONEY (x = 112000) ============
    X = 116000
    add(Clip("loan", X - 9000, -800, 4600, L(29) - 0.3, label="ASKING FOR A LOAN · 'USING THE BANK', 1947"))
    add(Clip("teller", X + 7600, -300, 3600, W(30, "customers") - 0.3, t_out=L(32), label="SAVINGS WINDOW · 1947 FILM"))
    add(Clip("ledger", X - 6000, 4300, 4000, L(32) - 0.2, label="POSTING AN ACCOUNT · 1947 FILM"))
    dark_card(X - 3000, -1700, 3000, 1000, W(29, "anna") - 0.2, "ANNA", ["Wants to buy a house"], ts=320, bs=150)
    add(Counter(X - 3000, 400, 620, 300_000, W(29, "three"), dur=1.1, prefix="$", caption="LOAN REQUEST", rgb=GOLD))
    dark_card(X + 3200, -1700, 2800, 900, W(30, "customers") - 0.2, "SAVERS", accent=MUTE, ts=300, t_out=L(32))
    dark_card(X + 3200, 1000, 2800, 900, W(30, "bank") - 0.2, "BANK", accent=MUTE, ts=300, t_out=L(32))
    add(Route((X + 3200, -1200), (X + 3200, 500), W(30, "saved"), dur=0.6, rgb=WHITE, width=20, t_out=L(32)))
    add(Route((X + 1700, 1000), (X - 1300, 900), W(30, "lends"), dur=0.6, rgb=WHITE, width=20, t_out=L(32)))
    add(Stamp("BACKWARDS", X + 600, -300, 300, rot=-9, t_in=W(31, "backwards"), t_out=L(32)))
    add(TAccount(X, 4300, 7400, 3000, L(32) + 0.3,
                 ("Loan to Anna", "$300,000", W(33, "owes"), RED),
                 ("Anna's deposit", "$300,000", W(34, "account"), GOLD)))
    add(Stamp("NEW MONEY", X + 2300, 5600, 230, rot=-8, t_in=W(36, "created")))
    shot(L(29) - 0.3, X - 9000, -700, 0.5)
    shot(W(29, "loan") - 0.6, X - 3000, -500, 0.5)
    shot(W(30, "customers") + 0.2, X + 6400, -400, 0.42)
    shot(L(31) + 0.5, X + 300, -300, 0.40)
    shot(L(32) + 0.2, X - 6000, 4300, 0.5)
    shot(L(33), X - 700, 4400, 0.48)
    shot(L(34), X + 700, 4400, 0.48)
    shot(L(35) + 0.3, X + 900, 4500, 0.48)
    shot(E(36), X + 1300, 4700, 0.5)

    QX = X + 9000
    dark_card(QX, -900, 6400, 1500, L(37) + 0.2, "“…the act of lending creates deposits.”",
              ["Bank of England, Quarterly Bulletin, 2014 Q1"], ts=230, bs=140)
    dark_card(QX, 1100, 6400, 1500, W(38, "bundesbank"), "Deutsche Bundesbank, 2017",
              ["Banks create money through bookkeeping"], ts=230, bs=170, accent=MUTE)
    add(BigText("MONEY AND DEBT", QX, 3300, 560, L(40), rgb=WHITE, grunge=False))
    add(BigText("BORN TOGETHER", QX, 4100, 640, W(40, "born"), rgb=GOLD, hit=0.8))
    shot(L(37) - 0.2, QX, -700, 0.5)
    shot(L(38), QX, 400, 0.44)
    shot(L(39), QX, 1500, 0.38)
    shot(L(40) + 0.2, QX, 3300, 0.46)
    shot(E(40), QX, 3300, 0.44)

    # ============ 3  THE MIRROR (x = 136000) ============
    X = 142000
    add(Mirror(X, 0, 4200, L(41) - 0.2))
    dark_card(X - 2300, -600, 3400, 900, W(41, "dollar") - 0.2, "DEPOSIT", accent=GOLD, ts=300)
    dark_card(X + 2300, -600, 3400, 900, W(41, "twin"), "DEBT", accent=RED, ts=300)
    tc = W(42, "cancel")
    add(RollCounter(X - 2300, 900, 560, 300_000, 0, W(41, "dollar"), tc, dur=1.5, rgb=GOLD))
    add(RollCounter(X + 2300, 900, 560, 300_000, 0, W(41, "twin") + 0.2, tc, dur=1.5, rgb=RED,
                    fmt=lambda v: f"–${v:,.0f}"))
    add(BigText("REPAYING A LOAN DESTROYS MONEY", X, -2700, 500, L(43) + 0.1, rgb=RED, hit=0.8))
    add(Clip("shred", X + 8200, -300, 4200, L(43) + 0.6, speed=0.8, label="WORN NOTES SHREDDED · FED ST. LOUIS FILM"))
    add(BigText("IF EVERY DEBT WAS PAID TOMORROW…", X, 3000, 420, W(44, "everybody"), rgb=WHITE, grunge=False))
    for word, dx, title, line in (("borrowers", -4200, "BORROWERS", "who can pay back"),
                                  ("rules", 0, "RULES", "on how much banks lend"),
                                  ("interest", 4200, "INTEREST RATES", "steered by central banks")):
        dark_card(X + dx, 5200, 3800, 1100, W(45, word) - 0.1, title, [line], accent=MUTE, ts=260, bs=150)
    add(BigText("THE ENGINE: LENDING", X, 7100, 520, W(46, "engine"), rgb=WHITE))
    add(BigText("THE FUEL: DEBT", X, 7900, 620, W(46, "fuel"), rgb=RED, hit=0.8))
    shot(L(41) - 0.4, X, 0, 0.44)
    shot(L(42) + 0.3, X, 300, 0.46)
    shot(L(43), X, -1000, 0.40)
    shot(L(43) + 1.0, X + 7200, -500, 0.44)
    shot(L(44) + 0.3, X, 1800, 0.40)
    shot(L(45) + 0.3, X, 5300, 0.25)
    shot(L(46), X, 7000, 0.42)
    shot(E(46), X, 7100, 0.40)

    # ============ 4  WHO DOES THE WORLD OWE (x = 156000) ============
    X = 164000
    add(Clip("sat_washington", X, -2200, 9800, L(47) - 0.5, t_out=L(48) + 0.4, border=False, push=0.0, dim=0.6, z=4, dim_from=W(47, "forty") - 0.5))
    add(Counter(X, -3700, 760, 40_000_000_000_000, W(47, "forty"), dur=1.6, prefix="$",
                caption="US NATIONAL DEBT · PASSED IN AUGUST 2026", rgb=WHITE))
    add(BigText("WHO IS IT OWED TO?", X, -1150, 520, L(48), rgb=GOLD, hit=0.5))
    add(Bars(X - 1800, 1500, 6600, 620, [("CHINA", 0.62, RED, W(49, "china")),
                                         ("JAPAN", 1.10, WHITE, W(49, "japan")),
                                         ("UK", 1.00, WHITE, W(49, "united"))], 1.2, W(49, "china") - 0.3,
             fmt=T, title="US TREASURIES HELD · 2026"))
    add(Pie(X + 4200, 1500, 1200, L(50) + 0.2, [(24, RED, ("~¼", "FOREIGN"), L(50) + 1.0),
                                                (76, GOLD, ("~¾", "AMERICANS"), W(51, "americans"))],
            highlight=(1, W(51, "americans"))))
    hold = [("pension", "PENSION FUNDS"), ("mutual", "MUTUAL FUNDS"), ("banks", "BANKS"),
            ("insurance", "INSURERS"), ("social", "SOCIAL SECURITY"), ("federal", "THE FEDERAL RESERVE")]
    for i, (word, title) in enumerate(hold):
        cx = X - 3800 + (i % 3) * 3800
        cy = 4400 + (i // 3) * 1100
        dark_card(cx, cy, 3500, 900, W(52, word) - 0.1, title, accent=GOLD if word == "federal" else MUTE, ts=230)
    add(BigText("EVERY DEBT IS SOMEONE ELSE'S SAVINGS", X, 6800, 440, L(54), rgb=GOLD, hit=0.6))
    add(Clip("sat_globe", X, 7300, 10600, L(56) - 0.5, t_out=L(57) + 0.3, border=False, push=0.0, dim=0.3, z=4, dim_from=W(56, "itself") - 0.4))
    add(BigText("IN DEBT TO ITSELF", X, 7900, 680, W(56, "itself"), rgb=WHITE, hit=0.9))
    shot(L(47) - 0.3, X, -2200, 0.44)
    shot(L(48), X, -1600, 0.42)
    shot(L(49), X + 600, 1400, 0.32)
    shot(L(50), X + 1400, 1400, 0.33)
    shot(L(52) - 0.2, X, 4900, 0.30)
    shot(L(53), X, 5500, 0.30)
    shot(L(54), X, 6300, 0.32)
    shot(L(56), X, 7200, 0.38)
    shot(E(56), X, 7300, 0.37)

    # ============ 5  THE CENTRAL BANK MACHINE (x = 176000) ============
    X = 186000
    add(BigText("AUGUST 15, 1971", X, -2600, 680, W(57, "august"), rgb=GOLD, hit=0.7))
    add(GoldLink(X, -800, L(57) + 0.2, W(57, "cut")))
    add(BigText("BACKED BY TRUST", X, 1000, 520, W(58, "trust") - 0.2, rgb=WHITE))
    add(Clip("cashmachines", X - 6800, 800, 4000, W(58, "institutions") - 0.4, label="FEDERAL RESERVE BANK OF ST. LOUIS · FILM"))
    dark_card(X, 2600, 4800, 1100, W(59, "reserves") - 0.1, "RESERVES", ["Central bank money, held by banks"], ts=300, bs=150)
    CX = X + 8000
    add(LineChart(CX, 300, 6200, 3600, [("EARLY 2020", 4.2), ("2022", 8.9), ("2025", 6.5)], 10.0,
                  W(60, "bought"), E(60) - W(60, "bought"), fmt=T, title="FEDERAL RESERVE BALANCE SHEET"))
    add(Clip("computers", CX, 5300, 3800, L(61) - 0.3))
    add(Stamp("TYPED, NOT PRINTED", CX, 2700, 220, rot=-6, t_in=W(61, "typed")))
    dark_card(CX + 8000, -700, 5600, 1300, W(62, "rest") - 0.1, "MOST OF THE REST", ["Commercial banks, every time someone borrows"], accent=GOLD, ts=280, bs=140)
    dark_card(CX + 8000, 1000, 5600, 1300, W(62, "base") - 0.1, "THE BASE", ["Central banks: reserves and cash"], accent=MUTE, ts=280, bs=140)
    shot(L(57) - 0.3, X, -1500, 0.40)
    shot(W(57, "cut") + 0.4, X, -1000, 0.42)
    shot(L(58), X, 0, 0.40)
    shot(W(58, "institutions") - 0.2, X - 6800, 900, 0.5)
    shot(L(59), X, 1800, 0.42)
    shot(L(60) + 0.4, CX, 300, 0.48)
    shot(L(61), CX, 4300, 0.44)
    shot(L(62) + 0.3, CX + 8000, 150, 0.48)
    shot(E(62), CX + 8000, 150, 0.46)

    # ============ 5b  WHEN THE MACHINE BREAKS (x = 206000) ============
    X = 220000
    add(Clip("bankrun", X - 7000, -1200, 4600, L(63) - 0.4, label="BANK RUN · USA, 1933 · UNIVERSAL NEWSREEL"))
    add(BigText("TRUST", X - 7000, 2100, 700, W(63, "trust"), rgb=GOLD, hit=0.6))
    add(NoteRain(X, 2500, 11000, 7000, L(65), E(68) + 0.5, n=60, seed=9, rgb=(150, 120, 90)))
    add(Clip("nomoney", X + 7200, 7000, 4000, L(70) - 0.3, speed=0.7, label="USA, 1933 · UNIVERSAL NEWSREEL"))
    add(Clip("sat_berlin", X, -1000, 9800, L(64) - 0.4, t_out=L(65) + 0.4, border=False, push=0.0, dim=0.6, z=4, dim_from=W(64, "owed") - 0.6))
    dark_card(X, -900, 6000, 1200, W(64, "owed") - 0.2, "GERMANY, AFTER WORLD WAR I", ["Huge debts · printing marks to pay its bills"], accent=RED, ts=280, bs=150)
    add(Stamp("EXPLODED", X + 2600, 300, 260, rot=-8, t_in=W(65, "exploded")))
    add(Counter(X, 1900, 520, 160_000, W(66, "hundred"), dur=1.0, caption="MARKS FOR $1 · JULY 1923", rgb=WHITE))
    add(Counter(X, 3300, 600, 242_000_000, W(67, "two"), dur=1.1, caption="OCTOBER 1923", rgb=WHITE))
    add(Counter(X, 5000, 760, 4_200_000_000_000, W(68, "four"), dur=1.4, caption="NOVEMBER 1923", rgb=RED))
    add(BigText("WORTH LESS THAN THE PAPER", X, 6500, 440, W(69, "worth"), rgb=WHITE, grunge=False))
    add(BigText("WHAT DISAPPEARED WAS TRUST", X, 7400, 520, W(70, "disappeared", 1) - 0.2, rgb=RED, hit=0.6))
    add(BigText("MONEY IS A PROMISE", X, 8600, 760, W(71, "promise"), rgb=GOLD, hit=0.9))
    shot(L(63) - 0.3, X - 7000, -500, 0.46)
    shot(L(64), X, -1000, 0.44)
    shot(L(65), X, 200, 0.46)
    shot(L(66), X, 1900, 0.50)
    shot(L(67), X, 3100, 0.46)
    shot(L(68), X, 4800, 0.44)
    shot(L(69), X, 6100, 0.42)
    shot(L(70), X + 2600, 7100, 0.27)
    shot(L(71), X, 8300, 0.42)
    shot(E(71), X, 8200, 0.40)

    # ============ 6  CLOSING (x = 222000) ============
    X = 238000
    add(RollCounter(X, -2700, 800, 0, 365.5e12, L(72) - 0.2, L(72), dur=2.2, caption="WHAT THE WORLD OWES", rgb=WHITE))
    add(BigText("IT CAME FROM THE DEBT ITSELF", X, -1200, 600, W(73, "debt"), rgb=GOLD, hit=1.0))
    for word, dx, title in (("mortgage", -4200, "EVERY MORTGAGE"), ("business", 0, "EVERY BUSINESS LOAN"), ("government", 4200, "EVERY GOVERNMENT BOND")):
        dark_card(X + dx, 400, 3900, 900, W(74, word) - 0.1, title, accent=GOLD, ts=230)
    add(Clip("counting", X + 8800, 400, 3800, W(74, "quietly") - 0.4, label="FEDERAL RESERVE FILM"))
    add(BigText("BUILDING SOMETHING…", X, 2300, 520, W(76, "building"), rgb=WHITE, grunge=False))
    add(BigText("…OR JUST BUYING TIME?", X, 3150, 560, W(76, "buying"), rgb=RED, hit=0.6))
    dark_card(X, 4800, 8200, 1300, L(77), "WHICH COUNTRY'S DEBT IS MOST DANGEROUS?", ["Tell us in the comments"], accent=GOLD, ts=320, bs=170)
    add(BigText("NEXT: 1929", X, 6500, 700, W(78, "nineteen"), rgb=GOLD, hit=0.8))
    add(Pill("SUBSCRIBE", X, 7500, 260, W(78, "subscribe")))
    shot(L(72) - 0.3, X, -2400, 0.44)
    shot(L(73), X, -1500, 0.42)
    shot(L(74), X, 0, 0.29)
    shot(W(74, "quietly") - 0.2, X + 7000, 400, 0.42)
    shot(L(76), X, 2700, 0.38)
    shot(L(77), X, 4600, 0.40)
    shot(L(78) + 0.3, X, 6600, 0.42)
    shot(E(78) + 0.5, X, 3000, 0.24, radius=14000, strength=0.15)
    shot(film.duration, X, 3000, 0.23, radius=14000, strength=0.15)

    for cx, cy in ((0, 0), (20000, 2500), (40000, 1000), (60000, 0), (78000, 0), (100000, 0), (116000, 1500), (142000, 2500),
                   (164000, 2500), (186000, 1000), (204000, 1000), (220000, 3000), (238000, 2500)):
        add(Dust(cx, cy, 22000, 14000, n=60, seed=int(cx) % 97))

    # camera: each key is an arrival; hold (slow push) then move in the last ~1 s before the next arrival
    keys.sort(key=lambda k: k[0])
    clean = []
    for k in keys:
        if clean and k[0] - clean[-1][0] < 0.6 and len(clean) > 1:
            # two arrivals too close: keep the one that goes somewhere new (the next hero)
            p = clean[-2]
            dist = lambda q: math.hypot(q[1] - p[1], q[2] - p[2])
            if dist(k) > dist(clean[-1]):
                clean[-1] = k
            continue
        clean.append(k)
    for a, b in zip(clean, clean[1:]):
        film.shot(*a[:4], radius=a[4], strength=a[5])
        gap = b[0] - a[0]
        dep = b[0] - min(1.1, gap * 0.45)
        film.shot(dep, a[1], a[2], a[3] * 1.025, radius=a[4], strength=a[5])
    film.shot(*clean[-1][:4], radius=clean[-1][4], strength=clean[-1][5])
    return film
