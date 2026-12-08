"""Tạo HTML và hồ sơ đối chiếu từ mã thật; không sửa/chạy mã ứng dụng.

Chạy bằng Python đã có markdown, pypdfium2 để kiểm tra PDF sau khi in bằng Chrome.
"""
from pathlib import Path
from html import escape as esc
import ast
import hashlib
import importlib.metadata
import json
import re
import sqlite3
from datetime import datetime

from du_lieu_giai_thich import FILES, PURPOSE, QUESTIONS

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
APP = ROOT / 'chuong_trinh'
NAME = 'SO_TAY_HIEU_CHUONG_TRINH_VA_BAO_VE_CHAINAGETAG'


def code(value):
    return '<code>' + esc(str(value)) + '</code>'


def table(headers, rows, cls=''):
    return '<table class="' + cls + '"><thead><tr>' + ''.join('<th>'+h+'</th>' for h in headers) + '</tr></thead><tbody>' + ''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows) + '</tbody></table>'


def text_expr(n, limit=125):
    s = ast.unparse(n).replace('\n', ' ')
    return s if len(s) <= limit else s[:limit] + '…'


CALLS = {
 'append':'thêm một phần tử vào cuối danh sách', 'extend':'thêm các phần tử từ một tập hợp vào danh sách',
 'add':'thêm phần tử vào tập hợp, không nhân đôi phần tử đã có', 'update':'cập nhật ánh xạ hoặc thêm phần tử vào tập hợp tùy kiểu đối tượng',
 'get':'đọc giá trị theo khóa; đối số sau khóa là giá trị mặc định nếu có', 'setdefault':'lấy giá trị theo khóa, tạo giá trị mặc định khi khóa chưa có',
 'clear':'xóa nội dung bộ chứa hoặc bảng hiển thị của đối tượng được gọi',
 'strip':'bỏ ký tự thừa ở hai đầu chuỗi (mặc định là khoảng trắng)', 'rstrip':'bỏ các ký tự chỉ định ở cuối chuỗi',
 'lower':'chuyển chuỗi thành chữ thường', 'upper':'chuyển chuỗi thành chữ hoa', 'replace':'thay phần chuỗi hoặc file theo hàm cụ thể đang gọi',
 'join':'ghép các thành phần; os.path.join ghép đường dẫn, str.join ghép chuỗi', 'split':'tách chuỗi thành các phần',
 'splitext':'tách phần tên và đuôi file', 'basename':'lấy thành phần tên cuối đường dẫn', 'dirname':'lấy thư mục của đường dẫn',
 'abspath':'đổi thành đường dẫn tuyệt đối', 'normcase':'chuẩn hóa cách viết đường dẫn theo hệ điều hành',
 'exists':'kiểm tra đường dẫn có tồn tại', 'isfile':'kiểm tra đường dẫn có phải file đang tồn tại',
 'makedirs':'tạo thư mục và các cấp cha theo tùy chọn', 'mkdir':'tạo thư mục theo đường dẫn',
 'copy2':'sao chép nội dung file và cố gắng giữ metadata theo khả năng hệ điều hành', 'rename':'đổi tên hoặc di chuyển file theo đường dẫn',
 'unlink':'xóa file chỉ định', 'listdir':'liệt kê tên ngay trong thư mục, không đệ quy',
 'pack':'bố trí widget theo cạnh trong khung cha', 'grid':'bố trí widget vào hàng/cột', 'place':'bố trí widget theo tọa độ',
 'configure':'đổi thuộc tính của widget/kết nối hiển thị', 'cget':'đọc giá trị thuộc tính widget',
 'bind':'đăng ký callback cho sự kiện; chưa gọi callback ngay', 'unbind':'gỡ ràng buộc sự kiện',
 'trace_add':'đăng ký callback theo dõi biến giao diện', 'after':'hẹn callback chạy qua vòng lặp sự kiện sau thời gian tính bằng ms',
 'after_cancel':'hủy callback đã được hẹn theo mã lịch', 'get':'lấy giá trị từ biến giao diện/ánh xạ theo kiểu đối tượng',
 'set':'đặt giá trị biến hoặc thanh tiến trình/thanh cuộn theo đối tượng',
 'destroy':'hủy widget/cửa sổ; không đồng nghĩa xóa database', 'mainloop':'chạy vòng lặp sự kiện GUI',
 'grab_set':'giữ tương tác chuột/bàn phím trong hộp thoại', 'transient':'gắn hộp thoại với cửa sổ chủ',
 'protocol':'đăng ký callback cho thông điệp cửa sổ như đóng ứng dụng',
 'execute':'thực hiện một câu SQL và trả cursor; dấu ? nhận tham số dữ liệu riêng',
 'executescript':'thực hiện một đoạn có nhiều câu SQL như tạo schema',
 'fetchone':'lấy một hàng kết quả hoặc None', 'fetchall':'lấy mọi hàng còn lại của truy vấn',
 'connect':'mở kết nối SQLite hoặc gọi context manager của kho dữ liệu tùy đối tượng',
 'dumps':'chuyển dữ liệu Python sang chuỗi JSON', 'loads':'đọc chuỗi JSON thành dữ liệu Python', 'load':'đọc JSON từ file đang mở',
 'readtext':'phát hiện vùng chữ và nhận dạng bằng EasyOCR theo cấu hình', 'recognize':'nhận dạng chữ từ ảnh/vùng đã đưa vào theo API EasyOCR',
 'crop':'tạo ảnh con theo khung tọa độ; không ghi đè ảnh nguồn', 'convert':'đổi chế độ màu của ảnh',
 'exif_transpose':'xoay/lật theo thẻ hướng EXIF để xử lý đúng chiều', 'getexif':'đọc metadata EXIF của ảnh',
 'compile':'biên dịch mẫu regex hoặc mã tùy đối tượng; ở re.compile là chuẩn bị mẫu tìm chuỗi',
 'search':'tìm vị trí khớp mẫu trong chuỗi', 'match':'thử mẫu từ đầu chuỗi', 'fullmatch':'yêu cầu toàn chuỗi khớp mẫu',
 'finditer':'lặp qua từng kết quả khớp regex', 'findall':'lấy danh sách các phần khớp regex',
 'sub':'thay các đoạn khớp mẫu regex', 'group':'lấy phần chuỗi đã bắt bởi nhóm regex',
 'translate':'thay từng ký tự theo bảng ánh xạ', 'maketrans':'tạo bảng ánh xạ ký tự cho translate',
 'strftime':'định dạng ngày thành chuỗi', 'strptime':'phân tích chuỗi ngày theo mẫu', 'fromisoformat':'đọc chuỗi thời gian ISO',
 'astimezone':'đổi múi giờ biểu diễn', 'isoformat':'tạo chuỗi thời gian ISO',
 'measure':'đo bề rộng chữ bằng font', 'winfo_width':'đọc chiều rộng widget',
 'grid_columnconfigure':'đặt cách chia kích thước cho một cột grid', 'grid_rowconfigure':'đặt cách chia kích thước cho một hàng grid',
 'grid_propagate':'bật/tắt việc khung tự đổi kích thước theo con', 'pack_propagate':'bật/tắt tự co giãn kích thước khung theo con',
 'grid_forget':'bỏ bố trí grid hiện tại để đặt ô theo cách khác', 'grid_remove':'tạm ẩn widget khỏi grid và giữ thông tin bố trí',
 'create_window':'đặt widget vào Canvas bằng một phần tử cửa sổ', 'itemconfigure':'đổi thuộc tính phần tử trong Canvas',
 'xview':'đọc/điều khiển vị trí cuộn ngang', 'yview':'đọc/điều khiển vị trí cuộn dọc',
 'xview_moveto':'chuyển cuộn ngang tới tỷ lệ chỉ định', 'yview_moveto':'chuyển cuộn dọc tới tỷ lệ chỉ định',
 'save':'ghi workbook/file theo đối tượng đang gọi', 'close':'đóng tài nguyên theo đối tượng',
 'open':'mở ảnh/file theo API gọi, không tự nhận dạng OCR', 'startfile':'mở file/thư mục bằng ứng dụng mặc định Windows',
 'start':'bắt đầu luồng thực thi đã tạo', 'perf_counter':'đọc đồng hồ độ phân giải cao để đo thời lượng',
}
PARAMS = {
 'command':'hàm được gọi khi người dùng kích hoạt; truyền hàm chưa gọi',
 'text':'chữ hiển thị', 'textvariable':'biến Tk liên kết với nội dung widget', 'variable':'biến Tk giữ lựa chọn',
 'fg_color':'màu nền', 'text_color':'màu chữ', 'hover_color':'màu khi rê chuột',
 'font':'font/cỡ/kiểu chữ', 'width':'chiều rộng', 'height':'chiều cao', 'corner_radius':'độ bo góc',
 'border_color':'màu viền', 'border_width':'độ dày viền', 'padx':'khoảng cách ngang', 'pady':'khoảng cách dọc',
 'sticky':'hướng bám/giãn trong ô grid', 'row':'chỉ số hàng grid', 'column':'chỉ số cột grid',
 'columnspan':'số cột grid được trải qua', 'rowspan':'số hàng grid được trải qua',
 'state':'trạng thái hoạt động/vô hiệu', 'values':'các lựa chọn của menu', 'anchor':'điểm neo/căn nội dung',
 'wraplength':'độ rộng xuống dòng chữ', 'justify':'căn dòng văn bản', 'cursor':'hình con trỏ',
 'placeholder_text':'chữ gợi ý khi ô rỗng', 'fill':'hướng lấp phần diện tích được cấp', 'expand':'có nhận diện tích dư khi pack không',
 'encoding':'bảng mã đọc/ghi văn bản', 'ensure_ascii':'có chuyển ký tự Unicode thành escape ASCII hay không',
 'sort_keys':'có sắp khóa JSON để biểu diễn ổn định hay không',
 'detail':'mức chi tiết kết quả OCR; 1 có khung/chữ/điểm', 'decoder':'cách giải mã chuỗi nhận dạng',
 'paragraph':'có ghép thành đoạn văn hay không', 'allowlist':'tập ký tự cho phép khi nhận dạng', 'blocklist':'tập ký tự hạn chế khi nhận dạng',
 'horizontal_list':'danh sách khung chữ ngang cho recognize', 'free_list':'danh sách khung tự do',
 'gpu':'có dùng GPU không; False là CPU', 'canvas_size':'kích thước cấu hình cho bước phát hiện OCR',
 'target':'hàm sẽ chạy trên luồng nền', 'args':'bộ đối số truyền cho hàm', 'daemon':'luồng không giữ tiến trình sống khi mọi luồng không-daemon đã kết thúc',
}


def call_desc(n):
    name = ast.unparse(n.func)
    short = name.rsplit('.', 1)[-1]
    if short in ('CTkFrame','CTkScrollableFrame','Frame'): meaning = 'tạo khung chứa widget'
    elif short in ('CTkLabel','Label'): meaning = 'tạo nhãn văn bản'
    elif short in ('CTkButton',): meaning = 'tạo nút, gắn callback và kiểu hiển thị'
    elif short in ('CTkEntry',): meaning = 'tạo ô nhập dữ liệu'
    elif short in ('StringVar','BooleanVar'): meaning = 'tạo biến giao diện có thể được theo dõi thay đổi'
    elif short in ('CTkToplevel','Toplevel'): meaning = 'tạo cửa sổ phụ'
    elif short in ('askdirectory','askstring','asksaveasfilename','askyesno'): meaning = 'mở hộp thoại và nhận lựa chọn của người dùng'
    elif short in ('showinfo','showerror','showwarning'): meaning = 'hiện thông báo cho người dùng'
    elif short in CALLS: meaning = CALLS[short]
    elif short in PURPOSE: meaning = PURPOSE[short]
    else:
        matches = [v for k,v in PURPOSE.items() if k.endswith('.'+short)]
        meaning = matches[0] if len(matches) == 1 else 'gọi hàm/phương thức này với đối số trong mã; xem phần vai trò của hàm hoặc thư viện tương ứng'
    return f'Gọi {name}: {meaning}.'


def value_desc(n):
    if isinstance(n, ast.Call): return call_desc(n)
    if isinstance(n, ast.Dict): return 'Tạo dict ánh xạ khóa sang giá trị; các dòng tiếp theo ghi từng trường.'
    if isinstance(n, (ast.List, ast.Tuple, ast.Set)):
        return 'Tạo ' + {ast.List:'danh sách',ast.Tuple:'bộ giá trị tuple',ast.Set:'tập hợp không lặp'}[type(n)] + ' từ các phần tử ghi trong mã.'
    if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
        return 'Duyệt phần sau for, áp dụng điều kiện if nếu có, tạo các phần tử theo biểu thức phía trước. Công thức: ' + text_expr(n)
    if isinstance(n, ast.Lambda): return 'Tạo callback ngắn; thân sau dấu : chỉ chạy khi hàm được gọi. Giá trị mặc định được lấy lúc tạo hàm.'
    if isinstance(n, ast.IfExp): return f'Chọn {text_expr(n.body)} nếu {text_expr(n.test)} đúng, ngược lại chọn {text_expr(n.orelse)}.'
    return 'Tính/đọc giá trị của biểu thức ' + text_expr(n) + '.'


def statement_desc(n):
    if isinstance(n, ast.Import): return 'Nạp module ' + ', '.join(a.name + ((' với bí danh '+a.asname) if a.asname else '') for a in n.names) + '; các hàm được định nghĩa trong module chưa vì thế đều chạy.'
    if isinstance(n, ast.ImportFrom): return 'Từ module ' + str(n.module) + ', lấy ' + ', '.join(a.name + ((' đặt tên '+a.asname) if a.asname else '') for a in n.names) + ' để dùng trong file này.'
    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)): return 'Định nghĩa hàm ' + n.name + '(' + ast.unparse(n.args) + '). Thân hàm chỉ chạy khi được gọi; thụt lề xác định thân.'
    if isinstance(n, ast.ClassDef): return 'Định nghĩa lớp ' + n.name + ((' kế thừa '+', '.join(ast.unparse(b) for b in n.bases)) if n.bases else '') + '; tạo đối tượng mới bằng lời gọi tên lớp.'
    if isinstance(n, ast.Assign): return 'Gán cho ' + ', '.join(ast.unparse(t) for t in n.targets) + '. ' + value_desc(n.value)
    if isinstance(n, ast.AnnAssign): return 'Khai báo/gán ' + ast.unparse(n.target) + ' với gợi ý kiểu. ' + (value_desc(n.value) if n.value else '')
    if isinstance(n, ast.AugAssign): return 'Cập nhật biến ' + ast.unparse(n.target) + ' dựa trên giá trị đang có: ' + text_expr(n) + '.'
    if isinstance(n, ast.Return): return ('Kết thúc hàm ngay và trả ' + text_expr(n.value) + ' cho nơi gọi.') if n.value else 'Kết thúc hàm ngay, trả None ngầm định.'
    if isinstance(n, ast.If): return 'Kiểm tra ' + text_expr(n.test) + '; đúng thì vào khối thụt lề, sai thì thử nhánh kế tiếp nếu có.'
    if isinstance(n, ast.For): return 'Lần lượt lấy phần tử từ ' + text_expr(n.iter) + ', gán cho ' + text_expr(n.target) + ' rồi chạy thân vòng lặp.'
    if isinstance(n, ast.While): return 'Lặp thân khi điều kiện ' + text_expr(n.test) + ' còn đúng; break/return có thể dừng sớm.'
    if isinstance(n, ast.With): return 'Vào phạm vi quản lý tài nguyên/giao dịch: ' + ', '.join(ast.unparse(i) for i in n.items) + '. Hành vi khi ra khối do context manager quy định.'
    if isinstance(n, ast.Try): return 'Bắt đầu khối thử; lỗi phù hợp được chuyển sang except, finally dùng để dọn dẹp nếu khai báo.'
    if isinstance(n, ast.ExceptHandler): return 'Bắt ngoại lệ ' + (text_expr(n.type) if n.type else 'mọi loại theo except này') + (' và đặt tên '+n.name if n.name else '') + '.'
    if isinstance(n, ast.Raise): return 'Phát sinh ngoại lệ ' + (text_expr(n.exc) if n.exc else 'đang được xử lý') + '; luồng bình thường dừng ở đây.'
    if isinstance(n, ast.Continue): return 'Bỏ phần còn lại của lượt vòng lặp hiện tại, sang phần tử/lượt tiếp theo.'
    if isinstance(n, ast.Break): return 'Thoát vòng lặp gần nhất; không tự thoát toàn bộ hàm.'
    if isinstance(n, ast.Pass): return 'Không làm thêm thao tác; giữ khối hợp lệ về cú pháp. Ở except đây là chủ động bỏ qua lỗi được bắt.'
    if isinstance(n, ast.Global): return 'Các tên ' + ', '.join(n.names) + ' chỉ biến cấp module, không tạo biến cục bộ khi gán trong hàm.'
    if isinstance(n, ast.Expr):
        if isinstance(n.value, ast.Call): return call_desc(n.value)
        if isinstance(n.value, ast.Yield): return 'Tạm nhường đối tượng cho khối with bên ngoài; khi khối đó xong, context manager tiếp tục dọn dẹp.'
        if isinstance(n.value, ast.Constant) and isinstance(n.value.value,str): return 'Chuỗi mô tả/docstring cho người đọc; không phải lệnh nghiệp vụ xử lý ảnh.'
        return value_desc(n.value)
    return 'Câu lệnh ' + text_expr(n) + '; đọc cùng phạm vi hàm và các nhánh ở trên.'


def sql_line(s):
    upper=s.upper()
    if 'CREATE TABLE' in upper: return 'Khai báo bảng nếu chưa tồn tại; các dòng tiếp theo xác định cột và ràng buộc.'
    if 'CREATE INDEX' in upper: return 'Tạo chỉ mục hỗ trợ tra cứu theo cột; không tạo thêm bảng dữ liệu nghiệp vụ.'
    if 'PRIMARY KEY' in upper: return 'Khai báo khóa chính định danh hàng. Các cột còn lại trên dòng là trường dữ liệu của bảng.'
    if 'REFERENCES' in upper: return 'Khai báo tham chiếu khóa ngoại tới bảng/cột ghi sau REFERENCES; NOT NULL yêu cầu có giá trị.'
    if 'UNIQUE' in upper: return 'Ràng buộc duy nhất cho tổ hợp cột trong ngoặc, không mặc định duy nhất từng cột riêng.'
    if 'NOT NULL' in upper: return 'Khai báo kiểu/cột và yêu cầu không NULL; DEFAULT nếu có là giá trị khi không truyền.'
    if 'PRAGMA' in upper: return 'Lệnh SQLite đọc/đặt thuộc tính; user_version ghi phiên bản schema, foreign_keys bật kiểm tra quan hệ.'
    if 'SELECT' in upper or 'JOIN' in upper or 'WHERE' in upper: return 'Thành phần truy vấn đọc: SELECT chọn cột, JOIN nối bảng, WHERE lọc; dấu ? nhận giá trị từ bộ tham số.'
    if 'INSERT' in upper or 'VALUES' in upper: return 'Thành phần lệnh thêm bản ghi; VALUES quy định các giá trị/placeholder theo thứ tự cột.'
    if 'UPDATE' in upper or 'SET ' in upper: return 'Thành phần lệnh cập nhật bản ghi; WHERE giới hạn hàng cần đổi.'
    return 'Dữ liệu văn bản trong câu SQL nhiều dòng; được SQLite diễn giải khi execute/executescript được gọi.'


def line_notes(lines, tree):
    nodes = list(ast.walk(tree))
    statements=[n for n in nodes if isinstance(n,(ast.stmt,ast.ExceptHandler)) and hasattr(n,'end_lineno')]
    strings=[n for n in nodes if isinstance(n,ast.Constant) and isinstance(n.value,str) and n.end_lineno>n.lineno]
    result=[]
    for i,line in enumerate(lines,1):
        s=line.strip()
        if not s: note='Dòng trống để chia nhóm cho dễ đọc; không thực hiện thao tác.'
        elif s.startswith('#'): note='Chú thích, không được Python thực thi. ' + s.lstrip('#').strip(' ─')
        elif s.startswith('@'): note='Decorator: biến đổi/bọc định nghĩa ngay bên dưới; @contextmanager giúp hàm có yield dùng được trong with.'
        else:
            string = next((n for n in strings if n.lineno <= i <= n.end_lineno),None)
            containing=[n for n in statements if n.lineno<=i<=n.end_lineno]
            stmt=min(containing,key=lambda n:(n.end_lineno-n.lineno, -n.col_offset)) if containing else None
            if string is not None and any(k in string.value.upper() for k in ['CREATE TABLE','SELECT ','INSERT INTO','UPDATE ']): note=sql_line(s)
            elif string is not None: note='Một dòng trong chuỗi nhiều dòng/docstring: mô tả hoặc dữ liệu văn bản, không phải một lệnh Python độc lập.'
            elif s.startswith('else:'): note='Nhánh còn lại khi điều kiện tương ứng ở phía trên không thỏa.'
            elif s.startswith('finally:'): note='Khối dọn dẹp được chạy khi rời try theo cách thông thường, kể cả có ngoại lệ.'
            elif s.startswith('elif ') and isinstance(stmt,ast.If): note=statement_desc(stmt)
            elif stmt and stmt.lineno==i: note=statement_desc(stmt)
            elif re.fullmatch(r'[\]\)},\s]+',s): note='Đóng ngoặc/kết thúc cấu trúc đang viết nhiều dòng; không tạo một thao tác độc lập.'
            else:
                keys=re.findall(r'\b([A-Za-z_]\w*)\s*=(?!=)',s)
                hints=[k+': '+PARAMS[k] for k in keys if k in PARAMS]
                field=re.match(r'["\']([^"\']+)["\']\s*:',s)
                if hints: note='Đối số tiếp của lệnh: ' + '; '.join(hints) + '. Các giá trị nằm ngay trong mã bên trái.'
                elif field: note='Khai báo giá trị cho khóa ' + field.group(1) + ' trong ánh xạ đang tạo; biểu thức bên phải dấu : là dữ liệu/giá trị tính toán.'
                elif stmt: note='Tiếp tục câu lệnh bắt đầu ở dòng ' + str(stmt.lineno) + ': ' + statement_desc(stmt)
                else: note='Thành phần cú pháp của biểu thức/định nghĩa gần nhất; xem các dòng liền trước để đọc đủ lệnh.'
        result.append((i,line,note))
    return result


def shell_note(line,suffix):
    s=line.strip()
    if not s:return 'Dòng trống phân tách các nhóm lệnh.'
    if s.startswith('#'):return 'Chú thích cho người đọc, không thực thi.'
    if suffix=='.bat':
        if s.lower()=='@echo off':return 'Ẩn việc in từng lệnh BAT ra cửa sổ; không tắt ứng dụng.'
        if 'powershell.exe' in s:return 'Gọi script PowerShell cạnh BAT (%~dp0); -NoProfile không nạp profile, -File chỉ định script; tham số cuối chọn chế độ.'
        if 'pip install' in s:return 'Cài các thư viện liệt kê trong requirements.txt vào Python được lệnh python chọn; -r đọc danh sách từ file.'
        if 'if errorlevel' in s:return 'Kiểm tra mã thoát từ lệnh trước; từ 1 trở lên được coi là lỗi trong nhánh này.'
        if s=='pause':return 'Chờ người dùng nhấn phím để cửa sổ không đóng quá nhanh.'
        if 'exit /b' in s:return 'Thoát script BAT và trả mã lỗi cho nơi gọi.'
        if s.startswith('echo'):return 'In thông báo cho người dùng; không thực hiện nghiệp vụ được nói trong thông báo.'
        if s==')':return 'Đóng khối lệnh điều kiện BAT.'
    if s in ('}',')',') {','} else {', '} catch {'):
        return 'Đóng khối/danh sách hoặc chuyển nhánh else/catch; đọc với if/try tương ứng.'
    rules=[
      ('param','Khai báo tham số script; switch là cờ bật/tắt.'),
      ('$ErrorActionPreference','Đặt lỗi PowerShell thành lỗi dừng để catch xử lý.'),
      ('Test-Path','Kiểm tra đường dẫn tồn tại/đúng loại; chưa chạy file đó.'),
      ('Join-Path','Ghép thành phần đường dẫn theo Windows; $PSScriptRoot là thư mục script hiện tại.'),
      ('Split-Path','Lấy thư mục cha của đường dẫn để tìm tài nguyên liên quan.'),
      ('Start-Process','Mở tiến trình với chương trình và đối số ghi trong lệnh; không phải lời gọi hàm Python trong cùng tiến trình.'),
      ('Get-Command','Tìm chương trình theo môi trường PATH.'),
      ('Get-ChildItem','Liệt kê các vị trí file/thư mục để tìm Python.'),
      ('Select-Object','Chọn thuộc tính/kết quả hoặc bỏ trùng theo tham số.'),
      ('Where-Object','Lọc từng phần tử của pipeline theo điều kiện trong khối.'),
      ('Write-Output','In thông tin kiểm tra/trạng thái hoặc lỗi ra cửa sổ lệnh.'),
      ('throw','Phát sinh lỗi để thoát nhánh hiện tại và chuyển sang catch.'),
      ('New-Object -ComObject','Tạo đối tượng COM của Windows để quản lý shortcut.'),
      ('CreateShortcut','Mở/tạo đối tượng shortcut; file được ghi khi Save được gọi.'),
      ('ToBase64String','Mã hóa biểu diễn lệnh thành Base64 để giữ đường dẫn Unicode, không phải mã hóa bảo mật.'),
      ('Encoding]::Unicode','Chuyển lệnh thành byte UTF-16 cho tham số EncodedCommand của PowerShell.'),
      ('Copy-Item','Sao chép file biểu tượng theo đường dẫn; -Force cho phép thay bản cache biểu tượng.'),
      ('CreateDirectory','Tạo thư mục cache biểu tượng nếu cần.'),
      ('.Save()','Ghi file shortcut với thuộc tính đã gán.'),
      ('MessageBox','Hiện hộp thoại lỗi Windows cho người dùng.'),
      ('Add-Type','Nạp thư viện .NET để dùng hộp thoại.'),
      ('$probe =','Chuỗi lệnh Python kiểm tra find_spec của các thư viện; chưa nạp mô hình OCR.'),
      ('& $candidate','Chạy Python ứng viên với -B (không ghi pyc) để kiểm tra thư viện; lấy mã thoát ở LASTEXITCODE.'),
      ('$LASTEXITCODE','Đọc mã thoát tiến trình trước để quyết định thành công hay thất bại.'),
      ('exit ','Thoát script với mã ghi bên phải; 0 thường là thành công, 1 là lỗi.'),
      ('if (','Rẽ nhánh khi điều kiện đúng; kiểm tra flag hoặc tài nguyên theo biểu thức.'),
      ('foreach ','Lặp lần lượt qua các đường dẫn Python ứng viên.'),
      ('try {','Bắt đầu khối có xử lý ngoại lệ bằng catch.'),
      ('continue','Bỏ ứng viên không phù hợp, sang ứng viên kế tiếp.'),
      ('break','Dừng tìm vì đã có Python phù hợp.'),
    ]
    for token,note in rules:
        if token in s:return note
    if re.match(r'\$[\w.]+\s*(\+?=)',s):return 'Gán/cập nhật biến hoặc thuộc tính ở vế trái bằng giá trị vế phải; được dùng ở các bước tiếp theo.'
    if s.startswith('& '):return 'Gọi script/chương trình; @PSBoundParameters chuyển tiếp các tham số đã nhận.'
    return 'Thành phần tiếp của lệnh PowerShell phía trên; chuỗi là giá trị đường dẫn/đối số, dấu ngoặc xác định danh sách/khối.'


def functions(tree):
    items=[]
    def visit(node,prefix=''):
        for child in ast.iter_child_nodes(node):
            if isinstance(child,ast.ClassDef):visit(child,prefix+child.name+'.')
            elif isinstance(child,(ast.FunctionDef,ast.AsyncFunctionDef)):
                items.append((prefix+child.name,child))
                visit(child,prefix+child.name+'.')
            else:visit(child,prefix)
    visit(tree)
    return sorted(items,key=lambda x:x[1].lineno)


def diagram(rows,title):
    """Sơ đồ vector đơn giản, không phụ thuộc thư viện ngoài hoặc Internet."""
    height=54+len(rows)*66
    chunks=[f'<svg viewBox="0 0 760 {height}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(title)}">', '<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="#18778a"/></marker></defs>', f'<text x="20" y="28" font-family="Arial" font-size="18" fill="#11344a">{esc(title)}</text>']
    for idx,(a,b,c) in enumerate(rows):
        y=45+idx*66
        for x,w,text in [(10,210,a),(290,190,b),(550,200,c)]:
            chunks += [f'<rect x="{x}" y="{y}" width="{w}" height="43" rx="7" fill="#edf6f8" stroke="#9dc5ce"/>',f'<text x="{x+w/2}" y="{y+26}" text-anchor="middle" font-family="Arial" font-size="14" fill="#123449">{esc(text)}</text>']
        for a1,b1 in [(222,287),(482,547)]:chunks.append(f'<line x1="{a1}" y1="{y+21}" x2="{b1}" y2="{y+21}" stroke="#18778a" stroke-width="2" marker-end="url(#arr)"/>')
    return ''.join(chunks)+'</svg>'


def build():
    now=datetime.now().strftime('%d/%m/%Y %H:%M')
    manifest={'created_local':now,'source_files':[],'coverage':{},'database':{},'packages':{}}
    for package in ['easyocr','torch','torchvision','customtkinter','Pillow','openpyxl']:
        try:manifest['packages'][package]=importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:manifest['packages'][package]='không đọc được'
    dbpath=APP/'data/chainagetag.sqlite3'
    manifest['database']['sha256']=hashlib.sha256(dbpath.read_bytes()).hexdigest()
    with sqlite3.connect(dbpath.resolve().as_uri()+'?mode=ro',uri=True) as db:
        manifest['database']['sqlite_version_python']=db.execute('select sqlite_version()').fetchone()[0]
        names=['projects','surveys','images','events','exports','export_items']
        counts={n:db.execute('select count(*) from '+n).fetchone()[0] for n in names}
        schemas=[]
        for name in names:
            columns=db.execute('PRAGMA table_info('+name+')').fetchall()
            schema=db.execute('select sql from sqlite_master where type=\'table\' and name=?',(name,)).fetchone()[0]
            schemas += [f'<h3>Bảng {name}</h3>',table(['Cột','Kiểu','Khóa chính','Bắt buộc / mặc định'],[[code(c[1]),c[2],'Có' if c[5] else '', ('NOT NULL' if c[3] else 'Theo ràng buộc bảng')+((' / '+esc(str(c[4]))) if c[4] is not None else '')] for c in columns]),'<pre>'+esc(schema)+'</pre>']
        manifest['database']['counts']=counts
    snapshot='<p>Tại lúc soạn '+now+', database có '+', '.join(f'<strong>{v} {k}</strong>' for k,v in counts.items())+'. Đây là số bản ghi đang lưu, không phải kết quả đánh giá độ chính xác. Thư viện SQLite của Python đang báo '+manifest['database']['sqlite_version_python']+'.</p>'
    body=(OUT/'noi_dung.html').read_text(encoding='utf-8')
    fmap=table(['File / vị trí','Vai trò và liên kết'],[[code(k),v] for k,v in FILES.items()]+[[code('assets/chainagetag.ico'),'Biểu tượng được cửa sổ và shortcut sử dụng.'],[code('data/chainagetag.sqlite3'),'Dữ liệu thật đang dùng; không xóa khi dọn mã.'],[code('HUONG_DAN.md'),'Tài liệu sử dụng, không thực thi.'],[code('../launch.ps1'),'File chuyển tiếp giữ shortcut cũ sau khi chuyển mã vào chuong_trinh.']])
    eventmap=table(['Sự kiện','Hàm giao diện','File/hàm được gọi tiếp'],[
      ['Mở cửa sổ','App.__init__','_init_projects → ProjectStore; _build_ui → AdaptiveTable'],
      ['Dự án / Đợt','_project_picker','store.projects/surveys/create_project/create_survey; _load_survey'],
      ['Chọn thư mục ảnh','_pick_folder','askdirectory → _ensure_work_mode → _choose_action nếu đã có hàng; _queue_project_save'],
      ['Đổi tên nhanh','_start_quick_mode','Lưu đợt hiện tại, bỏ survey_id, làm trống bảng khi chuyển chế độ'],
      ['Quét ảnh','_start_scan → _scan_worker','get_image_files → extract_all → after → _receive_scan_row → save_images'],
      ['Sửa lý trình/ngày/làn','trace_add → _on_info_change','_compute_name → _format_filename; _queue_project_save'],
      ['Đổi thành phần/thứ tự tên','_on_format_change','_rebuild_names → callback _recompute của từng hàng'],
      ['Lưu thông tin','_save_information','Có đợt: _save_project_data → _serialize_row → save_images/save_settings; phiên nhanh: thông báo'],
      ['Lưu ảnh đã đổi tên','_rename_all','copy_to_folder; chỉ gọi begin_export/finish_item khi có đợt'],
      ['Lịch sử','_show_history','store.history/events → JSON snapshot → bảng ttk'],
      ['Báo cáo Excel','_report_dialog → export','excel_report.export_report → store.inventory/compare/history/events'],
      ['Đóng cửa sổ','_close_project_app','_idle_required → _confirm_leave_quick → _save_project_data → destroy'],
    ])
    qa=''.join(f'<article class="qa"><h2>{i}. {esc(q)}</h2><p><strong>Trả lời mẫu:</strong> {esc(a)}</p><p class="evidence"><strong>Chỉ minh chứng:</strong> {esc(e)}</p></article>' for i,(q,a,e) in enumerate(QUESTIONS,1))
    bench=ROOT/'tai_lieu_va_thu_nghiem/kiem_thu/benchmark_results/comparison_final.json'
    benchmark_status='Không đọc được hồ sơ benchmark để đối chiếu.'
    if bench.exists():
        b=json.loads(bench.read_text(encoding='utf-8'))
        old=b.get('after',{}).get('source_sha256','không có')
        current=hashlib.sha256((APP/'ocr_engine.py').read_bytes()).hexdigest()
        benchmark_status='<p>Đối chiếu tự động: hash OCR hiện tại '+code(current[:16]+'…')+'; hash bản sau cải tiến trong hồ sơ '+code(old[:16]+'…')+'. '+('<strong>Hai hash khác nhau.</strong> Không gán tỷ lệ trong hồ sơ cho mã hiện tại.' if old!=current else 'Hai hash trùng nhau ở lần soạn; vẫn cần nêu phạm vi bộ ảnh và điều kiện đo.')+'</p>'
    replacements={
      '{{FILE_MAP}}':fmap, '{{EVENT_MAP}}':eventmap, '{{QUESTIONS}}':qa,
      '{{DATABASE_SNAPSHOT}}':snapshot, '{{DATABASE_SCHEMA}}':''.join(schemas), '{{BENCHMARK_STATUS}}':benchmark_status,
      '{{ARCHITECTURE}}':diagram([('run.bat / shortcut','launch.ps1','launch_app.py → main'),('main.py','ocr_engine.py','kết quả OCR'),('main + project_ui','project_store.py','SQLite'),('main.py','file_renamer.py','bản sao ảnh'),('project_ui.py','excel_report.py','báo cáo Excel'),('main.py','adaptive_table.py','bảng hiển thị')],'Luồng gọi chính — mũi tên là chuyển công việc/dữ liệu'),
      '{{DATABASE_DIAGRAM}}':diagram([('projects (1)','surveys (n)','images (n)'),('images (1)','events (n)','lịch sử xử lý'),('surveys (1)','exports (n)','export_items (n)'),('images (1)','export_items (n)','lịch sử xuất ảnh')],'Quan hệ 1–n — một hồ sơ bên trái có nhiều hồ sơ liên quan'),
    }
    for k,v in replacements.items():body=body.replace(k,v)
    assert '{{' not in body
    appendix=[]
    function_count=0
    missing=[]
    all_paths=[APP/k for k in FILES]+[ROOT/'launch.ps1']
    for fi,path in enumerate(all_paths,1):
        relative=path.relative_to(ROOT).as_posix()
        raw=path.read_bytes()
        source=raw.decode('utf-8-sig')
        lines=source.splitlines()
        manifest['source_files'].append({'path':relative,'sha256':hashlib.sha256(raw).hexdigest(),'lines':len(lines)})
        fileid='file-'+str(fi)
        role = 'File ở thư mục gốc chỉ chuyển tiếp sang chuong_trinh/launch.ps1 cùng các tham số để giữ shortcut cũ hoạt động.' if path == ROOT/'launch.ps1' else FILES[path.name]
        section=[f'<section class="chapter appendix" id="{fileid}"><h1>Phụ lục {fi}. {esc(relative)}</h1>', '<p>'+esc(role)+'</p>',f'<p>{len(lines)} dòng vật lý. Số dòng lấy trực tiếp từ file tại lúc tạo sổ tay. Mã bên trái giữ nguyên; mô tả bên phải giải thích ngữ nghĩa và ngữ cảnh. Khi sửa code, số dòng và kết luận có thể thay đổi.</p>']
        intros={}
        if path.suffix=='.py':
            tree=ast.parse(source)
            fns=functions(tree)
            function_count+=len(fns)
            for fn,node in fns:
                if fn not in PURPOSE:missing.append(relative+':'+fn)
            section.append(table(['Hàm / vị trí','Vai trò'],[[f'<a href="#{fileid}-L{node.lineno}">{esc(fn)} · {node.lineno}–{node.end_lineno}</a>',esc(PURPOSE.get(fn,'Xem thân hàm bên dưới.'))] for fn,node in fns]))
            notes=line_notes(lines,tree)
            intros={n.lineno:(fn,PURPOSE.get(fn,'')) for fn,n in fns}
        elif path.suffix=='.json':
            notes=[]
            for i,line in enumerate(lines,1):
                m=re.match(r'\s*"([^"]+)"\s*:\s*"([^"]*)"',line)
                desc=('Ghi chú cấu hình, không phải mã làn; được bỏ qua khi tra từ điển.' if m and m[1].startswith('_') else f'Khi cách viết {m[1]} khớp theo quy tắc chuẩn hóa, ưu tiên dùng mã {m[2]}.' if m else 'Mở/đóng đối tượng JSON; dấu phẩy phân cách các cặp khóa và giá trị.')
                notes.append((i,line,desc))
        elif path.suffix=='.txt': notes=[(i,line,'Tên gói cần cài bằng pip. Không có ==phiên_bản nên chưa cố định phiên bản cài.') for i,line in enumerate(lines,1)]
        else:notes=[(i,line,shell_note(line,path.suffix)) for i,line in enumerate(lines,1)]
        rows=[]
        for i,line,note in notes:
            if i in intros:
                fn,purpose=intros[i]
                rows.append('<tr class="function-row"><td colspan="3"><strong>'+esc(fn)+'</strong> — '+esc(purpose)+'</td></tr>')
            rows.append(f'<tr id="{fileid}-L{i}"'+(' class="blank"' if not line.strip() else '')+'><td class="ln">'+str(i)+'</td><td class="source"><code>'+esc(line or ' ')+'</code></td><td class="explain">'+esc(note)+'</td></tr>')
        section.append('<table class="annotated"><thead><tr><th>Dòng</th><th>Mã nguồn nguyên văn</th><th>Giải thích để đọc và trả lời</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></section>')
        appendix.extend(section)
        manifest['coverage'][relative]={'source_lines':len(lines),'annotated_lines':len(notes),'functions':len(intros)}
    if missing:raise RuntimeError('Missing function explanations: '+repr(missing))
    manifest['questions']=len(QUESTIONS)
    manifest['function_count']=function_count
    manifest['total_lines']=sum(x['lines'] for x in manifest['source_files'])
    body+=''.join(appendix)
    headings=re.findall(r'<section class="chapter[^\"]*" id="([^"]+)">\s*<h1>(.*?)</h1>',body)
    toc='<section class="contents" id="muc-luc"><h1>Mục lục có liên kết</h1><p>Nhấp tên mục để tới nội dung; Ctrl+F tìm tên hàm, thuật ngữ hoặc câu hỏi. Phần đầu là bài học; phụ lục là tra cứu từng dòng.</p><ol>'+''.join(f'<li><a href="#{key}">{title}</a></li>' for key,title in headings)+'</ol></section>'
    cover=f'''<section class="cover"><div class="eyebrow">CHAINAGETAG · SỔ TAY HỌC VÀ ÔN BẢO VỆ</div><h1>Hiểu chương trình<br>từ bước đầu tiên</h1><p class="subtitle">Bài học dễ hiểu · Luồng gọi giữa các file · SQLite<br>Giải thích mã nguồn · Thuyết trình · Vấn đáp</p><div class="cover-stats"><strong>{len(QUESTIONS)}</strong> câu hỏi hội đồng giả định<br><strong>{function_count}</strong> hàm có hướng dẫn vai trò<br><strong>{manifest['total_lines']:,}</strong> dòng mã/cấu hình được đối chiếu</div><p>Đối chiếu mã cục bộ: {now}<br>Dành cho người mới học lập trình</p><p class="cover-note">Học để giải thích được, không học thuộc câu trả lời.<br>Ví dụ minh họa được phân biệt với số liệu đã đo.</p></section>'''
    css=(OUT/'trinh_bay.css').read_text(encoding='utf-8')
    html='<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Sổ tay hiểu chương trình và bảo vệ ChainageTag</title><style>'+css+'</style></head><body><nav class="screen-nav"><a href="#muc-luc">Mục lục</a><button onclick="window.print()">In / lưu PDF</button></nav>'+cover+toc+body+'</body></html>'
    (OUT/(NAME+'.html')).write_text(html,encoding='utf-8')
    (OUT/'manifest_nguon.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'html':str(OUT/(NAME+'.html')),'functions':function_count,'questions':len(QUESTIONS),'lines':manifest['total_lines'],'chapters_and_appendices':len(headings)},ensure_ascii=False))


if __name__=='__main__':build()
