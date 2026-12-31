#!/usr/bin/env python3
"""Draw three simple sample pictures (flat shapes, no image model) to try render_check.py on. Usage: make_samples.py [folder]"""
import pathlib
import struct
import sys
import zlib


def png(path, w, h, paint):
    raw = b"".join(b"\0" + b"".join(bytes(paint(x, y)) for x in range(w)) for y in range(h))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) +
                     chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def person(x, y, cx):
    if (x - cx) ** 2 + (y - 330) ** 2 < 110 ** 2:
        return 196, 150, 120
    if abs(x - cx) < 190 and y > 450 + (x - cx) ** 2 // 260:
        return 38, 70, 110
    return None


def first(x, y):  # peach wall, a plant that reaches into the text half
    if (x - 560) ** 2 / 170 ** 2 + (y - 760) ** 2 / 260 ** 2 < 1:
        return 60, 120, 70
    return person(x, y, 1130) or (250, 228, 210)


def second(x, y):
    return person(x, y, 1130) or (253, 253, 252)


def squares(x, y):
    if (x - 300) ** 2 + (y - 300) ** 2 < 170 ** 2:
        return 180, 60, 50
    return (255, 255, 255) if (x // 20 + y // 20) % 2 else (204, 204, 204)


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    if not out.is_dir():
        sys.exit(f"make_samples: no folder {out}")
    for name, w, h, paint in (("banner-first.png", 1536, 1024, first), ("banner-second.png", 1536, 1024, second), ("mug-cutout.png", 600, 600, squares)):
        png(out / name, w, h, paint)
        print(out / name)
