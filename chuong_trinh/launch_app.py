"""Khởi động ứng dụng desktop và thông báo lỗi khởi động mà không cần cửa sổ dòng lệnh."""

import ctypes
import os
from pathlib import Path
import runpy
import traceback


def main():
    try:
        app_dir = Path(__file__).resolve().parent
        os.chdir(app_dir)
        runpy.run_path(str(app_dir / "main.py"), run_name="__main__")
    except Exception:
        detail = traceback.format_exc()
        message = "Không thể khởi động ChainageTag."
        try:
            log_dir = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "ChainageTag"
            log_dir.mkdir(parents=True, exist_ok=True)
            log_path = log_dir / "startup.log"
            log_path.write_text(detail, encoding="utf-8")
            message += f"\n\nChi tiết lỗi được lưu tại:\n{log_path}"
        except OSError:
            message += f"\n\n{detail}"
        ctypes.windll.user32.MessageBoxW(None, message, "ChainageTag - Lỗi khởi động", 0x10)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
