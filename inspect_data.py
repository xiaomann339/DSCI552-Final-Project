from pathlib import Path
from collections import Counter
from PIL import Image
ROOT = Path("data")
EXTS = {".jpg", ".jpeg", ".png", ".bmp"}
for d in sorted(p for p in ROOT.rglob("*") if p.is_dir()):
    n = sum(1 for f in d.iterdir() if f.suffix.lower() in EXTS)
    depth = len(d.relative_to(ROOT).parts)
    print("  " * depth + f"{d.name}/  ({n} 张图)")
imgs = [f for f in ROOT.rglob("*") if f.suffix.lower() in EXTS]
print("\n图片总数:", len(imgs))
sizes, modes = Counter(), Counter()
for f in imgs[::max(1, len(imgs) // 500)]:
    with Image.open(f) as im:
        sizes[im.size] += 1
        modes[im.mode] += 1
print("最常见的尺寸 (宽, 高):", sizes.most_common(5))
print("颜色模式:", modes)
