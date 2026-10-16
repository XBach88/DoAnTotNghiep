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
import unicodedata
from difflib import SequenceMatcher
from datetime import datetime
from PIL import Image, ImageOps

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


class OCRLines(list):
    """Text retained for date/lane extraction, with an explicit Km decision."""

    def __init__(self, lines=(), chainage=None, candidates=(), reason=None):
        super().__init__(lines)
        self.chainage = chainage
        self.candidates = sorted(set(candidates))
        self.reason = reason


class OCRSession:
    """Reuse verified text locations within one scan, never previous values."""

    def __init__(self):
        self.size = None
        self.boxes = None
        self.layout_hits = 0
        self.layout_misses = {}

    def learn(self, img, items, offset, km_item):
        date_items = [item for item in items if extract_date([item[1]])]
        lane_items = [item for item in items if re.search(r'(?i)\bl[a-z]{1,4}\s*\d', _fold_text(item[1]))]
        if len(date_items) != 1:
            return
        if len(lane_items) != 1:
            # A detector may split "Lan 1" and "trai tuyen" into separate
            # boxes. Locate the aligned row immediately above Km, then merge
            # its pieces; the next photo must still pass the text checks.
            km_box = km_item[0]
            ky = sum(p[1] for p in km_box) / 4
            kh = max(p[1] for p in km_box)-min(p[1] for p in km_box)
            kr = max(p[0] for p in km_box)
            above = [item for item in items
                     if .5*kh < ky-sum(p[1] for p in item[0])/4 < 2.5*kh
                     and abs(max(p[0] for p in item[0])-kr) < img.width*.12]
            if not above:
                return
            anchor = max(above, key=lambda item: sum(p[1] for p in item[0])/4)
            ay = sum(p[1] for p in anchor[0])/4
            pieces = [item for item in items
                      if abs(sum(p[1] for p in item[0])/4-ay) < kh*.4
                      and min(p[0] for p in item[0]) > kr-img.width*.65]
            points = [p for item in pieces for p in item[0]]
            if not points:
                return
            left, right = min(p[0] for p in points), max(p[0] for p in points)
            top, bottom = min(p[1] for p in points), max(p[1] for p in points)
            lane_items = [([[left, top], [right, top], [right, bottom], [left, bottom]], '', 0)]
        ox, oy = offset
        rectangles = []
        for item in (date_items[0], lane_items[0], km_item):
            box = item[0]
            x0, x1 = min(p[0] for p in box), max(p[0] for p in box)
            y0, y1 = min(p[1] for p in box), max(p[1] for p in box)
            height = y1-y0
            # Right-aligned overlays: reserve room for an extra kilometre digit.
            left = x0 - (height * .8 if item is km_item else height * .15)
            rectangles.append([max(0, int(left+ox)), min(img.width, int(x1+ox+2)),
                               max(0, int(y0+oy)), min(img.height, int(y1+oy))])
        # The three fields must belong to one compact, aligned overlay.
        right_edges = [rect[1] for rect in rectangles]
        if max(right_edges)-min(right_edges) > img.width*.12:
            return
        self.size, self.boxes = img.size, rectangles

    def read(self, img):
        def miss(reason):
            self.layout_misses[reason] = self.layout_misses.get(reason, 0) + 1
            return None

        if self.boxes is None or img.size != self.size:
            return miss('no_layout')
        import numpy as np
        gray = np.array(img.convert('L'))
        items = get_reader().recognize(gray, horizontal_list=self.boxes[:2],
                                       free_list=[], detail=1)
        if len(items) != 2:
            return miss('box_count')
        date, lane = items
        # An OCR error in the lane digit does not imply that the layout moved.
        if not extract_date([date[1]]) or not re.search(r'(?i)\bl[a-z]{1,4}\b', _fold_text(lane[1])):
            return miss('anchors')
        if extract_lane([lane[1]], {})[0] is None:
            x0, x1, y0, y1 = self.boxes[1]
            trim = max(1, (y1-y0)//12)
            reread = get_reader().recognize(
                gray, horizontal_list=[[x0,x1,y0+trim,y1-trim]], free_list=[],
                detail=1, decoder='beamsearch', blocklist='|$[]{}',
            )
            if reread and extract_lane([reread[0][1]], {})[0] is not None:
                lane = reread[0]

        # Fit the current glyphs within the learned row, not the surrounding
        # background. The cache contains coordinates only, never field values.
        x0, x1, y0, y1 = self.boxes[2]
        margin = max(2, (y1-y0)//4)
        region = img.crop((max(0,x0-margin), max(0,y0-margin),
                           min(img.width,x1+margin), min(img.height,y1+margin)))
        detected = [item for item in _read_region(region) if _looks_like_chainage(item[1])]
        if not detected or len(detected) > 2:
            return miss('km_position')
        accepted, alternatives = set(), set()
        for item in detected:
            value, guesses = _verify_chainage(region, item)
            alternatives.update(guesses)
            if value:
                accepted.add(value)
        value = next(iter(accepted)) if len(accepted) == 1 else None
        self.layout_hits += 1
        lines = [date[1], lane[1]] + [item[1] for item in detected]
        return OCRLines(lines, value, alternatives,
                        None if value else 'Dòng lý trình chưa đủ rõ; cần đối chiếu ảnh.')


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


def _read_region(img):
    """Locate text at a capped resolution; recognize using original pixels."""
    import numpy as np
    results = get_reader().readtext(
        np.array(img.convert("RGB")), detail=1, paragraph=False,
        width_ths=0.7, height_ths=0.5, canvas_size=640,
    )
    return sorted(results, key=lambda item: (min(p[1] for p in item[0]), min(p[0] for p in item[0])))


def _ocr_image(img, allowlist=None):
    """Compatibility helper for the diagnostic scripts."""
    import numpy as np
    if allowlist is None:
        results = _read_region(img)
    else:
        results = get_reader().readtext(np.array(img.convert("RGB")), detail=1,
                                        allowlist=allowlist, canvas_size=640)
    return [(min(p[1] for p in box), text.strip(), float(conf))
            for box, text, conf in results if text.strip()]


def _looks_like_chainage(text):
    # Do not reinterpret years, addresses or vehicle plates as kilometre values.
    return bool(_chainage_candidates([text])) or bool(re.search(
        r"(?i)(?<!\w)[ky][a-z]{0,3}\s*\d.{2,}", text
    ))


def _verify_chainage(img, item):
    """Separate bright overlay strokes from shadows without forcing digits."""
    import numpy as np
    box, original_text, original_conf = item
    x0, y0 = min(p[0] for p in box), min(p[1] for p in box)
    x1, y1 = max(p[0] for p in box), max(p[1] for p in box)
    height = y1 - y0
    observations = []

    def collect(text, confidence):
        values = _chainage_candidates([text])
        if len(values) == 1:
            observations.append((next(iter(values)), float(confidence)))

    collect(original_text, original_conf)
    # Detector boxes include padding above/below the line. Remove a small part
    # of that padding, keeping the full horizontal extent and all thin digits.
    trim = round(height * .1)
    rect = (max(0, int(x0)), max(0, int(y0 + trim)),
            min(img.width, int(x1)), min(img.height, int(y1 - trim)))
    if rect[2] <= rect[0] or rect[3] <= rect[1]:
        return None, {value for value, _ in observations}
    gray = np.array(img.crop(rect).convert('L'))
    # Two thresholds retain white lettering at different brightness levels.
    # The original grayscale remains a fallback for other text colours.
    variants = [np.where(gray > threshold, 0, 255).astype(np.uint8)
                for threshold in (230, 210)] + [gray]
    for pixels in variants:
        readings = get_reader().recognize(
            pixels, detail=1, decoder="greedy", paragraph=False,
            allowlist="KkMmNnRr0123456789+ ",
        )
        for _, text, confidence in readings:
            collect(text, confidence)
        values = {value for value, _ in observations}
        if (len(values) == 1 and len(observations) >= 2
                and sum(conf >= .8 for _, conf in observations) >= 2):
            return next(iter(values)), values

    if not observations:
        return None, set()
    values = {value for value, _ in observations}
    best = {value: max(conf for v, conf in observations if v == value) for value in values}
    winner = max(best, key=best.get)
    support = sum(v == winner and conf >= .5 for v, conf in observations)
    runner_up = max((conf for v, conf in best.items() if v != winner), default=0)
    # Agreement and confidence are evidence, not a guarantee of correctness.
    accepted = (support >= 2 and best[winner] >= .75 and runner_up < .7
                or best[winner] >= .85 and best[winner] - runner_up >= .25)
    return (winner if accepted else None), values


def run_ocr(image_path, session=None):
    """Read date, lane and chainage together; validate only the detected Km box."""
    lines = []
    candidates = set()
    with Image.open(image_path) as source:
        img = ImageOps.exif_transpose(source).convert("RGB")
    if session is not None:
        cached = session.read(img)
        if cached is not None:
            return cached
    # Search the common upper-right overlay first at native text resolution.
    # A single whole-image fallback covers left, centre and bottom layouts.
    left = int(img.width * .42)
    regions = [
        (img.crop((left, 0, img.width, int(img.height * .40))), (left, 0)),
        (img, (0, 0)),
    ]
    for region, offset in regions:
        items = _read_region(region)
        lines.extend(text.strip() for _, text, _ in items if text.strip())
        km_items = [item for item in items if _looks_like_chainage(item[1])]
        # Too many matches are ambiguous; do not spend unbounded time retrying.
        if len(km_items) > 3:
            return OCRLines(lines, reason="Nhiều vùng số cần kiểm tra.")
        accepted = set()
        for item in km_items:
            value, alternatives = _verify_chainage(region, item)
            candidates.update(alternatives)
            if value:
                accepted.add(value)
                if session is not None and len(km_items) == 1:
                    session.learn(img, items, offset, item)
        if len(accepted) == 1:
            return OCRLines(lines, next(iter(accepted)), candidates)
        if km_items:
            return OCRLines(lines, candidates=candidates,
                            reason="Các lần đọc lý trình chưa thống nhất hoặc chưa đủ rõ.")
    return OCRLines(lines, candidates=candidates, reason="Không tìm thấy dòng lý trình rõ.")


def _chainage_candidates(lines):
    """Read explicit kilometre + metre pairs; never invent/delete digits."""
    pattern = re.compile(
        r"(?<![\w+])(?P<prefix>[kKyY][a-zA-Z]{0,3}\s*)?"
        r"(?P<km>[0-9OoIl|]{1,4})\s*\+\s*(?P<metres>[0-9OoIl|]{2,3})(?![\w+])"
    )
    candidates = set()
    translation = str.maketrans({"O": "0", "o": "0", "I": "1", "l": "1", "|": "1"})
    for line in lines:
        line = re.sub(r"\+{2,}", "+", line.replace("＋", "+")).strip()
        for match in pattern.finditer(line):
            # A bare number is acceptable only when it is the entire text box.
            if not match["prefix"] and match.group(0).strip() != line:
                continue
            km = int(match["km"].translate(translation))
            metres = int(match["metres"].translate(translation))
            candidates.add(f"km{km}+{metres:03d}")
    return candidates


def extract_chainage(lines):
    """Return one unambiguous result, including the image-level verification."""
    if isinstance(lines, OCRLines):
        return lines.chainage
    candidates = _chainage_candidates(lines)
    return next(iter(candidates)) if len(candidates) == 1 else None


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


def extract_exif_date(image_path):
    """Lay ngay chup tu metadata khi co, tin cay hon OCR timestamp."""
    try:
        with Image.open(image_path) as img:
            exif = img.getexif()
            # 36867: DateTimeOriginal, 36868: DateTimeDigitized, 306: DateTime
            for tag in (36867, 36868, 306):
                value = exif.get(tag)
                if not value:
                    continue
                try:
                    return datetime.strptime(str(value).strip(), "%Y:%m:%d %H:%M:%S").strftime("%d-%m-%Y")
                except ValueError:
                    continue
    except (OSError, ValueError):
        pass
    return None


def _normalize_lane(text):
    """Chuan hoa text lan duong: thay dau cham/gach bang khoang trang, strip."""
    # OCR doi khi doc dau cham thay khoang trang: "lan 1.trai tuyen" -> "lan 1 trai tuyen"
    normalized = re.sub(r"[._\-,]", " ", text)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    return normalized


def _fold_text(text):
    """Bo dau de so sanh ben vung hon voi ket qua OCR tieng Viet."""
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(ch for ch in text if unicodedata.category(ch) != "Mn").replace("đ", "d")


def _has_fuzzy_word(text, target, cutoff=0.64):
    words = re.findall(r"[a-z]+", _fold_text(text))
    return any(SequenceMatcher(None, word, target).ratio() >= cutoff for word in words)


_LANE_NUMBERED_ALIAS = re.compile(
    r"(?<![\w+])(?:l(?:[àa]n)?\s*)?(?P<number>\d+)\s*"
    r"(?P<side>pt|tt|ph[ảa]i\s*tuy[ếe]n|tr[áa]i\s*tuy[ếe]n)(?!\w)",
    re.IGNORECASE,
)
_LANE_DIRECTION = re.compile(
    r"(?<!\w)(?:ph[ảa]i|tr[áa]i)\s*tuy[ếe]n(?!\w)", re.IGNORECASE,
)


def _canonical_lane_alias(text):
    """Expand explicit aliases without guessing a missing lane number."""
    match = _LANE_NUMBERED_ALIAS.fullmatch(text)
    if match:
        side = _fold_text(match['side'])
        return f"L{match['number']}{'PT' if side.startswith('p') else 'TT'}"
    folded = re.sub(r'\s+', '', _fold_text(text))
    if folded in ('pt', 'phaituyen'):
        return 'PT'
    if folded in ('tt', 'traituyen'):
        return 'TT'
    return None


def _lookup_abbreviation(lane_text, abbreviations, context_text=""):
    norm = _normalize_lane(lane_text)

    # So sanh truc tiep sau normalize; bo dau de mot bang viet tat khong
    # can liet ke rieng ca hai cach go co dau/khong dau.
    for key, value in abbreviations.items():
        if key.startswith("_"):
            continue
        if _fold_text(_normalize_lane(key)) == _fold_text(norm):
            return value

    alias = _canonical_lane_alias(norm)
    if alias:
        return alias

    # Tu tao viet tat: "lan 1 trai tuyen" -> L1TT
    digits = re.findall(r"\d+", lane_text)
    if digits:
        abbr = "L" + "".join(digits)
        direction_map = {
            "trai": "T", "trái": "T", "left": "L",
            "phai": "P", "phải": "P", "right": "R",
        }
        # Kiem tra tung tu va ca substring (xu ly OCR sai nhu 'utrái', 'tLỰéc')
        full_norm_lower = norm.lower()
        for direction_key, direction_val in direction_map.items():
            if direction_key in full_norm_lower:
                abbr += direction_val
                break  # Chi lay huong chinh (trai hoac phai), khong lap
        # Xu ly sai mot nguyen am co dau ("trai" -> "trei") va truong hop
        # "tuyen" bi EasyOCR tach thanh dong lien ke.
        fuzzy_source = f"{norm} {context_text}"
        if abbr == "L" + "".join(digits):
            if _has_fuzzy_word(fuzzy_source, "trai"):
                abbr += "T"
            elif _has_fuzzy_word(fuzzy_source, "phai"):
                abbr += "P"
        if _has_fuzzy_word(fuzzy_source, "tuyen"):
            abbr += "T"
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

    for index, line in enumerate(lines):
        # A vertical stroke is a common misreading of the lane number 1.
        line = re.sub(r"(?i)(\bl[^\W\d_]{1,4}\s+)[|Il](?=\s|$)", r"\g<1>1", line)
        context = " ".join(lines[max(0, index - 1): index + 2])
        # Thu pattern chinh xac truoc
        m = lane_exact.search(line)
        if m:
            raw = _extract_from_match(m.start(), line)
            abbr = _lookup_abbreviation(raw, abbreviations, context)
            return raw, abbr

        # Thu pattern mo (bat OCR sai)
        m = lane_fuzzy.search(line)
        if m:
            raw = _extract_from_match(m.start(), line)
            abbr = _lookup_abbreviation(raw, abbreviations, context)
            return raw, abbr

        # Explicit short forms can appear on their own or before the Km field.
        normalized = _normalize_lane(unicodedata.normalize('NFC', line))
        m = _LANE_NUMBERED_ALIAS.search(normalized)
        if m:
            raw = m.group(0)
            return raw, _lookup_abbreviation(raw, abbreviations)

    # Prefer a numbered lane anywhere in the OCR output over a direction alone.
    # Only complete words/standalone codes qualify, not fragments of addresses.
    for line in lines:
        normalized = _normalize_lane(unicodedata.normalize('NFC', line))
        m = _LANE_DIRECTION.search(normalized)
        if m:
            raw = m.group(0)
            return raw, _lookup_abbreviation(raw, abbreviations)
        if normalized.lower() in ('pt', 'tt'):
            return line.strip(), _lookup_abbreviation(normalized, abbreviations)
        folded = _fold_text(normalized)
        for key, value in abbreviations.items():
            if not key.startswith('_') and folded in (
                _fold_text(_normalize_lane(key)), _fold_text(_normalize_lane(value)),
            ):
                return line.strip(), value

    return None, None


def extract_all(image_path, abbreviations, session=None):
    result = {
        "image_path": image_path,
        "lines": [],
        "chainage": None,
        "date": None,
        "lane_raw": None,
        "lane_abbr": None,
        "error": None,
        "review_reason": None,
        "chainage_candidates": [],
    }
    try:
        lines = run_ocr(image_path, session=session)
        result["lines"] = lines
        result["chainage"] = extract_chainage(lines)
        result["review_reason"] = lines.reason
        result["chainage_candidates"] = lines.candidates
        result["date"] = extract_exif_date(image_path) or extract_date(lines)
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
