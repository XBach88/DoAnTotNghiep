# Mở ChainageTag

Các đường dẫn trong hướng dẫn này tính từ thư mục `chuong_trinh/`.
Nhấp đúp `run.bat` trong thư mục này để mở ứng dụng.
Tài liệu, kiểm thử và gỡ lỗi được lưu riêng ở `../tai_lieu_va_thu_nghiem/`.

Để xem cơ sở dữ liệu bằng DB Browser for SQLite, nhấp đúp
`xem_co_so_du_lieu.bat`. File này mở `data/chainagetag.sqlite3` ở chế độ chỉ đọc.
Cách giới thiệu các bảng và chạy SQL mẫu nằm trong
[hướng dẫn trình bày cơ sở dữ liệu](../HUONG_DAN.md).

## Chọn cách làm việc và thư mục ảnh

- Khi chọn thư mục ảnh mà chưa mở đợt khảo sát, chương trình hỏi **Đổi tên nhanh**
  hoặc **Làm việc theo dự án / đợt khảo sát**. Có thể hủy lựa chọn.
- **Đổi tên nhanh** cho phép quét, sửa thông tin và lưu bản sao ảnh mà không tạo
  dự án hay đợt khảo sát. Thông tin chỉnh sửa chỉ giữ trong lần mở chương trình;
  không lưu hồ sơ, lịch sử hay báo cáo theo đợt. Các bản sao đã xuất vẫn được giữ.
  Nút **Đổi tên nhanh** trên thanh công cụ cho phép rời đợt hiện tại sau khi lưu
  thông tin của đợt và bắt đầu danh sách trống.
- Khi bảng đã có ảnh, chọn thư mục sẽ hiện hai lựa chọn:
  **1. Tiếp tục với phiên cũ** giữ danh sách và bổ sung ảnh mới;
  **2. Chỉ quét thư mục mới** làm mới bảng để chỉ xử lý thư mục vừa chọn.
  Chọn xong, bấm **Quét ảnh bằng OCR**. Hủy hoặc chọn thư mục không có ảnh sẽ
  giữ nguyên phiên hiện tại.
- **Lưu ảnh đã đổi tên** xuất những ảnh có tên mới trong bảng hiện tại. Nếu chọn
  tiếp tục phiên cũ, cả ảnh cũ trong bảng cũng được xuất. Nếu chọn chỉ thư mục mới,
  ảnh của thư mục trước không được xuất kèm.
- Làm mới bảng không xóa hồ sơ đã lưu trong đợt. Chọn lại thư mục có ảnh đã ghi nhận
  sẽ khôi phục thông tin đã chỉnh sửa thay vì OCR ghi đè. Mở lại đợt hiển thị toàn bộ
  ảnh của đợt; lịch sử và báo cáo cũng tính trên toàn bộ đợt.
- Trong chế độ nhanh, làm mới bảng sẽ bỏ thông tin chỉnh sửa của phiên trước.
  Khi đóng chương trình hoặc mở một đợt, chương trình hỏi trước khi bỏ phiên nhanh
  đang có ảnh. Ảnh gốc và bản sao đã xuất không bị xóa.

## Dự án, đợt khảo sát và báo cáo

- Chọn **Dự án / Đợt** → **Tạo dự án** → **Tạo đợt khảo sát**, rồi **Mở đợt khảo sát**.
  Dùng cùng dự án cho các đợt khảo sát qua nhiều năm. Mã dự án giúp phân biệt tên trùng.
- Chọn thư mục ảnh và quét OCR. Ảnh mới được bổ sung vào đợt hiện tại; ảnh đã ghi nhận
  theo cùng đường dẫn trong đợt sẽ không quét lại, giữ các chỉnh sửa trước đó.
- Sửa lý trình, ngày, làn hoặc tên dự kiến trực tiếp. Thông tin tự lưu sau khi ngừng nhập
  khoảng 0,7 giây; có thể bấm **Lưu thông tin**. Mở lại đợt để tiếp tục.
- **Lưu ảnh đã đổi tên** tạo bản sao và ghi từng kết quả thành công/thất bại,
  kể cả tên thực tế có hậu tố `_2`, `_3`. Xuất nhiều lần không tăng số ảnh của đợt.
- **Lịch sử** hiển thị lịch sử xử lý và xuất ảnh. Dữ liệu tại thời điểm xuất được giữ
  nguyên khi thông tin ảnh được sửa sau đó. Thời gian lịch sử hiển thị theo UTC.
- **Báo cáo Excel** xuất `.xlsx`; chọn đợt tham chiếu trong cùng dự án nếu muốn đối chiếu.
  Báo cáo gồm Tổng quan, Chi tiết ảnh, Lịch sử xuất, Lịch sử xử lý; khi có tham chiếu
  sẽ thêm Đối chiếu và Cần bổ sung. Cần thư viện `openpyxl` (đã thêm vào `install.bat`).
  Trang **Tổng quan** là bảng tóm tắt số ảnh. Các bảng có tiêu đề, đường kẻ, bộ lọc và cố định tiêu đề.
  Bảng đối chiếu ghi số ảnh mỗi đợt, số ảnh cần bổ sung và số ảnh đợt này đã ghi nhận nhưng mất file;
  các số cần chú ý được tô vàng nhạt.
  Thời gian trong Excel hiển thị theo giờ Việt Nam (UTC+7); dữ liệu lịch sử gốc vẫn giữ UTC.

Đối chiếu dựa trên **lý trình + mã làn**, bỏ qua ngày và thứ tự tên file. Dùng thống nhất
mã làn giữa các đợt. Ảnh thiếu/sai lý trình hoặc thiếu làn được đếm riêng và chưa đối chiếu.
“Bằng số lượng” không xác nhận đủ góc chụp/nội dung. Báo cáo phân biệt số ảnh ghi nhận
với số ảnh còn tìm thấy file nguồn hoặc ít nhất một bản xuất thành công. Kiểm tra file
theo đường dẫn, chưa phát hiện ảnh trùng nội dung hay file bị thay nội dung tại cùng đường dẫn.

Cơ sở dữ liệu nằm ở **`data/chainagetag.sqlite3`** trong thư mục ứng dụng, được tạo tự động.
Ảnh không nằm trong SQLite. Để sao lưu: đóng ứng dụng rồi sao chép thư mục `data` cùng
các thư mục ảnh nguồn/kết quả. Di chuyển ảnh có thể làm đường dẫn đã lưu không còn đúng.
Không sửa/xóa file cơ sở dữ liệu khi ứng dụng đang mở. Các ảnh đã xử lý bằng phiên bản
cũ chưa có lịch sử trong cơ sở dữ liệu; cần tạo đợt và quét thư mục ảnh để ghi nhận.

Lịch sử “Chưa xác nhận” nghĩa là lần xuất bị ngắt hoặc chưa ghi nhận xong kết quả;
cần kiểm tra thư mục đích trước khi xuất lại.

## Khởi động

Biểu tượng cửa sổ và taskbar dùng file `assets/chainagetag.ico`.
Muốn dùng logo khác, thay file này bằng ảnh `.ico` rồi đóng và mở lại ứng dụng.
Chạy lại `create_shortcut.bat` để cập nhật cùng logo cho shortcut Desktop.
Bản icon dùng cho shortcut được lưu tại `%LOCALAPPDATA%\ChainageTag\chainagetag.ico`.

Nhấp đúp biểu tượng **ChainageTag** trên Desktop để mở chương trình.
Không cần mở thư mục mã nguồn hoặc gõ lệnh.

Để tạo shortcut trên máy đã có Python và các thư viện của chương trình,
nhấp đúp `create_shortcut.bat` một lần. Có thể mở trực tiếp bằng `run.bat`.
Bộ chạy tự tìm môi trường `.venv`, `venv`, Anaconda/Miniconda của người dùng
và Python đã cài. Không cần sửa đường dẫn tên tài khoản trong `run.bat`.

Shortcut trỏ tới thư mục chương trình: hãy giữ nguyên thư mục này.
Nếu chuyển thư mục, xóa shortcut cũ trên Desktop rồi chạy lại
`create_shortcut.bat` ở vị trí mới.

Nếu ứng dụng không khởi động được, hộp thoại sẽ thông báo lỗi.
Lỗi Python khi mở ứng dụng được lưu tại `%LOCALAPPDATA%\ChainageTag\startup.log`.

Đây vẫn là bản chạy bằng Python, chưa phải bộ cài độc lập cho máy chưa có
Python và thư viện OCR. Thay đổi này chỉ cải thiện cách khởi động;
không thay đổi thuật toán OCR hay dữ liệu ảnh.
