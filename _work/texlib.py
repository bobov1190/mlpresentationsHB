"""Colored math formulas (LaTeX-like) rendered with matplotlib mathtext, drawn into the reportlab canvas."""
import os, hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.transforms import IdentityTransform
from matplotlib.lines import Line2D
from PIL import Image

matplotlib.rcParams["mathtext.fontset"] = "cm"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "texcache")
os.makedirs(CACHE, exist_ok=True)
DPI = 260
ID = IdentityTransform()
_mf = plt.figure(figsize=(40, 8), dpi=DPI)
_rend = _mf.canvas.get_renderer()


def hexc(c):
    if isinstance(c, str):
        return c
    return "#" + c.hexval()[2:]


def _txt(fig, arts, s, x, y, fs, col, va="baseline"):
    t = fig.text(x, y, "$" + s + "$", fontsize=fs, color=hexc(col), transform=ID, va=va, ha="left")
    arts.append(t)
    bb = t.get_window_extent(renderer=_rend)
    return bb.width


def _draw(fig, arts, parts, x, y, fs):
    """draw parts starting at pixel x, baseline y. returns width in px"""
    em = fs * DPI / 72.0
    x0 = x
    for p in parts:
        gap = 0.10
        if p[0] == "frac":
            num, den = p[1], p[2]
            drop = p[3] if len(p) > 3 else 1.08
            wn, wd = _measure(num, fs), _measure(den, fs)
            w = max(wn, wd) + 0.35 * em
            bar = y + 0.27 * em
            _draw(fig, arts, num, x + (w - wn) / 2, bar + 0.32 * em, fs)
            _draw(fig, arts, den, x + (w - wd) / 2, bar - drop * em, fs)
            col = p[4] if len(p) > 4 else "#222222"
            ln = Line2D([x + 0.04 * em, x + w - 0.04 * em], [bar, bar], transform=ID, color=hexc(col), lw=max(0.6, fs * 0.055))
            fig.add_artist(ln); arts.append(ln)
            x += w
        elif p[0] == "paren":
            ch, col, sc = p[1], p[2], p[3]
            w = _txt(fig, arts, "\\mathrm{" + ch + "}" if False else ch, x, y + 0.27 * em, fs * sc, col, va="center")
            x += w
            gap = 0.04
        else:
            s, col = p[0], p[1]
            if len(p) > 2:
                gap = p[2]
            x += _txt(fig, arts, s, x, y, fs, col)
        x += gap * em
    return x - x0


def _measure(parts, fs):
    arts = []
    w = _draw(_mf, arts, parts, 0, 0, fs)
    for a in arts:
        a.remove()
    return w


def render(parts, fs):
    key = hashlib.md5(repr((parts, fs, DPI)).encode("utf-8")).hexdigest()[:16]
    path = os.path.join(CACHE, key + ".png")
    if not os.path.exists(path):
        em = fs * DPI / 72.0
        w = _measure(parts, fs) + 6 * em
        h = 8 * em
        fig = plt.figure(figsize=(w / DPI, h / DPI), dpi=DPI)
        fig.patch.set_alpha(0)
        arts = []
        _draw(fig, arts, parts, 3 * em, 4 * em, fs)
        tmp = path + ".tmp.png"
        fig.savefig(tmp, dpi=DPI, transparent=True)
        plt.close(fig)
        im = Image.open(tmp).convert("RGBA")
        bb = im.getchannel("A").getbbox()
        pad = int(0.08 * em)
        bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.width, bb[2] + pad), min(im.height, bb[3] + pad))
        im.crop(bb).save(path)
        os.remove(tmp)
    im = Image.open(path)
    return path, im.width * 72.0 / DPI, im.height * 72.0 / DPI


def tex(canvas, H, cx, cy, parts, size=24, al="c"):
    """cx, cy in slide coords (top-left origin, 540 high); al: c / l / r on x"""
    path, w, h = render(parts, size)
    x = cx - w / 2 if al == "c" else (cx if al == "l" else cx - w)
    canvas.drawImage(path, x, H - cy - h / 2, w, h, mask="auto")
    return w, h
