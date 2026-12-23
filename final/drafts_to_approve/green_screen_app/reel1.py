import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
S = '/tmp/claude-0/-home-user-satvikmilkfarm/51a259ad-bcec-5f33-8406-91ccad803c37/scratchpad'
D = S + '/gsr'; A = '/home/user/satvikmilkfarm/final/drafts_to_approve/green_screen_app'
F = S + '/farm/fonts/'
W, H = 1080, 1920
PLUM = (0x39, 0x30, 0x45); GOLD = (0xC9, 0xA2, 0x4B); IVORY = (0xFB, 0xF6, 0xEA)

home = cv2.imread(A + '/screen1.png'); prod = cv2.imread(A + '/screen3.png')

# static frame (header + footer) built once with PIL
def frame_bg():
    im = Image.new('RGB', (W, H), PLUM); d = ImageDraw.Draw(im)
    logo = Image.open('/home/user/satvikmilkfarm/source/logo_on_dark.png').convert('RGBA')
    logo.thumbnail((230, 230)); im.paste(logo, ((W - logo.width) // 2, 28), logo)
    f1 = ImageFont.truetype(F + 'Poppins-Bold.ttf', 50)
    d.text((W // 2, 1690), 'Fresh from our farm', font=f1, fill=GOLD, anchor='mm')
    f2 = ImageFont.truetype(F + 'Poppins-Medium.ttf', 38)
    d.text((W // 2, 1760), 'satvikmilkfarm.com', font=f2, fill=IVORY, anchor='mm')
    f3 = ImageFont.truetype(F + 'Poppins-Regular.ttf', 32)
    d.text((W // 2, 1820), 'WhatsApp 82007 18103  ·  Vapi & Valsad', font=f3, fill=IVORY, anchor='mm')
    d.rectangle([0, 283, W, 286], fill=GOLD); d.rectangle([0, 1634, W, 1637], fill=GOLD)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
BG = frame_bg()

def order(pts):
    pts = pts[np.argsort(pts[:, 1])]
    top = pts[:2][np.argsort(pts[:2, 0])]; bot = pts[2:][np.argsort(pts[2:, 0])]
    return np.float32([top[0], top[1], bot[1], bot[0]])

cap = cv2.VideoCapture(D + '/r1.mp4')
out = cv2.VideoWriter(D + '/r1_v.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30, (W, H))
G0, G1 = 54, 130; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    f = fr.astype(np.float32)
    b, g, r = f[..., 0], f[..., 1], f[..., 2]
    gness = g - np.maximum(r, b)
    a = np.clip((gness - 40) / 60, 0, 1)
    if a.sum() > 1500:
        bin_ = (a > 0.5).astype(np.uint8)
        cs, _ = cv2.findContours(bin_, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        c = max(cs, key=cv2.contourArea)
        box = order(cv2.boxPoints(cv2.minAreaRect(c)))
        # extend 4 px so edges are covered
        ctr = box.mean(0); box = ctr + (box - ctr) * 1.03
        wq = np.linalg.norm(box[1] - box[0]); hq = np.linalg.norm(box[3] - box[0])
        t = (i - G0) / max(1, (G1 - G0))
        src_img = home if t < 0.5 else prod
        sh, sw = src_img.shape[:2]
        # cover-fit the app screen to the quad's aspect, anchored at the top
        asp = wq / hq
        if sw / sh > asp:
            cw = int(sh * asp); x0 = (sw - cw) // 2; crop = src_img[:, x0:x0 + cw]
        else:
            ch = int(sw / asp); crop = src_img[:ch]
        chh, cww = crop.shape[:2]
        M = cv2.getPerspectiveTransform(np.float32([[0, 0], [cww, 0], [cww, chh], [0, chh]]), box)
        warp = cv2.warpPerspective(crop, M, (fr.shape[1], fr.shape[0]), flags=cv2.INTER_CUBIC).astype(np.float32)
        a3 = cv2.GaussianBlur(a, (3, 3), 0)[..., None]
        # despill the remaining edge
        g2 = np.minimum(g, np.maximum(r, b)); f[..., 1] = g2
        f = f * (1 - a3) + warp * a3
    band = np.clip(f, 0, 255).astype(np.uint8)[389:889, 200:600]
    up = cv2.resize(band, (1080, 1350), interpolation=cv2.INTER_CUBIC)
    blur = cv2.GaussianBlur(up, (0, 0), 1.2); up = cv2.addWeighted(up, 1.5, blur, -0.5, 0)
    o = BG.copy(); o[286:1636] = up
    out.write(o); i += 1
out.release(); print('frames', i)
