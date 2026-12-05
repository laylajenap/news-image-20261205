#!/usr/bin/env python3
"""THE WORLD TODAY - front page image for Saturday 5 December 2026.

Draws a 1024x1024 newspaper front page with Python 3 stdlib only.
No network, no randomness, no clock: two runs write identical bytes.

Usage: MAKEFUN_OUTPUT_DIR=out python3 main.py
Writes <MAKEFUN_OUTPUT_DIR>/entry.png (1024x1024 PNG, <= 1 MiB).
"""

import math
import os
import struct
import zlib

W = 1024
H = 1024

INK = (26, 26, 26)
PAPER = (253, 248, 239)
RED = (168, 58, 44)
SKY = (205, 224, 236)
BUILDING = (232, 222, 205)
CAPITOL = (250, 248, 243)
GREY = (96, 92, 86)
WHITE = (255, 255, 255)

# 5x7 bitmap font: each glyph is 7 rows of 5 bits ("1" = ink).
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "+": ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bytes(bg) * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(c) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def outline_rect(self, x, y, w, h, c, t=1):
        self.rect(x, y, w, t, c)
        self.rect(x, y + h - t, w, t, c)
        self.rect(x, y, t, h, c)
        self.rect(x + w - t, y, t, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def fill_circle(self, cx, cy, r, c):
        for dy in range(-r, r + 1):
            half = int(math.sqrt(r * r - dy * dy))
            self.rect(cx - half, cy + dy, 2 * half + 1, 1, c)

    def semicircle_up(self, cx, base_y, r, c):
        # Filled half-disc sitting on base_y, dome pointing up.
        for dy in range(0, r + 1):
            half = int(math.sqrt(r * r - dy * dy))
            self.rect(cx - half, base_y - dy, 2 * half + 1, 1, c)

    def fill_polygon(self, pts, c):
        # Scanline fill for a simple polygon.
        ys = [p[1] for p in pts]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    t = (y - y0) / (y1 - y0)
                    xs.append(x0 + t * (x1 - x0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                self.rect(int(xs[i]), y, int(xs[i + 1]) - int(xs[i]) + 1, 1, c)

    def outline_polygon(self, pts, c):
        n = len(pts)
        for i in range(n):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % n]
            self.line(x0, y0, x1, y1, c)


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(cv, x, y, s, scale, color):
    cx = x
    for ch in s:
        glyph = FONT.get(ch, FONT[" "])
        for r, row in enumerate(glyph):
            for col, bit in enumerate(row):
                if bit == "1":
                    cv.rect(cx + col * scale, y + r * scale, scale, scale, color)
        cx += 6 * scale


def center_text(cv, cx, y, s, scale, color):
    draw_text(cv, cx - text_w(s, scale) // 2, y, s, scale, color)


def wrap(s, max_chars):
    words = s.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if len(trial) <= max_chars:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- illustration

def draw_building(cv, x, y, w, h):
    cv.rect(x, y, w, h, BUILDING)
    cv.outline_rect(x, y, w, h, INK, 1)
    # Vertical window lines.
    wx = x + 14
    while wx < x + w - 8:
        cv.line(wx, y + 8, wx, y + h - 8, GREY)
        wx += 16
    cv.line(x + 8, y + h // 2, x + w - 8, y + h // 2, GREY)


def draw_capitol(cv):
    # Base, drum, columns, entablature, dome, lantern. Centre x = 670.
    cv.rect(580, 395, 180, 35, CAPITOL)
    cv.outline_rect(580, 395, 180, 35, INK, 1)
    cv.rect(610, 360, 120, 35, CAPITOL)
    cv.outline_rect(610, 360, 120, 35, INK, 1)
    for cx in (622, 647, 672, 697, 722):
        cv.line(cx, 362, cx, 393, INK)
    cv.rect(600, 352, 140, 10, CAPITOL)
    cv.outline_rect(600, 352, 140, 10, INK, 1)
    cv.semicircle_up(670, 352, 55, CAPITOL)
    # Dome outline: arc of the half-disc edge.
    for deg in range(0, 181):
        a = math.radians(deg)
        px = int(670 + 55 * math.cos(a))
        py = int(352 - 55 * math.sin(a))
        cv.set(px, py, INK)
        cv.set(px, py + 1, INK)
    cv.rect(662, 283, 16, 14, CAPITOL)
    cv.outline_rect(662, 283, 16, 14, INK, 1)
    cv.semicircle_up(670, 283, 8, CAPITOL)
    cv.line(670, 270, 670, 275, INK)


def draw_plane(cv):
    # Small propeller plane flying right, upper left of the sky.
    cv.rect(150, 205, 64, 7, INK)
    cv.fill_polygon([(214, 205), (234, 208), (214, 212)], INK)  # nose
    cv.fill_polygon([(168, 212), (192, 212), (176, 234)], INK)  # wing down
    cv.fill_polygon([(150, 205), (142, 188), (158, 205)], INK)  # tail fin
    cv.rect(196, 206, 10, 5, WHITE)  # cockpit window
    cv.line(148, 208, 138, 208, INK)  # propeller hint


def draw_leaflet(cv, cx, cy, dx, dy):
    pts = [(cx - 6, cy - 3), (cx + 6, cy - 5 + dy),
           (cx + 8 + dx, cy + 4), (cx - 4 + dx, cy + 6)]
    cv.fill_polygon(pts, WHITE)
    cv.outline_polygon(pts, INK)


def draw_jet(cv):
    # Dark jet triangle diving in from the upper-right corner.
    cv.fill_polygon([(898, 162), (968, 182), (906, 208)], INK)
    cv.fill_polygon([(940, 176), (968, 182), (936, 192)], GREY)
    cv.line(968, 182, 984, 178, INK)


def draw_lead_illustration(cv):
    cv.rect(40, 150, 944, 280, SKY)
    cv.outline_rect(40, 150, 944, 280, INK, 2)
    # Low Havana blocks, left and right of the Capitol.
    for (x, y, w, h) in ((40, 360, 120, 70), (160, 340, 100, 90),
                         (260, 370, 90, 60), (350, 345, 110, 85),
                         (460, 375, 80, 55), (800, 355, 90, 75),
                         (890, 340, 94, 90)):
        draw_building(cv, x, y, w, h)
    draw_capitol(cv)
    draw_plane(cv)
    # Five white leaflets fluttering down behind the plane.
    draw_leaflet(cv, 200, 232, 2, 2)
    draw_leaflet(cv, 238, 258, -2, 3)
    draw_leaflet(cv, 276, 288, 3, 1)
    draw_leaflet(cv, 216, 300, -3, 2)
    draw_leaflet(cv, 262, 330, 2, 3)
    draw_jet(cv)
    # Ground line.
    cv.rect(40, 428, 944, 2, INK)


# ------------------------------------------------------------------- items

def icon_bitcoin(cv, x, y):
    cv.outline_rect(x, y, 44, 44, INK, 2)
    cv.fill_circle(x + 22, y + 22, 15, RED)
    draw_text(cv, x + 15, y + 12, "B", 3, WHITE)


def icon_blast(cv, x, y):
    cv.outline_rect(x, y, 44, 44, INK, 2)
    cx, cy = x + 22, y + 22
    for dx, dy in ((0, -16), (11, -11), (16, 0), (11, 11),
                   (0, 16), (-11, 11), (-16, 0), (-11, -11)):
        cv.line(cx, cy, cx + dx, cy + dy, INK)
    cv.fill_circle(cx, cy, 5, RED)


def icon_bank(cv, x, y):
    cv.outline_rect(x, y, 44, 44, INK, 2)
    cv.fill_polygon([(x + 8, y + 14), (x + 36, y + 14), (x + 22, y + 6)], INK)
    for cx in (x + 12, x + 20, x + 28):
        cv.line(cx, y + 16, cx, y + 34, INK)
    cv.rect(x + 8, y + 36, 28, 3, INK)


def icon_fire(cv, x, y):
    cv.outline_rect(x, y, 44, 44, INK, 2)
    cv.fill_polygon([(x + 22, y + 8), (x + 34, y + 28), (x + 28, y + 38),
                     (x + 16, y + 38), (x + 10, y + 28)], RED)
    cv.fill_polygon([(x + 22, y + 22), (x + 29, y + 32), (x + 15, y + 32)], WHITE)


def icon_chess(cv, x, y):
    cv.outline_rect(x, y, 44, 44, INK, 2)
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                cv.rect(x + 6 + c * 8, y + 6 + r * 8, 8, 8, INK)
    cv.fill_circle(x + 22, y + 22, 5, RED)


def draw_globe(cv, cx, cy, r):
    cv.fill_circle(cx, cy, r, WHITE)
    for deg in range(0, 360):
        a = math.radians(deg)
        cv.set(int(cx + r * math.cos(a)), int(cy + r * math.sin(a)), INK)
    cv.line(cx - r, cy, cx + r, cy, GREY)
    cv.line(cx, cy - r, cx, cy + r, GREY)
    for k in (1, 2):
        rr = r - k * 14
        for deg in range(0, 360):
            a = math.radians(deg)
            px = int(cx + rr * math.cos(a))
            py = int(cy + int(rr * 0.55) * math.sin(a))
            cv.set(px, py, GREY)
    # Two rough continents.
    cv.fill_circle(cx - 16, cy - 14, 10, GREY)
    cv.fill_circle(cx + 18, cy + 16, 12, GREY)


ITEMS_LEFT = [
    ("MARKETS", "BITCOIN SLIDES BELOW $50,000", icon_bitcoin),
    ("LEBANON", "GRENADE BLAST WOUNDS 3 SOLDIERS IN LEBANON", icon_blast),
    ("INDIA", "INDIA'S RBI LIFTS RATE TO 6%", icon_bank),
]

ITEMS_RIGHT = [
    ("RUSSIA", "FIRE KILLS 5 AT SAROV NUCLEAR CENTRE", icon_fire),
    ("CHESS", "GUKESH HOLDS SINDAROV TO DRAW IN GAME 9", icon_chess),
]


def draw_item(cv, x, y, kicker, headline, icon):
    icon(cv, x, y)
    tx = x + 58
    draw_text(cv, tx, y + 2, kicker, 1, RED)
    lines = wrap(headline, 32)
    ly = y + 18
    for line in lines:
        draw_text(cv, tx, ly, line, 2, INK)
        ly += 19


# ------------------------------------------------------------------- page

def build():
    cv = Canvas(W, H, PAPER)

    # Masthead.
    center_text(cv, 512, 44, "THE WORLD TODAY", 5, INK)
    cv.rect(40, 90, 944, 2, INK)
    cv.rect(40, 95, 944, 2, RED)
    center_text(cv, 512, 108, "SATURDAY, 5 DECEMBER 2026", 2, INK)
    cv.rect(40, 134, 944, 1, INK)

    # Lead illustration + headline.
    draw_lead_illustration(cv)
    center_text(cv, 512, 448, "MYSTERY PLANE DROPS LEAFLETS", 3, INK)
    center_text(cv, 512, 476, "OVER HAVANA", 3, INK)
    center_text(cv, 512, 508, "CUBA DENOUNCES 'FLAGRANT' AIRSPACE VIOLATION", 2, RED)
    cv.rect(40, 536, 944, 2, INK)
    cv.rect(40, 541, 944, 1, RED)

    # Two-column briefs.
    cv.line(512, 556, 512, 940, INK)
    y = 560
    for kicker, headline, icon in ITEMS_LEFT:
        draw_item(cv, 40, y, kicker, headline, icon)
        y += 128
    y = 560
    for kicker, headline, icon in ITEMS_RIGHT:
        draw_item(cv, 532, y, kicker, headline, icon)
        y += 128
    # Globe fills the right column's remaining space.
    draw_globe(cv, 758, 862, 52)
    center_text(cv, 758, 916, "THE WORLD IN ONE PAGE", 1, GREY)

    # Footer.
    cv.rect(40, 952, 944, 1, INK)
    center_text(cv, 512, 966,
                "SATURDAY, 5 DECEMBER 2026 - THE WORLD TODAY", 1, GREY)
    return cv


# ------------------------------------------------------------------- PNG out

def png_bytes(cv):
    raw = b"".join(
        b"\x00" + bytes(cv.px[y * W * 3:(y + 1) * W * 3])
        for y in range(H)
    )

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        return out + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(build())
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
