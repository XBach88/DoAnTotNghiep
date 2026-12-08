"""Run from project root: python -m unittest discover -s tai_lieu_va_thu_nghiem/kiem_thu -p test_project_store.py"""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import sys
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"
sys.path.insert(0, str(APP_DIR))

from openpyxl import load_workbook
from project_store import ProjectStore
from excel_report import export_report, DATA_ROW
from file_renamer import copy_to_folder


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.store = ProjectStore(self.root / "test.sqlite3")
        self.project = self.store.create_project("Tuyến A")
        self.old = self.store.create_survey(self.project, "2024")
        self.new = self.store.create_survey(self.project, "2026")

    def record(self, name="a.jpg", chainage="km45+500", lane="L1TT"):
        path = self.root / name
        path.write_bytes(b"sample")
        return dict(img_path=str(path), old_name=name, chainage=chainage, date="03-11-2026",
                    lane=lane, new_name="km45+500_L1TT_03-11-2026.jpg", ext=".jpg",
                    status="ok", ocr_lines=["km45+500"], review_reason=None, candidates=[])

    def test_reopen_deduplicate_and_keep_edit_history(self):
        record = self.record()
        first = self.store.save_images(self.new, [record])[0]
        self.assertEqual(self.store.save_images(self.new, [record]), [first])
        self.assertEqual(len(self.store.events(self.new)), 1)
        record["lane"] = "L2PT"
        self.store.save_images(self.new, [record])
        reopened = ProjectStore(self.store.path)
        self.assertEqual(reopened.images(self.new)[0]["lane"], "L2PT")
        self.assertEqual(len(reopened.events(self.new)), 2)
        self.assertEqual(json.loads(reopened.events(self.new)[0]["snapshot"])["lane"], "L1TT")

    def test_same_source_in_separate_surveys(self):
        record = self.record()
        a = self.store.save_images(self.old, [record])[0]
        b = self.store.save_images(self.new, [record])[0]
        self.assertNotEqual(a, b)

    def test_export_snapshot_actual_collision_path_and_missing_source(self):
        record = self.record()
        image_id = self.store.save_images(self.new, [record])[0]
        for _ in range(2):
            item = self.store.begin_export(self.new, str(self.root / "output"), [(image_id, "result.jpg")])[0]
            ok, path = copy_to_folder(record["img_path"], str(self.root / "output"), "result.jpg")
            self.store.finish_item(item, ok, path)
        self.assertTrue(self.store.history(self.new)[0]["actual_path"].endswith("result_2.jpg"))
        record["date"] = "04-11-2026"
        self.store.save_images(self.new, [record])
        self.assertEqual(json.loads(self.store.history(self.new)[0]["snapshot"])["date"], "03-11-2026")
        Path(record["img_path"]).unlink()
        inventory = self.store.inventory(self.new)
        self.assertEqual(len(inventory), 1)
        self.assertFalse(inventory[0]["source_exists"])
        self.assertTrue(inventory[0]["available_path"])

    def test_pending_failed_exports_and_scope_validation(self):
        image_id = self.store.save_images(self.old, [self.record()])[0]
        with self.assertRaises(ValueError):
            self.store.begin_export(self.new, "out", [(image_id, "a.jpg")])
        self.assertEqual(self.store.history(self.new), [])
        item = self.store.begin_export(self.old, "out", [(image_id, "a.jpg")])[0]
        self.assertEqual(self.store.history(self.old)[0]["status"], "Chưa xác nhận")
        self.store.finish_item(item, False, "source missing")
        self.assertEqual(self.store.history(self.old)[0]["error"], "source missing")

    def test_comparison_missing_unknown_new_and_file_availability(self):
        self.store.save_images(self.old, [self.record("old1.jpg"), self.record("old2.jpg"),
                                         self.record("old3.jpg", "km46+000")])
        now = self.record("now.jpg", "KM045 + 500", "l1tt")
        self.store.save_images(self.new, [now, self.record("unknown.jpg", "", ""),
                                         self.record("extra.jpg", "km47+000")])
        Path(now["img_path"]).unlink()
        rows, excluded = self.store.compare(self.new, self.old)
        self.assertEqual(excluded, [0, 1])
        self.assertEqual(rows[0][2:8], [2, 2, 1, 0, 1, 2])
        self.assertEqual(rows[1][-1], "Chưa có ảnh đợt này")
        self.assertEqual(rows[2][-1], "Vị trí mới")

    def test_reject_cross_project_or_self_comparison(self):
        other = self.store.create_survey(self.store.create_project("Tuyến B"), "2026")
        for ref in (other, self.new):
            with self.assertRaises(ValueError):
                self.store.compare(self.new, ref)

    def test_name_constraints_and_settings(self):
        with self.assertRaises(ValueError):
            self.store.create_project(" ")
        with self.assertRaises(sqlite3.IntegrityError):
            self.store.create_survey(self.project, "2026")
        self.store.save_settings(self.new, {"order": "Làn → Ngày → Lý trình"})
        self.assertEqual(json.loads(self.store.survey(self.new)["settings"])["order"], "Làn → Ngày → Lý trình")

    def test_excel_sheets_unicode_and_formula_safety(self):
        record = self.record()
        record["new_name"] = '=HYPERLINK("example")'
        self.store.save_images(self.new, [record])
        self.store.save_images(self.old, [self.record("prior.jpg", "km46+000")])
        target = self.root / "Báo cáo.xlsx"
        export_report(self.store, self.new, target, self.old)
        book = load_workbook(target)
        try:
            self.assertEqual(set(book.sheetnames), {"Tổng quan", "Chi tiết ảnh", "Lịch sử xuất", "Lịch sử xử lý", "Đối chiếu", "Cần bổ sung"})
            self.assertEqual(book["Chi tiết ảnh"][f"F{DATA_ROW}"].data_type, "s")
            self.assertEqual(book["Chi tiết ảnh"][f"F{DATA_ROW}"].value, record["new_name"])
            self.assertEqual(book["Cần bổ sung"].max_row, DATA_ROW)
            self.assertEqual(book.sheetnames[0], "Tổng quan")
            summary = dict(book["Tổng quan"].iter_rows(min_row=DATA_ROW, values_only=True))
            self.assertEqual(summary["Tổng số ảnh"], 1)
            self.assertEqual(summary["Ảnh còn file nguồn hoặc bản xuất"], 1)
            self.assertEqual(book["Chi tiết ảnh"].freeze_panes, f"A{DATA_ROW}")
            self.assertTrue(book["Chi tiết ảnh"].auto_filter.ref)
            self.assertEqual(len(book["Tổng quan"]._charts), 0)
        finally:
            book.close()

    def test_empty_report(self):
        target = self.root / "empty.xlsx"
        export_report(self.store, self.new, target)
        book = load_workbook(target)
        try:
            self.assertEqual(book["Chi tiết ảnh"][f"A{DATA_ROW}"].value, "Chưa có dữ liệu.")
            self.assertEqual(len(book["Chi tiết ảnh"].tables), 0)
            self.assertEqual(len(book["Tổng quan"]._charts), 0)
            summary = dict(book["Tổng quan"].iter_rows(min_row=DATA_ROW, values_only=True))
            self.assertEqual(summary["Tổng số ảnh"], 0)
            self.assertEqual(summary["Đối chiếu"], "Chưa chọn đợt tham chiếu")
            self.assertNotIn("Đối chiếu", book.sheetnames)
        finally:
            book.close()

    def test_report_distinguishes_missing_records_files_and_unknown_locations(self):
        self.store.save_images(self.old, [self.record("old1.jpg"), self.record("old2.jpg")])
        current = self.record("current.jpg")
        ids = self.store.save_images(self.new, [current, self.record("unknown.jpg", "", "")])
        Path(current["img_path"]).unlink()
        item = self.store.begin_export(self.new, "out", [(ids[0], "out.jpg")])[0]
        self.store.finish_item(item, False, "File missing")
        with self.store.connect() as db:
            db.execute("UPDATE exports SET created_at=?", ("2026-11-03T22:30:00+00:00",))
        target = self.root / "comparison.xlsx"
        export_report(self.store, self.new, target, self.old)
        book = load_workbook(target)
        try:
            summary = dict(book["Tổng quan"].iter_rows(min_row=DATA_ROW, values_only=True))
            self.assertEqual([summary[key] for key in ("Tổng số ảnh", "Ảnh còn file nguồn hoặc bản xuất",
                             "Ảnh không tìm thấy file", "Ảnh thiếu/sai lý trình hoặc mã làn")], [2, 1, 1, 1])
            needed = book["Cần bổ sung"]
            self.assertEqual(needed[f"E{DATA_ROW}"].value, 1)
            self.assertEqual(needed[f"F{DATA_ROW}"].value, 1)
            self.assertEqual(book["Lịch sử xuất"][f"B{DATA_ROW}"].value.strftime("%d/%m/%Y %H:%M"), "04/11/2026 05:30")
            self.assertEqual(book["Chi tiết ảnh"][f"H{DATA_ROW}"].value, "Không tìm thấy file")
        finally:
            book.close()


if __name__ == "__main__":
    unittest.main()
