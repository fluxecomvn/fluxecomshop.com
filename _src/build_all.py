# Build toàn bộ web: trang VI + bài viết -> công cụ -> sitemap/robots/GA4/tốc độ.  python gen/build_all.py
import os, sys, runpy
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import build_vi   # noqa: sinh trang VI + bài viết
import tools      # noqa: trang công cụ
import games      # noqa: trò chơi (chặng 14)
runpy.run_path(os.path.join(D, 'seo_files.py'), run_name='__main__')
