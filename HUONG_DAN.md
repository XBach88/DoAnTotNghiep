# Bố trí thư mục ChainageTag

## Sổ tay học chương trình và ôn bảo vệ

Mở [sổ tay PDF](tai_lieu_va_thu_nghiem/tai_lieu/huong_dan_bao_ve/SO_TAY_HIEU_CHUONG_TRINH_VA_BAO_VE_CHAINAGETAG.pdf)
hoặc [bản HTML](tai_lieu_va_thu_nghiem/tai_lieu/huong_dan_bao_ve/SO_TAY_HIEU_CHUONG_TRINH_VA_BAO_VE_CHAINAGETAG.html).
Tài liệu có kiến thức nền, sơ đồ file và luồng gọi, SQLite, kịch bản trình bày,
73 câu hỏi–trả lời, bài tập và chú giải 2.539 dòng mã/cấu hình của phiên bản được đối chiếu.
Sổ tay cập nhật ngày 08/12/2026, bổ sung phân tích bài toán, hai chế độ làm việc,
phạm vi phiên quét so với hồ sơ đợt và cách phân biệt thiếu số lượng với mất tệp.
Đọc phần bài học trước, dùng phụ lục để tra tên hàm và số dòng.

## Mở chương trình

Nhấp đúp `chuong_trinh/run.bat`, hoặc dùng shortcut **ChainageTag** trên Desktop.
Shortcut cũ vẫn hoạt động nhờ file chuyển tiếp `launch.ps1` ở thư mục gốc.
Muốn tạo hoặc cập nhật shortcut, chạy `chuong_trinh/create_shortcut.bat`.

Hướng dẫn sử dụng chi tiết: [chuong_trinh/HUONG_DAN.md](chuong_trinh/HUONG_DAN.md).

## Xem và trình bày cơ sở dữ liệu SQLite

Nhấp đúp [chuong_trinh/xem_co_so_du_lieu.bat](chuong_trinh/xem_co_so_du_lieu.bat).
File này mở DB Browser for SQLite và nạp đúng `chuong_trinh/data/chainagetag.sqlite3`
ở chế độ chỉ đọc. Chế độ này cho phép xem và truy vấn dữ liệu khi trình bày.

Nếu mở công cụ thủ công: vào Start, tìm **DB Browser for SQLite**, chọn
**Open Database**, rồi chọn file:

```text
D:\Tài liệu học\Đồ án\Test1\chuong_trinh\data\chainagetag.sqlite3
```

Trình bày theo thứ tự:

1. **Database Structure**: mở danh sách Tables, mở từng bảng để chỉ các cột,
   kiểu dữ liệu, khóa chính. Chọn bảng rồi xem lệnh `CREATE TABLE` để chỉ khóa ngoại.
2. **Browse Data**: chọn bảng trong ô Table để xem các bản ghi. Bắt đầu bằng
   `projects`, sau đó `surveys`, rồi `images`.
3. **Execute SQL**: mở file
   [trinh_bay_co_so_du_lieu.sql](tai_lieu_va_thu_nghiem/tai_lieu/trinh_bay_co_so_du_lieu.sql)
   bằng nút mở file SQL trong tab này. Bôi đen từng câu lệnh đến dấu `;`, rồi bấm
   nút chạy phần được chọn. Có thể sao chép từng câu lệnh vào ô soạn thảo.
4. Chạy `SELECT sqlite_version();` để cho thấy hệ quản trị đang dùng là SQLite.
   `PRAGMA database_list;` hiển thị đường dẫn file đang mở. Phiên bản SQLite trong
   DB Browser và Python có thể khác nhau vì mỗi công cụ dùng thư viện riêng.
5. Chạy truy vấn số 4 và 5 trong file SQL để trình bày quan hệ và thông tin ảnh
   dưới dạng các cột lý trình, ngày, làn, tên ảnh.

| Bảng | Nội dung | Liên kết chính |
| --- | --- | --- |
| `projects` | Dự án | `id` là khóa chính |
| `surveys` | Đợt khảo sát | `project_id` → `projects.id` |
| `images` | Ảnh và thông tin OCR | `survey_id` → `surveys.id` |
| `events` | Lịch sử xử lý ảnh | `image_id` → `images.id` |
| `exports` | Các lần xuất ảnh | `survey_id` → `surveys.id` |
| `export_items` | Kết quả từng ảnh trong lần xuất | `export_id` → `exports.id`; `image_id` → `images.id` |

Cách giới thiệu: “Ứng dụng của em sử dụng hệ quản trị cơ sở dữ liệu SQLite,
tích hợp qua thư viện sqlite3 của Python. Dữ liệu được lưu trong file
chainagetag.sqlite3 gồm 6 bảng, có khóa chính và khóa ngoại. Em dùng DB Browser
for SQLite để xem cấu trúc, dữ liệu và thực hiện truy vấn SQL.”

Thông tin OCR của ảnh nằm trong cột `payload` dạng JSON; các câu truy vấn mẫu dùng
`json_extract` để tách thành cột dễ đọc. Ảnh gốc không lưu trong database; bảng
`images` lưu đường dẫn đến ảnh. DB Browser là công cụ xem/quản lý, còn SQLite là
hệ quản trị mà chương trình sử dụng.

## Các thư mục

```text
Test1/
├── chuong_trinh/                  Toàn bộ ứng dụng
│   ├── run.bat                   Mở chương trình
│   ├── create_shortcut.bat       Tạo shortcut Desktop
│   ├── install.bat               Cài thư viện từ requirements.txt
│   ├── main.py và các module     Mã nguồn
│   ├── abbreviations.json        Cấu hình mã làn
│   ├── assets/                   Biểu tượng
│   └── data/                     Cơ sở dữ liệu đang sử dụng
├── tai_lieu_va_thu_nghiem/
│   ├── tai_lieu/                 Báo cáo đồ án và tài liệu
│   ├── bao_cao_mau/              Báo cáo minh họa
│   ├── kiem_thu/                 Kiểm thử và benchmark
│   └── go_loi/                   Script gỡ lỗi và ảnh kiểm tra
├── launch.ps1                    Chuyển tiếp cho shortcut cũ
└── HUONG_DAN.md                  Hướng dẫn bố trí thư mục
```

`chuong_trinh/` chứa toàn bộ file của ứng dụng; máy vẫn cần Python và các thư viện
trong `requirements.txt`, cùng mô hình EasyOCR được lưu trong bộ nhớ đệm người dùng.
Các thư mục tài liệu, kiểm thử và gỡ lỗi không được ứng dụng nạp khi chạy bình thường.

Dữ liệu hiện có được chuyển nguyên vẹn tới `chuong_trinh/data/chainagetag.sqlite3`.
Ảnh nguồn và ảnh đã xuất giữ nguyên vị trí; cơ sở dữ liệu lưu đường dẫn tới chúng.
Để sao lưu, đóng ứng dụng rồi sao chép `chuong_trinh/data/` và các thư mục ảnh.

## Gỡ lỗi và kiểm thử

Các script trong `go_loi/` đọc ảnh để kiểm tra OCR, không đổi tên hoặc sửa ảnh nguồn,
không chỉnh mã nguồn hay dữ liệu dự án. Một số script tạo hoặc ghi đè ảnh chẩn đoán
trong chính `go_loi/`; chỉ chạy khi cần. Đường dẫn ảnh thử trên máy cá nhân có thể
cần chỉnh trước khi dùng. EasyOCR có thể tải mô hình nếu máy chưa có.

Chạy các bộ kiểm thử tự động từ thư mục gốc (dùng Python đã cài đủ thư viện):

```powershell
python -B -m unittest discover -s tai_lieu_va_thu_nghiem/kiem_thu -p test_project_store.py -v
python -B -m unittest discover -s tai_lieu_va_thu_nghiem/kiem_thu -p test_ocr_regressions.py -v
python -B -m unittest discover -s tai_lieu_va_thu_nghiem/kiem_thu -p test_project_ui.py -v
```

`test_ocr.py` và `test_ocr2.py` là script thử OCR thủ công trên ảnh thật; không dùng
chúng trong lệnh khám phá toàn bộ `test_*.py`. Benchmark ghi kết quả vào đường dẫn
`--output` được chỉ định. Các bộ kiểm thử dữ liệu/giao diện dùng cơ sở dữ liệu tạm.
