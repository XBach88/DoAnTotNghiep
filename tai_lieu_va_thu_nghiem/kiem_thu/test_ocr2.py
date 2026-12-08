from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"

import os, sys, glob, json
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import importlib.util
spec = importlib.util.spec_from_file_location("ocr_engine", str(APP_DIR / "ocr_engine.py"))
ocr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ocr)

with open(APP_DIR / "abbreviations.json", encoding="utf-8") as f:
    abbr = json.load(f)

folder_base = r"C:\Users\Admin\Desktop\biên tập lại\14. Ngay 29-7"
images = []
for root, dirs, files in os.walk(folder_base):
    for f in sorted(files):
        if f.lower().endswith(".jpg"):
            images.append(os.path.join(root, f))
    if images:
        break

print(f"Test 3 anh tu folder 14...")
for img in images[:3]:
    print(f"\n--- {os.path.basename(img)[:50]}")
    lines = ocr.run_ocr(img)
    print(f"OCR ({len(lines)} dong):", lines)
    ch = ocr.extract_chainage(lines)
    dt = ocr.extract_date(lines)
    ln_raw, ln_abbr = ocr.extract_lane(lines, abbr)
    print(f"  Ly trinh: {ch}")
    print(f"  Ngay:     {dt}")
    print(f"  Lan:      {ln_raw} -> {ln_abbr}")
    ext = os.path.splitext(img)[1]
    print(f"  Ten moi:  {ocr.build_new_filename(ch, dt, ln_abbr, ext)}")