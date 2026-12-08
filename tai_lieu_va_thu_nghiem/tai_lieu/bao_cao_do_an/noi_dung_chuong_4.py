"""Reuse the verified functional/data model, renumbered for chapter four."""
import re
from pathlib import Path


def build(r, model):
    model.BLOCKS.clear()
    model.DIAGRAMS.clear()
    model.build_functions()
    model.build_data()
    r.chapter(4, "Phân tích hệ thống")
    r.p("Hệ thống được phân tích theo hướng chức năng, từ mô tả bài toán và quy tắc nghiệp vụ đến BFD, các DFD và mô hình dữ liệu. Các mã chức năng 1–5 và 1.1–5.4 là mã nghiệp vụ trên sơ đồ; chúng không thay đổi theo số chương của báo cáo. Các mô hình được đối chiếu với mã nguồn hiện hành [2].")
    r.h(2, "4.1. Phân tích hệ thống về chức năng")
    context = ""
    data_started = False
    stores_added = False
    skip_code_intro = False
    for block in model.BLOCKS:
        kind = block[0]
        if kind == "heading":
            _, level, text = block
            if level == 1:
                if text.startswith("2."):
                    data_started = True
                    r.h(2, "4.2. Phân tích hệ thống về dữ liệu")
                continue
            if text.startswith("2.4."):
                skip_code_intro = True
                continue
            if text.startswith("2.6."):
                break
            if text.startswith("2.5."):
                skip_code_intro = False
                text = text.replace("2.5.", "2.4.", 1)
            if level == 2:
                text = re.sub(r"^1\.(\d+)\.", r"4.1.\1.", text) if not data_started else re.sub(r"^2\.(\d+)\.", r"4.2.\1.", text)
                level = 3
            else:
                text = re.sub(r"^1\.(\d+)\.(\d+)\.", r"4.1.\1.\2.", text) if not data_started else re.sub(r"^2\.(\d+)\.(\d+)\.", r"4.2.\1.\2.", text)
                level = 4
            context = re.sub(r"^[\d.]+\s*", "", text)
            r.h(level, text)
        elif skip_code_intro:
            continue
        elif kind == "text":
            text = block[1]
            if text.startswith("Phạm vi: phiên bản"):
                continue
            if text.startswith("Chức năng lá là") and not stores_added:
                r.p("Quy ước kho dữ liệu: D1–D6 là mã các nơi lưu dữ liệu trong DFD, không phải số thứ tự thao tác. Mã được dùng trong mô tả chức năng lá để chỉ nơi đọc hoặc ghi dữ liệu. D1–D5 là các kho dữ liệu nghiệp vụ trong SQLite; D6 chứa tệp ảnh trên máy.")
                r.table("Giải thích các kho dữ liệu D1–D6", ["Mã và tên kho", "Nội dung", "Nơi lưu thực tế"], [
                    ["D1 – Dự án", "Mã, tên và thời điểm tạo dự án.", "Bảng projects."],
                    ["D2 – Đợt khảo sát", "Dự án sở hữu, tên đợt, thời điểm và thiết lập làm việc.", "Bảng surveys, gồm settings."],
                    ["D3 – Thông tin ảnh", "Đường dẫn, tên gốc, lý trình, ngày, làn, tên dự kiến và kết quả OCR.", "Bảng images, gồm payload; không chứa nội dung tệp ảnh."],
                    ["D4 – Lịch sử xử lý", "Thời điểm, thao tác và thông tin ảnh ở từng lần ghi nhận/chỉnh sửa.", "Bảng events."],
                    ["D5 – Lịch sử xuất ảnh", "Lần xuất, chi tiết ảnh, tên yêu cầu, đường dẫn thực tế, trạng thái và lỗi.", "Hai bảng exports và export_items."],
                    ["D6 – Tệp ảnh trên máy", "Ảnh nguồn và các bản sao đã xuất.", "Thư mục nguồn và thư mục kết quả ngoài SQLite."]])
                r.p("Ví dụ: D3 lưu đường dẫn đến một ảnh cùng lý trình và tên dự kiến; D6 chứa tệp ảnh thực tế tại đường dẫn đó. Khi ảnh bị di chuyển, bản ghi D3 có thể vẫn tồn tại nhưng chức năng kiểm tra tệp sẽ không tìm thấy ảnh ở đường dẫn cũ.")
                stores_added = True
            if text.startswith(("Mục đích:", "Đầu vào:", "Xử lý:", "Đầu ra:")):
                names = {"D1": "kho Dự án (D1)", "D2": "kho Đợt khảo sát (D2)",
                         "D3": "kho Thông tin ảnh (D3)", "D4": "kho Lịch sử xử lý (D4)",
                         "D5": "kho Lịch sử xuất ảnh (D5)", "D6": "kho Tệp ảnh trên máy (D6)"}
                text = re.sub(r"\bD[1-6]\b", lambda m: names[m.group()], text)
                text = text.replace("Nếu không có lý trình hợp lệ", "Nếu để trống lý trình")
            if text.startswith("Sơ đồ mức đỉnh được trình bày"):
                text = "Sơ đồ mức đỉnh được trình bày theo các nhóm tiến trình để giảm mật độ đường nối. Các phần cùng thuộc một mức phân rã; mã tác nhân và kho lặp lại vẫn chỉ cùng đối tượng. Bảng luồng kèm theo cung cấp đầy đủ tên và nội dung dữ liệu."
            text = text.replace("Không cần chuyển sang phân tích hướng đối tượng chỉ vì chương trình có SQLite hoặc được viết bằng các lớp Python.", "")
            text = text.replace("không phải cứ có cơ sở dữ liệu thì một ứng dụng mới được gọi là hệ thống.", "các chức năng phối hợp qua dữ liệu nghiệp vụ được quản lý thống nhất.")
            r.p(text)
        elif kind == "table":
            headers, rows = block[1:]
            if headers == ["Mã", "Kho dữ liệu", "Lưu trữ thực tế"]:
                continue
            if "Điểm đối chiếu mã nguồn" in headers:
                headers, rows = headers[:2], [row[:2] for row in rows]
                title = "Các nhóm chức năng chính và kết quả"
            elif headers[0] == "Từ → Đến":
                title = "Các luồng dữ liệu – " + context
            elif headers[0] == "Luồng":
                title = "Dữ liệu vào và ra ở sơ đồ ngữ cảnh"
            elif headers[0] == "Thuộc tính":
                title = "Đặc tả thuộc tính – " + context
            else:
                title = {
                    "Thành phần": "Phạm vi và thành phần của bài toán", "Mã": "Quy tắc nghiệp vụ",
                    "Tiến trình cha": "Đối chiếu tiến trình cha và các tiến trình con", "Đại lượng": "Quy tắc tính số liệu đối chiếu",
                    "Thực thể": "Thực thể, thuộc tính và định danh", "Liên kết": "Bội số các liên kết thực thể",
                    "Khóa ngoại": "Ánh xạ khóa ngoại trong mô hình quan hệ", "Trường JSON": "Ánh xạ dữ liệu nghiệp vụ vào JSON",
                    "Yêu cầu": "Cơ chế bảo đảm ràng buộc dữ liệu", "Chức năng": "Quan hệ giữa chức năng và dữ liệu"
                }.get(headers[0], context)
            r.table(title, headers, rows)
        elif kind == "figure":
            _, name, caption, note, _, _, _ = block
            caption = re.sub(r"^Hình\s+[\d.]+[a-z]?\.\s*", "", caption)
            r.figure(model.ASSETS / (name + ".png"), caption, note)
