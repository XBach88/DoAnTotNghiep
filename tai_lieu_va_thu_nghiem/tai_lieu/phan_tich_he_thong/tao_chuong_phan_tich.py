"""Build a self-contained HTML chapter and an editable DOCX with embedded diagrams.

Only reads source code. The application's database is never opened or modified.
"""
import ast
import html
import io
import math
import sqlite3
import zipfile
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image, ImageDraw, ImageFont
from mo_ta_chuc_nang_la import description_blocks

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
ASSETS = OUT / "bieu_do"
ASSETS.mkdir(exist_ok=True)
FONT = "C:/Windows/Fonts/arial.ttf"
BOLD = "C:/Windows/Fonts/arialbd.ttf"
BLOCKS = []
DIAGRAMS = []
E = html.escape


def h(level, text):
    BLOCKS.append(("heading", level, text))


def p(text):
    BLOCKS.append(("text", text))


def table(headers, rows):
    BLOCKS.append(("table", headers, rows))


class Diagram:
    def __init__(self, name, width, height):
        self.name, self.width, self.height = name, width, height
        self.image = Image.new("RGB", (width * 2, height * 2), "white")
        self.draw = ImageDraw.Draw(self.image)
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">',
                    '<rect width="100%" height="100%" fill="white"/>']

    def line(self, points, arrow=False, color="#334155", width=2):
        self.draw.line([(int(x * 2), int(y * 2)) for x, y in points], fill=color, width=width * 2)
        self.svg.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in points)}" fill="none" stroke="{color}" stroke-width="{width}"/>')
        if arrow:
            x, y = points[-1]
            prev = next(pt for pt in reversed(points[:-1]) if pt != points[-1])
            angle = math.atan2(y - prev[1], x - prev[0])
            tri = [(x, y), (x - 12 * math.cos(angle - .45), y - 12 * math.sin(angle - .45)),
                   (x - 12 * math.cos(angle + .45), y - 12 * math.sin(angle + .45))]
            self.draw.polygon([(int(a * 2), int(b * 2)) for a, b in tri], fill=color)
            self.svg.append(f'<polygon points="{" ".join(f"{a},{b}" for a,b in tri)}" fill="{color}"/>')

    def text(self, x, y, text, size=26, bold=False, max_width=None, center=False, bg=False):
        font = ImageFont.truetype(BOLD if bold else FONT, size * 2)
        lines = []
        for paragraph in str(text).split("\n"):
            line = ""
            for word in paragraph.split(" "):
                candidate = (line + " " + word).strip()
                if max_width and line and self.draw.textlength(candidate, font=font) > max_width * 2:
                    lines.append(line)
                    line = word
                else:
                    line = candidate
            lines.append(line)
        for i, line in enumerate(lines):
            yy = y + i * (size + 7)
            length = self.draw.textlength(line, font=font) / 2
            xx = x - length / 2 if center else x
            if bg:
                self.draw.rectangle((xx * 2 - 3, yy * 2, (xx + length) * 2 + 3, (yy + size + 6) * 2), fill="white")
                self.svg.append(f'<rect x="{xx-2}" y="{yy}" width="{length+4}" height="{size+6}" fill="white"/>')
            self.draw.text((xx * 2, yy * 2), line, font=font, fill="#17202A", anchor="lt")
            self.svg.append(f'<text x="{xx}" y="{yy+size*.82}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{"bold" if bold else "normal"}">{E(line)}</text>')

    def box(self, x, y, w, height, text, kind="process", size=26):
        fill = "#EFF6FF" if kind == "process" else "#F8FAFC" if kind == "store" else "#FFFFFF"
        radius = 16 if kind == "process" else 0
        if kind == "store":
            for pts in ([(x, y), (x + w, y)], [(x, y + height), (x + w, y + height)], [(x, y), (x, y + height)]):
                self.line(pts)
        else:
            self.draw.rounded_rectangle((x * 2, y * 2, (x + w) * 2, (y + height) * 2), radius=radius * 2,
                                        fill=fill, outline="#334155", width=4)
            self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="{radius}" fill="{fill}" stroke="#334155" stroke-width="2"/>')
        font = ImageFont.truetype(FONT, size * 2)
        count = 0
        for line in text.split("\n"):
            n, current = 1, ""
            for word in line.split():
                test = (current + " " + word).strip()
                if current and self.draw.textlength(test, font=font) > (w - 24) * 2:
                    n += 1
                    current = word
                else:
                    current = test
            count += n
        self.text(x + w / 2, y + (height - count * (size + 7)) / 2 + 4, text, size=size,
                  max_width=w - 24, center=True)

    def save(self):
        self.svg.append("</svg>")
        svg = "\n".join(self.svg)
        (ASSETS / f"{self.name}.svg").write_text(svg, encoding="utf-8")
        self.image.save(ASSETS / f"{self.name}.png")
        DIAGRAMS.append(self.name)
        return svg


def figure(diagram, caption, note=""):
    svg = diagram.save()
    BLOCKS.append(("figure", diagram.name, caption, note, svg, diagram.width, diagram.height))


STORES = {"D1": "Dự án", "D2": "Đợt khảo sát", "D3": "Thông tin ảnh", "D4": "Lịch sử xử lý",
          "D5": "Lịch sử xuất ảnh", "D6": "Tệp ảnh trên máy"}
GROUPS = {
    "1": ("Quản lý dự án và đợt khảo sát", {
        "1.1": "Tạo dự án", "1.2": "Tạo đợt khảo sát", "1.3": "Mở dự án và đợt khảo sát"}),
    "2": ("Nhận dạng và cập nhật thông tin ảnh", {
        "2.1": "Tiếp nhận ảnh mới", "2.2": "Nhận dạng và trích xuất", "2.3": "Hiệu chỉnh và tạo tên", "2.4": "Lưu thông tin ảnh"}),
    "3": ("Xuất ảnh theo tên mới", {
        "3.1": "Tiếp nhận yêu cầu xuất", "3.2": "Ghi nhận lần xuất", "3.3": "Sao chép và đặt tên", "3.4": "Cập nhật kết quả xuất"}),
    "4": ("Tra cứu lịch sử", {
        "4.1": "Tiếp nhận yêu cầu tra cứu", "4.2": "Đọc dữ liệu lịch sử", "4.3": "Hiển thị lịch sử"}),
    "5": ("Đối chiếu và lập báo cáo", {
        "5.1": "Xác định phạm vi báo cáo", "5.2": "Tổng hợp dữ liệu", "5.3": "Đối chiếu hai đợt", "5.4": "Xuất báo cáo Excel"}),
}

# Boundary flows have the same data names at all levels. Internal flows connect child processes.
FLOWS = {
"1": [
 ("U", "1.1", "Tên dự án mới"), ("1.1", "D1", "Bản ghi dự án mới"), ("1.1", "U", "Kết quả tạo dự án"),
 ("U", "1.2", "Mã dự án và tên đợt mới"), ("D1", "1.2", "Danh mục dự án"),
 ("D2", "1.2", "Danh mục đợt của dự án"), ("1.2", "D2", "Bản ghi đợt mới"), ("1.2", "U", "Kết quả tạo đợt"),
 ("U", "1.3", "Mã dự án và mã đợt cần mở"), ("D1", "1.3", "Thông tin dự án đã chọn"),
 ("D2", "1.3", "Thông tin đợt và thiết lập đã lưu"), ("D3", "1.3", "Danh sách ảnh đã lưu của đợt"),
 ("1.3", "U", "Thông tin đợt đang mở và bảng ảnh đã lưu")],
"2": [
 ("U", "2.1", "Thư mục ảnh nguồn và yêu cầu quét"), ("D3", "2.1", "Đường dẫn ảnh đã ghi nhận trong đợt"),
 ("D6", "2.1", "Nội dung ảnh nguồn và EXIF"), ("2.1", "U", "Thông báo tiếp nhận ảnh hoặc lỗi"),
 ("2.1", "2.2", "Tập ảnh mới cần nhận dạng"), ("2.2", "2.3", "Văn bản OCR, lý trình, ngày, làn và cảnh báo"),
 ("U", "2.3", "Thông tin hiệu chỉnh và tùy chọn tên file"), ("D2", "2.3", "Thiết lập đặt tên của đợt"),
 ("2.3", "U", "Kết quả nhận dạng và tên ảnh dự kiến"), ("2.3", "2.4", "Thông tin ảnh hiện hành và thiết lập"),
 ("D3", "2.4", "Thông tin ảnh đã lưu để kiểm tra thay đổi"), ("2.4", "D3", "Thông tin ảnh mới hoặc đã hiệu chỉnh"),
 ("2.4", "D4", "Sự kiện ghi nhận hoặc chỉnh sửa ảnh"), ("2.4", "D2", "Thiết lập làm việc của đợt"),
 ("2.4", "U", "Kết quả lưu thông tin")],
"3": [
 ("U", "3.1", "Yêu cầu xuất, thư mục đích và xác nhận"), ("D3", "3.1", "Thông tin ảnh và tên dự kiến đã lưu"),
 ("3.1", "U", "Thông báo điều kiện xuất chưa hợp lệ"), ("3.1", "3.2", "Danh sách ảnh đủ điều kiện và nơi lưu"),
 ("3.2", "D5", "Lần xuất, chi tiết và bản chụp dữ liệu ban đầu"),
 ("3.2", "3.3", "Danh sách ảnh chờ xuất và mã chi tiết xuất"), ("D6", "3.3", "Ảnh nguồn và tên file đã tồn tại ở đích"),
 ("3.3", "D6", "Bản sao ảnh với tên thực tế"), ("3.3", "3.4", "Kết quả sao chép từng ảnh"),
 ("3.4", "D5", "Trạng thái xuất, đường dẫn thực tế và lỗi"), ("3.4", "U", "Tổng kết xuất ảnh và thư mục kết quả")],
"4": [
 ("U", "4.1", "Mã đợt và yêu cầu xem lịch sử"), ("4.1", "4.2", "Phạm vi tra cứu lịch sử"),
 ("D4", "4.2", "Sự kiện xử lý ảnh trong đợt"), ("D5", "4.2", "Các lần xuất và kết quả từng ảnh"),
 ("4.2", "4.3", "Dữ liệu lịch sử theo đợt"), ("4.3", "U", "Bảng lịch sử xử lý và lịch sử xuất")],
"5": [
 ("U", "5.1", "Đợt hiện tại, đợt tham chiếu tùy chọn và nơi lưu Excel"), ("D1", "5.1", "Thông tin dự án lập báo cáo"),
 ("D2", "5.1", "Thông tin các đợt và dự án tương ứng"), ("5.1", "U", "Thông báo phạm vi báo cáo không hợp lệ"),
 ("5.1", "5.2", "Phạm vi báo cáo hợp lệ"), ("D3", "5.2", "Thông tin ảnh của các đợt được chọn"),
 ("D4", "5.2", "Lịch sử xử lý của đợt hiện tại"), ("D5", "5.2", "Lịch sử xuất và đường dẫn bản sao"),
 ("D6", "5.2", "Tình trạng tồn tại của file ảnh"), ("5.2", "5.3", "Tập ảnh, lịch sử, tình trạng file và nơi lưu"),
 ("5.3", "5.4", "Số liệu thống kê, kết quả đối chiếu nếu có và nơi lưu Excel"), ("5.4", "U", "File báo cáo Excel và kết quả xuất báo cáo")],
}


def boundary(group):
    result = []
    for src, dst, label in FLOWS[group]:
        if src in ("U", *STORES) or dst in ("U", *STORES):
            result.append((group if src.startswith(group + ".") else src,
                           group if dst.startswith(group + ".") else dst, label))
    return result


TOP_FLOW_NAMES = {
    ("U", "1"): "Thông tin dự án, đợt;\nyêu cầu tạo / mở",
    ("1", "U"): "Kết quả tạo / mở;\nbảng ảnh đã lưu",
    ("D1", "1"): "Danh mục và\nthông tin dự án",
    ("1", "D1"): "Dự án mới",
    ("D2", "1"): "Danh mục đợt và\nthiết lập đã lưu",
    ("1", "D2"): "Đợt khảo sát mới",
    ("D3", "1"): "Ảnh đã lưu của đợt",
    ("U", "2"): "Thư mục, yêu cầu quét;\nhiệu chỉnh, tùy chọn tên",
    ("2", "U"): "Kết quả OCR, tên dự kiến;\nphản hồi tiếp nhận / lưu",
    ("D2", "2"): "Thiết lập tên của đợt",
    ("2", "D2"): "Thiết lập làm việc",
    ("D3", "2"): "Đường dẫn và\nthông tin ảnh đã lưu",
    ("2", "D3"): "Thông tin ảnh cập nhật",
    ("2", "D4"): "Sự kiện ghi nhận / sửa",
    ("D6", "2"): "Nội dung ảnh và EXIF",
    ("U", "3"): "Yêu cầu, xác nhận xuất;\nthư mục đích",
    ("3", "U"): "Thông báo xuất ảnh;\nthư mục kết quả",
    ("D3", "3"): "Thông tin ảnh,\ntên dự kiến",
    ("3", "D5"): "Lần xuất, bản chụp dữ liệu\nvà kết quả từng ảnh",
    ("D6", "3"): "Ảnh nguồn;\ntên đã có ở đích",
    ("3", "D6"): "Ảnh sao chép,\ntên thực tế",
    ("U", "4"): "Mã đợt;\nyêu cầu xem lịch sử",
    ("4", "U"): "Bảng lịch sử\nxử lý và xuất",
    ("D4", "4"): "Sự kiện xử lý ảnh",
    ("D5", "4"): "Các lần xuất,\nkết quả từng ảnh",
    ("U", "5"): "Đợt hiện tại / tham chiếu;\nnơi lưu Excel",
    ("5", "U"): "Báo cáo Excel;\nkết quả / lỗi báo cáo",
    ("D1", "5"): "Thông tin dự án",
    ("D2", "5"): "Các đợt và\ndự án tương ứng",
    ("D3", "5"): "Thông tin ảnh\ncủa các đợt",
    ("D4", "5"): "Lịch sử xử lý\nđợt hiện tại",
    ("D5", "5"): "Lịch sử xuất;\nđường dẫn bản sao",
    ("D6", "5"): "Tình trạng file ảnh",
}


def wrap_flow(text, width, size=28):
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    font = ImageFont.truetype(FONT, size * 2)
    lines = []
    for paragraph in text.split("\n"):
        line = ""
        for word in paragraph.split():
            candidate = (line + " " + word).strip()
            if line and probe.textlength(candidate, font=font) > width * 2:
                lines.append(line)
                line = word
            else:
                line = candidate
        lines.append(line)
    return "\n".join(lines)


def draw_named_dfd(name, processes, named_flows):
    """Reserve a separate label area for every directed data flow."""
    plans = {}
    for pid in processes:
        stores = sorted({s if t == pid else t for s, t, _, _ in named_flows if pid in (s, t)} & STORES.keys())
        groups = []
        for key in stores:
            entries = []
            for src, dst, short, full in named_flows:
                if (src, dst) in ((key, pid), (pid, key)):
                    label = wrap_flow(short, 355)
                    entries.append((src, dst, label, max(92, len(label.splitlines()) * 35 + 28)))
            groups.append((key, entries, sum(e[3] for e in entries) + 20))
        plans[pid] = (groups, max(450, sum(g[2] for g in groups) + 80))
    diagram = Diagram(name, 1600, sum(plan[1] for plan in plans.values()) + 80)
    centers, labels = {}, []
    top = 40
    for pid, title in processes.items():
        groups, height = plans[pid]
        cy = top + height / 2
        centers[pid] = cy
        diagram.box(570, cy - 90, 280, 180, f"{pid}\n{title}", size=27)
        user_flows = [f for f in named_flows if (f[0], f[1]) in (("U", pid), (pid, "U"))]
        if user_flows:
            diagram.box(15, cy - 55, 190, 110, "U\nNgười sử dụng", kind="actor", size=26)
            for src, dst, short, _ in user_flows:
                incoming = src == "U"
                yy, port = (cy - 70, cy - 28) if incoming else (cy + 105, cy + 28)
                points = [(205, port), (235, yy), (540, yy), (570, port)]
                diagram.line(points if incoming else list(reversed(points)), arrow=True)
                label = wrap_flow(short, 295, 26)
                labels.append((388, yy - len(label.splitlines()) * 33 - 8, label, 26))
        cursor = cy - sum(g[2] for g in groups) / 2
        count = sum(len(entries) for _, entries, _ in groups)
        edge_index = 0
        for key, entries, group_height in groups:
            sy = cursor + group_height / 2
            diagram.box(1330, sy - 40, 250, 80, f"{key}\n{STORES[key]}", kind="store", size=26)
            slot_top = cursor
            for index, (src, dst, label, slot_height) in enumerate(entries):
                yy = slot_top + slot_height - 12
                py = cy + (edge_index - (count - 1) / 2) * 18
                store_port = sy + (index - (len(entries) - 1) / 2) * 36
                points = [(850, py), (915, yy), (1285, yy), (1330, store_port)]
                diagram.line(list(reversed(points)) if src == key else points, arrow=True)
                labels.append((1100, yy - len(label.splitlines()) * 35 - 5, label, 28))
                edge_index += 1
                slot_top += slot_height
            cursor += group_height
        top += height
    for src, dst, short, _ in named_flows:
        if src in processes and dst in processes:
            a, b = centers[src], centers[dst]
            diagram.line([(710, a + 90), (710, b - 90)], arrow=True)
            label = wrap_flow(short, 350, 27)
            labels.append((710, (a + b) / 2 - len(label.splitlines()) * 34 / 2, label, 27))
    # Draw text after the routes so no later line can strike through a flow name.
    for x, y, label, size in labels:
        diagram.text(x, y, label, size=size, center=True, bg=True)
    return diagram


def dfd(name, processes, flows, caption):
    grouped = defaultdict(list)
    for src, dst, label in flows:
        grouped[(src, dst)].append(label)
    named = []
    for (src, dst), labels in grouped.items():
        full = "; ".join(labels)
        short = TOP_FLOW_NAMES[(src, dst)] if len(processes) == 5 else full
        named.append((src, dst, short, full))
    note = "Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho."
    if len(processes) == 5:
        # Keep a full-size overview as a separate editable SVG/PNG, and two readable views in Word.
        draw_named_dfd(name, processes, named).save()
        p("Sơ đồ mức đỉnh được trình bày thành hai phần a–b để đọc được tên luồng khi in. Hai phần cùng thuộc một mức phân rã; các kho cùng mã là các kho dùng chung.")
        for suffix, ids in (("a", ("1", "2", "3")), ("b", ("4", "5"))):
            subset = {pid: processes[pid] for pid in ids}
            edges = [f for f in named if f[0] in subset or f[1] in subset]
            figure(draw_named_dfd(name + "_" + suffix, subset, edges),
                   f"Hình 1.3{suffix}. DFD mức đỉnh — chức năng {', '.join(ids)}", note)
            table(["Từ → Đến", "Tên luồng trên hình", "Nội dung chi tiết"],
                  [[f"{src} → {dst}", short.replace("\n", " "), full] for src, dst, short, full in edges])
    else:
        figure(draw_named_dfd(name, processes, named), caption, note)
        table(["Từ → Đến", "Tên luồng dữ liệu"], [[f"{src} → {dst}", full] for src, dst, _, full in named])
    return named


def build_functions():
    h(1, "PHÂN TÍCH HỆ THỐNG CHAINAGETAG THEO HƯỚNG CHỨC NĂNG")
    p("Phạm vi: phiên bản ứng dụng desktop hiện có, sau khi bổ sung quản lý dự án, đợt khảo sát, SQLite và báo cáo Excel. Tài liệu mô tả chức năng đã triển khai, không giả định các chức năng chưa có.")
    h(1, "1. PHÂN TÍCH HỆ THỐNG VỀ CHỨC NĂNG")
    h(2, "1.1. Bài toán và phương pháp tiếp cận")
    p("ChainageTag có thể được xem là một hệ thống thông tin quy mô nhỏ hỗ trợ quản lý ảnh hiện trường: người sử dụng cung cấp dữ liệu, chương trình thực hiện các quy trình xử lý, dữ liệu được lưu trữ và kết quả được cung cấp dưới dạng ảnh đã đặt tên, lịch sử và báo cáo. Việc bổ sung cơ sở dữ liệu làm rõ khả năng lưu trữ lâu dài; không phải cứ có cơ sở dữ liệu thì một ứng dụng mới được gọi là hệ thống.")
    p("Phân tích theo hướng chức năng vẫn phù hợp. Hệ thống được phân rã từ chức năng tổng quát thành các chức năng con, sau đó mô tả dữ liệu đi vào, đi ra và các kho dữ liệu mà từng chức năng sử dụng. Mô hình dữ liệu được xây dựng để phục vụ các chức năng đó. Không cần chuyển sang phân tích hướng đối tượng chỉ vì chương trình có SQLite hoặc được viết bằng các lớp Python.")
    p("Bài toán đặt ra là giảm thao tác đặt tên ảnh thủ công, tổ chức ảnh theo dự án và đợt khảo sát, lưu dấu vết xử lý và hỗ trợ kiểm tra số lượng ảnh giữa các đợt. Đối chiếu theo lý trình và mã làn chỉ phát hiện chênh lệch số lượng hoặc file không còn tìm thấy; chưa đánh giá đủ góc chụp, chất lượng hay nội dung ảnh.")
    table(["Thành phần", "Phạm vi thực hiện"], [
        ["Người sử dụng", "Cán bộ/nhân viên xử lý ảnh hiện trường, trực tiếp tạo dự án, chọn đợt, quét ảnh, hiệu chỉnh và xuất kết quả."],
        ["Môi trường", "Ứng dụng desktop Python; dữ liệu nghiệp vụ lưu trong SQLite; ảnh nguồn và ảnh kết quả lưu trong thư mục trên máy."],
        ["Đầu vào", "Tên dự án, tên đợt, thư mục ảnh JPG/JPEG/PNG, thông tin hiệu chỉnh, thiết lập tên file và yêu cầu báo cáo."],
        ["Đầu ra", "Kết quả OCR, tên dự kiến, bản sao ảnh theo tên mới, lịch sử xử lý/xuất và báo cáo .xlsx."],
        ["Giới hạn hiện tại", "Chưa có tài khoản/phân quyền, đồng bộ nhiều máy, sửa/xóa dự án trên giao diện, phát hiện ảnh trùng nội dung hay quản lý danh mục góc chụp bắt buộc."]])
    h(2, "1.2. Yêu cầu và quy tắc nghiệp vụ")
    table(["Mã", "Quy tắc"], [
        ["R01", "Một dự án có nhiều đợt khảo sát. Tên đợt không trùng trong cùng dự án; dự án được nhận diện bằng mã, không chỉ bằng tên."],
        ["R02", "Phải mở một đợt trước khi tiếp nhận ảnh. Cùng đường dẫn nguồn trong cùng đợt chỉ ghi nhận một ảnh; quét bổ sung bỏ qua đường dẫn đã có."],
        ["R03", "OCR hỗ trợ lý trình, ngày và làn. Ngày EXIF được ưu tiên khi có; người dùng được sửa lý trình, ngày, làn và tên dự kiến."],
        ["R04", "Khi tạo tên tự động, lý trình là thành phần bắt buộc; ngày và làn có thể bật/tắt. Có 6 thứ tự sắp xếp ba thành phần. Hiện việc xuất chọn các dòng có tên dự kiến không rỗng, chưa có bộ kiểm tra nghiệp vụ toàn diện cho tên do người dùng nhập."],
        ["R05", "Xuất ảnh bằng sao chép, giữ nguyên file gốc. Nếu tên đích tồn tại thì thêm hậu tố _2, _3...; lịch sử lưu đường dẫn đã xuất thực tế."],
        ["R06", "Thông tin ảnh được tự lưu và có nút lưu thủ công. Chỉ ghi sự kiện mới khi dữ liệu lưu có thay đổi; lịch sử giữ bản chụp thông tin ở thời điểm xử lý/xuất."],
        ["R07", "Đối chiếu hai đợt khác nhau trong cùng dự án theo lý trình đã chuẩn hóa và mã làn. Ảnh thiếu/sai thông tin khóa đối chiếu được thống kê riêng."],
        ["R08", "Một ảnh được coi là còn file nếu tìm thấy file nguồn hoặc ít nhất một bản xuất thành công. Xuất lại một ảnh không làm tăng số ảnh của đợt."],
        ["R09", "Báo cáo có thể xuất không cần đợt tham chiếu. Kết quả đối chiếu và báo cáo được tính khi yêu cầu, chưa lưu thành các bảng riêng."]])
    h(2, "1.3. Biểu đồ phân cấp chức năng")
    p("Biểu đồ phân cấp thể hiện quan hệ chức năng cha–con, không mô tả thứ tự thời gian hay luồng dữ liệu. Các số 1–5 tiếp tục được sử dụng làm mã tiến trình trong DFD.")
    d = Diagram("01_phan_cap_chuc_nang", 1500, 1660)
    d.box(20, 680, 260, 210, "ChainageTag\nQuản lý và xử lý\nảnh hiện trường", size=28)
    for i, (pid, (title, children)) in enumerate(GROUPS.items()):
        cy = 170 + i * 310
        d.line([(280, 785), (330, 785), (330, cy), (400, cy)])
        d.box(400, cy - 65, 380, 130, f"{pid}. {title}", size=28)
        for j, (cid, label) in enumerate(children.items()):
            yy = cy - (len(children) - 1) * 37 + j * 74
            d.line([(780, cy), (830, cy), (830, yy), (900, yy)])
            d.box(900, yy - 30, 570, 60, f"{cid}. {label}", kind="entity", size=27)
    figure(d, "Hình 1.1. Biểu đồ phân cấp chức năng (BFD)")
    table(["Chức năng", "Kết quả chính", "Điểm đối chiếu mã nguồn"], [
        ["1. Quản lý dự án và đợt", "Danh mục và đợt đang làm việc", "project_ui.py: _project_picker, _load_survey; ProjectStore.create_project/create_survey"],
        ["2. Nhận dạng và cập nhật", "Thông tin ảnh, tên dự kiến và sự kiện xử lý", "main.py: _start_scan, _scan_worker, _compute_name; ocr_engine.py: extract_all; _save_project_data"],
        ["3. Xuất ảnh", "Ảnh sao chép và lịch sử xuất", "main.py: _rename_all; file_renamer.py: copy_to_folder; begin_export/finish_item"],
        ["4. Tra cứu lịch sử", "Bảng lịch sử theo đợt", "project_ui.py: _show_history; ProjectStore.events/history"],
        ["5. Đối chiếu và báo cáo", "Báo cáo Excel; chênh lệch số lượng", "project_ui.py: _report_dialog; ProjectStore.inventory/compare; excel_report.py: export_report"]])
    BLOCKS.extend(description_blocks(GROUPS))
    h(2, "1.4. Biểu đồ luồng dữ liệu các mức")
    p("Quy ước trong chương: sơ đồ ngữ cảnh là sơ đồ toàn hệ thống (có tài liệu gọi là DFD mức 0); DFD mức 1 phân rã thành 5 tiến trình chính; DFD mức 2 phân rã từng tiến trình chính. Khi ghép vào báo cáo dùng quy ước mức khác, chỉ đổi tên mức một cách thống nhất, không thay đổi nội dung luồng.")
    p("Ký hiệu: hình chữ nhật là tác nhân ngoài; hình bo góc là tiến trình; hai đường ngang có cạnh trái là kho dữ liệu; mũi tên có hướng là luồng dữ liệu. Mỗi mũi tên ghi tên dữ liệu trực tiếp; luồng tổng hợp ở mức đỉnh có tên ngắn trên hình và nội dung đầy đủ trong bảng kèm theo. Trong chương, mức 1 tương ứng mức đỉnh và mức 2 tương ứng mức dưới đỉnh. DFD thể hiện dữ liệu, không phải lưu đồ điều kiện hay chuỗi thao tác trên giao diện.")
    table(["Mã", "Kho dữ liệu", "Lưu trữ thực tế"], [[key, label, value] for (key, label), value in zip(STORES.items(),
        ["projects", "surveys (gồm settings)", "images (gồm payload)", "events", "exports và export_items", "Thư mục ảnh nguồn và bản sao đã xuất; không lưu nội dung ảnh trong SQLite"])])
    p("D6 là kho tệp thuộc phạm vi tài nguyên mà ứng dụng sử dụng. Ảnh nguồn đã có trên máy trước khi chạy chương trình; tiếp nhận ảnh không có nghĩa là ứng dụng sao chép ảnh nguồn vào SQLite. Từ điển viết tắt làn trong abbreviations.json được coi là quy tắc cấu hình của OCR, không phải thực thể nghiệp vụ mới. File Excel là đầu ra giao cho người dùng, chưa phải một kho lịch sử báo cáo của hệ thống.")
    h(3, "1.4.1. Sơ đồ ngữ cảnh")
    d = Diagram("02_dfd_ngu_canh", 1400, 600)
    d.box(40, 220, 290, 150, "U\nNgười sử dụng", kind="actor", size=30)
    d.box(900, 180, 450, 240, "0\nHệ thống ChainageTag\nQuản lý và xử lý ảnh hiện trường", size=30)
    d.line([(330, 250), (900, 250)], arrow=True)
    d.text(600, 200, "C1. Dữ liệu và yêu cầu", size=28, center=True, bg=True)
    d.line([(900, 340), (330, 340)], arrow=True)
    d.text(600, 365, "C2. Kết quả xử lý", size=28, center=True, bg=True)
    figure(d, "Hình 1.2. DFD ngữ cảnh", "OCR, SQLite và xuất Excel đều là thành phần bên trong; không vẽ chúng thành tác nhân ngoài.")
    all_boundary = [flow for key in GROUPS for flow in boundary(key)]
    table(["Luồng", "Nội dung"], [["C1. Người sử dụng → Hệ thống", "; ".join(label for src, dst, label in all_boundary if src == "U")],
        ["C2. Hệ thống → Người sử dụng", "; ".join(label for src, dst, label in all_boundary if dst == "U")]])
    h(3, "1.4.2. DFD mức 1")
    p("Các tiến trình trao đổi dữ liệu qua các kho dùng chung. Mã đợt đang chọn là một phần ngữ cảnh của yêu cầu nghiệp vụ; không xem việc bấm nút hay đổi cửa sổ là một luồng dữ liệu độc lập.")
    dfd("03_dfd_muc_1", {key: value[0] for key, value in GROUPS.items()}, all_boundary, "Hình 1.3. DFD mức 1 — toàn bộ các chức năng chính")
    descriptions = {
        "1": "Các thao tác tạo dự án, tạo đợt và mở đợt là các yêu cầu độc lập. Khi mở đợt, hệ thống nạp lại cấu hình và ảnh đã lưu; chưa có chức năng sửa/xóa dự án, đợt trên giao diện.",
        "2": "Ảnh đã ghi nhận theo đường dẫn trong đợt được bỏ qua khi quét bổ sung. OCR sinh dữ liệu ban đầu; người dùng có thể sửa nhiều lần. Sơ đồ biểu diễn phép biến đổi dữ liệu, không yêu cầu người dùng phải sửa rồi mới được lưu: kết quả OCR cũng được lưu ngay sau mỗi ảnh.",
        "3": "Trước khi sao chép, hệ thống lưu ảnh hiện hành và ghi chi tiết xuất với trạng thái Chưa xác nhận. Sau từng ảnh, trạng thái được cập nhật thành Thành công hoặc Thất bại. Nếu bị gián đoạn giữa sao chép và cập nhật, trạng thái chưa xác nhận vẫn có thể tồn tại.",
        "4": "Người dùng xem hai nhóm lịch sử của đợt đang mở: sự kiện ghi nhận/chỉnh sửa và các lần xuất ảnh. Giao diện hiện tại chưa có bộ lọc lịch sử theo khoảng ngày hay theo người dùng.",
        "5": "Nếu có tham chiếu, hai đợt phải khác nhau và cùng dự án. Không có tham chiếu thì vẫn tổng hợp và xuất báo cáo, chỉ bỏ phần đối chiếu. Kho D6 chỉ cung cấp tình trạng file tại thời điểm báo cáo; không đánh giá nội dung ảnh."}
    for i, (key, (title, children)) in enumerate(GROUPS.items(), 4):
        h(3, f"1.4.{i-1}. DFD mức 2 — chức năng {key}: {title}")
        p(descriptions[key])
        dfd(f"0{i}_dfd_muc_2_{key}", children, FLOWS[key], f"Hình 1.{i}. DFD mức 2 của chức năng {key}")
    h(3, "1.4.8. Kiểm tra cân bằng giữa các mức")
    p("Các luồng C1/C2 của sơ đồ ngữ cảnh là hợp của các luồng vào/ra người sử dụng ở mức 1. Với mỗi tiến trình mức 1, thay mã tiến trình con ở mức 2 bằng mã tiến trình cha sẽ thu được đúng các luồng qua ranh giới của tiến trình cha. Các luồng chỉ nối hai tiến trình con là nội bộ và không xuất hiện ở mức trên.")
    table(["Tiến trình cha", "Các tiến trình con", "Kho liên quan"], [[key + ". " + title, ", ".join(children),
          ", ".join(sorted({n for src, dst, _ in FLOWS[key] for n in (src, dst) if n in STORES}))]
          for key, (title, children) in GROUPS.items()])
    h(2, "1.5. Đặc tả ngắn chức năng đối chiếu")
    p("Khóa đối chiếu là (lý trình theo mét, mã làn). Ví dụ KM045 + 500 và km45+500 được chuẩn hóa về cùng lý trình 45.500 m; mã làn được bỏ khoảng trắng và chuyển chữ hoa. Các cách gọi làn khác nghĩa hoặc khác mã chưa được tự suy luận là tương đương. Ngày chụp và thứ tự thành phần trong tên file không thuộc khóa đối chiếu.")
    table(["Đại lượng", "Cách tính tại từng lý trình + làn"], [
        ["N_trước", "Số ảnh ghi nhận ở đợt tham chiếu."], ["N_nay", "Số ảnh ghi nhận ở đợt hiện tại."],
        ["C_nay", "Số ảnh hiện tại còn tìm thấy file nguồn hoặc bản xuất."],
        ["Ảnh cần bổ sung", "max(0, N_trước − N_nay)."], ["Ảnh hiện tại mất file", "N_nay − C_nay."],
        ["Nhận xét số lượng", "Vị trí mới / Chưa có ảnh đợt này / Ít ảnh hơn / Nhiều ảnh hơn / Bằng số lượng."],
        ["Danh sách cần bổ sung", "Các vị trí có ảnh cần bổ sung hoặc có ảnh đợt hiện tại mất file."]])
    p("Ví dụ: đợt trước có 3 ảnh, đợt này ghi nhận 2 ảnh nhưng chỉ tìm thấy file của 1 ảnh tại km45+500–L1TT. Báo cáo ghi cần bổ sung 1 ảnh và cần tìm lại file cho 1 ảnh đã ghi nhận. Đây là hai vấn đề khác nhau. Bằng số lượng chưa chứng minh đã chụp đủ nội dung bắt buộc.")


FIELD_NOTES = {
"projects": {"id":"Mã dự án", "name":"Tên dự án; có thể trùng giữa các mã dự án", "created_at":"Thời điểm tạo (UTC)"},
"surveys": {"id":"Mã đợt", "project_id":"Dự án sở hữu", "name":"Tên đợt trong dự án", "created_at":"Thời điểm tạo (UTC)", "settings":"Chuỗi JSON thiết lập làm việc; mặc định {}"},
"images": {"id":"Mã ảnh trong cơ sở dữ liệu", "survey_id":"Đợt sở hữu", "source_path":"Đường dẫn tuyệt đối được chuẩn hóa bằng normcase/abspath", "payload":"Chuỗi JSON thông tin ảnh hiện hành", "updated_at":"Thời điểm lưu thay đổi gần nhất (UTC)"},
"events": {"id":"Mã sự kiện", "image_id":"Ảnh được ghi nhận/chỉnh sửa", "occurred_at":"Thời điểm sự kiện (UTC)", "action":"Tên thao tác", "snapshot":"Chuỗi JSON bản chụp thông tin ảnh ở thời điểm sự kiện"},
"exports": {"id":"Mã lần xuất ảnh", "survey_id":"Đợt được xuất", "created_at":"Thời điểm bắt đầu lần xuất (UTC)", "destination":"Thư mục đích"},
"export_items": {"id":"Mã chi tiết xuất", "export_id":"Lần xuất tương ứng", "image_id":"Ảnh được xuất", "snapshot":"Chuỗi JSON thông tin ảnh tại lúc bắt đầu xuất", "requested_name":"Tên người dùng yêu cầu", "actual_path":"Đường dẫn thực tế khi thành công; có thể NULL", "status":"Chưa xác nhận / Thành công / Thất bại (quy tắc ứng dụng)", "error":"Thông tin lỗi khi thất bại; có thể NULL", "updated_at":"Thời điểm cập nhật chi tiết xuất (UTC)"},
}


def schema_source():
    tree = ast.parse((ROOT / "project_store.py").read_text(encoding="utf-8"))
    return next(node.args[0].value for node in ast.walk(tree) if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute) and node.func.attr == "executescript"
                and isinstance(node.args[0], ast.Constant))


def entity_diagram(name, conceptual, db):
    d = Diagram(name, 1400, 1360)
    names = {"projects":"DỰ ÁN", "surveys":"ĐỢT KHẢO SÁT", "images":"ẢNH KHẢO SÁT", "events":"SỰ KIỆN XỬ LÝ", "exports":"LẦN XUẤT ẢNH", "export_items":"CHI TIẾT XUẤT"}
    positions = {"projects": (40, 40), "surveys": (840, 40), "images": (40, 490), "exports": (840, 490),
                 "events": (40, 940), "export_items": (840, 940)}
    attributes = {
        "projects":"Mã dự án, tên, ngày tạo",
        "surveys":"Mã đợt, tên đợt, ngày tạo\nThiết lập làm việc",
        "images":"Mã ảnh, đường dẫn, tên gốc\nLý trình, ngày, làn, tên dự kiến\nKết quả OCR, ngày cập nhật",
        "events":"Mã sự kiện, thời điểm\nThao tác, thông tin tại lúc xử lý",
        "exports":"Mã lần xuất, thời điểm\nThư mục đích",
        "export_items":"Mã chi tiết, tên yêu cầu\nĐường dẫn thực tế, trạng thái\nLỗi, thông tin tại lúc xuất"}
    for key, (x, y) in positions.items():
        if conceptual:
            text = names[key] + "\n" + attributes[key]
        else:
            cols = db.execute(f"PRAGMA table_info({key})").fetchall()
            fks = {r[3] for r in db.execute(f"PRAGMA foreign_key_list({key})")}
            text = key + "\n" + "\n".join(r[1] + (" [PK]" if r[5] else " [FK]" if r[1] in fks else "") for r in cols)
        height = 360 if key == "export_items" and not conceptual else 290
        d.box(x, y, 520, height, text, kind="entity", size=25 if not conceptual else 28)
    links = [
        ("projects", "surveys", [(560,185),(840,185)], "project_id"),
        ("surveys", "images", [(840,260),(700,380),(300,380),(300,490)], "survey_id"),
        ("surveys", "exports", [(1100,330),(1100,490)], "survey_id"),
        ("images", "events", [(300,780),(300,940)], "image_id"),
        ("exports", "export_items", [(1100,780),(1100,940)], "export_id"),
        ("images", "export_items", [(560,700),(700,850),(840,1030)], "image_id")]
    for parent, child, points, fk in links:
        if conceptual:
            d.line(points)
            a, b = points[0], points[-1]
            vertical = points[1][0] == a[0]
            d.text(a[0]+10, a[1]+8 if vertical else a[1]-34, "1", size=26, bg=True)
            d.text(b[0]-75, b[1]-35, "0..N", size=26, bg=True)
        else:
            d.line(list(reversed(points)), arrow=True)
            middle = ((points[0][0]+points[1][0])/2, (points[0][1]+points[1][1])/2) if len(points) == 2 else points[len(points)//2]
            d.text(middle[0]+12, middle[1]-35, fk, size=25, bg=True)
    return d


def build_data():
    sql = schema_source()
    db = sqlite3.connect(":memory:")
    db.executescript(sql)
    h(1, "2. PHÂN TÍCH HỆ THỐNG VỀ DỮ LIỆU")
    h(2, "2.1. Xây dựng mô hình thực thể–liên kết")
    p("Từ các chức năng và kho dữ liệu, xác định 6 thực thể nghiệp vụ: Dự án, Đợt khảo sát, Ảnh khảo sát, Sự kiện xử lý, Lần xuất ảnh và Chi tiết xuất. Người sử dụng là tác nhân nghiệp vụ nhưng chưa phải thực thể được lưu, do ứng dụng hiện chưa quản lý tài khoản.")
    table(["Thực thể", "Thuộc tính nghiệp vụ chính", "Định danh"], [
        ["Dự án", "Tên dự án, thời điểm tạo", "Mã dự án"],
        ["Đợt khảo sát", "Tên đợt, thời điểm tạo, thiết lập làm việc", "Mã đợt"],
        ["Ảnh khảo sát", "Tên gốc, đường dẫn, lý trình, ngày chụp, làn, tên dự kiến, kết quả OCR", "Mã ảnh"],
        ["Sự kiện xử lý", "Thời điểm, thao tác, thông tin ảnh tại thời điểm thao tác", "Mã sự kiện"],
        ["Lần xuất ảnh", "Thời điểm, thư mục kết quả", "Mã lần xuất"],
        ["Chi tiết xuất", "Tên yêu cầu, đường dẫn thực tế, kết quả, lỗi, thông tin ảnh tại lúc xuất", "Mã chi tiết xuất"]])
    figure(entity_diagram("09_mo_hinh_thuc_the_lien_ket", True, db), "Hình 2.1. Mô hình thực thể–liên kết (ER)",
           "Bội số 1 ở phía cha và 0..N ở phía con: một cha có thể có nhiều con; mỗi con thuộc đúng một cha. Thuộc tính trong hình là thuộc tính nghiệp vụ, chưa khẳng định mỗi thuộc tính là một cột SQLite.")
    table(["Liên kết", "Bội số và ý nghĩa"], [
        ["Dự án — Đợt khảo sát", "1 : 0..N. Mỗi đợt thuộc đúng một dự án; dự án mới có thể chưa có đợt."],
        ["Đợt khảo sát — Ảnh khảo sát", "1 : 0..N. Mỗi ảnh thuộc đúng một đợt; cùng file nguồn có thể được ghi nhận ở các đợt khác nhau bằng các mã ảnh khác nhau."],
        ["Ảnh khảo sát — Sự kiện xử lý", "1 : 0..N theo ràng buộc lưu trữ. Luồng ứng dụng thông thường tạo một sự kiện khi ghi nhận ảnh lần đầu."],
        ["Đợt khảo sát — Lần xuất ảnh", "1 : 0..N. Một đợt có thể được xuất nhiều lần."],
        ["Lần xuất ảnh — Chi tiết xuất", "1 : 0..N theo cơ sở dữ liệu. Trên giao diện, một lần xuất hợp lệ có ít nhất một ảnh; điều này chưa được ép bằng ràng buộc SQL."],
        ["Ảnh khảo sát — Chi tiết xuất", "1 : 0..N. Một ảnh có thể xuất nhiều lần; mỗi chi tiết xuất chỉ ghi một ảnh."]])
    p("Quan hệ nhiều–nhiều giữa Lần xuất ảnh và Ảnh khảo sát được biểu diễn bằng thực thể Chi tiết xuất. Bản triển khai dùng mã chi tiết riêng; chưa đặt UNIQUE(export_id, image_id), vì vậy không coi cặp này là khóa ứng viên đã được đảm bảo bởi SQLite. Làn và lý trình hiện là thuộc tính của ảnh, chưa có danh mục tuyến/làn riêng.")
    h(2, "2.2. Xây dựng mô hình quan hệ")
    p("Quy tắc chuyển đổi: mỗi thực thể thành một quan hệ; định danh thành khóa chính; phía nhiều mang khóa ngoại đến phía một. Chi tiết xuất chứa khóa ngoại đến cả lần xuất và ảnh. Báo cáo Excel, kết quả so sánh và trạng thái file còn tồn tại là dữ liệu suy dẫn, không tạo thêm quan hệ lưu trữ trong phiên bản hiện tại.")
    for name in FIELD_NOTES:
        columns = db.execute(f"PRAGMA table_info({name})").fetchall()
        fks = {r[3] for r in db.execute(f"PRAGMA foreign_key_list({name})")}
        p(name.upper() + "(" + ", ".join(row[1] + (" [PK]" if row[5] else " [FK]" if row[1] in fks else "") for row in columns) + ")")
    figure(entity_diagram("10_mo_hinh_quan_he", False, db), "Hình 2.2. Mô hình quan hệ theo lược đồ SQLite hiện tại",
           "PK: khóa chính; FK: khóa ngoại. Mũi tên đi từ quan hệ chứa khóa ngoại đến quan hệ được tham chiếu.")
    table(["Khóa ngoại", "Tham chiếu"], [[f"{name}.{r[3]}", f"{r[2]}.{r[4]}"] for name in FIELD_NOTES for r in db.execute(f"PRAGMA foreign_key_list({name})")])
    p("Các phụ thuộc hàm chính là id → toàn bộ thuộc tính còn lại trong từng quan hệ. Ngoài khóa chính, surveys có khóa duy nhất (project_id, name) và images có khóa duy nhất (survey_id, source_path). Tên dự án không phải khóa; tên ảnh mới, ngày chụp, lý trình hoặc mã làn riêng lẻ cũng không phải khóa.")
    p("Lưu ý về chuẩn hóa: cấu trúc liên kết giữa 6 quan hệ đã tách các đối tượng nghiệp vụ và lịch sử. Tuy nhiên, settings, payload và snapshot là các chuỗi JSON chứa nhiều thuộc tính, nên không tuyên bố toàn bộ thiết kế nghiệp vụ đã được chuẩn hóa đầy đủ đến 3NF. Muốn truy vấn trực tiếp bằng SQL theo lý trình/ngày/làn và áp dụng ràng buộc cho từng trường, có thể tách các trường này thành cột trong một đợt cải tiến sau. Tài liệu này mô tả đúng lược đồ đang chạy, không coi cải tiến đó là chức năng đã có.")
    h(2, "2.3. Xây dựng cơ sở dữ liệu logic")
    p("Cơ sở dữ liệu logic xác định các quan hệ, thuộc tính, kiểu dữ liệu, khóa và ràng buộc. Phần dưới sử dụng tên cột thực tế để có thể kiểm tra với chương trình. SQLite lưu dữ liệu tại data/chainagetag.sqlite3. Nội dung file ảnh nằm ngoài SQLite; cơ sở dữ liệu lưu đường dẫn và thông tin mô tả.")
    for i, name in enumerate(FIELD_NOTES, 1):
        h(3, f"2.3.{i}. Quan hệ {name}")
        cols = db.execute(f"PRAGMA table_info({name})").fetchall()
        fks = {r[3]: f"{r[2]}.{r[4]}" for r in db.execute(f"PRAGMA foreign_key_list({name})")}
        rows = []
        for _, col, dtype, required, default, pk in cols:
            constraint = "PK, tự sinh khi bỏ qua id" if pk else "NOT NULL" if required else "Cho phép NULL"
            if col in fks:
                constraint += "; FK → " + fks[col]
            if default is not None:
                constraint += "; DEFAULT " + default
            rows.append([col, dtype, constraint, FIELD_NOTES[name][col]])
        table(["Thuộc tính", "Kiểu", "Ràng buộc", "Ý nghĩa"], rows)
        if name == "surveys":
            p("Ràng buộc bổ sung: UNIQUE(project_id, name). Tên đợt được kiểm tra không rỗng ở ứng dụng; SQL chỉ quy định NOT NULL và duy nhất trong dự án.")
        if name == "images":
            p("Ràng buộc bổ sung: UNIQUE(survey_id, source_path). Đây là chống ghi nhận lặp theo đường dẫn, không phải so sánh nội dung hoặc mã băm của file.")
    h(3, "2.3.7. Ánh xạ thuộc tính nghiệp vụ vào JSON")
    table(["Trường JSON", "Khóa bên trong", "Ý nghĩa"], [
        ["surveys.settings", "folder, output", "Thư mục nguồn và thư mục kết quả của đợt."],
        ["surveys.settings", "date, lane, order", "Bật/tắt thành phần ngày, làn và thứ tự tên file."],
        ["images.payload", "img_path, old_name, ext", "Đường dẫn ảnh gốc, tên gốc, phần mở rộng."],
        ["images.payload", "chainage, date, lane, new_name", "Lý trình, ngày chụp, mã làn, tên dự kiến sau hiệu chỉnh."],
        ["images.payload", "status, ocr_lines, review_reason, candidates", "Trạng thái ban đầu của kết quả, văn bản OCR, lý do cần kiểm tra, các khả năng lý trình."],
        ["events.snapshot", "Cùng cấu trúc thông tin ảnh", "Bản chụp giá trị lúc ghi nhận/chỉnh sửa, không tự thay đổi khi ảnh được sửa về sau."],
        ["export_items.snapshot", "Cùng cấu trúc thông tin ảnh", "Bản chụp giá trị tại lúc bắt đầu xuất; tách biệt với trạng thái sao chép."]])
    p("Các trường nghiệp vụ như chainage, date, lane trong mô hình ER được lưu bên trong payload, không phải các cột độc lập của images. status trong payload (ok/warn ở dữ liệu ban đầu) không phải trạng thái duyệt thủ công và không phải export_items.status. Chương trình chưa có chức năng xác nhận Đã duyệt.")
    h(3, "2.3.8. Ràng buộc toàn vẹn và trách nhiệm kiểm tra")
    table(["Yêu cầu", "Cơ chế đang có"], [
        ["Bản ghi con tham chiếu cha hợp lệ", "Các FK trong DDL; PRAGMA foreign_keys = ON trên mỗi kết nối ứng dụng."],
        ["Không trùng tên đợt / đường dẫn ảnh trong đợt", "Hai ràng buộc UNIQUE đã nêu. Tên văn bản không được tự chuẩn hóa không dấu/không phân biệt hoa thường."],
        ["Ảnh xuất thuộc đúng đợt của lần xuất", "begin_export kiểm tra image_id và survey_id bằng truy vấn trước khi chèn chi tiết. Các FK đơn lẻ chưa tự đảm bảo ràng buộc chéo này."],
        ["JSON đúng cấu trúc, thời gian và trạng thái hợp lệ", "Do ứng dụng tạo/đọc; DDL hiện chưa có CHECK(json_valid(...)), CHECK miền trạng thái hoặc ràng buộc định dạng thời gian."],
        ["Lưu ảnh và sự kiện tương ứng cùng nhau", "save_images thực hiện trong giao dịch SQLite; không phát sinh sự kiện nếu payload không đổi."],
        ["Giữ lịch sử sau khi sửa thông tin ảnh", "Lưu snapshot riêng trong events/export_items; không có trigger cấm sửa trực tiếp bằng công cụ quản trị ngoài."],
        ["Sao chép file và lịch sử xuất", "Ghi chi tiết chờ trước khi sao chép, cập nhật sau từng ảnh. Giao dịch SQLite không bao trùm thao tác hệ thống tệp; gián đoạn có thể để lại Chưa xác nhận."],
        ["Xóa dữ liệu liên quan", "Chưa có giao diện xóa dự án/đợt; DDL không khai báo ON DELETE CASCADE. Không mặc định xem xóa dây chuyền là chức năng đã có."]])
    p("Thời gian xử lý lưu bằng TEXT theo ISO 8601 và múi giờ UTC. Báo cáo Excel chuyển sang giờ Việt Nam (UTC+7). Ngày chụp là dữ liệu nghiệp vụ trong payload, thường có dạng DD-MM-YYYY, có thể để rỗng. Đây là hai loại thời gian khác nhau.")
    h(2, "2.4. Lược đồ SQL đối chiếu với chương trình")
    p("Đoạn DDL sau được trích từ project_store.py tại lúc tạo tài liệu. Chỉ minh họa thiết kế hiện hành; tài liệu không thực thi lệnh trên cơ sở dữ liệu của người dùng. INTEGER PRIMARY KEY của SQLite tự cấp mã khi bỏ qua giá trị id, nhưng mã không được cam kết liên tục.")
    BLOCKS.append(("code", "PRAGMA foreign_keys = ON;\n" + "\n".join(line.strip() for line in sql.strip().splitlines())))
    h(2, "2.5. Liên hệ giữa chức năng và dữ liệu")
    table(["Chức năng", "Đọc", "Ghi/cập nhật"], [
        ["1. Quản lý dự án/đợt", "projects, surveys, images khi mở đợt", "projects, surveys"],
        ["2. Nhận dạng/cập nhật ảnh", "surveys, images, ảnh nguồn", "images, events, surveys.settings"],
        ["3. Xuất ảnh", "images, ảnh nguồn, thư mục đích", "exports, export_items, bản sao ảnh"],
        ["4. Tra cứu lịch sử", "events, exports, export_items; liên kết ảnh để xác định đợt", "Không ghi dữ liệu lịch sử chỉ vì xem"],
        ["5. Đối chiếu/báo cáo", "projects, surveys, images, events, exports, export_items, tình trạng file", "File Excel; không có bảng lưu riêng kết quả so sánh"]])
    h(2, "2.6. Cơ sở đối chiếu và lưu ý sử dụng chương")
    p("Các mô hình được đối chiếu với main.py, project_ui.py, project_store.py, ocr_engine.py, file_renamer.py và excel_report.py trong dự án. Phần phân tích dùng tên chức năng nghiệp vụ; tên hàm/tên bảng chỉ dùng để kiểm chứng sự phù hợp với triển khai. Có thể đổi số chương và số hình khi ghép vào báo cáo chung, nhưng cần giữ nhất quán mã chức năng, mã kho và quy ước mức DFD.")
    db.close()


def write_html():
    parts = ['<!doctype html><html lang="vi"><meta charset="utf-8"><title>Phân tích hệ thống ChainageTag</title>',
             '<style>body{font:17px/1.6 "Times New Roman",serif;max-width:1080px;margin:40px auto;padding:0 24px;color:#17202a}h1{font-size:25px}h2{font-size:22px}h3{font-size:19px}table{border-collapse:collapse;width:100%;margin:16px 0;font-size:15px}th,td{border:1px solid #aaa;padding:8px;text-align:left;vertical-align:top}th{background:#eee}figure{margin:32px 0}svg{width:100%;height:auto;max-height:1400px}figcaption{font-weight:bold;margin:12px 0}pre{white-space:pre-wrap;font:13px/1.5 Consolas,monospace}small{display:block} @media print{body{margin:0;font-size:12pt}figure{break-before:page;break-inside:avoid}svg{max-height:23cm}h1,h2,h3{break-after:avoid}tr{break-inside:avoid}}</style><body>']
    for block in BLOCKS:
        if block[0] == "heading":
            parts.append(f'<h{block[1]}>{E(block[2])}</h{block[1]}>')
        elif block[0] == "text":
            parts.append(f'<p>{E(block[1])}</p>')
        elif block[0] == "table":
            parts.append('<table><thead><tr>' + ''.join(f'<th>{E(str(x))}</th>' for x in block[1]) + '</tr></thead><tbody>')
            parts.extend('<tr>' + ''.join(f'<td>{E(str(x))}</td>' for x in row) + '</tr>' for row in block[2])
            parts.append('</tbody></table>')
        elif block[0] == "figure":
            parts.append(f'<figure>{block[4]}<figcaption>{E(block[2])}</figcaption><small>{E(block[3])}</small></figure>')
        elif block[0] == "code":
            parts.append(f'<pre>{E(block[1])}</pre>')
    parts.append('</body></html>')
    (OUT / "Chuong_Phan_tich_he_thong_ChainageTag.html").write_text("\n".join(parts), encoding="utf-8")


def write_docx():
    W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    A = "http://schemas.openxmlformats.org/drawingml/2006/main"
    WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
    PIC = "http://schemas.openxmlformats.org/drawingml/2006/picture"
    for prefix, ns in (("w", W), ("r", R), ("a", A), ("wp", WP), ("pic", PIC)):
        ET.register_namespace(prefix, ns)
    def sub(parent, name, attrib=None, text=None):
        prefix, tag = name.split(":")
        ns = {"w":W,"r":R,"a":A,"wp":WP,"pic":PIC}[prefix]
        attrs = {}
        for key, value in (attrib or {}).items():
            if ":" in key:
                pref, local = key.split(":")
                key = "{" + {"w":W,"r":R}[pref] + "}" + local
            attrs[key] = str(value)
        node = ET.SubElement(parent, "{" + ns + "}" + tag, attrs)
        node.text = text
        return node
    doc = ET.Element("{"+W+"}document")
    body = sub(doc, "w:body")
    rels = [('rIdStyles', 'styles', 'styles.xml')]
    media = []
    def paragraph(text, style=None, bold=False, size=None, parent=body, page_break=False):
        para = sub(parent,"w:p")
        pp = sub(para,"w:pPr")
        if style:
            sub(pp,"w:pStyle",{"w:val":style})
        if page_break:
            sub(pp,"w:pageBreakBefore")
        run = sub(para,"w:r")
        rp = sub(run,"w:rPr")
        if bold:
            sub(rp,"w:b")
        if size:
            sub(rp,"w:sz",{"w:val":size})
        for i, line in enumerate(str(text).split("\n")):
            if i:
                sub(run,"w:br")
            t = sub(run,"w:t",text=line)
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        return para
    for block in BLOCKS:
        if block[0] == "heading":
            paragraph(block[2], "Heading"+str(block[1]))
        elif block[0] == "text":
            paragraph(block[1])
        elif block[0] == "code":
            for line in block[1].splitlines():
                paragraph(line, "Code")
        elif block[0] == "table":
            tbl = sub(body,"w:tbl")
            pr = sub(tbl,"w:tblPr")
            sub(pr,"w:tblW",{"w:w":9600,"w:type":"dxa"})
            borders = sub(pr,"w:tblBorders")
            for side in ("top","left","bottom","right","insideH","insideV"):
                sub(borders,"w:"+side,{"w:val":"single","w:sz":4,"w:color":"B8B8B8"})
            if block[1][0] == "Luồng":
                widths = [900, 1800, 6900]
            elif len(block[1]) == 4:
                widths = [1800, 1000, 2700, 4100]
            elif len(block[1]) == 3:
                widths = [2400, 3000, 4200]
            else:
                widths = [2700, 6900]
            grid = sub(tbl,"w:tblGrid")
            for width in widths:
                sub(grid,"w:gridCol",{"w:w":width})
            for idx, values in enumerate([block[1]]+block[2]):
                tr = sub(tbl,"w:tr")
                trpr = sub(tr,"w:trPr")
                sub(trpr,"w:cantSplit")
                if idx == 0:
                    sub(trpr,"w:tblHeader")
                for col, value in enumerate(values):
                    tc = sub(tr,"w:tc")
                    tcpr = sub(tc,"w:tcPr")
                    sub(tcpr,"w:tcW",{"w:w":widths[col],"w:type":"dxa"})
                    if idx == 0:
                        sub(tcpr,"w:shd",{"w:fill":"EEEEEE"})
                    paragraph(value,"TableText",bold=idx==0,parent=tc)
            paragraph("")
        elif block[0] == "figure":
            _, name, caption, note, svg, width, height = block
            paragraph(caption,"Heading3")
            para = sub(body,"w:p")
            pp = sub(para,"w:pPr")
            sub(pp,"w:jc",{"w:val":"center"})
            if note:
                sub(pp,"w:keepNext")
            run = sub(para,"w:r")
            inline = sub(sub(run,"w:drawing"),"wp:inline",{"distT":0,"distB":0,"distL":0,"distR":0})
            scale = min(6.65/width, 8.6/height)
            cx, cy = int(width*scale*914400), int(height*scale*914400)
            sub(inline,"wp:extent",{"cx":cx,"cy":cy})
            count = len(media)+1
            sub(inline,"wp:docPr",{"id":count,"name":name,"descr":caption})
            graphic = sub(inline,"a:graphic")
            gd = sub(graphic,"a:graphicData",{"uri":PIC})
            pic = sub(gd,"pic:pic")
            nv = sub(pic,"pic:nvPicPr")
            sub(nv,"pic:cNvPr",{"id":0,"name":name+".png"})
            sub(nv,"pic:cNvPicPr")
            bf = sub(pic,"pic:blipFill")
            rid = "rIdImage"+str(count)
            sub(bf,"a:blip",{"r:embed":rid})
            sub(sub(bf,"a:stretch"),"a:fillRect")
            sp = sub(pic,"pic:spPr")
            transform = sub(sp,"a:xfrm")
            sub(transform,"a:off",{"x":0,"y":0})
            sub(transform,"a:ext",{"cx":cx,"cy":cy})
            sub(sub(sp,"a:prstGeom",{"prst":"rect"}),"a:avLst")
            rels.append((rid,"image","media/"+name+".png"))
            media.append(name)
            if note:
                paragraph(note,"Caption")
    section = sub(body,"w:sectPr")
    sub(section,"w:pgSz",{"w:w":11906,"w:h":16838})
    sub(section,"w:pgMar",{"w:top":1000,"w:bottom":1000,"w:left":1100,"w:right":1100,"w:header":400,"w:footer":400})
    styles = f'''<?xml version="1.0" encoding="UTF-8"?><w:styles xmlns:w="{W}">
    <w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/><w:sz w:val="24"/><w:lang w:val="vi-VN"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="100" w:line="290" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
    <w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>
    <w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="220" w:after="140"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:sz w:val="30"/></w:rPr></w:style>
    <w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="180"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:sz w:val="27"/></w:rPr></w:style>
    <w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="160"/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:sz w:val="24"/></w:rPr></w:style>
    <w:style w:type="paragraph" w:styleId="TableText"><w:name w:val="Table Text"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="40" w:line="240"/></w:pPr><w:rPr><w:sz w:val="21"/></w:rPr></w:style>
    <w:style w:type="paragraph" w:styleId="Caption"><w:name w:val="Caption"/><w:basedOn w:val="Normal"/><w:rPr><w:i/><w:sz w:val="21"/></w:rPr></w:style>
    <w:style w:type="paragraph" w:styleId="Code"><w:name w:val="Code"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="0" w:line="220"/></w:pPr><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="18"/></w:rPr></w:style></w:styles>'''
    ct = '''<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>'''
    relns = "http://schemas.openxmlformats.org/package/2006/relationships"
    relxml = f'<Relationships xmlns="{relns}">' + ''.join(f'<Relationship Id="{rid}" Type="{R}/{typ}" Target="{target}"/>' for rid,typ,target in rels) + '</Relationships>'
    with zipfile.ZipFile(OUT/"Chuong_Phan_tich_he_thong_ChainageTag.docx","w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",ct)
        z.writestr("_rels/.rels",f'<Relationships xmlns="{relns}"><Relationship Id="rId1" Type="{R}/officeDocument" Target="word/document.xml"/></Relationships>')
        z.writestr("word/document.xml",ET.tostring(doc,encoding="utf-8",xml_declaration=True))
        z.writestr("word/styles.xml",styles)
        z.writestr("word/_rels/document.xml.rels",relxml)
        for name in media:
            z.write(ASSETS/(name+".png"),"word/media/"+name+".png")


def validate():
    figures = [b for b in BLOCKS if b[0] == "figure"]
    assert len(figures) == 11
    assert len(DIAGRAMS) == 12  # Includes the complete level-1 overview, supplied separately.
    for group, (_, children) in GROUPS.items():
        incoming, outgoing = set(), set()
        for src, dst, label in FLOWS[group]:
            assert src in children or src in STORES or src == "U", src
            assert dst in children or dst in STORES or dst == "U", dst
            assert src in children or dst in children, (src, dst)
            assert label
            incoming.add(dst)
            outgoing.add(src)
        assert all(child in incoming and child in outgoing for child in children)
        assert len(boundary(group)) == sum(src not in children or dst not in children for src,dst,_ in FLOWS[group])
    with zipfile.ZipFile(OUT/"Chuong_Phan_tich_he_thong_ChainageTag.docx") as z:
        assert z.testzip() is None
        assert len([n for n in z.namelist() if n.startswith("word/media/")]) == len(figures)
        for name in z.namelist():
            if name.endswith((".xml", ".rels")):
                ET.fromstring(z.read(name))
    for name in DIAGRAMS:
        ET.parse(ASSETS/(name+".svg"))
    print(f"Created HTML + DOCX; {len(DIAGRAMS)} diagrams; schema and DFD checks passed.")


if __name__ == "__main__":
    build_functions()
    build_data()
    write_html()
    write_docx()
    validate()
