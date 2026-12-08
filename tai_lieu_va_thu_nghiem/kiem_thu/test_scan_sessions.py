"""Exercise folder/session boundaries and export scope with hidden Tk and fake OCR."""
import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"
sys.path.insert(0, str(APP_DIR))

import customtkinter as ctk
from project_store import ProjectStore


class ScanSessionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.store = ProjectStore(self.root / "test.sqlite3")
        stub = types.ModuleType("ocr_engine")
        stub.extract_all = lambda *a, **kw: dict(chainage="km1+000", date="27-11-2026",
                                                lane_abbr="L1", lines=[])
        stub.build_new_filename = lambda *a: "name.jpg"
        stub.OCRSession = object
        spec = importlib.util.spec_from_file_location("session_app", APP_DIR / "main.py")
        self.module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {"ocr_engine": stub}):
            spec.loader.exec_module(self.module)
        original_init = ctk.CTk.__init__

        def hidden(root, *args, **kwargs):
            original_init(root, *args, **kwargs)
            root.withdraw()

        with patch("project_ui.ProjectStore", return_value=self.store), \
             patch.object(ctk.CTk, "__init__", hidden):
            self.app = self.module.App()
        self.addCleanup(self.close_app)
        for name in ("showinfo", "showwarning", "showerror"):
            mock = patch.object(self.module.messagebox, name)
            setattr(self, name, mock.start())
            self.addCleanup(mock.stop)
        self.a = self.root / "first"
        self.b = self.root / "second"
        for folder, content in ((self.a, b"first photo"), (self.b, b"second photo")):
            folder.mkdir()
            (folder / "photo.jpg").write_bytes(content)

    def close_app(self):
        # Cancel Tk/CTk timers before creating another root in the next test.
        for job in self.app.tk.call("after", "info"):
            self.app.tk.call("after", "cancel", job)
        self.app.destroy()

    def pick(self, folder, choice=None):
        with patch.object(self.module.filedialog, "askdirectory", return_value=str(folder)), \
             patch.object(self.app, "_choose_action", return_value=choice):
            self.app._pick_folder()

    def scan(self):
        # Run the real scan pipeline deterministically, without a worker or OCR model.
        def thread(target, args, daemon):
            return types.SimpleNamespace(start=lambda: target(*args))
        with patch.object(self.module.threading, "Thread", side_effect=thread), \
             patch.object(self.app, "after", side_effect=lambda delay, fn, *args: fn(*args)):
            self.app._start_scan()
        self.showerror.assert_not_called()

    def export(self):
        with patch.object(self.module.messagebox, "askyesno", side_effect=[True, False]):
            self.app._rename_all()
        self.showerror.assert_not_called()

    def test_quick_replace_exports_only_new_folder_without_database_records(self):
        self.pick(self.a, "quick")
        self.assertTrue(self.app._quick_mode)
        self.scan()
        self.export()
        old_output = list((self.a / "đã_đổi_tên").glob("*.jpg"))
        self.assertEqual(len(old_output), 1)
        self.pick(self.b, "replace")
        self.assertEqual(self.app.rows, [])
        self.assertEqual(self.app.btn_rename.cget("state"), "disabled")
        self.scan()
        self.export()
        new_output = list((self.b / "đã_đổi_tên").glob("*.jpg"))
        self.assertEqual([p.read_bytes() for p in new_output], [b"second photo"])
        self.assertTrue(old_output[0].exists())
        with self.store.connect() as db:
            for table in ("projects", "surveys", "images", "events", "exports", "export_items"):
                self.assertEqual(db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0], 0)

    def test_append_preserves_edits_and_exports_both_folders(self):
        self.pick(self.a, "quick")
        self.scan()
        self.app.rows[0]["var_new_name"].set("custom.jpg")
        self.pick(self.b, "append")
        self.scan()
        self.assertEqual(len(self.app.rows), 2)
        self.assertEqual(self.app.rows[0]["var_new_name"].get(), "custom.jpg")
        self.export()
        self.assertEqual(sorted(p.read_bytes() for p in (self.b / "đã_đổi_tên").glob("*.jpg")),
                         [b"first photo", b"second photo"])
        self.scan()
        self.assertEqual(len(self.app.rows), 2)

    def test_cancel_or_empty_folder_preserves_current_session(self):
        self.pick(self.a, "quick")
        self.scan()
        row = self.app.rows[0]
        self.pick(self.b, None)
        self.assertIs(self.app.rows[0], row)
        self.assertEqual(self.app.folder_path.get(), str(self.a))
        empty = self.root / "empty"
        empty.mkdir()
        self.pick(empty, "replace")
        self.assertIs(self.app.rows[0], row)
        self.assertEqual(self.app.folder_path.get(), str(self.a))

    def test_project_replace_retains_history_and_reuses_saved_corrections(self):
        pid = self.store.create_project("Project")
        sid = self.store.create_survey(pid, "Survey")
        self.app._load_survey(sid)
        self.pick(self.a)
        self.scan()
        self.app.rows[0]["var_new_name"].set("corrected.jpg")
        self.export()
        self.pick(self.b, "replace")
        self.assertEqual(len(self.store.images(sid)), 1)
        self.scan()
        self.export()
        self.assertEqual(len(self.store.images(sid)), 2)
        history = self.store.history(sid)
        self.assertEqual(len(history), 2)
        self.assertEqual(Path(history[0]["actual_path"]).read_bytes(), b"second photo")
        self.assertEqual(len(list((self.b / "đã_đổi_tên").glob("*.jpg"))), 1)
        self.pick(self.a, "replace")
        with patch.object(self.module, "extract_all") as ocr:
            self.scan()
            ocr.assert_not_called()
        self.assertEqual(len(self.app.rows), 1)
        self.assertEqual(self.app.rows[0]["var_new_name"].get(), "corrected.jpg")
        self.assertEqual(self.app.btn_rename.cget("state"), "normal")
        self.app._load_survey(sid)
        self.assertEqual(len(self.app.rows), 2)

    def test_switch_modes_and_protect_temporary_work(self):
        self.pick(self.a, "quick")
        self.scan()
        pid = self.store.create_project("Project")
        sid = self.store.create_survey(pid, "Survey")
        with patch.object(self.module.messagebox, "askyesno", return_value=False):
            self.assertFalse(self.app._load_survey(sid))
            self.assertTrue(self.app._quick_mode)
            self.assertEqual(len(self.app.rows), 1)
            with patch.object(self.app, "destroy") as destroy:
                self.app._close_project_app()
                destroy.assert_not_called()
        with patch.object(self.module.messagebox, "askyesno", return_value=True):
            self.assertTrue(self.app._load_survey(sid))
        self.assertFalse(self.app._quick_mode)
        self.assertEqual(self.app.rows, [])
        self.pick(self.b)
        self.scan()
        self.app.rows[0]["var_new_name"].set("saved-before-switch.jpg")
        self.assertTrue(self.app._start_quick_mode())
        self.assertEqual(self.app.rows, [])
        self.assertIsNone(self.app.survey_id)
        self.assertEqual(self.store.images(sid)[0]["new_name"], "saved-before-switch.jpg")

    def test_initial_mode_cancel_leaves_app_empty(self):
        self.pick(self.a, None)
        self.assertEqual(self.app.folder_path.get(), "")
        self.assertFalse(self.app._quick_mode)
        self.assertIsNone(self.app.survey_id)

    def test_project_choice_resumes_folder_selection(self):
        pid = self.store.create_project("Project")
        sid = self.store.create_survey(pid, "Survey")
        def select_project():
            self.app._load_survey(sid)
        with patch.object(self.app, "_project_picker", side_effect=select_project):
            self.pick(self.a, "project")
        self.assertEqual(self.app.survey_id, sid)
        self.assertEqual(self.app.folder_path.get(), str(self.a))

    def test_failed_save_does_not_replace_project_session(self):
        pid = self.store.create_project("Project")
        sid = self.store.create_survey(pid, "Survey")
        self.app._load_survey(sid)
        self.pick(self.a)
        self.scan()
        with patch.object(self.app, "_save_project_data", return_value=False):
            self.pick(self.b, "replace")
        self.assertEqual(self.app.folder_path.get(), str(self.a))
        self.assertEqual(len(self.app.rows), 1)

    def test_real_choice_dialog_buttons_and_cancel(self):
        original_init = ctk.CTkToplevel.__init__
        def hidden(win, *args, **kwargs):
            original_init(win, *args, **kwargs)
            win.withdraw()
        for label, expected in (("2. Chỉ quét thư mục mới", "replace"), ("Hủy", None)):
            def click(label=label):
                win = next(w for w in self.app.winfo_children() if isinstance(w, ctk.CTkToplevel))
                button = next(w for w in win.winfo_children()
                              if isinstance(w, ctk.CTkButton) and w.cget("text") == label)
                button.invoke()
            self.app.after(30, click)
            with patch.object(ctk.CTkToplevel, "__init__", hidden):
                result = self.app._choose_action("Quét thư mục ảnh", "Chọn phạm vi xử lý.",
                    [("append", "1. Tiếp tục với phiên cũ"), ("replace", "2. Chỉ quét thư mục mới")])
            self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
