"""Replace only Appendix B in the exact Word document requested by the user."""
import hashlib
import shutil
from datetime import datetime
from pathlib import Path
import win32com.client
from sua_phu_luc_bach import APPENDIX
import json

HERE=Path(__file__).resolve().parent
TARGET=HERE.parent/'Đồ án_LuongXuanBach_2221050484_Dong_nhat_ten_kho.docx'
labels=json.loads((HERE.parents[1]/'kiem_thu/benchmark_ground_truth.json').read_text(encoding='utf-8'))
APPENDIX=APPENDIX+[
('heading2','B.3. Ví dụ đối chiếu nhãn với kết quả đã lưu'),
('Normal','Hai ví dụ dưới đây được trích từ phần after.rows trong comparison_final.json để minh họa cách đọc dữ liệu chi tiết. Chúng là kết quả của phiên bản đã đo, không phải kết quả chạy lại trong lần chỉnh sửa báo cáo.'),
('Normal','Ảnh có phần đầu tên tệp 1785241874480 được trả về lý trình km39+900 và ngày 28-07-2026, nhưng trường lane_abbr để trống. So với nhãn chuẩn, lý trình và ngày đúng, còn mã làn chưa đúng. Ảnh này được tính vào số đúng lý trình nhưng không được tính vào số đúng đồng thời cả ba trường. Ví dụ cho thấy không thể dùng riêng tỷ lệ đúng lý trình để kết luận rằng tên ảnh đã có đầy đủ thông tin chính xác.'),
('Normal',f'Ảnh có phần đầu tên tệp 1785241874830 có nhãn lý trình {labels["chainage"]["1785241874830"]}. Kết quả lưu ghi nhận hai ứng viên km4+900 và km41+900, trong khi trường chainage để trống. Ngày trả về là 28-07-2026 và mã làn là L1TT. Lý do kiểm tra được ghi là “Dòng lý trình chưa đủ rõ; cần đối chiếu ảnh.” Khi thống kê, trường hợp này thuộc nhóm chưa đọc được lý trình, không phải nhóm trả về một lý trình sai được chấp nhận.'),
('Normal','Khi kiểm tra lại một ảnh trong hồ sơ, cần tìm đúng bản ghi bằng tên tệp, đối chiếu với nhãn rồi xem riêng các trường kết quả. Các trường lines, chainage_candidates và review_reason giúp giải thích việc bộ nhận dạng trả về hoặc bỏ trống lý trình. Nhãn chuẩn chỉ dùng để chấm kết quả; không được lấy nhãn để điền vào đầu ra rồi xem đó là kết quả nhận dạng của chương trình.')
]
backups=HERE/'sao_luu_truoc_sua_phu_luc'
backups.mkdir(exist_ok=True)
shutil.copy2(TARGET,backups/(TARGET.stem+'_'+datetime.now().strftime('%Y%m%d_%H%M%S')+'.docx'))
print('Connecting to the running Word instance...',flush=True)
app=win32com.client.GetActiveObject('Word.Application')
print('Connected; looking for the exact document...',flush=True)
doc=None
for candidate in app.Documents:
    print('Open document:',candidate.FullName,flush=True)
    if Path(candidate.FullName).resolve()==TARGET.resolve():
        doc=candidate
        break
assert doc is not None,'Target is open in another Word instance; close the target document to allow an on-disk update.'
assert Path(doc.FullName).resolve()==TARGET.resolve(),doc.FullName
assert not doc.ReadOnly,'Target is read-only in Word.'
app=doc.Application
print('Located the requested document.',flush=True)
start=None
for i in range(doc.Paragraphs.Count,0,-1):
    para=doc.Paragraphs(i)
    if para.Range.Text.strip().startswith('PHỤ LỤC B.'):
        start=para.Range.Start
        break
assert start is not None,'Appendix heading not found.'
print('Found appendix at',start,flush=True)
# The existing chapter text, including any unsaved edits, must remain intact.
before=doc.Range(0,start).Text
tracking=doc.TrackRevisions
assert not tracking,'Track Changes is active; do not replace appendix with tracked deletion.'
app.UndoRecord.StartCustomRecord('Rút gọn phụ lục B')
try:
    body='\r'.join(value for _,value in APPENDIX)+'\r'
    doc.Range(start,doc.Content.End-1).Text=body
    cursor=start
    for style,value in APPENDIX:
        r=doc.Range(cursor,cursor+len(value)+1)
        r.Style=doc.Styles(style)
        r.Font.Name='Times New Roman'
        r.Font.Size=14 if style=='heading1' else 13
        r.Font.Bold=style!='Normal'
        r.Font.Italic=False
        pf=r.ParagraphFormat
        pf.LineSpacingRule=4
        pf.LineSpacing=18
        pf.FirstLineIndent=18 if style=='Normal' else 0
        pf.SpaceBefore=10 if style!='Normal' else 0
        pf.SpaceAfter=6 if style!='Normal' else 5
        pf.Alignment=1 if style=='heading1' else (0 if style=='heading2' else 3)
        pf.KeepWithNext=style!='Normal'
        pf.PageBreakBefore=style=='heading1'
        cursor+=len(value)+1
    assert doc.Range(0,start).Text==before,'Text before appendix unexpectedly changed.'
    doc.Fields.Update()
    doc.Repaginate()
    for toc in doc.TablesOfContents:toc.Update()
    doc.Repaginate()
    for toc in doc.TablesOfContents:toc.UpdatePageNumbers()
    doc.Save()
    doc.ExportAsFixedFormat(str(TARGET.with_suffix('.pdf')),17,OpenAfterExport=False)
    print('UPDATED',doc.FullName,flush=True)
    print('PAGES',doc.ComputeStatistics(2),flush=True)
finally:
    app.UndoRecord.EndCustomRecord()
# Leave the user's document and Word instance open.
