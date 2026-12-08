"""Build and render the complete six-chapter report; uses private Office instances."""
import importlib.util
import json
import sys
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import pypdfium2 as pdfium

from report_writer import Report, NS
import noi_dung_chuong_1_3
import noi_dung_chuong_4
import noi_dung_chuong_5
import noi_dung_chuong_6

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
NAME = "Bao_cao_Do_an_ChainageTag"
EVIDENCE = OUT / "minh_chung"
DIAGRAMS = OUT / "bieu_do"
DIAGRAMS.mkdir(exist_ok=True)


def excel_figures():
    import win32com.client
    application = win32com.client.DispatchEx("Excel.Application")
    book = None
    try:
        application.Visible = False
        application.DisplayAlerts = False
        book = application.Workbooks.Open(str(EVIDENCE / "Bao_cao_Excel_minh_hoa.xlsx"), ReadOnly=True)
        for sheet, filename in (("Tổng quan", "06_excel_tong_quan"), ("Cần bổ sung", "07_excel_can_bo_sung")):
            path = EVIDENCE / (filename + ".pdf")
            book.Worksheets(sheet).ExportAsFixedFormat(0, str(path))
            doc = pdfium.PdfDocument(str(path))
            page = doc[0]
            text = page.get_textpage()
            boxes = [text.get_charbox(i) for i in range(text.count_chars())
                     if text.get_text_range(i, 1).strip()]
            width, height = page.get_size()
            left, bottom = min(b[0] for b in boxes), min(b[1] for b in boxes)
            right, top = max(b[2] for b in boxes), max(b[3] for b in boxes)
            crop = (max(0, left-16), max(0, bottom-16), max(0, width-right-16), max(0, height-top-16))
            page.render(scale=2.4, crop=crop).to_pil().save(EVIDENCE / (filename + ".png"))
            doc.close()
    finally:
        if book is not None:
            book.Close(False)
        application.Quit()
    print("Excel figures rendered.", flush=True)


def benchmark_chart():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    source = ROOT / "tai_lieu_va_thu_nghiem/kiem_thu/benchmark_results/comparison_final.json"
    data = json.loads(source.read_text(encoding="utf-8"))
    plt.rcParams.update({"font.family": "Arial", "font.size": 12})
    fig, ax = plt.subplots(figsize=(9, 4.5))
    left = [0, 0]
    for key, title, color in (("correct", "Đúng", "#2F6F51"), ("wrong", "Sai được chấp nhận", "#B54843"),
                              ("blank", "Cần kiểm tra", "#D9AA46")):
        values = [data[k][key] for k in ("before", "after")]
        ax.barh([1, 0], values, left=left, color=color, label=title, height=.5)
        for y, v, start in zip([1, 0], values, left):
            if v:
                ax.text(start+v/2, y, str(v), ha="center", va="center", fontsize=12,
                        color="white" if key != "blank" else "#202020", fontweight="bold")
        left = [a+b for a,b in zip(left, values)]
    ax.set_yticks([1, 0], ["Trước cải tiến", "Sau cải tiến"])
    ax.set_xlabel("Số ảnh trong bộ 80 ảnh")
    ax.set_xlim(0, 80)
    ax.set_xticks(range(0, 81, 10))
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(.5, -.20), ncol=3, frameon=False)
    fig.tight_layout()
    fig.savefig(EVIDENCE / "08_bieu_do_ocr.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def build():
    source = OUT.parent / "phan_tich_he_thong"
    sys.path.insert(0, str(source))
    spec = importlib.util.spec_from_file_location("chapter_analysis_model", source / "tao_chuong_phan_tich.py")
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    model.ASSETS = DIAGRAMS
    report = Report(OUT)
    noi_dung_chuong_1_3.build(report)
    noi_dung_chuong_4.build(report, model)
    noi_dung_chuong_5.build(report, model)
    noi_dung_chuong_6.build(report, model, ROOT, OUT)
    noi_dung_chuong_6.closing(report, model, ROOT, OUT)
    report.save(NAME)
    print(f"Report built: {len(report.media)} figures; {sum(v for (c,k),v in report.counts.items() if k == 'table')} tables.", flush=True)


def word_pdf():
    import win32com.client
    application = win32com.client.DispatchEx("Word.Application")
    doc = None
    try:
        application.Visible = False
        application.DisplayAlerts = 0
        doc = application.Documents.Open(str(OUT / (NAME + ".docx")), ReadOnly=False,
                                         AddToRecentFiles=False, Visible=False)
        doc.Fields.Update()
        doc.Repaginate()
        for section in doc.Sections:
            section.Footers(1).Range.Fields.Update()
        count = doc.ComputeStatistics(2)
        doc.Save()
        doc.ExportAsFixedFormat(str(OUT / (NAME + ".pdf")), 17, OpenAfterExport=False)
        print(f"Word rendered {count} pages.", flush=True)
    finally:
        if doc is not None:
            doc.Close(False)
        application.Quit()


def validate_and_preview():
    from lxml import etree as ET
    file = OUT / (NAME + ".docx")
    with zipfile.ZipFile(file) as archive:
        assert archive.testzip() is None
        for name in archive.namelist():
            if name.endswith((".xml", ".rels")):
                ET.fromstring(archive.read(name))
        body = ET.fromstring(archive.read("word/document.xml"))
        all_text = " ".join(body.itertext())
        for i in range(1, 7):
            assert f"CHƯƠNG {i}." in all_text
        assert "KẾT LUẬN" in all_text and "TÀI LIỆU THAM KHẢO" in all_text
        assert all(f"Chức năng {g}.{i}." in all_text for g, n in ((1,3),(2,4),(3,4),(4,3),(5,4)) for i in range(1,n+1))
        section = body.find("w:body/w:sectPr", NS)
        margins = section.find("w:pgMar", NS)
        assert margins.get("{"+NS["w"]+"}left") == "1701"
        assert margins.get("{"+NS["w"]+"}right") == "1134"
    pdf = pdfium.PdfDocument(str(OUT / (NAME + ".pdf")))
    texts = [page.get_textpage().get_text_range() for page in pdf]
    (OUT / "noi_dung_pdf_da_kiem_tra.txt").write_text("\n\n".join(f"TRANG {i+1}\n{text}" for i,text in enumerate(texts)), encoding="utf-8")
    assert "CHƯƠNG 1." in texts[0], "Report must start at chapter 1"
    assert all("Đồ án Khoa học máy tính" in text for text in texts)
    preview = OUT / "kiem_tra_trinh_bay"
    preview.mkdir(exist_ok=True)
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 19)
    for start in range(0, len(pdf), 16):
        sheet = Image.new("RGB", (1200, 4*450), "#DDDDDD")
        drawing = ImageDraw.Draw(sheet)
        for i in range(start, min(start+16, len(pdf))):
            im = pdf[i].render(scale=.52).to_pil().convert("RGB")
            im.thumbnail((282, 412))
            x, y = (i-start)%4*300, (i-start)//4*450
            sheet.paste(im, (x+9,y+28))
            drawing.text((x+10,y+4), f"Trang {i+1}", font=font, fill="black")
        sheet.save(preview / f"trang_{start+1:03d}_{min(start+16,len(pdf)):03d}.jpg", quality=92)
    thin_pages = [i+1 for i,t in enumerate(texts) if len(t.strip()) < 130]
    headings = []
    for i, text in enumerate(texts):
        for line in text.splitlines():
            if line.startswith("CHƯƠNG "):
                headings.append((i+1, line))
    summary = dict(pages=len(pdf), chapter_pages=headings, pages_with_little_text=thin_pages,
                   figures=len([x for x in archive.namelist() if x.startswith('word/media/')]))
    (OUT / "kiem_tra_bao_cao.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False), flush=True)
    pdf.close()


if __name__ == "__main__":
    if "--preview" in sys.argv:
        validate_and_preview()
    else:
        if not (EVIDENCE / "06_excel_tong_quan.png").exists():
            excel_figures()
        benchmark_chart()
        build()
        word_pdf()
        validate_and_preview()
