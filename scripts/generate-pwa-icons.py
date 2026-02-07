# -*- coding: utf-8 -*-
"""PWA용 아이콘 192x192, 512x512 생성. Pillow 필요: pip install Pillow"""
import os
try:
    from PIL import Image
except ImportError:
    print("Pillow가 필요합니다: pip install Pillow")
    exit(1)

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "icons")
os.makedirs(OUT_DIR, exist_ok=True)

# 앱 테마 컬러 (다크 배경 + 블루 액센트)
BG = (15, 20, 25)      # #0f1419
ACCENT = (88, 166, 255)  # #58a6ff

def make_icon(size):
    img = Image.new("RGB", (size, size), BG)
    px = img.load()
    # 간단한 덤벨 실루엣: 중앙에 막대 + 양쪽 원
    cx, cy = size // 2, size // 2
    r = size // 4
    for y in range(size):
        for x in range(size):
            dx, dy = x - cx, y - cy
            # 중앙 가로 막대
            if abs(dy) <= size // 12 and abs(dx) <= size // 2:
                px[x, y] = ACCENT
            # 왼쪽 원
            elif (dx + size // 3) ** 2 + dy ** 2 <= r ** 2:
                px[x, y] = ACCENT
            # 오른쪽 원
            elif (dx - size // 3) ** 2 + dy ** 2 <= r ** 2:
                px[x, y] = ACCENT
    return img

if __name__ == "__main__":
    for s in (192, 512):
        path = os.path.join(OUT_DIR, f"icon-{s}.png")
        make_icon(s).save(path)
        print(f"Created {path}")
