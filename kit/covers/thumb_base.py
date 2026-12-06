#!/usr/bin/env python3
"""Render one high-contrast YouTube thumbnail for Chinese lesson EP01."""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent
W, H = 1280, 720
IMPACT = '/System/Library/Fonts/Supplemental/Impact.ttf'
HZ = '/System/Library/Fonts/Hiragino Sans GB.ttc'
AU = '/System/Library/Fonts/Supplemental/Arial Unicode.ttf'
RB = '/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf'


def f(path, size):
    return ImageFont.truetype(path, size)


def gradient(c0, c1):
    a = np.zeros((H, W, 3), dtype=np.uint8)
    for x in range(W):
        t = x / (W - 1)
        c = [round(c0[i] * (1-t) + c1[i] * t) for i in range(3)]
        a[:, x] = c
    return Image.fromarray(a, 'RGB').convert('RGBA')


def stroked_text(draw, xy, text, face, size, fill, sw=10, anchor='mm'):
    draw.text(xy, text, font=f(face, size), fill=fill, anchor=anchor,
              stroke_width=sw, stroke_fill=(0, 0, 0, 255))


def make_shocked_cat(size=360):
    # Draw at 2x for clean lines; orange mascot with oversized startled eyes.
    k = 2
    im = Image.new('RGBA', (size*k, size*k), (0,0,0,0))
    d = ImageDraw.Draw(im)
    orange=(255,158,55,255); light=(255,205,130,255); ink=(76,38,22,255)
    def ell(box, fill, outline=None, width=1):
        d.ellipse(tuple(round(v*k) for v in box), fill=fill, outline=outline, width=width*k if outline else 1)
    def line(points, fill, width):
        d.line([(round(x*k),round(y*k)) for x,y in points], fill=fill, width=width*k, joint='curve')
    d.polygon([(45*k,132*k),(66*k,24*k),(142*k,94*k)], fill=orange, outline=ink, width=8)
    d.polygon([(315*k,132*k),(294*k,24*k),(218*k,94*k)], fill=orange, outline=ink, width=8)
    d.polygon([(72*k,104*k),(80*k,55*k),(116*k,91*k)], fill=(255,132,145,255))
    d.polygon([(288*k,104*k),(280*k,55*k),(244*k,91*k)], fill=(255,132,145,255))
    ell((28,68,332,352), orange, ink, 5)
    ell((107,240,253,342), light)
    for x in (145,180,215): line([(x,76),(x,115)],(217,102,29,255),7)
    # huge whites, tiny pupils glance toward the Chinese character at right
    for cx in (116,244):
        ell((cx-38,137,cx+38,231),(255,255,255,255),ink,4)
        ell((cx-7,170,cx+9,203),ink)
        ell((cx+1,169,cx+8,177),(255,255,255,255))
    ell((160,257,200,307),(95,28,37,255),ink,3)  # open O mouth
    d.polygon([(168*k,235*k),(192*k,235*k),(180*k,251*k)], fill=(255,90,120,255))
    for s in (-1,1):
        for dy in (-5,12): line([(180+s*42,249+dy),(180+s*130,240+dy*2)],ink,3)
    # two blue sweat drops at crown
    for cx,cy in ((139,40),(236,50)):
        d.ellipse(((cx-10)*k,(cy-5)*k,(cx+10)*k,(cy+18)*k), fill=(52,190,255,255), outline=(20,100,180,255), width=2*k)
        d.polygon([((cx-8)*k,(cy+5)*k),(cx*k,(cy-12)*k),((cx+8)*k,(cy+5)*k)], fill=(52,190,255,255))
    return im.resize((size,size), Image.Resampling.LANCZOS)


def render():
    # Panel gradients, cut by a diagonal split leaning about eight degrees.
    left = gradient((58,66,80), (35,39,47))
    right = gradient((224,38,47), (255,180,0))
    split_x_top, split_x_bottom = 550, 650
    mask = Image.new('L',(W,H),0)
    md=ImageDraw.Draw(mask)
    md.polygon([(0,0),(split_x_top,0),(split_x_bottom,H),(0,H)],fill=255)
    im=Image.new('RGBA',(W,H),(0,0,0,255))
    im.alpha_composite(right)
    im.paste(left,(0,0),mask)
    d=ImageDraw.Draw(im)
    # crisp tilted white dividing stripe
    d.line([(split_x_top,0),(split_x_bottom,H)], fill=(255,255,255,255), width=12)
    # top headline, two lines with strong black stroke/shadow
    shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow)
    sd.text((640,43),'EASIER',font=f(IMPACT,118),fill=(0,0,0,200),anchor='mt',stroke_width=15,stroke_fill=(0,0,0,220))
    sd.text((640,151),'THAN ENGLISH?!',font=f(IMPACT,82),fill=(0,0,0,210),anchor='mt',stroke_width=13,stroke_fill=(0,0,0,230))
    im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(4)))
    d=ImageDraw.Draw(im)
    d.text((640,36),'EASIER',font=f(IMPACT,118),fill=(255,230,0,255),anchor='mt',stroke_width=12,stroke_fill=(0,0,0,255))
    d.text((640,144),'THAN ENGLISH?!',font=f(IMPACT,82),fill=(255,255,255,255),anchor='mt',stroke_width=11,stroke_fill=(0,0,0,255))
    # English conjugations, slightly rotated and scattered
    for txt, cx, cy, angle in [('eat',135,270,-7),('eats',190,355,5),('ate',135,440,-5),('eaten',190,525,6)]:
        layer=Image.new('RGBA',(300,110),(0,0,0,0)); ld=ImageDraw.Draw(layer)
        ld.text((150,55),txt,font=f(RB,72),fill='white',anchor='mm',stroke_width=3,stroke_fill=(20,23,28,255))
        layer=layer.rotate(angle,Image.Resampling.BICUBIC,expand=False)
        im.alpha_composite(layer,(cx-150,cy-55))
    # hand-drawn red X with pale outline, clearly dominant on left
    d=ImageDraw.Draw(im)
    d.line([(70,260),(350,540)],fill=(255,255,255,255),width=30)
    d.line([(350,260),(70,540)],fill=(255,255,255,255),width=30)
    d.line([(70,260),(350,540)],fill=(240,23,36,255),width=18)
    d.line([(350,260),(70,540)],fill=(240,23,36,255),width=18)
    # Main Chinese character with diffuse golden halo, black 12px edge.
    hero_layer=Image.new('RGBA',(500,480),(0,0,0,0)); hd=ImageDraw.Draw(hero_layer)
    hero_font=f(HZ,400)
    hd.text((250,230),'吃',font=hero_font,fill=(255,255,255,255),anchor='mm',stroke_width=12,stroke_fill=(0,0,0,255))
    glow=Image.new('RGBA',hero_layer.size,(255,198,35,0))
    alpha=hero_layer.getchannel('A').filter(ImageFilter.GaussianBlur(28)).point(lambda p:int(p*.8))
    glow.putalpha(alpha); im.alpha_composite(glow,(660,197)); im.alpha_composite(hero_layer,(660,197))
    # Green check emoji: Apple emoji font when available, ensure it is crisp.
    try:
        ef=f('/System/Library/Fonts/Apple Color Emoji.ttc',150)
        el=Image.new('RGBA',(180,180),(0,0,0,0)); ImageDraw.Draw(el).text((90,90),'✅',font=ef,embedded_color=True,anchor='mm')
        im.alpha_composite(el,(1070,175))
    except Exception:
        d=ImageDraw.Draw(im); d.line([(1040,300),(1095,355),(1205,215)],fill=(255,255,255,255),width=56)
        d.line([(1040,300),(1095,355),(1205,215)],fill=(0,210,90,255),width=38)
    # Pinyin gloss, set in Arial Unicode with readable contrast.
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((775,600,1120,661),radius=24,fill=(15,20,25,205),outline=(255,255,255,220),width=2)
    d.text((947,630),'chī = eat',font=f(AU,39),fill=(255,255,255,255),anchor='mm',stroke_width=1,stroke_fill=(0,0,0,255))
    # Thick arrow with white edging, points to 吃.
    d.line([(580,244),(759,300)],fill=(255,255,255,255),width=38)
    d.polygon([(750,270),(824,320),(735,338)],fill=(255,255,255,255))
    d.line([(580,244),(759,300)],fill=(238,25,35,255),width=23)
    d.polygon([(750,282),(805,318),(743,328)],fill=(238,25,35,255))
    # shocked orange cat crosses the split, looks toward right.
    cat=make_shocked_cat(346)
    im.alpha_composite(cat,(297,387))
    # subtle white edge gives the cat separation from both panels
    # Keep YouTube duration-badge safe zone clear (bottom-right 220x80).
    # export
    out=ROOT/'ep01_youtube_1280x720.png'
    im.convert('RGB').save(out,format='PNG',optimize=True)
    preview=im.convert('RGB').resize((360,202),Image.Resampling.LANCZOS)
    preview.save(ROOT/'ep01_preview_360.png',format='PNG',optimize=True)

if __name__=='__main__':
    render()
