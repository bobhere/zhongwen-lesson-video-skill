# EP01 — Zero to Chinese: verbs never change, characters are pictures, four tones, quiz, 5 words, recap.
# See ep02-order-food/episode.py header for helper notes.
def s1b(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 150, "English verbs shape-shift:", 54, INK))
    forms = [("I", "eat"), ("he", "eats"), ("she", "ate"), ("we have", "eaten")]
    for k, (p, v) in enumerate(forms):
        y = 270 + k * 100
        def f(d, p=p, v=v, y=y):
            mt(d, 560, y, p, 64, INK, "r"); mt(d, 590, y, v, 78, RED, "l")
            d.line([(1000, y - 24), (1048, y + 24)], fill=RED, width=10); d.line([(1000, y + 24), (1048, y - 24)], fill=RED, width=10)
        c.add(lt, B.st[k], f)
    c.add(lt, B.st[3] + 1.1, lambda d: mt(d, CW // 2, 690, "4 forms = 4 things to memorize", 52, RED))
def s1c(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 150, "In Chinese...", 60, INK))
    def f(d):
        hz(d, 480, 440, "吃", 380, INK); py(d, 960, 380, "chī", 140, BLUE, "lm"); mt(d, 960, 530, "to eat", 80, INK, "l")
    if lt >= B.st[1]:
        e = back((lt - B.st[1]) / 0.45); c.put(f, alpha=min(1, e * 1.5), dy=int((1 - min(1, e)) * 40))
    def chk(d):
        d.ellipse([1200, 180, 1340, 320], outline=GREEN, width=14); d.line([(1235, 250), (1262, 282), (1310, 214)], fill=GREEN, width=16)
    c.add(lt, B.st[2], chk, 0.4, 0)
    c.add(lt, B.st[2] + 0.2, lambda d: mt(d, CW // 2, 690, "ONE form. Forever.", 60, GREEN), 0.4)
def s1d(c, lt, B):
    rows = [("我", "吃", "wǒ chī", "I eat"), ("他", "吃", "tā chī", "he eats"), ("我们", "吃", "wǒmen chī", "we eat")]
    for k, (a, b, p, m) in enumerate(rows):
        y = 190 + k * 170
        def f(d, a=a, b=b, p=p, m=m, y=y):
            rr(d, [60, y - 72, CW - 60, y + 72], 28, fill=(255, 255, 255), outline=(228, 216, 186), width=3)
            x = 140; ff = F(HZ, 120)
            d.text((x, y), a, font=ff, fill=INK, anchor="lm"); x += d.textlength(a, font=ff)
            d.text((x, y), b, font=ff, fill=RED, anchor="lm")
            py(d, 620, y, p, 68, BLUE, "lm"); mt(d, 1010, y, "=  " + m, 68, INK, "l")
        c.add(lt, B.st[k], f)
    def ban(d):
        rr(d, [250, 640, CW - 250, 740], 50, fill=GREEN); mt(d, CW // 2, 692, "SAME WORD.  ZERO CHANGES.", 56, "white")
    c.add(lt, B.st[3], ban, 0.4)
def s2b(c, lt, B):
    xs = [250, 710, 1170]; names = ["person", "mountain", "fire"]; pins = ["rén", "shān", "huǒ"]; chars = ["人", "山", "火"]
    pics = [pic_person, pic_mountain, pic_fire]
    for k in range(3):
        a0, z0 = B.st[2 * k], B.st[2 * k + 1]
        x = xs[k]
        c.add(lt, 0, lambda d, x=x: rr(d, [x - 200, 120, x + 200, 640], 36, fill=(255, 255, 255), outline=(228, 216, 186), width=3), 0.001, 0)
        if lt >= a0:
            e = ease((lt - a0) / 0.4); fade = 1 - ease((lt - z0) / 0.5) if lt >= z0 else 1
            c.put(lambda d, k=k, x=x: pics[k](d, x, 330, 300), alpha=e * fade, dy=int((1 - e) * 20))
            c.put(lambda d, k=k, x=x: mt(d, x, 580, names[k], 60, INK), alpha=e)
        if lt >= z0:
            e = back((lt - z0) / 0.5)
            c.put(lambda d, k=k, x=x: (hz(d, x, 330, chars[k], 300, INK), py(d, x, 500, pins[k], 80, BLUE)), alpha=min(1, e * 1.6), dy=int((1 - min(1, e)) * 30))
def s2d(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 125, "Characters snap together like Lego", 54, INK))
    rows = [("日", "月", "明", "míng", "bright", BLUE), ("女", "子", "好", "hǎo", "good", RED), ("木", "木", "林", "lín", "woods", GREEN)]
    for k, (a, b, r, p, m, col) in enumerate(rows):
        y = 255 + k * 192; s = 1 + 3 * k
        def parts(d, a=a, b=b, y=y):
            for x, ch in ((240, a), (470, b)):
                rr(d, [x - 80, y - 80, x + 80, y + 80], 22, fill=(255, 255, 255), outline=(220, 205, 170), width=4); hz(d, x, y, ch, 120, INK)
            mt(d, 355, y, "+", 80, GREY); mt(d, 585, y, "=", 80, GREY)
        def res(d, r=r, y=y, col=col):
            rr(d, [680, y - 95, 870, y + 95], 26, fill=(255, 248, 220), outline=col, width=8); hz(d, 775, y, r, 150, col)
        def mean(d, p=p, m=m, y=y, col=col):
            mt(d, 930, y - 24, m, 70, col, "l"); py(d, 930, y + 42, p, 50, GREY, "lm")
        c.add(lt, B.st[s], parts);
        if lt >= B.st[s + 1]:
            e = back((lt - B.st[s + 1]) / 0.4); c.put(res, alpha=min(1, e * 1.4), dy=int((1 - min(1, e)) * 30))
        c.add(lt, B.st[s + 2], mean)
TONES = [[(0, .2), (1, .2)], [(0, .75), (1, .2)], [(0, .45), (.35, .9), (1, .3)], [(0, .1), (1, .9)]]
TCOL = [RED, GREEN, BLUE, ORANGE]
def poly_point(pts, u):
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg); tgt = u * L
    for i, s in enumerate(seg):
        if tgt <= s or i == len(seg) - 1:
            f = 0 if s == 0 else min(1, tgt / s); return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
        tgt -= s
def s3b(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 130, "ma  ma  ma  ma  =  4 different words!", 54, INK))
    xs = [190, 520, 850, 1180]; chars = ["妈", "麻", "马", "骂"]; pins = ["mā", "má", "mǎ", "mà"]; means = ["mom", "hemp", "horse", "to scold"]
    for k in range(4):
        x = xs[k]; z0 = B.st[1 + 2 * k]; e0 = B.st[2 + 2 * k]; dz = D[B.clips[1 + 2 * k]]
        act = lt >= z0
        def box(d, k=k, x=x, act=act):
            rr(d, [x - 150, 190, x + 150, 740], 30, fill=(255, 255, 255), outline=TCOL[k] if act else (225, 215, 190), width=6 if act else 3)
            gx0, gy0, gw, gh = x - 110, 215, 220, 160
            d.rectangle([gx0, gy0, gx0 + gw, gy0 + gh], outline=(230, 222, 200), width=2)
            for q in (0.25, 0.5, 0.75): d.line([(gx0, gy0 + gh * q), (gx0 + gw, gy0 + gh * q)], fill=(238, 232, 214), width=2)
            pts = [(gx0 + u * gw, gy0 + v * gh) for u, v in TONES[k]]
            d.line(pts, fill=TCOL[k] if act else (205, 200, 215), width=10, joint="curve")
        c.add(lt, 0, box, 0.001, 0)
        if act:
            u = min(1, (lt - z0) / max(0.3, dz)); px, pyy = poly_point(TONES[k], u)
            gx0, gy0, gw, gh = x - 110, 215, 220, 160
            c.put(lambda d, px=px, pyy=pyy, k=k, gx0=gx0, gy0=gy0, gw=gw, gh=gh: d.ellipse([gx0 + px * gw - 16, gy0 + pyy * gh - 16, gx0 + px * gw + 16, gy0 + pyy * gh + 16], fill=TCOL[k], outline="white", width=4))
            c.add(lt, z0, lambda d, k=k, x=x: (hz(d, x, 470, chars[k], 150, INK), py(d, x, 590, pins[k], 80, TCOL[k])), 0.3, 12)
        if lt >= e0: c.add(lt, e0, lambda d, k=k, x=x: mt(d, x, 680, means[k], 54, INK), 0.3, 10)
def s3d(c, lt, B):
    def f(d):
        hz(d, 420, 290, "妈", 280, RED); mt(d, 700, 290, "≠", 150, GREY); hz(d, 980, 290, "马", 280, BLUE)
        mt(d, 420, 480, "mom", 66, RED); mt(d, 980, 480, "horse", 66, BLUE)
    c.add(lt, 0.1, f, 0.4)
    c.add(lt, B.st[0] + 1.6, lambda d: (rr(d, [160, 560, CW - 160, 690], 40, fill=(255, 238, 215), outline=ORANGE, width=5), mt(d, CW // 2, 625, "Tone mistakes = the #1 beginner oops!", 56, INK)), 0.4)

def o1(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 130, "Today's cheat sheet", 62, INK))
    ws = [("你好", "nǐ hǎo", "hello"), ("谢谢", "xièxie", "thank you"), ("对不起", "duìbuqǐ", "sorry"), ("再见", "zàijiàn", "goodbye"), ("我爱你", "wǒ ài nǐ", "I love you")]
    for k, (h, p, m) in enumerate(ws):
        y = 240 + k * 100
        def f(d, h=h, p=p, m=m, y=y):
            rr(d, [50, y - 42, 760, y + 42], 22, fill=(255, 255, 255), outline=(228, 216, 186), width=3)
            hz(d, 80, y, h, 56, INK, "lm"); py(d, 330, y, p, 38, BLUE, "lm"); mt(d, 560, y, m, 38, RED, "l")
        c.add(lt, 0.5 + k * 0.4, f, 0.3, 14)
    sec = ["1   Verbs never change", "2   Characters are pictures", "3   Four tones change meaning"]
    for k, s in enumerate(sec):
        y = 290 + k * 130
        c.add(lt, 2.8 + k * 0.5, lambda d, s=s, y=y: (rr(d, [800, y - 50, CW - 40, y + 50], 26, fill=(255, 238, 215), outline=ORANGE, width=3), mt(d, 830, y, s, 40, INK, "l")), 0.3, 14)


# ----- build beats -----
splash_sfx = lambda B: [(0.05, "boom")]
S1 = dict(sect=0, tag="SECRET 1  |  VERBS"); S2 = dict(sect=1, tag="SECRET 2  |  PICTURES"); S3 = dict(sect=2, tag="SECRET 3  |  TONES")
QT = dict(sect=3); WT = dict(sect=4, tag="YOUR FIRST WORDS")
beat("wall", ["h1"], draw_h1, sfx=lambda B: [(0.12, "boom")], minlen=3.0, hook=True)
beat("wall", ["h2"], draw_h2, minlen=4.2, hook=True, mood="happy")
beat("wall", ["h3"], draw_h3, tail=3.5, post=cd_post, sfx=lambda B: [(B.cd0 + i, "tick") for i in range(3)], hook=True)
beat("wall", ["s1a"], make_splash("1", "Verbs never change", "No he / she / they endings. Ever."), sfx=splash_sfx, minlen=3.0)
beat("paper", ["s1b1", "s1b2", "s1b3", "s1b4"], s1b, mood="think", pad=1.9, **S1)
beat("paper", ["s1c1", "s1c2", "s1c3"], s1c, mood="happy", **S1)
beat("paper", ["s1d1", "s1d2", "s1d3", "s1d4"], s1d, mood="happy", **S1)
beat("wall", ["s2a"], make_splash("2", "Characters are pictures", "Every character tells a tiny story."), sfx=splash_sfx, minlen=3.0)
beat("paper", ["s2b1", "s2b2", "s2b3", "s2b4", "s2b5", "s2b6"], s2b, mood="happy", gap=0.3, **S2)
beat("paper", ["s2c", "s2d1", "s2d2", "s2d3", "s2d4", "s2d5", "s2d6", "s2d7", "s2d8", "s2d9"], s2d, mood="happy", **S2)
beat("wall", ["s3a"], make_splash("3", "The four tones", "The only tricky part. Here's the trick."), sfx=splash_sfx, minlen=3.2)
beat("paper", ["s3b"] + [f"s3c{i}" for i in range(1, 9)], s3b, mood="think", gap=0.28, **S3)
beat("paper", ["s3d"], s3d, mood="think", pad=1.2, minlen=4.0, **S3)
beat("wall", ["q0"], make_splash("?", "Pop quiz!", "3 seconds each. Shout your answer!"), sfx=splash_sfx, minlen=3.4)
for n, (qa, qb, qc, args) in enumerate([
    ("q1a", "q1b", "q1c", ("Which one means horse?", "妈", "马", "B", "horse  |  dipping tone", "mǎ")),
    ("q2a", "q2b", "q2c", ("Woman + child makes...?", "好", "林", "A", "good", "hǎo")),
    ("q3a", "q3b", "q3c", ("How do you say: we eat?", "我吃", "我们吃", "B", "we eat", "wǒmen chī"))], 1):
    beat("paper", [qa, qb, qc], make_quiz(n, *args), mood="think", gaps={1: 3.6}, post=cd_post, sfx=cd_sfx, tag=f"QUIZ  |  Q{n} / 3", **QT)
beat("wall", ["w0"], make_splash("5", "Words you can use today", "Say them out loud with me."), sfx=splash_sfx, minlen=3.4)
for i, (a, b, c_, h, p, m) in enumerate([("w1a", "w1b", "w1c", "你好", "nǐ hǎo", "hello"), ("w2a", "w2b", "w2c", "谢谢", "xièxie", "thank you"),
        ("w3a", "w3b", "w3c", "对不起", "duìbuqǐ", "sorry"), ("w4a", "w4b", "w4c", "再见", "zàijiàn", "goodbye"), ("w5a", "w5b", "w5c", "我爱你", "wǒ ài nǐ", "I love you")], 1):
    beat("paper", [a, b, c_], make_word(i, h, p, m), mood="happy", gaps={2: 1.6}, **WT)
beat("paper", ["r1"], o1, mood="happy", pad=1.3, minlen=5.6, sect=5, tag="RECAP")
APP_SECT = 6
beat("custom", ["a1", "a2a", "a2b", "a2c", "a2d", "a2e"], None, render=lambda B, lt: render_appshow(B, lt), sect=APP_SECT, gap=0.3, pad=1.0)
beat("custom", ["a3a", "a3b", "a3c"], None, render=lambda B, lt: render_search(B, lt), sect=APP_SECT, gap=0.35, pad=1.6)
beat("wall", ["o1", "o2", "o3", "o4", "o5"], None, endcard=True, minlen=10.0, sfx=lambda B: [(0.05, "boom")], gap=0.3, pad=1.2)

