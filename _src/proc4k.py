# Ảnh sản phẩm "studio": AI x4 (Real-ESRGAN) -> tách nền (rembg isnet) -> cân màu theo nền vải -> dọn vụn -> nền kem + bóng mềm.
# Dùng: python proc4k.py <src_index> <name> <aspect W:H> [fill] [mode]
#   mode: cut (tách nền, mặc định) | crop (giữ nguyên khung, chỉ làm nét + cân màu)
import os, sys, subprocess, numpy as np, cv2
from PIL import Image, ImageOps, ImageFilter
from rembg import remove, new_session

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\Users\ANC\Downloads\ANH BAN CHAI"
ESR = os.path.join(HERE, 'esrgan', 'bin', 'realesrgan-ncnn-vulkan.exe')
WORK = os.path.join(HERE, 'work'); os.makedirs(WORK, exist_ok=True)
MASTER = r"D:\CLAUDE CODE AT\TMĐT\fluxecomshop-web\anh-4k"; os.makedirs(MASTER, exist_ok=True)
WEB = os.path.join(HERE, '..', 'site', 'www', 'img')
BG = np.array([243, 239, 233], np.float32)          # --soft của web (#f3efe9)
SESSION = None

def load(idx):
    fs = sorted(os.listdir(SRC))
    return ImageOps.exif_transpose(Image.open(os.path.join(SRC, fs[idx - 1]))).convert('RGB')   # bỏ EXIF/GPS

def esrgan(im, tag):
    a, b = os.path.join(WORK, tag + '_in.png'), os.path.join(WORK, tag + '_x4.png')
    if not os.path.exists(b):
        im.save(a)
        subprocess.run([ESR, '-i', a, '-o', b, '-n', 'realesrgan-x4plus', '-t', '256'], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return Image.open(b).convert('RGB')

def alpha_of(im):
    global SESSION
    SESSION = SESSION or new_session('isnet-general-use')
    cut = remove(im, session=SESSION, alpha_matting=True, alpha_matting_foreground_threshold=235, alpha_matting_background_threshold=20, alpha_matting_erode_size=6)
    a = np.array(cut)[:, :, 3].astype(np.float32) / 255
    # dọn vụn: giữ các mảng lớn (>= 2% mảng lớn nhất)
    m = (a > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        big = st[1:, cv2.CC_STAT_AREA].max()
        keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 0.02 * big
        solid = keep[lab]
        grow = cv2.dilate(solid.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        a = a * grow
    return a


def clean_cloth(f, a):
    """Vải xám lọt qua khe lông/viền mép -> trong suốt; khử màu nền ở mép bán trong suốt."""
    bgm = a < 0.03
    bg = np.median(f[bgm], 0) if bgm.sum() > 1000 else np.array([70, 72, 72], np.float32)
    dist = np.linalg.norm(f - bg, axis=2)
    lum, bgl = f.mean(2), bg.mean()
    cloth = np.clip((38 - dist) / 22, 0, 1) * (lum < bgl + 30)          # gần màu vải & tối
    cloth = cv2.GaussianBlur(cloth.astype(np.float32), (0, 0), 1.2)
    a = a * (1 - cloth)
    # khe giữa chùm lông: điểm ít màu + tối hơn lông trắng -> pha trộn lông/vải, tách theo độ sáng
    sat = f.max(2) - f.min(2)
    white = np.percentile(lum[a > 0.6], 97) if (a > 0.6).sum() > 100 else 230
    t = np.clip((lum - bgl) / max(white - bgl, 1), 0, 1)              # 0 = vải, 1 = lông
    gap = (sat < 28) & (lum < bgl + 0.62 * (white - bgl)) & (a > 0.3)
    gap = cv2.morphologyEx(gap.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(bool)
    a = np.where(gap, a * np.clip(t * 1.6, 0, 1), a)
    # khử nhiễm màu nền ở mép: F = (I - (1-a)*B) / a
    ae = np.clip(a, 0.15, 1)[:, :, None]
    f = np.where(((a > 0.02) & (a < 0.98))[:, :, None], (f - (1 - ae) * bg) / ae, f)
    return np.clip(a, 0, 1), np.clip(f, 0, 255)

def balance(rgb, a):
    """Cân trắng theo nền vải (xám trung tính) + kéo dải sáng trên phần sản phẩm."""
    f = rgb.astype(np.float32)
    bgm = a < 0.05
    if bgm.sum() > 1000:
        mean = f[bgm].mean(0); gain = mean.mean() / np.maximum(mean, 1)
        gain = 1 + (gain - 1) * 0.45
        f = f * gain
    fg = a > 0.6
    lum = f[fg].mean(1)
    lo, hi = np.percentile(lum, 0.3), np.percentile(lum, 99.8)
    k = 0.5
    f = f * (1 - k) + ((f - lo) / max(hi - lo, 1) * 242 + 8) * k
    # bão hoà +6%
    g = f.mean(2, keepdims=True); f = g + (f - g) * 0.97
    return np.clip(f, 0, 255)

def compose(rgb, a, aspect, fill, long_side=3840):
    ys, xs = np.where(a > 0.08)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    Hs, Ws = a.shape; e = int(0.004 * max(Hs, Ws))
    touch = {'top': y0 <= e, 'bottom': y1 >= Hs - 1 - e, 'left': x0 <= e, 'right': x1 >= Ws - 1 - e}
    pad = 6
    y0, x0 = max(0, y0 - pad), max(0, x0 - pad); y1, x1 = min(a.shape[0], y1 + pad), min(a.shape[1], x1 + pad)
    rgb, a = rgb[y0:y1, x0:x1], a[y0:y1, x0:x1]
    rgb_full, a_full = rgb, a
    aw, ah = aspect
    W, H = (long_side, round(long_side * ah / aw)) if aw >= ah else (round(long_side * aw / ah), long_side)
    s = min(W * fill / rgb.shape[1], H * fill / rgb.shape[0])
    nw, nh = int(rgb.shape[1] * s), int(rgb.shape[0] * s)
    rgb = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
    a = np.clip(cv2.resize(a, (nw, nh), interpolation=cv2.INTER_LINEAR), 0, 1)
    if touch['bottom'] or touch['top'] or touch['left'] or touch['right']:
        s = max(s, min(W * 0.92 / rgb_full.shape[1], H * 0.92 / rgb_full.shape[0]))
        nw, nh = int(rgb_full.shape[1] * s), int(rgb_full.shape[0] * s)
        rgb = cv2.resize(rgb_full, (nw, nh), interpolation=cv2.INTER_AREA); a = np.clip(cv2.resize(a_full, (nw, nh)), 0, 1)
    ox, oy = (W - nw) // 2, int((H - nh) * 0.46)
    if touch['bottom']: oy = H - nh
    if touch['top']: oy = 0
    if touch['right']: ox = W - nw
    if touch['left']: ox = 0
    # nền kem, sáng hơn nhẹ ở giữa
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
    canvas = BG[None, None, :] * (1.025 - 0.07 * np.clip(r, 0, 1))[:, :, None]
    canvas = np.clip(canvas, 0, 255)
    full = np.zeros((H, W), np.float32); full[oy:oy + nh, ox:ox + nw] = a
    D = max(W, H)
    def shadow(sigma_frac, dy_frac, opacity):
        sh = np.zeros_like(full); k0 = int(D * dy_frac); sh[k0:] = full[:H - k0]
        k = int(D * sigma_frac) | 1
        return cv2.GaussianBlur(sh, (0, 0), sigmaX=D * sigma_frac) * opacity
    sh = 1 - (1 - shadow(0.018, 0.010, 0.20)) * (1 - shadow(0.004, 0.003, 0.28))
    tint = np.array([92, 78, 64], np.float32)                     # bóng ấm, không đen xỉn
    canvas = canvas * (1 - sh[:, :, None]) + tint * sh[:, :, None]
    fg = np.zeros((H, W, 3), np.float32); fg[oy:oy + nh, ox:ox + nw] = rgb
    out = canvas * (1 - full[:, :, None]) + fg * full[:, :, None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def crop_mode(rgb, box, aspect, long_side=3840):
    x0, y0, x1, y1 = box
    H0, W0 = rgb.shape[:2]
    c = rgb[int(y0 * H0):int(y1 * H0), int(x0 * W0):int(x1 * W0)]
    aw, ah = aspect
    W, H = (long_side, round(long_side * ah / aw)) if aw >= ah else (round(long_side * aw / ah), long_side)
    s = max(W / c.shape[1], H / c.shape[0]); c = cv2.resize(c, (int(c.shape[1] * s) + 1, int(c.shape[0] * s) + 1), interpolation=cv2.INTER_LANCZOS4)
    oy, ox = (c.shape[0] - H) // 2, (c.shape[1] - W) // 2
    return Image.fromarray(np.clip(c[oy:oy + H, ox:ox + W], 0, 255).astype(np.uint8))

def save_all(img, name):
    img.save(os.path.join(MASTER, name + '.png'), optimize=True)                    # bản gốc 4K
    img.convert('RGB').save(os.path.join(MASTER, name + '.jpg'), quality=94)       # dùng cho sàn
    for w, suf, q in [(480, '-480', 80), (960, '', 82), (1600, '-1600', 80)]:
        im = img.resize((w, round(img.height * w / img.width)), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=40, threshold=2))
        im.save(os.path.join(WEB, f'{name}{suf}.webp'), 'WEBP', quality=q, method=6)
    sizes = [os.path.getsize(os.path.join(WEB, f'{name}{s}.webp')) // 1024 for s in ('-480', '', '-1600')]
    print(name, img.size, 'web KB 480/960/1600 =', sizes)

if __name__ == '__main__':
    idx, name, asp = int(sys.argv[1]), sys.argv[2], tuple(map(int, sys.argv[3].split(':')))
    fill = float(sys.argv[4]) if len(sys.argv) > 4 else 0.78
    mode = sys.argv[5] if len(sys.argv) > 5 else 'cut'
    im = load(idx)
    lz = im.resize((im.width*4, im.height*4), Image.LANCZOS)
    big = Image.blend(lz, esrgan(im, f'{idx:02d}'), 0.6)
    if mode == 'cut':
        a_small = alpha_of(im)
        a = cv2.resize(a_small, big.size, interpolation=cv2.INTER_CUBIC)
        a = np.clip((a - 0.5) * 1.15 + 0.5, 0, 1)                                     # mép gọn hơn sau khi phóng
        a = cv2.GaussianBlur(cv2.erode(a, np.ones((5, 5), np.uint8)), (0, 0), 1.6)   # co mép 2px + làm mềm: hết viền
        a, src = clean_cloth(np.array(big).astype(np.float32), a)
        rgb = balance(src, a)
        save_all(compose(rgb, a, asp, fill), name)
    else:
        box = tuple(map(float, mode.split(',')))
        a_small = alpha_of(im); a = cv2.resize(a_small, big.size)
        rgb = balance(np.array(big).astype(np.float32), np.ones_like(a))  # chỉ kéo dải sáng
        save_all(crop_mode(rgb, box, asp), name)
