"""Collect reproducible test evidence and isolated application screenshots."""
import ctypes
import importlib.metadata
import importlib.util
import io
import json
import platform
import shutil
import sqlite3
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
APP_DIR = ROOT / "chuong_trinh"
ASSETS = OUT / "minh_chung"
ASSETS.mkdir(exist_ok=True)
sys.path.insert(0, str(APP_DIR))


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_tests():
    testdir = ROOT / "tai_lieu_va_thu_nghiem" / "kiem_thu"
    output = io.StringIO()
    results = []
    for name in ("test_project_store", "test_ocr_regressions", "test_project_ui"):
        module = load_module(name, testdir / (name + ".py"))
        result = unittest.TextTestRunner(stream=output, verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromModule(module))
        results.append(dict(suite=name, run=result.testsRun, failures=len(result.failures),
                            errors=len(result.errors), skipped=len(result.skipped)))
    (ASSETS / "ket_qua_kiem_thu.txt").write_text(output.getvalue(), encoding="utf-8")
    env = dict(date="2026-11-11", python=platform.python_version(), os=platform.platform(),
               sqlite=sqlite3.sqlite_version,
               packages={name: importlib.metadata.version(name) for name in
                         ["easyocr", "torch", "torchvision", "Pillow", "customtkinter", "openpyxl"]},
               tests=results)
    (ASSETS / "moi_truong_va_kiem_thu.json").write_text(json.dumps(env, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(env, ensure_ascii=False), flush=True)


def capture(window, filename):
    import win32gui
    import win32ui
    import win32con
    from PIL import Image
    window.update()
    handle = win32gui.GetAncestor(window.winfo_id(), 2)
    # Keep the window behind the user's work, but within the virtual display so
    # Tk Canvas and ttk controls receive their normal paint messages.
    win32gui.SetWindowPos(handle, win32con.HWND_BOTTOM, 0, 0, 0, 0,
                         win32con.SWP_NOSIZE | win32con.SWP_NOACTIVATE)
    window.after(400, window.quit)
    window.mainloop()
    win32gui.RedrawWindow(handle, None, None, win32con.RDW_INVALIDATE | win32con.RDW_UPDATENOW | win32con.RDW_ALLCHILDREN)
    window.update()
    left, top, right, bottom = win32gui.GetWindowRect(handle)
    width, height = right-left, bottom-top
    dc = win32gui.GetWindowDC(handle)
    source = win32ui.CreateDCFromHandle(dc)
    target = source.CreateCompatibleDC()
    bitmap = win32ui.CreateBitmap()
    bitmap.CreateCompatibleBitmap(source, width, height)
    target.SelectObject(bitmap)
    try:
        ok = ctypes.windll.user32.PrintWindow(handle, target.GetSafeHdc(), 2)
        if not ok:
            raise RuntimeError("PrintWindow failed")
        image = Image.frombuffer("RGB", (width, height), bitmap.GetBitmapBits(True), "raw", "BGRX", 0, 1)
        image.save(ASSETS / filename)
    finally:
        win32gui.DeleteObject(bitmap.GetHandle())
        target.DeleteDC()
        source.DeleteDC()
        win32gui.ReleaseDC(handle, dc)


def screenshots():
    import customtkinter as ctk
    import project_ui
    from PIL import Image
    from project_store import ProjectStore
    from file_renamer import copy_to_folder
    from excel_report import export_report

    # Real UI; only the OCR import is stubbed because rows are prepared demonstration data.
    stub = types.ModuleType("ocr_engine")
    stub.extract_all = lambda *a, **kw: None
    stub.build_new_filename = lambda *a: ""
    stub.OCRSession = object
    with patch.dict(sys.modules, {"ocr_engine": stub}):
        app_module = load_module("report_application", APP_DIR / "main.py")

    demo = ASSETS / "du_lieu_minh_hoa"
    demo.mkdir(exist_ok=True)
    store = ProjectStore(demo / "minh_hoa.sqlite3")
    pid = store.create_project("Dự án minh họa ChainageTag")
    prior = store.create_survey(pid, "Khảo sát đợt 1")
    current = store.create_survey(pid, "Khảo sát đợt 2")

    def row(index, chainage, lane, phase):
        source = demo / f"anh_{phase}_{index:02d}.jpg"
        Image.new("RGB", (640, 480), "#CBD5E1").save(source)
        date = "11-11-2026"
        name = f"{chainage}_{date}_{lane}.jpg" if chainage else ""
        return dict(img_path=str(source), old_name=source.name, ext=".jpg", chainage=chainage,
                    date=date, lane=lane, new_name=name, status="ok" if chainage else "warn",
                    ocr_lines=[], review_reason=None if chainage else "Cần kiểm tra lý trình", candidates=[])

    old_rows = [row(1, "km45+500", "L1TT", 1), row(2, "km45+500", "L1TT", 1),
                row(3, "km46+000", "L2TT", 1)]
    new_rows = [row(1, "km45+500", "L1TT", 2), row(2, "km46+000", "L2TT", 2),
                row(3, "km46+500", "L1PT", 2), row(4, "", "L2TT", 2)]
    store.save_images(prior, old_rows)
    ids = store.save_images(current, new_rows)
    new_rows[0]["date"] = "10-11-2026"
    new_rows[0]["new_name"] = "km45+500_10-11-2026_L1TT.jpg"
    store.save_images(current, new_rows)
    destination = demo / "anh_da_xuat"
    item_ids = store.begin_export(current, str(destination), [(ids[i], new_rows[i]["new_name"]) for i in range(3)])
    for i, item in enumerate(item_ids):
        ok, result = copy_to_folder(new_rows[i]["img_path"], str(destination), new_rows[i]["new_name"])
        store.finish_item(item, ok, result)
    store.save_settings(current, dict(folder=str(demo), output=str(destination), date=True, lane=True,
                                      order="Lý trình → Ngày → Làn"))
    export_report(store, current, ASSETS / "Bao_cao_Excel_minh_hoa.xlsx", prior)

    original_init = ctk.CTk.__init__
    original_top = ctk.CTkToplevel.__init__
    def offscreen(root, *args, **kwargs):
        original_init(root, *args, **kwargs)
        root.geometry("1200x720+10000+10000")
    def offscreen_top(root, *args, **kwargs):
        original_top(root, *args, **kwargs)
        root.geometry("600x400+10000+10000")

    with patch("project_ui.ProjectStore", return_value=store), \
         patch.object(ctk.CTk, "__init__", offscreen), \
         patch.object(ctk.CTkToplevel, "__init__", offscreen_top):
        app = app_module.App()
        try:
            app.geometry("1200x720+10000+10000")
            app._load_survey(current)
            capture(app, "01_giao_dien_chinh.png")
            for callback, filename in ((app._project_picker, "02_chon_du_an_dot.png"),
                                       (app._show_history, "03_lich_su_xuat.png"),
                                       (app._report_dialog, "05_chon_bao_cao.png")):
                callback()
                app.update()
                tops = [w for w in app.winfo_children() if isinstance(w, ctk.CTkToplevel)]
                for top in tops:
                    capture(top, filename)
                    if filename == "03_lich_su_xuat.png":
                        notebook = next(w for w in top.winfo_children() if w.winfo_class() == "TNotebook")
                        notebook.select(1)
                        capture(top, "04_lich_su_xu_ly.png")
                    top.destroy()
        finally:
            app.destroy()
    print("Captured real UI with demonstration data; user's database was not opened.", flush=True)


if __name__ == "__main__":
    if "--screenshots" not in sys.argv:
        run_tests()
    screenshots()
