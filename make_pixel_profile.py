"""Pixel-art GitHub banner + avatar.  Needs: pip install pillow
Usage: python make_pixel_profile.py --title "YOUR NAME" --subtitle "WHAT YOU DO"
Title fits up to 17 characters, subtitle up to 36. Letters, digits and basic punctuation."""
import argparse, math, random
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser()
ap.add_argument("--title", default="HELLO, WORLD")
ap.add_argument("--subtitle", default="WELCOME TO MY PROFILE")
a = ap.parse_args()
TITLE, SUB = a.title[:17], a.subtitle[:36]
W, H, S, CELL, COLS = 320, 128, 4, 8, 40
hx = lambda s: tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
INK, CREAM, SHADE, ORANGE = map(hx, ("0b1220", "f4e6c3", "b59f7c", "ee7f4b"))
SKY = [hx(c) for c in ("0e1a30", "16304a", "23506a", "4a8080", "e0a878")]
FAR, NEAR, CLOUD = hx("1b4258"), hx("143248"), hx("3a6c7c")
GREEN = [hx(c) for c in ("0e4429", "006d32", "26a641", "39d353")]
GLOW, SCREEN = hx("7ee787"), hx("0f2f33")
# classic 5x7 font, column bytes, ASCII 32..122
F = bytes.fromhex(
"0000000000" "00005f0000" "0007000700" "147f147f14" "242a7f2a12" "2313086462" "3649562050" "0008070300"
"001c224100" "0041221c00" "2a1c7f1c2a" "08083e0808" "0080703000" "0808080808" "0000606000" "2010080402"
"3e5149453e" "00427f4000" "7249494946" "2141494d33" "1814127f10" "2745454539" "3c4a494931" "4121110907"
"3649494936" "464949291e" "0000140000" "0040340000" "0008142241" "1414141414" "0041221408" "0201590906"
"3e415d594e" "7c1211127c" "7f49494936" "3e41414122" "7f4141413e" "7f49494941" "7f09090901" "3e41415173"
"7f0808087f" "00417f4100" "2040413f01" "7f08142241" "7f40404040" "7f021c027f" "7f0408107f" "3e4141413e"
"7f09090906" "3e4151215e" "7f09192946" "2649494932" "03017f0103" "3f4040403f" "1f2040201f" "3f4038403f"
"6314081463" "0304780403" "6159494d43" "007f414141" "0204081020" "004141417f" "0402010204" "4040404040"
"0001020400" "2054545478" "7f48444438" "3844444420" "384444487f" "3854545418" "087e090102" "18a4a4a47c"
"7f08040478" "00447d4000" "4080847d00" "7f10284400" "00417f4000" "7c04180478" "7c08040478" "3844444438"
"fc24242418" "18242424fc" "7c08040408" "4854545420" "043f444020" "3c4040207c" "1c2040201c" "3c4030403c"
"4428102844" "1ca0a0a07c" "4464544c44")
def text(d, x, y, s, col, k=1):
    for ch in s:
        i = ord(ch) - 32
        if not 0 <= i < 91: i = 31
        for cx in range(5):
            for cy in range(8):
                if F[i*5+cx] >> cy & 1:
                    d.rectangle((x+cx*k, y+cy*k, x+cx*k+k-1, y+cy*k+k-1), fill=col)
        x += 6*k
tw = lambda s, k=1: len(s)*6*k - k
BAYER = [[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
def sky(w, h, horizon):
    im = Image.new("RGB", (w, h)); p = im.load()
    for y in range(h):
        t = min(y/horizon, 1)**1.25*(len(SKY)-1); i = min(int(t), len(SKY)-2); f = t-i
        f = max(0, min(1, (f-.3)/.4))
        for x in range(w):
            p[x, y] = SKY[i+1] if f > (BAYER[y%4][x%4]+.5)/16 else SKY[i]
    return im
random.seed(11)
HT = [2,2,2,3,3,3,3,2,2,2,2,1,1,1,2,2,2,3,3,3,4,4,4,4,3,3,3,2,2,2,2,2,3,3,3,2,2,1,1,2]
LV = [[random.choice([2,3,3] if r == 0 else [0,1,1,2,2,3]) for r in range(5)] for _ in HT]
COINS = [4,5,9,16,18,21,22,25,30,33,38]
STARS = [(random.randrange(W), random.randrange(4, 62), random.randrange(32)) for _ in range(46)]
base = sky(W, H, 86); d = ImageDraw.Draw(base)
MX, MY = 292, 46
for y in range(-11, 12):
    for x in range(-11, 12):
        if x*x+y*y <= 122: base.putpixel((MX+x, MY+y), CREAM if (x+3)**2+(y+2)**2 <= 104 else hx("d9c08f"))
for x, y, r in ((-4,-3,2),(3,3,1),(-2,5,1),(4,-5,1)): d.rectangle((MX+x, MY+y, MX+x+r, MY+y+r), fill=hx("d9c08f"))
# parallax ridges repeat every 160 px, so half-speed scrolling loops exactly
def ridge(off, col, by, terms):
    for x in range(W):
        u = 2*math.pi*((x+off) % 160)/160
        y = by-sum(A*math.sin(n*u+q) for n, A, q in terms)
        d.line((x, int(y)//2*2, x, H), fill=col)
BOT = ["..kkkkkkkkkkkk..", ".kccccccccccccs.", ".kcddddddddddck.", ".kcddddddddddck.", ".kcdddgddgdddck.",
       ".kcdddgddgdddck.", ".kcddddddddddck.", ".kcddddggggddck.", ".kcddddddddddck.", ".ksssssssssosk..",
       "..kkkkkkkkkkkk..", "....kccccck....."]
LEGS = [["....kk..kk......","...kok...kok....","...kk.....kk...."], [".....kkkk.......",".....kokok......",".....kk.kk......"],
        ["......kkk.......","......kok.......","......kkk......."], [".....kkkk.......","....kokkok......","....kk..kk......"]]
AIR = ["....kk...kk.....","...kok....kok...","...kk.....kk...."]
PAL = dict(k=INK, c=CREAM, s=SHADE, d=SCREEN, g=GLOW, o=ORANGE)
def sprite(x, y, rows):
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in PAL: d.point((x+i, y+j), PAL[ch])
top = lambda wx: H-HT[int(wx//CELL) % COLS]*CELL
BX, FR = 72, W//2
def ground(sc): return min(top(sc+BX+3), top(sc+BX+12))
G = [ground(f*2) for f in range(FR)]
# blend an arc over each step, so the bot leaps rather than snaps
Y, AIRB = [float(v) for v in G], [False]*FR
for f in range(FR):
    if G[f] != G[f-1]:
        up = G[f] < G[f-1]; n = 14; s0 = f-9 if up else f-2
        y0, y1 = G[f-1], G[f]
        for i in range(1, n):
            t = i/n; k = (s0+i) % FR
            Y[k] = min(Y[k] if AIRB[k] else 999, y0+(y1-y0)*t-(15 if up else 7)*4*t*(1-t)); AIRB[k] = True
frames = []
for f in range(FR):
    im = base.copy(); d = ImageDraw.Draw(im); sc = f*2
    for x, y, ph in STARS:
        if abs(x-MX) < 14 and abs(y-MY) < 14: continue
        if (f//5+ph) % 32 > 3: d.point((x, y), CREAM if ph % 3 == 0 else hx("7fa6a8"))
    ridge(f//2, FAR, 88, ((2,6,0),(4,4,1),(6,2,2)))  # even harmonics: 80 px period
    ridge(f, NEAR, 98, ((2,6,2),(3,4,0),(7,1.5,1)))
    for c in range(COLS):
        x0 = c*CELL-sc
        for x in (x0, x0+W):
            if -CELL < x < W:
                y = H-HT[c]*CELL
                d.rectangle((x, y, x+7, H), fill=INK)
                for r in range(HT[c]):
                    col = GREEN[LV[c][r]]; yy = y+r*CELL
                    d.rectangle((x, yy, x+6, yy+6), fill=col)
                    if r == 0: d.line((x, yy, x+6, yy), fill=GLOW)
    score = 0
    for c in COINS:
        cx = c*CELL+4-sc; hit = c*CELL+4-(BX+8)       # world scroll at pickup
        if hit < 0: hit += W
        dt = sc-hit
        if dt >= 0: score += 1
        for x in (cx, cx+W):
            if not -8 < x < W+8: continue
            y = H-HT[c]*CELL-11+(1 if (f//10+c) % 2 else 0)
            if x > BX+8:
                w = (3, 2, 0, 2)[(f//5+c) % 4]
                d.rectangle((x-w-1, y-3, x+w+1, y+3), fill=INK); d.rectangle((x-w, y-3, x+w, y+3), fill=ORANGE)
                d.rectangle((x-w, y-4, x+w, y-4), fill=INK); d.rectangle((x-w, y+4, x+w, y+4), fill=INK)
                if w > 1: d.rectangle((x-w+2, y-1, x+w-2, y+1), fill=CREAM)
            elif 0 <= dt < 20 and x > BX-40: text(d, BX+3, y-16-dt//2, "+1", CREAM)
    legs = AIR if AIRB[f] else LEGS[f//3 % 4]
    y = round(Y[f])-15+(1 if not AIRB[f] and f//3 % 2 else 0)
    b = [r.replace("g", "d") if f % 80 < 4 and j in (4,) else r for j, r in enumerate(BOT)]
    sprite(BX, y, b[:12]); sprite(BX, round(Y[f])-3, legs)
    text(d, 8, 7, "SCORE %04d" % (score*100), CREAM); s = "LEVEL 01"
    text(d, W-8-tw(s), 7, s, CREAM)
    k = 3 if tw(TITLE, 3) <= 236 else 2
    x, y = (W-tw(TITLE, k))//2, (20 if k == 3 else 24) - (0 if TITLE.isupper() else 2)
    for o in range(k, 0, -1): text(d, x+o, y+o, TITLE, INK, k)
    text(d, x, y, TITLE, CREAM, k)
    s = "> "+SUB; x = (W-tw(s)-6)//2; n = min(len(s), 2+f//2)
    text(d, x+1, 50, s[:n], INK); text(d, x, 49, s[:n], GLOW)
    if n < len(s) or f//10 % 2: d.rectangle((x+n*6, 49, x+n*6+4, 55), fill=GLOW)
    frames.append(im)
strip = Image.new("RGB", (W, H*4)); [strip.paste(frames[i*40], (0, H*i)) for i in range(4)]
pal = strip.quantize(64, dither=0)
up = lambda im, s: im.resize((im.width*s, im.height*s), 0)
q = [up(x.quantize(palette=pal, dither=0), S) for x in frames]
q[0].save("github-banner.gif", save_all=True, append_images=q[1:], duration=50, loop=0, optimize=False)
up(frames[70], S).save("github-banner.png")
# avatar: the bot up close, kept inside GitHub's circular crop
N = 48; im = sky(N, N, 44); d = ImageDraw.Draw(im); R = lambda *b, c: d.rectangle(b, fill=c)
R(0,N-8,N,N, c=INK)
for c in range(6):
    h = (3,2,2,1,2,3)[c]
    R(c*8, N-h*8-1, c*8+7, N, c=INK)
    for r in range(h): R(c*8, N-(h-r)*8, c*8+6, N-(h-r)*8+6, c=GREEN[LV[c][r]])
for x, y in ((14,5),(33,4),(6,18),(42,17),(24,3)): d.point((x, y), CREAM)
R(10,10,37,33, c=INK); R(9,11,38,32, c=INK); R(10,11,37,32, c=CREAM); R(10,30,37,32, c=SHADE); R(36,12,37,32, c=SHADE)
R(12,13,34,28, c=INK); R(13,14,33,27, c=SCREEN); R(14,15,17,15, c=hx("2b5a5c")); R(14,16,14,17, c=hx("2b5a5c"))
R(18,17,19,20, c=GLOW); R(27,17,28,20, c=GLOW); R(20,24,26,24, c=GLOW); R(19,23,19,23, c=GLOW); R(27,23,27,23, c=GLOW)
R(31,31,33,31, c=ORANGE); R(12,31,18,31, c=INK)
R(17,34,30,40, c=INK); R(18,34,29,39, c=CREAM); R(18,38,29,39, c=SHADE); R(22,35,25,37, c=ORANGE)
R(12,35,16,38, c=INK); R(13,36,16,37, c=CREAM); R(31,35,35,38, c=INK); R(31,36,34,37, c=CREAM)
R(18,40,22,46, c=INK); R(19,40,21,44, c=ORANGE); R(25,40,29,46, c=INK); R(26,40,28,44, c=ORANGE)
up(im, 20).save("github-avatar.png")
sheet = Image.new("RGB", (W*2, H*4)); [sheet.paste(frames[i*20], (i%2*W, i//2*H)) for i in range(8)]
up(sheet, 2).save("/tmp/sheet.png")
