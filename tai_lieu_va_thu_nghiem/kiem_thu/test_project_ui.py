"""Hidden Tk integration test; OCR is stubbed to avoid loading/downloading a model."""
import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
APP_DIR = Path(__file__).resolve().parents[2] / "chuong_trinh"
sys.path.insert(0, str(APP_DIR))
from unittest.mock import patch

import customtkinter as ctk
import project_ui
from project_store import ProjectStore


class ProjectUITests(unittest.TestCase):
    def test_edit_reopen_export_and_dialogs(self):
        stub = types.ModuleType("ocr_engine")
        stub.extract_all = lambda *a, **kw: None
        stub.build_new_filename = lambda *a: ""
        stub.OCRSession = object
        spec = importlib.util.spec_from_file_location("app_under_test", APP_DIR / "main.py")
        module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {"ocr_engine": stub}):
            spec.loader.exec_module(module)
        original_root_init = ctk.CTk.__init__
        original_top_init = ctk.CTkToplevel.__init__

        def hidden_root(root, *a, **kw):
            original_root_init(root, *a, **kw)
            root.withdraw()

        def hidden_top(root, *a, **kw):
            original_top_init(root, *a, **kw)
            root.withdraw()

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            store = ProjectStore(root / "ui.sqlite3")
            project = store.create_project("Dự án thử")
            survey = store.create_survey(project, "2026")
            source = root / "a.jpg"
            source.write_bytes(b"sample")
            store.save_images(survey, [dict(img_path=str(source), old_name="a.jpg", ext=".jpg",
                chainage="km45+500", date="01-11-2026", lane="L1TT", new_name="custom.jpg",
                status="ok", ocr_lines=[], review_reason=None, candidates=[])])
            with patch("project_ui.ProjectStore", return_value=store), \
                 patch.object(ctk.CTk, "__init__", hidden_root), \
                 patch.object(ctk.CTkToplevel, "__init__", hidden_top), \
                 patch("project_ui.messagebox.showinfo"):
                app = module.App()
                try:
                    app._load_survey(survey)
                    app.update_idletasks()
                    self.assertEqual(app.rows[0]["var_new_name"].get(), "custom.jpg")
                    app.rows[0]["var_date"].set("03/11/2026")
                    app.rows[0]["var_lane"].set("L2PT")
                    app.fmt_order.set("Lý trình → Làn → Ngày")
                    self.assertEqual(app.rows[0]["var_new_name"].get(), "km45+500_L2PT_03-11-2026.jpg")
                    self.assertTrue(app._save_project_data())
                    app._load_survey(survey)
                    self.assertEqual(app.rows[0]["var_lane"].get(), "L2PT")
                    app.output_folder.set(str(root / "out"))
                    for _ in range(2):
                        with patch.object(module.messagebox, "askyesno", side_effect=[True, False]):
                            app._rename_all()
                    history = store.history(survey)
                    self.assertEqual(len(history), 2)
                    self.assertTrue(history[0]["actual_path"].endswith("_2.jpg"))
                    self.assertEqual(len(store.images(survey)), 1)
                    # Completed OCR rows are persisted immediately and appended to the survey.
                    second = root / "b.jpg"
                    second.write_bytes(b"second")
                    app.processing = True
                    app.scan_started = module.time.perf_counter()
                    app._receive_scan_row(dict(img_path=str(second), old_name="b.jpg", ext=".jpg",
                        chainage="km46+000", date="03-11-2026", lane="L1TT", new_name="",
                        status="ok", ocr_lines=[], review_reason=None, candidates=[]))
                    self.assertEqual(len(store.images(survey)), 2)
                    app._scan_done(1)
                    app.rows[1]["var_lane"].set("L2TT")
                    app.after(850, app.quit)
                    app.mainloop()
                    self.assertEqual(store.images(survey)[1]["lane"], "L2TT")
                    app._load_survey(survey)
                    self.assertEqual(len(app.rows), 2)
                    # Re-scanning the same folder should preserve corrections and skip existing paths.
                    app.folder_path.set(str(root))
                    app._start_scan()
                    self.assertFalse(app.processing)
                    self.assertEqual(app.rows[1]["var_lane"].get(), "L2TT")
                    for callback in (app._project_picker, app._show_history, app._report_dialog):
                        callback()
                        app.update_idletasks()
                        for child in app.winfo_children():
                            if isinstance(child, ctk.CTkToplevel):
                                child.destroy()
                finally:
                    app.destroy()


if __name__ == "__main__":
    unittest.main()
