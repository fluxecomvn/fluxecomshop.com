# Ảnh thẻ sản phẩm kiểu studio: tách nền -> đặt 1 hoặc nhiều sản phẩm lên nền kem, bóng mềm. Xuất 1600/960/480 + bản 4K.
import os, sys, subprocess, numpy as np, cv2
from PIL import Image, ImageOps, ImageFilter
from rembg import remove, new_session
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = r"C:\Users\ANC\Downloads\ANH BAN CHAI"
ESR = os.path.join(HERE, 'esrgan', 'bin', 'realesrgan-ncnn-vulkan.exe')
WORK = os.path.join(HERE, 'work'); WEB = os.path.join(HERE, '..', 'site', 'www', 'img')
MASTER = r"D:\CLAUDE CODE AT\TMĐT\fluxecomshop-web\anh-4k"
SESSION = new_session('isnet-general-use')
BG = np.array([243, 239, 233], np.float32)

def up4(im, tag):
    a, b = os.path.join(WORK, tag + '_in.png'), os.path.join(WORK, tag + '_x4.png')
    if not os.path.exists(b):
        im.save(a); subprocess.run([ESR, '-i', a, '-o', b, '-n', 'realesrgan-x4plus', '-t', '256'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return Image.blend(im.resize((im.width * 4, im.height * 4), Image.LANCZOS), Image.open(b).convert('RGB'), 0.6)

def cutout(im, tag):
    """Trả về RGBA đã cắt sát, độ phân giải x4."""
    im = im.convert('RGB')
    a = np.array(remove(im, session=SESSION, alpha_matting=True, alpha_matting_foreground_threshold=235,
                        alpha_matting_background_threshold=20, alpha_matting_erode_size=6))[:, :, 3].astype(np.float32) / 255
    m = (a > 0.5).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        keep = np.zeros(n, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 0.03 * st[1:, cv2.CC_STAT_AREA].max()
        a = a * (cv2.dilate(keep[lab].astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
    big = up4(im, tag)
    A = cv2.resize(a, big.size, interpolation=cv2.INTER_CUBIC)
    A = cv2.GaussianBlur(cv2.erode(np.clip((A - .5) * 1.15 + .5, 0, 1), np.ones((5, 5), np.uint8)), (0, 0), 1.4)
    rgb = np.array(big).astype(np.float32)
    ys, xs = np.where(A > .06); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return np.dstack([rgb, A * 255])[y0:y1, x0:x1]

def scene(layers, S=3840):
    """layers: list of (rgba, cx, cy, height_frac). Nền kem + bóng mềm 2 lớp."""
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    r = np.sqrt(((xx - S / 2) / S) ** 2 + ((yy - S * .45) / S) ** 2)
    canvas = np.clip(BG[None, None] * (1.03 - .08 * np.clip(r, 0, 1))[:, :, None], 0, 255)
    for rgba, cx, cy, hf in layers:
        h = int(S * hf); w = int(rgba.shape[1] * h / rgba.shape[0])
        L = cv2.resize(rgba, (w, h), interpolation=cv2.INTER_AREA)
        x0, y0 = int(cx * S - w / 2), int(cy * S - h / 2)
        full = np.zeros((S, S), np.float32); fg = np.zeros((S, S, 3), np.float32)
        xs, ys = max(0, x0), max(0, y0); xe, ye = min(S, x0 + w), min(S, y0 + h)
        full[ys:ye, xs:xe] = L[ys - y0:ye - y0, xs - x0:xe - x0, 3] / 255
        fg[ys:ye, xs:xe] = L[ys - y0:ye - y0, xs - x0:xe - x0, :3]
        def sh(sig, dy, op):
            t = np.zeros_like(full); k = int(S * dy); t[k:] = full[:S - k]
            return cv2.GaussianBlur(t, (0, 0), S * sig) * op
        s = 1 - (1 - sh(.022, .014, .22)) * (1 - sh(.005, .004, .26))
        canvas = canvas * (1 - s[:, :, None]) + np.array([92, 78, 64], np.float32) * s[:, :, None]
        canvas = canvas * (1 - full[:, :, None]) + fg * full[:, :, None]
    return Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))

def save(img, name):
    img.save(os.path.join(MASTER, name + '.jpg'), quality=94)
    for w, suf, q in [(480, '-480', 80), (960, '', 82), (1600, '-1600', 80)]:
        im = img.resize((w, w), Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8, 40, 2))
        im.save(os.path.join(WEB, f'{name}{suf}.webp'), 'WEBP', quality=q, method=6)
    print(name, [os.path.getsize(os.path.join(WEB, f'{name}{s}.webp')) // 1024 for s in ('-480', '', '-1600')], 'KB')

if __name__ == '__main__':
    fs = sorted(os.listdir(SRC))
    src = lambda n: ImageOps.exif_transpose(Image.open(os.path.join(SRC, n)))
    pack3 = cutout(src('17683797245019049.webp'), 'pack3vi')
    set5 = cutout(src(fs[72]), 'set5vi')              # ảnh 73: vỉ 1 cán + đầu thay màu xanh
    kids = cutout(Image.open(os.path.join(HERE, '..', 'anh', 'kids_src.png')), 'kidsvi')
    save(scene([(pack3, .5, .5, .80)]), 'card_pack3')
    save(scene([(pack3, .33, .5, .74), (set5, .69, .5, .80)]), 'card_combo')
    save(scene([(kids, .5, .5, .80)]), 'card_kids')
