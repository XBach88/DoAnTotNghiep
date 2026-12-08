from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"

import os, json
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import importlib.util

spec = importlib.util.spec_from_file_location("ocr_engine", str(APP_DIR / "ocr_engine.py"))
ocr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ocr)

with open(APP_DIR / "abbreviations.json", encoding="utf-8") as f:
    abbr = json.load(f)

folder = r"C:\Users\Admin\Desktop\biên tập lại\14. Ngay 29-7\14. Ngay 29-7\1"
images = sorted([os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(".jpg")])

missed = []
for img_path in images[:15]:
    lines = ocr.run_ocr(img_path)
    ch = ocr.extract_chainage(lines)
    if not ch:
        missed.append((os.path.basename(img_path)[:40], lines))

print(f"\n=== ANH KHONG CO LY TRINH ({len(missed)} anh) ===")
for name, lines in missed:
    print(f"\n[{name}]")
    print(f"  OCR: {lines}")