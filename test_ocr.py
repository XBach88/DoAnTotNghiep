import os, sys, glob, json
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
sys.path.insert(0, r"d:\Tai lieu hoc\Do an\Test1")

# Fix: import truc tiep tu folder
import importlib.util
spec = importlib.util.spec_from_file_location("ocr_engine", r"d:\Tài liệu học\Đồ án\Test1\ocr_engine.py")
ocr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ocr)

with open(r"d:\Tài liệu học\Đồ án\Test1\abbreviations.json", encoding="utf-8") as f:
    abbr = json.load(f)

folder = r"C:\Users\Admin\Desktop\biên tập lại\17. Ngay 02 - 8\17. Ngay 02 - 8\1"
images = glob.glob(os.path.join(folder, "*.jpg"))[:3]
print(f"Test {len(images)} anh...")

for img in images:
    print("\n---")
    print("Anh:", os.path.basename(img)[:50])
    lines = ocr.run_ocr(img)
    print("OCR lines:", lines)
    ch = ocr.extract_chainage(lines)
    dt = ocr.extract_date(lines)
    ln_raw, ln_abbr = ocr.extract_lane(lines, abbr)
    print("Ly trinh:", ch)
    print("Ngay:", dt)
    print("Lan:", ln_raw, "->", ln_abbr)
    ext = os.path.splitext(img)[1]
    print("Ten moi:", ocr.build_new_filename(ch, dt, ln_abbr, ext))