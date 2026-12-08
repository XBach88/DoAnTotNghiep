from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"

import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import glob
from PIL import Image

folder = "C:\\Users\\Admin\\Desktop\\\u0062i\u00ean t\u1eadp l\u1ea1i\\17. Ngay 02 - 8\\17. Ngay 02 - 8\\1"
print("Thu muc:", folder)
print("Ton tai:", os.path.exists(folder))

images = glob.glob(os.path.join(folder, "*.jpg")) + glob.glob(os.path.join(folder, "*.JPG"))
print(f"So anh tim thay: {len(images)}")

if not images:
    print("Khong co anh!")
    import sys; sys.exit(1)

img_path = images[0]
print(f"\nTest anh: {os.path.basename(img_path)}")
img = Image.open(img_path)
w, h = img.size
print(f"Kich thuoc: {w} x {h} px")

output_dir = str(Path(__file__).resolve().parent)

# Luu anh goc thu nho
thumb = img.copy()
thumb.thumbnail((800, 600))
thumb.save(os.path.join(output_dir, "debug_full.jpg"))
print(f"Da luu anh goc -> go_loi/debug_full.jpg")

# Thu nhieu crop
crops = [
    (0.35, 0.20, "35x20"),
    (0.45, 0.25, "45x25"),
    (0.55, 0.30, "55x30"),
    (1.00, 0.25, "full_top25"),
]
for wp, hp, name in crops:
    left = int(w * (1 - wp))
    bottom = int(h * hp)
    crop = img.crop((left, 0, w, bottom))
    out = os.path.join(output_dir, f"debug_crop_{name}.jpg")
    crop.save(out)
    print(f"Crop {name}: {crop.size} -> go_loi/debug_crop_{name}.jpg")

print("\nChay EasyOCR tren crop 55x30 (co the mat 1-2 phut)...")
import easyocr
reader = easyocr.Reader(["vi", "en"], gpu=False, verbose=False)

crop_path = os.path.join(output_dir, "debug_crop_55x30.jpg")
results = reader.readtext(crop_path, detail=1, paragraph=False)
print(f"\n=== KET QUA OCR ===")
if not results:
    print("  [!] KHONG DOC DUOC TEXT NAO!")
    print("  -> Co the anh bi mo, text qua nho, hoac mau text kho doc")
else:
    for bbox, text, conf in sorted(results, key=lambda r: r[0][0][1]):
        print(f"  [{conf:.2f}] {repr(text)}")