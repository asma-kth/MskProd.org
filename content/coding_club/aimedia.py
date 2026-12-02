"""The pictures and sounds students upload to App Inventor for the mobile
apps track's advanced projects, drawn and played by code so that every one
is the site's own.

Each picture is pixel art: rows of letters, one letter a pixel, with a
palette saying what colour each letter is (a space is see through). A
picture is saved as a PNG with every art pixel blown up to a square of
SCALE by SCALE, so it stays sharp on a phone. Each sound is a short WAV
file made from sine waves and noise.

write(assets) saves every file under assets/coding-club/apps/<project>/,
with a zip of each project's files, when the site is built. The App
Inventor pictures on the project pages show the same files.
"""
import io
import math
import os
import random
import struct
import wave
import zipfile
import zlib

SCALE = 4
BASE = "/assets/coding-club/apps/"

# ------------------------------------------------------------------ pictures

SHIP = ("""
       ww
      wbbw
      wbbw
     wwccww
     wccccw
    wwccccww
   wrwccccwrw
  wrrwccccwrrw
 wrrrwccccwrrrw
wrrrwwccccwwrrrw
wwwww wccw wwwww
      wyyw
       oo
      o  o
""", {"w": "#E8EEF7", "b": "#4FC3F7", "c": "#90A4AE", "r": "#E53935", "y": "#FFEB3B", "o": "#FF9800"})

ALIEN = ("""
      cccc
     cggggc
    cgkggkgc
    cggggggc
  pppppppppppp
 pyyppyyppyyppp
pppppppppppppppp
 pppppppppppppp
   rr  rr  rr
""", {"c": "#B3E5FC", "g": "#7CB342", "k": "#1B1B1B", "p": "#8E24AA", "y": "#FFEB3B", "r": "#FF5252"})

LASER = ("""
cc
ww
ww
cc
cc
bb
""", {"c": "#80DEEA", "w": "#FFFFFF", "b": "#0097A7"})

ROCK = ("""
    nnnn
  nnmmmmnn
 nmmllmmdmn
 nmlmmmmmmn
nmmmmmmmdmmn
nmmdmmmmmmmn
nmmmmmmmddmn
nmddmmmmmmmn
 nmmmmmdmmn
 nmmmmmmmnn
  nnmmmmn
    nnnn
""", {"n": "#4E342E", "m": "#8D6E63", "d": "#5D4037", "l": "#BCAAA4"})

BOOM = ("""
       r
   r   o   r
    o  y  o
 r   oyyyo   r
   oyywwwyyo
    ywwwwwy  r
 royywwwwwyyor
    ywwwwwy
   oyywwwyyo
  r  oyyyo   r
    o  y  o
   r   o   r
       r
""", {"r": "#E53935", "o": "#FF9800", "y": "#FFEB3B", "w": "#FFFFFF"})

HOLE = ("""
  ddd
 dkkkd
dkkkkkd
dkkkkkd
dkkkkkd
 dkkkd
  ddd
""", {"d": "#1B5E20", "k": "#141414"})

WALL = ("""
bbbbbbbbbbbbbbbbbb
lbllbllblllbllbllb
dddddddddddddddddd
""", {"b": "#A1887F", "l": "#8D6E63", "d": "#5D4037"})

POND = ("""
    bbbbbbbb
  bbbbllbbbbbb
 bbbbbbbbbbllbb
bbbllbbbbbbbbbbb
bbbbbbbbllbbbbbb
bbbbbbbbbbbbbllb
bbllbbbbbbbbbbbb
 bbbbbbbllbbbbb
  bbbbbbbbbbbb
    bbbbbbbb
""", {"b": "#1E88E5", "l": "#90CAF9"})

ICON = ("""
 gggggggggg 
gggggggggggg
gggggggggwwg
ggggggggwwgg
gggggggwwggg
ggwgggwwgggg
ggwwgwwggggg
gggwwwgggggg
ggggwggggggg
gggggggggggg
gggggggggggg
 gggggggggg 
""", {"g": "#43A047", "w": "#FFFFFF"})


def _stars():
    """A night sky, 90 by 160: deep blue to purple, with stars and a small planet."""
    rnd = random.Random(11)
    w, h = 90, 160
    rows = [[None] * w for _ in range(h)]
    bands = ["#060A1C", "#080D24", "#0B102C", "#0F1234", "#13143B", "#181541", "#1D1646"]
    for y in range(h):
        c = bands[min(len(bands) - 1, y * len(bands) // h)]
        for x in range(w):
            rows[y][x] = c
    for _ in range(70):
        x, y = rnd.randrange(w), rnd.randrange(h)
        rows[y][x] = rnd.choice(["#FFFFFF", "#FFFFFF", "#BBDEFB", "#FFF59D", "#9FA8DA"])
    for _ in range(6):
        x, y = rnd.randrange(2, w - 2), rnd.randrange(2, h - 2)
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            rows[y + dy][x + dx] = "#FFFFFF" if (dx, dy) == (0, 0) else "#90CAF9"
    # a small ringed planet low on the left
    cx, cy, r = 14, 128, 6
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                rows[y][x] = "#7E57C2" if (x - cx) + (y - cy) < 2 else "#5E35B1"
    for x in range(cx - 10, cx + 11):
        y = cy + (x - cx) // 4
        if 0 <= x < w and not ((x - cx) ** 2 + (y - cy) ** 2 < r * r and x > cx - 3):
            rows[y][x] = "#B39DDB"
    return rows


def _grass():
    """A mown lawn, 90 by 160, with a hedge round the edge and a few flowers."""
    rnd = random.Random(5)
    w, h = 90, 160
    rows = [[None] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            stripe = (y // 16) % 2
            rows[y][x] = "#5DAA3C" if stripe else "#66B444"
            if rnd.random() < 0.06:
                rows[y][x] = "#4E9A33" if stripe else "#59A83D"
    for y in range(h):
        for x in range(w):
            if x < 3 or y < 3 or x >= w - 3 or y >= h - 3:
                rows[y][x] = "#2E6B1F" if (x + y) % 3 else "#285E1B"
    for _ in range(14):
        x, y = rnd.randrange(1, w - 1), rnd.randrange(1, h - 1)
        if 3 <= x < w - 3 and 3 <= y < h - 3:
            continue
        rows[y][x] = rnd.choice(["#FFEB3B", "#F8BBD0", "#FFFFFF"])
    return rows


def _grid(art):
    """Pixel rows from art and its palette: a list of rows of colours or None."""
    text, palette = art
    lines = text.strip("\n").split("\n")
    width = max(len(line) for line in lines)
    rows = []
    for line in lines:
        line = line.ljust(width)
        rows.append([None if ch == " " else palette[ch] for ch in line])
    return rows


PICTURES = {
    "star-patrol": {"ship.png": lambda: _grid(SHIP), "alien.png": lambda: _grid(ALIEN),
                    "laser.png": lambda: _grid(LASER), "rock.png": lambda: _grid(ROCK),
                    "boom.png": lambda: _grid(BOOM), "stars.png": _stars},
    "garden-golf": {"grass.png": _grass, "hole.png": lambda: _grid(HOLE), "wall.png": lambda: _grid(WALL),
                    "pond.png": lambda: _grid(POND)},
    "task-planner": {"icon.png": lambda: _grid(ICON)},
}


def size(project, name):
    """A picture's width and height on the phone, in App Inventor's pixels."""
    rows = PICTURES[project][name]()
    return len(rows[0]) * SCALE, len(rows) * SCALE


def _png(rows):
    w, h = len(rows[0]) * SCALE, len(rows) * SCALE
    raw = bytearray()
    for row in rows:
        line = bytearray([0])
        for c in row:
            px = bytes([0, 0, 0, 0]) if c is None else bytes([int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16), 255])
            line += px * SCALE
        raw += bytes(line) * SCALE

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


# -------------------------------------------------------------------- sounds

RATE = 22050


def _sweep(seconds, f0, f1, volume=0.5, square=False):
    out, phase = [], 0.0
    n = int(seconds * RATE)
    for i in range(n):
        t = i / n
        f = f0 + (f1 - f0) * t
        phase += 2 * math.pi * f / RATE
        s = math.sin(phase)
        if square:
            s = 0.6 if s >= 0 else -0.6
        out.append(s * volume * (1 - t) ** 1.5)
    return out


def _noise(seconds, volume, smooth, seed):
    rnd = random.Random(seed)
    out, v = [], 0.0
    n = int(seconds * RATE)
    for i in range(n):
        t = i / n
        v += (rnd.uniform(-1, 1) - v) * smooth
        out.append(v * volume * (1 - t) ** 2)
    return out


def _bell(seconds, freq):
    n = int(seconds * RATE)
    return [0.4 * math.exp(-5 * i / n) * (math.sin(2 * math.pi * freq * i / RATE)
                                         + 0.4 * math.sin(2 * math.pi * 2 * freq * i / RATE)) for i in range(n)]


def _mix(*parts):
    n = max(len(p) for p in parts)
    return [sum(p[i] for p in parts if i < len(p)) for i in range(n)]


SOUNDS = {
    "star-patrol": {"laser.wav": lambda: _sweep(0.18, 1800, 300, 0.45, square=True),
                    "boom.wav": lambda: _mix(_noise(0.55, 1.6, 0.18, 3), _sweep(0.35, 140, 50, 0.5))},
    "garden-golf": {"plop.wav": lambda: _sweep(0.16, 700, 180, 0.7),
                    "splash.wav": lambda: _noise(0.45, 1.2, 0.6, 8)},
    "task-planner": {"ding.wav": lambda: _bell(0.5, 1320)},
}


def _wav(samples):
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, s)) * 32000)) for s in samples))
    return buf.getvalue()


# ---------------------------------------------------------------- the files

def files(project):
    """Every file a project needs, in the order its page lists them."""
    return sorted(PICTURES.get(project, {})) + sorted(SOUNDS.get(project, {}))


def url(project, name):
    return BASE + project + "/" + name


def zip_url(project):
    return BASE + project + "/" + project + "-media.zip"


def write(assets):
    """Save every picture and sound, and each project's zip, under assets."""
    for project in sorted(set(PICTURES) | set(SOUNDS)):
        folder = os.path.join(assets, "coding-club", "apps", project)
        os.makedirs(folder, exist_ok=True)
        data = {}
        for name, make in PICTURES.get(project, {}).items():
            data[name] = _png(make())
        for name, make in SOUNDS.get(project, {}).items():
            data[name] = _wav(make())
        for name, blob in data.items():
            with open(os.path.join(folder, name), "wb") as fh:
                fh.write(blob)
        with zipfile.ZipFile(os.path.join(folder, project + "-media.zip"), "w", zipfile.ZIP_DEFLATED) as z:
            for name in files(project):
                info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, data[name])
