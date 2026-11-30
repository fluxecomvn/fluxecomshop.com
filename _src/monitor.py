# Chặng 19: quét an toàn hằng ngày cho fluxecomshop.com.
# IM LẶNG khi sạch (exit 0, không in gì). BÁO RÕ khi có bất thường (in cảnh báo, exit 1).
# Chạy trong bản clone của repo:  python _src/monitor.py   (thêm --verbose để xem từng bước)
import hashlib, json, os, re, socket, ssl, subprocess, sys, urllib.request, datetime
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = 'https://www.fluxecomshop.com'
VERBOSE = '--verbose' in sys.argv
GITHUB_IPS = {'185.199.108.153', '185.199.109.153', '185.199.110.153', '185.199.111.153'}
SCRIPT_ALLOW = ('googletagmanager.com',)           # nguồn script ngoài được phép
DOMAIN_EXPIRES = datetime.date(2027, 11, 27)        # Mắt Bão
OK_EXT = {'.html', '.css', '.js', '.webp', '.jpg', '.png', '.ico', '.woff2', '.txt', '.xml', '.py', '.csv', '.md', '.mp4', ''}
KNOWN_JS = {'track.js', 'tool.js', 'game.js', 'test_tool.js', 'test_game.js'}
alerts = []
def log(m):
    if VERBOSE: print('  ok:', m)
def alert(m): alerts.append(m)

def get(url, timeout=20):
    req = urllib.request.Request(url, headers={'User-Agent': 'fluxecom-monitor/1.0', 'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()

# 1) DNS
try:
    out = subprocess.run(['nslookup', '-type=CNAME', 'www.fluxecomshop.com', '8.8.8.8'], capture_output=True, text=True, timeout=20).stdout
    if 'fluxecomvn.github.io' not in out: alert('DNS: www không còn trỏ về fluxecomvn.github.io → kiểm tra bản ghi ở Mắt Bão ngay')
    else: log('www CNAME')
    ips = set(socket.gethostbyname_ex('fluxecomshop.com')[2])
    if not ips or not ips <= GITHUB_IPS: alert(f'DNS: tên miền gốc trỏ tới IP lạ {sorted(ips - GITHUB_IPS)}')
    else: log('apex A')
    mx = subprocess.run(['nslookup', '-type=MX', 'fluxecomshop.com', '8.8.8.8'], capture_output=True, text=True, timeout=20).stdout
    if 'smtp.google.com' not in mx: alert('DNS: bản ghi MX không còn là smtp.google.com → email công ty có thể bị chặn/chuyển hướng')
    else: log('MX')
    for host, must, name in [('fluxecomshop.com', 'v=spf1', 'SPF'), ('google._domainkey.fluxecomshop.com', 'v=DKIM1', 'DKIM'), ('_dmarc.fluxecomshop.com', 'v=DMARC1', 'DMARC')]:
        t = subprocess.run(['nslookup', '-type=TXT', host, '8.8.8.8'], capture_output=True, text=True, timeout=20).stdout
        if must not in t: alert(f'Email: mất bản ghi {name} ({host}) → email công ty dễ bị giả mạo / vào thư rác')
        else: log(name)
except Exception as e:
    alert(f'DNS: không kiểm được ({e})')

# 2) Chứng chỉ HTTPS
try:
    ctx = ssl.create_default_context()
    with socket.create_connection(('www.fluxecomshop.com', 443), timeout=15) as s:
        with ctx.wrap_socket(s, server_hostname='www.fluxecomshop.com') as ss:
            exp = datetime.datetime.strptime(ss.getpeercert()['notAfter'], '%b %d %H:%M:%S %Y %Z').date()
    days = (exp - datetime.date.today()).days
    if days < 21: alert(f'HTTPS: chứng chỉ www hết hạn sau {days} ngày ({exp}) – GitHub thường tự gia hạn, nếu chưa thì vào Settings → Pages')
    else: log(f'cert www còn {days} ngày')
except Exception as e:
    alert(f'HTTPS: lỗi chứng chỉ www ({e})')

# 3) Trang chính trả đúng nội dung + không có script lạ + khớp từng byte với repo
pages = {'/': 'index.html', '/vi/': 'vi/index.html', '/bai-viet/': 'bai-viet/index.html', '/style.css': 'style.css', '/track.js': 'track.js',
         '/cong-cu/lich-thay-ban-chai/tool.js': 'cong-cu/lich-thay-ban-chai/tool.js'}
for path, local in pages.items():
    try:
        st, body = get(SITE + path + ('?nocache=' + str(datetime.datetime.now().timestamp()) if path.endswith(('.css', '.js')) else ''))
        if st != 200: alert(f'Trang {path} trả mã {st}'); continue
        if path.endswith('/'):
            t = body.decode('utf-8', 'ignore')
            if 'FLUXECOM' not in t: alert(f'Nội dung lạ: {path} không còn chữ FLUXECOM')
            for src in re.findall(r'<script[^>]+src="([^"]+)"', t):
                if src.startswith('http') and not any(a in src for a in SCRIPT_ALLOW):
                    alert(f'Script lạ trên {path}: {src}')
            for src in re.findall(r"s\.src='([^']+)'", t):
                if not any(a in src for a in SCRIPT_ALLOW): alert(f'Script nạp trễ lạ trên {path}: {src}')
        committed = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:' + local], capture_output=True, timeout=20).stdout
        if committed:   # so với bản đã commit (tránh lệch do Windows đổi xuống dòng ở bản làm việc)
            if hashlib.sha256(body).hexdigest() != hashlib.sha256(committed).hexdigest():
                alert(f'Khác repo: {path} trên web không khớp file trong repo (chưa build xong, hoặc bị sửa ngoài luồng)')
            else: log(f'{path} khớp repo')
    except Exception as e:
        alert(f'Không tải được {path} ({e})')

# 4) File lạ trong repo
try:
    files = subprocess.run(['git', '-C', ROOT, 'ls-files'], capture_output=True, text=True, timeout=20).stdout.split('\n')
    for f in filter(None, files):
        ext = os.path.splitext(f)[1].lower()
        if ext not in OK_EXT: alert(f'File lạ trong repo: {f}')
        if ext == '.js' and os.path.basename(f) not in KNOWN_JS: alert(f'File JS mới chưa đăng ký: {f} (nếu do mình thêm thì bổ sung vào KNOWN_JS)')
    log(f'{len(files)} file trong repo')
except Exception as e:
    alert(f'Không đọc được repo ({e})')

# 5) Commit lạ 3 ngày gần nhất (tác giả ngoài danh sách)
try:
    since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=3)).strftime('%Y-%m-%dT%H:%M:%SZ')
    out = subprocess.run(['gh', 'api', f'repos/fluxecomvn/fluxecomshop.com/commits?since={since}', '--jq', '[.[] | {a: (.author.login // .commit.author.name), m: .commit.message}]'],
                         capture_output=True, text=True, timeout=30).stdout
    for c in json.loads(out or '[]'):
        if c['a'] not in ('fluxecomvn',): alert(f"Commit lạ của '{c['a']}': {c['m'][:60]}")
    log('commit 3 ngày')
except Exception as e:
    alert(f'Không kiểm được commit ({e})')

# 6) Hạn tên miền
left = (DOMAIN_EXPIRES - datetime.date.today()).days
if left <= 30: alert(f'Tên miền fluxecomshop.com hết hạn sau {left} ngày ({DOMAIN_EXPIRES}) – gia hạn ở Mắt Bão')

if alerts:
    print(f'⚠️ QUÉT AN TOÀN {datetime.date.today()} – {len(alerts)} cảnh báo:')
    for a in alerts: print(' -', a)
    sys.exit(1)
if VERBOSE: print('Sạch.')
