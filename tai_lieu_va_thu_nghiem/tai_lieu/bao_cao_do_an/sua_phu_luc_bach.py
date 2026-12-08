"""Shorten appendices and apply the student's first-hand survey clarification."""
import json
import sys
import zipfile
from pathlib import Path
from lxml import etree as E
import hoan_thien_bao_cao_bach as base
import bien_tap_van_phong_bach as edit

HERE=Path(__file__).resolve().parent
OUT=HERE/'ban_sua_phu_luc'
OUT.mkdir(exist_ok=True)
NAME='Đồ án_LuongXuanBach_2221050484_Sua_phu_luc'
NS=edit.NS
W=edit.W
SOURCE=edit.OUT/(edit.NAME+'.docx')

APPENDIX=[
('heading1','PHỤ LỤC B. THÔNG TIN BỘ ẢNH VÀ TỆP THỰC NGHIỆM'),
('Normal','Phụ lục này ghi lại bộ ảnh, nhãn đối chiếu và các tệp kết quả dùng trong phần thực nghiệm. Các tỷ lệ nhận dạng và nhận xét được trình bày ở mục 5.4; hướng dẫn sử dụng sản phẩm được trình bày ở mục 5.6.'),
('heading2','B.1. Bộ ảnh và nhãn đối chiếu'),
('Normal','Bộ chính gồm 80 ảnh, có nhãn lý trình, ngày và mã làn. Tệp benchmark_ground_truth.json lưu nhãn lý trình theo phần đầu tên ảnh và nhãn ngày, làn theo nhóm tên tệp. Theo ghi chú của bộ nhãn, lý trình được đọc từ chữ trên ảnh; các giá trị được ghi theo nội dung nhìn thấy, không suy ra từ ảnh liền trước hoặc liền sau.'),
('Normal','Ví dụ, ảnh có phần đầu tên tệp 1785241874480 được gán lý trình km39+900; nhóm tên 178524187 có ngày 28-07-2026 và làn L1TT. Các thông tin này là nhãn để chấm kết quả, không phải đầu vào thay thế cho việc đọc chữ của bộ nhận dạng.'),
('Normal','Bộ bổ sung gồm 12 ảnh nằm ngoài bộ 80 ảnh. Nhãn được lưu trong holdout_labels.json và chỉ dùng để chấm lý trình; bộ này không chấm ngày và làn. Ví dụ, ảnh có phần đầu tên tệp 1785241874863 được gán lý trình km41+750. Vì phạm vi nhãn khác nhau, không gộp hai bộ để tính tỷ lệ đúng đồng thời cả ba trường.'),
('heading2','B.2. Tệp kết quả và lưu ý khi đối chiếu'),
('Normal','Trong thư mục tai_lieu_va_thu_nghiem/kiem_thu, tệp benchmark_ground_truth.json chứa nhãn bộ chính. Thư mục con benchmark_results chứa holdout_labels.json, comparison_final.json và comparison_holdout.json. Hai tệp comparison lưu kết quả trước và sau cải tiến, thời gian xử lý, số đúng, số sai, số chưa đọc được và dữ liệu theo từng ảnh.'),
('Normal','Mỗi tệp kết quả còn ghi mã băm của phiên bản nguồn để phân biệt các lần đo. Khi đo lại, cần giữ đúng bộ ảnh và nhãn, ghi phiên bản chương trình và lưu kết quả mới riêng. Mã nguồn hiện tại khác phiên bản trong hồ sơ benchmark; do đó số liệu ở mục 5.4 phản ánh phiên bản đã đo, không được xem là phép đo mới của phiên bản hiện tại.'),
('Normal','Nhật ký kiểm thử chức năng và thông tin môi trường nằm trong thư mục minh_chung của hồ sơ báo cáo, ở các tệp ket_qua_kiem_thu.txt và moi_truong_va_kiem_thu.json. Ảnh giao diện cùng tệp Bao_cao_Excel_minh_hoa.xlsx sử dụng dữ liệu minh họa, được tách biệt với các bộ ảnh dùng để đánh giá OCR.')
]

SURVEY=[
('Phần khảo sát được xây dựng từ bộ ảnh, quy trình mô tả',
 'Đề tài xuất phát từ công việc thực tế của bản thân em trong quá trình xử lý ảnh hiện trường thi công cầu đường. Em trực tiếp mở từng ảnh, đọc lý trình, ngày chụp và làn đường rồi đặt lại tên tệp bằng tay để phục vụ lưu trữ và tra cứu. Trong phạm vi tìm hiểu và các công cụ đã tiếp cận, em chưa tìm được ứng dụng phù hợp với quy trình đang thực hiện. Từ nhu cầu sử dụng của chính mình, em xây dựng ChainageTag để hỗ trợ những thao tác lặp lại này. Việc khảo sát được thực hiện thông qua trực tiếp tham gia công việc, quan sát cách xử lý hiện tại và phân tích các ảnh cần sử dụng.'),
('Nguồn khảo sát đầu tiên là ảnh hiện trường và bảng nhãn đi kèm.',
 'Nguồn khảo sát trực tiếp là quy trình xử lý ảnh trong công việc của em và các ảnh cần tổ chức, đặt tên. Từ đó, em xác định những thông tin phải đọc, cách lý trình và mã làn xuất hiện trên ảnh, cũng như các trường hợp chữ mờ hoặc nằm trên nền khó nhận dạng. Những đặc điểm này là cơ sở xác định đầu vào và yêu cầu của ứng dụng. Bộ ảnh có nhãn được sử dụng riêng để đối chiếu kết quả khi đánh giá OCR.'),
('Lược đồ SQLite cho biết mối liên hệ giữa ảnh, đợt khảo sát',
 'Từ các thao tác thực tế, em xác định nhu cầu quản lý ảnh theo dự án và đợt, kiểm tra kết quả đọc trước khi xuất và lưu lại những lần thay đổi thông tin. Khi xây dựng chương trình, các yêu cầu đó được cụ thể hóa bằng lược đồ SQLite và các môđun xử lý. Kết quả kiểm thử với dữ liệu minh họa được dùng để kiểm tra việc mở lại dữ liệu, sửa thông tin và xuất ảnh theo quy trình đã xác định.'),
('Do tài liệu đầu vào chưa có sơ đồ tổ chức',
 'Trong công việc đang thực hiện, em là người trực tiếp sử dụng công cụ để xử lý và tổ chức ảnh. Các vai trò dưới đây được mô tả theo nhiệm vụ thu thập, xử lý và tổng hợp ảnh; một người có thể đảm nhiệm nhiều nhiệm vụ. Vì phạm vi ứng dụng hiện tại phục vụ làm việc cục bộ và chưa có đăng nhập, các vai trò được thể hiện bằng một tác nhân Người dùng trên biểu đồ.'),
('Quy trình thủ công được sử dụng làm mô hình đối chiếu:',
 'Quy trình thủ công được mô tả từ cách em thực hiện công việc trước khi có công cụ hỗ trợ: tiếp nhận ảnh theo đợt, mở từng ảnh để đọc thông tin, nhập tên tệp rồi sao chép và tổng hợp kết quả. Các bước này giúp xác định thao tác nào có thể tự động hóa và thao tác nào vẫn cần người sử dụng kiểm tra. Báo cáo chưa đo thời gian hoàn thành toàn bộ quy trình thủ công, nên không đưa ra tỷ lệ tiết kiệm thời gian so với cách làm này.')
]

def replace_text(p,value):
    # These are plain body paragraphs; keep paragraph properties and bookmarks.
    assert p.find('.//w:drawing',NS) is None
    for r in list(p.findall('w:r',NS)):p.remove(r)
    E.SubElement(E.SubElement(p,W+'r'),W+'t').text=value

def build():
    with zipfile.ZipFile(SOURCE) as z:files={n:z.read(n) for n in z.namelist()}
    root=E.fromstring(files['word/document.xml']); body=root.find('w:body',NS)
    heading=next(p for p in body.findall('w:p',NS)
        if edit.text(p).startswith('PHỤ LỤC B.') and
        p.find('w:pPr/w:pStyle',NS).get(W+'val').lower()=='heading1')
    position=body.index(heading)
    for element in list(body)[position:]:
        if element.tag!=W+'sectPr':body.remove(element)
    for offset,(style,value) in enumerate(APPENDIX):
        p=edit.paragraph(value)
        if style!='Normal':
            pp=p.find('w:pPr',NS)
            pp.find('w:pStyle',NS).set(W+'val',style)
            pp.remove(pp.find('w:ind',NS)); pp.remove(pp.find('w:spacing',NS))
        body.insert(position+offset,p)
    found=[]
    for p in body.findall('w:p',NS):
        s=edit.text(p)
        for prefix,value in SURVEY:
            if s.startswith(prefix):replace_text(p,value); found.append(prefix); break
    assert len(found)==len(SURVEY),found
    plain=' '.join(body.xpath('.//w:t/text()',namespaces=NS))
    assert 'chưa có biên bản phỏng vấn' not in plain
    files['word/document.xml']=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
    with zipfile.ZipFile(OUT/(NAME+'.docx'),'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in files.items():z.writestr(n,data)
    print('BUILT',OUT/(NAME+'.docx'),flush=True)

if __name__=='__main__':
    if '--render' in sys.argv:
        base.OUT=OUT; base.NAME=NAME; base.render()
    else:build()
