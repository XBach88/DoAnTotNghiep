"""Complete the student's five-chapter report without modifying the uploaded original."""
import copy
import importlib.util
import json
import re
import sys
import zipfile
from pathlib import Path
from lxml import etree as E
from report_writer import Report, NS, node
import noi_dung_chuong_1_3 as early
import noi_dung_chuong_4 as analysis
import noi_dung_chuong_5 as design
import noi_dung_chuong_6 as product

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / 'ban_hoan_thien_bach'
OUT.mkdir(exist_ok=True)
NAME = 'Đồ án_LuongXuanBach_2221050484_Hoan_thien'
SRC = HERE.parent / 'Đồ án_LuongXuanBach_2221050484.docx'
IMAGES = HERE / 'anh_ban_goc'
with zipfile.ZipFile(SRC) as z:
    original = E.fromstring(z.read('word/document.xml'))
PARAS = original.findall('w:body/w:p', NS)

def text(p):
    return ''.join(p.xpath('.//w:t/text()', namespaces=NS)).strip()

def img(i):
    return next(IMAGES.glob(str(i) + '_image*'))

class StudentReport(Report):
    def __init__(self):
        super().__init__(OUT)
        self.mapping = False
        self.skip_chapter = False

    def fix(self, value):
        if not isinstance(value, str) or not self.mapping:
            return value
        value = re.sub(r'(?i)(chương\s+)([456])', lambda m: m[1]+str(int(m[2])-1), value)
        value = re.sub(r'(mục\s+)([456])(?=\.)', lambda m: m[1]+str(int(m[2])-1), value)
        value = value.replace('28 kiểm tra đạt', '28 ca kiểm thử đạt trong hồ sơ ngày 11/11/2026')
        return value

    def paragraph(self, value='', *args, **kwargs):
        return super().paragraph(self.fix(value), *args, **kwargs)
    p = paragraph

    def heading(self, level, value):
        # Mapping happens once here; inherited paragraph would otherwise map twice.
        active = self.mapping
        value = self.fix(value)
        if active:
            value = re.sub(r'^[456](?=\.)', lambda m: str(int(m[0])-1), value)
        self.mapping = False
        result = super().heading(level, value)
        self.mapping = active
        return result
    h = heading

    def chapter(self, number, title):
        if self.skip_chapter:
            return
        self.chapter_number = str(number-1 if self.mapping else number)
        active = self.mapping
        self.mapping = False
        self.h(1, f'CHƯƠNG {self.chapter_number}. {title.upper()}')
        self.mapping = active

    def table(self, title, headers, rows, widths=None):
        title = self.fix(title)
        headers = [self.fix(x) for x in headers]
        rows = [[self.fix(x) for x in row] for row in rows]
        active = self.mapping
        self.mapping = False
        result = super().table(title, headers, rows, widths)
        self.mapping = active
        return result

    def figure(self, path, title, note='', max_height=7.4):
        replacements = {'01_phan_cap_chuc_nang':298, '02_dfd_ngu_canh':394,
                        '04_dfd_muc_2_1':409, '05_dfd_muc_2_2':412,
                        '06_dfd_muc_2_3':414, '07_dfd_muc_2_4':416,
                        '08_dfd_muc_2_5':418, '09_mo_hinh_thuc_the_lien_ket':420}
        stem = Path(path).stem
        if stem in ('03_dfd_muc_1_a','03_dfd_muc_1_b','03_dfd_muc_1'):
            if stem == '03_dfd_muc_1_b':
                return
            for n, idx in enumerate((398,400,402,404,406),1):
                super().figure(img(idx), f'Biểu đồ luồng dữ liệu mức đỉnh – nhóm chức năng {n}',
                    'Các hình mức đỉnh là những phần của cùng một DFD; tác nhân và kho dữ liệu được lặp lại để dễ đọc.', max_height=4.2)
            return
        if stem in replacements:
            path = img(replacements[stem])
            note = note.replace('D1–D6', 'các kho dữ liệu')
        active = self.mapping
        title, note = self.fix(title), self.fix(note)
        self.mapping = False
        result = super().figure(path,title,note,max_height)
        self.mapping = active
        return result

def front(r):
    def centered(s, size=28, bold=False, after=180):
        p=r.p(s,bold=bold)
        pp=p.find('w:pPr',NS)
        node(pp,'w:jc',{'w:val':'center'})
        node(pp,'w:spacing',{'w:after':after,'w:line':360,'w:lineRule':'exact'})
        for run in p.findall('w:r',NS):
            node(run.find('w:rPr',NS),'w:sz',{'w:val':size})
        return p
    for cover in range(2):
        if cover:
            p=r.p('')
            node(p.find('w:pPr',NS),'w:pageBreakBefore')
        centered('BỘ GIÁO DỤC VÀ ĐÀO TẠO')
        centered('TRƯỜNG ĐẠI HỌC MỎ - ĐỊA CHẤT',bold=True)
        centered('────────────────────')
        # Preserve the student's university emblem, without a figure caption.
        before=len(r.body)
        Report.figure(r,img(5),'',max_height=1.25)
        r.body.remove(r.body[-1])
        r.counts[(r.chapter_number,'figure')]-=1
        centered('ĐỒ ÁN TỐT NGHIỆP',32,True,600)
        centered('CHUYÊN NGÀNH: KHOA HỌC MÁY TÍNH',28,True,450)
        centered('XÂY DỰNG ỨNG DỤNG TỰ ĐỘNG NHẬN DẠNG VÀ ĐẶT TÊN ẢNH HIỆN TRƯỜNG THI CÔNG CẦU ĐƯỜNG SỬ DỤNG KỸ THUẬT OCR',28,True,900)
        centered('Sinh viên thực hiện: LƯƠNG XUÂN BÁCH',26)
        centered('Mã sinh viên: 2221050484',26)
        centered('Lớp: DCCTCT 67-07B',26)
        centered('Giảng viên hướng dẫn: ThS. Đặng Văn Nam',26,after=1600)
        centered('HÀ NỘI, 2026',26,True,0)
    r.h(1,'LỜI CẢM ƠN')
    for i in range(52,58):
        r.p(text(PARAS[i]).replace('của cô','của thầy'))
    r.p('Hà Nội, năm 2026',italic=True)
    r.p('Sinh viên: Lương Xuân Bách – 2221050484',bold=True)
    for title, instruction in [('MỤC LỤC',' TOC \\o "1-3" \\h \\z \\u '),
                               ('DANH MỤC HÌNH ẢNH',' TOC \\t "FigureCaption,1" \\h \\z '),
                               ('DANH MỤC BẢNG BIỂU',' TOC \\t "TableCaption,1" \\h \\z ')]:
        r.h(1,title)
        p=r.p('')
        field=node(p,'w:fldSimple',{'w:instr':instruction})
        node(node(field,'w:r'),'w:t',text='Danh mục được cập nhật tự động khi hoàn thiện bản in.')
    r.h(1,'DANH MỤC TỪ VIẾT TẮT')
    # Front matter tables deliberately do not enter the numbered table list.
    r.table('Các thuật ngữ sử dụng trong báo cáo',['Viết tắt','Tên đầy đủ / ý nghĩa'],[
        ['OCR','Optical Character Recognition – nhận dạng ký tự quang học'],
        ['CSDL','Cơ sở dữ liệu'],['BFD','Business Function Diagram – biểu đồ phân cấp chức năng'],
        ['DFD','Data Flow Diagram – biểu đồ luồng dữ liệu'],['ER','Entity–Relationship – mô hình thực thể liên kết'],
        ['GUI','Graphical User Interface – giao diện đồ họa'],['CPU','Central Processing Unit – bộ xử lý trung tâm'],
        ['GPU','Graphics Processing Unit – bộ xử lý đồ họa'],['EXIF','Exchangeable Image File Format – siêu dữ liệu ảnh'],
        ['SQL','Structured Query Language – ngôn ngữ truy vấn có cấu trúc'],['JSON','JavaScript Object Notation – định dạng trao đổi dữ liệu'],
        ['ROI','Region of Interest – vùng quan tâm'],['UTC','Coordinated Universal Time – giờ quốc tế phối hợp'],
        ['PK / FK','Primary Key / Foreign Key – khóa chính / khóa ngoại'],['GT','Ground truth – nhãn đối chiếu được xác lập trước phép đo']])
    for p in reversed(list(r.body)):
        if p.tag.endswith('}p') and text(p).startswith('Bảng '):
            for t in p.findall('.//w:t',NS): t.text='Các thuật ngữ sử dụng trong báo cáo'
            p.find('w:pPr/w:pStyle',NS).set('{'+NS['w']+'}val','Normal')
            break
    r.counts.clear()

def chapter_one(r):
    r.chapter(1,'Tổng quan về đề tài')
    substitutions={
        123:'Trong công tác thi công và giám sát đường bộ, ảnh hiện trường là nguồn tư liệu hỗ trợ theo dõi tiến độ và đối chiếu hồ sơ. Ảnh cần được tổ chức theo vị trí lý trình, thời điểm và làn đường để người phụ trách có thể tìm lại khi cần. Khi mỗi đợt khảo sát có nhiều ảnh, việc quản lý bằng tên mặc định của thiết bị trở nên khó khăn; số lượng ảnh tiếp tục tăng khi cùng một đoạn tuyến được khảo sát ở nhiều thời điểm.',
        126:'Nhiều ảnh trong bộ dữ liệu của đề tài chứa chữ phủ trên ảnh thể hiện lý trình, ngày chụp và làn đường. Ngoài ra, một số ảnh có ngày chụp trong siêu dữ liệu EXIF. Đây là cơ sở để áp dụng OCR trích xuất văn bản, kết hợp quy tắc chuẩn hóa và bước kiểm tra của người dùng trước khi tạo tên ảnh.',
        127:'EasyOCR cung cấp khả năng nhận dạng văn bản từ ảnh và tích hợp vào chương trình Python [4]. Sau khi đã cài các thư viện và có tệp mô hình, quá trình nhận dạng có thể chạy cục bộ. Đề tài kết hợp kết quả đọc với kiểm tra định dạng, xác minh vùng ảnh và đối chiếu các lần đọc; trường hợp không đủ căn cứ được chuyển cho người sử dụng kiểm tra thay vì tự đoán một giá trị.',
        129:'Đề tài là cơ hội vận dụng kiến thức xử lý ảnh, nhận dạng văn bản, phân tích hệ thống và xây dựng phần mềm desktop vào một bài toán cụ thể. Sản phẩm được triển khai và kiểm tra trong môi trường phát triển của đồ án; khả năng áp dụng rộng hơn cần tiếp tục được đánh giá trên nhiều thiết bị và nguồn ảnh.',
        132:'MT01 – Tổ chức dữ liệu: quản lý dự án và đợt khảo sát, lưu kết quả và mở lại phiên làm việc.',
        133:'MT02 – Nhận dạng và hiệu chỉnh: trích xuất lý trình, ngày và làn bằng OCR/EXIF; hiển thị thông tin cần kiểm tra và cho phép sửa trực tiếp.',
        134:'MT03 – Xuất ảnh: tạo tên theo quy tắc lựa chọn, sao chép sang thư mục kết quả và giữ nguyên tệp nguồn.',
        135:'MT04 – Truy vết: lưu lịch sử xử lý, bản chụp dữ liệu và kết quả từng lần xuất.',
        136:'MT05 – Báo cáo: xuất Excel, tổng hợp dữ liệu và đối chiếu số lượng ảnh theo lý trình–làn giữa hai đợt cùng dự án. MT06 – Phân tích, thiết kế và đánh giá: hoàn thiện các mô hình chức năng/dữ liệu, thiết kế môđun và đánh giá bằng hồ sơ kiểm thử, thực nghiệm có căn cứ.',
        146:'Phạm vi nội dung gồm nhận dạng ảnh JPG/JPEG/PNG, quản lý thông tin ảnh theo dự án và đợt, hiệu chỉnh kết quả, tạo tên, xuất bản sao, tra cứu lịch sử và lập báo cáo Excel. Hệ thống chạy cục bộ trên Windows, sử dụng SQLite để lưu thông tin; không bao gồm đồng bộ đám mây, tài khoản nhiều người dùng hoặc đánh giá chất lượng thi công từ nội dung ảnh.',
        149:'Chương 1 – Tổng quan về đề tài: lý do lựa chọn, mục tiêu, nội dung nghiên cứu và phạm vi thực hiện.',
        150:'Chương 2 – Cơ sở lý thuyết và công nghệ: kiến trúc desktop, OCR, Python, các thư viện và cơ sở lựa chọn công nghệ.',
        151:'Chương 3 – Phân tích hệ thống: khảo sát nghiệp vụ, xác định yêu cầu, phân cấp chức năng, luồng dữ liệu và mô hình dữ liệu.',
        152:'Chương 4 – Thiết kế hệ thống: thiết kế tổng thể, giao diện, kiểm soát, tệp dữ liệu và các môđun chương trình.',
        153:'Chương 5 – Sản phẩm và kết quả thực nghiệm: môi trường triển khai, giao diện, quy trình sử dụng, kết quả kiểm thử và đánh giá OCR.',
    }
    for i in range(122,156):
        s=substitutions.get(i,text(PARAS[i]))
        if re.match(r'1\.\d+\.',s):r.h(2,s)
        elif s:r.p(s.replace('hoạt động hoàn toàn offline','hoạt động cục bộ sau khi đã chuẩn bị mô hình').replace('Đánh giá hiệu quả thực tế của ứng dụng so với phương pháp đổi tên thủ công truyền thống.','Đánh giá chức năng và kết quả nhận dạng trên dữ liệu có nhãn.'))

def chapter_two(r):
    r.chapter(2,'Cơ sở lý thuyết và công nghệ')
    captions={193:'Ngôn ngữ lập trình Python',199:'Thư viện EasyOCR',212:'Chuẩn bị và làm sạch dữ liệu trong thử nghiệm lựa chọn OCR',215:'Lấy mẫu ảnh theo nhóm làn trong notebook',217:'Đoạn chương trình chạy hai bộ nhận dạng trên cùng ảnh',222:'Ví dụ kết quả đọc của EasyOCR và Tesseract trong bản thảo',224:'Biểu đồ so sánh hai bộ nhận dạng trên mẫu 100 ảnh trong bản thảo',228:'PyTorch và TorchVision',242:'Thư viện NumPy',249:'Thư viện CustomTkinter',255:'SQLite',276:'Thư viện openpyxl'}
    replacements={
        170:'Dữ liệu có thể được lưu cục bộ dưới dạng tệp hoặc cơ sở dữ liệu nhúng.',
        173:'ChainageTag được xây dựng theo kiến trúc ứng dụng độc lập (standalone application). Các môđun giao diện, nghiệp vụ và truy cập dữ liệu được tổ chức trong cùng một chương trình chạy trên máy cá nhân [2].',
        175:'Mã nguồn được chia thành ba nhóm trách nhiệm: giao diện người dùng, xử lý nghiệp vụ và truy cập tệp/cơ sở dữ liệu. Việc phân chia theo trách nhiệm giúp thay đổi cách nhận dạng hoặc xuất báo cáo mà không phải viết lại toàn bộ giao diện.',
        179:'Kết quả nhận dạng được chuyển về bảng thông tin ảnh để người sử dụng theo dõi.',
        181:'Chương trình sao chép ảnh sang thư mục kết quả theo tên đã kiểm tra; ảnh nguồn được giữ nguyên.',
        183:'Python là ngôn ngữ lập trình được sử dụng để triển khai các môđun của ChainageTag. Cú pháp rõ ràng, thư viện phong phú và khả năng tích hợp giao diện, xử lý ảnh, OCR và SQLite giúp đề tài xây dựng toàn bộ quy trình trong cùng môi trường.',
        184:'Trong đề tài, phiên bản môi trường được ghi cụ thể tại Chương 5 để phục vụ tái lập kết quả. Việc lựa chọn phiên bản cần tương thích đồng thời với PyTorch, EasyOCR và các thư viện giao diện.',
        198:'EasyOCR do JaidedAI phát triển, cung cấp mô hình phát hiện và nhận dạng văn bản cho nhiều ngôn ngữ [4]. Chương trình sử dụng thư viện để lấy văn bản cùng thông tin vùng chữ, sau đó áp dụng quy tắc nghiệp vụ riêng để trích xuất các trường cần thiết.',
        203:'Nhận dạng đa ngôn ngữ: lựa chọn danh sách ngôn ngữ phù hợp khi khởi tạo bộ đọc.',
        211:'Bản thảo ban đầu trình bày thử nghiệm lựa chọn OCR từ bộ dữ liệu sau làm sạch gồm 2.332 bản ghi và một mẫu 100 ảnh. Các hình dưới đây được giữ từ bản thảo; notebook SoSanhOCR.ipynb mô tả cách lấy mẫu theo nhóm làn với hạt giống ngẫu nhiên 42 [11]. Notebook hiện không lưu đầu ra các ô, vì vậy số liệu trên hình được trình bày như kết quả thử nghiệm ban đầu, tách biệt với bộ benchmark 80 ảnh và 12 ảnh có dữ liệu chi tiết tại Chương 5.',
        213:'Mẫu được lấy theo từng nhóm làn, với số lượng tối đa phụ thuộc số ảnh có trong từng nhóm. Sau khi lấy mẫu, thứ tự được xáo trộn bằng cùng hạt giống để có thể lặp lại cách chọn khi dùng cùng bộ dữ liệu.',
        216:'Hai bộ nhận dạng được gọi trên cùng ảnh; đầu ra được đưa qua hàm trích xuất lý trình và ngày trước khi so sánh với nhãn chuẩn.',
        219:'Ví dụ trong hình cho thấy đầu ra văn bản thô của hai bộ nhận dạng khác nhau. Một trường hợp minh họa không đủ để suy ra chất lượng trên toàn bộ tập ảnh.',
        220:'Kết quả EasyOCR trong ví dụ chứa thông tin thuận lợi hơn cho bước trích xuất lý trình.',
        221:'Kết quả Tesseract trong ví dụ chưa trùng nhãn mong đợi với cấu hình đang sử dụng; điều này không đồng nghĩa thư viện không phù hợp với mọi loại ảnh.',
        223:'Biểu đồ trong bản thảo tổng hợp tỷ lệ nhận đúng lý trình và ngày của mẫu đã thử nghiệm. Kết quả phụ thuộc bộ ảnh, bước tiền xử lý và cấu hình của từng bộ nhận dạng.',
        225:'EasyOCR được lựa chọn cho ChainageTag dựa trên khả năng tích hợp Python, đầu ra vùng chữ và kết quả thử nghiệm ban đầu phù hợp với ảnh của đề tài. Việc đánh giá các cải tiến trong quy trình xử lý được trình bày riêng ở Chương 5; không gộp các bộ dữ liệu khác nhau để tính một tỷ lệ chung.',
        252:'Trong mã nguồn thực tế, bảng kết quả sử dụng các hàng gồm nhãn và ô nhập CustomTkinter, kết hợp AdaptiveTable để điều chỉnh bố cục. Các cửa sổ lịch sử dùng bảng danh sách; hộp thoại chọn tệp và thông báo hỗ trợ tương tác với hệ điều hành. Nhờ vậy, người dùng có thể sửa dữ liệu ngay tại từng ảnh [2].',
        254:'2.9. SQLite',
        256:'SQLite là hệ quản trị cơ sở dữ liệu nhúng được sử dụng trong ChainageTag qua môđun sqlite3. Chương trình lưu dữ liệu nghiệp vụ trong một tệp cục bộ, không cần triển khai máy chủ cơ sở dữ liệu riêng. Quyền truy cập trong phạm vi ứng dụng phụ thuộc tài khoản hệ điều hành và quyền đối với tệp [7], [8].',
        257:'Việc lựa chọn SQLite phù hợp với phạm vi một người sử dụng trên máy cá nhân. Ảnh nguồn và ảnh xuất nằm ngoài cơ sở dữ liệu; SQLite lưu đường dẫn, thông tin trích xuất, thiết lập và lịch sử. Cách tổ chức này giúp mở lại một đợt mà không cần nhận dạng lại toàn bộ ảnh.',
        259:'Các thay đổi có liên quan được đặt trong giao dịch để có thể hoàn tất hoặc hoàn tác cùng nhau. Thao tác sao chép tệp ảnh nằm ngoài giao dịch SQLite, vì vậy lịch sử xuất cần trạng thái riêng để phản ánh tình huống gián đoạn.',
        262:'Khóa chính, khóa ngoại và ràng buộc duy nhất hỗ trợ bảo đảm tính nhất quán. Ứng dụng bật kiểm tra khóa ngoại trên mỗi kết nối bằng PRAGMA foreign_keys = ON [7].',
        263:'Các bảng projects, surveys, images, events, exports và export_items biểu diễn dự án, đợt, ảnh và lịch sử. Thiết kế chi tiết được trình bày trong Chương 3 và Chương 4.',
        264:'Lựa chọn cơ sở dữ liệu cần xét cách truy cập thực tế và khả năng sao lưu, không chỉ dung lượng tối đa mà phần mềm có thể hỗ trợ.',
        265:'Tích hợp trong chương trình',266:'Môđun sqlite3 cung cấp kết nối, truy vấn tham số hóa và quản lý giao dịch.',
        267:'Các chỉ mục được tạo để hỗ trợ truy xuất lịch sử theo ảnh và theo đợt. Hiệu năng trên tập dữ liệu lớn vẫn cần được đo trong thử nghiệm mở rộng.',
        268:'Các trường JSON giữ dữ liệu linh hoạt và bản chụp tại thời điểm xử lý.',269:'Khi sao lưu cần sao chép tệp cơ sở dữ liệu cùng các thư mục ảnh liên quan.',
        270:'Việc thay đổi vị trí ảnh có thể làm đường dẫn đã lưu mất hiệu lực; ứng dụng kiểm tra sự tồn tại của tệp khi lập báo cáo.',
        272:'Trong phạm vi đồ án, môi trường triển khai và kiểm tra là Windows. Khả năng sử dụng trên hệ điều hành khác cần được kiểm chứng riêng.',
        275:'2.10. openpyxl',
        277:'openpyxl là thư viện Python hỗ trợ đọc và ghi tệp bảng tính Office Open XML [10]. Trong ChainageTag, thư viện được dùng để tạo báo cáo .xlsx từ dữ liệu SQLite và tình trạng tệp ảnh tại thời điểm xuất.',
        285:'Việc tạo tệp Excel bằng openpyxl không yêu cầu khởi chạy Microsoft Excel.',
        286:'Chương trình ghi trực tiếp các bảng dữ liệu và định dạng bằng openpyxl; pandas được sử dụng trong notebook nghiên cứu, không phải thành phần bắt buộc của quy trình xuất báo cáo hiện tại.',
    }
    skip={194,200,258,260,261,271,279,280}
    for i in range(165,287):
        if i in skip:continue
        if i in captions:
            note='Hình được giữ từ bản báo cáo gốc của sinh viên.' if i in (212,215,217,222,224) else ''
            r.figure(img(i),captions[i],note,max_height=3.7 if i in (212,215,217,222,224) else 1.15)
        s=replacements.get(i,text(PARAS[i]))
        if not s:continue
        s=s.replace('người dung','người dùng').replace('window, macOS, linux','Windows, macOS, Linux').replace('Matplotlip','Matplotlib').replace('miến phí','miễn phí').replace('Pytorch','PyTorch').replace('Pillow – Pil','Pillow – PIL').replace('Numpy','NumPy').replace('Custom Tkinter','CustomTkinter')
        if i in (238,245):s=s.replace('OpenCV','NumPy' if i==238 else 'thư viện nhận dạng')
        if re.match(r'2\.\d+\.',s):r.h(2,s)
        else:r.p(s.lstrip('+ ').lstrip('- '))
    r.h(2,'2.11. Cơ sở trích xuất thông tin và đánh giá kết quả')
    r.p('OCR chuyển vùng chữ trong ảnh thành văn bản, nhưng văn bản chưa phải dữ liệu nghiệp vụ hoàn chỉnh. ChainageTag cần nhận biết lý trình, ngày và mã làn, chuẩn hóa cách biểu diễn rồi kiểm tra tính nhất quán. Lỗi ở một ký tự của lý trình có thể chuyển ảnh sang vị trí khác trong báo cáo, vì vậy chất lượng bước trích xuất quan trọng không kém chất lượng nhận dạng chữ.')
    r.p('Lý trình dạng kmK+M được quy đổi về số mét bằng L = 1000 × K + M. Ví dụ km45+500 được quy đổi thành 45.500 m. Khóa đối chiếu dùng cặp (L, mã làn chuẩn hóa); ngày chụp là thông tin mô tả và không nằm trong khóa để có thể so sánh cùng vị trí giữa các đợt khác ngày.')
    r.p('Vùng quan tâm là phần ảnh có khả năng chứa chữ cần đọc. Cắt vùng phù hợp giúp giảm lượng nền không liên quan, nhưng cắt sai có thể bỏ mất ký tự. Các biến đổi độ sáng, tương phản hoặc kích thước chỉ hỗ trợ việc đọc; kết quả sau biến đổi vẫn phải được kiểm tra về định dạng và sự đồng thuận của các ứng viên.')
    r.p('Cần phân biệt độ tin cậy do bộ nhận dạng trả về với tỷ lệ đúng đo trên dữ liệu có nhãn. Điểm tin cậy cao không tự bảo đảm đúng lý trình. Khi có nhiều kết quả hợp lệ nhưng khác nhau, hướng xử lý thận trọng là để người sử dụng kiểm tra ảnh thay vì lựa chọn theo thứ tự xuất hiện.')
    r.table('Các chỉ tiêu đánh giá sử dụng trong đề tài',['Chỉ tiêu','Cách tính và ý nghĩa'],[
        ['Tỷ lệ đúng lý trình','Số ảnh có lý trình trùng nhãn chuẩn / tổng số ảnh có nhãn lý trình.'],
        ['Số kết quả sai được chấp nhận','Số ảnh có lý trình không rỗng nhưng khác nhãn chuẩn.'],
        ['Số ảnh cần kiểm tra','Số ảnh chưa trả được lý trình; được tách khỏi nhóm sai được chấp nhận.'],
        ['Tỷ lệ đúng đồng thời','Số ảnh đúng cả lý trình, ngày và làn / số ảnh có đủ ba nhãn.'],
        ['Thời gian xử lý trung bình','Tổng thời gian quét / số ảnh; ghi riêng thời gian nạp mô hình.']])
    r.h(2,'2.12. Kết luận lựa chọn công nghệ')
    r.p('Python được chọn làm ngôn ngữ chung để kết nối các thành phần. EasyOCR đảm nhiệm nhận dạng, Pillow và NumPy hỗ trợ thao tác ảnh, CustomTkinter/Tkinter đảm nhiệm tương tác, SQLite lưu thông tin và lịch sử, còn openpyxl tạo báo cáo. Các thành phần phối hợp trong kiến trúc desktop cục bộ phù hợp với phạm vi đề tài [2], [4]–[10].')
    r.p('Lựa chọn này tận dụng mô hình đã huấn luyện và các thư viện sẵn có, giúp tập trung vào xử lý nghiệp vụ ảnh hiện trường. Đổi lại, chất lượng kết quả phụ thuộc dữ liệu đầu vào và cấu hình, môi trường cần chuẩn bị mô hình trước khi sử dụng ngoại tuyến, còn người dùng vẫn phải kiểm tra các trường hợp không rõ. Các giới hạn đó được đưa vào phân tích yêu cầu và thiết kế kiểm soát ở các chương tiếp theo.')

def survey(r):
    r.h(2,'3.1. Khảo sát nghiệp vụ và yêu cầu hệ thống')
    r.p('Phần khảo sát được xây dựng từ bộ ảnh, quy trình mô tả trong hồ sơ đề tài và mã nguồn ứng dụng. Báo cáo chưa có biên bản phỏng vấn hoặc số liệu khảo sát tại một đơn vị thi công cụ thể; vì vậy các vai trò dưới đây mô tả trách nhiệm nghiệp vụ cần hỗ trợ, không khẳng định cơ cấu tổ chức của một doanh nghiệp đã được khảo sát.')
    # Reuse the existing evidence-based survey while keeping the student's chapter order.
    temp=Report(OUT)
    early.build(temp)
    active=False
    for el in list(temp.body):
        s=text(el)
        if s.startswith('CHƯƠNG 2.'):
            active=True; continue
        if s.startswith('CHƯƠNG 3.'):
            break
        if active:
            if 'file Word' in s or 'tài liệu mẫu' in s:
                continue
            el=copy.deepcopy(el)
            for t in el.findall('.//w:t',NS):
                if t.text:
                    t.text=re.sub(r'^2\.(\d+)\.',r'3.1.\1.',t.text)
                    t.text=t.text.replace('Bảng 2.','Bảng 3.')
            pp=el.find('w:pPr',NS)
            if pp is not None:
                st=pp.find('w:pStyle',NS)
                if st is not None and st.get('{'+NS['w']+'}val') in ('Heading2','Heading3'):
                    st.set('{'+NS['w']+'}val','Heading'+str(int(st.get('{'+NS['w']+'}val')[-1])+1))
            r.body.append(el)
    # Count imported numbered captions so the rest of chapter 3 stays consecutive.
    r.counts[('3','table')]=sum(1 for p in r.body.findall('w:p',NS) if text(p).startswith('Bảng 3.'))

def load_model():
    folder=HERE.parent/'phan_tich_he_thong'
    sys.path.insert(0,str(folder))
    spec=importlib.util.spec_from_file_location('analysis_model_student',folder/'tao_chuong_phan_tich.py')
    model=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    model.ASSETS=HERE/'bieu_do'
    return model

def postprocess(path):
    with zipfile.ZipFile(path) as z: files={n:z.read(n) for n in z.namelist()}
    body=E.fromstring(files['word/document.xml'])
    # Adjust generated analysis sections after the survey subsection.
    in_analysis=False
    for p in body.findall('w:body/w:p',NS):
        s=text(p)
        if s.startswith('3.1. Phân tích hệ thống về chức năng'):in_analysis=True
        if s.startswith('CHƯƠNG 4.'):in_analysis=False
        if in_analysis:
            for t in p.findall('.//w:t',NS):
                if t.text:t.text=re.sub(r'^3\.([12])(?=\.)',lambda m:'3.'+str(int(m[1])+1),t.text)
    for t in body.findall('.//w:t',NS):
        if t.text:
            t.text=t.text.replace('trong mục 3.2.','trong mục 3.3.')
            t.text=t.text.replace('MT06 – Phân tích, thiết kế','MT06 – Phân tích, thiết kế và đánh giá')
            t.text=t.text.replace('Ngày truy cập: 11/11/2026','Ngày truy cập: 12/11/2026')
    # Refresh source-specific end matter mapping; never retain a six-chapter index.
    for table in body.findall('w:body/w:tbl',NS):
        for tr in table.findall('w:tr',NS):
            cells=tr.findall('w:tc',NS)
            if len(cells)!=2:continue
            label=text(cells[0])
            replacement=None
            if label.startswith('Khảo sát:'): replacement='Chương 3, mục 3.1.'
            elif label.startswith('Lý thuyết,'): replacement='Chương 2, các mục 2.1–2.12.'
            elif label.startswith('Phân tích hướng'):replacement='Chương 3, các mục 3.2 và 3.3.'
            elif label.startswith('Thiết kế tổng'):replacement='Chương 4, các mục 4.1–4.3.'
            elif label.startswith('Giao diện và kết quả'):replacement='Chương 5, các mục 5.1–5.6.'
            if replacement:
                ts=cells[1].findall('.//w:t',NS)
                for t in ts:t.text=''
                ts[0].text=replacement
    files['word/document.xml']=E.tostring(body,encoding='UTF-8',xml_declaration=True,standalone=True)
    footer=E.fromstring(files['word/footer1.xml'])
    footer.find('.//w:t',NS).text='Lương Xuân Bách – DCCTCT 67-07B'
    files['word/footer1.xml']=E.tostring(footer,encoding='UTF-8',xml_declaration=True,standalone=True)
    # Images inherited from the original include JPEG extensions.
    ct=E.fromstring(files['[Content_Types].xml'])
    E.SubElement(ct,'{http://schemas.openxmlformats.org/package/2006/content-types}Default',Extension='jpeg',ContentType='image/jpeg')
    files['[Content_Types].xml']=E.tostring(ct,encoding='UTF-8',xml_declaration=True,standalone=True)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in files.items():z.writestr(n,data)

def build():
    r=StudentReport()
    front(r)
    chapter_one(r)
    chapter_two(r)
    r.chapter(3,'Phân tích hệ thống')
    survey(r)
    model=load_model()
    r.mapping=True
    r.skip_chapter=True
    analysis.build(r,model)
    r.skip_chapter=False
    design.build(r,model)
    product.build(r,model,ROOT,HERE)
    r.mapping=False
    # The final chapter is the product chapter requested by the student.
    for p in r.body.findall('w:p',NS):
        if text(p).startswith('CHƯƠNG 5.'):
            for t in p.findall('.//w:t',NS):t.text='CHƯƠNG 5. SẢN PHẨM VÀ KẾT QUẢ THỰC NGHIỆM'
    r.h(2,'5.6. Quy trình vận hành sản phẩm')
    r.p('Một phiên làm việc hoàn chỉnh bắt đầu từ lựa chọn dự án và đợt, kết thúc khi dữ liệu đã được lưu, các ảnh kết quả được kiểm tra và báo cáo Excel được tạo nếu cần. Các bước dưới đây kết nối các màn hình ở mục 5.2 thành một quy trình sử dụng liên tục.')
    r.table('Quy trình vận hành và điểm kiểm tra',['Giai đoạn','Thao tác','Điểm kiểm tra'],[
        ['Chuẩn bị','Cài thư viện và chuẩn bị mô hình; mở ứng dụng.','Kiểm tra cửa sổ khởi động, quyền đọc/ghi thư mục và dung lượng trống.'],
        ['Chọn phạm vi','Tạo/chọn dự án, tạo/chọn đợt rồi mở.','Xác nhận đúng tên dự án và đợt trước khi bổ sung ảnh.'],
        ['Tiếp nhận ảnh','Chọn thư mục nguồn, bắt đầu quét.','Theo dõi số ảnh mới và tiến độ; ảnh ở thư mục con không được duyệt đệ quy.'],
        ['Hiệu chỉnh','Mở ảnh nguồn, sửa lý trình/ngày/làn.','Kiểm tra từng trường; trạng thái OCR không thay thế việc duyệt dữ liệu.'],
        ['Tạo tên','Chọn thứ tự và các thành phần tên.','Xem lại tên dự kiến trước khi xuất; đuôi tệp theo ảnh đầu vào.'],
        ['Xuất ảnh','Chọn thư mục đích và xác nhận xuất.','Kiểm tra tên thực tế, hậu tố tránh trùng và số ảnh thất bại.'],
        ['Báo cáo','Chọn đợt tham chiếu nếu cần, xuất Excel.','Đọc riêng ảnh thiếu khóa, thiếu số lượng và mất tệp.'],
        ['Kết thúc','Lưu thông tin, đóng ứng dụng và sao lưu.','Sao lưu cơ sở dữ liệu cùng ảnh; kiểm tra đường dẫn khi phục hồi.']])
    r.h(3,'5.6.1. Xử lý các tình huống thường gặp')
    r.p('Nếu mở lại đợt nhưng không thấy ảnh nguồn, trước tiên kiểm tra tệp có bị di chuyển hoặc đổi tên ngoài ứng dụng hay không. Bản ghi trong SQLite không chứa nội dung ảnh, do đó việc còn thông tin trên bảng không chứng minh tệp vẫn tồn tại. Cần tìm lại tệp hoặc bản xuất còn tồn tại trước khi thực hiện các thao tác phụ thuộc ảnh.')
    r.p('Nếu ảnh chưa có lý trình hoặc có nhiều ứng viên mâu thuẫn, mở ảnh gốc và xem chi tiết OCR để xác định thông tin. Khi sửa lý trình, ngày hoặc làn, tên dự kiến có thể được tính lại theo cấu hình; vì vậy cần xem lại tên cuối cùng. Trường hợp tên nhập thủ công không phù hợp, chương trình có thể chỉ phản ánh lỗi ở bước xuất, do bộ kiểm tra tên chưa bao phủ mọi quy tắc nghiệp vụ.')
    r.p('Nếu lần xuất có mục Chưa xác nhận, cần kiểm tra cả lịch sử và thư mục đích. Trạng thái này có thể xuất hiện khi tác vụ bị gián đoạn giữa sao chép tệp và cập nhật dữ liệu. Xuất lại có thể tạo tên mang hậu tố, vì vậy không nên coi mỗi tệp trong thư mục kết quả là một ảnh khảo sát độc lập khi thống kê.')
    r.h(3,'5.6.2. Điều kiện bàn giao và phạm vi sử dụng')
    r.p('Gói bàn giao cần có mã nguồn, hướng dẫn khởi động, danh sách thư viện, mô hình OCR đã chuẩn bị, tệp cấu hình viết tắt và dữ liệu minh họa. Người sử dụng cần được hướng dẫn sự khác nhau giữa lưu thông tin và xuất ảnh, giữa ảnh trong đợt và bản sao đã xuất, cũng như giữa thời điểm xử lý và ngày chụp.')
    r.p('Sản phẩm phù hợp với quy trình xử lý cục bộ trên một máy trong phạm vi đồ án. Các kết quả nhận dạng là thông tin hỗ trợ người dùng tổ chức ảnh; việc xác nhận đầy đủ nội dung, góc chụp và chất lượng hồ sơ cần do người phụ trách nghiệp vụ thực hiện. Việc đưa vào sử dụng ở quy mô lớn cần kiểm thử thêm về dữ liệu, hiệu năng và cơ chế phục hồi.')
    r.mapping=True
    product.closing(r,model,ROOT,HERE)
    r.mapping=False
    # Add notebook source after the last Internet reference.
    for i,p in enumerate(list(r.body)):
        if text(p).startswith('[10]'):
            tmp=Report(OUT)
            tmp.p('[11] Lương Xuân Bách. Notebook SoSanhOCR.ipynb và các hình thử nghiệm lựa chọn OCR trong bản thảo đồ án. Hồ sơ nghiên cứu nội bộ của đề tài, 2026; notebook lưu mã xử lý nhưng không lưu đầu ra các ô.')
            r.body.insert(i+1,copy.deepcopy(tmp.body[0]))
            break
    r.save(NAME)
    postprocess(OUT/(NAME+'.docx'))
    print('BUILT',OUT/(NAME+'.docx'),flush=True)

def render():
    import win32com.client
    app=win32com.client.DispatchEx('Word.Application')
    doc=None
    try:
        app.Visible=False
        app.DisplayAlerts=0
        doc=app.Documents.Open(str(OUT/(NAME+'.docx')),ReadOnly=False,AddToRecentFiles=False,Visible=False)
        doc.Fields.Update()
        doc.Repaginate()
        for toc in doc.TablesOfContents:toc.Update()
        doc.Repaginate()
        for toc in doc.TablesOfContents:toc.UpdatePageNumbers()
        doc.Save()
        doc.ExportAsFixedFormat(str(OUT/(NAME+'.pdf')),17,OpenAfterExport=False)
        print('PAGES',doc.ComputeStatistics(2),flush=True)
    finally:
        if doc is not None:doc.Close(False)
        app.Quit()

if __name__=='__main__':
    if '--render' in sys.argv:render()
    else:build()
