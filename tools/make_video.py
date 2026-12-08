#!/usr/bin/env python3
"""BiznessAtlas daily short video maker.
Usage: python3 tools/make_video.py topics.json <topic_id> out.mp4 [school]
Renders a silent ~20 s (+ a realistic phone-call funny skit when topic["funny"] is set; prints MIXENV offsets) vertical (1080x1920) animated video. Voice and music are added in ElevenLabs (see DAILY.md).
"""
import json, sys, os, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, 'assets')
W, H, FPS = 1080, 1920, 30
G = (40, 224, 170); WH = (255, 255, 255); MUT = (170, 195,190); DK = (6, 20, 20)
BRAND = 'biznessatlas'
TXT = WH; HL = G; BTN = G; BTNTX = (6, 30, 26); TAGF = None; TAGT = None
CARDF = (255, 255, 255, 18); CARDO = None; BUBO = None; APP = (16, 28, 60); APPH = (24, 44, 92); ROWF = (31, 42, 72)
PANEL = (14, 50, 42)
BG_BASE = (6, 20, 20); BG_GLOW = [(0, 72, 58), (5, 60, 45), (0, 55, 48)]

def set_brand(name):
    global BRAND, G, MUT, DK, BG_BASE, BG_GLOW, PANEL, TXT, HL, BTN, BTNTX, TAGF, TAGT, CARDF, CARDO, BUBO, APP, APPH, ROWF
    BRAND = name
    if name == 'school':
        # School Management BD brand (from the owner's own posts): light sky background, navy text,
        # royal blue, green "BD"/buttons, yellow highlight, logo = assets/school_logo.png
        TXT = (10, 22, 52); HL = (16, 80, 170); G = (5, 159, 39); DK = (255, 255, 255); MUT = (70, 88, 125)
        PANEL = (16, 80, 170); BTN = (5, 159, 39); BTNTX = (255, 255, 255); TAGF = (253, 210, 5); TAGT = (10, 22, 52)
        CARDF = (255, 255, 255, 235); CARDO = (16, 80, 170, 120); BUBO = (16, 80, 170); APP = (16, 80, 170); APPH = (10, 58, 140); ROWF = (44, 104, 190)
        BG_BASE = (214, 230, 250); BG_GLOW = [(40, 25, 5), (35, 22, 5), (30, 25, 0)]

def bn(w, s): return ImageFont.truetype(f'{A}/HindSiliguri-{w}.ttf', s, layout_engine=ImageFont.Layout.RAQM)
def pp(w, s): return ImageFont.truetype(f'{A}/Poppins-{w}.ttf', s)

def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    im = np.zeros((H, W, 3), np.float32) + np.array(BG_BASE, np.float32)
    for (cx, cy, r), c in zip([(W*.5, H*.45, 560), (W*.95, H*.05, 400), (W*.05, H*.95, 400)], BG_GLOW):
        im += np.exp(-((xx-cx)**2 + (yy-cy)**2) / (2*r*r))[..., None] * np.array(c, np.float32)
    return Image.fromarray(np.clip(im, 0, 255).astype('uint8')).convert('RGBA')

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

def layer(fn):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(ov), ov); return ov

def cap(d, cx, cy, size):
    """Simple graduation-cap icon (drawn, no third-party art)."""
    s = size/2
    d.polygon([(cx-s, cy-s*0.15), (cx, cy-s*0.6), (cx+s, cy-s*0.15), (cx, cy+s*0.3)], fill=G)
    d.polygon([(cx-s*0.55, cy+s*0.08), (cx+s*0.55, cy+s*0.08), (cx+s*0.55, cy+s*0.55), (cx, cy+s*0.8), (cx-s*0.55, cy+s*0.55)], fill=G)
    d.line((cx+s*0.85, cy-s*0.05, cx+s*0.85, cy+s*0.6), fill=G, width=max(3, int(size/18)))
    d.ellipse((cx+s*0.85-size/14, cy+s*0.6-size/14, cx+s*0.85+size/14, cy+s*0.6+size/14), fill=G)

def face(d, cx, cy, r, mood, t=0.0):
    """Simple cartoon face drawn here (no third-party art). mood: 'angry' | 'panic' | 'happy'."""
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=(255, 206, 64), outline=(60, 40, 10), width=6)
    ex, ey, er = r*0.38, r*0.18, r*0.2
    if mood == 'panic':
        for sx in (-1, 1):
            d.ellipse((cx+sx*ex-er*1.3, cy-ey-er*1.3, cx+sx*ex+er*1.3, cy-ey+er*1.3), fill=WH, outline=(60, 40, 10), width=4)
            d.ellipse((cx+sx*ex-er*0.4, cy-ey-er*0.4, cx+sx*ex+er*0.4, cy-ey+er*0.4), fill=(30, 20, 10))
        o = r*0.22*(1+0.15*math.sin(t*18))
        d.ellipse((cx-o, cy+r*0.42-o*1.2, cx+o, cy+r*0.42+o*1.2), fill=(120, 30, 30))
        dx, dy = cx+r*0.95, cy-r*0.55+((t*120) % (r*0.5))  # sliding sweat drop
        d.polygon([(dx, dy-r*0.28), (dx-r*0.14, dy), (dx+r*0.14, dy)], fill=(90, 180, 255))
        d.ellipse((dx-r*0.14, dy-r*0.12, dx+r*0.14, dy+r*0.16), fill=(90, 180, 255))
    elif mood == 'angry':
        for sx in (-1, 1):
            d.ellipse((cx+sx*ex-er*0.6, cy-ey-er*0.6+8, cx+sx*ex+er*0.6, cy-ey+er*0.6+8), fill=(30, 20, 10))
            d.line((cx+sx*(ex+er*1.2), cy-ey-er*1.4, cx+sx*(ex-er*1.0), cy-ey-er*0.5), fill=(60, 40, 10), width=10)
        d.line((cx-r*0.32, cy+r*0.5, cx+r*0.32, cy+r*0.45), fill=(60, 40, 10), width=10)
    else:
        for sx in (-1, 1):
            d.arc((cx+sx*ex-er, cy-ey-er, cx+sx*ex+er, cy-ey+er), 200, 340, fill=(30, 20, 10), width=9)
        d.chord((cx-r*0.5, cy+r*0.05, cx+r*0.5, cy+r*0.7), 0, 180, fill=(120, 30, 30), outline=(60, 40, 10), width=5)

def bubble(d, x0, y0, x1, y1, side, text_lines, font):
    d.rounded_rectangle((x0, y0, x1, y1), radius=40, fill=WH, outline=BUBO, width=4 if BUBO else 0)
    my = (y0+y1)/2
    if side == 'left': d.polygon([(x0+2, my-30), (x0+2, my+30), (x0-50, my+10)], fill=WH)
    else: d.polygon([(x1-2, my-30), (x1-2, my+30), (x1+50, my+10)], fill=WH)
    n = len(text_lines)
    for j, l in enumerate(text_lines):
        d.text(((x0+x1)/2, (y0+y1)/2 + (j-(n-1)/2)*66), l, font=font, fill=(20, 24, 40), anchor='mm')

def with_alpha(img, a):
    if a >= 1: return img
    arr = np.array(img); arr[..., 3] = (arr[..., 3] * max(0, a)).astype('uint8'); return Image.fromarray(arr)

def render(topic, out):
    bg = background()
    logo = Image.open(f'{A}/logo.png').convert('RGBA').crop((0, 3, 128, 124))
    L = logo.resize((84, int(84*logo.height/logo.width)), Image.LANCZOS)
    bigL = logo.resize((300, int(300*logo.height/logo.width)), Image.LANCZOS)
    probe = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    SL = Image.open(f'{A}/school_logo.png').convert('RGBA') if BRAND == 'school' else None

    def header(d, ov):
        fh = pp('Bold', 48); tw = d.textlength('BiznessAtlas', font=fh); x = int((W-(84+18+tw))/2)
        ov.alpha_composite(L, (x, 120)); cy = 120 + L.height//2
        d.text((x+102, cy), 'Bizness', font=fh, fill=WH, anchor='lm')
        d.text((x+102+d.textlength('Bizness', font=fh), cy), 'Atlas', font=fh, fill=G, anchor='lm')
    if BRAND == 'school':
        def header(d, ov):
            fh = pp('Bold', 44); t1, t2 = 'School Management ', 'BD'
            tw = d.textlength(t1 + t2, font=fh); x = int((W-(70+18+tw))/2); cy = 162
            ov.alpha_composite(SL.resize((84, 84), Image.LANCZOS), (x-7, cy-42))
            d.text((x+88, cy), t1, font=fh, fill=TXT, anchor='lm')
            d.text((x+88+d.textlength(t1, font=fh), cy), t2, font=fh, fill=G, anchor='lm')
    HDR = layer(header)

    # --- scene layers ---
    def tag(d, ov):
        f = bn('SemiBold', 34); pw = d.textlength(topic['tag'], font=f) + 70
        d.rounded_rectangle(((W-pw)/2, 300, (W+pw)/2, 366), radius=33, fill=TAGF or PANEL, outline=None if TAGF else G, width=3)
        d.text((W/2, 333), topic['tag'], font=f, fill=TAGT or G, anchor='mm')
    TAG = layer(tag)
    hf = bn('Bold', 84)
    hook_lines = wrap(probe, topic['hook'], hf, W-140)
    hook2_lines = wrap(probe, topic['hook2'], hf, W-140)
    HOOK = []
    y0 = 560
    for i, ln in enumerate(hook_lines + hook2_lines):
        col = TXT if i < len(hook_lines) else HL
        HOOK.append((layer(lambda d, ov, ln=ln, i=i, col=col: d.text((W/2, y0+i*110), ln, font=hf, fill=col, anchor='mm')), y0+i*110))
    hook_end = y0 + (len(HOOK)-1)*110
    SUB = layer(lambda d, ov: [d.text((W/2, hook_end+120+j*56), l, font=bn('Medium', 40), fill=MUT, anchor='mm')
                               for j, l in enumerate(wrap(d, topic['sub'], bn('Medium', 40), W-160))])

    def bullet_layer(i, text):
        def f(d, ov):
            y = 560 + i*250; x0, x1 = 80, W-80
            d.rounded_rectangle((x0, y, x1, y+210), radius=36, fill=CARDF, outline=CARDO or G + (140,), width=3)
            d.ellipse((x0+40, y+65, x0+120, y+145), fill=G)
            d.line((x0+60, y+105, x0+75, y+120, x0+102, y+90), fill=DK, width=9, joint='curve')
            lines = wrap(d, text, bn('SemiBold', 46), x1-x0-200)
            for j, l in enumerate(lines[:2]):
                d.text((x0+160, y+105+(j-(len(lines[:2])-1)/2)*62), l, font=bn('SemiBold', 46), fill=TXT, anchor='lm')
        return layer(f)
    BUL = [bullet_layer(i, b) for i, b in enumerate(topic['bullets'][:3])]
    BTITLE = layer(lambda d, ov: d.text((W/2, 440), topic.get('bullets_title', 'BiznessAtlas AI যা করে' if BRAND != 'school' else 'এক প্ল্যাটফর্মে সব কাজ'), font=bn('Bold', 58), fill=TXT, anchor='mm'))

    def phone_static(d, ov):
        px, py, pw, ph = W/2-230, 470, 460, 860
        d.rounded_rectangle((px, py, px+pw, py+ph), radius=70, fill=(14, 28, 26), outline=(70, 95, 90), width=6)
        d.rounded_rectangle((W/2-80, py+28, W/2+80, py+62), radius=17, fill=(0, 0, 0))
        d.text((W/2, py+130), 'কল চলছে', font=bn('Regular', 32), fill=MUT, anchor='mm')
        d.ellipse((W/2-90, py+190, W/2+90, py+370), fill=(22, 150, 90))
        d.text((W/2, py+280), topic['call_initial'], font=bn('Bold', 90), fill=WH, anchor='mm')
        d.text((W/2, py+430), topic['call_name'], font=bn('Bold', 48), fill=WH, anchor='mm')
        d.text((W/2, py+485), 'AI সহকারী', font=bn('Regular', 32), fill=MUT, anchor='mm')
        d.ellipse((W/2-55, py+700, W/2+55, py+810), fill=(220, 60, 60))
        d.rounded_rectangle((W/2-28, py+748, W/2+28, py+762), radius=7, fill=WH)
    if BRAND == 'school':
        def phone_static(d, ov):  # app-screen card instead of a phone call
            px, py, pw = 110, 470, W-220; ph = 190 + len(topic['rows'][:4])*150 + 20
            d.rounded_rectangle((px, py, px+pw, py+ph), radius=44, fill=APP, outline=APPH, width=5)
            d.rounded_rectangle((px, py, px+pw, py+120), radius=44, fill=APPH)
            d.rectangle((px, py+80, px+pw, py+120), fill=APPH)
            d.text((px+50, py+62), topic['screen_title'], font=bn('Bold', 50), fill=WH, anchor='lm')
            for j, row in enumerate(topic['rows'][:4]):
                y = py+190+j*150
                d.rounded_rectangle((px+40, y, px+pw-40, y+120), radius=26, fill=ROWF)
                d.text((px+80, y+60), row, font=bn('SemiBold', 42), fill=WH, anchor='lm')
                d.ellipse((px+pw-130, y+25, px+pw-60, y+95), fill=G)
                d.line((px+pw-113, y+60, px+pw-100, y+73, px+pw-77, y+47), fill=DK, width=8, joint='curve')
    PHONE = layer(phone_static)
    RES = layer(lambda d, ov: (
        d.rounded_rectangle((140, 1390, W-140, 1530), radius=36, fill=PANEL, outline=G, width=4),
        d.ellipse((180, 1425, 250, 1495), fill=G),
        d.line((198, 1460, 211, 1473, 234, 1446), fill=DK, width=8, joint='curve'),
        d.text((280, 1460), topic['result'], font=bn('Bold', 44), fill=WH, anchor='lm')))

    def cta(d, ov):
        ov.alpha_composite(bigL, (int((W-bigL.width)/2), 470))
        fh = pp('Bold', 92); tw = d.textlength('BiznessAtlas', font=fh); x = (W-tw)/2
        d.text((x, 930), 'Bizness', font=fh, fill=WH, anchor='lm')
        d.text((x+d.textlength('Bizness', font=fh), 930), 'Atlas', font=fh, fill=G, anchor='lm')
        d.text((W/2, 1040), 'আপনার ব্যবসার AI কণ্ঠ', font=bn('SemiBold', 46), fill=MUT, anchor='mm')
        d.text((W/2, 1150), 'যতক্ষণ কথা, ততক্ষণ খরচ', font=bn('Bold', 54), fill=WH, anchor='mm')
        d.rounded_rectangle((W/2-320, 1250, W/2+320, 1360), radius=55, fill=G)
        d.text((W/2, 1305), 'biznessatlas.com', font=pp('Bold', 50), fill=(6, 30, 26), anchor='mm')
        d.text((W/2, 1450), topic.get('cta', 'ডেমো দেখতে ইনবক্স করুন'), font=bn('SemiBold', 44), fill=G, anchor='mm')
    if BRAND == 'school':
        def cta(d, ov):
            ov.alpha_composite(SL.resize((330, 330), Image.LANCZOS), (int(W/2-165), 470))
            fh = pp('Bold', 78); t1, t2 = 'School Management ', 'BD'
            tw = d.textlength(t1+t2, font=fh); x = (W-tw)/2
            d.text((x, 930), t1, font=fh, fill=TXT, anchor='lm')
            d.text((x+d.textlength(t1, font=fh), 930), t2, font=fh, fill=G, anchor='lm')
            d.text((W/2, 1040), 'স্কুল, কলেজ, মাদ্রাসা ও কোচিংয়ের জন্য', font=bn('SemiBold', 46), fill=MUT, anchor='mm')
            d.text((W/2, 1150), 'সব কাজ এক প্ল্যাটফর্মে', font=bn('Bold', 54), fill=HL, anchor='mm')
            d.rounded_rectangle((W/2-380, 1250, W/2+380, 1360), radius=55, fill=BTN)
            d.text((W/2, 1305), 'schoolmanagementbd.com', font=pp('Bold', 48), fill=DK, anchor='mm')
            d.text((W/2, 1450), topic.get('cta', 'বিস্তারিত জানতে ইনবক্স করুন'), font=bn('SemiBold', 44), fill=(196, 2, 2), anchor='mm')
    CTA = layer(cta)

    # funny opening skit = a realistic phone call (topic['funny'], see AUTOPOST.md "Funny opening").
    # Timing comes from the real voice files: a_dur = caller line length, b_dur = end of the reply inside the
    # narrator audio. Mixing offsets are printed as MIXENV for tools/mix.sh.
    FUN = topic.get('funny')
    F = 0.0
    if FUN:
        import re, zlib
        clean = lambda s: re.sub(r'\[[^\]]*\]', '', s).replace('  ', ' ').strip()
        a_txt = clean(FUN.get('a_say', FUN['a'])); b_txt = clean(FUN.get('b_say', FUN['b']))
        a_dur = float(FUN.get('a_dur') or 0.07*len(a_txt)+0.4); b_dur = float(FUN.get('b_dur') or 0.07*len(b_txt)+0.4)
        # spoken scroll-stopping hook first (funny.hook_say -> voice_h.mp3, length h_dur), then the phone rings
        H0 = round(float(FUN['h_dur']) + 0.35, 2) if FUN.get('h_dur') else 0.0
        RING, A_AT = round(H0 + 1.0, 2), round(H0 + 1.2, 2)
        B_AT = round(A_AT + a_dur + 0.3, 2); P = round(B_AT + b_dur + 0.15, 2); F = round(P + 1.2, 2)
        print(f'MIXENV: H_AT=0.15 R_AT={round(H0 + 0.1, 2)} A_AT={A_AT} B_AT={B_AT} M_AT={F}')
        # cover frame for Buffer thumbnailOffset: the big hook card (or hook banner + punchline when there is no spoken hook)
        print(f'THUMB_MS: {int(H0*0.6*1000) if H0 else int((P + 0.6)*1000)}')
        SKIT_HOOK = FUN.get('hook') or (topic.get('hook', '') + ' ' + topic.get('hook2', '')).strip()
        a_name = FUN['a_name']; a_role = FUN.get('a_role', ''); b_name = FUN['b_name']
        hue = [(46, 125, 230), (225, 90, 70), (40, 160, 110), (150, 90, 210), (230, 140, 30)][zlib.crc32(a_name.encode()) % 5]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        cb = np.zeros((H, W, 3), np.float32) + np.array((12, 16, 24), np.float32)
        cb += (yy/H)[..., None]*np.array((10, 14, 22), np.float32)
        cb += np.exp(-((xx-W/2)**2 + (yy-560)**2)/(2*330**2))[..., None]*np.array(hue, np.float32)*0.45
        CALLBG = Image.fromarray(np.clip(cb, 0, 255).astype('uint8')).convert('RGBA')
        bnum = lambda s: s.translate(str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯'))
        cf = bn('Bold', 60); lf = bn('SemiBold', 34)
        def words_timed(txt, at, dur):
            ws = txt.split(' '); tot = sum(len(w)+1 for w in ws); out = []; c = 0
            for w in ws:
                s = at + dur*c/tot; c += len(w)+1; out.append((w, s, at + dur*c/tot))
            return out
        al, bl = float(FUN.get('a_lead', 0)), float(FUN.get('b_lead', 0))
        AW = words_timed(a_txt, A_AT+al, a_dur-al); BW = words_timed(b_txt, B_AT+bl, b_dur-bl)
        def caption(d, words, tt, label, lcol, y0):
            lines, cur = [], []
            for w in words:
                if cur and d.textlength(' '.join(x[0] for x in cur+[w]), font=cf) > W-200: lines.append(cur); cur = []
                cur.append(w)
            if cur: lines.append(cur)
            lines = lines[:4]; bh = 70 + 84*len(lines)
            d.rounded_rectangle((60, y0, W-60, y0+bh), radius=34, fill=(0, 0, 0, 170))
            lw = d.textlength(label, font=lf) + 50
            d.rounded_rectangle((90, y0-30, 90+lw, y0+30), radius=30, fill=lcol)
            d.text((90+lw/2, y0), label, font=lf, fill=WH, anchor='mm')
            for j, ln in enumerate(lines):
                tw = d.textlength(' '.join(x[0] for x in ln), font=cf); x = (W-tw)/2; y = y0+70+j*84
                for (w, s, e) in ln:
                    col = (255, 214, 0, 255) if s <= tt < e + 0.05 else ((255, 255, 255, 255) if tt >= s else (255, 255, 255, 90))
                    d.text((x, y), w, font=cf, fill=col, anchor='lm'); x += d.textlength(w + ' ', font=cf)
        def icon_btn(d, cx, cy, kind, label):
            d.ellipse((cx-62, cy-62, cx+62, cy+62), fill=(255, 255, 255, 40))
            if kind == 'mic':
                d.rounded_rectangle((cx-14, cy-34, cx+14, cy+8), radius=14, outline=WH, width=6); d.arc((cx-26, cy-18, cx+26, cy+22), 0, 180, fill=WH, width=6); d.line((cx, cy+22, cx, cy+34), fill=WH, width=6)
            elif kind == 'pad':
                for i in range(3):
                    for j in range(3): d.ellipse((cx-30+i*30-7, cy-30+j*30-7, cx-30+i*30+7, cy-30+j*30+7), fill=WH)
            else:
                d.polygon([(cx-30, cy-12), (cx-14, cy-12), (cx+6, cy-30), (cx+6, cy+30), (cx-14, cy+12), (cx-30, cy+12)], fill=WH)
                d.arc((cx-4, cy-24, cx+30, cy+24), 300, 60, fill=WH, width=5)
            d.text((cx, cy+95), label, font=bn('Medium', 32), fill=(200, 205, 215), anchor='mm')
        def handset(d, cx, cy, ang):
            hs = Image.new('RGBA', (120, 120)); hd = ImageDraw.Draw(hs)
            hd.arc((20, 20, 100, 100), 200, 340, fill=WH, width=16); hd.ellipse((14, 44, 40, 70), fill=WH); hd.ellipse((80, 44, 106, 70), fill=WH)
            return hs.rotate(ang, resample=Image.BICUBIC)
        def hook_card(tt):
            fr = CALLBG.copy(); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            q = ease(tt/0.28); sc = 1.35 - 0.35*q; sh = int(10*math.sin(tt*55)*(1-q))
            hf = bn('Bold', int(104*sc)); lines = wrap(d, SKIT_HOOK, hf, W-120)[:3]
            y0 = 760 - (len(lines)-1)*int(65*sc)
            for j, ln in enumerate(lines):
                y = y0 + j*int(130*sc)
                d.text((W/2+6+sh, y+6), ln, font=hf, fill=(0, 0, 0, 230), anchor='mm')
                d.text((W/2+sh, y), ln, font=hf, fill=(255, 214, 0), anchor='mm')
            pr = 95 + 10*math.sin(tt*10)
            d.ellipse((W/2-pr-30, 1350-pr-30, W/2+pr+30, 1350+pr+30), outline=(40, 185, 90, 120), width=6)
            d.ellipse((W/2-pr, 1350-pr, W/2+pr, 1350+pr), fill=(40, 185, 90))
            ov.alpha_composite(handset(d, W/2, 1350, int(12*math.sin(tt*40))), (int(W/2-60), 1290))
            fr.alpha_composite(ov); return fr
        def fun_frame(tt):
            if tt < H0: return hook_card(tt)
            fr = CALLBG.copy(); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            d.text((70, 62), bnum('10:42'), font=bn('SemiBold', 36), fill=WH, anchor='lm')
            for k in range(4): d.rectangle((W-210+k*18, 78-10-k*8, W-198+k*18, 78), fill=WH)
            d.rounded_rectangle((W-120, 56, W-60, 82), radius=6, outline=WH, width=3); d.rectangle((W-115, 61, W-80, 77), fill=WH)
            ringing = H0 <= tt < RING
            st = 'ইনকামিং কল...' if ringing else 'কল চলছে  ' + bnum('00:%02d' % int(tt-RING))
            d.text((W/2, 365), st, font=bn('Medium', 40), fill=(190, 200, 215), anchor='mm')
            if ringing:
                for k in range(3):
                    r = 150 + ((tt*160 + k*60) % 180); a = int(110*(1-(r-150)/180))
                    d.ellipse((W/2-r, 560-r, W/2+r, 560+r), outline=hue+(a,), width=5)
            d.ellipse((W/2-150, 410, W/2+150, 710), fill=hue)
            d.text((W/2, 560), a_name[0], font=bn('Bold', 150), fill=WH, anchor='mm')
            d.text((W/2, 800), a_name, font=bn('Bold', 70), fill=WH, anchor='mm')
            d.text((W/2, 875), 'মোবাইল' + (' • ' + a_role if a_role else ''), font=bn('Regular', 38), fill=(170, 180, 195), anchor='mm')
            if ringing:
                for cx, colr, ang in ((W/2-230, (225, 55, 55), 135), (W/2+230, (40, 185, 90), int(12*math.sin(tt*40)))):
                    pr = 90 + (8*math.sin(tt*12) if colr[1] > 100 else 0)
                    d.ellipse((cx-pr, 1600-pr, cx+pr, 1600+pr), fill=colr)
                    hs = handset(d, cx, 1600, ang); ov.alpha_composite(hs, (int(cx-60), 1540))
                d.text((W/2-230, 1730), 'কেটে দিন', font=bn('Medium', 34), fill=(200, 205, 215), anchor='mm')
                d.text((W/2+230, 1730), 'ধরুন', font=bn('Medium', 34), fill=(200, 205, 215), anchor='mm')
            else:
                for cx, kind, lb in ((W/2-280, 'mic', 'মিউট'), (W/2, 'pad', 'কিপ্যাড'), (W/2+280, 'spk', 'স্পিকার')): icon_btn(d, cx, 1450, kind, lb)
                d.ellipse((W/2-85, 1680, W/2+85, 1850), fill=(225, 55, 55)); ov.alpha_composite(handset(d, W/2, 1765, 135), (int(W/2-60), 1705))
                if A_AT - 0.1 <= tt < B_AT - 0.1: caption(d, AW, tt, a_name, hue, 1050)
                elif tt >= B_AT - 0.1: caption(d, BW, tt, b_name, (40, 150, 90), 1050)
                spk = (A_AT <= tt < A_AT + a_dur) or (B_AT <= tt < B_AT + b_dur)
                if spk:
                    for j in range(9):
                        h = 12 + 46*abs(math.sin(tt*9 + j*0.8))
                        x = W/2 - 9*13 + j*26; d.rounded_rectangle((x, 960-h/2, x+12, 960+h/2), radius=6, fill=(255, 214, 0))
            fr.alpha_composite(ov)
            if tt >= P:  # meme-style dramatic zoom + punchline
                q = ease((tt-P)/0.35); z = 1 + 0.12*q
                zw, zh = int(W*z), int(H*z); big = fr.resize((zw, zh), Image.BILINEAR)
                ox, oy = (zw-W)//2 + int(6*math.sin(tt*60)*(1-q)), int((zh-H)*0.42)
                fr = big.crop((ox, oy, ox+W, oy+H)); po = Image.new('RGBA', (W, H), (0, 0, 0, int(120*q))); d = ImageDraw.Draw(po)
                pf = bn('Bold', int(92 + 14*q)); txt = FUN.get('punch', 'চেনা চেনা লাগছে?')
                d.text((W/2+5, 980+5), txt, font=pf, fill=(0, 0, 0, int(255*q)), anchor='mm')
                d.text((W/2, 980), txt, font=pf, fill=(255, 214, 0, int(255*q)), anchor='mm'); fr.alpha_composite(po)
            # big hook banner on top for the whole skit (first-second hook + reel cover), see AUTOPOST.md
            hb = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(hb); hf = bn('Bold', 66)
            hl = wrap(d, SKIT_HOOK, hf, W-200)[:2]; hh = 40 + 82*len(hl)
            d.rounded_rectangle((60, 120, W-60, 120+hh), radius=30, fill=(255, 214, 0, 245))
            for j, ln in enumerate(hl): d.text((W/2, 120+20+41+82*j), ln, font=hf, fill=(15, 15, 15), anchor='mm')
            fr.alpha_composite(hb)
            return with_alpha(fr, min(1.0, ease((F-tt)/0.3)))

    # timeline (seconds), shifted by the skit length F
    S1, S2, S3, S4, END = 0, 5.0, 11.5, 16.0, 20.0
    if FUN and FUN.get('voice_total'):  # fit the main scenes to the rest of the narrator audio (14-20 s)
        k = max(14.0, min(20.0, B_AT + float(FUN['voice_total']) - F + 2.0)) / END
        S2, S3, S4, END = S2*k, S3*k, S4*k, END*k
    total = int((END+F)*FPS)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p',
                           '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for fi in range(total):
        t = fi / FPS
        fr = bg.copy()
        # subtle pulsing rings
        rl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(rl)
        for k in range(4):
            r = 300 + ((t*80 + k*160) % 640); a = int(60 * (1 - (r-300)/640))
            d.ellipse((W/2-r, H*0.45-r, W/2+r, H*0.45+r), outline=HL + (a,), width=3)
        fr.alpha_composite(rl)
        fr.alpha_composite(HDR)
        if t < F:
            fr = fun_frame(t) if t < F - 0.3 else Image.alpha_composite(fr, fun_frame(t))
            ff.stdin.write(fr.convert('RGB').tobytes()); continue
        t = t - F
        OFF = 170 if t < S3 else (120 if t >= S4 else 60)
        put = lambda img: fr.alpha_composite(img, (0, OFF))
        def seg_alpha(start, end, tt):  # fade in at start, out at end
            return min(ease((tt-start)/0.45), ease((end-tt)/0.35))
        if t < S2:
            a = seg_alpha(S1, S2, t); put(with_alpha(TAG, a))
            for i, (ly, y) in enumerate(HOOK):
                p = ease((t-0.25-i*0.35)/0.5)
                sh = Image.new('RGBA', (W, H)); sh.alpha_composite(ly, (0, int((1-p)*60)))
                put(with_alpha(sh, min(p, a)))
            put(with_alpha(SUB, min(ease((t-1.6)/0.5), a)))
        elif t < S3:
            a = seg_alpha(S2, S3, t); put(with_alpha(BTITLE, a))
            for i, ly in enumerate(BUL):
                p = ease((t-S2-0.4-i*1.3)/0.5)
                sh = Image.new('RGBA', (W, H)); sh.alpha_composite(ly, (int((1-p)*-120), 0))
                put(with_alpha(sh, min(p, a)))
        elif t < S4:
            a = seg_alpha(S3, S4, t); put(with_alpha(PHONE, a))
            d2 = Image.new('RGBA', (W, H)); dd = ImageDraw.Draw(d2)
            if BRAND == 'school':
                k = min(4, int((t-S3)/0.6)+1)  # rows appear one by one
                for j in range(max(0, len(topic['rows'][:4]) - k)):
                    y = 470+190+(k+j)*150
                    dd.rounded_rectangle((150, y, W-150, y+120), radius=26, fill=APP + (255,))
            else:
                sec = 5 + int(t-S3); bd = str(sec).zfill(2).translate(str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯'))
                dd.text((W/2, 470+545), f'০০:{bd}', font=bn('Medium', 36), fill=G, anchor='mm')
                for j in range(17):
                    h = 20 + 70*abs(math.sin(t*6 + j*0.7)) * (0.5+0.5*math.sin(j))
                    x = W/2 - 17*14 + j*28
                    dd.rounded_rectangle((x, 470+610-h/2, x+14, 470+610+h/2), radius=7, fill=G)
            put(with_alpha(d2, a))
            p = ease((t-S3-1.6)/0.5)
            sh = Image.new('RGBA', (W, H)); sh.alpha_composite(RES, (0, int((1-p)*80)))
            put(with_alpha(sh, min(p, a)))
        else:
            p = ease((t-S4)/0.6)
            sc = Image.new('RGBA', (W, H)); sc.alpha_composite(CTA, (0, int((1-p)*50)))
            put(with_alpha(sc, p))
        ff.stdin.write(fr.convert('RGB').tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode != 0: sys.exit('ffmpeg failed')

def make_audio(path, dur):
    """Soft synthesized ambient pad (generated here, no third-party music)."""
    sr = 44100; t = np.arange(int(sr*dur)) / sr
    chords = [[220.0, 277.18, 329.63], [196.0, 246.94, 293.66], [174.61, 220.0, 261.63], [196.0, 246.94, 329.63]]
    sig = np.zeros_like(t)
    seg = dur / len(chords)
    for i, ch in enumerate(chords):
        env = np.clip(1 - np.abs((t - (i+0.5)*seg) / (seg*0.75)), 0, 1) ** 0.8
        for f in ch:
            sig += env * (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t)) / 3
    beat = (np.sin(2*np.pi*t*2) > 0.995).astype(float)
    sig += np.convolve(beat, np.exp(-np.arange(2000)/300) * np.sin(2*np.pi*880*np.arange(2000)/sr), 'same') * 0.15
    fade = np.minimum(1, np.minimum(t/1.0, (dur-t)/1.5))
    sig = sig * fade; sig = sig / (np.abs(sig).max() + 1e-9) * 0.35
    st = np.stack([sig, sig], 1)
    import wave
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st*32767).astype('<i2').tobytes())

if __name__ == '__main__':
    topics = json.load(open(sys.argv[1], encoding='utf-8'))
    tp = next(x for x in topics if str(x['id']) == sys.argv[2])
    if len(sys.argv) > 4: set_brand(sys.argv[4])  # optional: 'school' for School Management BD
    render(tp, sys.argv[3])
    print('ok', sys.argv[3])
