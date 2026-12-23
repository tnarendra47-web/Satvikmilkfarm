import cv2, numpy as np
from PIL import Image
S = '/tmp/claude-0/-home-user-satvikmilkfarm/51a259ad-bcec-5f33-8406-91ccad803c37/scratchpad'
P = '/home/user/satvikmilkfarm/final/drafts_to_approve/green_screen_app/products/'
OUT = S + '/gsr/cut/'
import os; os.makedirs(OUT, exist_ok=True)
U = '/root/.claude/uploads/51a259ad-bcec-5f33-8406-91ccad803c37/97ef1d73-image.jpg'

order = ['o-gir-milk', 'o-full-fat-milk', 'p-low-fat-milk', 'o-buffalo-milk', 'p-cow-ghee', 'p-buffalo-ghee',
         'o-malai-paneer', 'p-low-fat-paneer', 'p-full-fat-curd', 'p-non-fat-curd', 'p-lassi', 'p-malai-lassi',
         'p-chaas', 'p-masala-chaas', 'p-soy-milk', 'p-tofu', 'sambrani-cups', 'p-vermicompost']

def cutout(bgr, TOL=14):
    h, w = bgr.shape[:2]
    m = np.zeros((h + 2, w + 2), np.uint8)
    img = bgr.copy()
    flags = 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8)
    for (x, y) in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]:
        if m[y + 1, x + 1] == 0:
            cv2.floodFill(img, m, (x, y), 0, (TOL, TOL, TOL), (TOL, TOL, TOL), flags)
    bgm = m[1:-1, 1:-1]
    a = 255 - bgm
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    a = cv2.GaussianBlur(a, (3, 3), 0)
    rgba = cv2.cvtColor(bgr, cv2.COLOR_BGR2BGRA); rgba[..., 3] = a
    ys, xs = np.where(a > 20)
    return rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

n = 0
for k in order:
    im = cv2.imread(P + k + '.webp')
    if k == 'sambrani-cups':   # a full poster, keep it as a rounded card
        c = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
    else:
        c = cutout(im, 3 if 'curd' in k else 14)
    cv2.imwrite(f'{OUT}{n:02d}_{k}.png', c); n += 1
app = cv2.imread(U)
for name, (x0, y0, x1, y1) in [('dung-cake', (392, 388, 612, 572)), ('dung-powder', (98, 1012, 318, 1198))]:
    c = cutout(app[y0:y1, x0:x1])
    c = cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(f'{OUT}{n:02d}_{name}.png', c); n += 1
print(n)
