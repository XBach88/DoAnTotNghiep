"""
main.py - Giao dien chinh ChainageTag
Chay: python main.py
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


def normalize_chainage(text: str) -> str:
    """Chuan hoa ly trinh: 'KM45+500' -> 'km45+500'"""
    text = text.strip()
    # Them 'km' neu chua co
    if text and not re.match(r"(?i)^km", text):
        # Neu chi la so+so (vi du '45+500')
        if re.match(r"^\d+[+\-]\d+$", text):
            text = "km" + text
    # Dam bao viet thuong
    text = re.sub(r"(?i)^km", "km", text)
    return text


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ChainageTag - Đổi tên ảnh hiện trường")
        self.geometry("1200x720")
        self.minsize(900, 600)

        self.folder_path = tk.StringVar(value="")
        self.folder_display = tk.StringVar(value="Chưa chọn thư mục")
        self.output_folder = tk.StringVar(value="")
        # Format ten file: bat/tat tung thanh phan
        self.fmt_date = tk.BooleanVar(value=True)
        self.fmt_lane = tk.BooleanVar(value=True)
        self.rows = []
        self.processing = False

        self._build_ui()

    # ──────────────────────────────────────
    def _build_ui(self):
        self.configure(fg_color="#F1F5F9")

        # Header toi gian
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

        # Khung lam viec hai cot
        workspace = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        workspace.pack(fill="both", expand=True, padx=16, pady=(16, 10))
        workspace.grid_rowconfigure(0, weight=1)
        workspace.grid_columnconfigure(1, weight=1)

        sidebar = ctk.CTkFrame(workspace, width=286, fg_color="#E2E8F0", corner_radius=12)
        sidebar.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        sidebar.grid_propagate(False)
        sidebar.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(sidebar, text="THIẾT LẬP",
                     font=ctk.CTkFont(size=11, weight="bold"),
                     text_color="#64748B").grid(row=0, column=0, sticky="w", padx=18, pady=(18, 10))

        # Nguon anh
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

        # Thu muc dich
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

        # Dinh dang ten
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

        # Dung trace thay vi command de dam bao variable da cap nhat truoc khi goi rebuild
        self.fmt_date.trace_add("write", lambda *_: self.after(10, self._rebuild_names))
        self.fmt_lane.trace_add("write", lambda *_: self.after(10, self._rebuild_names))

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

        # Khu vuc ket qua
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
                     text="Nhấp tên file để xem ảnh · Rê chuột xem tên đầy đủ · Sửa lý trình và tên mới trực tiếp",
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
        folder = filedialog.askdirectory(title="Chọn thư mục chứa ảnh hiện trường")
        if folder:
            self.folder_path.set(folder)
            self.folder_display.set(folder)
            # Mac dinh: luu vao subfolder "da_doi_ten" bên trong thu muc nguon
            default_out = os.path.join(folder, "đã_đổi_tên")
            self.output_folder.set(default_out)
            self._clear_table()
            self.btn_rename.configure(state="disabled")
            self.btn_scan.configure(state="normal")
            self.status_var.set(f"Đã chọn: {folder}  |  Nhấn 'Quét OCR' để bắt đầu")
            self.progress.set(0)

    def _pick_output_folder(self):
        folder = filedialog.askdirectory(title="Chọn thư mục LƯŠ kết quả")
        if folder:
            self.output_folder.set(folder)

    def _start_scan(self):
        if self.processing:
            return
        folder = self.folder_path.get()
        if not folder:
            messagebox.showwarning("Chưa chọn thư mục", "Vui lòng chọn thư mục ảnh trước!")
            return
        files = get_image_files(folder)
        if not files:
            messagebox.showinfo("Không tìm thấy ảnh", "Không có file ảnh (.jpg/.png) trong thư mục này.")
            return
        self._clear_table()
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
                "var_new_name":  None,
            }
            self.rows.append(row_data)
            self.after(0, self._add_row, i, row_data)

        self.after(0, self._scan_done, total)

    def _add_row(self, idx, data):
        bg = BG_CARD if idx % 2 == 0 else BG_ROW_ALT
        row = ctk.CTkFrame(self.scroll_frame, fg_color=bg, corner_radius=7, height=44)
        row.grid(row=idx, column=0, sticky="ew", pady=2)
        row.grid_propagate(False)

        # --- STT ---
        index_label = ctk.CTkLabel(row, text=str(idx+1),
                     text_color=HINT, font=ctk.CTkFont(size=10)
                     )

        # --- Ten file (click de mo anh) ---
        name_lbl = ctk.CTkLabel(row, text=data["old_name"], anchor="w",
                                text_color="#2563EB",
                                font=ctk.CTkFont(size=10),
                                cursor="hand2")
        name_lbl.grid(row=0, column=1, sticky="ew", padx=5)
        img_path = data["img_path"]
        name_lbl.bind("<Button-1>", lambda e, p=img_path: self._open_image(p))
        name_lbl.bind("<Enter>", lambda e, l=name_lbl: l.configure(text_color="#1D4ED8"))
        name_lbl.bind("<Leave>", lambda e, l=name_lbl: l.configure(text_color="#2563EB"))

        # --- Ly trinh (EDITABLE) ---
        var_ch = tk.StringVar(value=data["chainage"])
        data["var_chainage"] = var_ch
        entry_ch = ctk.CTkEntry(row, textvariable=var_ch, height=28,
                                font=ctk.CTkFont(size=11),
                                placeholder_text="VD: 45+500",
                                fg_color="#FFFFFF", text_color="#0F172A",
                                border_color=ACCENT if data["chainage"] else WARNING)
        entry_ch.grid(row=0, column=2, sticky="ew", padx=5)

        # --- Ngay (hien thi) ---
        date_text = data["date"] if data["date"] else "❌"
        date_color = "#94A3B8" if data["date"] else DANGER
        date_label = ctk.CTkLabel(row, text=date_text,
                     text_color=date_color,
                     font=ctk.CTkFont(size=10))

        # --- Lan (hien thi) ---
        lane_text = data["lane"] if data["lane"] else "—"
        lane_label = ctk.CTkLabel(row, text=lane_text,
                     text_color="#7C3AED",
                     font=ctk.CTkFont(size=10))

        # --- Ten moi (tu dong cap nhat khi ly trinh thay doi) ---
        var_new = tk.StringVar(value=data["new_name"])
        data["var_new_name"] = var_new
        entry_new = ctk.CTkEntry(row, textvariable=var_new, height=28,
                                 font=ctk.CTkFont(size=10),
                                 fg_color="#F8FAFC", text_color="#0F172A",
                                 border_color="#CBD5E1")
        entry_new.grid(row=0, column=5, sticky="ew", padx=5)

        # Auto-update ten moi khi chainage thay doi (theo format hien tai)
        def _on_ch_change(*args, d=data, e=entry_ch, v=var_new):
            self._compute_name(d, v, e)

        var_ch.trace_add("write", _on_ch_change)
        # Ghi nho callback de rebuild_names co the goi lai
        data["_recompute"] = lambda: self._compute_name(data, var_new, entry_ch)

        # --- Ket qua ---
        status_color = SUCCESS if data["status"] == "ok" else WARNING
        status_text = "Có kết quả" if data["status"] == "ok" else "Kiểm tra"
        status_label = ctk.CTkLabel(row, text=status_text, cursor="hand2",
                     text_color=status_color,
                     font=ctk.CTkFont(size=9, weight="bold"))
        status_label.grid(row=0, column=6, sticky="ew", padx=4)
        status_label.bind("<Button-1>", lambda event, d=data: self._show_ocr_details(d))
        self.table.add_row(
            row, [index_label, name_lbl, entry_ch, date_label, lane_label, entry_new, status_label],
            [lambda: str(idx + 1), lambda: data["old_name"], var_ch.get,
             lambda: date_text, lambda: lane_text, var_new.get, lambda: status_text],
        )
        var_new.trace_add("write", lambda *_: self.table.schedule_layout())

    def _show_ocr_details(self, data):
        reason = data.get("review_reason") or "Đã nhận được lý trình. Có thể mở ảnh để đối chiếu."
        candidates = ", ".join(data.get("candidates", [])) or "Không có"
        raw = "\n".join(data.get("ocr_lines", [])) or "Không đọc được chữ."
        messagebox.showinfo("Chi tiết OCR",
                            f"{data['old_name']}\n\n{reason}\n\n"
                            f"Các kết quả đọc được: {candidates}\n\nChữ gốc OCR:\n{raw}",
                            parent=self)

    # ─── Helper: tinh ten file theo format hien tai ────────────────
    def _compute_name(self, data, var_new, entry_ch=None):
        """Tinh ten file moi dua theo data va format (fmt_date, fmt_lane)."""
        raw = data["var_chainage"].get().strip()
        ch  = normalize_chainage(raw) if raw else ""
        dt  = data["date"]
        ln  = data["lane"]

        if not ch:
            var_new.set("")
            if entry_ch:
                entry_ch.configure(border_color=WARNING)
            return

        parts = [ch]
        if self.fmt_date.get() and dt:
            parts.append(dt)
        if self.fmt_lane.get() and ln and ln not in ("—", "LX"):
            parts.append(ln)

        var_new.set("_".join(parts) + data["ext"])
        if entry_ch:
            entry_ch.configure(border_color=ACCENT)

    def _rebuild_names(self):
        """Goi lai khi format thay doi: cap nhat toan bo bang + preview."""
        # Cap nhat preview format
        use_date = self.fmt_date.get()
        use_lane = self.fmt_lane.get()
        parts = ["km45+500"]
        if use_date: parts.append("28-07-2026")
        if use_lane: parts.append("L1TT")
        preview = "_".join(parts) + ".jpg"
        self.lbl_fmt_preview.configure(text=f"  ⇒  {preview}")

        # Cap nhat tung dong
        for row in self.rows:
            if row.get("_recompute"):
                row["_recompute"]()

    # ─── Mo anh ──────────────────────────────────────────────────
    def _open_image(self, img_path):
        """Mo anh bang chuong trinh mac dinh cua Windows."""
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

        # Ap dung format dang chon (date/lane checkbox) cho toan bo bang
        self._rebuild_names()

        # Tinh lai ok_count sau khi rebuild (format co the da loai bo mot so truong)
        ok_count = sum(1 for r in self.rows if r["var_new_name"] and r["var_new_name"].get())
        need_input = total - ok_count
        self.status_var.set(
            f"✅ Quét xong {total} ảnh  |  "
            f"{ok_count} sẵn sàng  |  "
            f"{need_input} cần kiểm tra | {elapsed:.1f} giây "
            f"({elapsed / max(total, 1):.2f} giây/ảnh)"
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

        success, fail = 0, 0
        for row, new_name in to_copy:
            ok, result = copy_to_folder(row["img_path"], dest, new_name)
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
