from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"

import os, glob, json
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import importlib.util
spec = importlib.util.spec_from_file_location("ocr_engine", str(APP_DIR / "ocr_engine.py"))
ocr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ocr)

folder_base = r"C:\Users\Admin\Desktop\biên tập lại\13. Ngay 28-7"
images = []
for root, dirs, files in os.walk(folder_base):
    for f in sorted(files):
        if f.lower().endswith(".jpg"):
            images.append(os.path.join(root, f))
    if images:
        break

print(f"Tim thay {len(images)} anh")

# Tim nhung anh co chainage nhung khong co ngay
fail_cases = []
for img in images:
    lines = ocr.run_ocr(img)
    ch = ocr.extract_chainage(lines)
    dt = ocr.extract_date(lines)
    if ch and not dt:
        fail_cases.append((img, ch, lines))

print(f"\nAnh co chainage nhung KHONG co ngay: {len(fail_cases)}")
for img, ch, lines in fail_cases[:4]:
    print(f"\n  Anh: {os.path.basename(img)[:50]}")
    print(f"  Chainage: {ch}")
    print(f"  OCR lines: {lines}")