"""Tạo báo cáo bằng dữ liệu minh họa, không đọc cơ sở dữ liệu người dùng."""
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chuong_trinh"))
from project_store import ProjectStore
from excel_report import export_report


def main():
    output = Path(__file__).resolve().parent / "Bao_cao_mau_don_gian.xlsx"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        store = ProjectStore(root / "demo.sqlite3")
        project = store.create_project("TUYẾN A — DỮ LIỆU MINH HỌA")
        before = store.create_survey(project, "Khảo sát 2024 (mẫu)")
        current = store.create_survey(project, "Khảo sát 2026 (mẫu)")

        def record(name, km, lane="L1TT", available=True):
            path = root / name
            if available:
                path.write_bytes(b"demo")
            return dict(img_path=str(path), old_name=name, chainage=km, date="03-11-2026", lane=lane,
                        new_name=f"{km}_{lane}_03-11-2026.jpg", ext=".jpg", status="ok",
                        ocr_lines=[km, lane], review_reason="", candidates=[])

        old = [record(f"2024_{i}.jpg", km) for i, km in enumerate([
            "km45+500", "km45+500", "km45+600", "km45+600", "km45+700", "km45+700", "km45+800"])]
        now = [record("2026_01.jpg", "km45+500"), record("2026_02.jpg", "km45+500"),
               record("2026_03.jpg", "km45+600", available=False), record("2026_04.jpg", "km45+800"),
               record("2026_05.jpg", "km45+900"), record("2026_06.jpg", "km46+000", available=False),
               record("2026_07.jpg", "", "")]
        store.save_images(before, old)
        ids = store.save_images(current, now)
        items = store.begin_export(current, str(root / "ket_qua"), [(i, r["new_name"]) for i, r in zip(ids, now)])
        for idx, item in enumerate(items):
            if idx == 6:
                continue
            if idx == 2:
                store.finish_item(item, False, "Không tìm thấy file nguồn. Kiểm tra lại thư mục ảnh.")
            else:
                result = root / f"ket_qua_{idx}.jpg"
                result.write_bytes(b"demo")
                store.finish_item(item, True, str(result))
        export_report(store, current, output, before)
    print("Sample report generated.")


if __name__ == "__main__":
    main()
