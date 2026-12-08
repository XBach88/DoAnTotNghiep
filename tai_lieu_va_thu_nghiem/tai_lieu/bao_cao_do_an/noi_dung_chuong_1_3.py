"""Report chapters 1–3, based on the supplied assignment guide and project."""


def build(r):
    r.chapter(1, "Tổng quan về đề tài")
    r.p("Đề tài: Xây dựng ứng dụng quản lý và xử lý ảnh khảo sát hiện trường bằng OCR – ChainageTag.")
    r.h(2, "1.1. Lý do chọn đề tài")
    r.p("Ảnh hiện trường là một nguồn thông tin phục vụ theo dõi và tổng hợp công việc khảo sát. Trong khảo sát đường bộ, ảnh thường gắn với vị trí lý trình, ngày chụp và làn đường. Tuy nhiên, tên tệp do thiết bị tạo ra thường không thể hiện đầy đủ các thông tin này. Khi số lượng ảnh tăng, việc mở từng ảnh để đọc thông tin, đặt lại tên và phân loại theo từng đợt trở nên tốn thời gian.")
    r.p("Cách quản lý chủ yếu bằng thư mục và tên tệp còn gây khó khăn khi cần truy vết các lần chỉnh sửa, xác định một ảnh đã được xuất hay chưa và so sánh số lượng ảnh giữa hai đợt khảo sát. Một ảnh có thể được xuất nhiều lần với các tên khác nhau; nếu chỉ đếm tệp trong thư mục kết quả, người sử dụng có thể nhầm số bản sao với số ảnh khảo sát đã ghi nhận.")
    r.p("Kỹ thuật nhận dạng ký tự quang học (OCR) có thể hỗ trợ đọc chữ xuất hiện trên ảnh và đề xuất thông tin để đặt tên. Tuy vậy, ảnh mờ, nền phức tạp hoặc chữ chồng lên vật thể có thể làm kết quả nhận dạng sai. Vì thế, bài toán cần kết hợp nhận dạng tự động với khả năng kiểm tra, hiệu chỉnh và lưu lịch sử, thay vì chỉ đổi tên hàng loạt dựa trên kết quả OCR.")
    r.p("Từ nhu cầu đó, đề tài xây dựng ChainageTag dưới dạng ứng dụng máy tính để bàn. Ứng dụng tổ chức dữ liệu theo dự án và đợt khảo sát, hỗ trợ nhận dạng thông tin ảnh, tạo bản sao theo tên mới và lập báo cáo. Cách tiếp cận này đồng thời tạo điều kiện vận dụng kiến thức phân tích hệ thống, thiết kế cơ sở dữ liệu, xử lý ảnh và kiểm thử phần mềm trong một bài toán có phạm vi cụ thể.")
    r.h(2, "1.2. Mục tiêu của đề tài")
    r.p("Mục tiêu tổng quát là xây dựng một ứng dụng hỗ trợ quản lý và xử lý ảnh khảo sát trên máy cá nhân, giúp giảm thao tác nhập thông tin và giữ được liên hệ giữa ảnh nguồn, dữ liệu hiệu chỉnh, lịch sử xử lý và các bản ảnh đã xuất.")
    r.table("Mục tiêu cụ thể và căn cứ đánh giá", ["Mã", "Mục tiêu", "Căn cứ đánh giá"], [
        ["MT01", "Tổ chức ảnh theo dự án và đợt khảo sát.", "Tạo, mở lại đợt và khôi phục dữ liệu đã lưu."],
        ["MT02", "Nhận dạng lý trình, ngày và mã làn; cho phép hiệu chỉnh.", "Đối chiếu kết quả OCR với nhãn; kiểm tra chỉnh sửa trên giao diện."],
        ["MT03", "Xuất bản sao ảnh theo tên lựa chọn và theo dõi kết quả.", "Giữ nguyên ảnh nguồn, xử lý trùng tên, ghi nhận thành công/thất bại."],
        ["MT04", "Lưu và tra cứu lịch sử xử lý, lịch sử xuất.", "Bản chụp thông tin lịch sử không thay đổi khi sửa thông tin hiện hành."],
        ["MT05", "Lập báo cáo và đối chiếu số lượng ảnh giữa hai đợt.", "Xuất Excel; nhận diện chênh lệch theo lý trình và mã làn, phân biệt ảnh mất tệp."],
        ["MT06", "Xây dựng hồ sơ phân tích, thiết kế và kiểm chứng.", "BFD, DFD, ER, lược đồ dữ liệu và thiết kế môđun nhất quán với chương trình."]], [0.12, 0.43, 0.45])
    r.h(2, "1.3. Nội dung nghiên cứu")
    r.p("Nội dung thứ nhất là nghiên cứu quy trình xử lý ảnh khảo sát và xác định các thông tin cần quản lý. Trọng tâm gồm cách tổ chức dự án, đợt khảo sát, thông tin mô tả ảnh, quy tắc đặt tên và yêu cầu truy vết. Việc khảo sát trong phạm vi báo cáo dựa trên ảnh, tài liệu và chương trình hiện có; các vai trò nghiệp vụ được mô hình hóa để xác định phạm vi hệ thống.")
    r.p("Nội dung thứ hai là phân tích hệ thống theo hướng chức năng. Từ yêu cầu nghiệp vụ, xây dựng cây phân cấp, đặc tả các chức năng lá, biểu đồ luồng dữ liệu các mức và các kho dữ liệu. Sau đó xác định thực thể, quan hệ, khóa và ràng buộc để hình thành mô hình dữ liệu phục vụ các chức năng.")
    r.p("Nội dung thứ ba là lựa chọn công nghệ và thiết kế ứng dụng. Đề tài sử dụng Python, EasyOCR, Pillow, Tkinter/CustomTkinter, SQLite và openpyxl; phân chia chương trình thành các môđun giao diện, nhận dạng, lưu trữ, thao tác tệp và lập báo cáo. Nội dung cuối cùng là kiểm thử chức năng và phân tích kết quả OCR dựa trên dữ liệu thực nghiệm có nguồn gốc xác định.")
    r.h(2, "1.4. Phạm vi nghiên cứu")
    r.table("Phạm vi và giới hạn của đề tài", ["Khía cạnh", "Phạm vi thực hiện"], [
        ["Đối tượng dữ liệu", "Ảnh JPG/JPEG/PNG có thông tin hiện trường; tập trung vào lý trình, ngày chụp và mã làn."],
        ["Môi trường", "Ứng dụng desktop được kiểm tra trên Windows; dữ liệu nghiệp vụ lưu cục bộ bằng SQLite, ảnh nằm trên hệ thống tệp."],
        ["Người sử dụng", "Người trực tiếp tiếp nhận, hiệu chỉnh, xuất ảnh và lập báo cáo; chưa triển khai tài khoản hay phân quyền."],
        ["Nhận dạng", "Tận dụng mô hình có sẵn của EasyOCR, kết hợp xử lý vùng ảnh và quy tắc trích xuất; không huấn luyện một mô hình học sâu mới."],
        ["Đối chiếu", "So sánh số lượng theo lý trình và mã làn giữa hai đợt khác nhau thuộc cùng dự án; không đánh giá nội dung hay góc chụp."],
        ["Lưu trữ và chia sẻ", "Làm việc trên máy cá nhân; chưa đồng bộ nhiều máy, chưa quản lý phiên bản ảnh bằng mã băm và chưa có dịch vụ máy chủ."]])
    r.p("Kết quả đánh giá được giới hạn trong các bộ ảnh và tình huống kiểm thử được trình bày ở Chương 6. Báo cáo không đặt một ngưỡng chính xác tuyệt đối cho mọi ảnh hiện trường và không suy rộng thời gian đo trên một máy thành cam kết hiệu năng trên mọi cấu hình.")
    r.h(2, "1.5. Bố cục của đồ án")
    r.p("Báo cáo được tổ chức theo cấu trúc sáu chương trong hướng dẫn học phần [1]. Chương 1 giới thiệu lý do chọn đề tài, mục tiêu, nội dung và phạm vi. Chương 2 khảo sát nhiệm vụ, vai trò nghiệp vụ, quy trình xử lý, hạn chế và yêu cầu đối với hệ thống. Chương 3 trình bày cơ sở lý thuyết và lựa chọn công nghệ.")
    r.p("Chương 4 phân tích chức năng và dữ liệu theo hướng chức năng. Chương 5 thiết kế kiến trúc, giao diện, cơ chế kiểm soát, tệp dữ liệu và các môđun. Chương 6 trình bày giao diện chương trình, kiểm thử và số liệu thực nghiệm. Phần kết luận đánh giá mức độ đạt mục tiêu; tài liệu tham khảo và phụ lục cung cấp nguồn kiểm chứng, lược đồ SQL và chỉ dẫn sử dụng.")

    r.chapter(2, "Khảo sát hệ thống")
    r.p("Chương này khảo sát bài toán tổ chức và xử lý ảnh hiện trường dựa trên nguồn dữ liệu sẵn có của đề tài. Phương pháp sử dụng gồm đọc tài liệu, xem cấu trúc ảnh và kết quả OCR đã lưu, phân tích mã nguồn, chạy thử các chức năng với dữ liệu minh họa. Các file Word về website bán đồ gia dụng và quản lý nội thất chỉ là tài liệu mẫu; thông tin tổ chức, nhân sự và phỏng vấn trong các file đó không được sử dụng làm kết quả khảo sát của ChainageTag.")
    r.h(2, "2.1. Nhiệm vụ cơ bản")
    r.p("Nhiệm vụ cơ bản của hệ thống nghiệp vụ là tiếp nhận ảnh khảo sát, tổ chức ảnh theo công việc và thời điểm khảo sát, xác định thông tin vị trí, tạo bộ ảnh thuận tiện cho tra cứu và tổng hợp kết quả. Các ảnh được gắn với dự án và đợt khảo sát để phân biệt những lần thu thập dữ liệu khác nhau trên cùng công trình.")
    r.p("Đối với từng ảnh, cần biết tệp nguồn nằm ở đâu, thông tin lý trình/ngày/làn hiện hành là gì và tên dự kiến dùng khi xuất. Đối với quá trình xử lý, cần biết những lần thông tin thay đổi và kết quả xuất ảnh. Đối với báo cáo, cần tổng hợp số ảnh đã ghi nhận, số ảnh còn tìm thấy tệp và các vị trí chênh lệch số lượng khi có đợt tham chiếu.")
    r.table("Nguồn thông tin khảo sát và giá trị sử dụng", ["Nguồn", "Thông tin khai thác", "Giới hạn"], [
        ["Ảnh và bảng nhãn kiểm tra", "Dạng chữ trên ảnh, lý trình, ngày, mã làn và tình huống OCR khó.", "Chỉ phản ánh tập ảnh được cung cấp."],
        ["HUONG_DAN.md và tài liệu OCR", "Luồng sử dụng, quy tắc nghiệp vụ và phương pháp đo đã áp dụng.", "Cần kiểm tra lại với mã nguồn hiện tại."],
        ["Mã nguồn và lược đồ SQLite", "Chức năng thực tế, điều kiện kiểm tra, dữ liệu lưu và giới hạn triển khai.", "Không thay thế ý kiến xác nhận của người dùng nghiệp vụ."],
        ["Chạy thử với dữ liệu minh họa", "Khả năng tạo/mở đợt, hiệu chỉnh, lưu, xuất và tra cứu.", "Không được coi là phỏng vấn hoặc nghiệm thu tại đơn vị thực tế."]])
    r.h(2, "2.2. Cơ cấu tổ chức")
    r.p("Do tài liệu đầu vào chưa có sơ đồ tổ chức của một đơn vị triển khai cụ thể, đề tài mô tả các vai trò theo công việc thay vì gán tên phòng ban hoặc nhân sự thực tế. Các vai trò có thể do cùng một người đảm nhiệm. Trong phạm vi phần mềm, chúng được quy về một tác nhân ngoài là Người sử dụng, vì phiên bản hiện tại không quản lý đăng nhập và phân quyền.")
    r.table("Vai trò trong quy trình nghiệp vụ", ["Vai trò", "Nhiệm vụ", "Sản phẩm bàn giao"], [
        ["Người thu thập ảnh", "Chụp ảnh tại hiện trường, tập hợp theo đợt và chuyển ảnh cho người xử lý.", "Thư mục ảnh nguồn và thông tin đợt khảo sát."],
        ["Người xử lý ảnh", "Tổ chức dự án/đợt, kiểm tra thông tin nhận dạng, hiệu chỉnh và xuất ảnh.", "Thông tin ảnh đã lưu và bộ ảnh theo tên mới."],
        ["Người tổng hợp, kiểm tra", "Tra cứu lịch sử, lập báo cáo và xem chênh lệch giữa các đợt.", "Báo cáo Excel và danh sách vị trí cần kiểm tra/bổ sung."]])
    r.p("Việc mô hình hóa vai trò giúp xác định trách nhiệm nghiệp vụ, nhưng không đồng nghĩa chương trình đã có ba loại tài khoản. Các bước chụp ảnh và chuyển giao ngoài hiện trường nằm ngoài phạm vi tự động hóa của ứng dụng; ChainageTag bắt đầu xử lý khi ảnh đã có trong thư mục trên máy.")
    r.h(2, "2.3. Quy trình xử lý")
    r.h(3, "2.3.1. Quy trình nghiệp vụ trước khi có công cụ hỗ trợ")
    r.p("Quy trình thủ công được sử dụng làm mô hình đối chiếu: người xử lý nhận thư mục ảnh, xem từng ảnh để đọc thông tin, nhập hoặc sửa tên tệp, phân loại kết quả và tổng hợp bằng bảng tính. Khi cần đối chiếu các đợt, người tổng hợp phải quy các ảnh về cùng vị trí và đếm số lượng. Đây là mô tả quy trình nghiệp vụ của bài toán; báo cáo chưa có số đo thời gian lao động hoặc biên bản phỏng vấn để định lượng hiệu quả của cách làm thủ công.")
    r.table("Các bước xử lý thủ công và điểm dễ sai sót", ["Bước", "Công việc", "Điểm cần kiểm soát"], [
        ["1", "Tiếp nhận và phân loại ảnh theo dự án, đợt.", "Nhầm đợt, thiếu ảnh hoặc trùng đường dẫn trong danh sách."],
        ["2", "Mở ảnh và đọc lý trình, ngày, làn.", "Chữ mờ, nhầm chữ số hoặc không thống nhất mã làn."],
        ["3", "Đặt tên và sao chép ảnh vào thư mục kết quả.", "Trùng tên, ghi đè hoặc mất liên hệ với ảnh nguồn."],
        ["4", "Tổng hợp số lượng và đối chiếu đợt trước.", "Đếm bản sao như ảnh mới; không tách ảnh mất tệp khỏi ảnh chưa ghi nhận."],
        ["5", "Kiểm tra lại thông tin đã chỉnh sửa.", "Khó biết giá trị tại thời điểm xử lý nếu không có lịch sử."]], [0.10, 0.44, 0.46])
    r.h(3, "2.3.2. Quy trình đề xuất với ChainageTag")
    r.p("Người sử dụng tạo hoặc mở dự án và đợt khảo sát, chọn thư mục ảnh rồi yêu cầu quét. Hệ thống lọc các đường dẫn đã ghi nhận trong đợt, nhận dạng các ảnh mới và đưa kết quả lên bảng. Người sử dụng kiểm tra lý trình, ngày, làn, lựa chọn thành phần và thứ tự tên; có thể sửa trực tiếp tên dự kiến. Dữ liệu được lưu để có thể tiếp tục ở lần làm việc sau.")
    r.p("Khi xuất ảnh, hệ thống yêu cầu thư mục đích và xác nhận, ghi nhận lần xuất trước khi sao chép, rồi cập nhật kết quả từng ảnh. Sau đó người sử dụng có thể xem lịch sử hoặc xuất báo cáo. Đối chiếu là lựa chọn bổ sung: khi chọn đợt tham chiếu trong cùng dự án, báo cáo có thêm các trang phản ánh chênh lệch số lượng theo lý trình và mã làn.")
    r.table("Dữ liệu vào và ra của quy trình đề xuất", ["Giai đoạn", "Đầu vào", "Đầu ra"], [
        ["Chuẩn bị", "Tên dự án, đợt và thư mục nguồn.", "Phạm vi làm việc và danh sách ảnh mới."],
        ["Nhận dạng, kiểm tra", "Ảnh và thiết lập tên.", "Thông tin ảnh, cảnh báo và tên dự kiến."],
        ["Lưu, xuất", "Thông tin đã kiểm tra và thư mục đích.", "Dữ liệu lưu, bản sao ảnh và lịch sử xuất."],
        ["Tổng hợp", "Đợt hiện tại và tham chiếu tùy chọn.", "Báo cáo thống kê, đối chiếu và danh sách cần bổ sung."]])
    r.h(2, "2.4. Phê phán hiện trạng của hệ thống")
    r.p("Thao tác đọc và đặt tên thủ công có tính lặp lại cao, phụ thuộc vào khả năng quan sát và sự nhất quán của người thực hiện. Tên tệp đơn thuần không đủ để biểu diễn toàn bộ lịch sử xử lý. Ngoài ra, việc lưu các đợt trong nhiều thư mục khiến thông tin bị phân tán, khó kiểm tra mối liên hệ giữa dữ liệu đã ghi nhận và tệp ảnh còn tồn tại.")
    r.p("Ứng dụng OCR giúp giảm nhập liệu nhưng cũng tạo ra rủi ro nếu kết quả nhận dạng được sử dụng ngay mà không kiểm tra. Một chữ số lý trình sai có thể đưa ảnh sang vị trí đối chiếu khác. Vì vậy, tiêu chí thiết kế cần ưu tiên khả năng giữ nguyên thông tin nguồn, phát hiện kết quả không chắc chắn và cho phép hiệu chỉnh, thay vì chỉ tăng tỷ lệ có kết quả.")
    r.p("Trong phiên bản hiện tại, các hạn chế còn tồn tại gồm phụ thuộc vào đường dẫn tệp, chưa xác định ảnh trùng nội dung, chưa đánh giá góc chụp và chưa có phân quyền. Những điểm này được xác định là giới hạn phạm vi hoặc hướng phát triển; không được mô tả như các chức năng đã hoàn thành.")
    r.h(2, "2.5. Yêu cầu đối với hệ thống mới")
    r.h(3, "2.5.1. Yêu cầu chức năng")
    r.table("Yêu cầu chức năng và nhóm xử lý", ["Mã", "Yêu cầu", "Nhóm chức năng"], [
        ["YC01", "Tạo dự án, tạo đợt và mở lại đợt với dữ liệu đã lưu.", "1. Quản lý dự án và đợt"],
        ["YC02", "Bổ sung ảnh mới, không quét lại đường dẫn đã có trong cùng đợt.", "2. Nhận dạng và cập nhật"],
        ["YC03", "Trích xuất lý trình, ngày, làn; cho sửa và lựa chọn quy tắc tạo tên.", "2. Nhận dạng và cập nhật"],
        ["YC04", "Lưu thông tin hiện hành, cấu hình và lịch sử thay đổi.", "2. Nhận dạng và cập nhật"],
        ["YC05", "Sao chép ảnh theo tên mới, tránh trùng tên và ghi kết quả từng ảnh.", "3. Xuất ảnh"],
        ["YC06", "Tra cứu lịch sử xử lý và xuất theo đợt.", "4. Tra cứu lịch sử"],
        ["YC07", "Lập báo cáo riêng cho một đợt hoặc đối chiếu hai đợt cùng dự án.", "5. Đối chiếu và báo cáo"],
        ["YC08", "Tách số ảnh đã ghi nhận, ảnh còn tệp và ảnh thiếu thông tin đối chiếu.", "5. Đối chiếu và báo cáo"]], [0.12, 0.58, 0.30])
    r.h(3, "2.5.2. Yêu cầu phi chức năng và dữ liệu")
    r.p("Về tính toàn vẹn, mỗi đợt thuộc một dự án, mỗi ảnh thuộc một đợt và các bản ghi lịch sử phải gắn với đối tượng tồn tại. Việc xuất tạo bản sao, không đổi tên hoặc xóa ảnh gốc. Khi sao chép bị gián đoạn, hệ thống cần lưu được dấu vết chưa hoàn tất để người sử dụng kiểm tra.")
    r.p("Về khả năng sử dụng, giao diện sử dụng tiếng Việt, hiển thị trạng thái nhận dạng, tiến độ và phản hồi khi thiếu dữ liệu. Tác vụ OCR chạy ở luồng làm việc để giao diện có thể tiếp tục cập nhật. Về bảo trì, các thành phần xử lý ảnh, lưu trữ và báo cáo được tách thành môđun. Về vận hành, dữ liệu có thể sao lưu bằng cách sao chép cơ sở dữ liệu và các thư mục ảnh khi ứng dụng đã đóng.")

    r.chapter(3, "Cơ sở lý thuyết và công nghệ")
    r.h(2, "3.1. Phân tích và thiết kế theo hướng chức năng")
    r.p("Phân tích hướng chức năng mô tả hệ thống từ các công việc cần thực hiện và dữ liệu được xử lý. Biểu đồ phân cấp chức năng (BFD) tổ chức công việc theo quan hệ cha–con, từ chức năng tổng quát đến các chức năng lá. Biểu đồ này trả lời hệ thống làm gì, không thể hiện trình tự thao tác theo thời gian.")
    r.p("Biểu đồ luồng dữ liệu (DFD) thể hiện tiến trình, tác nhân ngoài, kho dữ liệu và luồng dữ liệu có hướng. Khi phân rã một tiến trình, dữ liệu đi qua ranh giới của tiến trình cha cần được bảo toàn ở mức con. Các luồng chỉ trao đổi giữa các tiến trình con là luồng nội bộ. Trong báo cáo, sơ đồ ngữ cảnh mô tả toàn hệ thống; mức 1 phân thành năm tiến trình chính; mức 2 thể hiện các chức năng lá.")
    r.p("Đề tài chọn hướng chức năng vì quy trình tiếp nhận, nhận dạng, lưu, xuất và tổng hợp ảnh có đầu vào/đầu ra rõ ràng. Chương trình có thể được tổ chức bằng các lớp Python để tái sử dụng giao diện và lưu trữ, nhưng điều đó không buộc mô hình phân tích phải chuyển sang hướng đối tượng. Chương 4 và Chương 5 sử dụng nhất quán nhánh hướng chức năng của hướng dẫn [1].")
    r.h(2, "3.2. Nhận dạng ký tự và trích xuất thông tin")
    r.h(3, "3.2.1. Khái niệm OCR và quy trình xử lý")
    r.p("OCR là quá trình chuyển thông tin ký tự trong ảnh thành văn bản có thể xử lý bằng chương trình. Với bài toán hiện trường, nhận dạng thường gồm xác định vùng có chữ, đọc văn bản và trích xuất các trường nghiệp vụ. Chất lượng đầu vào, kích thước chữ, nền ảnh và độ tương phản đều có thể ảnh hưởng đến kết quả.")
    r.p("EasyOCR cung cấp bộ đọc cho nhiều ngôn ngữ và trả về vùng chữ, văn bản, điểm tin cậy. Thư viện cho phép chạy trên CPU và nạp mô hình một lần để dùng lại trong nhiều lượt nhận dạng [4]. ChainageTag dùng bộ đọc tiếng Việt và tiếng Anh với gpu=False; phần xử lý nghiệp vụ sau OCR được cài đặt riêng trong ocr_engine.py [2].")
    r.h(3, "3.2.2. Vùng quan tâm và kiểm tra kết quả")
    r.p("Thay vì luôn nhận dạng toàn bộ ảnh, chương trình ưu tiên các vùng có khả năng chứa thông tin hiện trường. Khi tìm được bố cục chữ phù hợp, OCRSession có thể sử dụng lại vị trí vùng chữ để giảm công việc phát hiện trên ảnh tiếp theo. Cơ chế này chỉ tái sử dụng vị trí, không lấy giá trị lý trình của ảnh trước làm kết quả cho ảnh sau.")
    r.p("Đối với dòng lý trình, mã nguồn thực hiện xác minh qua các biến thể ảnh và kiểm tra sự thống nhất của kết quả đọc. Các ngưỡng sáng 230 và 210 tạo hai biến thể tách chữ sáng; ảnh xám được giữ làm phương án bổ sung. Khi các lần đọc rõ thống nhất, có thể dừng sớm; khi mâu thuẫn hoặc thiếu bằng chứng, kết quả được đưa vào diện cần kiểm tra. Đây là quy tắc của chương trình, không phải một mô hình mới được huấn luyện trong đồ án [2].")
    r.h(3, "3.2.3. Trích xuất lý trình, ngày và mã làn")
    r.p("Lý trình được biểu diễn theo dạng kmK+M, trong đó K là phần kilômét và M là phần mét. Khi đối chiếu, chuyển vị trí thành số mét theo công thức L = 1000 × K + M. Ví dụ km45+500 tương ứng 45.500 m. Kết quả chứa các khả năng mâu thuẫn cần được kiểm tra thay vì tự chọn một chữ số theo tên tệp hoặc theo ảnh lân cận.")
    r.p("Ngày có thể lấy từ thông tin EXIF hoặc văn bản OCR; chương trình ưu tiên ngày EXIF khi đọc được. Mã làn được suy ra bằng quy tắc chuẩn hóa và từ điển viết tắt trong abbreviations.json. Văn bản thiếu thông tin không được hiểu là đã xác định chắc chắn làn hoặc ngày. Người sử dụng có thể sửa các trường này trên bảng kết quả.")
    r.h(2, "3.3. Mô hình dữ liệu và lưu lịch sử")
    r.p("Mô hình thực thể–liên kết (ER) xác định các đối tượng cần lưu, thuộc tính và liên hệ giữa chúng. Khi chuyển sang mô hình quan hệ, mỗi thực thể hình thành một quan hệ; định danh trở thành khóa chính và liên kết một–nhiều được biểu diễn bằng khóa ngoại ở phía nhiều. Liên kết nhiều–nhiều giữa ảnh và lần xuất được giải quyết bằng quan hệ Chi tiết xuất.")
    r.p("Dữ liệu hiện hành và lịch sử có vai trò khác nhau. Bản ghi ảnh mô tả thông tin mới nhất, còn bản chụp thông tin tại mỗi sự kiện hoặc lần xuất cho biết giá trị tại thời điểm đó. Thiết kế này cho phép sửa thông tin ảnh mà vẫn truy vết được tên đã yêu cầu trong các lần xuất trước. Bản chụp ở đây là dữ liệu mô tả, không phải bản sao nội dung ảnh.")
    r.p("SQLite phù hợp với ứng dụng cục bộ vì lưu dữ liệu trên đĩa mà không cần một tiến trình máy chủ riêng; Python cung cấp môđun sqlite3 để làm việc với cơ sở dữ liệu này [8]. Khóa ngoại cần được bật trên kết nối để bảo đảm các liên kết được kiểm tra [7]. Trong đề tài, các thao tác ghi liên quan được đặt trong giao dịch SQLite, còn việc sao chép tệp được xử lý riêng.")
    r.h(2, "3.4. Giao diện và các thư viện hỗ trợ")
    r.p("Tkinter là giao diện Python cho bộ công cụ Tcl/Tk, cung cấp cửa sổ và các thành phần giao diện; ttk bổ sung các điều khiển theo chủ đề [5]. CustomTkinter cung cấp hệ thống widget, chủ đề, chế độ hiển thị và co giãn dùng để xây dựng giao diện của ứng dụng [6]. ChainageTag kết hợp các điều khiển CustomTkinter với bảng lịch sử ttk để phù hợp từng màn hình.")
    r.p("Pillow hỗ trợ đọc ảnh, chuyển chế độ màu và các thao tác ảnh được sử dụng trong môđun nhận dạng [9]. openpyxl hỗ trợ đọc và ghi tệp Excel theo định dạng Office Open XML [10]. Trong đề tài, openpyxl tạo các trang thống kê, lịch sử và đối chiếu; việc tính số liệu vẫn do các hàm nghiệp vụ của ứng dụng thực hiện.")
    r.h(2, "3.5. Nguyên tắc đối chiếu và đánh giá")
    r.p("Khóa đối chiếu là cặp (lý trình chuẩn hóa, mã làn). Mã làn được bỏ khoảng trắng và chuyển chữ hoa; các mã khác nhau về ý nghĩa không được tự suy luận là tương đương. Tại mỗi khóa, đặt N_trước là số ảnh đã ghi nhận ở đợt tham chiếu, N_nay là số ảnh đã ghi nhận ở đợt hiện tại và C_nay là số ảnh hiện tại còn tìm thấy tệp nguồn hoặc bản xuất thành công.")
    r.table("Các đại lượng đánh giá", ["Đại lượng", "Cách xác định"], [
        ["Ảnh cần bổ sung theo số lượng", "max(0, N_trước − N_nay)."],
        ["Ảnh đã ghi nhận nhưng mất tệp", "N_nay − C_nay."],
        ["Tỷ lệ nhận dạng đúng", "Số trường nhận dạng đúng chia cho số ảnh có nhãn của trường tương ứng."],
        ["Tỷ lệ cần kiểm tra lý trình", "Số ảnh không trả về lý trình chia cho số ảnh được chấm lý trình."],
        ["Thời gian trung bình", "Thời gian quét chia cho số ảnh; thời gian nạp mô hình được ghi riêng."]])
    r.p("Đánh giá OCR cần xem đồng thời số đúng, số sai được chấp nhận và số để trống cần kiểm tra. Tỷ lệ trả về kết quả cao chưa chắc tốt nếu nhiều kết quả sai. Tương tự, hai đợt có cùng số ảnh tại một vị trí chưa chứng minh đã có đủ nội dung hoặc góc chụp yêu cầu. Các đại lượng này được sử dụng đúng phạm vi trong Chương 6.")
    r.h(2, "3.6. Lựa chọn công nghệ cho đề tài")
    r.table("Công nghệ được chọn và lý do", ["Thành phần", "Lựa chọn", "Lý do trong phạm vi đề tài"], [
        ["Ngôn ngữ", "Python", "Kết nối được xử lý ảnh, giao diện, SQLite và Excel trong cùng chương trình."],
        ["Nhận dạng", "EasyOCR, PyTorch CPU", "Có mô hình nhận dạng sẵn; phù hợp thử nghiệm trên máy không cần GPU rời."],
        ["Xử lý ảnh", "Pillow", "Đọc ảnh, biến đổi vùng ảnh và đọc thông tin EXIF."],
        ["Giao diện", "Tkinter, CustomTkinter, ttk", "Phù hợp luồng xử lý tệp cục bộ và giao diện tiếng Việt."],
        ["Lưu trữ", "SQLite, sqlite3", "Không cần vận hành máy chủ cơ sở dữ liệu; đủ cho phạm vi máy cá nhân."],
        ["Báo cáo", "openpyxl", "Tạo tệp .xlsx có bảng và định dạng để người sử dụng tiếp tục tổng hợp."]])
    r.p("Tổ hợp trên đáp ứng mục tiêu xây dựng ứng dụng desktop trong phạm vi đồ án. Việc lựa chọn không đồng nghĩa tối ưu cho mọi quy mô: nếu phát triển thành hệ thống nhiều người dùng, cần đánh giá lại kiến trúc lưu trữ, cơ chế đồng bộ và phân quyền. Phiên bản thư viện thực tế dùng trong lần kiểm tra được ghi ở Chương 6 để phân biệt với các phiên bản tài liệu trực tuyến.")
