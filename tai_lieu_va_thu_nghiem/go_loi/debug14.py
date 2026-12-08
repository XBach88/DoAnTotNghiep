from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"

import os, glob
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
from PIL import Image

folder_base = r"C:\Users\Admin\Desktop\biên tập lại\14. Ngay 29-7"
images = []
for root, dirs, files in os.walk(folder_base):
    for f in sorted(files):
        if f.lower().endswith(".jpg"):
            images.append(os.path.join(root, f))
    if images:
        break

img_path = images[0]
img = Image.open(img_path)
w, h = img.size
print(f"Kich thuoc: {w}x{h}")

workspace = str(Path(__file__).resolve().parent)

# Luu anh thu nho de xem
thumb = img.copy()
thumb.thumbnail((800, 1000))
thumb.save(os.path.join(workspace, "debug14_full.jpg"))
print("Da luu debug14_full.jpg")

# Luu crop phan duoi 40%
bottom40 = img.crop((0, int(h*0.6), w, h))
bottom40.save(os.path.join(workspace, "debug14_bottom40.jpg"))
print("Da luu debug14_bottom40.jpg")

# OCR toan bo anh (khong crop) - de bat moi text
import importlib.util
spec = importlib.util.spec_from_file_location("ocr_engine", str(APP_DIR / "ocr_engine.py"))
ocr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ocr)

import numpy as np
reader = ocr.get_reader()
img_np = np.array(img.convert("RGB"))
results = reader.readtext(img_np, detail=1, paragraph=False)
results.sort(key=lambda r: r[0][0][1])

print(f"\n=== OCR TOAN BO ANH ({len(results)} dong) ===")
for bbox, text, conf in results:
    y = bbox[0][1]
    pct = y / h * 100
    print(f"  [y={pct:.0f}%] [{conf:.2f}] {repr(text)}")