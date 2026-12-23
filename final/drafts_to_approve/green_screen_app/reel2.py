import cv2, numpy as np, glob
from PIL import Image, ImageDraw, ImageFont
S = '/tmp/claude-0/-home-user-satvikmilkfarm/51a259ad-bcec-5f33-8406-91ccad803c37/scratchpad'
D = S + '/gsr'; F = S + '/farm/fonts/'
W, H = 1080, 1920
PLUM = (0x39, 0x30, 0x45); PLUM2 = (0x50, 0x43, 0x60); GOLD = (0xC9, 0xA2, 0x4B); IVORY = (0xFB, 0xF6, 0xEA)
TW, TH = 1280, 720
ROW_H = 608                      # 1280x720 scaled to 1080 wide
ROWS_Y = [330, 330 + ROW_H + 24]

prods = [Image.open(f).convert('RGBA') for f in sorted(glob.glob(D + '/cut/*.png'))]
N = len(prods)

def content(slots, idxs):
    """Ivory panel, 1280x720, one product centred in each (x0,x1) slot."""
    im = Image.new('RGB', (TW, TH), IVORY)
    for (x0, x1), k in zip(slots, idxs):
        p = prods[k % N].copy()
        p.thumbnail((int((x1 - x0) * 0.9), 600), Image.LANCZOS)
        im.paste(p, (x0 + (x1 - x0 - p.width) // 2, (TH - p.height) // 2), p)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR).astype(np.float32)

bars = [(28, 211), (236, 419), (444, 627), (652, 835), (856, 1039), (1060, 1245)]
thirds = [(20, 427), (427, 853), (853, 1260)]
# 2 rows x (6 + 3 + 3 + 3) = 30 slots for 20 products, so the first 10 come back once
seq = list(range(N)) + list(range(N))
plan = {}
c = 0
for r in range(2):
    plan[(r, 'A')] = content(bars, seq[c:c + 6]); c += 6
for ph in 'BCD':
    for r in range(2):
        plan[(r, ph)] = content(thirds, seq[c:c + 3]); c += 3

def phase(i):
    return 'A' if i < 66 else 'B' if i < 103 else 'C' if i < 138 else 'D'

def bg():
    im = Image.new('RGB', (W, H), PLUM); d = ImageDraw.Draw(im)
    for y in range(H):  # soft vertical gradient
        t = y / H; col = tuple(int(PLUM[k] * (1 - t) + PLUM2[k] * t) for k in range(3))
        d.line([(0, y), (W, y)], fill=col)
    logo = Image.open('/home/user/satvikmilkfarm/source/logo_on_dark.png').convert('RGBA')
    logo.thumbnail((200, 200)); im.paste(logo, ((W - logo.width) // 2, 20), logo)
    f1 = ImageFont.truetype(F + 'Poppins-ExtraBold.ttf', 58)
    d.text((W // 2, 268), 'Our Farm Products', font=f1, fill=GOLD, anchor='mm')
    f2 = ImageFont.truetype(F + 'Poppins-Bold.ttf', 46)
    d.text((W // 2, 1690), 'Milk · Ghee · Paneer · Curd', font=f2, fill=IVORY, anchor='mm')
    f3 = ImageFont.truetype(F + 'Poppins-Medium.ttf', 40)
    d.text((W // 2, 1762), 'satvikmilkfarm.com', font=f3, fill=GOLD, anchor='mm')
    f4 = ImageFont.truetype(F + 'Poppins-Regular.ttf', 34)
    d.text((W // 2, 1822), 'WhatsApp 82007 18103  ·  Vapi & Valsad', font=f4, fill=IVORY, anchor='mm')
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR).astype(np.float32)
BG = bg()
GOLD_BGR = np.float32(GOLD[::-1])

cap = cv2.VideoCapture(D + '/r2.mp4')
out = cv2.VideoWriter(D + '/r2_v.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30, (W, H))
i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    f = fr.astype(np.float32)
    b, g, r = f[..., 0], f[..., 1], f[..., 2]
    ag = np.clip(((g - np.maximum(r, b)) - 40) / 60, 0, 1)            # green -> product
    aw = np.clip((np.minimum(np.minimum(r, g), b) - 150) / 60, 0, 1)  # white bar -> gold
    o = BG.copy()
    for rr, y in enumerate(ROWS_Y):
        cont = plan[(rr, phase(i))]
        layer = cont * ag[..., None] + GOLD_BGR * aw[..., None]
        alpha = np.clip(ag + aw, 0, 1)[..., None]
        layer = cv2.resize(layer, (W, ROW_H), interpolation=cv2.INTER_AREA)
        alpha = cv2.resize(alpha, (W, ROW_H), interpolation=cv2.INTER_AREA)[..., None]
        reg = o[y:y + ROW_H]
        o[y:y + ROW_H] = reg * (1 - alpha) + layer
    out.write(np.clip(o, 0, 255).astype(np.uint8)); i += 1

# end card: all 20 products in a grid, 2.3 s
im = Image.fromarray(cv2.cvtColor(np.clip(BG, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB))
d = ImageDraw.Draw(im)
d.rounded_rectangle([40, 330, W - 40, 1590], 36, fill=IVORY)
cols, rows = 5, 4; cw = (W - 120) / cols; ch = 1220 / rows
for k, p in enumerate(prods):
    q = p.copy(); q.thumbnail((int(cw * 0.86), int(ch * 0.86)), Image.LANCZOS)
    cx = 60 + (k % cols) * cw + cw / 2; cy = 345 + (k // cols) * ch + ch / 2
    im.paste(q, (int(cx - q.width / 2), int(cy - q.height / 2)), q)
end = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
for j in range(int(30 * 2.3)):
    a = min(1, j / 8)
    out.write(cv2.addWeighted(end, a, np.zeros_like(end) + BG.astype(np.uint8), 1 - a, 0)); i += 1
out.release(); print('frames', i)
