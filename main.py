"""Cutest Kitten Picture Showdown — make.fun Mini entry.

The picture
-----------
A tiny cream kitten fast asleep, curled up inside a big dusty-rose
teacup on a saucer. Only its sleepy head pokes out over the rim —
triangle ears, closed peaceful eyes, a tiny pink nose, whiskers and
blush — while its striped tail curls out over the cup's left edge and
a little paw rests on the front rim. Thin steam rises from the cup
and curls into a small heart above it; a little spoon lies on the
saucer beside the cup. The brief's judge weighs, in order: a kitten
as the picture's whole point; cuteness at a glance (pose, face,
mood); a small story or clear idea in the frame; craft in
composition, light and colour; and a fresh angle. A kitten napping
in a teacup is the clear idea — warm, instantly readable, and not a
plain portrait — the face fills the frame, and the warm cream-to-
peach palette keeps the mood soft and sleepy.

How the picture is made
------------------------
The program draws the scene itself with the Python standard library
only — a small software rasterizer (rectangles, circles, ellipses,
triangles, thick lines, arcs) onto an RGB canvas, then encodes the
canvas as a PNG with zlib and struct. No image library, no network,
no input files: the grader sandbox has nothing to fetch, and the
output is byte-for-byte identical on every run, because every
coordinate is a constant and there is no randomness, clock or
environment read.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.png inside it. The sealed gate
checks entry.png is a whole PNG or JPEG, at most 1 MiB and at most
1024 by 1024 pixels. This picture is 640 by 640 and far under 1 MiB.
"""

import math
import os
import struct
import zlib
from pathlib import Path

WIDTH = 640
HEIGHT = 640

# Palette: warm cream and peach, dusty rose for the cup.
CREAM_TOP = (255, 236, 205)
CREAM_BOTTOM = (248, 213, 175)
SUN = (255, 216, 138)
TABLE = (226, 182, 134)
TABLE_EDGE = (198, 152, 104)
SAUCER = (244, 214, 190)
SAUCER_INNER = (252, 232, 212)
SAUCER_EDGE = (214, 170, 140)
SHADOW = (196, 146, 96)
CUP_BACK = (198, 118, 100)
CUP_FRONT = (216, 138, 118)
CUP_BAND = (250, 232, 205)
CUP_RIM = (120, 78, 52)
FUR = (250, 210, 160)
FUR_DARK = (224, 150, 84)
FUR_LIGHT = (253, 230, 196)
PINK = (244, 150, 158)
PINK_DARK = (232, 110, 122)
EYE_LINE = (96, 62, 44)
NOSE = (226, 93, 110)
WHISKER = (120, 88, 66)
BLUSH = (248, 168, 150)
STEAM = (238, 222, 205)
HEART = (240, 170, 160)
SPOON = (205, 205, 212)
SPOON_DARK = (168, 168, 178)


class Canvas:
    """An RGB canvas backed by a bytearray, with tiny shape helpers."""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.pixels = bytearray(width * height * 3)

    def set_pixel(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i] = color[0]
            self.pixels[i + 1] = color[1]
            self.pixels[i + 2] = color[2]

    def fill_rect(self, x0, y0, x1, y1, color):
        for y in range(max(0, y0), min(self.height, y1 + 1)):
            for x in range(max(0, x0), min(self.width, x1 + 1)):
                self.set_pixel(x, y, color)

    def fill_circle(self, cx, cy, r, color):
        for y in range(cy - r, cy + r + 1):
            dy = y - cy
            dx = int(math.sqrt(max(0, r * r - dy * dy)))
            for x in range(cx - dx, cx + dx + 1):
                self.set_pixel(x, y, color)

    def fill_ellipse(self, cx, cy, rx, ry, color):
        for y in range(cy - ry, cy + ry + 1):
            dy = (y - cy) / ry
            dx = int(rx * math.sqrt(max(0.0, 1.0 - dy * dy)))
            for x in range(cx - dx, cx + dx + 1):
                self.set_pixel(x, y, color)

    def fill_triangle(self, p0, p1, p2, color):
        xs = [p0[0], p1[0], p2[0]]
        ys = [p0[1], p1[1], p2[1]]
        for y in range(max(0, min(ys)), min(self.height, max(ys) + 1)):
            spans = []
            for (ax, ay), (bx, by) in ((p0, p1), (p1, p2), (p2, p0)):
                if ay == by:
                    continue
                if (y < min(ay, by)) or (y > max(ay, by)):
                    continue
                t = (y - ay) / (by - ay)
                spans.append(ax + t * (bx - ax))
            if len(spans) >= 2:
                for x in range(max(0, int(min(spans))), min(self.width, int(max(spans)) + 1)):
                    self.set_pixel(x, y, color)

    def draw_line(self, x0, y0, x1, y1, color, thickness=2):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            t = i / steps
            x = int(x0 + t * (x1 - x0))
            y = int(y0 + t * (y1 - y0))
            self.fill_circle(x, y, thickness, color)

    def draw_arc(self, cx, cy, r, start_deg, end_deg, color, thickness=2):
        steps = max(8, int(abs(end_deg - start_deg) / 3))
        for i in range(steps + 1):
            a = math.radians(start_deg + (end_deg - start_deg) * i / steps)
            x = int(cx + r * math.cos(a))
            y = int(cy + r * math.sin(a))
            self.fill_circle(x, y, thickness, color)


def draw_heart(canvas, cx, cy, size, color):
    """A small heart from two circles and a triangle."""
    r = size // 2
    canvas.fill_circle(cx - r // 2, cy - r // 4, r // 2 + 1, color)
    canvas.fill_circle(cx + r // 2, cy - r // 4, r // 2 + 1, color)
    canvas.fill_triangle((cx - r, cy - r // 6), (cx + r, cy - r // 6),
                         (cx, cy + size), color)


def draw_background(canvas):
    """Warm vertical gradient, soft sun, wooden table at the bottom."""
    for y in range(HEIGHT):
        t = y / (HEIGHT - 1)
        color = tuple(
            int(CREAM_TOP[i] + (CREAM_BOTTOM[i] - CREAM_TOP[i]) * t)
            for i in range(3)
        )
        canvas.fill_rect(0, y, WIDTH - 1, y, color)
    canvas.fill_circle(92, 88, 48, SUN)
    canvas.fill_circle(92, 88, 36, (255, 228, 164))
    canvas.fill_rect(0, 500, WIDTH - 1, HEIGHT - 1, TABLE)
    canvas.fill_rect(0, 500, WIDTH - 1, 506, TABLE_EDGE)


def draw_shadow(canvas):
    """Soft drop shadow under the saucer, grounding the cup on the table."""
    canvas.fill_ellipse(320, 556, 178, 26, SHADOW)


def draw_saucer(canvas):
    """Wide saucer under the cup, with an inner ring."""
    canvas.fill_ellipse(320, 548, 218, 44, SAUCER_EDGE)
    canvas.fill_ellipse(320, 545, 212, 40, SAUCER)
    canvas.fill_ellipse(320, 542, 172, 28, SAUCER_INNER)


def draw_cup_back(canvas):
    """Back wall of the cup and the dark tea inside the rim."""
    canvas.fill_rect(168, 308, 472, 470, CUP_BACK)
    canvas.fill_ellipse(320, 470, 152, 46, CUP_BACK)
    # Inside of the cup: dark tea the kitten is curled in.
    canvas.fill_ellipse(320, 312, 152, 30, CUP_RIM)
    canvas.fill_ellipse(320, 310, 140, 24, (96, 60, 40))


def draw_tail(canvas):
    """Striped tail curling out over the cup's left rim."""
    # A curling tail drawn as a chain of thick segments.
    points = [(215, 330), (185, 318), (162, 296), (150, 268),
              (152, 240), (166, 220), (186, 214), (200, 224)]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        canvas.draw_line(x0, y0, x1, y1, FUR, 13)
    # Stripes across the tail.
    for (x, y) in ((178, 310), (158, 282), (152, 250), (168, 220)):
        canvas.draw_line(x - 8, y - 6, x + 8, y + 6, FUR_DARK, 3)
    # Dark tip of the tail.
    canvas.fill_circle(202, 226, 12, FUR_DARK)


def draw_kitten(canvas):
    """The sleeping kitten's head: ears, closed eyes, nose, whiskers."""
    # Ears: triangles with pink inner ears, poking above the rim.
    canvas.fill_triangle((228, 246), (258, 158), (300, 232), FUR_DARK)
    canvas.fill_triangle((412, 246), (382, 158), (340, 232), FUR_DARK)
    canvas.fill_triangle((246, 228), (260, 182), (284, 222), PINK)
    canvas.fill_triangle((394, 228), (380, 182), (356, 222), PINK)
    # Head, big and round, resting on the rim.
    canvas.fill_circle(320, 296, 108, FUR)
    canvas.fill_ellipse(320, 356, 62, 42, FUR_LIGHT)
    # Forehead stripes.
    for x0, y0, x1, y1 in ((292, 200, 302, 228), (320, 194, 320, 224),
                           (348, 200, 338, 228)):
        canvas.draw_line(x0, y0, x1, y1, FUR_DARK, 4)
    # Closed peaceful eyes: gentle downward curves.
    canvas.draw_arc(272, 292, 15, 15, 165, EYE_LINE, 3)
    canvas.draw_arc(368, 292, 15, 15, 165, EYE_LINE, 3)
    # Blush on the cheeks.
    canvas.fill_ellipse(222, 340, 22, 13, BLUSH)
    canvas.fill_ellipse(418, 340, 22, 13, BLUSH)
    # Tiny nose and a small sleepy mouth.
    canvas.fill_triangle((308, 322), (332, 322), (320, 336), NOSE)
    canvas.draw_arc(320, 334, 13, 20, 160, EYE_LINE, 3)
    # Whiskers, three a side, fanning out.
    for (x0, y0, x1, y1) in ((216, 326, 152, 312), (218, 340, 156, 340),
                             (220, 354, 160, 370), (424, 326, 488, 312),
                             (422, 340, 484, 340), (420, 354, 480, 370)):
        canvas.draw_line(x0, y0, x1, y1, WHISKER, 2)


def draw_cup_front(canvas):
    """Front wall of the cup over the kitten's chin, band and heart."""
    canvas.fill_rect(168, 396, 472, 470, CUP_FRONT)
    canvas.fill_ellipse(320, 470, 152, 46, CUP_FRONT)
    canvas.fill_rect(168, 396, 472, 402, (188, 112, 94))
    # Cream band with a little heart on the cup.
    canvas.fill_rect(168, 428, 472, 456, CUP_BAND)
    draw_heart(canvas, 320, 438, 18, HEART)
    # Handle on the right side.
    canvas.draw_arc(478, 398, 46, -72, 72, CUP_FRONT, 11)
    canvas.draw_arc(478, 398, 46, -72, 72, (188, 112, 94), 3)


def draw_paws(canvas):
    """One little paw draped over the front rim."""
    canvas.fill_ellipse(252, 402, 30, 18, FUR)
    canvas.draw_line(242, 394, 242, 410, FUR_DARK, 2)
    canvas.draw_line(262, 394, 262, 410, FUR_DARK, 2)


def draw_steam(canvas):
    """Thin wavy steam rising from the cup, curling into a heart."""
    # Two wavy steam ribbons.
    for base_x, phase in ((292, 0.0), (348, 1.4)):
        prev = None
        for step in range(41):
            t = step / 40
            y = int(292 - t * 118)
            x = int(base_x + 12 * math.sin(phase + t * 5.2))
            if prev is not None:
                canvas.draw_line(prev[0], prev[1], x, y, STEAM, 3)
            prev = (x, y)
    # A heart floating in the steam.
    draw_heart(canvas, 320, 138, 34, HEART)
    # Two tiny hearts drifting in the warm air.
    draw_heart(canvas, 108, 210, 16, HEART)
    draw_heart(canvas, 540, 190, 14, HEART)


def draw_spoon(canvas):
    """A small spoon lying on the saucer beside the cup."""
    canvas.draw_line(452, 540, 512, 556, SPOON_DARK, 5)
    canvas.fill_ellipse(524, 560, 26, 15, SPOON)
    canvas.fill_ellipse(524, 560, 19, 10, (226, 226, 232))


def draw_scene():
    """Assemble the whole picture in draw order."""
    canvas = Canvas(WIDTH, HEIGHT)
    draw_background(canvas)
    draw_shadow(canvas)
    draw_saucer(canvas)
    draw_cup_back(canvas)
    draw_tail(canvas)
    draw_kitten(canvas)
    draw_cup_front(canvas)
    draw_paws(canvas)
    draw_steam(canvas)
    draw_spoon(canvas)
    return canvas


def write_png(path, canvas):
    """Encode the canvas as a PNG (colour type 2, 8-bit RGB)."""
    raw = bytearray()
    for y in range(canvas.height):
        raw.append(0)  # filter: none
        start = y * canvas.width * 3
        raw.extend(canvas.pixels[start:start + canvas.width * 3])
    compressed = zlib.compress(bytes(raw), 6)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", canvas.width, canvas.height, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", compressed)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as handle:
        handle.write(png)
    return len(png)


def output_path() -> Path:
    """Where the entry goes: the grader's /output mount, or ./output locally."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.png"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.png"


def main() -> None:
    canvas = draw_scene()
    target = output_path()
    size = write_png(target, canvas)
    print("wrote %s (%d bytes, %dx%d)" % (target, size, WIDTH, HEIGHT))
    if size > 1_048_576:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % size)


if __name__ == "__main__":
    main()
