import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

"""
ocr_engine.py - Logic OCR va trich xuat thong tin tu anh hien truong
ChainageTag
"""

# ── Workaround: torchvision 0.28.0 import order bug ──────────────────────────
# torchvision._meta_registrations.py tries to register_fake("torchvision::nms")
# BEFORE torchvision._C (C extension) has loaded and registered the operator.
# Fix: patch torch.library to silently ignore "does not exist" during import,
#      then force-load torchvision._C so the real operators get registered.
def _fix_torchvision_import():
    try:
        import torch
        _orig = torch.library.Library._register_fake

        def _lenient(self, *args, **kwargs):
            try:
                return _orig(self, *args, **kwargs)
            except RuntimeError as e:
                if "does not exist" in str(e):
                    return  # C ext not loaded yet — will be registered later
                raise

        torch.library.Library._register_fake = _lenient

        # Force-load torchvision._C so it registers the real operators
        import torchvision._C  # noqa: F401
        import torchvision      # noqa: F401

        torch.library.Library._register_fake = _orig
    except Exception:
        pass  # Proceed anyway — easyocr may still work via other path

_fix_torchvision_import()
# ─────────────────────────────────────────────────────────────────────────────

import re
from PIL import Image

# Mapping thang
MONTH_MAP = {
    "jan": "01", "january": "01",
    "feb": "02", "february": "02",
    "mar": "03", "march": "03",
    "apr": "04", "april": "04",
    "may": "05",
    "jun": "06", "june": "06",
    "jul": "07", "july": "07",
    "aug": "08", "august": "08",
    "sep": "09", "september": "09",
    "oct": "10", "october": "10",
    "nov": "11", "november": "11",
    "dec": "12", "december": "12",
    # Tieng Viet: "thg 8" = thang 8
    "1": "01", "2": "02", "3": "03", "4": "04",
    "5": "05", "6": "06", "7": "07", "8": "08",
    "9": "09", "10": "10", "11": "11", "12": "12",
}

_reader = None

def get_reader():
    global _reader
    if _reader is None:
        import easyocr
        _reader = easyocr.Reader(["vi", "en"], gpu=False, verbose=False)
    return _reader


def crop_region(image_path, region="bottom", width_pct=1.0, height_pct=0.25):
    """
    Crop vung anh:
    - region="bottom": lay phan duoi (chua timestamp camera dat o cuoi)
    - region="top_right": lay goc tren phai (timestamp camera dat o tren)
    """
    img = Image.open(image_path)
    w, h = img.size

    if region == "bottom":
        left = int(w * (1 - width_pct))
        top = int(h * (1 - height_pct))
        return img.crop((left, top, w, h))
    else:  # top_right
        left = int(w * (1 - width_pct))
        bottom = int(h * height_pct)
        return img.crop((left, 0, w, bottom))


def _ocr_image(img):
    """Chay EasyOCR tren doi tuong Image. Tra ve list (y_pos, text, conf)."""
    import numpy as np
    reader = get_reader()
    # EasyOCR can numpy array, khong nhan PIL Image truc tiep
    img_np = np.array(img.convert("RGB"))
    results = reader.readtext(image=img_np, detail=1, paragraph=False,
                              width_ths=0.7, height_ths=0.5)
    # Sap xep theo vi tri Y tu tren xuong
    results.sort(key=lambda r: r[0][0][1])
    return [(r[0][0][1], r[1].strip(), r[2]) for r in results if r[2] > 0.05]


def run_ocr(image_path):
    """
    Tu dong thu nhieu vung crop, gop ket qua.
    Tra ve danh sach cac dong text nhan dien duoc.
    """
    all_lines = []
    seen = set()

    def _collect(items):
        added = 0
        for _, text, conf in items:
            if text and text not in seen:
                seen.add(text)
                all_lines.append(text)
                added += 1
        return added

    # --- Thu vung TREN (full width, 35%) ---
    # Mot so app dat text o tren (ung dung chup anh he thong)
    crop_top = crop_region(image_path, region="top_right", width_pct=1.0, height_pct=0.35)
    _collect(_ocr_image(crop_top))

    # --- Thu vung DUOI (full width, 35%) ---
    # Mot so app dat text o duoi (Google Camera, Timestamp)
    crop_bot = crop_region(image_path, region="bottom", width_pct=1.0, height_pct=0.35)
    _collect(_ocr_image(crop_bot))

    # Neu van it hon 2 dong co ich, OCR toan bo anh
    if len(all_lines) < 2:
        img = Image.open(image_path)
        _collect(_ocr_image(img))

    return all_lines


def extract_chainage(lines):
    """
    Tim ly trinh voi nhieu muc do uu tien.
    Xu ly cac loi OCR pho bien:
    - 'Kn/Krn/Krr/Krf' thay vi 'km'
    - '++' thay vi '+'
    - '+' bi OCR doc sai thanh '4' hoac '5' (vd: Km485950 -> km48+950)
    - So du thua o truoc (vd: Kn4549++300 -> km549+300)
    - Offset chi co 2 chu so -> pad them 0 phia truoc
    """
    # Buoc 1: Chuan hoa lines - thay '++' bang '+'
    lines_norm = [re.sub(r'\+{2,}', '+', line) for line in lines]

    # Pattern co dau '+' that su (sau normalization)
    p_strict    = re.compile(r'[Kk][Mm]\s*(\d{1,4})[+](\d{2,4})', re.IGNORECASE)
    p_fuzzy     = re.compile(r'[Kk][a-zA-Z]{1,3}\s*(\d{1,4})[+](\d{2,4})')
    p_num_only  = re.compile(r'(\d{1,3})[+](\d{2,4})')  # khong can prefix

    # Pattern khi '+' bi OCR doc sai thanh chu so '4' hoac '5'
    # VD: Km485950 -> Km + 48 + [5] + 950 -> km48+950
    # VD: Krn5494500 -> Krn + 549 + [4] + 500 -> km549+500
    p_miss_plus = re.compile(r'[Kk][a-zA-Z]{0,3}\s*(\d{1,3})[45](\d{3})')

    def clean_result(km_str, m_str):
        """Lam sach: bo chu so OCR thua, pad offset."""
        km = km_str.lstrip('0') or '0'
        # Neu km co 4 chu so (them artifact OCR), bo chu so dau
        if len(km) == 4:
            km = km[1:]
        # Neu offset chi 2 chu so, them 0 o truoc cho du 3 chu so
        if len(m_str) == 2:
            m_str = '0' + m_str
        return f'km{km}+{m_str}'

    # Uu tien: strict > fuzzy > miss_plus > num_only
    for pattern in [p_strict, p_fuzzy, p_miss_plus, p_num_only]:
        # Thu tung dong truoc
        for line in lines_norm:
            m = pattern.search(line)
            if m:
                return clean_result(m.group(1), m.group(2))
        # Thu toan bo text gop lai
        full = ' '.join(lines_norm)
        m = pattern.search(full)
        if m:
            return clean_result(m.group(1), m.group(2))

    return None


def extract_date(lines):
    """
    Ho tro nhieu format ngay:
    - '28 July 2026'
    - '17 Jul 2026 at 07:41:14'
    - '2 thg 8, 2026'       <- Google Camera Vietnam
    - '2 thg 8, 2026 10:40' <- voi gio
    - '28/07/2026'
    """
    # "2 thg 8, 2026" -> tieng Viet
    p_vn = re.compile(r"(\d{1,2})\s+thg\s+(\d{1,2})[,\s]+(\d{4})", re.IGNORECASE)
    # "28 July 2026" / "17 Jul 2026" / "28 Jul-2026at" (OCR sai: gach ngang thay khoang trang)
    p_en = re.compile(r"(\d{1,2})\s+([A-Za-z]{3,})[\s\-]+(\d{4})")
    # "28/07/2026" hoac "28-07-2026"
    p_num = re.compile(r"(\d{1,2})[/\-](\d{1,2})[/\-](\d{4})")

    for line in lines:
        m = p_vn.search(line)
        if m:
            day = m.group(1).zfill(2)
            month = m.group(2).zfill(2)
            year = m.group(3)
            return f"{day}-{month}-{year}"

        m = p_en.search(line)
        if m:
            day = m.group(1).zfill(2)
            month = MONTH_MAP.get(m.group(2).lower())
            year = m.group(3)
            if month:
                return f"{day}-{month}-{year}"

        m = p_num.search(line)
        if m:
            return f"{m.group(1).zfill(2)}-{m.group(2).zfill(2)}-{m.group(3)}"

    return None


def _normalize_lane(text):
    """Chuan hoa text lan duong: thay dau cham/gach bang khoang trang, strip."""
    # OCR doi khi doc dau cham thay khoang trang: "lan 1.trai tuyen" -> "lan 1 trai tuyen"
    normalized = re.sub(r"[._\-,]", " ", text)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return normalized


def _lookup_abbreviation(lane_text, abbreviations):
    norm = _normalize_lane(lane_text)
    lane_lower = norm.lower()

    # So sanh truc tiep sau normalize
    for key, value in abbreviations.items():
        if key.startswith("_"):
            continue
        if _normalize_lane(key).lower() == lane_lower:
            return value

    # So sanh mo (co chua)
    for key, value in abbreviations.items():
        if key.startswith("_"):
            continue
        k = _normalize_lane(key).lower()
        if k in lane_lower or lane_lower in k:
            return value

    # Tu tao viet tat: "lan 1 trai tuyen" -> L1TT
    digits = re.findall(r"\d+", lane_text)
    words = re.findall(r"[a-zA-Z\u00C0-\u024F]+", norm)
    if digits:
        abbr = "L" + "".join(digits)
        direction_map = {
            "trai": "T", "trái": "T", "left": "L",
            "phai": "P", "phải": "P", "right": "R",
            "tuyen": "T", "tuyến": "T",
        }
        # Kiem tra tung tu va ca substring (xu ly OCR sai nhu 'utrái', 'tLỰéc')
        full_norm_lower = norm.lower()
        for direction_key, direction_val in direction_map.items():
            if direction_key in full_norm_lower:
                abbr += direction_val
                break  # Chi lay huong chinh (trai hoac phai), khong lap
        # Them 'T' cho 'tuyen' neu chua co
        for tuyen_key in ["tuyen", "tuyến", "tuyé", "tuye"]:
            if tuyen_key in full_norm_lower and not abbr.endswith("T"):
                abbr += "T"
                break
        return abbr
    return "LX"


def extract_lane(lines, abbreviations):
    """
    Tim lan duong. Xu ly ca:
    - Chinh xac: 'Lan 1 trai Tuyen', 'Lan 2 phai tuyen'
    - Dang ket hop: 'sua chua ... lan 1 trai tuyen km 49+800'
    - OCR sai: 'Lair 2 tráj tuyén' (OCR doc nham chu 'Lan')
    """
    # Pattern chinh xac: Lan/Làn + so
    lane_exact = re.compile(r"[Ll][àa]n\s*\d+", re.IGNORECASE)
    # Pattern mo rong: L + 1-3 ki tu bat ky + so (bat OCR misread: Lair, Lain, Lai...)
    lane_fuzzy = re.compile(r"\bL[a-zA-Z\u00E0-\u024F]{1,4}\s*\d+", re.IGNORECASE)
    # Pattern ket hop voi km o cuoi dong
    km_boundary = re.compile(r"[Kk][a-zA-Z]{0,3}\s*\d+[+\-]\d+")

    def _extract_from_match(m_start, line):
        """Lay phan lane tu vi tri match den truoc phan km."""
        km_m = km_boundary.search(line, m_start)
        end = km_m.start() if km_m else len(line)
        raw = line[m_start:end].strip().rstrip("- .,")
        return raw

    for line in lines:
        # Thu pattern chinh xac truoc
        m = lane_exact.search(line)
        if m:
            raw = _extract_from_match(m.start(), line)
            abbr = _lookup_abbreviation(raw, abbreviations)
            return raw, abbr

        # Thu pattern mo (bat OCR sai)
        m = lane_fuzzy.search(line)
        if m:
            raw = _extract_from_match(m.start(), line)
            abbr = _lookup_abbreviation(raw, abbreviations)
            return raw, abbr

    return None, None


def extract_all(image_path, abbreviations):
    result = {
        "image_path": image_path,
        "lines": [],
        "chainage": None,
        "date": None,
        "lane_raw": None,
        "lane_abbr": None,
        "error": None,
    }
    try:
        lines = run_ocr(image_path)
        result["lines"] = lines
        result["chainage"] = extract_chainage(lines)
        result["date"] = extract_date(lines)
        result["lane_raw"], result["lane_abbr"] = extract_lane(lines, abbreviations)
    except Exception as e:
        result["error"] = str(e)
    return result


def build_new_filename(chainage, date, lane_abbr, original_ext):
    """
    Tao ten file moi.
    - chainage: BAT BUOC - neu khong co thi tra None
    - date, lane_abbr: TUY CHON - co thi them, khong co thi bo qua
    """
    if not chainage:
        return None
    parts = [chainage]
    if date:
        parts.append(date)
    if lane_abbr and lane_abbr != "LX":
        parts.append(lane_abbr)
    name = "_".join(parts)
    name = re.sub(r'[<>:"/\\|?*]', "", name)
    return name + original_ext