"""Project selection, persistence and reporting controls for the desktop app."""
import json
import os
import sqlite3
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk
import customtkinter as ctk

from project_store import ProjectStore
from excel_report import export_report

PRIMARY_BUTTON = dict(fg_color="#2563EB", hover_color="#1D4ED8", text_color="#FFFFFF")
SECONDARY_BUTTON = dict(fg_color="#DBEAFE", hover_color="#BFDBFE", text_color="#1E40AF")
NEUTRAL_BUTTON = dict(fg_color="#FFFFFF", hover_color="#F1F5F9", text_color="#334155",
                      border_width=1, border_color="#CBD5E1")
EXPORT_BUTTON = dict(fg_color="#15803D", hover_color="#166534", text_color="#FFFFFF")
SELECT_STYLE = dict(fg_color="#F1F5F9", button_color="#E2E8F0", button_hover_color="#CBD5E1",
                    text_color="#0F172A", dropdown_fg_color="#FFFFFF", dropdown_text_color="#0F172A",
                    dropdown_hover_color="#E2E8F0")


class ProjectMixin:
    def _init_projects(self):
        self.store = ProjectStore(Path(__file__).resolve().parent / "data" / "chainagetag.sqlite3")
        self.survey_id = None
        self._quick_mode = False
        self._save_job = None
        self._loading_project = False
        self.project_caption = tk.StringVar(value="Chưa chọn dự án / đợt khảo sát")
        self.protocol("WM_DELETE_WINDOW", self._close_project_app)

    def _project_toolbar(self, parent):
        bar = ctk.CTkFrame(parent, corner_radius=8, fg_color="#FFFFFF",
                          border_width=1, border_color="#E2E8F0")
        bar.pack(fill="x", padx=16, pady=(10, 0))
        bar.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(bar, textvariable=self.project_caption, anchor="w",
                     font=ctk.CTkFont(size=11), wraplength=300, justify="left", text_color="#475569"
                     ).grid(row=0, column=0, sticky="w", padx=14, pady=10)
        actions = ctk.CTkFrame(bar, fg_color="transparent")
        actions.grid(row=0, column=1, padx=(0, 10), pady=10)
        for title, command, style in (("Dự án / Đợt", self._project_picker, PRIMARY_BUTTON),
                                      ("Đổi tên nhanh", self._start_quick_mode, SECONDARY_BUTTON),
                                      ("Lưu thông tin", self._save_information, SECONDARY_BUTTON),
                                      ("Lịch sử", self._show_history, NEUTRAL_BUTTON),
                                      ("Báo cáo Excel", self._report_dialog, EXPORT_BUTTON)):
            ctk.CTkButton(actions, text=title, command=command, width=100, height=34,
                          corner_radius=6, font=ctk.CTkFont(size=12), **style
                          ).pack(side="left", padx=4)

    def _choose_action(self, title, description, choices):
        """Modal choices with explicit labels; closing the window cancels."""
        win = ctk.CTkToplevel(self)
        win.title(title)
        win.geometry("580x440")
        win.minsize(560, 420)
        win.transient(self)
        win.grab_set()
        result = None

        def choose(value):
            nonlocal result
            result = value
            win.destroy()

        ctk.CTkLabel(win, text=description, wraplength=530, justify="left",
                     font=ctk.CTkFont(size=13)).pack(fill="x", padx=24, pady=24)
        for value, label in choices:
            ctk.CTkButton(win, text=label, command=lambda v=value: choose(v),
                          height=38, **PRIMARY_BUTTON).pack(fill="x", padx=24, pady=5)
        ctk.CTkButton(win, text="Hủy", command=win.destroy, height=32,
                      **NEUTRAL_BUTTON).pack(fill="x", padx=24, pady=10)
        self.wait_window(win)
        return result

    def _ensure_work_mode(self):
        if self.survey_id is not None or self._quick_mode:
            return True
        choice = self._choose_action("Chọn cách làm việc",
            "Đổi tên nhanh: quét và lưu bản sao ảnh, không cần dự án. Thông tin chỉnh sửa "
            "chỉ giữ trong lần mở chương trình.\n\nTheo dự án: lưu thông tin, lịch sử và lập báo cáo theo đợt khảo sát.",
            [("quick", "Đổi tên nhanh — không cần dự án"),
             ("project", "Làm việc theo dự án / đợt khảo sát")])
        if choice == "quick":
            return self._start_quick_mode()
        if choice == "project":
            win = self._project_picker()
            if win is not None:
                self.wait_window(win)
            return self.survey_id is not None
        return False

    def _confirm_leave_quick(self):
        if not self._quick_mode or not self.rows:
            return True
        return messagebox.askyesno("Rời phiên đổi tên nhanh",
            "Thông tin chỉnh sửa của phiên đổi tên nhanh sẽ không được giữ lại. "
            "Ảnh gốc và các bản sao đã xuất vẫn được giữ nguyên.\n\nTiếp tục?", parent=self)

    def _start_quick_mode(self):
        if not self._idle_required():
            return False
        if self._quick_mode:
            return True
        if not self._save_project_data():
            return False
        self.survey_id = None
        self._quick_mode = True
        self._clear_table()
        self.folder_path.set("")
        self.folder_display.set("Chưa chọn thư mục")
        self.output_folder.set("")
        self.btn_scan.configure(state="disabled")
        self.btn_rename.configure(state="disabled")
        self.progress.set(0)
        self.lbl_count.configure(text="Chưa có dữ liệu", text_color="#475569")
        self.project_caption.set("Đổi tên nhanh · Không lưu hồ sơ sau khi đóng")
        self.status_var.set("Chọn thư mục ảnh để đổi tên nhanh, không cần dự án.")
        return True

    def _save_information(self):
        if self.survey_id is None:
            messagebox.showinfo("Thông tin phiên làm việc",
                "Đổi tên nhanh chỉ giữ thông tin trong lần mở chương trình. "
                "Dùng 'Lưu ảnh đã đổi tên' để lưu bản sao ảnh. "
                "Muốn lưu hồ sơ lâu dài, hãy làm việc theo dự án / đợt khảo sát.", parent=self)
            return
        self._save_project_data()

    def _idle_required(self):
        if self.processing:
            messagebox.showinfo("Đang quét", "Vui lòng chờ quét OCR hoàn tất.", parent=self)
            return False
        return True

    def _require_survey(self):
        if self.survey_id is None:
            messagebox.showinfo("Chọn đợt khảo sát", "Hãy tạo hoặc mở dự án và đợt khảo sát trước.", parent=self)
            self._project_picker()
            return False
        return True

    def _project_picker(self):
        if not self._idle_required() or not self._save_project_data():
            return
        win = ctk.CTkToplevel(self)
        win.title("Dự án và đợt khảo sát")
        win.geometry("560x400")
        win.minsize(520, 400)
        win.configure(fg_color="#F1F5F9")
        win.transient(self)
        win.grab_set()
        project_var, survey_var = tk.StringVar(), tk.StringVar()
        projects, surveys = {}, {}
        ctk.CTkLabel(win, text="Chọn dự án và đợt khảo sát để làm việc", text_color="#475569",
                     font=ctk.CTkFont(size=12)).pack(anchor="w", padx=20, pady=(16, 10))
        project_card = ctk.CTkFrame(win, fg_color="#FFFFFF", corner_radius=8)
        project_card.pack(fill="x", padx=20, pady=(0, 10))
        project_card.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(project_card, text="1. Dự án", font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="#0F172A").grid(row=0, column=0, sticky="w", padx=14, pady=10)
        project_menu = ctk.CTkOptionMenu(project_card, variable=project_var, values=["Chưa có dự án"],
                                         height=34, dynamic_resizing=False, **SELECT_STYLE)
        project_menu.grid(row=1, column=0, columnspan=2, sticky="ew", padx=14, pady=(0, 14))

        def refresh_surveys(*_):
            surveys.clear()
            pid = projects.get(project_var.get())
            if pid:
                surveys.update({f"#{r['id']} · {r['name']}": r["id"] for r in self.store.surveys(pid)})
            choices = list(surveys) or ["Chưa có đợt khảo sát"]
            survey_menu.configure(values=choices, state="normal" if surveys else "disabled")
            survey_var.set(choices[0])
            create_survey_button.configure(state="normal" if pid else "disabled")
            open_button.configure(state="normal" if surveys else "disabled")

        def refresh_projects(select=None):
            projects.clear()
            projects.update({f"#{r['id']} · {r['name']}": r["id"] for r in self.store.projects()})
            choices = list(projects) or ["Chưa có dự án"]
            project_menu.configure(values=choices, state="normal" if projects else "disabled")
            project_var.set(next((k for k, v in projects.items() if v == select), choices[0]))
            refresh_surveys()

        def create_project():
            name = simpledialog.askstring("Dự án mới", "Tên dự án:", parent=win)
            if name is None:
                return
            try:
                refresh_projects(self.store.create_project(name))
            except (ValueError, sqlite3.Error) as exc:
                messagebox.showerror("Không tạo được dự án", str(exc), parent=win)

        def create_survey():
            pid = projects.get(project_var.get())
            if not pid:
                return
            name = simpledialog.askstring("Đợt khảo sát mới", "Tên đợt (VD: Khảo sát tháng 11/2026):", parent=win)
            if name is None:
                return
            try:
                sid = self.store.create_survey(pid, name)
                refresh_surveys()
                survey_var.set(next(k for k, v in surveys.items() if v == sid))
            except (ValueError, sqlite3.Error) as exc:
                messagebox.showerror("Không tạo được đợt", "Tên đợt phải khác trong cùng dự án.\n" + str(exc), parent=win)

        ctk.CTkButton(project_card, text="+ Tạo dự án", command=create_project, width=140, height=30,
                      **SECONDARY_BUTTON).grid(row=0, column=1, padx=14, pady=10)
        survey_card = ctk.CTkFrame(win, fg_color="#FFFFFF", corner_radius=8)
        survey_card.pack(fill="x", padx=20, pady=(0, 12))
        survey_card.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(survey_card, text="2. Đợt khảo sát", font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="#0F172A").grid(row=0, column=0, sticky="w", padx=14, pady=10)
        survey_menu = ctk.CTkOptionMenu(survey_card, variable=survey_var, values=["Chưa có đợt khảo sát"],
                                        height=34, dynamic_resizing=False, **SELECT_STYLE)
        survey_menu.grid(row=1, column=0, columnspan=2, sticky="ew", padx=14, pady=(0, 14))
        project_menu.configure(command=refresh_surveys)
        create_survey_button = ctk.CTkButton(survey_card, text="+ Tạo đợt khảo sát", command=create_survey,
                                             width=140, height=30, **SECONDARY_BUTTON)
        create_survey_button.grid(row=0, column=1, padx=14, pady=10)

        def open_survey():
            sid = surveys.get(survey_var.get())
            if sid:
                try:
                    if self._load_survey(sid):
                        win.destroy()
                except (ValueError, sqlite3.Error, OSError) as exc:
                    messagebox.showerror("Không mở được đợt", str(exc), parent=win)

        footer = ctk.CTkFrame(win, fg_color="transparent")
        footer.pack(side="bottom", fill="x", padx=20, pady=(0, 18))
        open_button = ctk.CTkButton(footer, text="Mở đợt khảo sát", command=open_survey,
                                    height=36, **PRIMARY_BUTTON)
        open_button.pack(side="right", padx=(8, 0))
        ctk.CTkButton(footer, text="Đóng", command=win.destroy, width=90, height=36,
                      **NEUTRAL_BUTTON).pack(side="right")
        selected = self.store.survey(self.survey_id)["project_id"] if self.survey_id else None
        refresh_projects(selected)
        if self.survey_id:
            survey_var.set(next(k for k, v in surveys.items() if v == self.survey_id))
        return win

    def _load_survey(self, survey_id):
        survey = self.store.survey(survey_id)
        records = self.store.images(survey_id)
        settings = json.loads(survey["settings"])
        if not self._confirm_leave_quick():
            return False
        self._loading_project = True
        try:
            self._clear_table()
            self.survey_id = survey_id
            self._quick_mode = False
            self.project_caption.set(f"#{survey['project_id']} {survey['project_name']} / {survey['name']}")
            self.folder_path.set(settings.get("folder", ""))
            self.folder_display.set(self.folder_path.get() or "Chưa chọn thư mục")
            self.output_folder.set(settings.get("output", ""))
            self.fmt_date.set(settings.get("date", True))
            self.fmt_lane.set(settings.get("lane", True))
            self.fmt_order.set(settings.get("order", self.order_menu.cget("values")[0]))
            for idx, record in enumerate(records):
                self.rows.append(record)
                self._add_row(idx, record)
            self.btn_scan.configure(state="normal" if self.folder_path.get() else "disabled")
            self.btn_rename.configure(state="normal" if records else "disabled")
            self.lbl_count.configure(text=f"Đã mở {len(records)} ảnh đã lưu", text_color="#475569")
            self.status_var.set("Thông tin chỉnh sửa được tự lưu. Chọn thư mục để bổ sung ảnh.")
            self.progress.set(0)
            self._update_format_preview()
        finally:
            self._loading_project = False
        return True

    def _serialize_row(self, row):
        record = {k: row.get(k) for k in ("img_path", "old_name", "ext", "status", "ocr_lines", "review_reason", "candidates")}
        for key in ("chainage", "date", "lane", "new_name"):
            record[key] = row[f"var_{key}"].get().strip()
        record["date"] = record["date"].replace("/", "-")
        return record

    def _queue_project_save(self, *_):
        if self._loading_project or self.processing or self.survey_id is None:
            return
        if self._save_job:
            self.after_cancel(self._save_job)
        self._save_job = self.after(700, self._save_project_data)

    def _save_project_data(self):
        if self._save_job:
            self.after_cancel(self._save_job)
            self._save_job = None
        if self.survey_id is None or self._loading_project:
            return True
        try:
            rows = [r for r in self.rows if r.get("var_new_name") is not None]
            ids = self.store.save_images(self.survey_id, [self._serialize_row(r) for r in rows])
            for row, image_id in zip(rows, ids):
                row["image_id"] = image_id
            self.store.save_settings(self.survey_id, {
                "folder": self.folder_path.get(), "output": self.output_folder.get(),
                "date": self.fmt_date.get(), "lane": self.fmt_lane.get(), "order": self.fmt_order.get()})
            return True
        except (sqlite3.Error, OSError) as exc:
            messagebox.showerror("Chưa lưu được dữ liệu", str(exc), parent=self)
            return False

    def _close_project_app(self):
        if self._idle_required() and self._save_project_data() and self._confirm_leave_quick():
            self.destroy()

    def _show_history(self):
        if not self._idle_required() or not self._require_survey() or not self._save_project_data():
            return
        win = ctk.CTkToplevel(self)
        win.title("Lịch sử của đợt khảo sát — thời gian UTC")
        win.geometry("1100x520")
        win.transient(self)
        tabs = ttk.Notebook(win)
        tabs.pack(fill="both", expand=True, padx=12, pady=12)

        def table(title, headers, rows):
            frame = ttk.Frame(tabs)
            tabs.add(frame, text=title)
            frame.rowconfigure(0, weight=1)
            frame.columnconfigure(0, weight=1)
            tree = ttk.Treeview(frame, columns=list(range(len(headers))), show="headings")
            for i, label in enumerate(headers):
                tree.heading(i, text=label)
                tree.column(i, width=170, stretch=False)
            tree.grid(row=0, column=0, sticky="nsew")
            vertical = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
            horizontal = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
            vertical.grid(row=0, column=1, sticky="ns")
            horizontal.grid(row=1, column=0, sticky="ew")
            tree.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
            for row in rows:
                tree.insert("", "end", values=row)

        exports = []
        for item in self.store.history(self.survey_id):
            snap = json.loads(item["snapshot"])
            exports.append([item["export_id"], item["created_at"], snap["old_name"], item["requested_name"],
                            item["actual_path"] or "", item["status"], item["error"] or ""])
        table("Lịch sử xuất ảnh", ["Lần xuất", "Thời gian", "Tên gốc", "Tên yêu cầu", "Đường dẫn thực tế", "Kết quả", "Lỗi"], exports)
        events = []
        for item in self.store.events(self.survey_id):
            snap = json.loads(item["snapshot"])
            events.append([item["occurred_at"], item["action"], snap["old_name"], snap["chainage"], snap["date"], snap["lane"], snap["new_name"]])
        table("Lịch sử xử lý", ["Thời gian", "Thao tác", "Tên gốc", "Lý trình", "Ngày", "Làn", "Tên dự kiến"], events)

    def _report_dialog(self):
        if not self._idle_required() or not self._require_survey() or not self._save_project_data():
            return
        survey = self.store.survey(self.survey_id)
        choices = {"Không đối chiếu": None}
        choices.update({f"#{r['id']} · {r['name']}": r["id"] for r in self.store.surveys(survey["project_id"])
                        if r["id"] != self.survey_id})
        win = ctk.CTkToplevel(self)
        win.title("Xuất báo cáo Excel")
        win.geometry("540x300")
        win.minsize(500, 300)
        win.configure(fg_color="#FFFFFF")
        win.transient(self)
        win.grab_set()
        ctk.CTkLabel(win, text="Đợt tham chiếu (không bắt buộc)",
                     font=ctk.CTkFont(size=13, weight="bold"), text_color="#0F172A"
                     ).pack(anchor="w", padx=20, pady=(20, 8))
        selected = tk.StringVar(value="Không đối chiếu")
        ctk.CTkOptionMenu(win, variable=selected, values=list(choices), height=34,
                          dynamic_resizing=False, **SELECT_STYLE).pack(fill="x", padx=20)
        ctk.CTkLabel(win, text="Đối chiếu số lượng theo lý trình + làn.\nẢnh thiếu thông tin được thống kê riêng.\nBằng số lượng chưa xác nhận đủ nội dung ảnh.",
                     justify="left", text_color="#64748B", font=ctk.CTkFont(size=12)
                     ).pack(anchor="w", padx=20, pady=16)

        def export():
            path = filedialog.asksaveasfilename(parent=win, title="Lưu báo cáo Excel", defaultextension=".xlsx",
                                               filetypes=[("Excel", "*.xlsx")], initialfile=f"Bao_cao_dot_{self.survey_id}.xlsx")
            if not path:
                return
            try:
                export_report(self.store, self.survey_id, path, choices[selected.get()])
            except ImportError:
                messagebox.showerror("Thiếu thư viện", "Cần cài openpyxl. Chạy install.bat trong môi trường Python của ứng dụng.", parent=win)
                return
            except (OSError, ValueError, sqlite3.Error) as exc:
                messagebox.showerror("Không xuất được báo cáo", str(exc), parent=win)
                return
            win.destroy()
            messagebox.showinfo("Đã xuất Excel", f"Đã lưu báo cáo:\n{path}", parent=self)

        footer = ctk.CTkFrame(win, fg_color="transparent")
        footer.pack(side="bottom", fill="x", padx=20, pady=(0, 18))
        ctk.CTkButton(footer, text="Xuất Excel", command=export, height=36,
                      **EXPORT_BUTTON).pack(side="right", padx=(8, 0))
        ctk.CTkButton(footer, text="Đóng", command=win.destroy, width=90, height=36,
                      **NEUTRAL_BUTTON).pack(side="right")
