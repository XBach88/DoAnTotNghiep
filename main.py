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
from tkinter import filedialog, messagebox
import tkinter as tk

from ocr_engine import extract_all, build_new_filename
from file_renamer import get_image_files, rename_file, copy_to_folder

# ─────────────────────────────────────────
ABBR_PATH = os.path.join(os.path.dirname(__file__), "abbreviations.json")
with open(ABBR_PATH, "r", encoding="utf-8") as f:
    ABBREVIATIONS = json.load(f)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

ACCENT    = "#3B82F6"
SUCCESS   = "#22C55E"
WARNING   = "#F59E0B"
DANGER    = "#EF4444"
BG_CARD   = "#1E293B"
BG_ROW_ALT = "#0F172A"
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
        self.output_folder = tk.StringVar(value="")
        # Format ten file: bat/tat tung thanh phan
        self.fmt_date = tk.BooleanVar(value=True)
        self.fmt_lane = tk.BooleanVar(value=True)
        self.rows = []
        self.processing = False

        self._build_ui()

    # ──────────────────────────────────────
    def _build_ui(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="#0F172A", corner_radius=0, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="⛓  ChainageTag",
                     font=ctk.CTkFont(family="Segoe UI", size=22, weight="bold"),
                     text_color=ACCENT).pack(side="left", padx=20, pady=10)
        ctk.CTkLabel(header,
                     text="Đổi tên ảnh hiện trường cầu đường tự động bằng OCR",
                     font=ctk.CTkFont(size=12), text_color="#94A3B8").pack(side="left", pady=10)

        # Toolbar
        toolbar = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=0, height=56)
        toolbar.pack(fill="x")
        toolbar.pack_propagate(False)

        ctk.CTkButton(toolbar, text="📂  Chọn thư mục ảnh",
                      command=self._pick_folder,
                      fg_color=ACCENT, hover_color="#2563EB",
                      font=ctk.CTkFont(size=13, weight="bold"),
                      width=200, height=36).pack(side="left", padx=12, pady=10)

        self.lbl_folder = ctk.CTkLabel(toolbar, textvariable=self.folder_path,
                                       text_color="#94A3B8",
                                       font=ctk.CTkFont(size=11))
        self.lbl_folder.pack(side="left", padx=6)

        self.btn_scan = ctk.CTkButton(toolbar, text="🔍  Quét OCR",
                                      command=self._start_scan,
                                      fg_color="#7C3AED", hover_color="#6D28D9",
                                      font=ctk.CTkFont(size=13, weight="bold"),
                                      width=140, height=36, state="disabled")
        self.btn_scan.pack(side="right", padx=6, pady=10)

        # Huong dan
        hint = ctk.CTkFrame(self, fg_color="#1E3A5F", corner_radius=0, height=30)
        hint.pack(fill="x")
        hint.pack_propagate(False)
        ctk.CTkLabel(hint,
                     text="💡  Click tên file để xem ảnh  |  Nhập lý trình vào ô trống → tên mới tự cập nhật  |  Chấp nhận số không có 'km' (VD: 45+500)",
                     font=ctk.CTkFont(size=11), text_color="#93C5FD").pack(side="left", padx=12)

        # Dong chon thu muc dau ra
        out_bar = ctk.CTkFrame(self, fg_color="#1A2744", corner_radius=0, height=40)
        out_bar.pack(fill="x")
        out_bar.pack_propagate(False)
        ctk.CTkLabel(out_bar, text="📂  Lưu vào:",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="#93C5FD").pack(side="left", padx=12, pady=8)
        self.entry_out = ctk.CTkEntry(out_bar, textvariable=self.output_folder,
                                     width=520, height=26,
                                     font=ctk.CTkFont(size=11),
                                     placeholder_text="Chọn thư mục ảnh nguồn trước...",
                                     fg_color="#0F172A", border_color="#334155")
        self.entry_out.pack(side="left", padx=6, pady=7)
        ctk.CTkButton(out_bar, text="📂  Thay đổi",
                      command=self._pick_output_folder,
                      fg_color="#334155", hover_color="#475569",
                      font=ctk.CTkFont(size=11), width=100, height=26
                      ).pack(side="left", padx=4)

        # ── Format ten file ──
        fmt_bar = ctk.CTkFrame(self, fg_color="#1A2234", corner_radius=0, height=44)
        fmt_bar.pack(fill="x")
        fmt_bar.pack_propagate(False)

        ctk.CTkLabel(fmt_bar, text="🏷️  Format tên:",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="#94A3B8").pack(side="left", padx=12, pady=10)

        # Ly trinh - luon co (khong cho tat)
        ctk.CTkLabel(fmt_bar,
                     text="✅ Lý trình (km)",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=ACCENT).pack(side="left", padx=8)

        ctk.CTkLabel(fmt_bar, text="+", text_color="#475569",
                     font=ctk.CTkFont(size=14)).pack(side="left", padx=2)

        # Ngay
        self.chk_date = ctk.CTkCheckBox(
            fmt_bar, text="Ngày",
            variable=self.fmt_date,
            font=ctk.CTkFont(size=12),
            text_color="#94A3B8",
            fg_color=ACCENT, hover_color="#2563EB",
            checkmark_color="#fff",
            width=80
        )
        self.chk_date.pack(side="left", padx=4)

        ctk.CTkLabel(fmt_bar, text="+", text_color="#475569",
                     font=ctk.CTkFont(size=14)).pack(side="left", padx=2)

        # Lan
        self.chk_lane = ctk.CTkCheckBox(
            fmt_bar, text="Làn",
            variable=self.fmt_lane,
            font=ctk.CTkFont(size=12),
            text_color="#94A3B8",
            fg_color="#7C3AED", hover_color="#6D28D9",
            checkmark_color="#fff",
            width=70
        )
        self.chk_lane.pack(side="left", padx=4)

        # Dung trace thay vi command de dam bao variable da cap nhat truoc khi goi rebuild
        self.fmt_date.trace_add("write", lambda *_: self.after(10, self._rebuild_names))
        self.fmt_lane.trace_add("write", lambda *_: self.after(10, self._rebuild_names))

        # Preview
        self.lbl_fmt_preview = ctk.CTkLabel(
            fmt_bar, text="  ⇒  km45+500_28-07-2026_L1TT.jpg",
            font=ctk.CTkFont(size=11, slant="italic"),
            text_color="#64748B"
        )
        self.lbl_fmt_preview.pack(side="left", padx=16)

        # Status bar (day cung)
        self.status_var = tk.StringVar(value="Chọn thư mục ảnh để bắt đầu...")
        status_bar = ctk.CTkFrame(self, fg_color="#020617", corner_radius=0, height=28)
        status_bar.pack(fill="x", side="bottom")
        status_bar.pack_propagate(False)
        ctk.CTkLabel(status_bar, textvariable=self.status_var,
                     text_color="#64748B", font=ctk.CTkFont(size=11)).pack(side="left", padx=12)
        self.progress = ctk.CTkProgressBar(status_bar, width=200, height=10)
        self.progress.set(0)
        self.progress.pack(side="right", padx=12, pady=8)

        # ── Thanh hanh dong cuoi (HOAN TAT) ──
        action_bar = ctk.CTkFrame(self, fg_color="#0D2137", corner_radius=0, height=62)
        action_bar.pack(fill="x", side="bottom")
        action_bar.pack_propagate(False)

        self.lbl_count = ctk.CTkLabel(
            action_bar,
            text="── Quét ảnh để bắt đầu ──",
            font=ctk.CTkFont(size=12), text_color="#64748B"
        )
        self.lbl_count.pack(side="left", padx=20)

        self.btn_rename = ctk.CTkButton(
            action_bar,
            text="💾  HOÀN TẤT – ĐỔI TÊN TẤT CẢ",
            command=self._rename_all,
            fg_color="#15803D", hover_color="#166534",
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=15, weight="bold"),
            width=320, height=44,
            state="disabled"
        )
        self.btn_rename.pack(side="right", padx=20, pady=9)

        self._build_table()

    def _build_table(self):
        # Column headers
        col_frame = ctk.CTkFrame(self, fg_color="#0F172A", corner_radius=0, height=36)
        col_frame.pack(fill="x")
        col_frame.pack_propagate(False)

        headers = [
            ("STT",          45),
            ("Tên file gốc (click để xem ảnh)", 255),
            ("Lý trình ✏️",  145),
            ("Ngày",         105),
            ("Làn",           80),
            ("Tên mới (tự cập nhật)",  295),
            ("KQ",            75),
        ]
        for h, w in headers:
            ctk.CTkLabel(col_frame, text=h, width=w,
                         font=ctk.CTkFont(size=11, weight="bold"),
                         text_color="#94A3B8").pack(side="left", padx=3, pady=6)

        self.scroll_frame = ctk.CTkScrollableFrame(self, fg_color="#020617", corner_radius=0)
        self.scroll_frame.pack(fill="both", expand=True)

    def _clear_table(self):
        for w in self.scroll_frame.winfo_children():
            w.destroy()
        self.rows = []

    # ──────────────────────────────────────
    def _pick_folder(self):
        folder = filedialog.askdirectory(title="Chọn thư mục chứa ảnh hiện trường")
        if folder:
            self.folder_path.set(folder)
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
        self.status_var.set(f"Đang quét {len(files)} ảnh...")
        threading.Thread(target=self._scan_worker, args=(files,), daemon=True).start()

    def _scan_worker(self, files):
        total = len(files)
        for i, img_path in enumerate(files):
            self.after(0, self.status_var.set,
                       f"Đang OCR ảnh {i+1}/{total}: {os.path.basename(img_path)}")
            self.after(0, self.progress.set, i / total)

            info = extract_all(img_path, ABBREVIATIONS)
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
                "var_chainage":  None,
                "var_new_name":  None,
            }
            self.rows.append(row_data)
            self.after(0, self._add_row, i, row_data)

        self.after(0, self._scan_done, total)

    def _add_row(self, idx, data):
        bg = BG_CARD if idx % 2 == 0 else BG_ROW_ALT
        row = ctk.CTkFrame(self.scroll_frame, fg_color=bg, corner_radius=6, height=40)
        row.pack(fill="x", pady=1, padx=4)
        row.pack_propagate(False)

        ext = data["ext"]

        # --- STT ---
        ctk.CTkLabel(row, text=str(idx+1), width=45,
                     text_color=HINT, font=ctk.CTkFont(size=11)).pack(side="left", padx=3)

        # --- Ten file (click de mo anh) ---
        name_lbl = ctk.CTkLabel(row, text=data["old_name"], width=255, anchor="w",
                                text_color="#93C5FD",
                                font=ctk.CTkFont(size=10),
                                cursor="hand2")
        name_lbl.pack(side="left", padx=3)
        img_path = data["img_path"]
        name_lbl.bind("<Button-1>", lambda e, p=img_path: self._open_image(p))
        name_lbl.bind("<Enter>", lambda e, l=name_lbl: l.configure(text_color="#FFFFFF"))
        name_lbl.bind("<Leave>", lambda e, l=name_lbl: l.configure(text_color="#93C5FD"))

        # --- Ly trinh (EDITABLE) ---
        var_ch = tk.StringVar(value=data["chainage"])
        data["var_chainage"] = var_ch
        entry_ch = ctk.CTkEntry(row, textvariable=var_ch, width=140, height=28,
                                font=ctk.CTkFont(size=11),
                                placeholder_text="VD: 45+500",
                                fg_color="#0F172A",
                                border_color=ACCENT if data["chainage"] else WARNING)
        entry_ch.pack(side="left", padx=3)

        # --- Ngay (hien thi) ---
        date_text = data["date"] if data["date"] else "❌"
        date_color = "#94A3B8" if data["date"] else DANGER
        ctk.CTkLabel(row, text=date_text, width=105,
                     text_color=date_color,
                     font=ctk.CTkFont(size=11)).pack(side="left", padx=3)

        # --- Lan (hien thi) ---
        lane_text = data["lane"] if data["lane"] else "—"
        ctk.CTkLabel(row, text=lane_text, width=80,
                     text_color="#A78BFA",
                     font=ctk.CTkFont(size=11)).pack(side="left", padx=3)

        # --- Ten moi (tu dong cap nhat khi ly trinh thay doi) ---
        var_new = tk.StringVar(value=data["new_name"])
        data["var_new_name"] = var_new
        entry_new = ctk.CTkEntry(row, textvariable=var_new, width=295, height=28,
                                 font=ctk.CTkFont(size=10),
                                 fg_color="#1E293B",
                                 border_color="#334155")
        entry_new.pack(side="left", padx=3)

        # Auto-update ten moi khi chainage thay doi (theo format hien tai)
        def _on_ch_change(*args, d=data, e=entry_ch, v=var_new):
            self._compute_name(d, v, e)

        var_ch.trace_add("write", _on_ch_change)
        # Ghi nho callback de rebuild_names co the goi lai
        data["_recompute"] = lambda: self._compute_name(data, var_new, entry_ch)

        # --- Ket qua ---
        status_color = SUCCESS if data["status"] == "ok" else WARNING
        status_text = "✔ Sẵn sàng" if data["status"] == "ok" else "⚠ Nhập LT"
        ctk.CTkLabel(row, text=status_text, width=75,
                     text_color=status_color,
                     font=ctk.CTkFont(size=10)).pack(side="left", padx=3)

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

        # Ap dung format dang chon (date/lane checkbox) cho toan bo bang
        self._rebuild_names()

        # Tinh lai ok_count sau khi rebuild (format co the da loai bo mot so truong)
        ok_count = sum(1 for r in self.rows if r["var_new_name"] and r["var_new_name"].get())
        need_input = total - ok_count
        self.status_var.set(
            f"✅ Quét xong {total} ảnh  |  "
            f"{ok_count} sẵn sàng  |  "
            f"{need_input} cần nhập lý trình thủ công"
        )
        self.lbl_count.configure(
            text=f"🟢 {ok_count} sẵn sàng đổi tên    🟡 {need_input} cần nhập lý trình thủ công",
            text_color="#94A3B8"
        )
        self.btn_scan.configure(state="normal")
        self.btn_rename.configure(state="normal")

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