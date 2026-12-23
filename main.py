"""Shiba barista with latte art; pure-stdlib PNG."""
import os, struct, zlib

W = 1024  # square entry image
px = bytearray(W * W * 3)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < W:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            setp(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry):
        for x in range(cx - rx, cx + rx):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                setp(x, y, c)

def tri(p1, p2, p3, c):
    xs = [p[0] for p in (p1, p2, p3)]; ys = [p[1] for p in (p1, p2, p3)]
    def sign(a, b, q):
        return (q[0] - b[0]) * (a[1] - b[1]) - (a[0] - b[0]) * (q[1] - b[1])
    for y in range(min(ys), max(ys)):
        for x in range(min(xs), max(xs)):
            d1, d2, d3 = sign(p1, p2, (x, y)), sign(p2, p3, (x, y)), sign(p3, p1, (x, y))
            if not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0)):
                setp(x, y, c)

rect(0, 0, W, W, (252, 240, 222))                 # cafe wall
rect(0, 760, W, W, (150, 96, 58))                 # counter
rect(90, 110, 390, 330, (255, 252, 244))          # menu board
for i, wd in enumerate((220, 170, 240, 140)):
    rect(125, 155 + i * 42, 125 + wd, 172 + i * 42, (120, 84, 52))
ellipse(512, 640, 230, 240, (222, 142, 66))       # shiba body
rect(382, 560, 642, 880, (64, 110, 96))           # apron
ellipse(512, 700, 90, 110, (255, 246, 230))
tri((330, 300), (375, 130), (480, 265), (222, 142, 66))   # ears
tri((545, 265), (650, 130), (695, 300), (222, 142, 66))
tri((365, 275), (385, 185), (440, 255), (250, 200, 180))
tri((585, 255), (640, 185), (660, 275), (250, 200, 180))
ellipse(512, 410, 215, 190, (232, 156, 76))       # head
ellipse(512, 500, 130, 85, (255, 240, 218))       # muzzle
for cx in (430, 594):                              # eyes + brows
    ellipse(cx, 385, 26, 34, (35, 28, 24))
    ellipse(cx - 8, 372, 8, 10, (255, 255, 255))
    ellipse(cx, 322, 34, 14, (255, 240, 218))
ellipse(512, 478, 34, 24, (35, 28, 24))           # nose
rect(505, 500, 519, 528, (120, 80, 55))
ellipse(735, 800, 150, 95, (255, 255, 255))       # cup
ellipse(735, 762, 138, 52, (176, 116, 66))        # latte surface
ellipse(735, 762, 70, 30, (250, 236, 210))        # latte art heart-ish
tri((700, 748), (770, 748), (735, 792), (250, 236, 210))
ellipse(660, 690, 55, 42, (232, 156, 76))         # paw on cup
ellipse(300, 830, 80, 55, (255, 255, 255))        # milk pitcher
rect(255, 760, 345, 790, (210, 210, 215))
for cx in (700, 770):                              # steam
    ellipse(cx, 640, 16, 55, (235, 228, 218))
    ellipse(cx + 18, 575, 13, 45, (240, 234, 224))

raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(W))
def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as f:
    f.write(png)
os.chmod("/output/entry.png", 0o644)
