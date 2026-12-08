"""Edit the requested open Word report, omitting automated-test evidence."""
import re
import shutil
from pathlib import Path
from datetime import datetime
import win32com.client
import time
from lxml import etree as E

HERE=Path(__file__).resolve().parent
TARGET=HERE.parent/'Đồ án_LuongXuanBach_2221050484_Dong_nhat_ten_kho.docx'
SECTION=[
('heading2','5.3. Tổ chức kết quả và cách đọc báo cáo'),
('Normal','Kết quả của ứng dụng gồm thông tin ảnh trong đợt, các bản sao đã xuất và báo cáo Excel. Mỗi loại phục vụ một công việc khác nhau. Khi sử dụng, cần phân biệt dữ liệu đang hiển thị trên bảng với dữ liệu đã dùng ở một lần xuất trước đó để tránh nhầm lẫn trong quá trình tổng hợp.'),
('heading3','5.3.1. Thông tin ảnh và bản sao đã xuất'),
('Normal','Một dòng trên bảng thông tin tương ứng với một ảnh đã ghi nhận trong đợt. Dòng này giữ đường dẫn nguồn, kết quả nhận dạng và các giá trị người dùng hiệu chỉnh. Khi chỉ sửa lý trình hoặc mã làn, người dùng đang thay đổi thông tin của ảnh, chưa tạo thêm một ảnh khảo sát mới. Các giá trị mới được dùng để tạo tên dự kiến cho lần xuất tiếp theo.'),
('Normal','Một ảnh có thể được xuất nhiều lần. Ví dụ, người dùng xuất lần đầu rồi điều chỉnh mã làn và xuất lại. Thư mục kết quả có thể chứa cả hai bản sao, nhưng dữ liệu của đợt vẫn chỉ có một bản ghi ảnh. Vì vậy, số tệp trong thư mục kết quả không nên được dùng trực tiếp làm số ảnh khảo sát khi lập báo cáo.'),
('Normal','Tên thực tế được xem trong lịch sử xuất. Nếu tên đích đã tồn tại, hậu tố được thêm để tránh trùng; người dùng cần dựa vào đường dẫn đã ghi để tìm đúng bản sao. Việc chỉnh sửa thông tin hiện tại không tự đổi tên những bản sao đã xuất trước đó. Bản chụp trong lịch sử giúp xác định thông tin nào đã được sử dụng ở mỗi lần xuất.'),
('heading3','5.3.2. Đọc kết quả đối chiếu theo vị trí'),
('Normal','Khi chọn một đợt tham chiếu, báo cáo nhóm ảnh theo lý trình và mã làn. Hai ảnh cùng lý trình nhưng khác làn thuộc hai nhóm khác nhau. Ngày chụp không nằm trong khóa nhóm vì cùng một vị trí có thể được chụp lại ở những thời điểm khác nhau. Trước khi xem chênh lệch, người sử dụng cần xác nhận đã chọn đúng hai đợt của cùng dự án.'),
('Normal','Giả sử tại km45+500, làn L1TT, đợt tham chiếu ghi nhận hai ảnh và đợt hiện tại ghi nhận một ảnh. Báo cáo thể hiện đợt hiện tại ít hơn một ảnh theo số lượng. Đây là căn cứ để người phụ trách xem lại hồ sơ của vị trí đó. Số liệu chưa cho biết ảnh còn thiếu thuộc góc chụp nào hoặc hai ảnh của đợt trước có trùng nội dung hay không.'),
('Normal','Nếu hai đợt có cùng số ảnh, nhận xét Bằng số lượng chỉ phản ánh số bản ghi của nhóm. Người dùng vẫn cần xem nội dung ảnh để xác định việc ghi nhận hiện trường đã đáp ứng công việc hay chưa. Ngược lại, vị trí chỉ xuất hiện ở đợt hiện tại có thể được nhận xét là Vị trí mới; cần xem lại phạm vi khảo sát trước khi kết luận đây là dữ liệu phát sinh bất thường.'),
('heading3','5.3.3. Phân biệt thiếu thông tin, thiếu ảnh và mất tệp'),
('Normal','Ảnh thiếu hoặc sai lý trình, thiếu mã làn chưa có đủ khóa để tham gia đối chiếu. Các ảnh này cần được hiệu chỉnh thông tin trước. Không nên tự gán một vị trí cho ảnh chỉ để đưa vào nhóm, vì việc đó có thể làm thay đổi số lượng của cả vị trí bị gán nhầm và vị trí thực tế.'),
('Normal','Thiếu số lượng và mất tệp cần được xử lý khác nhau. Thiếu số lượng nghĩa là số ảnh ghi nhận của đợt hiện tại thấp hơn đợt tham chiếu. Mất tệp nghĩa là đã có bản ghi nhưng chương trình không tìm thấy ảnh nguồn hoặc bản xuất thành công còn tồn tại. Trường hợp thứ nhất cần xem lại nhu cầu bổ sung ảnh; trường hợp thứ hai cần tìm lại dữ liệu đã có trước khi quyết định chụp thêm.'),
('Normal','Ví dụ, một vị trí đã ghi nhận hai ảnh nhưng chỉ còn tìm thấy tệp của một ảnh. Nếu đợt tham chiếu cũng có hai ảnh, số lượng bản ghi có thể bằng nhau trong khi vẫn có một ảnh mất tệp. Báo cáo tách hai chỉ tiêu để người dùng nhận ra tình huống này. Sau khi tìm lại dữ liệu hoặc bổ sung thông tin, cần xuất lại báo cáo vì số liệu phản ánh trạng thái tại thời điểm lập tệp Excel.')
]
REWRITES=[
('MT05 – Báo cáo:', 'MT05 – Báo cáo: xuất Excel, tổng hợp dữ liệu và đối chiếu số lượng ảnh theo lý trình–làn giữa hai đợt cùng dự án. MT06 – Phân tích, thiết kế và đánh giá: hoàn thiện các mô hình chức năng, dữ liệu và môđun; phân tích kết quả nhận dạng trên bộ ảnh có nhãn.'),
('5. Kiểm thử và đánh giá','5. Đánh giá kết quả nhận dạng: sử dụng bộ ảnh có nhãn để đối chiếu lý trình, ngày và làn, phân tích các trường hợp chưa đọc được hoặc nhận sai và xác định hướng cải thiện.'),
('Chương 5 – Sản phẩm và kết quả thực nghiệm:','Chương 5 – Sản phẩm và kết quả thực nghiệm: môi trường triển khai, giao diện, quy trình sử dụng, cách đọc báo cáo và đánh giá OCR.'),
('Lược đồ SQLite cho biết mối liên hệ','Lược đồ SQLite thể hiện mối liên hệ giữa ảnh, đợt khảo sát và lịch sử xuất. Các yêu cầu lưu trữ xuất phát từ nhu cầu mở lại dữ liệu, giữ thông tin đã sửa và tra cứu những lần xuất ảnh trong công việc. Chúng được cụ thể hóa bằng các bảng và môđun tương ứng trong chương trình.'),
('Chương này trình bày ba nhóm minh chứng:','Chương này trình bày sản phẩm ChainageTag qua môi trường triển khai, giao diện và kết quả các chức năng. Phần thực nghiệm OCR sử dụng các kết quả đã lưu để đánh giá khả năng trích xuất thông tin trên bộ ảnh có nhãn [3].'),
('Bảng 5.1. Môi trường được ghi nhận','Bảng 5.1. Môi trường triển khai ứng dụng'),
('Kiểm thử lưu trữ sử dụng cơ sở dữ liệu tạm','Các ảnh chụp giao diện được tạo từ ứng dụng với dự án và dữ liệu minh họa riêng để trình bày thao tác sử dụng. Dữ liệu trên hình không được dùng làm kết quả đo chất lượng nhận dạng OCR.'),
('Lưu ý về phiên bản:','Các tỷ lệ OCR dưới đây mô tả phiên bản đã được đo và lưu trong hồ sơ. Mã nguồn hiện tại khác phiên bản đó, vì vậy không sử dụng các tỷ lệ này như một phép đo mới cho phiên bản hiện tại. Khi cập nhật bộ nhận dạng, cần đánh giá lại trên cùng bộ ảnh và nhãn trước khi thay đổi kết luận.'),
('Trong kiểm thử giao diện,','Sau khi sửa ngày, làn hoặc quy tắc đặt tên, người sử dụng có thể lưu rồi mở lại đợt để tiếp tục công việc. Chương trình lưu thông tin của từng ảnh đã hoàn thành nhận dạng; quét bổ sung bỏ qua các đường dẫn đã ghi nhận trong cùng đợt.'),
('Lịch sử xuất hiển thị mã lần xuất,','Lịch sử xuất hiển thị mã lần xuất, thời điểm, tên gốc, tên yêu cầu, đường dẫn thực tế, kết quả và lỗi. Tên yêu cầu và tên thực tế có thể khác nhau khi thư mục đích đã có tệp cùng tên. Khi xuất lại, chương trình tìm tên chưa tồn tại bằng cách thêm hậu tố; số bản ghi ảnh của đợt không tăng theo số lần xuất.'),
('Lịch sử xử lý trình bày thời gian,','Lịch sử xử lý trình bày thời gian, thao tác, tên gốc và các trường thông tin ảnh. Lưu lại cùng dữ liệu không tạo thêm sự kiện; khi dữ liệu thay đổi, chương trình ghi sự kiện mới. Bản chụp của sự kiện cũ giữ giá trị trước thay đổi, giúp phân biệt thông tin hiện hành với thông tin đã dùng trước đó.'),
('Nguồn số liệu: comparison_final.json;','Nguồn số liệu: comparison_final.json; biểu đồ thể hiện kết quả nhận dạng lý trình của hai phiên bản đã đo trên cùng bộ ảnh.'),
('Đối với nhận dạng, chương trình đã kết hợp','Đối với nhận dạng, chương trình kết hợp OCR với trích xuất thông tin và bước hiệu chỉnh của người dùng. Kết quả đã lưu phản ánh các phiên bản và bộ ảnh được đo. Khả năng nhận dạng còn phụ thuộc chất lượng ảnh; các trường hợp chưa rõ vẫn cần đối chiếu với ảnh gốc trước khi xuất.'),
('Về kiểm chứng, 28 ca','Về nhận dạng, hồ sơ OCR cho thấy phiên bản sau cải tiến đạt 70/80 lý trình đúng ở bộ chính và 10/12 ở bộ bổ sung. Các số liệu có phạm vi phiên bản và dữ liệu cụ thể, không được coi là bảo đảm nhận dạng đúng trên mọi ảnh hoặc là phép đo mới của mã hiện tại.'),
('Trong thư mục tai_lieu_va_thu_nghiem/kiem_thu,','Hồ sơ thực nghiệm gồm benchmark_ground_truth.json chứa nhãn bộ chính và holdout_labels.json chứa nhãn lý trình của bộ bổ sung. Hai tệp comparison_final.json và comparison_holdout.json lưu kết quả trước và sau cải tiến, thời gian xử lý, số đúng, số sai, số chưa đọc được cùng dữ liệu theo từng ảnh.'),
('Nhật ký kiểm thử chức năng và thông tin môi trường','Các ảnh giao diện và tệp Bao_cao_Excel_minh_hoa.xlsx sử dụng dữ liệu minh họa để trình bày chức năng. Những dữ liệu này được phân biệt với bộ ảnh có nhãn dùng để đánh giá chất lượng nhận dạng OCR.')
]

def rewrite(s):
    for prefix,value in REWRITES:
        if s.startswith(prefix):return value
    s=s.replace('5.1.1. Môi trường kiểm tra chức năng','5.1.1. Môi trường triển khai')
    s=re.sub(r'\. Ngày truy cập: \d{1,2}/\d{1,2}/\d{4}\.', '.',s)
    s=re.sub(r' Phiên bản trong thư mục đồ án được đối chiếu ngày \d{1,2}/\d{1,2}/\d{4}\.', '',s)
    s=s.replace('Hồ sơ kiểm tra OCR của ChainageTag, ngày 16/10/2026.','Hồ sơ thực nghiệm OCR của ChainageTag.')
    return s

def main():
    app=win32com.client.GetActiveObject('Word.Application')
    doc=next(d for d in app.Documents if Path(d.FullName).resolve()==TARGET.resolve())
    assert not doc.ReadOnly and not doc.TrackRevisions
    backup=HERE/'sao_luu_truoc_bo_kiem_thu'; backup.mkdir(exist_ok=True)
    shutil.copy2(TARGET,backup/(TARGET.stem+'_'+datetime.now().strftime('%Y%m%d_%H%M%S')+'.docx'))
    boundaries={}
    if '5.3. Tổ chức kết quả và cách đọc báo cáo' not in doc.Content.Text:
        for i in range(doc.Paragraphs.Count,0,-1):
            p=doc.Paragraphs(i); s=p.Range.Text.strip()
            if s=='5.3. Kết quả kiểm thử chức năng':boundaries['start']=p.Range.Start
            if s=='5.4. Kết quả thực nghiệm OCR đã lưu':boundaries['end']=p.Range.Start
            if len(boundaries)==2:break
        assert len(boundaries)==2,boundaries
    app.UndoRecord.StartCustomRecord('Bỏ nội dung kiểm thử và ngày thực hiện')
    try:
        if boundaries:
            start=boundaries['start']
            doc.Range(start,boundaries['end']).Text='\r'.join(s for _,s in SECTION)+'\r'
            cursor=start
        for style,s in (SECTION if boundaries else []):
            r=doc.Range(cursor,cursor+len(s)+1); r.Style=doc.Styles(style)
            r.Font.Name='Times New Roman'; r.Font.Size=13
            r.Font.Bold=style!='Normal'; r.Font.Italic=style=='heading3'
            f=r.ParagraphFormat; f.LineSpacingRule=4; f.LineSpacing=18
            f.FirstLineIndent=18 if style=='Normal' else 0
            f.SpaceBefore=0 if style=='Normal' else 10; f.SpaceAfter=5
            f.Alignment=3 if style=='Normal' else 0
            f.KeepWithNext=style!='Normal'; f.PageBreakBefore=False
            cursor+=len(s)+1
        changed=0
        ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        xml=E.fromstring(doc.Content.WordOpenXML.encode('utf-8'))
        paragraphs=xml.xpath('//w:document/w:body//w:p',namespaces=ns)
        for p in paragraphs:
            st=p.find('w:pPr/w:pStyle',ns)
            if st is not None and st.get('{'+ns['w']+'}val','').lower().startswith('toc'):continue
            old=''.join(p.xpath('.//w:t/text()',namespaces=ns)); new=rewrite(old)
            # Renumber the two remaining experiment tables after removal of the test table.
            if old.startswith('Bảng 5.3. So sánh OCR'):new=old.replace('Bảng 5.3.','Bảng 5.2.',1)
            if old.startswith('Bảng 5.4. So sánh lý trình'):new=old.replace('Bảng 5.4.','Bảng 5.3.',1)
            if old!=new:
                begin=0; r=None
                for attempt in range(5):
                    search=doc.Range(begin,doc.Content.End)
                    found=search.Find.Execute(FindText=old[:180],Forward=True,Wrap=0,MatchCase=True,MatchWildcards=False)
                    assert found,old[:100]
                    candidate=search.Paragraphs(1).Range
                    if not str(candidate.Style.NameLocal).lower().startswith('toc'):
                        r=candidate; break
                    begin=candidate.End
                assert r is not None,old[:100]
                assert r.InlineShapes.Count==0
                doc.Range(r.Start,r.Start+len(old)).Text=new
                changed+=1
                print('Updated paragraph',changed,old[:45],flush=True)
        doc.Fields.Update(); doc.Repaginate()
        for toc in doc.TablesOfContents:toc.Update()
        doc.Repaginate()
        for toc in doc.TablesOfContents:toc.UpdatePageNumbers()
        content=doc.Content.Text
        assert not re.search(r'kiểm thử|kiem_thu|28 ca|hồi quy|11/11/2026|12/11/2026|16/10/2026',content,re.I)
        doc.Save()
        doc.ExportAsFixedFormat(str(TARGET.with_suffix('.pdf')),17,OpenAfterExport=False)
        print('UPDATED',changed,'paragraphs; PAGES',doc.ComputeStatistics(2),flush=True)
    finally:app.UndoRecord.EndCustomRecord()

def finish_file():
    import zipfile
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    w='{'+ns['w']+'}'
    with zipfile.ZipFile(TARGET) as z:files={n:z.read(n) for n in z.namelist()}
    root=E.fromstring(files['word/document.xml'])
    changed=0
    for p in root.findall('.//w:body//w:p',ns):
        st=p.find('w:pPr/w:pStyle',ns)
        if st is not None and st.get(w+'val','').lower().startswith('toc'):continue
        old=''.join(p.xpath('.//w:t/text()',namespaces=ns)); new=rewrite(old)
        if old.startswith('Bảng 5.3. So sánh OCR'):new=old.replace('Bảng 5.3.','Bảng 5.2.',1)
        if old.startswith('Bảng 5.4. So sánh lý trình'):new=old.replace('Bảng 5.4.','Bảng 5.3.',1)
        if new!=old:
            ts=p.findall('.//w:t',ns)
            ts[0].text=new
            for t in ts[1:]:t.text=''
            changed+=1
    files['word/document.xml']=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
    with zipfile.ZipFile(TARGET,'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in files.items():z.writestr(n,data)
    print('Finished remaining paragraphs:',changed,flush=True)

if __name__=='__main__':
    import sys
    if '--file' in sys.argv:finish_file()
    elif '--render' in sys.argv:
        import hoan_thien_bao_cao_bach as base
        base.OUT=TARGET.parent; base.NAME=TARGET.stem; base.render()
    else:main()
