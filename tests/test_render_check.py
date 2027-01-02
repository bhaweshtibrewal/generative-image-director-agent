"""render_check.py on small pictures written here, with every PNG filter and colour type it promises to read."""
import contextlib
import importlib.util
import io
import pathlib
import random
import struct
import tempfile
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rc = load("render_check", ROOT / "skills/generative-image-director-agent/scripts/render_check.py")
samples = load("make_samples", ROOT / "examples/make_samples.py")


def write(path, w, h, paint, kind=2, how=0, depth=8, extra=b""):
    parts = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[kind]
    wide, last, raw = parts * depth // 8, bytearray(w * parts * depth // 8), b""
    for y in range(h):
        line = bytearray()
        for x in range(w):
            for v in paint(x, y)[:parts]:
                line += bytes([v]) if depth == 8 else bytes([v, v])
        out = bytearray()
        for i, v in enumerate(line):
            a = line[i - wide] if i >= wide else 0
            b, c = last[i], last[i - wide] if i >= wide else 0
            p = a + b - c
            paeth = min((abs(p - a), 0, a), (abs(p - b), 1, b), (abs(p - c), 2, c))[2]
            out.append((v - (0, a, b, (a + b) >> 1, paeth)[how]) & 255)
        raw += bytes([how]) + out
        last = line

    def chunk(name, body):
        return struct.pack(">I", len(body)) + name + body + struct.pack(">I", zlib.crc32(name + body))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, depth, kind, 0, 0, 0)) + extra +
                     chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
    return str(path)


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = rc.main(list(args))
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue() + err.getvalue()


def scene(x, y):
    return ((40, 60, 90) if 60 <= x < 90 and 20 <= y < 60 else (250, 240, 230)) + (255,)


def test_every_filter_and_depth_reads_the_same():
    with tempfile.TemporaryDirectory() as d:
        want = None
        for how in range(5):
            for depth in (8, 16):
                for kind in (2, 6):
                    got = rc.read_png(write(pathlib.Path(d, "a.png"), 100, 80, scene, kind, how, depth))
                    want = want or got[2]
                    assert got[2] == want and got[:2] == (100, 80), (how, depth, kind)
        grey = rc.read_png(write(pathlib.Path(d, "g.png"), 9, 9, lambda x, y: (77, 0), 0, 4))
        assert grey[2][3][3] == (77, 77, 77, 255)


def test_noise_of_a_real_picture_is_not_an_object():
    rnd = random.Random(4)
    with tempfile.TemporaryDirectory() as d:
        p = write(pathlib.Path(d, "n.png"), 200, 120, lambda x, y: tuple(max(0, min(255, 250 + rnd.randint(-5, 5))) for _ in range(3)), 2, 1)
        code, text = run(p, "--text", "left", "--wall", "#FFFFFF")
    assert code == 0 and "0 FAIL" in text, text


def test_text_half_wall_and_crops():
    with tempfile.TemporaryDirectory() as d:
        p = write(pathlib.Path(d, "s.png"), 100, 80, scene)
        code, text = run(p, "--text", "right", "--wall", "#FFFFFF", "--sizes", "50x25,20x80")
        assert code == 1 and "the right half is not empty" in text and "more yellow" in text and "20x80: cuts" in text, text
        code, text = run(p, "--text", "left", "--wall", "#FAF0E6", "--sizes", "50x40")
        assert code == 0 and "crop 100x80 from x=0, y=0. 60% is left" in text, text
        code, text = run(p, "--sizes", "500x400")
        assert code == 1 and "blown up 5.0 times" in text, text


def test_cutout():
    with tempfile.TemporaryDirectory() as d:
        ring = write(pathlib.Path(d, "t.png"), 60, 60, lambda x, y: (200, 0, 0, 255 if 20 < x < 40 and 20 < y < 40 else 0), 6)
        assert run(ring, "--cutout")[0] == 0
        solid = write(pathlib.Path(d, "s.png"), 60, 60, lambda x, y: (255, 255, 255))
        code, text = run(solid, "--cutout")
        assert code == 1 and "solid" in text
        samples.png(pathlib.Path(d, "c.png"), 600, 600, samples.squares)
        code, text = run(str(pathlib.Path(d, "c.png")), "--cutout")
        assert code == 1 and "checkerboard" in text


def test_busy_background_is_not_checked_and_not_ok():
    rnd = random.Random(1)
    with tempfile.TemporaryDirectory() as d:
        p = write(pathlib.Path(d, "b.png"), 80, 80, lambda x, y: tuple(rnd.randint(0, 255) for _ in range(3)))
        code, text = run(p, "--sizes", "40x40")
    assert code == 1 and "NOT CHECKED" in text and "0 ok" in text, (code, text)  # was exit 0: read as all clear


def test_nothing_measured_is_exit_2():
    with tempfile.TemporaryDirectory() as d:
        ok = write(pathlib.Path(d, "ok.png"), 20, 20, lambda x, y: (255, 255, 255))
        jpg, empty, cut = (pathlib.Path(d, n) for n in ("photo.png", "empty.png", "cut.png"))
        jpg.write_bytes(b"\xff\xd8\xff\xe0rest")
        empty.write_bytes(b"")
        cut.write_bytes(pathlib.Path(ok).read_bytes()[:60])
        assert run(ok)[0] == 2
        for bad in (jpg, empty, cut, pathlib.Path(d, "gone.png")):
            code, text = run(str(bad), "--text", "left")
            assert code == 2 and "NOT MEASURED" in text and "0 of 1" in text, (bad, text)
        assert "JPEG" in run(str(jpg), "--text", "left")[1]
        assert run(ok, str(jpg), "--text", "left")[0] == 2  # one of two unread is never fine
        assert run(ok, "--wall", "offwhite")[0] == 2 and run(ok, "--sizes", "1,200x628")[0] == 2


def test_contrast_as_in_the_standard():
    assert round(rc.contrast((0, 0, 0), (255, 255, 255)), 1) == 21.0
    assert round(rc.contrast((119, 119, 119), (255, 255, 255)), 2) == 4.48
