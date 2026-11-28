import math
import random
import sys

import pygame

W, H = 800, 600
OUT = (55, 25, 90)

pygame.init()
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Purple Place")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)
fsmall = pygame.font.SysFont(None, 24)
fbig = pygame.font.SysFont(None, 56)
ftitle = pygame.font.SysFont(None, 92)
TICK = 0


# ---------- أدوات الرسم ----------
def make_bg():
    s = pygame.Surface((W, H))
    for y in range(H):
        k = y / H
        s.fill((int(115 + 120 * k), int(65 + 85 * k), int(195 + 25 * k)), (0, y, W, 1))
    ov = pygame.Surface((W, H), pygame.SRCALPHA)
    rnd = random.Random(3)
    for _ in range(26):
        pygame.draw.circle(ov, (255, 255, 255, rnd.randint(14, 32)), (rnd.randint(0, W), rnd.randint(0, H)), rnd.randint(14, 70))
    s.blit(ov, (0, 0))
    return s


BGS = make_bg()


def outlined(text, f, color, center):
    t, o = f.render(text, True, color), f.render(text, True, OUT)
    r = t.get_rect(center=center)
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (2, 2), (-2, -2), (2, -2), (-2, 2)):
        screen.blit(o, r.move(dx, dy))
    screen.blit(t, r)


class Button:
    def __init__(self, rect, text, color=(255, 200, 80), f=None):
        self.rect, self.text, self.color, self.f = pygame.Rect(rect), text, color, f or font

    def draw(self, mouse):
        r = self.rect.inflate(8, 8) if self.rect.collidepoint(mouse) else self.rect
        pygame.draw.rect(screen, tuple(max(0, c - 70) for c in self.color), r.move(0, 5), border_radius=16)
        pygame.draw.rect(screen, self.color, r, border_radius=16)
        pygame.draw.rect(screen, OUT, r, 3, border_radius=16)
        t = self.f.render(self.text, True, (60, 30, 90))
        screen.blit(t, t.get_rect(center=r.center))

    def hit(self, pos):
        return self.rect.collidepoint(pos)


def panel(rect, color=(255, 246, 255)):
    pygame.draw.rect(screen, color, rect, border_radius=18)
    pygame.draw.rect(screen, OUT, rect, 4, border_radius=18)


def star_pts(cx, cy, R, n=5):
    return [(cx + math.cos(-math.pi / 2 + i * math.pi / n) * (R if i % 2 == 0 else R * 0.45),
             cy + math.sin(-math.pi / 2 + i * math.pi / n) * (R if i % 2 == 0 else R * 0.45)) for i in range(n * 2)]


def heart_pts(cx, cy, s):
    sc = s / 17
    return [(cx + 16 * math.sin(a) ** 3 * sc,
             cy + 2 - (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * sc)
            for a in [i * math.pi / 18 for i in range(36)]]


def draw_purble(cx, cy, s, mouse):
    cy += math.sin(TICK / 20) * 4 * s
    I = lambda v: int(v * s)
    for dx in (-24, 24):
        pygame.draw.ellipse(screen, OUT, (cx + I(dx) - I(17), cy + I(52), I(34), I(18)))
        pygame.draw.ellipse(screen, (120, 65, 185), (cx + I(dx) - I(15), cy + I(52), I(30), I(14)))
    for dx in (-26, 26):                                           # القرون
        pts = [(cx + I(dx) - I(9), cy - I(48)), (cx + I(dx * 1.3), cy - I(80)), (cx + I(dx) + I(9), cy - I(48))]
        pygame.draw.polygon(screen, (150, 90, 215), pts)
        pygame.draw.polygon(screen, OUT, pts, 3)
    pygame.draw.ellipse(screen, (150, 90, 215), (cx - I(52), cy - I(58), I(104), I(122)))
    pygame.draw.ellipse(screen, OUT, (cx - I(52), cy - I(58), I(104), I(122)), 4)
    pygame.draw.ellipse(screen, (200, 155, 245), (cx - I(30), cy - I(2), I(60), I(56)))
    for dx in (-20, 20):
        ex, ey = cx + I(dx), cy - I(20)
        pygame.draw.circle(screen, (255, 255, 255), (ex, ey), I(15))
        pygame.draw.circle(screen, OUT, (ex, ey), I(15), 3)
        vx, vy = mouse[0] - ex, mouse[1] - ey
        d = math.hypot(vx, vy) or 1
        pygame.draw.circle(screen, OUT, (ex + int(vx / d * I(5)), ey + int(vy / d * I(5))), I(7))
    pygame.draw.arc(screen, OUT, (cx - I(18), cy - I(2), I(36), I(26)), math.pi * 1.1, math.pi * 1.9, 4)
    for dx in (-36, 36):
        pygame.draw.circle(screen, (255, 150, 190), (cx + I(dx), cy + I(2)), I(7))


def draw_icon(k, cx, cy, s, col):
    s = int(s)
    paper = (255, 250, 235)

    def poly(pts):
        pygame.draw.polygon(screen, col, pts)
        pygame.draw.polygon(screen, OUT, pts, 3)
    if k == 0:
        pygame.draw.circle(screen, col, (cx, cy), s)
        pygame.draw.circle(screen, OUT, (cx, cy), s, 3)
    elif k == 1:
        r = pygame.Rect(cx - int(s * .85), cy - int(s * .85), int(s * 1.7), int(s * 1.7))
        pygame.draw.rect(screen, col, r, border_radius=8)
        pygame.draw.rect(screen, OUT, r, 3, border_radius=8)
    elif k == 2:
        poly([(cx, cy - s), (cx + s, cy + int(s * .8)), (cx - s, cy + int(s * .8))])
    elif k == 3:
        poly([(cx, cy - s), (cx + int(s * .8), cy), (cx, cy + s), (cx - int(s * .8), cy)])
    elif k == 4:
        poly(star_pts(cx, cy, s))
    elif k == 5:
        poly(heart_pts(cx, cy, s))
    elif k == 6:
        pygame.draw.circle(screen, col, (cx, cy), s)
        pygame.draw.circle(screen, paper, (cx + int(s * .5), cy - int(s * .25)), int(s * .85))
    elif k == 7:
        a, b = pygame.Rect(cx - int(s * .3), cy - s, int(s * .6), 2 * s), pygame.Rect(cx - s, cy - int(s * .3), 2 * s, int(s * .6))
        for r in (a, b):
            pygame.draw.rect(screen, OUT, r.inflate(6, 6), border_radius=5)
        for r in (a, b):
            pygame.draw.rect(screen, col, r, border_radius=3)
    elif k == 8:
        pts = [(cx + int(math.cos(i * 1.2566) * s * .55), cy + int(math.sin(i * 1.2566) * s * .55)) for i in range(5)]
        for p in pts:
            pygame.draw.circle(screen, OUT, p, int(s * .45) + 2)
        for p in pts:
            pygame.draw.circle(screen, col, p, int(s * .45))
        pygame.draw.circle(screen, (255, 230, 90), (cx, cy), int(s * .32))
    elif k == 9:
        poly([(cx + math.cos(i * math.pi / 3) * s, cy + math.sin(i * math.pi / 3) * s) for i in range(6)])
    elif k == 10:
        pygame.draw.circle(screen, col, (cx, cy), s)
        pygame.draw.circle(screen, OUT, (cx, cy), s, 3)
        for dx in (-.35, .35):
            pygame.draw.circle(screen, OUT, (cx + int(dx * s), cy - int(s * .2)), max(2, int(s * .12)))
        pygame.draw.arc(screen, OUT, (cx - int(s * .5), cy - int(s * .3), s, int(s * .9)), math.pi * 1.15, math.pi * 1.85, 3)
    else:
        pygame.draw.polygon(screen, col, [(cx, cy - s), (cx + int(s * .65), cy + int(s * .1)), (cx - int(s * .65), cy + int(s * .1))])
        pygame.draw.circle(screen, col, (cx, cy + int(s * .25)), int(s * .65))
        pygame.draw.circle(screen, (255, 255, 255), (cx - int(s * .22), cy + int(s * .1)), max(2, int(s * .15)))


ICON_COLS = [(235, 70, 85), (80, 140, 235), (80, 190, 100), (250, 190, 40), (160, 95, 215), (250, 130, 50),
             (240, 110, 170), (50, 190, 190), (180, 220, 70), (250, 215, 60), (255, 190, 60), (90, 170, 250)]


def bead(col, cx, cy, r):
    pygame.draw.circle(screen, col, (cx, cy), r)
    pygame.draw.circle(screen, OUT, (cx, cy), r, 3)
    pygame.draw.circle(screen, tuple(min(255, c + 90) for c in col), (cx - r // 3, cy - r // 3), max(2, r // 4))


# ---------- القائمة ----------
class Menu:
    def __init__(self):
        self.btns = [Button((250, 235, 300, 64), "Purple Pairs", (255, 190, 70)),
                     Button((250, 320, 300, 64), "Purple Shop", (130, 215, 130)),
                     Button((250, 405, 300, 64), "Comfy Cakes", (255, 150, 190))]

    def ev(self, e):
        if e.type == pygame.MOUSEBUTTONDOWN:
            for b, sc in zip(self.btns, (Pairs, Shop, Cakes)):
                if b.hit(e.pos):
                    go(sc())

    def update(self):
        pass

    def draw(self):
        screen.blit(BGS, (0, 0))
        m = pygame.mouse.get_pos()
        outlined("Purple Place", ftitle, (255, 240, 120), (W // 2, 105 + int(math.sin(TICK / 25) * 5)))
        outlined("Pick a game!", font, (255, 255, 255), (W // 2, 175))
        for b in self.btns:
            b.draw(m)
        for i, t in enumerate(["Match the pairs", "Crack the colour code", "Bake the orders"]):
            screen.blit(fsmall.render(t, True, (255, 255, 255)), (570, 258 + i * 85))
        draw_purble(120, 400, 1.5, m)
        draw_purble(690, 520, 0.8, m)


# ---------- لعبة 1: الأزواج ----------
class Pairs:
    def __init__(self, level=1):
        self.level = level
        cols, rows = {1: (4, 3), 2: (4, 4)}.get(level, (6, 4))
        n = cols * rows // 2
        self.faces = random.sample(range(12), n) * 2
        random.shuffle(self.faces)
        c = len(self.faces)
        self.prog, self.up, self.matched = [0.0] * c, [False] * c, [False] * c
        self.open, self.wait, self.turns, self.done = [], 0, 0, False
        gap = 12
        cw = min(120, (W - 80) // cols - gap)
        ch = min(130, (H - 170) // rows - gap)
        tw, th = cols * cw + (cols - 1) * gap, rows * ch + (rows - 1) * gap
        x0, y0 = (W - tw) // 2, 100 + (H - 100 - th) // 2
        self.rects = [pygame.Rect(x0 + (i % cols) * (cw + gap), y0 + (i // cols) * (ch + gap), cw, ch) for i in range(c)]
        self.back = Button((14, 14, 110, 40), "Menu", f=fsmall)
        self.next = Button((290, 370, 220, 52), "Next level", (130, 215, 130))

    def ev(self, e):
        if e.type != pygame.MOUSEBUTTONDOWN:
            return
        if self.back.hit(e.pos):
            return go(Menu())
        if self.done:
            if self.next.hit(e.pos):
                go(Pairs(self.level + 1))
            return
        if self.wait or len(self.open) >= 2:
            return
        for i, r in enumerate(self.rects):
            if r.collidepoint(e.pos) and not self.up[i] and not self.matched[i]:
                self.up[i] = True
                self.open.append(i)
                if len(self.open) == 2:
                    self.turns += 1
                    self.wait = 25 if self.faces[self.open[0]] == self.faces[self.open[1]] else 50
                break

    def update(self):
        for i in range(len(self.prog)):
            t = 1.0 if self.up[i] else 0.0
            self.prog[i] += max(-0.12, min(0.12, t - self.prog[i]))
        if self.wait:
            self.wait -= 1
            if not self.wait:
                a, b = self.open
                if self.faces[a] == self.faces[b]:
                    self.matched[a] = self.matched[b] = True
                else:
                    self.up[a] = self.up[b] = False
                self.open = []
                self.done = all(self.matched)

    def draw(self):
        screen.blit(BGS, (0, 0))
        m = pygame.mouse.get_pos()
        self.back.draw(m)
        outlined(f"Purple Pairs   Level {self.level}", fbig, (255, 255, 255), (W // 2, 40))
        outlined(f"Turns: {self.turns}", font, (255, 230, 120), (W // 2, 80))
        for i, r in enumerate(self.rects):
            p = self.prog[i]
            sc = abs(math.cos(p * math.pi))
            w = max(4, int(r.w * sc))
            rr = pygame.Rect(0, 0, w, r.h)
            rr.center = r.center
            if p < 0.5:
                pygame.draw.rect(screen, (175, 115, 235), rr, border_radius=14)
                pygame.draw.rect(screen, OUT, rr, 3, border_radius=14)
                if sc > 0.6:
                    pygame.draw.polygon(screen, (230, 200, 255), star_pts(rr.centerx, rr.centery, min(r.w, r.h) * 0.28))
            else:
                pygame.draw.rect(screen, (255, 250, 235), rr, border_radius=14)
                pygame.draw.rect(screen, (90, 200, 100) if self.matched[i] else OUT, rr, 4, border_radius=14)
                if sc > 0.6:
                    draw_icon(self.faces[i] if True else 0, rr.centerx, rr.centery, min(r.w, r.h) * 0.3, ICON_COLS[self.faces[i]])
        if self.done:
            panel((220, 210, 360, 240))
            outlined("You did it!", fbig, (255, 230, 120), (W // 2, 260))
            outlined(f"{self.turns} turns", font, (255, 255, 255), (W // 2, 315))
            self.next.draw(m)


# ---------- لعبة 2: لغز الألوان ----------
SHOP_COLS = [(225, 60, 70), (250, 215, 60), (80, 190, 90), (70, 130, 230), (150, 90, 210), (250, 140, 40)]


class Shop:
    cfg = {1: (3, 4, False), 2: (4, 5, False), 3: (4, 6, True)}
    ROWS, TOP = 10, 150

    def __init__(self, level=1):
        self.level = level
        self.slots, self.ncol, self.dup = self.cfg.get(level, (5, 6, True))
        self.secret = [random.randrange(self.ncol) for _ in range(self.slots)] if self.dup \
            else random.sample(range(self.ncol), self.slots)
        self.hist, self.cur, self.state = [], [None] * self.slots, "play"
        self.back = Button((14, 14, 110, 40), "Menu", f=fsmall)
        self.b1 = Button((590, 470, 170, 46), "Check", (130, 215, 130))
        self.b2 = Button((590, 526, 170, 46), "Clear", (255, 200, 80))
        self.pal = [(640 + (i % 3) * 58, 240 + (i // 3) * 62) for i in range(self.ncol)]

    def place(self, c):
        if self.state == "play" and None in self.cur:
            self.cur[self.cur.index(None)] = c

    def submit(self):
        if self.state != "play" or None in self.cur:
            return
        g = self.cur[:]
        b = sum(x == y for x, y in zip(g, self.secret))
        w = sum(min(g.count(c), self.secret.count(c)) for c in set(g)) - b
        self.hist.append((g, b, w))
        self.cur = [None] * self.slots
        if b == self.slots:
            self.state = "win"
        elif len(self.hist) >= self.ROWS:
            self.state = "lose"

    def ev(self, e):
        if e.type == pygame.KEYDOWN:
            if pygame.K_1 <= e.key <= pygame.K_6 and e.key - pygame.K_1 < self.ncol:
                self.place(e.key - pygame.K_1)
            elif e.key == pygame.K_BACKSPACE and self.state == "play":
                filled = [i for i, c in enumerate(self.cur) if c is not None]
                if filled:
                    self.cur[filled[-1]] = None
            elif e.key == pygame.K_RETURN:
                self.submit()
        if e.type != pygame.MOUSEBUTTONDOWN:
            return
        if self.back.hit(e.pos):
            return go(Menu())
        if self.state != "play":
            if self.b1.hit(e.pos):
                go(Shop(self.level + 1 if self.state == "win" else self.level))
            elif self.b2.hit(e.pos):
                go(Menu())
            return
        for i, (px, py) in enumerate(self.pal):
            if math.hypot(e.pos[0] - px, e.pos[1] - py) < 24:
                self.place(i)
        for k in range(self.slots):
            if math.hypot(e.pos[0] - (110 + k * 52), e.pos[1] - (self.TOP + len(self.hist) * 38)) < 18:
                self.cur[k] = None
        if self.b1.hit(e.pos):
            self.submit()
        elif self.b2.hit(e.pos):
            self.cur = [None] * self.slots

    def update(self):
        pass

    def draw(self):
        screen.blit(BGS, (0, 0))
        m = pygame.mouse.get_pos()
        self.back.draw(m)
        outlined("Purple Shop", fbig, (255, 255, 255), (W // 2 - 60, 36))
        outlined(f"Level {self.level}", font, (255, 230, 120), (W - 80, 36))
        reveal = self.state != "play"
        screen.blit(fsmall.render("Secret:", True, (255, 255, 255)), (20, 92))
        for k in range(self.slots):
            x = 110 + k * 52
            if reveal:
                bead(SHOP_COLS[self.secret[k]], x, 100, 18)
            else:
                pygame.draw.circle(screen, (90, 50, 140), (x, 100), 18)
                pygame.draw.circle(screen, OUT, (x, 100), 18, 3)
                t = font.render("?", True, (255, 255, 255))
                screen.blit(t, t.get_rect(center=(x, 100)))
        pw = self.slots * 52 + 80
        for i in range(self.ROWS):
            y = self.TOP + i * 38
            cur = i == len(self.hist) and self.state == "play"
            pygame.draw.rect(screen, (255, 235, 120) if cur else (170, 120, 225), (62, y - 17, pw, 34), border_radius=14)
            pygame.draw.rect(screen, OUT, (62, y - 17, pw, 34), 3, border_radius=14)
            row = self.hist[i][0] if i < len(self.hist) else (self.cur if cur else [None] * self.slots)
            for k in range(self.slots):
                x = 110 + k * 52
                if row[k] is not None:
                    bead(SHOP_COLS[row[k]], x, y, 14)
                else:
                    pygame.draw.circle(screen, (105, 60, 160) if not cur else (200, 170, 90), (x, y), 14, 3)
            if i < len(self.hist):
                _, b, w = self.hist[i]
                cols_ = (self.slots + 1) // 2
                for j in range(self.slots):
                    px, py = 110 + self.slots * 52 + 8 + (j % cols_) * 16, y - 8 + (j // cols_) * 16
                    c = (20, 20, 30) if j < b else (255, 255, 255) if j < b + w else None
                    if c:
                        pygame.draw.circle(screen, c, (px, py), 6)
                        pygame.draw.circle(screen, OUT, (px, py), 6, 2)
                    else:
                        pygame.draw.circle(screen, (110, 70, 160), (px, py), 5, 2)
        panel((560, 90, 220, 360), (255, 244, 255))
        outlined("Colours", font, (255, 230, 120), (670, 118))
        for i, (px, py) in enumerate(self.pal):
            bead(SHOP_COLS[i], px, py, 22)
            screen.blit(fsmall.render(str(i + 1), True, (255, 255, 255)), (px - 4, py - 8))
        for i, t in enumerate(["Black = right colour,", "right place", "White = right colour,", "wrong place"]):
            screen.blit(fsmall.render(t, True, OUT), (572, 372 + i * 17))
        if self.state == "play":
            self.b1.draw(m)
            self.b2.draw(m)
        else:
            win = self.state == "win"
            outlined("You cracked it!" if win else "Out of tries!", font, (255, 230, 120), (675, 465))
            self.b1.text, self.b2.text = ("Next level" if win else "Try again"), "Menu"
            self.b1.rect.y, self.b2.rect.y = 482, 538
            self.b1.draw(m)
            self.b2.draw(m)


# ---------- لعبة 3: كيك ----------
FLAV = [("Vanilla", (250, 226, 160)), ("Choco", (125, 78, 48)), ("Berry", (240, 125, 160))]
ICING = [("Cream", (255, 255, 255)), ("Pink", (255, 150, 200)), ("Mint", (140, 230, 190))]
TOPS = ["Cherry", "Stars", "Candle"]


def draw_top(k, cx, cy, s):
    if k == 0:
        pygame.draw.line(screen, (60, 130, 60), (cx, cy - 10 * s), (cx + 8 * s, cy - 26 * s), max(2, int(3 * s)))
        pygame.draw.circle(screen, (220, 40, 60), (cx, cy - 9 * s), int(10 * s))
        pygame.draw.circle(screen, OUT, (cx, cy - 9 * s), int(10 * s), max(1, int(2 * s)))
        pygame.draw.circle(screen, (255, 160, 170), (cx - 3 * s, cy - 12 * s), max(2, int(3 * s)))
    elif k == 1:
        for dx, dy in ((-28, 0), (0, -8), (28, 0)):
            pts = star_pts(cx + dx * s, cy - 10 * s + dy * s, 11 * s)
            pygame.draw.polygon(screen, (255, 215, 60), pts)
            pygame.draw.polygon(screen, OUT, pts, max(1, int(2 * s)))
    else:
        r = pygame.Rect(int(cx - 5 * s), int(cy - 34 * s), int(10 * s), int(34 * s))
        pygame.draw.rect(screen, (255, 255, 255), r)
        for i in range(0, 34, 10):
            pygame.draw.rect(screen, (230, 80, 110), (r.x, r.y + int(i * s), r.w, int(5 * s)))
        pygame.draw.rect(screen, OUT, r, max(1, int(2 * s)))
        pygame.draw.polygon(screen, (255, 190, 40), [(cx, cy - 52 * s), (cx + 8 * s, cy - 38 * s), (cx - 8 * s, cy - 38 * s)])


def draw_cake(cx, base_y, layers, icing, top, s=1.0):
    pygame.draw.ellipse(screen, (235, 235, 245), (cx - 98 * s, base_y - 10 * s, 196 * s, 26 * s))
    pygame.draw.ellipse(screen, OUT, (cx - 98 * s, base_y - 10 * s, 196 * s, 26 * s), max(1, int(3 * s)))
    y = base_y
    for f in layers:
        r = pygame.Rect(int(cx - 75 * s), int(y - 34 * s), int(150 * s), int(34 * s))
        pygame.draw.rect(screen, FLAV[f][1], r, border_radius=int(8 * s))
        pygame.draw.rect(screen, OUT, r, max(1, int(3 * s)), border_radius=int(8 * s))
        y -= 34 * s
    if icing is not None:
        col = ICING[icing][1]
        r = pygame.Rect(int(cx - 80 * s), int(y - 16 * s), int(160 * s), int(20 * s))
        for x in range(-64, 70, 32):
            pygame.draw.circle(screen, col, (int(cx + x * s), int(y + 6 * s)), int(11 * s))
            pygame.draw.circle(screen, OUT, (int(cx + x * s), int(y + 6 * s)), int(11 * s), max(1, int(2 * s)))
        pygame.draw.rect(screen, col, r, border_radius=int(10 * s))
        pygame.draw.rect(screen, OUT, r, max(1, int(3 * s)), border_radius=int(10 * s))
        y -= 16 * s
    if top is not None:
        draw_top(top, cx, y, s)


class Cakes:
    def __init__(self):
        self.score, self.lives, self.delivered, self.over = 0, 3, 0, False
        self.cake_x, self.state, self.msg, self.msg_t = -150.0, "enter", "", 0
        self.new_order()
        self.back = Button((14, 14, 110, 40), "Menu", f=fsmall)
        self.again = Button((290, 370, 220, 52), "Play again", (130, 215, 130))

    def level(self):
        return 1 + self.delivered // 4

    def new_order(self):
        n = 2 if self.level() >= 3 else 1
        self.order = dict(layers=[random.randrange(3) for _ in range(n)], icing=random.randrange(3), top=random.randrange(3))
        self.build = dict(layers=[], icing=None, top=None)
        self.total = n + 2
        self.limit = max(8.0, 16 - self.level()) + 2 * (n - 1)
        self.timer = self.limit

    def stage(self):
        if len(self.build["layers"]) < len(self.order["layers"]):
            return "layer"
        return "icing" if self.build["icing"] is None else "top"

    def choose(self, i):
        if self.state != "build" or self.over:
            return
        st = self.stage()
        if st == "layer":
            self.build["layers"].append(i)
        elif st == "icing":
            self.build["icing"] = i
        else:
            self.build["top"] = i
            self.finish(self.build == self.order)

    def finish(self, ok):
        if ok:
            self.score += 100 + int(self.timer * 10)
            self.delivered += 1
            self.msg = "Perfect!"
        else:
            self.lives -= 1
            self.msg = "Oops, wrong cake!"
        self.msg_t, self.state = 80, "leave"

    def ev(self, e):
        if e.type == pygame.KEYDOWN and pygame.K_1 <= e.key <= pygame.K_3:
            self.choose(e.key - pygame.K_1)
        if e.type != pygame.MOUSEBUTTONDOWN:
            return
        if self.back.hit(e.pos):
            return go(Menu())
        if self.over:
            if self.again.hit(e.pos):
                go(Cakes())
            return
        for i in range(3):
            if pygame.Rect(125 + i * 190, 500, 170, 86).collidepoint(e.pos):
                self.choose(i)

    def update(self):
        if self.over:
            return
        self.msg_t = max(0, self.msg_t - 1)
        if self.state == "build":
            self.timer -= 1 / 60
            done = len(self.build["layers"]) + (self.build["icing"] is not None) + (self.build["top"] is not None)
            self.cake_x += (150 + 420 * done / self.total - self.cake_x) * 0.15
            if self.timer <= 0:
                self.lives -= 1
                self.msg, self.msg_t, self.state = "Too slow!", 80, "leave"
        elif self.state == "enter":
            self.cake_x += max(3, (150 - self.cake_x) * 0.12)
            if self.cake_x >= 148:
                self.cake_x, self.state = 150, "build"
        else:
            self.cake_x += 10
            if self.cake_x > W + 150:
                if self.lives <= 0:
                    self.over = True
                else:
                    self.new_order()
                    self.cake_x, self.state = -150.0, "enter"

    def draw(self):
        screen.blit(BGS, (0, 0))
        m = pygame.mouse.get_pos()
        self.back.draw(m)
        outlined(f"Score {self.score}", font, (255, 255, 255), (200, 36))
        outlined(f"Level {self.level()}", font, (255, 230, 120), (330, 36))
        for i in range(3):
            pygame.draw.polygon(screen, (230, 60, 90) if i < self.lives else (120, 80, 150),
                                heart_pts(430 + i * 36, 36, 13))
            pygame.draw.polygon(screen, OUT, heart_pts(430 + i * 36, 36, 13), 2)
        panel((545, 80, 235, 215))
        outlined("ORDER", font, (255, 230, 120), (662, 102))
        o = self.order
        draw_cake(662, 250, o["layers"], o["icing"], o["top"], 0.62)
        frac = max(0, self.timer / self.limit)
        pygame.draw.rect(screen, (90, 50, 140), (560, 272, 205, 12), border_radius=6)
        pygame.draw.rect(screen, (230, 70, 70) if frac < 0.3 else (90, 210, 110), (560, 272, int(205 * frac), 12), border_radius=6)
        pygame.draw.rect(screen, (70, 70, 85), (0, 420, W, 48))
        off = int(TICK * 3) % 40
        for x in range(-40, W + 40, 40):
            pygame.draw.rect(screen, (95, 95, 110), (x + off, 420, 20, 48))
        pygame.draw.rect(screen, OUT, (0, 420, W, 48), 3)
        done_layers = self.build["layers"]
        draw_cake(int(self.cake_x), 428, done_layers, self.build["icing"], self.build["top"], 1.0)
        if self.state == "build" or self.state == "leave":
            hint = {"layer": f"Choose cake layer {len(done_layers) + 1}", "icing": "Choose the icing", "top": "Choose the topping"}
            if self.state == "build":
                outlined(hint[self.stage()], font, (255, 255, 255), (W // 2 - 80, 485))
        if self.msg_t:
            outlined(self.msg, fbig, (255, 240, 120), (W // 2 - 60, 200))
        st = self.stage() if self.state == "build" else None
        for i in range(3):
            r = pygame.Rect(125 + i * 190, 500, 170, 86)
            pygame.draw.rect(screen, (255, 246, 255) if st else (200, 180, 215), r, border_radius=16)
            pygame.draw.rect(screen, OUT, r, 3, border_radius=16)
            if st == "layer":
                pygame.draw.rect(screen, FLAV[i][1], (r.x + 25, r.y + 22, 120, 32), border_radius=8)
                pygame.draw.rect(screen, OUT, (r.x + 25, r.y + 22, 120, 32), 3, border_radius=8)
                name = FLAV[i][0]
            elif st == "icing":
                pygame.draw.ellipse(screen, ICING[i][1], (r.x + 25, r.y + 18, 120, 40))
                pygame.draw.ellipse(screen, OUT, (r.x + 25, r.y + 18, 120, 40), 3)
                name = ICING[i][0]
            elif st == "top":
                draw_top(i, r.centerx, r.y + 58, 0.9)
                name = TOPS[i]
            else:
                name = ""
            screen.blit(fsmall.render(f"{i + 1}  {name}", True, OUT), (r.x + 10, r.bottom - 24))
        if self.over:
            ov = pygame.Surface((W, H), pygame.SRCALPHA)
            ov.fill((30, 10, 50, 170))
            screen.blit(ov, (0, 0))
            panel((220, 210, 360, 240))
            outlined("Shift over!", fbig, (255, 230, 120), (W // 2, 260))
            outlined(f"Score {self.score}   Cakes {self.delivered}", font, (255, 255, 255), (W // 2, 315))
            self.again.draw(m)


scene = Menu()


def go(sc):
    global scene
    scene = sc


while True:
    TICK += 1
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            if isinstance(scene, Menu):
                pygame.quit()
                sys.exit()
            go(Menu())
            continue
        scene.ev(e)
    scene.update()
    scene.draw()
    pygame.display.flip()
    clock.tick(60)
