"""Simple Excel tables for survey summaries, comparisons and processing history."""
import json
import math
import os
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

from project_store import location_key

HEADER_ROW = 4
DATA_ROW = 5
VIETNAM = timezone(timedelta(hours=7))


def _local_time(value):
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(VIETNAM).replace(tzinfo=None)


def _photo_date(value):
    try:
        return datetime.strptime(value, "%d-%m-%Y")
    except (TypeError, ValueError):
        return value


def export_report(store, survey_id, filename, reference_id=None):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    survey = store.survey(survey_id)
    inventory = store.inventory(survey_id)
    comparison, excluded = (store.compare(survey_id, reference_id) if reference_id is not None else ([], [0, 0]))
    reference = store.survey(reference_id) if reference_id is not None else None
    book = Workbook()
    book.remove(book.active)
    border = Border(**{edge: Side(style="thin", color="D9D9D9") for edge in ("left", "right", "top", "bottom")})

    def write(ws, row, col, value):
        cell = ws.cell(row, col, value)
        if isinstance(value, str):
            cell.data_type = "s"  # Keep user-entered names as text, including leading '='.
        cell.font = Font(name="Calibri", size=11)
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        if isinstance(value, datetime):
            cell.number_format = "dd/mm/yyyy hh:mm"
        return cell

    def sheet(name, headers, rows, widths, note="", date_cols=()):
        ws = book.create_sheet(name)
        for row, text in ((1, name), (2, f"Dự án: {survey['project_name']} | Đợt: {survey['name']}"), (3, note)):
            ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=len(headers))
            write(ws, row, 1, text)
        ws["A1"].font = Font(name="Calibri", size=14, bold=True)
        ws.row_dimensions[1].height = 25
        ws.row_dimensions[2].height = 32
        ws.row_dimensions[3].height = 32
        for col, (header, width) in enumerate(zip(headers, widths), 1):
            cell = write(ws, HEADER_ROW, col, header)
            cell.font = Font(name="Calibri", size=11, bold=True)
            cell.fill = PatternFill("solid", fgColor="E7E6E6")
            cell.border = border
            ws.column_dimensions[get_column_letter(col)].width = width
        ws.row_dimensions[HEADER_ROW].height = 34
        for row_idx, values in enumerate(rows, DATA_ROW):
            for col, value in enumerate(values, 1):
                cell = write(ws, row_idx, col, value)
                cell.border = border
                if col in date_cols:
                    cell.number_format = "dd/mm/yyyy"
            lines = max(sum(max(1, math.ceil(len(part) / max(8, widths[col] - 3)))
                            for part in str(value or "").split("\n")) for col, value in enumerate(values))
            ws.row_dimensions[row_idx].height = min(409, max(23, lines * 15 + 5))
        if rows:
            ws.auto_filter.ref = f"A{HEADER_ROW}:{get_column_letter(len(headers))}{HEADER_ROW + len(rows)}"
        else:
            ws.merge_cells(start_row=DATA_ROW, start_column=1, end_row=DATA_ROW, end_column=len(headers))
            write(ws, DATA_ROW, 1, "Chưa có dữ liệu." if name != "Cần bổ sung" else "Không có vị trí cần bổ sung trong dữ liệu đối chiếu được.")
            ws.row_dimensions[DATA_ROW].height = 30
        ws.freeze_panes = f"A{DATA_ROW}"
        ws.print_title_rows = f"1:{HEADER_ROW}"
        ws.print_area = f"A1:{get_column_letter(len(headers))}{max(DATA_ROW, HEADER_ROW + len(rows))}"
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.orientation = "portrait" if name == "Tổng quan" else "landscape"
        ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        return ws

    available = sum(bool(r["available_path"]) for r in inventory)
    unknown = sum(location_key(r["chainage"], r["lane"]) is None for r in inventory)
    needed = [r for r in comparison if r[6] or r[4] > r[5]]
    summary = [["Thời gian xuất (giờ Việt Nam)", datetime.now(VIETNAM).replace(tzinfo=None)],
               ["Tổng số ảnh", len(inventory)], ["Ảnh còn file nguồn hoặc bản xuất", available],
               ["Ảnh không tìm thấy file", len(inventory) - available],
               ["Ảnh thiếu/sai lý trình hoặc mã làn", unknown]]
    if reference:
        summary.extend([["Đợt tham chiếu", reference["name"]],
                        ["Vị trí cần bổ sung ảnh hoặc tìm lại file", len(needed)],
                        ["Số ảnh thiếu so với đợt tham chiếu", sum(r[6] for r in comparison)],
                        ["Ảnh tham chiếu chưa thể đối chiếu", excluded[0]]])
    else:
        summary.append(["Đối chiếu", "Chưa chọn đợt tham chiếu"])
    sheet("Tổng quan", ["Nội dung", "Kết quả"], summary, [46, 64],
          "Ảnh thiếu thông tin chưa được đối chiếu. So sánh số lượng chưa xác nhận đủ nội dung ảnh.")

    details = []
    for row in inventory:
        state = "Còn file nguồn" if row["source_exists"] else "Chỉ còn bản xuất" if row["available_path"] else "Không tìm thấy file"
        details.append([row["image_id"], row["old_name"], row["chainage"], _photo_date(row["date"]), row["lane"],
                        row["new_name"], row["available_path"] or row["img_path"], state])
    sheet("Chi tiết ảnh", ["Mã ảnh", "Tên gốc", "Lý trình", "Ngày chụp", "Làn", "Tên dự kiến", "Đường dẫn ảnh", "Tình trạng file"],
          details, [10, 28, 17, 15, 12, 34, 46, 25], "Mỗi dòng là một ảnh. Tên đã xuất thực tế xem trong Lịch sử xuất.", date_cols=(4,))

    if reference:
        for name, records in (("Đối chiếu", comparison), ("Cần bổ sung", needed)):
            rows = [[r[0], r[1], r[2], r[4], r[6], r[4] - r[5], r[8]] for r in records]
            ws = sheet(name, ["Lý trình", "Làn", "Ảnh đợt trước", "Ảnh đợt này", "Số ảnh cần bổ sung", "Ảnh đợt này mất file", "Nhận xét số lượng"],
                       rows, [17, 12, 18, 18, 20, 22, 28],
                       f"Đợt trước: {reference['name']}. Đối chiếu theo lý trình + làn; ảnh đã ghi nhận nhưng mất file được đếm riêng.")
            for idx, row in enumerate(rows, DATA_ROW):
                for col in (5, 6):
                    if row[col - 1]:
                        ws.cell(idx, col).fill = PatternFill("solid", fgColor="FFF2CC")

    history_rows = []
    for item in store.history(survey_id):
        snap = json.loads(item["snapshot"])
        history_rows.append([item["export_id"], _local_time(item["created_at"]), snap["old_name"],
                             os.path.basename(item["actual_path"] or ""), snap["chainage"], _photo_date(snap["date"]),
                             snap["lane"], item["status"], item["error"]])
    sheet("Lịch sử xuất", ["Lần xuất", "Thời gian", "Tên gốc", "Tên đã xuất thực tế", "Lý trình", "Ngày chụp", "Làn", "Kết quả", "Lỗi"],
          history_rows, [10, 23, 28, 34, 17, 15, 12, 20, 40],
          "Giờ Việt Nam (UTC+7). Thông tin giữ tại lúc xuất; một ảnh có thể được xuất nhiều lần.", date_cols=(6,))
    event_rows = []
    for event in store.events(survey_id):
        snap = json.loads(event["snapshot"])
        event_rows.append([_local_time(event["occurred_at"]), event["action"], snap["old_name"], snap["chainage"],
                           _photo_date(snap["date"]), snap["lane"], snap["new_name"]])
    sheet("Lịch sử xử lý", ["Thời gian", "Thao tác", "Tên gốc", "Lý trình", "Ngày chụp", "Làn", "Tên dự kiến"],
          event_rows, [23, 20, 28, 17, 15, 12, 34], "Giờ Việt Nam (UTC+7). Thông tin tại mỗi lần ghi nhận hoặc chỉnh sửa.", date_cols=(5,))
    book.active = 0
    target = Path(filename)
    fd, temp = tempfile.mkstemp(suffix=".xlsx", dir=target.parent)
    os.close(fd)
    try:
        book.save(temp)
        os.replace(temp, target)
    finally:
        book.close()
        if os.path.exists(temp):
            os.unlink(temp)
