"""
main.py - Giao diện chính ChainageTag
Chạy: python main.py
"""

import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import customtkinter as ctk
import threading
import json
import re
import time
from tkinter import filedialog, messagebox
import tkinter as tk

from ocr_engine import extract_all, build_new_filename, OCRSession
from file_renamer import get_image_files, rename_file, copy_to_folder
from adaptive_table import AdaptiveTable
from project_ui import ProjectMixin, SELECT_STYLE

# ─────────────────────────────────────────
ABBR_PATH = os.path.join(os.path.dirname(__file__), "abbreviations.json")
with open(ABBR_PATH, "r", encoding="utf-8") as f:
    ABBREVIATIONS = json.load(f)

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

ACCENT    = "#3B82F6"
SUCCESS   = "#16A34A"
WARNING   = "#F59E0B"
DANGER    = "#DC2626"
BG_CARD   = "#FFFFFF"
BG_ROW_ALT = "#F8FAFC"
HINT      = "#64748B"

NAME_ORDERS = {
    "Lý trình → Ngày → Làn": ("chainage", "date", "lane"),
    "Lý trình → Làn → Ngày": ("chainage", "lane", "date"),
    "Ngày → Lý trình → Làn": ("date", "chainage", "lane"),
    "Ngày → Làn → Lý trình": ("date", "lane", "chainage"),
    "Làn → Lý trình → Ngày": ("lane", "chainage", "date"),
    "Làn → Ngày → Lý trình": ("lane", "date", "chainage"),
}


def normalize_chainage(text: str) -> str:
    """Chuẩn hóa lý trình: 'KM45+500' -> 'km45+500'"""
    text = text.strip()
    # Thêm 'km' nếu chưa có
    if text and not re.match(r"(?i)^km", text):
        # Nếu chỉ có dạng số+số hoặc số-số (ví dụ '45+500')
        if re.match(r"^\d+[+\-]\d+$", text):
            text = "km" + text
    # Đảm bảo tiền tố km viết thường
    text = re.sub(r"(?i)^km", "km", text)
    return text


class App(ProjectMixin, ctk.CTk):
    def __init__(self):
        if os.name == "nt":
            # Tạo nhóm riêng trên thanh tác vụ Windows cho ứng dụng, tách khỏi trình thông dịch Python.
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
                "ChainageTag.Desktop"
            )
        super().__init__()
        self.title("ChainageTag - Đổi tên ảnh hiện trường")
        icon_path = os.path.join(os.path.dirname(__file__), "assets", "chainagetag.ico")
        if os.name == "nt" and os.path.isfile(icon_path):
            self.iconbitmap(bitmap=icon_path)
            self.iconbitmap(default=icon_path)
        self.geometry("1200x720")
        self.minsize(900, 600)

        self.folder_path = tk.StringVar(value="")
        self.folder_display = tk.StringVar(value="Chưa chọn thư mục")
        self.output_folder = tk.StringVar(value="")
        # Định dạng tên tệp: bật/tắt từng thành phần
        self.fmt_date = tk.BooleanVar(value=True)
        self.fmt_lane = tk.BooleanVar(value=True)
        self.fmt_order = tk.StringVar(value=next(iter(NAME_ORDERS)))
        self.rows = []
        self.processing = False
        self._init_projects()

        self._build_ui()

    # ──────────────────────────────────────
    def _build_ui(self):
        self.configure(fg_color="#F1F5F9")

        # Phần tiêu đề tối giản
        header = ctk.CTkFrame(self, fg_color="#FFFFFF", corner_radius=0, height=72)
        header.pack(fill="x")
        header.pack_propagate(False)
        title_box = ctk.CTkFrame(header, fg_color="transparent")
        title_box.pack(side="left", padx=24, pady=12)
        ctk.CTkLabel(title_box, text="ChainageTag",
                     font=ctk.CTkFont(family="Segoe UI", size=23, weight="bold"),
                     text_color="#0F172A").pack(anchor="w")
        ctk.CTkLabel(title_box, text="Đổi tên ảnh hiện trường bằng OCR",
                     font=ctk.CTkFont(size=11), text_color="#64748B").pack(anchor="w")
        ctk.CTkLabel(header, text="OCR WORKSPACE", fg_color="#DBEAFE",
                     text_color="#1D4ED8", corner_radius=8,
                     font=ctk.CTkFont(size=10, weight="bold"),
                     padx=12, pady=6).pack(side="right", padx=24)

        self._project_toolbar(self)

        # Khung làm việc hai cột
        workspace = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        workspace.pack(fill="both", expand=True, padx=16, pady=(16, 10))
        workspace.grid_rowconfigure(0, weight=1)
        workspace.grid_columnconfigure(1, weight=1)

        sidebar = ctk.CTkScrollableFrame(workspace, width=260, fg_color="#E2E8F0", corner_radius=12)
        sidebar.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        sidebar.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(sidebar, text="THIẾT LẬP",
                     font=ctk.CTkFont(size=11, weight="bold"),
                     text_color="#64748B").grid(row=0, column=0, sticky="w", padx=18, pady=(18, 10))

        # Nguồn ảnh
        source_card = ctk.CTkFrame(sidebar, fg_color="#FFFFFF", corner_radius=10)
        source_card.grid(row=1, column=0, sticky="ew", padx=12, pady=5)
        ctk.CTkLabel(source_card, text="1  Ảnh nguồn",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="#0F172A").pack(anchor="w", padx=14, pady=(12, 6))
        self.lbl_folder = ctk.CTkLabel(source_card, textvariable=self.folder_display,
                                       anchor="w",
                                       wraplength=230, justify="left",
                                       text_color="#64748B", font=ctk.CTkFont(size=10))
        self.lbl_folder.pack(fill="x", padx=14, pady=(0, 8))
        ctk.CTkButton(source_card, text="Chọn thư mục ảnh",
                      command=self._pick_folder, fg_color=ACCENT, hover_color="#2563EB",
                      font=ctk.CTkFont(size=12, weight="bold"), height=36
                      ).pack(fill="x", padx=12, pady=(0, 12))

        # Thư mục đích
        output_card = ctk.CTkFrame(sidebar, fg_color="#FFFFFF", corner_radius=10)
        output_card.grid(row=2, column=0, sticky="ew", padx=12, pady=5)
        ctk.CTkLabel(output_card, text="2  Nơi lưu kết quả",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="#0F172A").pack(anchor="w", padx=14, pady=(12, 7))
        self.entry_out = ctk.CTkEntry(output_card, textvariable=self.output_folder,
                                     height=32, font=ctk.CTkFont(size=10),
                                     placeholder_text="Tự tạo theo thư mục nguồn",
                                     fg_color="#F8FAFC", border_color="#CBD5E1",
                                     text_color="#0F172A")
        self.entry_out.pack(fill="x", padx=12, pady=(0, 7))
        ctk.CTkButton(output_card, text="Thay đổi", command=self._pick_output_folder,
                      fg_color="#E2E8F0", hover_color="#CBD5E1", text_color="#334155",
                      font=ctk.CTkFont(size=11), height=30
                      ).pack(fill="x", padx=12, pady=(0, 12))

        # Định dạng tên
        fmt_card = ctk.CTkFrame(sidebar, fg_color="#FFFFFF", corner_radius=10)
        fmt_card.grid(row=3, column=0, sticky="ew", padx=12, pady=5)
        ctk.CTkLabel(fmt_card, text="3  Thành phần tên file",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="#0F172A").pack(anchor="w", padx=14, pady=(12, 8))
        ctk.CTkLabel(fmt_card, text="✓  Lý trình (bắt buộc)", text_color="#2563EB",
                     font=ctk.CTkFont(size=11, weight="bold")).pack(anchor="w", padx=14, pady=3)
        self.chk_date = ctk.CTkCheckBox(fmt_card, text="Ngày chụp", variable=self.fmt_date,
                                       font=ctk.CTkFont(size=11), text_color="#334155",
                                       fg_color=ACCENT, hover_color="#2563EB", height=24)
        self.chk_date.pack(anchor="w", padx=14, pady=3)
        self.chk_lane = ctk.CTkCheckBox(fmt_card, text="Làn đường", variable=self.fmt_lane,
                                       font=ctk.CTkFont(size=11), text_color="#334155",
                                       fg_color=ACCENT, hover_color="#2563EB", height=24)
        self.chk_lane.pack(anchor="w", padx=14, pady=3)

        ctk.CTkLabel(fmt_card, text="Thứ tự trong tên file",
                     font=ctk.CTkFont(size=11), text_color="#334155"
                     ).pack(anchor="w", padx=14, pady=(8, 3))
        self.order_menu = ctk.CTkOptionMenu(
            fmt_card, variable=self.fmt_order, values=list(NAME_ORDERS),
            font=ctk.CTkFont(size=11), dropdown_font=ctk.CTkFont(size=11),
            height=30, **SELECT_STYLE)
        self.order_menu.pack(fill="x", padx=12, pady=(0, 3))

        # Dùng trace thay cho command để đảm bảo biến đã cập nhật trước khi tạo lại tên
        self.fmt_date.trace_add("write", self._on_format_change)
        self.fmt_lane.trace_add("write", self._on_format_change)
        self.fmt_order.trace_add("write", self._on_format_change)

        self.lbl_fmt_preview = ctk.CTkLabel(
            fmt_card, text="km45+500_28-07-2026_L1TT.jpg", anchor="w",
            font=ctk.CTkFont(size=10), text_color="#475569",
            fg_color="#F1F5F9", corner_radius=6, padx=9, pady=7
        )
        self.lbl_fmt_preview.pack(fill="x", padx=12, pady=(8, 12))

        sidebar.grid_rowconfigure(4, weight=1)
        self.btn_scan = ctk.CTkButton(sidebar, text="Quét ảnh bằng OCR", command=self._start_scan,
                                      fg_color="#7C3AED", hover_color="#6D28D9",
                                      font=ctk.CTkFont(size=13, weight="bold"),
                                      height=42, state="disabled")
        self.btn_scan.grid(row=5, column=0, sticky="ew", padx=12, pady=(10, 14))

        # Khu vực kết quả
        content = ctk.CTkFrame(workspace, fg_color="#FFFFFF", corner_radius=12)
        content.grid(row=0, column=1, sticky="nsew")
        content.grid_rowconfigure(2, weight=1)
        content.grid_columnconfigure(0, weight=1)

        result_head = ctk.CTkFrame(content, fg_color="transparent", height=66)
        result_head.grid(row=0, column=0, sticky="ew", padx=18, pady=(10, 0))
        ctk.CTkLabel(result_head, text="Kết quả nhận dạng",
                     font=ctk.CTkFont(size=18, weight="bold"),
                     text_color="#0F172A").pack(anchor="w")
        ctk.CTkLabel(result_head,
                     text="Nhấp tên file để xem ảnh · Sửa trực tiếp lý trình, ngày, làn đường và tên mới",
                     font=ctk.CTkFont(size=10), text_color="#64748B").pack(anchor="w", pady=(2, 0))

        self._build_table(content)

        self.status_var = tk.StringVar(value="Chọn thư mục ảnh để bắt đầu")
        action_bar = ctk.CTkFrame(content, fg_color="#F1F5F9", corner_radius=10, height=68)
        action_bar.grid(row=3, column=0, sticky="ew", padx=10, pady=10)
        action_bar.pack_propagate(False)
        status_box = ctk.CTkFrame(action_bar, fg_color="transparent")
        status_box.pack(side="left", fill="both", expand=True, padx=14, pady=10)
        self.lbl_count = ctk.CTkLabel(status_box, text="Chưa có dữ liệu",
                                      font=ctk.CTkFont(size=11, weight="bold"),
                                      text_color="#475569")
        self.lbl_count.pack(anchor="w")
        ctk.CTkLabel(status_box, textvariable=self.status_var, anchor="w",
                     font=ctk.CTkFont(size=10), text_color="#64748B").pack(fill="x", anchor="w")
        self.progress = ctk.CTkProgressBar(status_box, height=5, progress_color=ACCENT)
        self.progress.set(0)
        self.progress.pack(fill="x", pady=(6, 0))
        self.btn_rename = ctk.CTkButton(action_bar, text="Lưu ảnh đã đổi tên",
                                        command=self._rename_all,
                                        fg_color="#15803D", hover_color="#166534",
                                        font=ctk.CTkFont(size=13, weight="bold"),
                                        width=190, height=42, state="disabled")
        self.btn_rename.pack(side="right", padx=12, pady=12)

    def _build_table(self, parent):
        self.table = AdaptiveTable(parent)
        self.table.grid(row=1, column=0, rowspan=2, sticky="nsew", padx=10, pady=(6, 0))
        self.scroll_frame = self.table.body

    def _clear_table(self):
        self.table.clear()
        self.rows = []

    # ──────────────────────────────────────
    def _pick_folder(self):
        if not self._idle_required() or not self._save_project_data():
            return
        folder = filedialog.askdirectory(title="Chọn thư mục chứa ảnh hiện trường")
        if folder:
            try:
                if not get_image_files(folder):
                    messagebox.showinfo("Không có ảnh", "Thư mục không có ảnh JPG/JPEG/PNG.", parent=self)
                    return
            except OSError as exc:
                messagebox.showerror("Không mở được thư mục", str(exc), parent=self)
                return
            if not self._ensure_work_mode():
                return
            if self.rows:
                choice = self._choose_action("Quét thư mục ảnh",
                    f"Đã chọn: {folder}\n\nTiếp tục: giữ {len(self.rows)} ảnh đang có và bổ sung ảnh mới; "
                    "khi lưu sẽ xuất cả danh sách.\n\nChỉ thư mục mới: làm mới bảng và chỉ xuất ảnh của thư mục vừa chọn. "
                    + ("Hồ sơ cũ trong đợt vẫn được giữ lại." if self.survey_id is not None else
                       "Thông tin chỉnh sửa của phiên cũ sẽ bỏ; các bản sao đã xuất vẫn được giữ."),
                    [("append", "1. Tiếp tục với phiên cũ"), ("replace", "2. Chỉ quét thư mục mới")])
                if choice is None:
                    return
                if choice == "replace":
                    if not self._save_project_data():
                        return
                    self._clear_table()
                    self.btn_rename.configure(state="disabled")
                    self.lbl_count.configure(text="Chưa quét thư mục mới", text_color=HINT)
            self.folder_path.set(folder)
            self.folder_display.set(folder)
            # Mặc định: lưu vào thư mục con "đã_đổi_tên" bên trong thư mục nguồn
            default_out = os.path.join(folder, "đã_đổi_tên")
            self.output_folder.set(default_out)
            self.btn_scan.configure(state="normal")
            self.status_var.set(f"Đã chọn: {folder}  |  Nhấn 'Quét OCR' để bắt đầu")
            self.progress.set(0)
            self._queue_project_save()

    def _pick_output_folder(self):
        folder = filedialog.askdirectory(title="Chọn thư mục lưu kết quả")
        if folder:
            self.output_folder.set(folder)
            self._queue_project_save()

    def _start_scan(self):
        if self.processing:
            return
        if not self._ensure_work_mode() or not self._save_project_data():
            return
        folder = self.folder_path.get()
        if not folder:
            messagebox.showwarning("Chưa chọn thư mục", "Vui lòng chọn thư mục ảnh trước!")
            return
        try:
            files = get_image_files(folder)
        except OSError as exc:
            messagebox.showerror("Không mở được thư mục", str(exc), parent=self)
            return
        known = {os.path.normcase(os.path.abspath(r["img_path"])) for r in self.rows}
        files = [p for p in files if os.path.normcase(os.path.abspath(p)) not in known]
        # A fresh working list must not overwrite corrections already saved in the survey.
        if self.survey_id is not None:
            saved = {os.path.normcase(os.path.abspath(r["img_path"])): r
                     for r in self.store.images(self.survey_id)}
            new_files = []
            for path in files:
                record = saved.get(os.path.normcase(os.path.abspath(path)))
                if record is None:
                    new_files.append(path)
                else:
                    self.rows.append(record)
                    self._add_row(len(self.rows) - 1, record)
            files = new_files
        if not files:
            self.btn_rename.configure(state="normal" if self.rows else "disabled")
            self.lbl_count.configure(text=f"{len(self.rows)} ảnh trong phiên", text_color=HINT)
            self.status_var.set("Không có ảnh mới cần OCR. Giữ nguyên thông tin ảnh trong phiên.")
            messagebox.showinfo("Không có ảnh mới", "Không có ảnh mới cần OCR. Thông tin đã chỉnh sửa được giữ nguyên.", parent=self)
            return
        self.btn_scan.configure(state="disabled")
        self.btn_rename.configure(state="disabled")
        self.processing = True
        self.scan_started = time.perf_counter()
        self.status_var.set(f"Đang quét {len(files)} ảnh...")
        threading.Thread(target=self._scan_worker, args=(files,), daemon=True).start()

    def _scan_worker(self, files):
        total = len(files)
        session = OCRSession()
        for i, img_path in enumerate(files):
            self.after(0, self.status_var.set,
                       f"Đang OCR ảnh {i+1}/{total}: {os.path.basename(img_path)}")
            self.after(0, self.progress.set, i / total)

            info = extract_all(img_path, ABBREVIATIONS, session=session)
            elapsed = time.perf_counter() - self.scan_started
            self.after(0, self.status_var.set,
                       f"Đã quét {i+1}/{total} ảnh | {elapsed:.1f} giây | "
                       f"TB {elapsed / (i+1):.2f} giây/ảnh")
            ext = os.path.splitext(img_path)[1].lower()
            new_name = build_new_filename(info["chainage"], info["date"], info["lane_abbr"], ext)

            row_data = {
                "img_path":   img_path,
                "old_name":   os.path.basename(img_path),
                "chainage":   info["chainage"] or "",
                "date":       info["date"] or "",
                "lane":       info["lane_abbr"] or "",
                "ext":        ext,
                "new_name":   new_name or "",
                "status":     "ok" if new_name else "warn",
                "ocr_lines":  info["lines"],
                "review_reason": info.get("review_reason") or info.get("error"),
                "candidates": info.get("chainage_candidates", []),
                "var_chainage":  None,
                "var_date":      None,
                "var_lane":      None,
                "var_new_name":  None,
            }
            self.after(0, self._receive_scan_row, row_data)

        self.after(0, self._scan_done, total)

    def _receive_scan_row(self, data):
        self.rows.append(data)
        self._add_row(len(self.rows) - 1, data)
        self._compute_name(data, data["var_new_name"])
        if self.survey_id is None:
            return
        # Persist each completed image so interrupted scans retain completed work.
        try:
            data["image_id"] = self.store.save_images(
                self.survey_id, [self._serialize_row(data)], action="OCR")[0]
        except Exception as exc:
            self.status_var.set(f"Chưa lưu được ảnh vào dữ liệu: {exc}")

    def _add_row(self, idx, data):
        bg = BG_CARD if idx % 2 == 0 else BG_ROW_ALT
        row = ctk.CTkFrame(self.scroll_frame, fg_color=bg, corner_radius=7, height=44)
        row.grid(row=idx, column=0, sticky="ew", pady=2)
        row.grid_propagate(False)

        # --- STT ---
        index_label = ctk.CTkLabel(row, text=str(idx+1),
                     text_color=HINT, font=ctk.CTkFont(size=10)
                     )

        # --- Tên tệp (nhấp để mở ảnh) ---
        name_lbl = ctk.CTkLabel(row, text=data["old_name"], anchor="w",
                                text_color="#2563EB",
                                font=ctk.CTkFont(size=10),
                                cursor="hand2")
        name_lbl.grid(row=0, column=1, sticky="ew", padx=5)
        img_path = data["img_path"]
        name_lbl.bind("<Button-1>", lambda e, p=img_path: self._open_image(p))
        name_lbl.bind("<Enter>", lambda e, l=name_lbl: l.configure(text_color="#1D4ED8"))
        name_lbl.bind("<Leave>", lambda e, l=name_lbl: l.configure(text_color="#2563EB"))

        # --- Lý trình (có thể chỉnh sửa) ---
        var_ch = tk.StringVar(value=data["chainage"])
        data["var_chainage"] = var_ch
        entry_ch = ctk.CTkEntry(row, textvariable=var_ch, height=28,
                                font=ctk.CTkFont(size=11),
                                placeholder_text="VD: 45+500",
                                fg_color="#FFFFFF", text_color="#0F172A",
                                border_color=ACCENT if data["chainage"] else WARNING)
        entry_ch.grid(row=0, column=2, sticky="ew", padx=5)

        # --- Ngày và làn đường (có thể chỉnh sửa) ---
        var_date = tk.StringVar(value=data["date"])
        data["var_date"] = var_date
        entry_date = ctk.CTkEntry(
            row, textvariable=var_date, height=28,
            placeholder_text="DD-MM-YYYY", font=ctk.CTkFont(size=10),
            fg_color="#FFFFFF", text_color="#0F172A", border_color="#CBD5E1")

        var_lane = tk.StringVar(value=data["lane"])
        data["var_lane"] = var_lane
        entry_lane = ctk.CTkEntry(
            row, textvariable=var_lane, height=28,
            placeholder_text="VD: L1TT", font=ctk.CTkFont(size=10),
            fg_color="#FFFFFF", text_color="#7C3AED", border_color="#CBD5E1")

        # --- Tên mới (tự động cập nhật khi lý trình thay đổi) ---
        var_new = tk.StringVar(value=data["new_name"])
        data["var_new_name"] = var_new
        entry_new = ctk.CTkEntry(row, textvariable=var_new, height=28,
                                 font=ctk.CTkFont(size=10),
                                 fg_color="#F8FAFC", text_color="#0F172A",
                                 border_color="#CBD5E1")
        entry_new.grid(row=0, column=5, sticky="ew", padx=5)

        # Tự cập nhật tên mới khi thông tin thay đổi, theo định dạng đang chọn
        def _on_info_change(*args, d=data, e=entry_ch, v=var_new):
            self._compute_name(d, v, e)

        for variable in (var_ch, var_date, var_lane):
            variable.trace_add("write", _on_info_change)
        # Lưu hàm xử lý để _rebuild_names có thể gọi lại
        data["_recompute"] = lambda: self._compute_name(data, var_new, entry_ch)

        # --- Kết quả ---
        status_color = SUCCESS if data["status"] == "ok" else WARNING
        status_text = "Có kết quả" if data["status"] == "ok" else "Kiểm tra"
        status_label = ctk.CTkLabel(row, text=status_text, cursor="hand2",
                     text_color=status_color,
                     font=ctk.CTkFont(size=9, weight="bold"))
        status_label.grid(row=0, column=6, sticky="ew", padx=4)
        status_label.bind("<Button-1>", lambda event, d=data: self._show_ocr_details(d))
        self.table.add_row(
            row, [index_label, name_lbl, entry_ch, entry_date, entry_lane, entry_new, status_label],
            [lambda: str(idx + 1), lambda: data["old_name"], var_ch.get,
             var_date.get, var_lane.get, var_new.get, lambda: status_text],
        )
        var_new.trace_add("write", lambda *_: self.table.schedule_layout())
        for variable in (var_ch, var_date, var_lane, var_new):
            variable.trace_add("write", self._queue_project_save)

    def _show_ocr_details(self, data):
        reason = data.get("review_reason") or "Đã nhận được lý trình. Có thể mở ảnh để đối chiếu."
        candidates = ", ".join(data.get("candidates", [])) or "Không có"
        raw = "\n".join(data.get("ocr_lines", [])) or "Không đọc được chữ."
        messagebox.showinfo("Chi tiết OCR",
                            f"{data['old_name']}\n\n{reason}\n\n"
                            f"Các kết quả đọc được: {candidates}\n\nChữ gốc OCR:\n{raw}",
                            parent=self)

    # ─── Hàm hỗ trợ: tạo tên tệp theo định dạng đang chọn ────────────────
    def _compute_name(self, data, var_new, entry_ch=None):
        """Tạo tên tệp mới dựa trên dữ liệu và tùy chọn định dạng (fmt_date, fmt_lane)."""
        raw = data["var_chainage"].get().strip()
        ch  = normalize_chainage(raw) if raw else ""
        dt = data["var_date"].get().strip().replace("/", "-")
        ln = data["var_lane"].get().strip()
        data["date"] = dt
        data["lane"] = ln

        if not ch:
            var_new.set("")
            if entry_ch:
                entry_ch.configure(border_color=WARNING)
            return

        var_new.set(self._format_filename(ch, dt, ln, data["ext"]))
        if entry_ch:
            entry_ch.configure(border_color=ACCENT)

    def _format_filename(self, chainage, date, lane, ext):
        """Dùng cùng thứ tự và thành phần cho tên kết quả và tên xem trước."""
        if not chainage:
            return ""
        values = {
            "chainage": chainage,
            "date": date if self.fmt_date.get() else "",
            "lane": lane if self.fmt_lane.get() and lane not in ("—", "LX") else "",
        }
        order = NAME_ORDERS[self.fmt_order.get()]
        return "_".join(values[key] for key in order if values[key]) + ext

    def _update_format_preview(self):
        preview = self._format_filename("km45+500", "28-07-2026", "L1TT", ".jpg")
        self.lbl_fmt_preview.configure(text=f"  ⇒  {preview}")

    def _on_format_change(self, *_):
        if not self._loading_project:
            self._rebuild_names()
            self._queue_project_save()

    def _rebuild_names(self):
        """Gọi khi định dạng thay đổi để cập nhật toàn bộ bảng và phần xem trước."""
        self._update_format_preview()
        # Cập nhật từng dòng
        for row in self.rows:
            if row.get("_recompute"):
                row["_recompute"]()

    # ─── Mở ảnh ──────────────────────────────────────────────────
    def _open_image(self, img_path):
        """Mở ảnh bằng chương trình mặc định của Windows."""
        try:
            if os.path.exists(img_path):
                os.startfile(img_path)
            else:
                messagebox.showwarning("Không tìm thấy", f"File không còn tồn tại:\n{img_path}")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể mở ảnh:\n{e}")

    def _scan_done(self, total):
        self.processing = False
        self.progress.set(1)
        elapsed = time.perf_counter() - self.scan_started

        # Áp dụng định dạng đang chọn (ô chọn ngày/làn đường) cho toàn bộ bảng
        self._save_project_data()
        scanned = total
        total = len(self.rows)

        # Tính lại ok_count sau khi tạo lại tên (định dạng có thể đã bỏ một số trường)
        ok_count = sum(1 for r in self.rows if r["var_new_name"] and r["var_new_name"].get())
        need_input = total - ok_count
        self.status_var.set(
            f"✅ Quét xong {total} ảnh  |  "
            f"{ok_count} sẵn sàng  |  "
            f"{need_input} cần kiểm tra | {elapsed:.1f} giây "
            f"({elapsed / max(scanned, 1):.2f} giây/ảnh mới)"
        )
        self.lbl_count.configure(
            text=f"🟢 {ok_count} sẵn sàng đổi tên    🟡 {need_input} cần nhập lý trình thủ công",
            text_color="#475569"
        )
        self.btn_scan.configure(state="normal")
        self.btn_rename.configure(state="normal")

        if need_input:
            detail = (
                f"Có {need_input} ảnh chưa nhận diện được lý trình.\n"
                "Vui lòng kiểm tra và nhập thủ công các ô được đánh dấu."
            )
        else:
            detail = "Tất cả ảnh đã sẵn sàng để đổi tên."

        messagebox.showinfo(
            "Quét OCR hoàn tất",
            f"Đã quét xong {total} ảnh.\n\n"
            f"Sẵn sàng đổi tên: {ok_count}\n"
            f"Cần nhập lý trình: {need_input}\n\n"
            f"{detail}",
            parent=self,
        )

    def _rename_all(self):
        if not self._idle_required() or not self._ensure_work_mode() or not self._save_project_data():
            return
        dest = self.output_folder.get().strip()
        if not dest:
            messagebox.showwarning("Chưa chọn thư mục",
                                   "Vui lòng chọn thư mục lưu kết quả (mục 'Lưu vào' phía trên bảng).")
            return

        to_copy = [(r, r["var_new_name"].get().strip())
                   for r in self.rows
                   if r["var_new_name"] and r["var_new_name"].get().strip()]

        if not to_copy:
            messagebox.showinfo("Không có gì", "Không có ảnh nào sẵn sàng để đổi tên.")
            return

        confirm = messagebox.askyesno(
            "Xác nhận",
            f"Copy {len(to_copy)} ảnh sang thư mục mới với tên đã đổi?\n"
            f"\n📂 Lưu vào:\n{dest}\n\n"
            f"File gốc giữ nguyên, không bị xóa!"
        )
        if not confirm:
            return

        try:
            item_ids = (self.store.begin_export(self.survey_id, dest,
                [(r["image_id"], name) for r, name in to_copy])
                if self.survey_id is not None else [None] * len(to_copy))
        except Exception as exc:
            messagebox.showerror("Không tạo được lịch sử xuất", str(exc), parent=self)
            return
        success, fail = 0, 0
        for (row, new_name), item_id in zip(to_copy, item_ids):
            ok, result = copy_to_folder(row["img_path"], dest, new_name)
            try:
                if item_id is not None:
                    self.store.finish_item(item_id, ok, result)
            except Exception as exc:
                messagebox.showerror("Chưa ghi được kết quả xuất",
                    f"Dừng xuất để kiểm tra lịch sử.\nKết quả file vừa xử lý: {result}\n{exc}", parent=self)
                return
            if ok:
                success += 1
            else:
                fail += 1

        self.status_var.set(
            f"🎉 Xong! Đã copy: {success}  |  Thất bại: {fail}"
        )
        self.lbl_count.configure(
            text=f"✅ Đã lưu {success} ảnh vào: {os.path.basename(dest)}",
            text_color=SUCCESS
        )

        msg = f"✅ Đã copy thành công: {success} file\n❌ Thất bại: {fail} file\n\n📂 {dest}"
        if messagebox.askyesno("Đã hoàn thành!", msg + "\n\nMở thư mục kết quả ngay?"):
            os.startfile(dest)


if __name__ == "__main__":
    app = App()
    app.mainloop()
