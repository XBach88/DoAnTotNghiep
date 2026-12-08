"""Nội dung mô tả 18 chức năng lá, dùng chung cho tài liệu và bộ sinh chương."""

INTRO = (
    "Chức năng lá là chức năng ở mức thấp nhất của cây phân cấp và không được phân rã tiếp trong phạm vi phân tích này. "
    "Hệ thống có 18 chức năng lá thuộc 5 nhóm; mã và tên dưới đây thống nhất với BFD và các tiến trình DFD mức 2. "
    "Mỗi chức năng được mô tả theo mục đích, đầu vào, xử lý và đầu ra. Một chức năng lá có thể được thực hiện tự động trong chương trình, không nhất thiết tương ứng với một nút riêng trên giao diện."
)

# Mã: (mục đích, đầu vào, xử lý, đầu ra)
LEAF_SPECS = {
    "1.1": (
        "Tạo hồ sơ dự án để tổ chức các đợt khảo sát thuộc cùng một công việc hoặc công trình.",
        "Tên dự án do người sử dụng nhập.",
        "Loại bỏ khoảng trắng ở hai đầu tên, kiểm tra tên không rỗng và lưu dự án cùng mã định danh, thời điểm tạo. Các dự án có thể trùng tên nhưng được phân biệt bằng mã.",
        "Bản ghi dự án mới trong D1 và danh mục dự án được cập nhật; thông báo lỗi nếu tên không hợp lệ hoặc không lưu được dữ liệu."
    ),
    "1.2": (
        "Tạo một đợt khảo sát để tập hợp ảnh và lịch sử xử lý theo từng lần khảo sát của dự án.",
        "Dự án đã chọn và tên đợt khảo sát mới.",
        "Kiểm tra tên đợt không rỗng và không trùng tên đợt khác trong cùng dự án; lưu mã đợt, mã dự án, tên, thời điểm tạo và thiết lập ban đầu.",
        "Bản ghi đợt khảo sát mới trong D2 và danh mục đợt được cập nhật; thông báo nếu tên trống, trùng hoặc xảy ra lỗi lưu trữ."
    ),
    "1.3": (
        "Thiết lập phạm vi làm việc và khôi phục dữ liệu để người sử dụng tiếp tục xử lý một đợt đã có.",
        "Dự án và đợt khảo sát do người sử dụng lựa chọn.",
        "Lưu thông tin đang làm việc trước khi chuyển đợt; đọc thông tin dự án, đợt, danh sách ảnh và thiết lập đã lưu. Nạp lại thư mục nguồn, thư mục kết quả, tùy chọn đặt tên và các thông tin ảnh đã hiệu chỉnh.",
        "Đợt khảo sát đang mở, bảng ảnh và thiết lập làm việc tương ứng; việc mở lại đợt không tự quét OCR lại các ảnh đã lưu."
    ),
    "2.1": (
        "Xác định tập ảnh mới cần đưa vào quy trình nhận dạng của đợt khảo sát đang mở.",
        "Thư mục ảnh nguồn, yêu cầu quét và các đường dẫn ảnh đã ghi nhận trong đợt.",
        "Kiểm tra đã mở đợt và chọn thư mục; liệt kê ảnh JPG, JPEG, PNG rồi loại các đường dẫn đã có trong đợt. Thông báo khi thư mục không truy cập được hoặc không có ảnh mới. Việc nhận biết ảnh đã có dựa trên đường dẫn, không so sánh nội dung ảnh.",
        "Danh sách ảnh mới chuyển sang chức năng 2.2 và thông báo tiếp nhận ảnh."
    ),
    "2.2": (
        "Tự động nhận dạng thông tin trên ảnh để giảm việc nhập liệu thủ công.",
        "Ảnh mới, thông tin EXIF nếu có và quy tắc nhận dạng, viết tắt làn.",
        "Thực hiện OCR, phân tích văn bản để trích xuất lý trình, ngày và mã làn. Ưu tiên ngày từ EXIF khi có; giữ văn bản nhận dạng và thông tin cần kiểm tra để hỗ trợ người sử dụng rà soát. Thông tin không nhận dạng được được chuyển tiếp để hiệu chỉnh.",
        "Kết quả OCR, lý trình, ngày, mã làn và cảnh báo hoặc lý do cần kiểm tra, chuyển sang chức năng 2.3."
    ),
    "2.3": (
        "Cho phép kiểm tra, sửa thông tin nhận dạng và xác định tên ảnh dự kiến trước khi xuất.",
        "Kết quả nhận dạng, thông tin người sử dụng sửa và thiết lập đặt tên của đợt.",
        "Tiếp nhận chỉnh sửa lý trình, ngày, làn hoặc tên dự kiến. Khi tạo tên tự động, chuẩn hóa lý trình và ghép các thành phần theo thứ tự đã chọn; ngày và làn có thể bật hoặc tắt. Nếu không có lý trình hợp lệ thì không tạo được tên tự động. Tên dự kiến chưa làm thay đổi tệp ảnh nguồn.",
        "Bảng thông tin ảnh đã hiệu chỉnh, tên dự kiến để người sử dụng kiểm tra và dữ liệu chuyển sang chức năng 2.4."
    ),
    "2.4": (
        "Lưu thông tin ảnh và thiết lập làm việc, đồng thời lưu dấu vết thay đổi để có thể mở lại hoặc tra cứu.",
        "Thông tin ảnh hiện hành, thiết lập của đợt và dữ liệu ảnh đã lưu để kiểm tra thay đổi.",
        "Thêm ảnh mới hoặc cập nhật ảnh theo đường dẫn trong cùng đợt; chỉ ghi sự kiện xử lý khi thông tin ảnh thay đổi. Lưu kết quả sau mỗi ảnh OCR; các chỉnh sửa được tự lưu sau khoảng 0,7 giây ngừng nhập hoặc khi người sử dụng bấm Lưu thông tin.",
        "Thông tin ảnh trong D3, sự kiện và bản chụp thông tin trong D4, thiết lập trong D2 cùng kết quả lưu hoặc thông báo lỗi."
    ),
    "3.1": (
        "Xác định danh sách ảnh và thư mục đích cho một yêu cầu xuất ảnh theo tên mới.",
        "Yêu cầu xuất, thông tin ảnh hiện hành, tên dự kiến, thư mục đích và xác nhận của người sử dụng.",
        "Kiểm tra đã mở đợt, đã chọn thư mục đích và lưu được thông tin hiện hành; chọn các dòng có tên dự kiến không rỗng. Hiển thị số ảnh, nơi lưu để người sử dụng xác nhận. Chương trình chưa kiểm tra toàn diện các quy tắc nghiệp vụ đối với tên nhập thủ công.",
        "Danh sách ảnh cần xuất và thư mục đích chuyển sang chức năng 3.2; thông báo nếu chưa đủ điều kiện xuất."
    ),
    "3.2": (
        "Ghi nhận yêu cầu xuất trước khi sao chép để vẫn theo dõi được một lần xuất bị gián đoạn.",
        "Mã đợt, thư mục đích, danh sách mã ảnh và tên yêu cầu từ chức năng 3.1.",
        "Tạo bản ghi lần xuất, kiểm tra ảnh thuộc đợt đang xuất và tạo chi tiết cho từng ảnh. Mỗi chi tiết giữ bản chụp thông tin ảnh, tên yêu cầu và trạng thái ban đầu Chưa xác nhận. Nếu không ghi được lịch sử thì dừng trước bước sao chép.",
        "Lần xuất và các chi tiết trong D5; danh sách ảnh kèm mã chi tiết xuất chuyển sang chức năng 3.3."
    ),
    "3.3": (
        "Tạo bản sao ảnh mang tên mới trong thư mục kết quả, giữ nguyên ảnh nguồn.",
        "Tệp ảnh nguồn, tên yêu cầu, thư mục đích và mã chi tiết xuất.",
        "Sao chép từng ảnh vào thư mục đích. Nếu tên đích đã tồn tại, thêm hậu tố _2, _3… để tìm tên chưa có. Ghi nhận đường dẫn thực tế khi sao chép thành công hoặc nội dung lỗi khi thất bại.",
        "Bản sao ảnh trong D6 và kết quả sao chép từng ảnh chuyển sang chức năng 3.4."
    ),
    "3.4": (
        "Hoàn tất lịch sử xuất và cung cấp kết quả cho người sử dụng.",
        "Mã chi tiết xuất, kết quả sao chép, đường dẫn thực tế hoặc thông tin lỗi của từng ảnh.",
        "Cập nhật chi tiết xuất thành Thành công hoặc Thất bại, kèm đường dẫn hoặc lỗi và thời điểm cập nhật; tổng hợp số ảnh thành công, thất bại. Nếu không ghi được kết quả, dừng xuất để kiểm tra lịch sử; mục chưa cập nhật có thể còn trạng thái Chưa xác nhận.",
        "Lịch sử xuất được cập nhật trong D5, thông báo tổng kết và lựa chọn mở thư mục kết quả. Xuất lại không tạo thêm bản ghi ảnh trong D3."
    ),
    "4.1": (
        "Xác định phạm vi dữ liệu lịch sử mà người sử dụng muốn xem.",
        "Yêu cầu xem lịch sử và mã đợt khảo sát đang mở.",
        "Kiểm tra đã chọn đợt, chờ quét OCR hoàn tất và lưu thông tin hiện hành trước khi tra cứu. Sử dụng đợt đang mở làm phạm vi; giao diện hiện tại chưa có bộ lọc lịch sử theo khoảng ngày hoặc theo người sử dụng.",
        "Phạm vi tra cứu hợp lệ chuyển sang chức năng 4.2 hoặc thông báo điều kiện chưa đáp ứng."
    ),
    "4.2": (
        "Tập hợp dữ liệu về quá trình ghi nhận, chỉnh sửa và xuất ảnh của đợt được yêu cầu.",
        "Mã đợt trong phạm vi tra cứu, lịch sử xử lý ở D4 và lịch sử xuất ở D5.",
        "Đọc các sự kiện gắn với ảnh của đợt và các chi tiết thuộc những lần xuất của đợt. Khôi phục thông tin từ bản chụp tại thời điểm sự kiện hoặc lần xuất, bảo đảm lịch sử phản ánh dữ liệu lúc thực hiện, kể cả khi thông tin ảnh hiện tại đã được sửa.",
        "Hai tập dữ liệu lịch sử xử lý và lịch sử xuất chuyển sang chức năng 4.3."
    ),
    "4.3": (
        "Trình bày lịch sử để người sử dụng kiểm tra các thao tác và kết quả đã thực hiện.",
        "Dữ liệu lịch sử xử lý và lịch sử xuất do chức năng 4.2 cung cấp.",
        "Hiển thị hai bảng: lịch sử xử lý gồm thời gian, thao tác và thông tin ảnh; lịch sử xuất gồm lần xuất, thời gian, tên yêu cầu, đường dẫn thực tế, kết quả và lỗi. Thời gian trên cửa sổ lịch sử được hiển thị theo UTC; nếu chưa có dữ liệu thì bảng không có bản ghi.",
        "Cửa sổ tra cứu lịch sử của đợt đang mở, hỗ trợ xem các bản ghi bằng thanh cuộn."
    ),
    "5.1": (
        "Xác định đợt cần lập báo cáo, nhu cầu đối chiếu và vị trí lưu kết quả.",
        "Đợt đang mở, đợt tham chiếu tùy chọn và đường dẫn tệp Excel do người sử dụng chọn.",
        "Lưu thông tin hiện hành và đọc thông tin dự án, các đợt liên quan. Nếu có đối chiếu, chỉ chấp nhận hai đợt khác nhau thuộc cùng dự án. Cho phép chọn Không đối chiếu để lập báo cáo riêng cho đợt hiện tại.",
        "Phạm vi báo cáo và nơi lưu hợp lệ chuyển sang chức năng 5.2; thông báo khi phạm vi không hợp lệ."
    ),
    "5.2": (
        "Tổng hợp dữ liệu và tình trạng tệp làm cơ sở cho thống kê, đối chiếu và lập báo cáo.",
        "Phạm vi báo cáo, thông tin ảnh trong D3, lịch sử xử lý trong D4, lịch sử xuất trong D5 và tình trạng tệp trong D6.",
        "Đọc dữ liệu các đợt được chọn và lịch sử của đợt hiện tại. Với mỗi ảnh, kiểm tra tệp nguồn hoặc ít nhất một bản xuất thành công còn tồn tại. Phân biệt số ảnh đã ghi nhận với số ảnh còn tìm thấy tệp; nhiều lần xuất của một ảnh không được tính thành nhiều ảnh khảo sát.",
        "Tập ảnh, dữ liệu lịch sử, tình trạng tệp và các số liệu tổng hợp để chức năng 5.3 xử lý tiếp."
    ),
    "5.3": (
        "Xác định chênh lệch số lượng ảnh giữa hai đợt theo từng vị trí khảo sát.",
        "Dữ liệu ảnh, tình trạng tệp của đợt hiện tại và đợt tham chiếu, nếu có.",
        "Chuẩn hóa lý trình về mét và mã làn để nhóm ảnh, không dùng ngày chụp làm khóa đối chiếu. Thống kê riêng ảnh thiếu hoặc sai lý trình, thiếu mã làn. So sánh số ảnh tại từng nhóm để xác định vị trí mới, chưa có ảnh, ít hơn, nhiều hơn hoặc bằng số lượng; phân biệt ảnh cần bổ sung với ảnh đã ghi nhận nhưng mất tệp. Nếu không chọn tham chiếu thì chuyển số liệu tổng hợp sang bước lập báo cáo.",
        "Số liệu báo cáo và kết quả đối chiếu nếu có, gồm danh sách vị trí cần bổ sung hoặc tìm lại tệp. Bằng số lượng chưa khẳng định đủ góc chụp hay nội dung ảnh."
    ),
    "5.4": (
        "Cung cấp báo cáo Excel để người sử dụng lưu trữ, kiểm tra và phục vụ tổng hợp công việc.",
        "Thông tin dự án, đợt khảo sát, số liệu tổng hợp, dữ liệu lịch sử, kết quả đối chiếu tùy chọn và nơi lưu.",
        "Tạo tệp .xlsx gồm các trang Tổng quan, Chi tiết ảnh, Lịch sử xuất và Lịch sử xử lý; thêm Đối chiếu và Cần bổ sung khi có đợt tham chiếu. Định dạng bảng, bộ lọc, tiêu đề và các số liệu cần chú ý; thời gian lịch sử trong Excel được chuyển sang giờ Việt Nam (UTC+7).",
        "Tệp báo cáo Excel và thông báo đường dẫn đã lưu hoặc lỗi xuất báo cáo. Báo cáo được tính từ dữ liệu tại thời điểm yêu cầu."
    ),
}


def description_blocks(groups):
    leaves = {code for _, children in groups.values() for code in children}
    if leaves != LEAF_SPECS.keys():
        raise ValueError("Danh sách mô tả phải khớp toàn bộ chức năng lá trong BFD.")
    blocks = [("text", INTRO)]
    for group, (title, children) in groups.items():
        blocks.append(("heading", 3, f"1.3.{group}. Mô tả chức năng lá — {title}"))
        for code, name in children.items():
            blocks.append(("text", f"Chức năng {code}. {name}"))
            for label, text in zip(("Mục đích", "Đầu vào", "Xử lý", "Đầu ra"), LEAF_SPECS[code]):
                blocks.append(("text", f"{label}: {text}"))
    return blocks
