# EP02 — Order food in Chinese.  Scene functions draw on a Card (1420x770, card-local coords).
# Helpers from engine: mt (mixed EN/中文 text), hz (汉字), py (pinyin), rr (rounded rect), emo (emoji),
# c.add(lt, t0, fn) fade-in, rise(c, lt, t0, fn) pop-in, B.st[k] = start time of clip k in this beat.
# Beat list order: hook (h1,h2,h3) -> sections -> quiz -> say-it drill -> app (a1-a3) -> outro (o1-o5).
def e1b(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 150, "One magic pattern for ordering food", 54, INK))
    rise(c, lt, B.st[1], lambda d: (hz(d, CW // 2 - 40, 400, "我要", 330, INK), py(d, CW // 2 - 40, 620, "wǒ yào", 100, BLUE)))
    c.add(lt, B.st[2], lambda d: mt(d, CW // 2, 720, "=  I want  +  [ food ]", 64, RED))
def e1c(c, lt, B):
    foods = [("🥟", "饺子", "jiǎozi", "dumplings"), ("🍜", "面条", "miàntiáo", "noodles"), ("🍵", "茶", "chá", "tea")]
    for k, (e, h, p, m) in enumerate(foods):
        y = 170 + k * 190
        c.add(lt, B.st[2 * k], lambda d, e=e, y=y: (rr(d, [50, y - 82, CW - 50, y + 82], 30, fill=(255, 255, 255), outline=(228, 216, 186), width=3), emo(d, 140, y, e, 110)), 0.3, 12)
        def f(d, h=h, p=p, m=m, y=y):
            ff = F(HZ, 112); x = 260
            d.text((x, y), "我要", font=ff, fill=RED, anchor="lm"); x += d.textlength("我要", font=ff)
            d.text((x, y), h, font=ff, fill=INK, anchor="lm")
            py(d, 840, y - 30, "wǒ yào " + p, 56, BLUE, "lm"); mt(d, 840, y + 36, "I want " + m, 50, RED, "l")
        c.add(lt, B.st[2 * k + 1], f, 0.3, 12)
def e2b(c, lt, B):
    xs = [250, 710, 1170]; names = ["one", "two", "three"]; pins = ["yī", "èr", "sān"]; chars = ["一", "二", "三"]
    def bars(d, n, x):
        for i in range(n):
            yy = 330 + (i - (n - 1) / 2) * 80
            rr(d, [x - 110, yy - 20, x + 110, yy + 20], 20, fill=BLUE)
    for k in range(3):
        a0, z0 = B.st[2 * k], B.st[2 * k + 1]; x = xs[k]
        c.add(lt, 0, lambda d, x=x: rr(d, [x - 200, 120, x + 200, 640], 36, fill=(255, 255, 255), outline=(228, 216, 186), width=3), 0.001, 0)
        if lt >= a0:
            e = ease((lt - a0) / 0.4); fade = 1 - ease((lt - z0) / 0.5) if lt >= z0 else 1
            c.put(lambda d, k=k, x=x: bars(d, k + 1, x), alpha=e * fade, dy=int((1 - e) * 20))
            c.put(lambda d, k=k, x=x: mt(d, x, 580, names[k], 60, INK), alpha=e)
        if lt >= z0:
            e = back((lt - z0) / 0.5)
            c.put(lambda d, k=k, x=x: (hz(d, x, 330, chars[k], 300, INK), py(d, x, 500, pins[k], 80, BLUE)), alpha=min(1, e * 1.6), dy=int((1 - min(1, e)) * 30))
def e2c(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 150, "Ordering two of something?", 58, INK))
    c.add(lt, 0.3, lambda d: (hz(d, 300, 400, "二", 150, GREY), py(d, 300, 520, "èr", 56, GREY), d.line([(210, 320), (390, 480)], fill=RED, width=10), d.line([(210, 480), (390, 320)], fill=RED, width=10)))
    rise(c, lt, B.st[1], lambda d: (hz(d, 800, 400, "两", 330, INK), py(d, 1130, 360, "liǎng", 110, BLUE, "lm"), mt(d, 1130, 490, "= two", 70, RED, "l")))
    c.add(lt, B.st[1] + 0.8, lambda d: (rr(d, [200, 640, CW - 200, 740], 44, fill=(255, 238, 215), outline=ORANGE, width=4), mt(d, CW // 2, 690, "For ordering, say 两 liǎng", 54, INK)), 0.4)
def e2d(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 130, "Build it block by block", 56, INK))
    blocks = [("我要", "wǒ yào", "I want", RED, 300), ("两", "liǎng", "two", ORANGE, 190), ("个", "gè", "piece", GREEN, 190), ("饺子", "jiǎozi", "dumplings", BLUE, 300)]
    gap = 40; total = sum(b[4] for b in blocks) + gap * 3; x = (CW - total) / 2; whole = lt >= B.st[6]
    glow = 0.5 + 0.5 * math.sin((lt - B.st[6]) * 8) if whole else 0
    for k, (h, p, m, col, w) in enumerate(blocks):
        x0 = x; x += w + gap
        def f(d, h=h, p=p, m=m, col=col, w=w, x0=x0, k=k):
            rr(d, [x0, 230, x0 + w, 470], 34, fill=(255, 248, 220) if whole else (255, 255, 255), outline=col, width=12 if whole else 7)
            hz(d, x0 + w / 2, 350, h, 130 if len(h) < 2 else 120, col)
            py(d, x0 + w / 2, 520, p, 46, BLUE); mt(d, x0 + w / 2, 580, m, 44, INK)
            if k == 3: emo(d, x0 + w / 2, 190, "🥟", 90)
        rise(c, lt, B.st[1 + k], f, 0.45)
    if whole: c.add(lt, B.st[6], lambda d: (rr(d, [250, 640, CW - 250, 740], 50, fill=GREEN), mt(d, CW // 2, 692, "我要两个饺子  =  I want two dumplings!", 52, "white")), 0.4)
def e3b(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 150, "Many Chinese dishes are hot...", 56, INK))
    c.add(lt, B.st[0] + 0.3, lambda d: emo(d, 1040, 400, "🌶️", 230), 0.5, 20)
    rise(c, lt, B.st[1], lambda d: (hz(d, 480, 400, "辣", 360, RED), py(d, 480, 620, "là", 100, BLUE), mt(d, 480, 720, "spicy", 64, INK)))
def e3c(c, lt, B):
    c.add(lt, 0, lambda d: mt(d, CW // 2, 150, "Swap one word...", 58, INK))
    if lt < B.st[1]: c.add(lt, 0.3, lambda d: (hz(d, CW // 2, 400, "我要", 300, GREY), py(d, CW // 2, 600, "wǒ yào  =  I want", 70, GREY)))
    elif lt < B.st[3]: rise(c, lt, B.st[1], lambda d: (hz(d, CW // 2, 400, "不要", 300, RED), py(d, CW // 2, 600, "bú yào", 100, BLUE), mt(d, CW // 2, 710, "=  don't want", 64, RED)), 0.4)
    else:
        rise(c, lt, B.st[3], lambda d: (hz(d, 560, 400, "不要辣", 300, RED), py(d, 560, 600, "bú yào là", 100, BLUE), emo(d, 1190, 330, "🌶️", 150), emo(d, 1190, 330, "🚫", 190), mt(d, 710, 710, "=  no spicy, please", 64, RED)), 0.4)
def e4b(c, lt, B):
    def bub(d, box, col):
        rr(d, box, 36, fill=(255, 255, 255), outline=col, width=6)
    c.add(lt, 0.1, lambda d: emo(d, 120, 230, "🧑‍🍳", 130), 0.3, 10)
    rise(c, lt, B.st[1], lambda d: (bub(d, [220, 130, 1000, 330], ORANGE), hz(d, 610, 205, "你要什么？", 76, INK), py(d, 610, 280, "nǐ yào shénme?", 42, BLUE)), 0.4)
    c.add(lt, B.st[2], lambda d: (mt(d, 1030, 200, "What do", 40, RED, "l"), mt(d, 1030, 250, "you want?", 40, RED, "l")), 0.3)
    chips = [("我要", "wǒ yào", "I want", RED, 150), ("两个", "liǎng gè", "two", ORANGE, 150), ("饺子", "jiǎozi", "dumplings", BLUE, 150), ("不要辣", "bú yào là", "no spicy", RED, 210), ("谢谢", "xièxie", "thanks", GREEN, 150)]
    if lt >= B.st[4] - 0.2: c.add(lt, B.st[4] - 0.2, lambda d: bub(d, [100, 400, 1320, 700], BLUE), 0.35, 20)
    dz = D[B.clips[4]]; x = 150
    for k, (h, p, m, col, w) in enumerate(chips):
        t0 = B.st[4] + k * dz / 5.3
        def f(d, h=h, p=p, m=m, col=col, w=w, x0=x):
            rr(d, [x0, 450, x0 + w, 590], 24, fill=(255, 255, 255), outline=col, width=6); hz(d, x0 + w / 2, 520, h, 62, col)
            py(d, x0 + w / 2, 625, p, 32, BLUE); mt(d, x0 + w / 2, 665, m, 32, INK)
        c.add(lt, t0, f, 0.3, 14); x += w + 30
    c.add(lt, B.st[5], lambda d: mt(d, CW // 2, 740, "Two dumplings, no spicy, thank you.", 42, RED), 0.35)
def e4c(c, lt, B):
    for k, (e, h, p, m, i0, i1) in enumerate([("😋", "好吃！", "hǎo chī", "Tasty!", 0, 1), ("🧾", "买单！", "mǎidān", "Check, please.", 3, 4)]):
        x = 360 + k * 700
        c.add(lt, B.st[i0], lambda d, x=x: rr(d, [x - 300, 130, x + 300, 700], 40, fill=(255, 255, 255), outline=(228, 216, 186), width=3), 0.3, 12)
        c.add(lt, B.st[i0] + 0.15, lambda d, e=e, x=x: emo(d, x, 250, e, 170), 0.4, 20)
        rise(c, lt, B.st[i1], lambda d, h=h, p=p, m=m, x=x: (hz(d, x, 440, h, 130, INK), py(d, x, 550, p, 60, BLUE), mt(d, x, 640, m, 56, RED)))

# ===== beats =====
S1 = dict(sect=0, tag="STEP 1  |  I WANT"); S2 = dict(sect=1, tag="STEP 2  |  NUMBERS"); S3 = dict(sect=2, tag="STEP 3  |  SPICE"); S4 = dict(sect=3, tag="STEP 4  |  YOUR ORDER")
QT = dict(sect=4); WT = dict(sect=5, tag="SAY IT OUT LOUD")
splash_sfx = lambda B: [(0.05, "boom")]
beat("wall", ["h1"], draw_h1, sfx=lambda B: [(0.12, "boom")], minlen=3.0, hook=True)
beat("wall", ["h2"], draw_h2, minlen=4.6, hook=True, mood="happy")
beat("wall", ["h3"], draw_h3, tail=3.5, post=cd_post, sfx=lambda B: [(B.cd0 + i, "tick") for i in range(3)], hook=True)
beat("wall", ["s1a"], make_splash("1", "Say what you want", "One magic pattern is all you need."), sfx=splash_sfx, minlen=3.0)
beat("paper", ["s1b1", "s1b2", "s1b3"], e1b, mood="happy", **S1)
beat("paper", ["s1c1", "s1c2", "s1c3", "s1c4", "s1c5", "s1c6", "s1c7"], e1c, mood="happy", gap=0.18, **S1)
beat("wall", ["s2a"], make_splash("2", "Count with lines", "One, two, three are literally lines."), sfx=splash_sfx, minlen=3.2)
beat("paper", ["s2b1", "s2b2", "s2b3", "s2b4", "s2b5", "s2b6"], e2b, mood="happy", gap=0.28, **S2)
beat("paper", ["s2c1", "s2c2"], e2c, mood="think", **S2)
beat("paper", ["s2d1", "s2d2", "s2d3", "s2d4", "s2d5", "s2d6", "s2d7", "s2d8"], e2d, mood="happy", **S2)
beat("wall", ["s3a"], make_splash("3", "Control the spice", "One word swap saves your tongue."), sfx=splash_sfx, minlen=3.2)
beat("paper", ["s3b1", "s3b2", "s3b3"], e3b, mood="think", **S3)
beat("paper", ["s3c1", "s3c2", "s3c3", "s3c4", "s3c5"], e3c, mood="happy", **S3)
beat("wall", ["s4a"], make_splash("4", "Your first full order", "Put it all together."), sfx=splash_sfx, minlen=3.2)
beat("paper", ["s4b1", "s4b2", "s4b3", "s4b4", "s4b5", "s4b6"], e4b, mood="happy", pad=1.0, **S4)
beat("paper", ["s4c1", "s4c2", "s4c3", "s4c4", "s4c5", "s4c6"], e4c, mood="happy", **S4)
beat("wall", ["q0"], make_splash("?", "Pop quiz!", "3 seconds each. Shout your answer!"), sfx=splash_sfx, minlen=3.2)
for n, (qa, qb, qc, args) in enumerate([
    ("q1a", "q1b", "q1c", ("How do you say: I want noodles?", "我要面条", "我爱面条", "A", "I want noodles  |  B = I love noodles", "wǒ yào miàntiáo")),
    ("q2a", "q2b", "q2c", ("Which one means: no spicy?", "好辣", "不要辣", "B", "no spicy  |  A = so spicy", "bú yào là")),
    ("q3a", "q3b", "q3c", ("How do you ask for the check?", "买单", "再见", "A", "check, please  |  B = goodbye", "mǎidān"))], 1):
    beat("paper", [qa, qb, qc], make_quiz(n, *args), mood="think", gaps={1: 3.6}, post=cd_post, sfx=cd_sfx, tag=f"QUIZ  |  Q{n} / 3", **QT)
beat("wall", ["w0"], make_splash("5", "Say it out loud", "Five phrases. Repeat after me."), sfx=splash_sfx, minlen=3.4)
for i, (a, b, c_, h, p, m) in enumerate([("w1a", "w1b", "w1c", "我要", "wǒ yào", "I want"), ("w2a", "w2b", "w2c", "两个", "liǎng gè", "two pieces"),
        ("w3a", "w3b", "w3c", "不要辣", "bú yào là", "no spicy"), ("w4a", "w4b", "w4c", "好吃", "hǎo chī", "tasty!"), ("w5a", "w5b", "w5c", "买单", "mǎidān", "check, please")], 1):
    beat("paper", [a, b, c_], make_word(i, h, p, m), mood="happy", gaps={2: 1.6}, **WT)
APP_SECT = 6
beat("custom", ["a1", "a2a", "a2b", "a2c", "a2d", "a2e"], None, render=lambda B, lt: render_appshow(B, lt), sect=APP_SECT, gap=0.3, pad=1.0)
beat("custom", ["a3a", "a3b", "a3c"], None, render=lambda B, lt: render_search(B, lt), sect=APP_SECT, gap=0.35, pad=1.6)
beat("wall", ["o1", "o2", "o3", "o4", "o5"], None, endcard=True, minlen=10.0, sfx=lambda B: [(0.05, "boom")], gap=0.3, pad=1.2)
