# Zhongwen lesson covers — one template, two episodes, three formats each.
#   youtube 1280x720 | vertical 1080x1920 (TikTok + IG Reels; key content kept inside the middle 3:4) | grid 1080x1440 (center crop of vertical)
# Usage: python3 make_thumbs.py <output_dir>   (edit the EPS dict below to add an episode)
# Template: ONE emotional cat face + ONE aligned text group (tag / headline / hook bar / Chinese proof card).
import importlib.util
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("base", ROOT / "thumb_base.py"); base = importlib.util.module_from_spec(spec); spec.loader.exec_module(base)
IMPACT, HZ, AU, RB, f = base.IMPACT, base.HZ, base.AU, base.RB, base.f
EMOJI = '/System/Library/Fonts/Apple Color Emoji.ttc'

def hungry_cat(size=700):
    """Same mascot, but sparkly starry eyes, big smile, tongue out and a drool drop (EP02 mood)."""
    k = 2; im = Image.new('RGBA', (size * k, size * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    orange = (255, 158, 55, 255); light = (255, 205, 130, 255); ink = (76, 38, 22, 255)
    S = size / 360 * k
    def P(x, y): return (x * S / k * k / 1, y * S / k * k / 1)
    def ell(b, fill, outline=None, w=1): d.ellipse(tuple(v * S for v in b), fill=fill, outline=outline, width=int(w * S) if outline else 1)
    def line(pts, fill, w): d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(w * S), joint='curve')
    d.polygon([(45 * S, 132 * S), (66 * S, 24 * S), (142 * S, 94 * S)], fill=orange, outline=ink, width=int(8 * S / 2))
    d.polygon([(315 * S, 132 * S), (294 * S, 24 * S), (218 * S, 94 * S)], fill=orange, outline=ink, width=int(8 * S / 2))
    d.polygon([(72 * S, 104 * S), (80 * S, 55 * S), (116 * S, 91 * S)], fill=(255, 132, 145, 255))
    d.polygon([(288 * S, 104 * S), (280 * S, 55 * S), (244 * S, 91 * S)], fill=(255, 132, 145, 255))
    ell((28, 68, 332, 352), orange, ink, 5); ell((107, 240, 253, 342), light)
    for x in (145, 180, 215): line([(x, 76), (x, 115)], (217, 102, 29, 255), 7)
    for cx in (116, 244):                                   # big sparkly eyes looking at the food
        ell((cx - 40, 135, cx + 40, 235), (255, 255, 255, 255), ink, 4)
        ell((cx - 22, 160, cx + 22, 214), (90, 50, 25, 255)); ell((cx - 12, 168, cx + 2, 182), (255, 255, 255, 255)); ell((cx + 6, 194, cx + 14, 202), (255, 255, 255, 255))
    d.polygon([(168 * S, 235 * S), (192 * S, 235 * S), (180 * S, 251 * S)], fill=(255, 90, 120, 255))
    for s in (-1, 1):
        for dy in (-5, 12): line([(180 + s * 42, 249 + dy), (180 + s * 130, 240 + dy * 2)], ink, 3)
    d.chord([138 * S, 248 * S, 222 * S, 322 * S], 0, 180, fill=(110, 30, 40, 255), outline=ink, width=int(3 * S))   # open smile
    ell((168, 286, 214, 326), (255, 120, 140, 255), ink, 3)                                                       # tongue
    ell((214, 300, 232, 336), (120, 210, 255, 255), (30, 110, 190, 255), 2)                                       # drool
    return im.resize((size, size), Image.Resampling.LANCZOS)

def crop_cat(img):
    return img.crop(img.getchannel('A').getbbox())

def emoji(ch, size):
    ef = f(EMOJI, 160); im = Image.new('RGBA', (190, 190), (0, 0, 0, 0)); ImageDraw.Draw(im).text((95, 95), ch, font=ef, embedded_color=True, anchor='mm')
    return im.resize((size, size), Image.Resampling.LANCZOS)

def fit(d, text, font_path, max_w, start=400):
    s = start
    while s > 20 and d.textlength(text, font=f(font_path, s)) > max_w: s -= 4
    return s

def outlined(im, xy, text, size, fill, stroke=14, anchor='lt', glow=None, anchor_x=None):
    if glow:
        g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, text, font=f(IMPACT, size), fill=glow, anchor=anchor, stroke_width=stroke + 8, stroke_fill=glow)
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 7, xy[1] + 8), text, font=f(IMPACT, size), fill=(0, 0, 0, 200), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    ImageDraw.Draw(im).text(xy, text, font=f(IMPACT, size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))

def background(W, H, spot):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip((xx / W) * 0.55 + (yy / H) * 0.45, 0, 1)
    c0, c1 = np.array([200, 18, 38], np.float32), np.array([255, 150, 20], np.float32)
    arr = c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None]
    sx, sy, r = spot; arr = arr + np.exp(-(((xx - sx) / r) ** 2 + ((yy - sy) / r) ** 2))[..., None] * np.array([70, 70, 40], np.float32)
    v = 1 - 0.38 * np.clip(((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - H / 2) / (H / 2)) ** 2 * 0.7, 0, 1)
    return Image.fromarray(np.clip(arr * v[..., None], 0, 255).astype(np.uint8)).convert('RGBA')

EPS = {
    'ep01': dict(tag='FOR BEGINNERS', l1='CHINESE', l2='IS EASY?!', bar=[('3 SECRETS', 'y'), (' TEACHERS HIDE', 'w')],
                 hz='你好', py='nǐ hǎo', mean='= HELLO', cat='shock', food=None),
    'ep02': dict(tag='TRAVELING TO CHINA?', l1='ORDER FOOD', l2='IN CHINESE?!', bar=[('STOP POINTING', 'y'), (' AT THE MENU', 'w')],
                 hz='我要饺子', py='wǒ yào jiǎozi', mean='= I WANT DUMPLINGS', cat='hungry', food='🥟'),
}

def bar_draw(d, x, y, w, h, parts, size):
    d.rounded_rectangle((x, y, x + w, y + h), radius=18, fill=(15, 15, 22, 235), outline=(255, 255, 255, 255), width=4)
    cx = x + 22
    for txt, c in parts:
        d.text((cx, y + h / 2), txt, font=f(IMPACT, size), fill=(255, 230, 0, 255) if c == 'y' else (255, 255, 255, 255), anchor='lm'); cx += d.textlength(txt, font=f(IMPACT, size))

def proof_card(im, x, y, w, h, E, hz_size, py_size):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + w, y + h), radius=20, fill=(255, 255, 255, 245), outline=(0, 0, 0, 255), width=5)
    hs = fit(d, E['hz'], HZ, int(w * 0.5), hz_size)
    d.text((x + 24, y + h / 2), E['hz'], font=f(HZ, hs), fill=(20, 20, 30, 255), anchor='lm')
    tx = x + 24 + d.textlength(E['hz'], font=f(HZ, hs)) + 22
    ps = fit(d, E['py'], AU, x + w - tx - 18, py_size); d.text((tx, y + h * 0.34), E['py'], font=f(AU, ps), fill=(210, 30, 45, 255), anchor='lm')
    ms = fit(d, E['mean'], IMPACT, x + w - tx - 18, py_size); d.text((tx, y + h * 0.70), E['mean'], font=f(IMPACT, ms), fill=(20, 20, 30, 255), anchor='lm')

def cat_img(E, h):
    c = crop_cat(hungry_cat(700) if E['cat'] == 'hungry' else base.make_shocked_cat(700))
    return c.resize((int(c.width * h / c.height), h), Image.Resampling.LANCZOS)

def youtube(E):
    W, H = 1280, 720; X0 = 640
    im = background(W, H, (300, 380, 330)); d = ImageDraw.Draw(im)
    cat = cat_img(E, 600)
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((20, 80, 600, 700), fill=(255, 235, 150, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    im.alpha_composite(cat, (300 - cat.width // 2, 110))
    if E['food']: im.alpha_composite(emoji(E['food'], 250), (370, 450))
    tw = d.textlength(E['tag'], font=f(IMPACT, 38)) + 44
    d.rounded_rectangle((X0, 20, X0 + tw, 74), radius=16, fill=(255, 230, 0, 255), outline=(0, 0, 0, 255), width=5); d.text((X0 + tw / 2, 47), E['tag'], font=f(IMPACT, 38), fill=(20, 20, 20, 255), anchor='mm')
    mw = W - X0 - 36
    s1 = fit(d, E['l1'], IMPACT, mw); outlined(im, (X0, 104), E['l1'], s1, (255, 230, 0, 255), glow=(255, 120, 0, 200))
    y2 = 104 + int(s1 * 1.06); s2 = fit(d, E['l2'], IMPACT, mw, 300); outlined(im, (X0, y2), E['l2'], s2, (255, 255, 255, 255), stroke=13)
    y3 = y2 + int(s2 * 1.12) + 6; d = ImageDraw.Draw(im); bar_draw(d, X0, y3, mw, 70, E['bar'], 44)
    proof_card(im, X0, y3 + 92, mw - 90, 110, E, 78, 34)
    return im.convert('RGB')

def vertical(E):
    W, H = 1080, 1920                                   # key content stays inside y 240..1680 (middle 3:4 = grid crop)
    im = background(W, H, (540, 1250, 520)); d = ImageDraw.Draw(im)
    tw = d.textlength(E['tag'], font=f(IMPACT, 54)) + 70
    d.rounded_rectangle((W / 2 - tw / 2, 270, W / 2 + tw / 2, 350), radius=22, fill=(255, 230, 0, 255), outline=(0, 0, 0, 255), width=6); d.text((W / 2, 310), E['tag'], font=f(IMPACT, 54), fill=(20, 20, 20, 255), anchor='mm')
    mw = 980
    s1 = fit(d, E['l1'], IMPACT, mw); outlined(im, (W / 2, 376), E['l1'], s1, (255, 230, 0, 255), stroke=16, anchor='mt', glow=(255, 120, 0, 200))
    y2 = 376 + int(s1 * 1.04); s2 = fit(d, E['l2'], IMPACT, mw, 330); outlined(im, (W / 2, y2), E['l2'], s2, (255, 255, 255, 255), stroke=15, anchor='mt')
    ytop = y2 + int(s2 * 1.1) + 20                      # middle zone: cat (left) + proof card (right)
    cat = cat_img(E, 560)
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((0, ytop - 40, 560, ytop + 560), fill=(255, 235, 150, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
    im.alpha_composite(cat, (40, ytop + 10))
    if E['food']: im.alpha_composite(emoji(E['food'], 250), (360, ytop + 330))
    pw, ph = 450, 330; px, py_ = W - pw - 40, ytop + 60
    d = ImageDraw.Draw(im); d.rounded_rectangle((px, py_, px + pw, py_ + ph), radius=24, fill=(255, 255, 255, 245), outline=(0, 0, 0, 255), width=6)
    hs = fit(d, E['hz'], HZ, pw - 50, 170); d.text((px + pw / 2, py_ + 95), E['hz'], font=f(HZ, hs), fill=(20, 20, 30, 255), anchor='mm')
    ps = fit(d, E['py'], AU, pw - 50, 54); d.text((px + pw / 2, py_ + 200), E['py'], font=f(AU, ps), fill=(210, 30, 45, 255), anchor='mm')
    ms = fit(d, E['mean'], IMPACT, pw - 50, 60); d.text((px + pw / 2, py_ + 275), E['mean'], font=f(IMPACT, ms), fill=(20, 20, 30, 255), anchor='mm')
    bar_draw(d, 40, min(ytop + 610, 1590), W - 80, 84, E['bar'], 54)
    return im.convert('RGB')

def main():
    import sys
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'out'; out.mkdir(parents=True, exist_ok=True)
    for ep, E in EPS.items():
        yt = youtube(E); yt.save(out / f'{ep}_youtube_1280x720.png', optimize=True); yt.resize((360, 202), Image.Resampling.LANCZOS).save(out / f'{ep}_preview_360.png')
        v = vertical(E); v.save(out / f'{ep}_tiktok_reels_1080x1920.png', optimize=True)
        v.crop((0, 240, 1080, 1680)).save(out / f'{ep}_instagram_grid_1080x1440.png', optimize=True)
        print(ep, 'ok')

if __name__ == '__main__': main()
