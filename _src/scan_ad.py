# Rà nội dung web theo danh sách cụm cấm/hạn chế (chặng 8).
# Chạy trong thư mục www:  python _src/scan_ad.py   -> exit 1 nếu có lỗi MỨC 1 chưa được miễn.
import re, glob, html, sys
sys.stdout.reconfigure(encoding="utf-8")

# MỨC 1 – CẤM HẲN: nói công dụng chữa/phòng bệnh cho hàng không phải thuốc, cam kết tuyệt đối.
LEVEL1 = [
    r'chữa', r'điều trị', r'trị dứt', r'khỏi hẳn', r'dứt điểm', r'hết hẳn',
    r'ngăn ngừa', r'phòng ngừa', r'ngừa sâu răng', r'ngừa viêm', r'chống viêm',
    r'hết chảy máu', r'cầm máu', r'diệt khuẩn', r'diệt 99', r'hiệu quả 100',
    r'an toàn tuyệt đối', r'không có tác dụng phụ', r'thần dược', r'thần thánh',
    r'\bprevent', r'\bcure', r'\btreat', r'\bheal', r'kills? (germs|bacteria)', r'100% effective',
]
# MỨC 2 – PHẢI CÓ GIẤY TỜ CHỨNG MINH: từ so sánh tuyệt đối, chứng nhận, người có chuyên môn bảo chứng.
LEVEL2 = [
    r'tốt nhất', r'số 1', r'số một', r'duy nhất', r'hàng đầu', r'rẻ nhất', r'\bnhất\b',
    r'bác sĩ khuyên dùng', r'nha sĩ khuyên dùng', r'bộ y tế', r'chứng nhận', r'kiểm nghiệm',
    r'nhập khẩu', r'xách tay', r'made in japan', r'sản xuất tại nhật', r'nhà phân phối chính thức',
    r'official distributor', r'\bbest\b', r'#1', r'number one', r'clinically',
    r'kháng khuẩn', r'antibacterial',
]
# MỨC 3 – NÊN TRÁNH: phóng đại, dễ gây hiểu nhầm.
LEVEL3 = [
    r'sạch gấp', r'siêu sạch', r'trắng răng', r'làm trắng', r'không gây hại', r'cam kết',
    r'whiten', r'guarantee',
]
# Ngữ cảnh được miễn (câu phủ định, trích dẫn nguồn, tên pháp lý...).
ALLOW = [
    r'không (thể )?(chữa|thay thế|điều trị|giúp)', r'không phải (thuốc|để chữa)',
    r'nha sĩ (để|hay|ở)', r'nhất là', r'cam kết với khách hàng', r'cam kết(:)? hàng chính hãng',
    r'chảy máu (kéo dài|quá)', r'không (giúp )?(răng )?trắng', r'không .{0,40}trắng',
    r'chứng nhận đăng ký doanh nghiệp', r'giấy chứng nhận', r'trong đó có', r'whitening',
    r'nhập khẩu và', r'kiểm nghiệm(?= độc lập)',
    r'(ít|nhiều|tiện|nhanh|nặng|lớn) nhất', r'nha sĩ khuyên dùng lông mềm', r'thay thế thuốc chữa bệnh',
]

def text_of(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s))

def scan(files):
    worst = 0
    for f in files:
        t = text_of(f); low = t.lower()
        for level, pats in ((1, LEVEL1), (2, LEVEL2), (3, LEVEL3)):
            for p in pats:
                for m in re.finditer(p, low):
                    ctx = low[max(0, m.start() - 50): m.end() + 50]
                    if any(re.search(a, ctx) for a in ALLOW):
                        continue
                    worst = max(worst, 4 - level)  # level1 -> 3
                    print(f'MỨC {level} | {f} | "{m.group(0)}" | …{t[max(0, m.start() - 50): m.end() + 50]}…')
    return worst

if __name__ == '__main__':
    files = sys.argv[1:] or sorted(set(glob.glob('**/*.html', recursive=True)))
    w = scan(files)
    print('KẾT QUẢ:', {0: 'sạch', 1: 'có cụm MỨC 3 (nên tránh)', 2: 'có cụm MỨC 2 (cần giấy tờ)', 3: 'CÓ CỤM MỨC 1 (CẤM)'}[w])
    sys.exit(1 if w == 3 else 0)
