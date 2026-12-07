#!/usr/bin/env python3
"""BiznessAtlas image post maker (1080x1350 Facebook feed image).
Usage: python3 tools/make_image.py topics.json <topic_id> out.png [layout]
layout: list | cards | big  (default: picked from the topic id, so layouts rotate)
"""
import json, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'assets')
k = 2
W, H, M = 1080*k, 1350*k, 70*k
G = (40, 224, 170); WH = (255, 255, 255); MUT = (170, 195, 190); DK = (6, 20, 20); BAND = (6, 30, 26)

def bn(w, s): return ImageFont.truetype(f'{A}/HindSiliguri-{w}.ttf', s*k, layout_engine=ImageFont.Layout.RAQM)
def pp(w, s): return ImageFont.truetype(f'{A}/Poppins-{w}.ttf', s*k)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def bg(seed):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    im = np.zeros((H, W, 3), np.float32) + np.array([6, 20, 20], np.float32)
    spots = [(W*rng.uniform(.6, .95), H*rng.uniform(.35, .7), 440*k, (0, 78, 62)),
             (W*rng.uniform(.0, .3), H*rng.uniform(.0, .15), 360*k, (5, 60, 45)),
             (W*rng.uniform(.2, .6), H*1.05, 380*k, (0, 50, 45))]
    for cx, cy, r, c in spots:
        im += np.exp(-((xx-cx)**2 + (yy-cy)**2) / (2*r*r))[..., None] * np.array(c, np.float32)
    return Image.fromarray(np.clip(im, 0, 255).astype('uint8')).convert('RGBA')

def check(d, x, y, r):
    d.ellipse((x, y, x+2*r, y+2*r), fill=G)
    d.line((x+r*0.55, y+r, x+r*0.9, y+r*1.35, x+r*1.5, y+r*0.65), fill=DK, width=max(3, int(r/4)), joint='curve')

def render(t, out, layout=None):
    layout = layout or ['list', 'cards', 'big'][int(t['id']) % 3]
    c = bg(int(t['id']))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    logo = Image.open(f'{A}/logo.png').convert('RGBA').crop((0, 3, 128, 124))
    L = logo.resize((64*k, int(64*k*logo.height/logo.width)), Image.LANCZOS); c.alpha_composite(L, (M, 60*k))
    fh = pp('Bold', 36); cy = 60*k + L.height//2
    d.text((M+80*k, cy), 'Bizness', font=fh, fill=WH, anchor='lm')
    d.text((M+80*k+d.textlength('Bizness', font=fh), cy), 'Atlas', font=fh, fill=G, anchor='lm')
    ft = bn('SemiBold', 24); pw = d.textlength(t['tag'], font=ft) + 50*k
    d.rounded_rectangle((W-M-pw, 66*k, W-M, 114*k), radius=24*k, fill=(40, 224, 170, 35), outline=G+(160,), width=2*k)
    d.text((W-M-pw/2, 90*k), t['tag'], font=ft, fill=G, anchor='mm')

    cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cl)
    hf = bn('Bold', 74 if layout != 'big' else 88)
    y = 0
    for ln in wrap(d, t['hook'], hf, W-2*M): d.text((M, y), ln, font=hf, fill=WH); y += (95 if layout != 'big' else 110)*k
    for ln in wrap(d, t['hook2'], hf, W-2*M): d.text((M, y), ln, font=hf, fill=G); y += (95 if layout != 'big' else 110)*k
    y += 20*k
    for ln in wrap(d, t['sub'], bn('Medium', 32), W-2*M): d.text((M, y), ln, font=bn('Medium', 32), fill=MUT); y += 48*k
    y += 40*k
    bullets = t['bullets'][:3]
    if layout == 'list':
        d.text((M, y), t.get('bullets_title', 'BiznessAtlas AI যা করে'), font=bn('Bold', 40), fill=WH); y += 80*k
        for b in bullets:
            ch = 120*k
            d.rounded_rectangle((M, y, W-M, y+ch), radius=26*k, fill=(255, 255, 255, 16), outline=(40, 224, 170, 100), width=2*k)
            check(d, M+30*k, y+ch/2-24*k, 24*k)
            d.text((M+110*k, y+ch/2), b, font=bn('SemiBold', 36), fill=WH, anchor='lm'); y += ch + 22*k
    elif layout == 'cards':
        n = len(bullets); gap = 20*k; cw = (W-2*M-gap*(n-1))//n; ch = 330*k
        for i, b in enumerate(bullets):
            x = M + i*(cw+gap)
            d.rounded_rectangle((x, y, x+cw, y+ch), radius=28*k, fill=(14, 60, 48, 230) if i == 1 else (255, 255, 255, 16), outline=G if i == 1 else (40, 224, 170, 100), width=3*k if i == 1 else 2*k)
            d.text((x+30*k, y+30*k), f'০{i+1}'.translate(str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')), font=bn('Bold', 48), fill=G)
            ly = y + 120*k
            for ln in wrap(d, b, bn('SemiBold', 32), cw-60*k)[:4]:
                d.text((x+30*k, ly), ln, font=bn('SemiBold', 32), fill=WH); ly += 46*k
    else:  # big: a phone-call result card
        ch = 150*k
        d.rounded_rectangle((M, y, W-M, y+ch), radius=30*k, fill=(14, 40, 34), outline=G, width=4*k)
        check(d, M+34*k, y+ch/2-32*k, 32*k)
        d.text((M+130*k, y+50*k), t['result'], font=bn('Bold', 40), fill=WH, anchor='lm')
        d.text((M+130*k, y+105*k), f"{t['call_name']} · AI সহকারী", font=bn('Regular', 28), fill=MUT, anchor='lm')
        y += ch + 40*k
        for b in bullets:
            check(d, M, y+4*k, 20*k); d.text((M+64*k, y+24*k), b, font=bn('SemiBold', 34), fill=WH, anchor='lm'); y += 70*k

    top, bottom = 150*k, 1170*k
    ov.alpha_composite(cl, (0, int(top + max(0, (bottom - top - y) / 2))))
    d = ImageDraw.Draw(ov)
    d.text((W//2, 1205*k), 'যতক্ষণ কথা, ততক্ষণ খরচ · দিনরাত ২৪ ঘণ্টা', font=bn('Medium', 28), fill=MUT, anchor='mm')
    by = 1265*k
    d.rectangle((0, by, W, H), fill=G)
    d.text((M, by+42*k), t.get('cta', 'ডেমো দেখতে ইনবক্স করুন'), font=bn('Bold', 32), fill=BAND, anchor='lm')
    d.text((W-M, by+42*k), 'biznessatlas.com', font=pp('Bold', 30), fill=BAND, anchor='rm')
    c = Image.alpha_composite(c, ov).convert('RGB').resize((1080, 1350), Image.LANCZOS)
    c.save(out)

if __name__ == '__main__':
    topics = json.load(open(sys.argv[1], encoding='utf-8'))
    tp = next(x for x in topics if str(x['id']) == sys.argv[2])
    render(tp, sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    print('ok', sys.argv[3])
