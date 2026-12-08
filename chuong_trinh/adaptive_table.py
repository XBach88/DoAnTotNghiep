"""Bảng có cột co giãn theo nội dung, tiêu đề cố định và cuộn đồng bộ."""
import tkinter as tk
import customtkinter as ctk


def fit_columns(available, preferred, minimum):
    """Thu cột đến độ rộng tối thiểu dễ đọc; chia chỗ trống cho hai cột tên tệp."""
    widths = list(preferred)
    target = max(int(available), sum(minimum))
    if target < sum(widths):
        spare = sum(w - m for w, m in zip(widths, minimum))
        fraction = (target - sum(minimum)) / max(spare, 1)
        widths = [m + int((w - m) * fraction) for w, m in zip(widths, minimum)]
    remainder = target - sum(widths)
    widths[1] += int(remainder * .4)
    widths[5] += remainder - int(remainder * .4)
    return widths


def shorten_filename(text, width, measure):
    """Rút gọn hiển thị, giữ phần đầu và đuôi tên tệp; không đổi giá trị gốc."""
    if measure(text) <= width:
        return text
    low, high = 0, len(text)
    while low < high:
        count = (low + high + 1) // 2
        tail = count // 3
        candidate = text[:count-tail] + '…' + (text[-tail:] if tail else '')
        if measure(candidate) <= width:
            low = count
        else:
            high = count - 1
    tail = low // 3
    return text[:low-tail] + '…' + (text[-tail:] if tail else '')


class AdaptiveTable(ctk.CTkFrame):
    HEADERS = ('STT', 'TÊN FILE GỐC', 'LÝ TRÌNH', 'NGÀY', 'LÀN', 'TÊN MỚI', 'TRẠNG THÁI')
    MINIMUM = (36, 125, 100, 100, 72, 165, 84)
    MAXIMUM = (60, 320, 180, 120, 120, 420, 110)

    def __init__(self, master):
        super().__init__(master, fg_color='#F8FAFC', corner_radius=0)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self._rows = []
        self._layout_job = None
        self._tip_job = None
        self._tip = None
        self._width_cache = {}
        self._font = ctk.CTkFont(size=10)
        self._header_font = ctk.CTkFont(size=9, weight='bold')
        self._entry_font = ctk.CTkFont(size=11)
        self._widths = list(self.MINIMUM)
        self._layout_scale = None
        self.header_canvas = tk.Canvas(self, height=self._apply_widget_scaling(38),
                                       width=1, highlightthickness=0, bg='#E2E8F0')
        self.header_canvas.grid(row=0, column=0, sticky='ew', pady=(0, 4))
        self.canvas = tk.Canvas(self, width=1, height=1, highlightthickness=0, bg='#F8FAFC')
        self.canvas.grid(row=1, column=0, sticky='nsew')
        self.vscroll = ctk.CTkScrollbar(self, command=self.canvas.yview)
        self.vscroll.grid(row=1, column=1, sticky='ns')
        self.hscroll = ctk.CTkScrollbar(self, orientation='horizontal', command=self._scroll_x)
        self.hscroll.grid(row=2, column=0, sticky='ew')
        self.canvas.configure(yscrollcommand=self.vscroll.set, xscrollcommand=self._on_xview)
        self.body = tk.Frame(self.canvas, bg='#F8FAFC')
        self.body.grid_columnconfigure(0, weight=1)
        self._body_id = self.canvas.create_window(0, 0, anchor='nw', window=self.body)
        self.header = ctk.CTkFrame(self.header_canvas, height=38, fg_color='#E2E8F0', corner_radius=0)
        self._header_id = self.header_canvas.create_window(0, 0, anchor='nw', window=self.header)
        self._headers = [ctk.CTkLabel(self.header, text=title, font=self._header_font,
                                     text_color='#475569', anchor='w' if i in (1, 5) else 'center')
                         for i, title in enumerate(self.HEADERS)]
        self.body.bind('<Configure>', self._update_scrollregion)
        self.canvas.bind('<Configure>', self.schedule_layout)
        self._wheel_binding = self.winfo_toplevel().bind('<MouseWheel>', self._mousewheel, add='+')
        self.schedule_layout()

    def _measure(self, col, text):
        key = (col, text)
        if key not in self._width_cache:
            font = self._entry_font if col == 2 else self._font
            self._width_cache[key] = font.measure(text)
        return self._width_cache[key]

    def add_row(self, frame, cells, values):
        self._rows.append((frame, cells, values))
        frame.configure(width=sum(self._widths))
        self._place_cells(cells, self._widths)
        cells[1].configure(text=shorten_filename(values[1](), self._widths[1] - 14, self._font.measure))
        self._attach_tip(cells[1], values[1])
        self._attach_tip(cells[5], values[5])
        self.schedule_layout()

    def schedule_layout(self, event=None):
        # Gộp các lần thêm kết quả OCR và nhập liệu, tránh chỉnh kích thước sau mỗi phím gõ.
        if self._layout_job is None:
            self._layout_job = self.after(80, self._layout)

    def _place_cells(self, cells, widths):
        offset = 0
        for cell, width in zip(cells, widths):
            cell.grid_forget()
            cell.grid_propagate(False)
            cell.configure(width=max(1, width - 10))
            cell.place(x=offset + 5, rely=.5, anchor='w')
            offset += width

    def _layout(self):
        self._layout_job = None
        scale = self._get_widget_scaling()
        available = self.canvas.winfo_width() / scale
        if available <= 1:
            return
        preferred = [max(m, self._header_font.measure(title) + 12)
                     for m, title in zip(self.MINIMUM, self.HEADERS)]
        for _, _, values in self._rows:
            for col, value in enumerate(values):
                padding = 22 if col in (2, 5) else 12
                preferred[col] = max(preferred[col], min(self.MAXIMUM[col],
                                                        self._measure(col, value()) + padding))
        widths = fit_columns(available, preferred, self.MINIMUM)
        changed = widths != self._widths or scale != self._layout_scale
        self._widths = widths
        self._layout_scale = scale
        total = sum(widths)
        pixels = round(total * scale)
        # Không cần vẽ lại các dòng cũ nếu nội dung OCR mới hoặc nội dung sửa vẫn vừa
        # độ rộng cột hiện tại. Nhờ đó giao diện phản hồi tốt khi quét nhiều ảnh.
        if changed:
            self.header.configure(width=total)
            self._place_cells(self._headers, widths)
            for frame, cells, values in self._rows:
                frame.configure(width=total)
                self._place_cells(cells, widths)
                cells[1].configure(text=shorten_filename(values[1](), widths[1] - 14, self._font.measure))
        self.canvas.itemconfigure(self._body_id, width=pixels)
        self.header_canvas.itemconfigure(self._header_id, width=pixels)
        self.header_canvas.configure(height=round(38 * scale), scrollregion=(0, 0, pixels, round(38 * scale)))
        if total > available + 1:
            self.hscroll.grid()
        else:
            self._scroll_x('moveto', 0)
            self.hscroll.grid_remove()
        self._update_scrollregion()

    def _update_scrollregion(self, event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox('all'))

    def _scroll_x(self, *args):
        self.canvas.xview(*args)
        self.header_canvas.xview(*args)
        self._hide_tip()

    def _on_xview(self, first, last):
        self.hscroll.set(first, last)
        self.header_canvas.xview_moveto(float(first))

    def _mousewheel(self, event):
        widget = event.widget
        while widget is not None and widget is not self:
            widget = getattr(widget, 'master', None)
        if widget is self and event.delta:
            self._hide_tip()
            steps = -int(event.delta / 120) or (-1 if event.delta > 0 else 1)
            if event.state & 1:
                self._scroll_x('scroll', steps * 3, 'units')
            else:
                self.canvas.yview_scroll(steps * 3, 'units')
            return 'break'

    def _attach_tip(self, widget, value):
        def enter(event):
            self._hide_tip()
            self._tip_job = self.after(500, lambda: self._show_tip(widget, value))
        widget.bind('<Enter>', enter, add='+')
        widget.bind('<Leave>', lambda event: self._hide_tip(), add='+')
        widget.bind('<ButtonPress>', lambda event: self._hide_tip(), add='+')
        widget.bind('<KeyPress>', lambda event: self._hide_tip(), add='+')

    def _show_tip(self, widget, value):
        self._tip_job = None
        text = value()
        if not text or not widget.winfo_exists():
            return
        self._tip = tk.Toplevel(self)
        self._tip.wm_overrideredirect(True)
        self._tip.attributes('-topmost', True)
        tk.Label(self._tip, text=text, bg='#0F172A', fg='white', padx=10, pady=7,
                 wraplength=520, justify='left', font=self._font).pack()
        self._tip.update_idletasks()
        x = min(widget.winfo_rootx(), self.winfo_screenwidth() - self._tip.winfo_reqwidth() - 8)
        y = widget.winfo_rooty() + widget.winfo_height() + 4
        if y + self._tip.winfo_reqheight() > self.winfo_screenheight():
            y = widget.winfo_rooty() - self._tip.winfo_reqheight() - 4
        self._tip.geometry(f'+{max(0, x)}+{max(0, y)}')

    def _hide_tip(self):
        if self._tip_job is not None:
            self.after_cancel(self._tip_job)
            self._tip_job = None
        if self._tip is not None:
            self._tip.destroy()
            self._tip = None

    def clear(self):
        self._hide_tip()
        for frame, _, _ in self._rows:
            frame.destroy()
        self._rows.clear()
        self._width_cache.clear()
        self.canvas.yview_moveto(0)
        self._scroll_x('moveto', 0)
        self.schedule_layout()

    def destroy(self):
        self._hide_tip()
        if self._layout_job is not None:
            self.after_cancel(self._layout_job)
        self.winfo_toplevel().unbind('<MouseWheel>', self._wheel_binding)
        super().destroy()
