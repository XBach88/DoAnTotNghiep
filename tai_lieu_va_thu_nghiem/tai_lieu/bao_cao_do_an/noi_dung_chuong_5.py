"""Functional design and module specifications corresponding to the implementation."""


def architecture(model):
    d = model.Diagram("11_kien_truc_he_thong", 1200, 1060)
    d.box(380, 20, 440, 100, "Người sử dụng", kind="actor", size=28)
    d.box(220, 210, 760, 130, "Giao diện và điều phối\nmain.py · project_ui.py · adaptive_table.py", size=27)
    d.line([(600, 120), (600, 210)], arrow=True)
    d.text(620, 142, "Thao tác, dữ liệu", size=24)
    children = [(20, "Nhận dạng\nocr_engine.py"), (320, "Lưu trữ\nproject_store.py"),
                (620, "Sao chép ảnh\nfile_renamer.py"), (920, "Báo cáo\nexcel_report.py")]
    for x, title in children:
        d.box(x, 450, 260, 130, title, size=25)
        d.line([(600, 340), (600, 390), (x+130, 390), (x+130, 450)], arrow=True)
    d.box(20, 730, 260, 130, "EasyOCR / Pillow\nMô hình OCR\nTừ điển viết tắt", kind="store", size=24)
    d.box(320, 730, 260, 130, "SQLite\n6 bảng dữ liệu", kind="store", size=25)
    d.box(620, 730, 260, 130, "Tệp ảnh nguồn\nBản sao kết quả", kind="store", size=25)
    d.box(920, 730, 260, 130, "Báo cáo .xlsx\nopenpyxl", kind="store", size=25)
    for x in (150, 450, 750, 1050):
        d.line([(x, 580), (x, 730)], arrow=True)
    d.line([(1050, 580), (1050, 660), (450, 660), (450, 580)], arrow=True)
    d.text(740, 615, "Báo cáo gọi môđun lưu trữ để đọc / đối chiếu", size=23, center=True, bg=True)
    d.text(600, 920, "Các môđun cùng chạy trong ứng dụng desktop.\nẢnh và Excel được lưu ngoài cơ sở dữ liệu.", size=26, center=True)
    d.save()
    return model.ASSETS / (d.name + ".png")


def build(r, model):
    r.chapter(5, "Thiết kế hệ thống")
    r.p("Thiết kế được thực hiện theo hướng chức năng đã chọn ở Chương 4. Trọng tâm là tổ chức môđun, xác định dữ liệu trao đổi, thiết kế giao diện và kiểm soát các tình huống lỗi. Các tên tệp, hàm và cấu trúc dữ liệu trong chương tương ứng với phiên bản mã nguồn hiện hành [2].")
    r.h(2, "5.1. Thiết kế hệ thống")
    r.h(3, "5.1.1. Thiết kế tổng thể")
    r.p("Hệ thống được triển khai như một ứng dụng desktop trên máy người sử dụng. Giao diện nhận yêu cầu và điều phối các môđun xử lý OCR, lưu trữ, thao tác tệp và xuất báo cáo. Cơ sở dữ liệu SQLite lưu thông tin nghiệp vụ; ảnh nguồn và ảnh kết quả nằm trong các thư mục trên máy. Thiết kế không có máy chủ web hoặc dịch vụ mạng riêng.")
    r.figure(architecture(model), "Kiến trúc môđun của ứng dụng ChainageTag", "Mũi tên biểu diễn quan hệ gọi hoặc sử dụng thành phần; đây là sơ đồ kiến trúc, không phải DFD.")
    r.p("main.py chịu trách nhiệm bố trí màn hình và điều phối luồng quét, hiệu chỉnh, tạo tên và xuất ảnh. project_ui.py đóng gói các thao tác dự án, đợt, tự lưu, lịch sử và hộp thoại báo cáo. ocr_engine.py cung cấp kết quả nhận dạng độc lập với cách trình bày. project_store.py tập trung truy vấn và giao dịch SQLite để các phần khác không phải tự quản lý câu lệnh lưu trữ.")
    r.p("Luồng OCR được tách khỏi luồng giao diện bằng threading.Thread. Kết quả từng ảnh được chuyển về giao diện qua cơ chế after để thêm dòng và lưu thông tin. Trạng thái processing dùng để hạn chế các thao tác có thể làm thay đổi đợt trong khi đang quét. Mô hình OCR được nạp khi cần và sử dụng lại; OCRSession được tạo cho từng phiên quét.")
    r.h(3, "5.1.2. Thiết kế giao diện")
    r.p("Giao diện chính có thanh quản lý dự án/đợt ở trên, vùng thiết lập ở bên trái và bảng kết quả ở bên phải. Người sử dụng có thể nhìn đồng thời tên ảnh gốc, lý trình, ngày, làn, tên dự kiến và trạng thái. Tên tệp nguồn có thể được chọn để mở ảnh bằng ứng dụng mặc định của hệ điều hành, phục vụ đối chiếu khi cần.")
    r.table("Đặc tả các màn hình", ["Màn hình", "Dữ liệu và điều khiển chính", "Kết quả thao tác"], [
        ["Giao diện chính", "Thư mục nguồn/đích, thành phần tên, thứ tự tên, bảng ảnh và tiến độ.", "Quét bổ sung, sửa thông tin, tạo tên và xuất ảnh."],
        ["Dự án và đợt khảo sát", "Danh sách dự án, danh sách đợt, các nút tạo và mở.", "Chọn phạm vi làm việc, tải thông tin và thiết lập đã lưu."],
        ["Nhập tên dự án/đợt", "Ô nhập tên và nút xác nhận/hủy.", "Tạo bản ghi khi tên đáp ứng các kiểm tra."],
        ["Lịch sử", "Hai thẻ lịch sử xuất và lịch sử xử lý; bảng có thanh cuộn.", "Xem dữ liệu tại thời điểm sự kiện và kết quả từng lần xuất."],
        ["Báo cáo Excel", "Đợt tham chiếu tùy chọn, nút Xuất Excel và nơi lưu.", "Tạo báo cáo cho đợt hiện tại, thêm đối chiếu khi có tham chiếu."]])
    r.p("Quy tắc tương tác: phải có đợt đang mở trước khi tiếp nhận ảnh; nút quét chỉ sử dụng khi có thư mục nguồn; các thao tác chuyển đợt, lịch sử, báo cáo và xuất yêu cầu hoàn tất quét đang chạy. Trước khi chuyển ngữ cảnh, hệ thống lưu thông tin hiện hành. Việc thay đổi thành phần hoặc thứ tự tên sẽ tính lại tên tự động từ dữ liệu trên bảng.")
    r.p("Trạng thái Có kết quả hoặc Kiểm tra phản ánh kết quả nhận dạng ban đầu, không phải một quy trình duyệt chính thức. Người sử dụng cần xem nội dung ảnh và các trường dữ liệu trước khi xuất. Các trường nhập thủ công hiện chưa có bộ kiểm tra nghiệp vụ đầy đủ cho mọi trường hợp; đây là điểm cần tăng cường khi hoàn thiện sản phẩm.")
    r.h(3, "5.1.3. Thiết kế kiểm soát")
    r.table("Cơ chế kiểm soát đầu vào và phạm vi thao tác", ["Tình huống", "Cơ chế hiện có", "Phản hồi"], [
        ["Tên dự án/đợt để trống", "Loại khoảng trắng hai đầu rồi kiểm tra nội dung.", "Từ chối tạo và hiển thị lỗi."],
        ["Tên đợt trùng trong một dự án", "Ràng buộc UNIQUE(project_id, name).", "Không chèn bản ghi trùng; báo lỗi."],
        ["Đường dẫn ảnh đã có trong đợt", "Lọc trước quét và UNIQUE(survey_id, source_path).", "Giữ ảnh đã lưu, chỉ nhận ảnh mới."],
        ["Chưa chọn đợt hoặc đang quét", "Kiểm tra _require_survey và _idle_required.", "Yêu cầu chọn đợt hoặc chờ quét hoàn tất."],
        ["Xuất ảnh chưa đủ thông tin", "Yêu cầu thư mục đích; chọn các dòng có tên không rỗng và xác nhận.", "Thông báo điều kiện chưa đáp ứng hoặc danh sách cần xuất."],
        ["So sánh sai phạm vi", "Hai đợt khác nhau và cùng project_id.", "Từ chối đối chiếu không hợp lệ."]])
    r.table("Cơ chế kiểm soát dữ liệu và lỗi xử lý", ["Yêu cầu", "Thiết kế xử lý"], [
        ["Nhất quán thông tin ảnh và sự kiện", "Lưu ảnh và sự kiện trong cùng giao dịch; bỏ qua ghi sự kiện nếu dữ liệu không đổi."],
        ["Theo dõi xuất bị gián đoạn", "Ghi trạng thái Chưa xác nhận trước sao chép; cập nhật sau từng ảnh. Cần kiểm tra thư mục nếu ứng dụng dừng giữa hai bước."],
        ["Trùng tên kết quả", "Tìm tên chưa có bằng hậu tố _2, _3… trong luồng sao chép hiện tại."],
        ["Ảnh nguồn không còn tồn tại", "Ghi lỗi xuất; báo cáo kiểm tra thêm các bản xuất thành công còn tồn tại."],
        ["Giữ dữ liệu lịch sử", "Sự kiện và chi tiết xuất có snapshot riêng, không đọc ngược giá trị hiện tại để thay thế lịch sử."],
        ["Dữ liệu Excel bắt đầu bằng dấu =", "Gán chuỗi nhập từ dữ liệu thành kiểu văn bản khi ghi ô, không xem là công thức."],
        ["Lỗi lưu trữ hoặc báo cáo", "Bắt lỗi và thông báo; không thông báo hoàn tất khi việc ghi kết quả thất bại."]])
    r.p("SQLite không thể gộp thao tác ghi cơ sở dữ liệu và sao chép tệp thành một giao dịch chung trong thiết kế hiện tại. Trạng thái Chưa xác nhận là dấu vết kiểm soát cho khoảng gián đoạn này, không khẳng định ảnh chưa được sao chép. Tương tự, kiểm tra tên chưa tồn tại trước sao chép phù hợp với luồng xử lý hiện tại nhưng chưa cung cấp một cơ chế xuất đồng thời nhiều tiến trình.")
    r.p("Ứng dụng chưa có xác thực và phân quyền; quyền truy cập phụ thuộc vào tài khoản và hệ thống tệp của máy tính. Quy trình sao lưu yêu cầu đóng ứng dụng, sao chép thư mục dữ liệu cùng ảnh nguồn và ảnh xuất. Nếu đổi vị trí thư mục ảnh, cần kiểm tra lại các đường dẫn đã lưu. Không có cơ chế tự đồng bộ hoặc tự tìm lại tệp đã di chuyển trong phạm vi hiện tại.")
    r.h(2, "5.2. Thiết kế các tệp dữ liệu")
    r.h(3, "5.2.1. Môi trường phát triển và hệ quản trị dữ liệu")
    r.p("Môi trường phát triển là Python trên Windows. Hệ quản trị được lựa chọn là SQLite, truy cập bằng sqlite3. Mỗi kết nối kích hoạt PRAGMA foreign_keys = ON; cấu trúc được tạo bằng các lệnh CREATE TABLE IF NOT EXISTS. Trường user_version được dùng để kiểm tra phiên bản lược đồ, tránh mở bằng ứng dụng cũ khi cơ sở dữ liệu mang phiên bản mới hơn.")
    r.table("Tệp dữ liệu, cấu hình và sản phẩm đầu ra", ["Tệp hoặc thư mục", "Nội dung", "Cách sử dụng"], [
        ["data/chainagetag.sqlite3", "Sáu bảng projects, surveys, images, events, exports, export_items.", "Tạo tự động khi ứng dụng khởi tạo lưu trữ."],
        ["abbreviations.json", "Từ điển viết tắt và quy tắc hỗ trợ mã làn.", "Đọc khi ứng dụng khởi động; không phải bảng nghiệp vụ."],
        ["Thư mục ảnh nguồn", "Ảnh JPG/JPEG/PNG do người dùng cung cấp.", "Đọc để nhận dạng và sao chép; giữ nguyên tệp nguồn."],
        ["Thư mục ảnh kết quả", "Bản sao theo tên đã chọn hoặc tên có hậu tố tránh trùng.", "Tạo khi xuất; lưu đường dẫn thực tế vào lịch sử."],
        ["Tệp báo cáo .xlsx", "Thống kê, chi tiết, lịch sử và đối chiếu tùy chọn.", "Tạo khi yêu cầu, không lưu thành bảng báo cáo trong SQLite."],
        ["Tệp mô hình EasyOCR", "Trọng số mô hình nhận dạng đã tải.", "Do thư viện quản lý; lần sử dụng đầu cần có mô hình để nạp."]])
    r.h(3, "5.2.2. Thiết kế lưu trữ vật lý")
    r.p("Mỗi quan hệ có khóa id kiểu INTEGER PRIMARY KEY. Hai ràng buộc duy nhất kiểm soát tên đợt trong dự án và đường dẫn ảnh trong đợt. Ba chỉ mục events_image, exports_survey và export_items_image phục vụ truy xuất lịch sử theo ảnh hoặc theo đợt. Lược đồ SQL đầy đủ được đưa ở Phụ lục A; bảng thuộc tính, kiểu và ràng buộc đã được đặc tả trong mục 4.2.")
    r.p("Các trường settings, payload và snapshot lưu chuỗi JSON. Cách lưu này giữ được cấu trúc dữ liệu giao diện và bản chụp lịch sử mà không cần tạo một cột cho mỗi giá trị phụ trợ. Đổi lại, truy vấn theo lý trình, ngày, làn và kiểm tra miền giá trị chủ yếu do mã Python đảm nhiệm; thiết kế chưa đưa toàn bộ thuộc tính nghiệp vụ thành cột độc lập.")
    r.p("Thời điểm tạo, xử lý và xuất được lưu dạng văn bản ISO 8601 theo UTC. Ngày chụp là thông tin nghiệp vụ riêng trong payload. Khi hiển thị lịch sử trên giao diện, thời gian giữ UTC; khi lập báo cáo Excel, chương trình chuyển sang giờ Việt Nam. Phân biệt hai loại thời gian giúp tránh nhầm ngày chụp với thời điểm người sử dụng sửa hoặc xuất ảnh.")
    r.h(3, "5.2.3. Giao dịch và khôi phục trạng thái")
    r.p("Hàm save_images so sánh dữ liệu mới với payload cũ để quyết định thêm ảnh hoặc cập nhật ảnh. Khi có thay đổi, sự kiện tương ứng được tạo trong cùng giao dịch. Hàm begin_export tạo bản ghi lần xuất và chi tiết ban đầu trước khi tác động lên tệp; hàm finish_item ghi nhận kết quả từng ảnh. Chương trình mở lại đợt bằng dữ liệu đã lưu, không cần nhận dạng lại toàn bộ ảnh.")
    r.p("Nếu một lần quét bị gián đoạn, những ảnh đã hoàn thành và lưu thành công vẫn có thể được mở lại. Nếu một lần xuất bị gián đoạn, người sử dụng kiểm tra các mục chưa xác nhận và thư mục đích trước khi xuất lại. Đây là cơ chế phục hồi dựa trên dữ liệu đã ghi, chưa phải cơ chế tự động tiếp tục tác vụ từ điểm dừng.")
    r.h(2, "5.3. Thiết kế chương trình")
    r.h(3, "5.3.1. Đặc tả và đóng gói môđun")
    r.table("Trách nhiệm và giao tiếp các môđun", ["Môđun", "Đầu vào và trách nhiệm", "Đầu ra hoặc hàm chính"], [
        ["main.py", "Tương tác người dùng; điều phối quét, bảng kết quả, định dạng và xuất ảnh.", "App; _start_scan, _scan_worker, _compute_name, _rename_all."],
        ["project_ui.py", "Quản lý đợt làm việc, tự lưu, mở lịch sử và hộp thoại báo cáo.", "ProjectMixin; _load_survey, _save_project_data, _show_history."],
        ["ocr_engine.py", "Ảnh, từ điển viết tắt, phiên OCR; nhận dạng và trích xuất trường.", "extract_all trả dữ liệu, văn bản OCR, ứng viên và lý do kiểm tra."],
        ["project_store.py", "Mã dự án/đợt, thông tin ảnh, yêu cầu xuất; quản lý giao dịch và truy vấn.", "ProjectStore; save_images, begin_export, finish_item, inventory, compare."],
        ["file_renamer.py", "Đường dẫn nguồn, thư mục đích và tên mới; chọn tên và sao chép.", "get_image_files, get_unique_path, copy_to_folder."],
        ["excel_report.py", "Kho dữ liệu, mã đợt, đợt tham chiếu và tên tệp báo cáo.", "export_report tạo báo cáo .xlsx."],
        ["adaptive_table.py", "Các thành phần bảng và kích thước bố trí.", "AdaptiveTable hỗ trợ bố trí bảng ảnh."],
        ["launch.ps1, launch_app.py", "Môi trường Python và thư mục ứng dụng.", "Khởi động chương trình, hỗ trợ thông báo lỗi khởi chạy."]])
    r.h(3, "5.3.2. Thiết kế xử lý tiếp nhận và nhận dạng ảnh")
    r.table("Đặc tả quy trình quét bổ sung", ["Bước", "Xử lý"], [
        ["1", "Kiểm tra đợt, lưu dữ liệu hiện hành và kiểm tra thư mục ảnh."],
        ["2", "Liệt kê tệp ảnh hỗ trợ; chuẩn hóa đường dẫn để lọc các ảnh đã ghi nhận trong đợt."],
        ["3", "Tạo OCRSession và luồng làm việc; cập nhật trạng thái đang quét."],
        ["4", "Với từng ảnh, gọi extract_all để lấy lý trình, ngày, làn, văn bản OCR và thông tin kiểm tra."],
        ["5", "Chuyển dữ liệu về giao diện qua after; thêm dòng, tạo tên dự kiến và lưu kết quả ảnh."],
        ["6", "Cập nhật tiến độ, kết thúc quét và cho phép các thao tác tiếp theo."]], [0.12, 0.88])
    r.p("Hàm extract_all trả một cấu trúc dữ liệu thống nhất, kể cả khi không nhận dạng được hoặc gặp lỗi đọc ảnh. Các trường error, review_reason và chainage_candidates hỗ trợ phân biệt lỗi thực thi với tình huống thông tin chưa rõ. Trong thiết kế giao diện hiện tại, người sử dụng cần kiểm tra các dòng cảnh báo; dữ liệu này không phải xác nhận tự động về độ đúng của từng trường.")
    r.h(3, "5.3.3. Thiết kế tạo tên và lưu thông tin")
    r.p("Tên tự động được ghép từ lý trình, ngày và làn theo một trong sáu thứ tự lựa chọn. Lý trình là thành phần bắt buộc; ngày và làn có thể bỏ qua. Dấu gạch dưới phân cách các thành phần có giá trị và phần mở rộng của ảnh được giữ lại. Ví dụ với thứ tự lý trình–ngày–làn, dữ liệu km45+500, 10-11-2026, L1TT tạo tên km45+500_10-11-2026_L1TT.jpg.")
    r.p("Người sử dụng có thể sửa trực tiếp tên dự kiến, vì vậy không coi mọi tên trên bảng đều đã vượt qua bộ kiểm tra định dạng chặt chẽ. Hàm tạo tên trên giao diện hiện chủ yếu chuẩn hóa tiền tố và ghép chuỗi. Khi thay đổi thiết lập định dạng, chương trình tính lại tên tự động; người dùng nên kiểm tra lại các tên đã sửa thủ công trước khi xuất.")
    r.p("Cơ chế tự lưu hủy lịch gọi trước và đặt lịch mới sau khoảng 700 ms khi có chỉnh sửa. Khi đang tải đợt, cờ _loading_project ngăn phát sinh lưu ngoài ý muốn. Hàm _serialize_row chỉ lấy dữ liệu nghiệp vụ cần lưu, không ghi các đối tượng giao diện như StringVar vào JSON.")
    r.h(3, "5.3.4. Thiết kế xuất ảnh và ghi lịch sử")
    r.table("Đặc tả quy trình xuất ảnh", ["Bước", "Xử lý và trạng thái"], [
        ["1", "Kiểm tra trạng thái ứng dụng, lưu dữ liệu và lấy các dòng có tên dự kiến không rỗng."],
        ["2", "Nhận xác nhận về số lượng và thư mục đích."],
        ["3", "begin_export kiểm tra phạm vi ảnh và ghi lần xuất, snapshot, tên yêu cầu, trạng thái Chưa xác nhận."],
        ["4", "copy_to_folder tạo bản sao; chọn hậu tố khi tên đích đã có."],
        ["5", "finish_item ghi Thành công và đường dẫn thực tế, hoặc Thất bại và lỗi."],
        ["6", "Tổng hợp kết quả; nếu cập nhật lịch sử thất bại thì dừng để kiểm tra thay vì tiếp tục báo hoàn tất."]], [0.12, 0.88])
    r.h(3, "5.3.5. Thiết kế đối chiếu và báo cáo")
    r.p("Hàm inventory đọc ảnh của đợt và xác định khả năng tìm thấy tệp. Hàm compare kiểm tra hai đợt, nhóm dữ liệu theo location_key rồi tạo các dòng đối chiếu. Những ảnh không tạo được khóa hợp lệ được đếm riêng, tránh đưa vào một nhóm vị trí giả định. Tên ảnh, ngày và số lần xuất không làm tăng số ảnh tại vị trí khảo sát.")
    r.p("Hàm export_report tạo bốn trang cơ bản: Tổng quan, Chi tiết ảnh, Lịch sử xuất và Lịch sử xử lý. Khi có tham chiếu, hàm thêm Đối chiếu và Cần bổ sung. Các bảng có tiêu đề, đường kẻ, bộ lọc và cố định dòng tiêu đề. Khi không có dữ liệu, trang hiển thị thông báo tương ứng; không tạo ra số liệu giả để lấp bảng.")
    r.h(3, "5.3.6. Triển khai và bảo trì")
    r.p("Ứng dụng hiện được chạy trong môi trường Python có các thư viện cần thiết, chưa phải bộ cài độc lập. Bộ khởi động tìm môi trường Python phù hợp và mở chương trình trong thư mục dự án. Khi chuyển sang máy khác, cần kiểm tra thư viện, tính tương thích PyTorch/torchvision và khả năng nạp mô hình OCR, đồng thời chuẩn bị các đường dẫn dữ liệu hợp lệ.")
    r.p("Tách môđun giúp thay đổi thuật toán OCR mà ít tác động đến cách lưu trữ, hoặc cải tiến báo cáo mà không thay đổi giao diện quét. Khi thay đổi lược đồ, cần có quy trình nâng phiên bản và chuyển dữ liệu. Các cải tiến ưu tiên gồm bổ sung kiểm tra tên tệp, tăng khả năng nhận dạng làn, hỗ trợ tìm lại ảnh di chuyển và đánh giá nhu cầu tách các trường JSON thành cột để truy vấn thuận tiện hơn.")
