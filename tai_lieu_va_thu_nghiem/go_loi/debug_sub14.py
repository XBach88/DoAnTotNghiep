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

# Thu muc chinh xac ma app dang quet
folder = r"C:\Users\Admin\Desktop\biên tập lại\14. Ngay 29-7\14. Ngay 29-7\1"
images = sorted([os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(".jpg")])
print(f"Thu muc: {folder}")
print(f"So anh: {len(images)}")

if not images:
    print("KHONG CO ANH!")
else:
    for img_path in images[:3]:
        print(f"\n{'='*55}")
        print(f"Anh: {os.path.basename(img_path)[:50]}")
        lines = ocr.run_ocr(img_path)
        print(f"OCR lines ({len(lines)}): {lines}")
        print(f"  Chainage -> {ocr.extract_chainage(lines)}")
        print(f"  Date     -> {ocr.extract_date(lines)}")
        ln_raw, ln_abbr = ocr.extract_lane(lines, abbr)
        print(f"  Lane     -> {ln_raw!r} => {ln_abbr}")