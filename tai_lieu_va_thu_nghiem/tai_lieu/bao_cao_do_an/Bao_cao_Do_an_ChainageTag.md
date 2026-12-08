# CHƯƠNG 1. TỔNG QUAN VỀ ĐỀ TÀI

Đề tài: Xây dựng ứng dụng quản lý và xử lý ảnh khảo sát hiện trường bằng OCR – ChainageTag.

## 1.1. Lý do chọn đề tài

Ảnh hiện trường là một nguồn thông tin phục vụ theo dõi và tổng hợp công việc khảo sát. Trong khảo sát đường bộ, ảnh thường gắn với vị trí lý trình, ngày chụp và làn đường. Tuy nhiên, tên tệp do thiết bị tạo ra thường không thể hiện đầy đủ các thông tin này. Khi số lượng ảnh tăng, việc mở từng ảnh để đọc thông tin, đặt lại tên và phân loại theo từng đợt trở nên tốn thời gian.

Cách quản lý chủ yếu bằng thư mục và tên tệp còn gây khó khăn khi cần truy vết các lần chỉnh sửa, xác định một ảnh đã được xuất hay chưa và so sánh số lượng ảnh giữa hai đợt khảo sát. Một ảnh có thể được xuất nhiều lần với các tên khác nhau; nếu chỉ đếm tệp trong thư mục kết quả, người sử dụng có thể nhầm số bản sao với số ảnh khảo sát đã ghi nhận.

Kỹ thuật nhận dạng ký tự quang học (OCR) có thể hỗ trợ đọc chữ xuất hiện trên ảnh và đề xuất thông tin để đặt tên. Tuy vậy, ảnh mờ, nền phức tạp hoặc chữ chồng lên vật thể có thể làm kết quả nhận dạng sai. Vì thế, bài toán cần kết hợp nhận dạng tự động với khả năng kiểm tra, hiệu chỉnh và lưu lịch sử, thay vì chỉ đổi tên hàng loạt dựa trên kết quả OCR.

Từ nhu cầu đó, đề tài xây dựng ChainageTag dưới dạng ứng dụng máy tính để bàn. Ứng dụng tổ chức dữ liệu theo dự án và đợt khảo sát, hỗ trợ nhận dạng thông tin ảnh, tạo bản sao theo tên mới và lập báo cáo. Cách tiếp cận này đồng thời tạo điều kiện vận dụng kiến thức phân tích hệ thống, thiết kế cơ sở dữ liệu, xử lý ảnh và kiểm thử phần mềm trong một bài toán có phạm vi cụ thể.

## 1.2. Mục tiêu của đề tài

Mục tiêu tổng quát là xây dựng một ứng dụng hỗ trợ quản lý và xử lý ảnh khảo sát trên máy cá nhân, giúp giảm thao tác nhập thông tin và giữ được liên hệ giữa ảnh nguồn, dữ liệu hiệu chỉnh, lịch sử xử lý và các bản ảnh đã xuất.

Bảng 1.1. Mục tiêu cụ thể và căn cứ đánh giá

| Mã | Mục tiêu | Căn cứ đánh giá |

| --- | --- | --- |

| MT01 | Tổ chức ảnh theo dự án và đợt khảo sát. | Tạo, mở lại đợt và khôi phục dữ liệu đã lưu. |

| MT02 | Nhận dạng lý trình, ngày và mã làn; cho phép hiệu chỉnh. | Đối chiếu kết quả OCR với nhãn; kiểm tra chỉnh sửa trên giao diện. |

| MT03 | Xuất bản sao ảnh theo tên lựa chọn và theo dõi kết quả. | Giữ nguyên ảnh nguồn, xử lý trùng tên, ghi nhận thành công/thất bại. |

| MT04 | Lưu và tra cứu lịch sử xử lý, lịch sử xuất. | Bản chụp thông tin lịch sử không thay đổi khi sửa thông tin hiện hành. |

| MT05 | Lập báo cáo và đối chiếu số lượng ảnh giữa hai đợt. | Xuất Excel; nhận diện chênh lệch theo lý trình và mã làn, phân biệt ảnh mất tệp. |

| MT06 | Xây dựng hồ sơ phân tích, thiết kế và kiểm chứng. | BFD, DFD, ER, lược đồ dữ liệu và thiết kế môđun nhất quán với chương trình. |

## 1.3. Nội dung nghiên cứu

Nội dung thứ nhất là nghiên cứu quy trình xử lý ảnh khảo sát và xác định các thông tin cần quản lý. Trọng tâm gồm cách tổ chức dự án, đợt khảo sát, thông tin mô tả ảnh, quy tắc đặt tên và yêu cầu truy vết. Việc khảo sát trong phạm vi báo cáo dựa trên ảnh, tài liệu và chương trình hiện có; các vai trò nghiệp vụ được mô hình hóa để xác định phạm vi hệ thống.

Nội dung thứ hai là phân tích hệ thống theo hướng chức năng. Từ yêu cầu nghiệp vụ, xây dựng cây phân cấp, đặc tả các chức năng lá, biểu đồ luồng dữ liệu các mức và các kho dữ liệu. Sau đó xác định thực thể, quan hệ, khóa và ràng buộc để hình thành mô hình dữ liệu phục vụ các chức năng.

Nội dung thứ ba là lựa chọn công nghệ và thiết kế ứng dụng. Đề tài sử dụng Python, EasyOCR, Pillow, Tkinter/CustomTkinter, SQLite và openpyxl; phân chia chương trình thành các môđun giao diện, nhận dạng, lưu trữ, thao tác tệp và lập báo cáo. Nội dung cuối cùng là kiểm thử chức năng và phân tích kết quả OCR dựa trên dữ liệu thực nghiệm có nguồn gốc xác định.

## 1.4. Phạm vi nghiên cứu

Bảng 1.2. Phạm vi và giới hạn của đề tài

| Khía cạnh | Phạm vi thực hiện |

| --- | --- |

| Đối tượng dữ liệu | Ảnh JPG/JPEG/PNG có thông tin hiện trường; tập trung vào lý trình, ngày chụp và mã làn. |

| Môi trường | Ứng dụng desktop được kiểm tra trên Windows; dữ liệu nghiệp vụ lưu cục bộ bằng SQLite, ảnh nằm trên hệ thống tệp. |

| Người sử dụng | Người trực tiếp tiếp nhận, hiệu chỉnh, xuất ảnh và lập báo cáo; chưa triển khai tài khoản hay phân quyền. |

| Nhận dạng | Tận dụng mô hình có sẵn của EasyOCR, kết hợp xử lý vùng ảnh và quy tắc trích xuất; không huấn luyện một mô hình học sâu mới. |

| Đối chiếu | So sánh số lượng theo lý trình và mã làn giữa hai đợt khác nhau thuộc cùng dự án; không đánh giá nội dung hay góc chụp. |

| Lưu trữ và chia sẻ | Làm việc trên máy cá nhân; chưa đồng bộ nhiều máy, chưa quản lý phiên bản ảnh bằng mã băm và chưa có dịch vụ máy chủ. |

Kết quả đánh giá được giới hạn trong các bộ ảnh và tình huống kiểm thử được trình bày ở Chương 6. Báo cáo không đặt một ngưỡng chính xác tuyệt đối cho mọi ảnh hiện trường và không suy rộng thời gian đo trên một máy thành cam kết hiệu năng trên mọi cấu hình.

## 1.5. Bố cục của đồ án

Báo cáo được tổ chức theo cấu trúc sáu chương trong hướng dẫn học phần [1]. Chương 1 giới thiệu lý do chọn đề tài, mục tiêu, nội dung và phạm vi. Chương 2 khảo sát nhiệm vụ, vai trò nghiệp vụ, quy trình xử lý, hạn chế và yêu cầu đối với hệ thống. Chương 3 trình bày cơ sở lý thuyết và lựa chọn công nghệ.

Chương 4 phân tích chức năng và dữ liệu theo hướng chức năng. Chương 5 thiết kế kiến trúc, giao diện, cơ chế kiểm soát, tệp dữ liệu và các môđun. Chương 6 trình bày giao diện chương trình, kiểm thử và số liệu thực nghiệm. Phần kết luận đánh giá mức độ đạt mục tiêu; tài liệu tham khảo và phụ lục cung cấp nguồn kiểm chứng, lược đồ SQL và chỉ dẫn sử dụng.

# CHƯƠNG 2. KHẢO SÁT HỆ THỐNG

Chương này khảo sát bài toán tổ chức và xử lý ảnh hiện trường dựa trên nguồn dữ liệu sẵn có của đề tài. Phương pháp sử dụng gồm đọc tài liệu, xem cấu trúc ảnh và kết quả OCR đã lưu, phân tích mã nguồn, chạy thử các chức năng với dữ liệu minh họa. Các file Word về website bán đồ gia dụng và quản lý nội thất chỉ là tài liệu mẫu; thông tin tổ chức, nhân sự và phỏng vấn trong các file đó không được sử dụng làm kết quả khảo sát của ChainageTag.

## 2.1. Nhiệm vụ cơ bản

Nhiệm vụ cơ bản của hệ thống nghiệp vụ là tiếp nhận ảnh khảo sát, tổ chức ảnh theo công việc và thời điểm khảo sát, xác định thông tin vị trí, tạo bộ ảnh thuận tiện cho tra cứu và tổng hợp kết quả. Các ảnh được gắn với dự án và đợt khảo sát để phân biệt những lần thu thập dữ liệu khác nhau trên cùng công trình.

Đối với từng ảnh, cần biết tệp nguồn nằm ở đâu, thông tin lý trình/ngày/làn hiện hành là gì và tên dự kiến dùng khi xuất. Đối với quá trình xử lý, cần biết những lần thông tin thay đổi và kết quả xuất ảnh. Đối với báo cáo, cần tổng hợp số ảnh đã ghi nhận, số ảnh còn tìm thấy tệp và các vị trí chênh lệch số lượng khi có đợt tham chiếu.

Bảng 2.1. Nguồn thông tin khảo sát và giá trị sử dụng

| Nguồn | Thông tin khai thác | Giới hạn |

| --- | --- | --- |

| Ảnh và bảng nhãn kiểm tra | Dạng chữ trên ảnh, lý trình, ngày, mã làn và tình huống OCR khó. | Chỉ phản ánh tập ảnh được cung cấp. |

| HUONG_DAN.md và tài liệu OCR | Luồng sử dụng, quy tắc nghiệp vụ và phương pháp đo đã áp dụng. | Cần kiểm tra lại với mã nguồn hiện tại. |

| Mã nguồn và lược đồ SQLite | Chức năng thực tế, điều kiện kiểm tra, dữ liệu lưu và giới hạn triển khai. | Không thay thế ý kiến xác nhận của người dùng nghiệp vụ. |

| Chạy thử với dữ liệu minh họa | Khả năng tạo/mở đợt, hiệu chỉnh, lưu, xuất và tra cứu. | Không được coi là phỏng vấn hoặc nghiệm thu tại đơn vị thực tế. |

## 2.2. Cơ cấu tổ chức

Do tài liệu đầu vào chưa có sơ đồ tổ chức của một đơn vị triển khai cụ thể, đề tài mô tả các vai trò theo công việc thay vì gán tên phòng ban hoặc nhân sự thực tế. Các vai trò có thể do cùng một người đảm nhiệm. Trong phạm vi phần mềm, chúng được quy về một tác nhân ngoài là Người sử dụng, vì phiên bản hiện tại không quản lý đăng nhập và phân quyền.

Bảng 2.2. Vai trò trong quy trình nghiệp vụ

| Vai trò | Nhiệm vụ | Sản phẩm bàn giao |

| --- | --- | --- |

| Người thu thập ảnh | Chụp ảnh tại hiện trường, tập hợp theo đợt và chuyển ảnh cho người xử lý. | Thư mục ảnh nguồn và thông tin đợt khảo sát. |

| Người xử lý ảnh | Tổ chức dự án/đợt, kiểm tra thông tin nhận dạng, hiệu chỉnh và xuất ảnh. | Thông tin ảnh đã lưu và bộ ảnh theo tên mới. |

| Người tổng hợp, kiểm tra | Tra cứu lịch sử, lập báo cáo và xem chênh lệch giữa các đợt. | Báo cáo Excel và danh sách vị trí cần kiểm tra/bổ sung. |

Việc mô hình hóa vai trò giúp xác định trách nhiệm nghiệp vụ, nhưng không đồng nghĩa chương trình đã có ba loại tài khoản. Các bước chụp ảnh và chuyển giao ngoài hiện trường nằm ngoài phạm vi tự động hóa của ứng dụng; ChainageTag bắt đầu xử lý khi ảnh đã có trong thư mục trên máy.

## 2.3. Quy trình xử lý

### 2.3.1. Quy trình nghiệp vụ trước khi có công cụ hỗ trợ

Quy trình thủ công được sử dụng làm mô hình đối chiếu: người xử lý nhận thư mục ảnh, xem từng ảnh để đọc thông tin, nhập hoặc sửa tên tệp, phân loại kết quả và tổng hợp bằng bảng tính. Khi cần đối chiếu các đợt, người tổng hợp phải quy các ảnh về cùng vị trí và đếm số lượng. Đây là mô tả quy trình nghiệp vụ của bài toán; báo cáo chưa có số đo thời gian lao động hoặc biên bản phỏng vấn để định lượng hiệu quả của cách làm thủ công.

Bảng 2.3. Các bước xử lý thủ công và điểm dễ sai sót

| Bước | Công việc | Điểm cần kiểm soát |

| --- | --- | --- |

| 1 | Tiếp nhận và phân loại ảnh theo dự án, đợt. | Nhầm đợt, thiếu ảnh hoặc trùng đường dẫn trong danh sách. |

| 2 | Mở ảnh và đọc lý trình, ngày, làn. | Chữ mờ, nhầm chữ số hoặc không thống nhất mã làn. |

| 3 | Đặt tên và sao chép ảnh vào thư mục kết quả. | Trùng tên, ghi đè hoặc mất liên hệ với ảnh nguồn. |

| 4 | Tổng hợp số lượng và đối chiếu đợt trước. | Đếm bản sao như ảnh mới; không tách ảnh mất tệp khỏi ảnh chưa ghi nhận. |

| 5 | Kiểm tra lại thông tin đã chỉnh sửa. | Khó biết giá trị tại thời điểm xử lý nếu không có lịch sử. |

### 2.3.2. Quy trình đề xuất với ChainageTag

Người sử dụng tạo hoặc mở dự án và đợt khảo sát, chọn thư mục ảnh rồi yêu cầu quét. Hệ thống lọc các đường dẫn đã ghi nhận trong đợt, nhận dạng các ảnh mới và đưa kết quả lên bảng. Người sử dụng kiểm tra lý trình, ngày, làn, lựa chọn thành phần và thứ tự tên; có thể sửa trực tiếp tên dự kiến. Dữ liệu được lưu để có thể tiếp tục ở lần làm việc sau.

Khi xuất ảnh, hệ thống yêu cầu thư mục đích và xác nhận, ghi nhận lần xuất trước khi sao chép, rồi cập nhật kết quả từng ảnh. Sau đó người sử dụng có thể xem lịch sử hoặc xuất báo cáo. Đối chiếu là lựa chọn bổ sung: khi chọn đợt tham chiếu trong cùng dự án, báo cáo có thêm các trang phản ánh chênh lệch số lượng theo lý trình và mã làn.

Bảng 2.4. Dữ liệu vào và ra của quy trình đề xuất

| Giai đoạn | Đầu vào | Đầu ra |

| --- | --- | --- |

| Chuẩn bị | Tên dự án, đợt và thư mục nguồn. | Phạm vi làm việc và danh sách ảnh mới. |

| Nhận dạng, kiểm tra | Ảnh và thiết lập tên. | Thông tin ảnh, cảnh báo và tên dự kiến. |

| Lưu, xuất | Thông tin đã kiểm tra và thư mục đích. | Dữ liệu lưu, bản sao ảnh và lịch sử xuất. |

| Tổng hợp | Đợt hiện tại và tham chiếu tùy chọn. | Báo cáo thống kê, đối chiếu và danh sách cần bổ sung. |

## 2.4. Phê phán hiện trạng của hệ thống

Thao tác đọc và đặt tên thủ công có tính lặp lại cao, phụ thuộc vào khả năng quan sát và sự nhất quán của người thực hiện. Tên tệp đơn thuần không đủ để biểu diễn toàn bộ lịch sử xử lý. Ngoài ra, việc lưu các đợt trong nhiều thư mục khiến thông tin bị phân tán, khó kiểm tra mối liên hệ giữa dữ liệu đã ghi nhận và tệp ảnh còn tồn tại.

Ứng dụng OCR giúp giảm nhập liệu nhưng cũng tạo ra rủi ro nếu kết quả nhận dạng được sử dụng ngay mà không kiểm tra. Một chữ số lý trình sai có thể đưa ảnh sang vị trí đối chiếu khác. Vì vậy, tiêu chí thiết kế cần ưu tiên khả năng giữ nguyên thông tin nguồn, phát hiện kết quả không chắc chắn và cho phép hiệu chỉnh, thay vì chỉ tăng tỷ lệ có kết quả.

Trong phiên bản hiện tại, các hạn chế còn tồn tại gồm phụ thuộc vào đường dẫn tệp, chưa xác định ảnh trùng nội dung, chưa đánh giá góc chụp và chưa có phân quyền. Những điểm này được xác định là giới hạn phạm vi hoặc hướng phát triển; không được mô tả như các chức năng đã hoàn thành.

## 2.5. Yêu cầu đối với hệ thống mới

### 2.5.1. Yêu cầu chức năng

Bảng 2.5. Yêu cầu chức năng và nhóm xử lý

| Mã | Yêu cầu | Nhóm chức năng |

| --- | --- | --- |

| YC01 | Tạo dự án, tạo đợt và mở lại đợt với dữ liệu đã lưu. | 1. Quản lý dự án và đợt |

| YC02 | Bổ sung ảnh mới, không quét lại đường dẫn đã có trong cùng đợt. | 2. Nhận dạng và cập nhật |

| YC03 | Trích xuất lý trình, ngày, làn; cho sửa và lựa chọn quy tắc tạo tên. | 2. Nhận dạng và cập nhật |

| YC04 | Lưu thông tin hiện hành, cấu hình và lịch sử thay đổi. | 2. Nhận dạng và cập nhật |

| YC05 | Sao chép ảnh theo tên mới, tránh trùng tên và ghi kết quả từng ảnh. | 3. Xuất ảnh |

| YC06 | Tra cứu lịch sử xử lý và xuất theo đợt. | 4. Tra cứu lịch sử |

| YC07 | Lập báo cáo riêng cho một đợt hoặc đối chiếu hai đợt cùng dự án. | 5. Đối chiếu và báo cáo |

| YC08 | Tách số ảnh đã ghi nhận, ảnh còn tệp và ảnh thiếu thông tin đối chiếu. | 5. Đối chiếu và báo cáo |

### 2.5.2. Yêu cầu phi chức năng và dữ liệu

Về tính toàn vẹn, mỗi đợt thuộc một dự án, mỗi ảnh thuộc một đợt và các bản ghi lịch sử phải gắn với đối tượng tồn tại. Việc xuất tạo bản sao, không đổi tên hoặc xóa ảnh gốc. Khi sao chép bị gián đoạn, hệ thống cần lưu được dấu vết chưa hoàn tất để người sử dụng kiểm tra.

Về khả năng sử dụng, giao diện sử dụng tiếng Việt, hiển thị trạng thái nhận dạng, tiến độ và phản hồi khi thiếu dữ liệu. Tác vụ OCR chạy ở luồng làm việc để giao diện có thể tiếp tục cập nhật. Về bảo trì, các thành phần xử lý ảnh, lưu trữ và báo cáo được tách thành môđun. Về vận hành, dữ liệu có thể sao lưu bằng cách sao chép cơ sở dữ liệu và các thư mục ảnh khi ứng dụng đã đóng.

# CHƯƠNG 3. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ

## 3.1. Phân tích và thiết kế theo hướng chức năng

Phân tích hướng chức năng mô tả hệ thống từ các công việc cần thực hiện và dữ liệu được xử lý. Biểu đồ phân cấp chức năng (BFD) tổ chức công việc theo quan hệ cha–con, từ chức năng tổng quát đến các chức năng lá. Biểu đồ này trả lời hệ thống làm gì, không thể hiện trình tự thao tác theo thời gian.

Biểu đồ luồng dữ liệu (DFD) thể hiện tiến trình, tác nhân ngoài, kho dữ liệu và luồng dữ liệu có hướng. Khi phân rã một tiến trình, dữ liệu đi qua ranh giới của tiến trình cha cần được bảo toàn ở mức con. Các luồng chỉ trao đổi giữa các tiến trình con là luồng nội bộ. Trong báo cáo, sơ đồ ngữ cảnh mô tả toàn hệ thống; mức 1 phân thành năm tiến trình chính; mức 2 thể hiện các chức năng lá.

Đề tài chọn hướng chức năng vì quy trình tiếp nhận, nhận dạng, lưu, xuất và tổng hợp ảnh có đầu vào/đầu ra rõ ràng. Chương trình có thể được tổ chức bằng các lớp Python để tái sử dụng giao diện và lưu trữ, nhưng điều đó không buộc mô hình phân tích phải chuyển sang hướng đối tượng. Chương 4 và Chương 5 sử dụng nhất quán nhánh hướng chức năng của hướng dẫn [1].

## 3.2. Nhận dạng ký tự và trích xuất thông tin

### 3.2.1. Khái niệm OCR và quy trình xử lý

OCR là quá trình chuyển thông tin ký tự trong ảnh thành văn bản có thể xử lý bằng chương trình. Với bài toán hiện trường, nhận dạng thường gồm xác định vùng có chữ, đọc văn bản và trích xuất các trường nghiệp vụ. Chất lượng đầu vào, kích thước chữ, nền ảnh và độ tương phản đều có thể ảnh hưởng đến kết quả.

EasyOCR cung cấp bộ đọc cho nhiều ngôn ngữ và trả về vùng chữ, văn bản, điểm tin cậy. Thư viện cho phép chạy trên CPU và nạp mô hình một lần để dùng lại trong nhiều lượt nhận dạng [4]. ChainageTag dùng bộ đọc tiếng Việt và tiếng Anh với gpu=False; phần xử lý nghiệp vụ sau OCR được cài đặt riêng trong ocr_engine.py [2].

### 3.2.2. Vùng quan tâm và kiểm tra kết quả

Thay vì luôn nhận dạng toàn bộ ảnh, chương trình ưu tiên các vùng có khả năng chứa thông tin hiện trường. Khi tìm được bố cục chữ phù hợp, OCRSession có thể sử dụng lại vị trí vùng chữ để giảm công việc phát hiện trên ảnh tiếp theo. Cơ chế này chỉ tái sử dụng vị trí, không lấy giá trị lý trình của ảnh trước làm kết quả cho ảnh sau.

Đối với dòng lý trình, mã nguồn thực hiện xác minh qua các biến thể ảnh và kiểm tra sự thống nhất của kết quả đọc. Các ngưỡng sáng 230 và 210 tạo hai biến thể tách chữ sáng; ảnh xám được giữ làm phương án bổ sung. Khi các lần đọc rõ thống nhất, có thể dừng sớm; khi mâu thuẫn hoặc thiếu bằng chứng, kết quả được đưa vào diện cần kiểm tra. Đây là quy tắc của chương trình, không phải một mô hình mới được huấn luyện trong đồ án [2].

### 3.2.3. Trích xuất lý trình, ngày và mã làn

Lý trình được biểu diễn theo dạng kmK+M, trong đó K là phần kilômét và M là phần mét. Khi đối chiếu, chuyển vị trí thành số mét theo công thức L = 1000 × K + M. Ví dụ km45+500 tương ứng 45.500 m. Kết quả chứa các khả năng mâu thuẫn cần được kiểm tra thay vì tự chọn một chữ số theo tên tệp hoặc theo ảnh lân cận.

Ngày có thể lấy từ thông tin EXIF hoặc văn bản OCR; chương trình ưu tiên ngày EXIF khi đọc được. Mã làn được suy ra bằng quy tắc chuẩn hóa và từ điển viết tắt trong abbreviations.json. Văn bản thiếu thông tin không được hiểu là đã xác định chắc chắn làn hoặc ngày. Người sử dụng có thể sửa các trường này trên bảng kết quả.

## 3.3. Mô hình dữ liệu và lưu lịch sử

Mô hình thực thể–liên kết (ER) xác định các đối tượng cần lưu, thuộc tính và liên hệ giữa chúng. Khi chuyển sang mô hình quan hệ, mỗi thực thể hình thành một quan hệ; định danh trở thành khóa chính và liên kết một–nhiều được biểu diễn bằng khóa ngoại ở phía nhiều. Liên kết nhiều–nhiều giữa ảnh và lần xuất được giải quyết bằng quan hệ Chi tiết xuất.

Dữ liệu hiện hành và lịch sử có vai trò khác nhau. Bản ghi ảnh mô tả thông tin mới nhất, còn bản chụp thông tin tại mỗi sự kiện hoặc lần xuất cho biết giá trị tại thời điểm đó. Thiết kế này cho phép sửa thông tin ảnh mà vẫn truy vết được tên đã yêu cầu trong các lần xuất trước. Bản chụp ở đây là dữ liệu mô tả, không phải bản sao nội dung ảnh.

SQLite phù hợp với ứng dụng cục bộ vì lưu dữ liệu trên đĩa mà không cần một tiến trình máy chủ riêng; Python cung cấp môđun sqlite3 để làm việc với cơ sở dữ liệu này [8]. Khóa ngoại cần được bật trên kết nối để bảo đảm các liên kết được kiểm tra [7]. Trong đề tài, các thao tác ghi liên quan được đặt trong giao dịch SQLite, còn việc sao chép tệp được xử lý riêng.

## 3.4. Giao diện và các thư viện hỗ trợ

Tkinter là giao diện Python cho bộ công cụ Tcl/Tk, cung cấp cửa sổ và các thành phần giao diện; ttk bổ sung các điều khiển theo chủ đề [5]. CustomTkinter cung cấp hệ thống widget, chủ đề, chế độ hiển thị và co giãn dùng để xây dựng giao diện của ứng dụng [6]. ChainageTag kết hợp các điều khiển CustomTkinter với bảng lịch sử ttk để phù hợp từng màn hình.

Pillow hỗ trợ đọc ảnh, chuyển chế độ màu và các thao tác ảnh được sử dụng trong môđun nhận dạng [9]. openpyxl hỗ trợ đọc và ghi tệp Excel theo định dạng Office Open XML [10]. Trong đề tài, openpyxl tạo các trang thống kê, lịch sử và đối chiếu; việc tính số liệu vẫn do các hàm nghiệp vụ của ứng dụng thực hiện.

## 3.5. Nguyên tắc đối chiếu và đánh giá

Khóa đối chiếu là cặp (lý trình chuẩn hóa, mã làn). Mã làn được bỏ khoảng trắng và chuyển chữ hoa; các mã khác nhau về ý nghĩa không được tự suy luận là tương đương. Tại mỗi khóa, đặt N_trước là số ảnh đã ghi nhận ở đợt tham chiếu, N_nay là số ảnh đã ghi nhận ở đợt hiện tại và C_nay là số ảnh hiện tại còn tìm thấy tệp nguồn hoặc bản xuất thành công.

Bảng 3.1. Các đại lượng đánh giá

| Đại lượng | Cách xác định |

| --- | --- |

| Ảnh cần bổ sung theo số lượng | max(0, N_trước − N_nay). |

| Ảnh đã ghi nhận nhưng mất tệp | N_nay − C_nay. |

| Tỷ lệ nhận dạng đúng | Số trường nhận dạng đúng chia cho số ảnh có nhãn của trường tương ứng. |

| Tỷ lệ cần kiểm tra lý trình | Số ảnh không trả về lý trình chia cho số ảnh được chấm lý trình. |

| Thời gian trung bình | Thời gian quét chia cho số ảnh; thời gian nạp mô hình được ghi riêng. |

Đánh giá OCR cần xem đồng thời số đúng, số sai được chấp nhận và số để trống cần kiểm tra. Tỷ lệ trả về kết quả cao chưa chắc tốt nếu nhiều kết quả sai. Tương tự, hai đợt có cùng số ảnh tại một vị trí chưa chứng minh đã có đủ nội dung hoặc góc chụp yêu cầu. Các đại lượng này được sử dụng đúng phạm vi trong Chương 6.

## 3.6. Lựa chọn công nghệ cho đề tài

Bảng 3.2. Công nghệ được chọn và lý do

| Thành phần | Lựa chọn | Lý do trong phạm vi đề tài |

| --- | --- | --- |

| Ngôn ngữ | Python | Kết nối được xử lý ảnh, giao diện, SQLite và Excel trong cùng chương trình. |

| Nhận dạng | EasyOCR, PyTorch CPU | Có mô hình nhận dạng sẵn; phù hợp thử nghiệm trên máy không cần GPU rời. |

| Xử lý ảnh | Pillow | Đọc ảnh, biến đổi vùng ảnh và đọc thông tin EXIF. |

| Giao diện | Tkinter, CustomTkinter, ttk | Phù hợp luồng xử lý tệp cục bộ và giao diện tiếng Việt. |

| Lưu trữ | SQLite, sqlite3 | Không cần vận hành máy chủ cơ sở dữ liệu; đủ cho phạm vi máy cá nhân. |

| Báo cáo | openpyxl | Tạo tệp .xlsx có bảng và định dạng để người sử dụng tiếp tục tổng hợp. |

Tổ hợp trên đáp ứng mục tiêu xây dựng ứng dụng desktop trong phạm vi đồ án. Việc lựa chọn không đồng nghĩa tối ưu cho mọi quy mô: nếu phát triển thành hệ thống nhiều người dùng, cần đánh giá lại kiến trúc lưu trữ, cơ chế đồng bộ và phân quyền. Phiên bản thư viện thực tế dùng trong lần kiểm tra được ghi ở Chương 6 để phân biệt với các phiên bản tài liệu trực tuyến.

# CHƯƠNG 4. PHÂN TÍCH HỆ THỐNG

Hệ thống được phân tích theo hướng chức năng, từ mô tả bài toán và quy tắc nghiệp vụ đến BFD, các DFD và mô hình dữ liệu. Các mã chức năng 1–5 và 1.1–5.4 là mã nghiệp vụ trên sơ đồ; chúng không thay đổi theo số chương của báo cáo. Các mô hình được đối chiếu với mã nguồn hiện hành [2].

## 4.1. Phân tích hệ thống về chức năng

### 4.1.1. Bài toán và phương pháp tiếp cận

ChainageTag có thể được xem là một hệ thống thông tin quy mô nhỏ hỗ trợ quản lý ảnh hiện trường: người sử dụng cung cấp dữ liệu, chương trình thực hiện các quy trình xử lý, dữ liệu được lưu trữ và kết quả được cung cấp dưới dạng ảnh đã đặt tên, lịch sử và báo cáo. Việc bổ sung cơ sở dữ liệu làm rõ khả năng lưu trữ lâu dài; các chức năng phối hợp qua dữ liệu nghiệp vụ được quản lý thống nhất.

Phân tích theo hướng chức năng vẫn phù hợp. Hệ thống được phân rã từ chức năng tổng quát thành các chức năng con, sau đó mô tả dữ liệu đi vào, đi ra và các kho dữ liệu mà từng chức năng sử dụng. Mô hình dữ liệu được xây dựng để phục vụ các chức năng đó. 

Bài toán đặt ra là giảm thao tác đặt tên ảnh thủ công, tổ chức ảnh theo dự án và đợt khảo sát, lưu dấu vết xử lý và hỗ trợ kiểm tra số lượng ảnh giữa các đợt. Đối chiếu theo lý trình và mã làn chỉ phát hiện chênh lệch số lượng hoặc file không còn tìm thấy; chưa đánh giá đủ góc chụp, chất lượng hay nội dung ảnh.

Bảng 4.1. Phạm vi và thành phần của bài toán

| Thành phần | Phạm vi thực hiện |

| --- | --- |

| Người sử dụng | Cán bộ/nhân viên xử lý ảnh hiện trường, trực tiếp tạo dự án, chọn đợt, quét ảnh, hiệu chỉnh và xuất kết quả. |

| Môi trường | Ứng dụng desktop Python; dữ liệu nghiệp vụ lưu trong SQLite; ảnh nguồn và ảnh kết quả lưu trong thư mục trên máy. |

| Đầu vào | Tên dự án, tên đợt, thư mục ảnh JPG/JPEG/PNG, thông tin hiệu chỉnh, thiết lập tên file và yêu cầu báo cáo. |

| Đầu ra | Kết quả OCR, tên dự kiến, bản sao ảnh theo tên mới, lịch sử xử lý/xuất và báo cáo .xlsx. |

| Giới hạn hiện tại | Chưa có tài khoản/phân quyền, đồng bộ nhiều máy, sửa/xóa dự án trên giao diện, phát hiện ảnh trùng nội dung hay quản lý danh mục góc chụp bắt buộc. |

### 4.1.2. Yêu cầu và quy tắc nghiệp vụ

Bảng 4.2. Quy tắc nghiệp vụ

| Mã | Quy tắc |

| --- | --- |

| R01 | Một dự án có nhiều đợt khảo sát. Tên đợt không trùng trong cùng dự án; dự án được nhận diện bằng mã, không chỉ bằng tên. |

| R02 | Phải mở một đợt trước khi tiếp nhận ảnh. Cùng đường dẫn nguồn trong cùng đợt chỉ ghi nhận một ảnh; quét bổ sung bỏ qua đường dẫn đã có. |

| R03 | OCR hỗ trợ lý trình, ngày và làn. Ngày EXIF được ưu tiên khi có; người dùng được sửa lý trình, ngày, làn và tên dự kiến. |

| R04 | Khi tạo tên tự động, lý trình là thành phần bắt buộc; ngày và làn có thể bật/tắt. Có 6 thứ tự sắp xếp ba thành phần. Hiện việc xuất chọn các dòng có tên dự kiến không rỗng, chưa có bộ kiểm tra nghiệp vụ toàn diện cho tên do người dùng nhập. |

| R05 | Xuất ảnh bằng sao chép, giữ nguyên file gốc. Nếu tên đích tồn tại thì thêm hậu tố _2, _3...; lịch sử lưu đường dẫn đã xuất thực tế. |

| R06 | Thông tin ảnh được tự lưu và có nút lưu thủ công. Chỉ ghi sự kiện mới khi dữ liệu lưu có thay đổi; lịch sử giữ bản chụp thông tin ở thời điểm xử lý/xuất. |

| R07 | Đối chiếu hai đợt khác nhau trong cùng dự án theo lý trình đã chuẩn hóa và mã làn. Ảnh thiếu/sai thông tin khóa đối chiếu được thống kê riêng. |

| R08 | Một ảnh được coi là còn file nếu tìm thấy file nguồn hoặc ít nhất một bản xuất thành công. Xuất lại một ảnh không làm tăng số ảnh của đợt. |

| R09 | Báo cáo có thể xuất không cần đợt tham chiếu. Kết quả đối chiếu và báo cáo được tính khi yêu cầu, chưa lưu thành các bảng riêng. |

### 4.1.3. Biểu đồ phân cấp chức năng

Biểu đồ phân cấp thể hiện quan hệ chức năng cha–con, không mô tả thứ tự thời gian hay luồng dữ liệu. Các số 1–5 tiếp tục được sử dụng làm mã tiến trình trong DFD.

![Hình 4.1. Biểu đồ phân cấp chức năng (BFD)](bieu_do/01_phan_cap_chuc_nang.png)

Bảng 4.3. Các nhóm chức năng chính và kết quả

| Chức năng | Kết quả chính |

| --- | --- |

| 1. Quản lý dự án và đợt | Danh mục và đợt đang làm việc |

| 2. Nhận dạng và cập nhật | Thông tin ảnh, tên dự kiến và sự kiện xử lý |

| 3. Xuất ảnh | Ảnh sao chép và lịch sử xuất |

| 4. Tra cứu lịch sử | Bảng lịch sử theo đợt |

| 5. Đối chiếu và báo cáo | Báo cáo Excel; chênh lệch số lượng |

Quy ước kho dữ liệu: D1–D6 là mã các nơi lưu dữ liệu trong DFD, không phải số thứ tự thao tác. Mã được dùng trong mô tả chức năng lá để chỉ nơi đọc hoặc ghi dữ liệu. D1–D5 là các kho dữ liệu nghiệp vụ trong SQLite; D6 chứa tệp ảnh trên máy.

Bảng 4.4. Giải thích các kho dữ liệu D1–D6

| Mã và tên kho | Nội dung | Nơi lưu thực tế |

| --- | --- | --- |

| D1 – Dự án | Mã, tên và thời điểm tạo dự án. | Bảng projects. |

| D2 – Đợt khảo sát | Dự án sở hữu, tên đợt, thời điểm và thiết lập làm việc. | Bảng surveys, gồm settings. |

| D3 – Thông tin ảnh | Đường dẫn, tên gốc, lý trình, ngày, làn, tên dự kiến và kết quả OCR. | Bảng images, gồm payload; không chứa nội dung tệp ảnh. |

| D4 – Lịch sử xử lý | Thời điểm, thao tác và thông tin ảnh ở từng lần ghi nhận/chỉnh sửa. | Bảng events. |

| D5 – Lịch sử xuất ảnh | Lần xuất, chi tiết ảnh, tên yêu cầu, đường dẫn thực tế, trạng thái và lỗi. | Hai bảng exports và export_items. |

| D6 – Tệp ảnh trên máy | Ảnh nguồn và các bản sao đã xuất. | Thư mục nguồn và thư mục kết quả ngoài SQLite. |

Ví dụ: D3 lưu đường dẫn đến một ảnh cùng lý trình và tên dự kiến; D6 chứa tệp ảnh thực tế tại đường dẫn đó. Khi ảnh bị di chuyển, bản ghi D3 có thể vẫn tồn tại nhưng chức năng kiểm tra tệp sẽ không tìm thấy ảnh ở đường dẫn cũ.

Chức năng lá là chức năng ở mức thấp nhất của cây phân cấp và không được phân rã tiếp trong phạm vi phân tích này. Hệ thống có 18 chức năng lá thuộc 5 nhóm; mã và tên dưới đây thống nhất với BFD và các tiến trình DFD mức 2. Mỗi chức năng được mô tả theo mục đích, đầu vào, xử lý và đầu ra. Một chức năng lá có thể được thực hiện tự động trong chương trình, không nhất thiết tương ứng với một nút riêng trên giao diện.

#### 4.1.3.1. Mô tả chức năng lá — Quản lý dự án và đợt khảo sát

Chức năng 1.1. Tạo dự án

Mục đích: Tạo hồ sơ dự án để tổ chức các đợt khảo sát thuộc cùng một công việc hoặc công trình.

Đầu vào: Tên dự án do người sử dụng nhập.

Xử lý: Loại bỏ khoảng trắng ở hai đầu tên, kiểm tra tên không rỗng và lưu dự án cùng mã định danh, thời điểm tạo. Các dự án có thể trùng tên nhưng được phân biệt bằng mã.

Đầu ra: Bản ghi dự án mới trong kho Dự án (D1) và danh mục dự án được cập nhật; thông báo lỗi nếu tên không hợp lệ hoặc không lưu được dữ liệu.

Chức năng 1.2. Tạo đợt khảo sát

Mục đích: Tạo một đợt khảo sát để tập hợp ảnh và lịch sử xử lý theo từng lần khảo sát của dự án.

Đầu vào: Dự án đã chọn và tên đợt khảo sát mới.

Xử lý: Kiểm tra tên đợt không rỗng và không trùng tên đợt khác trong cùng dự án; lưu mã đợt, mã dự án, tên, thời điểm tạo và thiết lập ban đầu.

Đầu ra: Bản ghi đợt khảo sát mới trong kho Đợt khảo sát (D2) và danh mục đợt được cập nhật; thông báo nếu tên trống, trùng hoặc xảy ra lỗi lưu trữ.

Chức năng 1.3. Mở dự án và đợt khảo sát

Mục đích: Thiết lập phạm vi làm việc và khôi phục dữ liệu để người sử dụng tiếp tục xử lý một đợt đã có.

Đầu vào: Dự án và đợt khảo sát do người sử dụng lựa chọn.

Xử lý: Lưu thông tin đang làm việc trước khi chuyển đợt; đọc thông tin dự án, đợt, danh sách ảnh và thiết lập đã lưu. Nạp lại thư mục nguồn, thư mục kết quả, tùy chọn đặt tên và các thông tin ảnh đã hiệu chỉnh.

Đầu ra: Đợt khảo sát đang mở, bảng ảnh và thiết lập làm việc tương ứng; việc mở lại đợt không tự quét OCR lại các ảnh đã lưu.

#### 4.1.3.2. Mô tả chức năng lá — Nhận dạng và cập nhật thông tin ảnh

Chức năng 2.1. Tiếp nhận ảnh mới

Mục đích: Xác định tập ảnh mới cần đưa vào quy trình nhận dạng của đợt khảo sát đang mở.

Đầu vào: Thư mục ảnh nguồn, yêu cầu quét và các đường dẫn ảnh đã ghi nhận trong đợt.

Xử lý: Kiểm tra đã mở đợt và chọn thư mục; liệt kê ảnh JPG, JPEG, PNG rồi loại các đường dẫn đã có trong đợt. Thông báo khi thư mục không truy cập được hoặc không có ảnh mới. Việc nhận biết ảnh đã có dựa trên đường dẫn, không so sánh nội dung ảnh.

Đầu ra: Danh sách ảnh mới chuyển sang chức năng 2.2 và thông báo tiếp nhận ảnh.

Chức năng 2.2. Nhận dạng và trích xuất

Mục đích: Tự động nhận dạng thông tin trên ảnh để giảm việc nhập liệu thủ công.

Đầu vào: Ảnh mới, thông tin EXIF nếu có và quy tắc nhận dạng, viết tắt làn.

Xử lý: Thực hiện OCR, phân tích văn bản để trích xuất lý trình, ngày và mã làn. Ưu tiên ngày từ EXIF khi có; giữ văn bản nhận dạng và thông tin cần kiểm tra để hỗ trợ người sử dụng rà soát. Thông tin không nhận dạng được được chuyển tiếp để hiệu chỉnh.

Đầu ra: Kết quả OCR, lý trình, ngày, mã làn và cảnh báo hoặc lý do cần kiểm tra, chuyển sang chức năng 2.3.

Chức năng 2.3. Hiệu chỉnh và tạo tên

Mục đích: Cho phép kiểm tra, sửa thông tin nhận dạng và xác định tên ảnh dự kiến trước khi xuất.

Đầu vào: Kết quả nhận dạng, thông tin người sử dụng sửa và thiết lập đặt tên của đợt.

Xử lý: Tiếp nhận chỉnh sửa lý trình, ngày, làn hoặc tên dự kiến. Khi tạo tên tự động, chuẩn hóa lý trình và ghép các thành phần theo thứ tự đã chọn; ngày và làn có thể bật hoặc tắt. Nếu để trống lý trình thì không tạo được tên tự động. Tên dự kiến chưa làm thay đổi tệp ảnh nguồn.

Đầu ra: Bảng thông tin ảnh đã hiệu chỉnh, tên dự kiến để người sử dụng kiểm tra và dữ liệu chuyển sang chức năng 2.4.

Chức năng 2.4. Lưu thông tin ảnh

Mục đích: Lưu thông tin ảnh và thiết lập làm việc, đồng thời lưu dấu vết thay đổi để có thể mở lại hoặc tra cứu.

Đầu vào: Thông tin ảnh hiện hành, thiết lập của đợt và dữ liệu ảnh đã lưu để kiểm tra thay đổi.

Xử lý: Thêm ảnh mới hoặc cập nhật ảnh theo đường dẫn trong cùng đợt; chỉ ghi sự kiện xử lý khi thông tin ảnh thay đổi. Lưu kết quả sau mỗi ảnh OCR; các chỉnh sửa được tự lưu sau khoảng 0,7 giây ngừng nhập hoặc khi người sử dụng bấm Lưu thông tin.

Đầu ra: Thông tin ảnh trong kho Thông tin ảnh (D3), sự kiện và bản chụp thông tin trong kho Lịch sử xử lý (D4), thiết lập trong kho Đợt khảo sát (D2) cùng kết quả lưu hoặc thông báo lỗi.

#### 4.1.3.3. Mô tả chức năng lá — Xuất ảnh theo tên mới

Chức năng 3.1. Tiếp nhận yêu cầu xuất

Mục đích: Xác định danh sách ảnh và thư mục đích cho một yêu cầu xuất ảnh theo tên mới.

Đầu vào: Yêu cầu xuất, thông tin ảnh hiện hành, tên dự kiến, thư mục đích và xác nhận của người sử dụng.

Xử lý: Kiểm tra đã mở đợt, đã chọn thư mục đích và lưu được thông tin hiện hành; chọn các dòng có tên dự kiến không rỗng. Hiển thị số ảnh, nơi lưu để người sử dụng xác nhận. Chương trình chưa kiểm tra toàn diện các quy tắc nghiệp vụ đối với tên nhập thủ công.

Đầu ra: Danh sách ảnh cần xuất và thư mục đích chuyển sang chức năng 3.2; thông báo nếu chưa đủ điều kiện xuất.

Chức năng 3.2. Ghi nhận lần xuất

Mục đích: Ghi nhận yêu cầu xuất trước khi sao chép để vẫn theo dõi được một lần xuất bị gián đoạn.

Đầu vào: Mã đợt, thư mục đích, danh sách mã ảnh và tên yêu cầu từ chức năng 3.1.

Xử lý: Tạo bản ghi lần xuất, kiểm tra ảnh thuộc đợt đang xuất và tạo chi tiết cho từng ảnh. Mỗi chi tiết giữ bản chụp thông tin ảnh, tên yêu cầu và trạng thái ban đầu Chưa xác nhận. Nếu không ghi được lịch sử thì dừng trước bước sao chép.

Đầu ra: Lần xuất và các chi tiết trong kho Lịch sử xuất ảnh (D5); danh sách ảnh kèm mã chi tiết xuất chuyển sang chức năng 3.3.

Chức năng 3.3. Sao chép và đặt tên

Mục đích: Tạo bản sao ảnh mang tên mới trong thư mục kết quả, giữ nguyên ảnh nguồn.

Đầu vào: Tệp ảnh nguồn, tên yêu cầu, thư mục đích và mã chi tiết xuất.

Xử lý: Sao chép từng ảnh vào thư mục đích. Nếu tên đích đã tồn tại, thêm hậu tố _2, _3… để tìm tên chưa có. Ghi nhận đường dẫn thực tế khi sao chép thành công hoặc nội dung lỗi khi thất bại.

Đầu ra: Bản sao ảnh trong kho Tệp ảnh trên máy (D6) và kết quả sao chép từng ảnh chuyển sang chức năng 3.4.

Chức năng 3.4. Cập nhật kết quả xuất

Mục đích: Hoàn tất lịch sử xuất và cung cấp kết quả cho người sử dụng.

Đầu vào: Mã chi tiết xuất, kết quả sao chép, đường dẫn thực tế hoặc thông tin lỗi của từng ảnh.

Xử lý: Cập nhật chi tiết xuất thành Thành công hoặc Thất bại, kèm đường dẫn hoặc lỗi và thời điểm cập nhật; tổng hợp số ảnh thành công, thất bại. Nếu không ghi được kết quả, dừng xuất để kiểm tra lịch sử; mục chưa cập nhật có thể còn trạng thái Chưa xác nhận.

Đầu ra: Lịch sử xuất được cập nhật trong kho Lịch sử xuất ảnh (D5), thông báo tổng kết và lựa chọn mở thư mục kết quả. Xuất lại không tạo thêm bản ghi ảnh trong kho Thông tin ảnh (D3).

#### 4.1.3.4. Mô tả chức năng lá — Tra cứu lịch sử

Chức năng 4.1. Tiếp nhận yêu cầu tra cứu

Mục đích: Xác định phạm vi dữ liệu lịch sử mà người sử dụng muốn xem.

Đầu vào: Yêu cầu xem lịch sử và mã đợt khảo sát đang mở.

Xử lý: Kiểm tra đã chọn đợt, chờ quét OCR hoàn tất và lưu thông tin hiện hành trước khi tra cứu. Sử dụng đợt đang mở làm phạm vi; giao diện hiện tại chưa có bộ lọc lịch sử theo khoảng ngày hoặc theo người sử dụng.

Đầu ra: Phạm vi tra cứu hợp lệ chuyển sang chức năng 4.2 hoặc thông báo điều kiện chưa đáp ứng.

Chức năng 4.2. Đọc dữ liệu lịch sử

Mục đích: Tập hợp dữ liệu về quá trình ghi nhận, chỉnh sửa và xuất ảnh của đợt được yêu cầu.

Đầu vào: Mã đợt trong phạm vi tra cứu, lịch sử xử lý ở kho Lịch sử xử lý (D4) và lịch sử xuất ở kho Lịch sử xuất ảnh (D5).

Xử lý: Đọc các sự kiện gắn với ảnh của đợt và các chi tiết thuộc những lần xuất của đợt. Khôi phục thông tin từ bản chụp tại thời điểm sự kiện hoặc lần xuất, bảo đảm lịch sử phản ánh dữ liệu lúc thực hiện, kể cả khi thông tin ảnh hiện tại đã được sửa.

Đầu ra: Hai tập dữ liệu lịch sử xử lý và lịch sử xuất chuyển sang chức năng 4.3.

Chức năng 4.3. Hiển thị lịch sử

Mục đích: Trình bày lịch sử để người sử dụng kiểm tra các thao tác và kết quả đã thực hiện.

Đầu vào: Dữ liệu lịch sử xử lý và lịch sử xuất do chức năng 4.2 cung cấp.

Xử lý: Hiển thị hai bảng: lịch sử xử lý gồm thời gian, thao tác và thông tin ảnh; lịch sử xuất gồm lần xuất, thời gian, tên yêu cầu, đường dẫn thực tế, kết quả và lỗi. Thời gian trên cửa sổ lịch sử được hiển thị theo UTC; nếu chưa có dữ liệu thì bảng không có bản ghi.

Đầu ra: Cửa sổ tra cứu lịch sử của đợt đang mở, hỗ trợ xem các bản ghi bằng thanh cuộn.

#### 4.1.3.5. Mô tả chức năng lá — Đối chiếu và lập báo cáo

Chức năng 5.1. Xác định phạm vi báo cáo

Mục đích: Xác định đợt cần lập báo cáo, nhu cầu đối chiếu và vị trí lưu kết quả.

Đầu vào: Đợt đang mở, đợt tham chiếu tùy chọn và đường dẫn tệp Excel do người sử dụng chọn.

Xử lý: Lưu thông tin hiện hành và đọc thông tin dự án, các đợt liên quan. Nếu có đối chiếu, chỉ chấp nhận hai đợt khác nhau thuộc cùng dự án. Cho phép chọn Không đối chiếu để lập báo cáo riêng cho đợt hiện tại.

Đầu ra: Phạm vi báo cáo và nơi lưu hợp lệ chuyển sang chức năng 5.2; thông báo khi phạm vi không hợp lệ.

Chức năng 5.2. Tổng hợp dữ liệu

Mục đích: Tổng hợp dữ liệu và tình trạng tệp làm cơ sở cho thống kê, đối chiếu và lập báo cáo.

Đầu vào: Phạm vi báo cáo, thông tin ảnh trong kho Thông tin ảnh (D3), lịch sử xử lý trong kho Lịch sử xử lý (D4), lịch sử xuất trong kho Lịch sử xuất ảnh (D5) và tình trạng tệp trong kho Tệp ảnh trên máy (D6).

Xử lý: Đọc dữ liệu các đợt được chọn và lịch sử của đợt hiện tại. Với mỗi ảnh, kiểm tra tệp nguồn hoặc ít nhất một bản xuất thành công còn tồn tại. Phân biệt số ảnh đã ghi nhận với số ảnh còn tìm thấy tệp; nhiều lần xuất của một ảnh không được tính thành nhiều ảnh khảo sát.

Đầu ra: Tập ảnh, dữ liệu lịch sử, tình trạng tệp và các số liệu tổng hợp để chức năng 5.3 xử lý tiếp.

Chức năng 5.3. Đối chiếu hai đợt

Mục đích: Xác định chênh lệch số lượng ảnh giữa hai đợt theo từng vị trí khảo sát.

Đầu vào: Dữ liệu ảnh, tình trạng tệp của đợt hiện tại và đợt tham chiếu, nếu có.

Xử lý: Chuẩn hóa lý trình về mét và mã làn để nhóm ảnh, không dùng ngày chụp làm khóa đối chiếu. Thống kê riêng ảnh thiếu hoặc sai lý trình, thiếu mã làn. So sánh số ảnh tại từng nhóm để xác định vị trí mới, chưa có ảnh, ít hơn, nhiều hơn hoặc bằng số lượng; phân biệt ảnh cần bổ sung với ảnh đã ghi nhận nhưng mất tệp. Nếu không chọn tham chiếu thì chuyển số liệu tổng hợp sang bước lập báo cáo.

Đầu ra: Số liệu báo cáo và kết quả đối chiếu nếu có, gồm danh sách vị trí cần bổ sung hoặc tìm lại tệp. Bằng số lượng chưa khẳng định đủ góc chụp hay nội dung ảnh.

Chức năng 5.4. Xuất báo cáo Excel

Mục đích: Cung cấp báo cáo Excel để người sử dụng lưu trữ, kiểm tra và phục vụ tổng hợp công việc.

Đầu vào: Thông tin dự án, đợt khảo sát, số liệu tổng hợp, dữ liệu lịch sử, kết quả đối chiếu tùy chọn và nơi lưu.

Xử lý: Tạo tệp .xlsx gồm các trang Tổng quan, Chi tiết ảnh, Lịch sử xuất và Lịch sử xử lý; thêm Đối chiếu và Cần bổ sung khi có đợt tham chiếu. Định dạng bảng, bộ lọc, tiêu đề và các số liệu cần chú ý; thời gian lịch sử trong Excel được chuyển sang giờ Việt Nam (UTC+7).

Đầu ra: Tệp báo cáo Excel và thông báo đường dẫn đã lưu hoặc lỗi xuất báo cáo. Báo cáo được tính từ dữ liệu tại thời điểm yêu cầu.

### 4.1.4. Biểu đồ luồng dữ liệu các mức

Quy ước trong chương: sơ đồ ngữ cảnh là sơ đồ toàn hệ thống (có tài liệu gọi là DFD mức 0); DFD mức 1 phân rã thành 5 tiến trình chính; DFD mức 2 phân rã từng tiến trình chính. Khi ghép vào báo cáo dùng quy ước mức khác, chỉ đổi tên mức một cách thống nhất, không thay đổi nội dung luồng.

Ký hiệu: hình chữ nhật là tác nhân ngoài; hình bo góc là tiến trình; hai đường ngang có cạnh trái là kho dữ liệu; mũi tên có hướng là luồng dữ liệu. Mỗi mũi tên ghi tên dữ liệu trực tiếp; luồng tổng hợp ở mức đỉnh có tên ngắn trên hình và nội dung đầy đủ trong bảng kèm theo. Trong chương, mức 1 tương ứng mức đỉnh và mức 2 tương ứng mức dưới đỉnh. DFD thể hiện dữ liệu, không phải lưu đồ điều kiện hay chuỗi thao tác trên giao diện.

D6 là kho tệp thuộc phạm vi tài nguyên mà ứng dụng sử dụng. Ảnh nguồn đã có trên máy trước khi chạy chương trình; tiếp nhận ảnh không có nghĩa là ứng dụng sao chép ảnh nguồn vào SQLite. Từ điển viết tắt làn trong abbreviations.json được coi là quy tắc cấu hình của OCR, không phải thực thể nghiệp vụ mới. File Excel là đầu ra giao cho người dùng, chưa phải một kho lịch sử báo cáo của hệ thống.

#### 4.1.4.1. Sơ đồ ngữ cảnh

OCR, SQLite và xuất Excel đều là thành phần bên trong; không vẽ chúng thành tác nhân ngoài.

![Hình 4.2. DFD ngữ cảnh](bieu_do/02_dfd_ngu_canh.png)

Bảng 4.5. Dữ liệu vào và ra ở sơ đồ ngữ cảnh

| Luồng | Nội dung |

| --- | --- |

| C1. Người sử dụng → Hệ thống | Tên dự án mới; Mã dự án và tên đợt mới; Mã dự án và mã đợt cần mở; Thư mục ảnh nguồn và yêu cầu quét; Thông tin hiệu chỉnh và tùy chọn tên file; Yêu cầu xuất, thư mục đích và xác nhận; Mã đợt và yêu cầu xem lịch sử; Đợt hiện tại, đợt tham chiếu tùy chọn và nơi lưu Excel |

| C2. Hệ thống → Người sử dụng | Kết quả tạo dự án; Kết quả tạo đợt; Thông tin đợt đang mở và bảng ảnh đã lưu; Thông báo tiếp nhận ảnh hoặc lỗi; Kết quả nhận dạng và tên ảnh dự kiến; Kết quả lưu thông tin; Thông báo điều kiện xuất chưa hợp lệ; Tổng kết xuất ảnh và thư mục kết quả; Bảng lịch sử xử lý và lịch sử xuất; Thông báo phạm vi báo cáo không hợp lệ; File báo cáo Excel và kết quả xuất báo cáo |

#### 4.1.4.2. DFD mức 1

Các tiến trình trao đổi dữ liệu qua các kho dùng chung. Mã đợt đang chọn là một phần ngữ cảnh của yêu cầu nghiệp vụ; không xem việc bấm nút hay đổi cửa sổ là một luồng dữ liệu độc lập.

Sơ đồ mức đỉnh được trình bày theo các nhóm tiến trình để giảm mật độ đường nối. Các phần cùng thuộc một mức phân rã; mã tác nhân và kho lặp lại vẫn chỉ cùng đối tượng. Bảng luồng kèm theo cung cấp đầy đủ tên và nội dung dữ liệu.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 4.3. DFD mức đỉnh — chức năng 1, 2, 3](bieu_do/03_dfd_muc_1_a.png)

Bảng 4.6. Các luồng dữ liệu – DFD mức 1

| Từ → Đến | Tên luồng trên hình | Nội dung chi tiết |

| --- | --- | --- |

| U → 1 | Thông tin dự án, đợt; yêu cầu tạo / mở | Tên dự án mới; Mã dự án và tên đợt mới; Mã dự án và mã đợt cần mở |

| 1 → D1 | Dự án mới | Bản ghi dự án mới |

| 1 → U | Kết quả tạo / mở; bảng ảnh đã lưu | Kết quả tạo dự án; Kết quả tạo đợt; Thông tin đợt đang mở và bảng ảnh đã lưu |

| D1 → 1 | Danh mục và thông tin dự án | Danh mục dự án; Thông tin dự án đã chọn |

| D2 → 1 | Danh mục đợt và thiết lập đã lưu | Danh mục đợt của dự án; Thông tin đợt và thiết lập đã lưu |

| 1 → D2 | Đợt khảo sát mới | Bản ghi đợt mới |

| D3 → 1 | Ảnh đã lưu của đợt | Danh sách ảnh đã lưu của đợt |

| U → 2 | Thư mục, yêu cầu quét; hiệu chỉnh, tùy chọn tên | Thư mục ảnh nguồn và yêu cầu quét; Thông tin hiệu chỉnh và tùy chọn tên file |

| D3 → 2 | Đường dẫn và thông tin ảnh đã lưu | Đường dẫn ảnh đã ghi nhận trong đợt; Thông tin ảnh đã lưu để kiểm tra thay đổi |

| D6 → 2 | Nội dung ảnh và EXIF | Nội dung ảnh nguồn và EXIF |

| 2 → U | Kết quả OCR, tên dự kiến; phản hồi tiếp nhận / lưu | Thông báo tiếp nhận ảnh hoặc lỗi; Kết quả nhận dạng và tên ảnh dự kiến; Kết quả lưu thông tin |

| D2 → 2 | Thiết lập tên của đợt | Thiết lập đặt tên của đợt |

| 2 → D3 | Thông tin ảnh cập nhật | Thông tin ảnh mới hoặc đã hiệu chỉnh |

| 2 → D4 | Sự kiện ghi nhận / sửa | Sự kiện ghi nhận hoặc chỉnh sửa ảnh |

| 2 → D2 | Thiết lập làm việc | Thiết lập làm việc của đợt |

| U → 3 | Yêu cầu, xác nhận xuất; thư mục đích | Yêu cầu xuất, thư mục đích và xác nhận |

| D3 → 3 | Thông tin ảnh, tên dự kiến | Thông tin ảnh và tên dự kiến đã lưu |

| 3 → U | Thông báo xuất ảnh; thư mục kết quả | Thông báo điều kiện xuất chưa hợp lệ; Tổng kết xuất ảnh và thư mục kết quả |

| 3 → D5 | Lần xuất, bản chụp dữ liệu và kết quả từng ảnh | Lần xuất, chi tiết và bản chụp dữ liệu ban đầu; Trạng thái xuất, đường dẫn thực tế và lỗi |

| D6 → 3 | Ảnh nguồn; tên đã có ở đích | Ảnh nguồn và tên file đã tồn tại ở đích |

| 3 → D6 | Ảnh sao chép, tên thực tế | Bản sao ảnh với tên thực tế |

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 4.4. DFD mức đỉnh — chức năng 4, 5](bieu_do/03_dfd_muc_1_b.png)

Bảng 4.7. Các luồng dữ liệu – DFD mức 1

| Từ → Đến | Tên luồng trên hình | Nội dung chi tiết |

| --- | --- | --- |

| U → 4 | Mã đợt; yêu cầu xem lịch sử | Mã đợt và yêu cầu xem lịch sử |

| D4 → 4 | Sự kiện xử lý ảnh | Sự kiện xử lý ảnh trong đợt |

| D5 → 4 | Các lần xuất, kết quả từng ảnh | Các lần xuất và kết quả từng ảnh |

| 4 → U | Bảng lịch sử xử lý và xuất | Bảng lịch sử xử lý và lịch sử xuất |

| U → 5 | Đợt hiện tại / tham chiếu; nơi lưu Excel | Đợt hiện tại, đợt tham chiếu tùy chọn và nơi lưu Excel |

| D1 → 5 | Thông tin dự án | Thông tin dự án lập báo cáo |

| D2 → 5 | Các đợt và dự án tương ứng | Thông tin các đợt và dự án tương ứng |

| 5 → U | Báo cáo Excel; kết quả / lỗi báo cáo | Thông báo phạm vi báo cáo không hợp lệ; File báo cáo Excel và kết quả xuất báo cáo |

| D3 → 5 | Thông tin ảnh của các đợt | Thông tin ảnh của các đợt được chọn |

| D4 → 5 | Lịch sử xử lý đợt hiện tại | Lịch sử xử lý của đợt hiện tại |

| D5 → 5 | Lịch sử xuất; đường dẫn bản sao | Lịch sử xuất và đường dẫn bản sao |

| D6 → 5 | Tình trạng file ảnh | Tình trạng tồn tại của file ảnh |

#### 4.1.4.3. DFD mức 2 — chức năng 1: Quản lý dự án và đợt khảo sát

Các thao tác tạo dự án, tạo đợt và mở đợt là các yêu cầu độc lập. Khi mở đợt, hệ thống nạp lại cấu hình và ảnh đã lưu; chưa có chức năng sửa/xóa dự án, đợt trên giao diện.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 4.5. DFD mức 2 của chức năng 1](bieu_do/04_dfd_muc_2_1.png)

Bảng 4.8. Các luồng dữ liệu – DFD mức 2 — chức năng 1: Quản lý dự án và đợt khảo sát

| Từ → Đến | Tên luồng dữ liệu |

| --- | --- |

| U → 1.1 | Tên dự án mới |

| 1.1 → D1 | Bản ghi dự án mới |

| 1.1 → U | Kết quả tạo dự án |

| U → 1.2 | Mã dự án và tên đợt mới |

| D1 → 1.2 | Danh mục dự án |

| D2 → 1.2 | Danh mục đợt của dự án |

| 1.2 → D2 | Bản ghi đợt mới |

| 1.2 → U | Kết quả tạo đợt |

| U → 1.3 | Mã dự án và mã đợt cần mở |

| D1 → 1.3 | Thông tin dự án đã chọn |

| D2 → 1.3 | Thông tin đợt và thiết lập đã lưu |

| D3 → 1.3 | Danh sách ảnh đã lưu của đợt |

| 1.3 → U | Thông tin đợt đang mở và bảng ảnh đã lưu |

#### 4.1.4.4. DFD mức 2 — chức năng 2: Nhận dạng và cập nhật thông tin ảnh

Ảnh đã ghi nhận theo đường dẫn trong đợt được bỏ qua khi quét bổ sung. OCR sinh dữ liệu ban đầu; người dùng có thể sửa nhiều lần. Sơ đồ biểu diễn phép biến đổi dữ liệu, không yêu cầu người dùng phải sửa rồi mới được lưu: kết quả OCR cũng được lưu ngay sau mỗi ảnh.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 4.6. DFD mức 2 của chức năng 2](bieu_do/05_dfd_muc_2_2.png)

Bảng 4.9. Các luồng dữ liệu – DFD mức 2 — chức năng 2: Nhận dạng và cập nhật thông tin ảnh

| Từ → Đến | Tên luồng dữ liệu |

| --- | --- |

| U → 2.1 | Thư mục ảnh nguồn và yêu cầu quét |

| D3 → 2.1 | Đường dẫn ảnh đã ghi nhận trong đợt |

| D6 → 2.1 | Nội dung ảnh nguồn và EXIF |

| 2.1 → U | Thông báo tiếp nhận ảnh hoặc lỗi |

| 2.1 → 2.2 | Tập ảnh mới cần nhận dạng |

| 2.2 → 2.3 | Văn bản OCR, lý trình, ngày, làn và cảnh báo |

| U → 2.3 | Thông tin hiệu chỉnh và tùy chọn tên file |

| D2 → 2.3 | Thiết lập đặt tên của đợt |

| 2.3 → U | Kết quả nhận dạng và tên ảnh dự kiến |

| 2.3 → 2.4 | Thông tin ảnh hiện hành và thiết lập |

| D3 → 2.4 | Thông tin ảnh đã lưu để kiểm tra thay đổi |

| 2.4 → D3 | Thông tin ảnh mới hoặc đã hiệu chỉnh |

| 2.4 → D4 | Sự kiện ghi nhận hoặc chỉnh sửa ảnh |

| 2.4 → D2 | Thiết lập làm việc của đợt |

| 2.4 → U | Kết quả lưu thông tin |

#### 4.1.4.5. DFD mức 2 — chức năng 3: Xuất ảnh theo tên mới

Trước khi sao chép, hệ thống lưu ảnh hiện hành và ghi chi tiết xuất với trạng thái Chưa xác nhận. Sau từng ảnh, trạng thái được cập nhật thành Thành công hoặc Thất bại. Nếu bị gián đoạn giữa sao chép và cập nhật, trạng thái chưa xác nhận vẫn có thể tồn tại.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 4.7. DFD mức 2 của chức năng 3](bieu_do/06_dfd_muc_2_3.png)

Bảng 4.10. Các luồng dữ liệu – DFD mức 2 — chức năng 3: Xuất ảnh theo tên mới

| Từ → Đến | Tên luồng dữ liệu |

| --- | --- |

| U → 3.1 | Yêu cầu xuất, thư mục đích và xác nhận |

| D3 → 3.1 | Thông tin ảnh và tên dự kiến đã lưu |

| 3.1 → U | Thông báo điều kiện xuất chưa hợp lệ |

| 3.1 → 3.2 | Danh sách ảnh đủ điều kiện và nơi lưu |

| 3.2 → D5 | Lần xuất, chi tiết và bản chụp dữ liệu ban đầu |

| 3.2 → 3.3 | Danh sách ảnh chờ xuất và mã chi tiết xuất |

| D6 → 3.3 | Ảnh nguồn và tên file đã tồn tại ở đích |

| 3.3 → D6 | Bản sao ảnh với tên thực tế |

| 3.3 → 3.4 | Kết quả sao chép từng ảnh |

| 3.4 → D5 | Trạng thái xuất, đường dẫn thực tế và lỗi |

| 3.4 → U | Tổng kết xuất ảnh và thư mục kết quả |

#### 4.1.4.6. DFD mức 2 — chức năng 4: Tra cứu lịch sử

Người dùng xem hai nhóm lịch sử của đợt đang mở: sự kiện ghi nhận/chỉnh sửa và các lần xuất ảnh. Giao diện hiện tại chưa có bộ lọc lịch sử theo khoảng ngày hay theo người dùng.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 4.8. DFD mức 2 của chức năng 4](bieu_do/07_dfd_muc_2_4.png)

Bảng 4.11. Các luồng dữ liệu – DFD mức 2 — chức năng 4: Tra cứu lịch sử

| Từ → Đến | Tên luồng dữ liệu |

| --- | --- |

| U → 4.1 | Mã đợt và yêu cầu xem lịch sử |

| 4.1 → 4.2 | Phạm vi tra cứu lịch sử |

| D4 → 4.2 | Sự kiện xử lý ảnh trong đợt |

| D5 → 4.2 | Các lần xuất và kết quả từng ảnh |

| 4.2 → 4.3 | Dữ liệu lịch sử theo đợt |

| 4.3 → U | Bảng lịch sử xử lý và lịch sử xuất |

#### 4.1.4.7. DFD mức 2 — chức năng 5: Đối chiếu và lập báo cáo

Nếu có tham chiếu, hai đợt phải khác nhau và cùng dự án. Không có tham chiếu thì vẫn tổng hợp và xuất báo cáo, chỉ bỏ phần đối chiếu. Kho D6 chỉ cung cấp tình trạng file tại thời điểm báo cáo; không đánh giá nội dung ảnh.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 4.9. DFD mức 2 của chức năng 5](bieu_do/08_dfd_muc_2_5.png)

Bảng 4.12. Các luồng dữ liệu – DFD mức 2 — chức năng 5: Đối chiếu và lập báo cáo

| Từ → Đến | Tên luồng dữ liệu |

| --- | --- |

| U → 5.1 | Đợt hiện tại, đợt tham chiếu tùy chọn và nơi lưu Excel |

| D1 → 5.1 | Thông tin dự án lập báo cáo |

| D2 → 5.1 | Thông tin các đợt và dự án tương ứng |

| 5.1 → U | Thông báo phạm vi báo cáo không hợp lệ |

| 5.1 → 5.2 | Phạm vi báo cáo hợp lệ |

| D3 → 5.2 | Thông tin ảnh của các đợt được chọn |

| D4 → 5.2 | Lịch sử xử lý của đợt hiện tại |

| D5 → 5.2 | Lịch sử xuất và đường dẫn bản sao |

| D6 → 5.2 | Tình trạng tồn tại của file ảnh |

| 5.2 → 5.3 | Tập ảnh, lịch sử, tình trạng file và nơi lưu |

| 5.3 → 5.4 | Số liệu thống kê, kết quả đối chiếu nếu có và nơi lưu Excel |

| 5.4 → U | File báo cáo Excel và kết quả xuất báo cáo |

#### 4.1.4.8. Kiểm tra cân bằng giữa các mức

Các luồng C1/C2 của sơ đồ ngữ cảnh là hợp của các luồng vào/ra người sử dụng ở mức 1. Với mỗi tiến trình mức 1, thay mã tiến trình con ở mức 2 bằng mã tiến trình cha sẽ thu được đúng các luồng qua ranh giới của tiến trình cha. Các luồng chỉ nối hai tiến trình con là nội bộ và không xuất hiện ở mức trên.

Bảng 4.13. Đối chiếu tiến trình cha và các tiến trình con

| Tiến trình cha | Các tiến trình con | Kho liên quan |

| --- | --- | --- |

| 1. Quản lý dự án và đợt khảo sát | 1.1, 1.2, 1.3 | D1, D2, D3 |

| 2. Nhận dạng và cập nhật thông tin ảnh | 2.1, 2.2, 2.3, 2.4 | D2, D3, D4, D6 |

| 3. Xuất ảnh theo tên mới | 3.1, 3.2, 3.3, 3.4 | D3, D5, D6 |

| 4. Tra cứu lịch sử | 4.1, 4.2, 4.3 | D4, D5 |

| 5. Đối chiếu và lập báo cáo | 5.1, 5.2, 5.3, 5.4 | D1, D2, D3, D4, D5, D6 |

### 4.1.5. Đặc tả ngắn chức năng đối chiếu

Khóa đối chiếu là (lý trình theo mét, mã làn). Ví dụ KM045 + 500 và km45+500 được chuẩn hóa về cùng lý trình 45.500 m; mã làn được bỏ khoảng trắng và chuyển chữ hoa. Các cách gọi làn khác nghĩa hoặc khác mã chưa được tự suy luận là tương đương. Ngày chụp và thứ tự thành phần trong tên file không thuộc khóa đối chiếu.

Bảng 4.14. Quy tắc tính số liệu đối chiếu

| Đại lượng | Cách tính tại từng lý trình + làn |

| --- | --- |

| N_trước | Số ảnh ghi nhận ở đợt tham chiếu. |

| N_nay | Số ảnh ghi nhận ở đợt hiện tại. |

| C_nay | Số ảnh hiện tại còn tìm thấy file nguồn hoặc bản xuất. |

| Ảnh cần bổ sung | max(0, N_trước − N_nay). |

| Ảnh hiện tại mất file | N_nay − C_nay. |

| Nhận xét số lượng | Vị trí mới / Chưa có ảnh đợt này / Ít ảnh hơn / Nhiều ảnh hơn / Bằng số lượng. |

| Danh sách cần bổ sung | Các vị trí có ảnh cần bổ sung hoặc có ảnh đợt hiện tại mất file. |

Ví dụ: đợt trước có 3 ảnh, đợt này ghi nhận 2 ảnh nhưng chỉ tìm thấy file của 1 ảnh tại km45+500–L1TT. Báo cáo ghi cần bổ sung 1 ảnh và cần tìm lại file cho 1 ảnh đã ghi nhận. Đây là hai vấn đề khác nhau. Bằng số lượng chưa chứng minh đã chụp đủ nội dung bắt buộc.

## 4.2. Phân tích hệ thống về dữ liệu

### 4.2.1. Xây dựng mô hình thực thể–liên kết

Từ các chức năng và kho dữ liệu, xác định 6 thực thể nghiệp vụ: Dự án, Đợt khảo sát, Ảnh khảo sát, Sự kiện xử lý, Lần xuất ảnh và Chi tiết xuất. Người sử dụng là tác nhân nghiệp vụ nhưng chưa phải thực thể được lưu, do ứng dụng hiện chưa quản lý tài khoản.

Bảng 4.15. Thực thể, thuộc tính và định danh

| Thực thể | Thuộc tính nghiệp vụ chính | Định danh |

| --- | --- | --- |

| Dự án | Tên dự án, thời điểm tạo | Mã dự án |

| Đợt khảo sát | Tên đợt, thời điểm tạo, thiết lập làm việc | Mã đợt |

| Ảnh khảo sát | Tên gốc, đường dẫn, lý trình, ngày chụp, làn, tên dự kiến, kết quả OCR | Mã ảnh |

| Sự kiện xử lý | Thời điểm, thao tác, thông tin ảnh tại thời điểm thao tác | Mã sự kiện |

| Lần xuất ảnh | Thời điểm, thư mục kết quả | Mã lần xuất |

| Chi tiết xuất | Tên yêu cầu, đường dẫn thực tế, kết quả, lỗi, thông tin ảnh tại lúc xuất | Mã chi tiết xuất |

Bội số 1 ở phía cha và 0..N ở phía con: một cha có thể có nhiều con; mỗi con thuộc đúng một cha. Thuộc tính trong hình là thuộc tính nghiệp vụ, chưa khẳng định mỗi thuộc tính là một cột SQLite.

![Hình 4.10. Mô hình thực thể–liên kết (ER)](bieu_do/09_mo_hinh_thuc_the_lien_ket.png)

Bảng 4.16. Bội số các liên kết thực thể

| Liên kết | Bội số và ý nghĩa |

| --- | --- |

| Dự án — Đợt khảo sát | 1 : 0..N. Mỗi đợt thuộc đúng một dự án; dự án mới có thể chưa có đợt. |

| Đợt khảo sát — Ảnh khảo sát | 1 : 0..N. Mỗi ảnh thuộc đúng một đợt; cùng file nguồn có thể được ghi nhận ở các đợt khác nhau bằng các mã ảnh khác nhau. |

| Ảnh khảo sát — Sự kiện xử lý | 1 : 0..N theo ràng buộc lưu trữ. Luồng ứng dụng thông thường tạo một sự kiện khi ghi nhận ảnh lần đầu. |

| Đợt khảo sát — Lần xuất ảnh | 1 : 0..N. Một đợt có thể được xuất nhiều lần. |

| Lần xuất ảnh — Chi tiết xuất | 1 : 0..N theo cơ sở dữ liệu. Trên giao diện, một lần xuất hợp lệ có ít nhất một ảnh; điều này chưa được ép bằng ràng buộc SQL. |

| Ảnh khảo sát — Chi tiết xuất | 1 : 0..N. Một ảnh có thể xuất nhiều lần; mỗi chi tiết xuất chỉ ghi một ảnh. |

Quan hệ nhiều–nhiều giữa Lần xuất ảnh và Ảnh khảo sát được biểu diễn bằng thực thể Chi tiết xuất. Bản triển khai dùng mã chi tiết riêng; chưa đặt UNIQUE(export_id, image_id), vì vậy không coi cặp này là khóa ứng viên đã được đảm bảo bởi SQLite. Làn và lý trình hiện là thuộc tính của ảnh, chưa có danh mục tuyến/làn riêng.

### 4.2.2. Xây dựng mô hình quan hệ

Quy tắc chuyển đổi: mỗi thực thể thành một quan hệ; định danh thành khóa chính; phía nhiều mang khóa ngoại đến phía một. Chi tiết xuất chứa khóa ngoại đến cả lần xuất và ảnh. Báo cáo Excel, kết quả so sánh và trạng thái file còn tồn tại là dữ liệu suy dẫn, không tạo thêm quan hệ lưu trữ trong phiên bản hiện tại.

PROJECTS(id [PK], name, created_at)

SURVEYS(id [PK], project_id [FK], name, created_at, settings)

IMAGES(id [PK], survey_id [FK], source_path, payload, updated_at)

EVENTS(id [PK], image_id [FK], occurred_at, action, snapshot)

EXPORTS(id [PK], survey_id [FK], created_at, destination)

EXPORT_ITEMS(id [PK], export_id [FK], image_id [FK], snapshot, requested_name, actual_path, status, error, updated_at)

PK: khóa chính; FK: khóa ngoại. Mũi tên đi từ quan hệ chứa khóa ngoại đến quan hệ được tham chiếu.

![Hình 4.11. Mô hình quan hệ theo lược đồ SQLite hiện tại](bieu_do/10_mo_hinh_quan_he.png)

Bảng 4.17. Ánh xạ khóa ngoại trong mô hình quan hệ

| Khóa ngoại | Tham chiếu |

| --- | --- |

| surveys.project_id | projects.id |

| images.survey_id | surveys.id |

| events.image_id | images.id |

| exports.survey_id | surveys.id |

| export_items.image_id | images.id |

| export_items.export_id | exports.id |

Các phụ thuộc hàm chính là id → toàn bộ thuộc tính còn lại trong từng quan hệ. Ngoài khóa chính, surveys có khóa duy nhất (project_id, name) và images có khóa duy nhất (survey_id, source_path). Tên dự án không phải khóa; tên ảnh mới, ngày chụp, lý trình hoặc mã làn riêng lẻ cũng không phải khóa.

Lưu ý về chuẩn hóa: cấu trúc liên kết giữa 6 quan hệ đã tách các đối tượng nghiệp vụ và lịch sử. Tuy nhiên, settings, payload và snapshot là các chuỗi JSON chứa nhiều thuộc tính, nên không tuyên bố toàn bộ thiết kế nghiệp vụ đã được chuẩn hóa đầy đủ đến 3NF. Muốn truy vấn trực tiếp bằng SQL theo lý trình/ngày/làn và áp dụng ràng buộc cho từng trường, có thể tách các trường này thành cột trong một đợt cải tiến sau. Tài liệu này mô tả đúng lược đồ đang chạy, không coi cải tiến đó là chức năng đã có.

### 4.2.3. Xây dựng cơ sở dữ liệu logic

Cơ sở dữ liệu logic xác định các quan hệ, thuộc tính, kiểu dữ liệu, khóa và ràng buộc. Phần dưới sử dụng tên cột thực tế để có thể kiểm tra với chương trình. SQLite lưu dữ liệu tại data/chainagetag.sqlite3. Nội dung file ảnh nằm ngoài SQLite; cơ sở dữ liệu lưu đường dẫn và thông tin mô tả.

#### 4.2.3.1. Quan hệ projects

Bảng 4.18. Đặc tả thuộc tính – Quan hệ projects

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã dự án |

| name | TEXT | NOT NULL | Tên dự án; có thể trùng giữa các mã dự án |

| created_at | TEXT | NOT NULL | Thời điểm tạo (UTC) |

#### 4.2.3.2. Quan hệ surveys

Bảng 4.19. Đặc tả thuộc tính – Quan hệ surveys

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã đợt |

| project_id | INTEGER | NOT NULL; FK → projects.id | Dự án sở hữu |

| name | TEXT | NOT NULL | Tên đợt trong dự án |

| created_at | TEXT | NOT NULL | Thời điểm tạo (UTC) |

| settings | TEXT | NOT NULL; DEFAULT '{}' | Chuỗi JSON thiết lập làm việc; mặc định {} |

Ràng buộc bổ sung: UNIQUE(project_id, name). Tên đợt được kiểm tra không rỗng ở ứng dụng; SQL chỉ quy định NOT NULL và duy nhất trong dự án.

#### 4.2.3.3. Quan hệ images

Bảng 4.20. Đặc tả thuộc tính – Quan hệ images

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã ảnh trong cơ sở dữ liệu |

| survey_id | INTEGER | NOT NULL; FK → surveys.id | Đợt sở hữu |

| source_path | TEXT | NOT NULL | Đường dẫn tuyệt đối được chuẩn hóa bằng normcase/abspath |

| payload | TEXT | NOT NULL | Chuỗi JSON thông tin ảnh hiện hành |

| updated_at | TEXT | NOT NULL | Thời điểm lưu thay đổi gần nhất (UTC) |

Ràng buộc bổ sung: UNIQUE(survey_id, source_path). Đây là chống ghi nhận lặp theo đường dẫn, không phải so sánh nội dung hoặc mã băm của file.

#### 4.2.3.4. Quan hệ events

Bảng 4.21. Đặc tả thuộc tính – Quan hệ events

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã sự kiện |

| image_id | INTEGER | NOT NULL; FK → images.id | Ảnh được ghi nhận/chỉnh sửa |

| occurred_at | TEXT | NOT NULL | Thời điểm sự kiện (UTC) |

| action | TEXT | NOT NULL | Tên thao tác |

| snapshot | TEXT | NOT NULL | Chuỗi JSON bản chụp thông tin ảnh ở thời điểm sự kiện |

#### 4.2.3.5. Quan hệ exports

Bảng 4.22. Đặc tả thuộc tính – Quan hệ exports

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã lần xuất ảnh |

| survey_id | INTEGER | NOT NULL; FK → surveys.id | Đợt được xuất |

| created_at | TEXT | NOT NULL | Thời điểm bắt đầu lần xuất (UTC) |

| destination | TEXT | NOT NULL | Thư mục đích |

#### 4.2.3.6. Quan hệ export_items

Bảng 4.23. Đặc tả thuộc tính – Quan hệ export_items

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã chi tiết xuất |

| export_id | INTEGER | NOT NULL; FK → exports.id | Lần xuất tương ứng |

| image_id | INTEGER | NOT NULL; FK → images.id | Ảnh được xuất |

| snapshot | TEXT | NOT NULL | Chuỗi JSON thông tin ảnh tại lúc bắt đầu xuất |

| requested_name | TEXT | NOT NULL | Tên người dùng yêu cầu |

| actual_path | TEXT | Cho phép NULL | Đường dẫn thực tế khi thành công; có thể NULL |

| status | TEXT | NOT NULL | Chưa xác nhận / Thành công / Thất bại (quy tắc ứng dụng) |

| error | TEXT | Cho phép NULL | Thông tin lỗi khi thất bại; có thể NULL |

| updated_at | TEXT | NOT NULL | Thời điểm cập nhật chi tiết xuất (UTC) |

#### 4.2.3.7. Ánh xạ thuộc tính nghiệp vụ vào JSON

Bảng 4.24. Ánh xạ dữ liệu nghiệp vụ vào JSON

| Trường JSON | Khóa bên trong | Ý nghĩa |

| --- | --- | --- |

| surveys.settings | folder, output | Thư mục nguồn và thư mục kết quả của đợt. |

| surveys.settings | date, lane, order | Bật/tắt thành phần ngày, làn và thứ tự tên file. |

| images.payload | img_path, old_name, ext | Đường dẫn ảnh gốc, tên gốc, phần mở rộng. |

| images.payload | chainage, date, lane, new_name | Lý trình, ngày chụp, mã làn, tên dự kiến sau hiệu chỉnh. |

| images.payload | status, ocr_lines, review_reason, candidates | Trạng thái ban đầu của kết quả, văn bản OCR, lý do cần kiểm tra, các khả năng lý trình. |

| events.snapshot | Cùng cấu trúc thông tin ảnh | Bản chụp giá trị lúc ghi nhận/chỉnh sửa, không tự thay đổi khi ảnh được sửa về sau. |

| export_items.snapshot | Cùng cấu trúc thông tin ảnh | Bản chụp giá trị tại lúc bắt đầu xuất; tách biệt với trạng thái sao chép. |

Các trường nghiệp vụ như chainage, date, lane trong mô hình ER được lưu bên trong payload, không phải các cột độc lập của images. status trong payload (ok/warn ở dữ liệu ban đầu) không phải trạng thái duyệt thủ công và không phải export_items.status. Chương trình chưa có chức năng xác nhận Đã duyệt.

#### 4.2.3.8. Ràng buộc toàn vẹn và trách nhiệm kiểm tra

Bảng 4.25. Cơ chế bảo đảm ràng buộc dữ liệu

| Yêu cầu | Cơ chế đang có |

| --- | --- |

| Bản ghi con tham chiếu cha hợp lệ | Các FK trong DDL; PRAGMA foreign_keys = ON trên mỗi kết nối ứng dụng. |

| Không trùng tên đợt / đường dẫn ảnh trong đợt | Hai ràng buộc UNIQUE đã nêu. Tên văn bản không được tự chuẩn hóa không dấu/không phân biệt hoa thường. |

| Ảnh xuất thuộc đúng đợt của lần xuất | begin_export kiểm tra image_id và survey_id bằng truy vấn trước khi chèn chi tiết. Các FK đơn lẻ chưa tự đảm bảo ràng buộc chéo này. |

| JSON đúng cấu trúc, thời gian và trạng thái hợp lệ | Do ứng dụng tạo/đọc; DDL hiện chưa có CHECK(json_valid(...)), CHECK miền trạng thái hoặc ràng buộc định dạng thời gian. |

| Lưu ảnh và sự kiện tương ứng cùng nhau | save_images thực hiện trong giao dịch SQLite; không phát sinh sự kiện nếu payload không đổi. |

| Giữ lịch sử sau khi sửa thông tin ảnh | Lưu snapshot riêng trong events/export_items; không có trigger cấm sửa trực tiếp bằng công cụ quản trị ngoài. |

| Sao chép file và lịch sử xuất | Ghi chi tiết chờ trước khi sao chép, cập nhật sau từng ảnh. Giao dịch SQLite không bao trùm thao tác hệ thống tệp; gián đoạn có thể để lại Chưa xác nhận. |

| Xóa dữ liệu liên quan | Chưa có giao diện xóa dự án/đợt; DDL không khai báo ON DELETE CASCADE. Không mặc định xem xóa dây chuyền là chức năng đã có. |

Thời gian xử lý lưu bằng TEXT theo ISO 8601 và múi giờ UTC. Báo cáo Excel chuyển sang giờ Việt Nam (UTC+7). Ngày chụp là dữ liệu nghiệp vụ trong payload, thường có dạng DD-MM-YYYY, có thể để rỗng. Đây là hai loại thời gian khác nhau.

### 4.2.4. Liên hệ giữa chức năng và dữ liệu

Bảng 4.26. Quan hệ giữa chức năng và dữ liệu

| Chức năng | Đọc | Ghi/cập nhật |

| --- | --- | --- |

| 1. Quản lý dự án/đợt | projects, surveys, images khi mở đợt | projects, surveys |

| 2. Nhận dạng/cập nhật ảnh | surveys, images, ảnh nguồn | images, events, surveys.settings |

| 3. Xuất ảnh | images, ảnh nguồn, thư mục đích | exports, export_items, bản sao ảnh |

| 4. Tra cứu lịch sử | events, exports, export_items; liên kết ảnh để xác định đợt | Không ghi dữ liệu lịch sử chỉ vì xem |

| 5. Đối chiếu/báo cáo | projects, surveys, images, events, exports, export_items, tình trạng file | File Excel; không có bảng lưu riêng kết quả so sánh |

# CHƯƠNG 5. THIẾT KẾ HỆ THỐNG

Thiết kế được thực hiện theo hướng chức năng đã chọn ở Chương 4. Trọng tâm là tổ chức môđun, xác định dữ liệu trao đổi, thiết kế giao diện và kiểm soát các tình huống lỗi. Các tên tệp, hàm và cấu trúc dữ liệu trong chương tương ứng với phiên bản mã nguồn hiện hành [2].

## 5.1. Thiết kế hệ thống

### 5.1.1. Thiết kế tổng thể

Hệ thống được triển khai như một ứng dụng desktop trên máy người sử dụng. Giao diện nhận yêu cầu và điều phối các môđun xử lý OCR, lưu trữ, thao tác tệp và xuất báo cáo. Cơ sở dữ liệu SQLite lưu thông tin nghiệp vụ; ảnh nguồn và ảnh kết quả nằm trong các thư mục trên máy. Thiết kế không có máy chủ web hoặc dịch vụ mạng riêng.

Mũi tên biểu diễn quan hệ gọi hoặc sử dụng thành phần; đây là sơ đồ kiến trúc, không phải DFD.

![Hình 5.1. Kiến trúc môđun của ứng dụng ChainageTag](bieu_do/11_kien_truc_he_thong.png)

main.py chịu trách nhiệm bố trí màn hình và điều phối luồng quét, hiệu chỉnh, tạo tên và xuất ảnh. project_ui.py đóng gói các thao tác dự án, đợt, tự lưu, lịch sử và hộp thoại báo cáo. ocr_engine.py cung cấp kết quả nhận dạng độc lập với cách trình bày. project_store.py tập trung truy vấn và giao dịch SQLite để các phần khác không phải tự quản lý câu lệnh lưu trữ.

Luồng OCR được tách khỏi luồng giao diện bằng threading.Thread. Kết quả từng ảnh được chuyển về giao diện qua cơ chế after để thêm dòng và lưu thông tin. Trạng thái processing dùng để hạn chế các thao tác có thể làm thay đổi đợt trong khi đang quét. Mô hình OCR được nạp khi cần và sử dụng lại; OCRSession được tạo cho từng phiên quét.

### 5.1.2. Thiết kế giao diện

Giao diện chính có thanh quản lý dự án/đợt ở trên, vùng thiết lập ở bên trái và bảng kết quả ở bên phải. Người sử dụng có thể nhìn đồng thời tên ảnh gốc, lý trình, ngày, làn, tên dự kiến và trạng thái. Tên tệp nguồn có thể được chọn để mở ảnh bằng ứng dụng mặc định của hệ điều hành, phục vụ đối chiếu khi cần.

Bảng 5.1. Đặc tả các màn hình

| Màn hình | Dữ liệu và điều khiển chính | Kết quả thao tác |

| --- | --- | --- |

| Giao diện chính | Thư mục nguồn/đích, thành phần tên, thứ tự tên, bảng ảnh và tiến độ. | Quét bổ sung, sửa thông tin, tạo tên và xuất ảnh. |

| Dự án và đợt khảo sát | Danh sách dự án, danh sách đợt, các nút tạo và mở. | Chọn phạm vi làm việc, tải thông tin và thiết lập đã lưu. |

| Nhập tên dự án/đợt | Ô nhập tên và nút xác nhận/hủy. | Tạo bản ghi khi tên đáp ứng các kiểm tra. |

| Lịch sử | Hai thẻ lịch sử xuất và lịch sử xử lý; bảng có thanh cuộn. | Xem dữ liệu tại thời điểm sự kiện và kết quả từng lần xuất. |

| Báo cáo Excel | Đợt tham chiếu tùy chọn, nút Xuất Excel và nơi lưu. | Tạo báo cáo cho đợt hiện tại, thêm đối chiếu khi có tham chiếu. |

Quy tắc tương tác: phải có đợt đang mở trước khi tiếp nhận ảnh; nút quét chỉ sử dụng khi có thư mục nguồn; các thao tác chuyển đợt, lịch sử, báo cáo và xuất yêu cầu hoàn tất quét đang chạy. Trước khi chuyển ngữ cảnh, hệ thống lưu thông tin hiện hành. Việc thay đổi thành phần hoặc thứ tự tên sẽ tính lại tên tự động từ dữ liệu trên bảng.

Trạng thái Có kết quả hoặc Kiểm tra phản ánh kết quả nhận dạng ban đầu, không phải một quy trình duyệt chính thức. Người sử dụng cần xem nội dung ảnh và các trường dữ liệu trước khi xuất. Các trường nhập thủ công hiện chưa có bộ kiểm tra nghiệp vụ đầy đủ cho mọi trường hợp; đây là điểm cần tăng cường khi hoàn thiện sản phẩm.

### 5.1.3. Thiết kế kiểm soát

Bảng 5.2. Cơ chế kiểm soát đầu vào và phạm vi thao tác

| Tình huống | Cơ chế hiện có | Phản hồi |

| --- | --- | --- |

| Tên dự án/đợt để trống | Loại khoảng trắng hai đầu rồi kiểm tra nội dung. | Từ chối tạo và hiển thị lỗi. |

| Tên đợt trùng trong một dự án | Ràng buộc UNIQUE(project_id, name). | Không chèn bản ghi trùng; báo lỗi. |

| Đường dẫn ảnh đã có trong đợt | Lọc trước quét và UNIQUE(survey_id, source_path). | Giữ ảnh đã lưu, chỉ nhận ảnh mới. |

| Chưa chọn đợt hoặc đang quét | Kiểm tra _require_survey và _idle_required. | Yêu cầu chọn đợt hoặc chờ quét hoàn tất. |

| Xuất ảnh chưa đủ thông tin | Yêu cầu thư mục đích; chọn các dòng có tên không rỗng và xác nhận. | Thông báo điều kiện chưa đáp ứng hoặc danh sách cần xuất. |

| So sánh sai phạm vi | Hai đợt khác nhau và cùng project_id. | Từ chối đối chiếu không hợp lệ. |

Bảng 5.3. Cơ chế kiểm soát dữ liệu và lỗi xử lý

| Yêu cầu | Thiết kế xử lý |

| --- | --- |

| Nhất quán thông tin ảnh và sự kiện | Lưu ảnh và sự kiện trong cùng giao dịch; bỏ qua ghi sự kiện nếu dữ liệu không đổi. |

| Theo dõi xuất bị gián đoạn | Ghi trạng thái Chưa xác nhận trước sao chép; cập nhật sau từng ảnh. Cần kiểm tra thư mục nếu ứng dụng dừng giữa hai bước. |

| Trùng tên kết quả | Tìm tên chưa có bằng hậu tố _2, _3… trong luồng sao chép hiện tại. |

| Ảnh nguồn không còn tồn tại | Ghi lỗi xuất; báo cáo kiểm tra thêm các bản xuất thành công còn tồn tại. |

| Giữ dữ liệu lịch sử | Sự kiện và chi tiết xuất có snapshot riêng, không đọc ngược giá trị hiện tại để thay thế lịch sử. |

| Dữ liệu Excel bắt đầu bằng dấu = | Gán chuỗi nhập từ dữ liệu thành kiểu văn bản khi ghi ô, không xem là công thức. |

| Lỗi lưu trữ hoặc báo cáo | Bắt lỗi và thông báo; không thông báo hoàn tất khi việc ghi kết quả thất bại. |

SQLite không thể gộp thao tác ghi cơ sở dữ liệu và sao chép tệp thành một giao dịch chung trong thiết kế hiện tại. Trạng thái Chưa xác nhận là dấu vết kiểm soát cho khoảng gián đoạn này, không khẳng định ảnh chưa được sao chép. Tương tự, kiểm tra tên chưa tồn tại trước sao chép phù hợp với luồng xử lý hiện tại nhưng chưa cung cấp một cơ chế xuất đồng thời nhiều tiến trình.

Ứng dụng chưa có xác thực và phân quyền; quyền truy cập phụ thuộc vào tài khoản và hệ thống tệp của máy tính. Quy trình sao lưu yêu cầu đóng ứng dụng, sao chép thư mục dữ liệu cùng ảnh nguồn và ảnh xuất. Nếu đổi vị trí thư mục ảnh, cần kiểm tra lại các đường dẫn đã lưu. Không có cơ chế tự đồng bộ hoặc tự tìm lại tệp đã di chuyển trong phạm vi hiện tại.

## 5.2. Thiết kế các tệp dữ liệu

### 5.2.1. Môi trường phát triển và hệ quản trị dữ liệu

Môi trường phát triển là Python trên Windows. Hệ quản trị được lựa chọn là SQLite, truy cập bằng sqlite3. Mỗi kết nối kích hoạt PRAGMA foreign_keys = ON; cấu trúc được tạo bằng các lệnh CREATE TABLE IF NOT EXISTS. Trường user_version được dùng để kiểm tra phiên bản lược đồ, tránh mở bằng ứng dụng cũ khi cơ sở dữ liệu mang phiên bản mới hơn.

Bảng 5.4. Tệp dữ liệu, cấu hình và sản phẩm đầu ra

| Tệp hoặc thư mục | Nội dung | Cách sử dụng |

| --- | --- | --- |

| data/chainagetag.sqlite3 | Sáu bảng projects, surveys, images, events, exports, export_items. | Tạo tự động khi ứng dụng khởi tạo lưu trữ. |

| abbreviations.json | Từ điển viết tắt và quy tắc hỗ trợ mã làn. | Đọc khi ứng dụng khởi động; không phải bảng nghiệp vụ. |

| Thư mục ảnh nguồn | Ảnh JPG/JPEG/PNG do người dùng cung cấp. | Đọc để nhận dạng và sao chép; giữ nguyên tệp nguồn. |

| Thư mục ảnh kết quả | Bản sao theo tên đã chọn hoặc tên có hậu tố tránh trùng. | Tạo khi xuất; lưu đường dẫn thực tế vào lịch sử. |

| Tệp báo cáo .xlsx | Thống kê, chi tiết, lịch sử và đối chiếu tùy chọn. | Tạo khi yêu cầu, không lưu thành bảng báo cáo trong SQLite. |

| Tệp mô hình EasyOCR | Trọng số mô hình nhận dạng đã tải. | Do thư viện quản lý; lần sử dụng đầu cần có mô hình để nạp. |

### 5.2.2. Thiết kế lưu trữ vật lý

Mỗi quan hệ có khóa id kiểu INTEGER PRIMARY KEY. Hai ràng buộc duy nhất kiểm soát tên đợt trong dự án và đường dẫn ảnh trong đợt. Ba chỉ mục events_image, exports_survey và export_items_image phục vụ truy xuất lịch sử theo ảnh hoặc theo đợt. Lược đồ SQL đầy đủ được đưa ở Phụ lục A; bảng thuộc tính, kiểu và ràng buộc đã được đặc tả trong mục 4.2.

Các trường settings, payload và snapshot lưu chuỗi JSON. Cách lưu này giữ được cấu trúc dữ liệu giao diện và bản chụp lịch sử mà không cần tạo một cột cho mỗi giá trị phụ trợ. Đổi lại, truy vấn theo lý trình, ngày, làn và kiểm tra miền giá trị chủ yếu do mã Python đảm nhiệm; thiết kế chưa đưa toàn bộ thuộc tính nghiệp vụ thành cột độc lập.

Thời điểm tạo, xử lý và xuất được lưu dạng văn bản ISO 8601 theo UTC. Ngày chụp là thông tin nghiệp vụ riêng trong payload. Khi hiển thị lịch sử trên giao diện, thời gian giữ UTC; khi lập báo cáo Excel, chương trình chuyển sang giờ Việt Nam. Phân biệt hai loại thời gian giúp tránh nhầm ngày chụp với thời điểm người sử dụng sửa hoặc xuất ảnh.

### 5.2.3. Giao dịch và khôi phục trạng thái

Hàm save_images so sánh dữ liệu mới với payload cũ để quyết định thêm ảnh hoặc cập nhật ảnh. Khi có thay đổi, sự kiện tương ứng được tạo trong cùng giao dịch. Hàm begin_export tạo bản ghi lần xuất và chi tiết ban đầu trước khi tác động lên tệp; hàm finish_item ghi nhận kết quả từng ảnh. Chương trình mở lại đợt bằng dữ liệu đã lưu, không cần nhận dạng lại toàn bộ ảnh.

Nếu một lần quét bị gián đoạn, những ảnh đã hoàn thành và lưu thành công vẫn có thể được mở lại. Nếu một lần xuất bị gián đoạn, người sử dụng kiểm tra các mục chưa xác nhận và thư mục đích trước khi xuất lại. Đây là cơ chế phục hồi dựa trên dữ liệu đã ghi, chưa phải cơ chế tự động tiếp tục tác vụ từ điểm dừng.

## 5.3. Thiết kế chương trình

### 5.3.1. Đặc tả và đóng gói môđun

Bảng 5.5. Trách nhiệm và giao tiếp các môđun

| Môđun | Đầu vào và trách nhiệm | Đầu ra hoặc hàm chính |

| --- | --- | --- |

| main.py | Tương tác người dùng; điều phối quét, bảng kết quả, định dạng và xuất ảnh. | App; _start_scan, _scan_worker, _compute_name, _rename_all. |

| project_ui.py | Quản lý đợt làm việc, tự lưu, mở lịch sử và hộp thoại báo cáo. | ProjectMixin; _load_survey, _save_project_data, _show_history. |

| ocr_engine.py | Ảnh, từ điển viết tắt, phiên OCR; nhận dạng và trích xuất trường. | extract_all trả dữ liệu, văn bản OCR, ứng viên và lý do kiểm tra. |

| project_store.py | Mã dự án/đợt, thông tin ảnh, yêu cầu xuất; quản lý giao dịch và truy vấn. | ProjectStore; save_images, begin_export, finish_item, inventory, compare. |

| file_renamer.py | Đường dẫn nguồn, thư mục đích và tên mới; chọn tên và sao chép. | get_image_files, get_unique_path, copy_to_folder. |

| excel_report.py | Kho dữ liệu, mã đợt, đợt tham chiếu và tên tệp báo cáo. | export_report tạo báo cáo .xlsx. |

| adaptive_table.py | Các thành phần bảng và kích thước bố trí. | AdaptiveTable hỗ trợ bố trí bảng ảnh. |

| launch.ps1, launch_app.py | Môi trường Python và thư mục ứng dụng. | Khởi động chương trình, hỗ trợ thông báo lỗi khởi chạy. |

### 5.3.2. Thiết kế xử lý tiếp nhận và nhận dạng ảnh

Bảng 5.6. Đặc tả quy trình quét bổ sung

| Bước | Xử lý |

| --- | --- |

| 1 | Kiểm tra đợt, lưu dữ liệu hiện hành và kiểm tra thư mục ảnh. |

| 2 | Liệt kê tệp ảnh hỗ trợ; chuẩn hóa đường dẫn để lọc các ảnh đã ghi nhận trong đợt. |

| 3 | Tạo OCRSession và luồng làm việc; cập nhật trạng thái đang quét. |

| 4 | Với từng ảnh, gọi extract_all để lấy lý trình, ngày, làn, văn bản OCR và thông tin kiểm tra. |

| 5 | Chuyển dữ liệu về giao diện qua after; thêm dòng, tạo tên dự kiến và lưu kết quả ảnh. |

| 6 | Cập nhật tiến độ, kết thúc quét và cho phép các thao tác tiếp theo. |

Hàm extract_all trả một cấu trúc dữ liệu thống nhất, kể cả khi không nhận dạng được hoặc gặp lỗi đọc ảnh. Các trường error, review_reason và chainage_candidates hỗ trợ phân biệt lỗi thực thi với tình huống thông tin chưa rõ. Trong thiết kế giao diện hiện tại, người sử dụng cần kiểm tra các dòng cảnh báo; dữ liệu này không phải xác nhận tự động về độ đúng của từng trường.

### 5.3.3. Thiết kế tạo tên và lưu thông tin

Tên tự động được ghép từ lý trình, ngày và làn theo một trong sáu thứ tự lựa chọn. Lý trình là thành phần bắt buộc; ngày và làn có thể bỏ qua. Dấu gạch dưới phân cách các thành phần có giá trị và phần mở rộng của ảnh được giữ lại. Ví dụ với thứ tự lý trình–ngày–làn, dữ liệu km45+500, 10-11-2026, L1TT tạo tên km45+500_10-11-2026_L1TT.jpg.

Người sử dụng có thể sửa trực tiếp tên dự kiến, vì vậy không coi mọi tên trên bảng đều đã vượt qua bộ kiểm tra định dạng chặt chẽ. Hàm tạo tên trên giao diện hiện chủ yếu chuẩn hóa tiền tố và ghép chuỗi. Khi thay đổi thiết lập định dạng, chương trình tính lại tên tự động; người dùng nên kiểm tra lại các tên đã sửa thủ công trước khi xuất.

Cơ chế tự lưu hủy lịch gọi trước và đặt lịch mới sau khoảng 700 ms khi có chỉnh sửa. Khi đang tải đợt, cờ _loading_project ngăn phát sinh lưu ngoài ý muốn. Hàm _serialize_row chỉ lấy dữ liệu nghiệp vụ cần lưu, không ghi các đối tượng giao diện như StringVar vào JSON.

### 5.3.4. Thiết kế xuất ảnh và ghi lịch sử

Bảng 5.7. Đặc tả quy trình xuất ảnh

| Bước | Xử lý và trạng thái |

| --- | --- |

| 1 | Kiểm tra trạng thái ứng dụng, lưu dữ liệu và lấy các dòng có tên dự kiến không rỗng. |

| 2 | Nhận xác nhận về số lượng và thư mục đích. |

| 3 | begin_export kiểm tra phạm vi ảnh và ghi lần xuất, snapshot, tên yêu cầu, trạng thái Chưa xác nhận. |

| 4 | copy_to_folder tạo bản sao; chọn hậu tố khi tên đích đã có. |

| 5 | finish_item ghi Thành công và đường dẫn thực tế, hoặc Thất bại và lỗi. |

| 6 | Tổng hợp kết quả; nếu cập nhật lịch sử thất bại thì dừng để kiểm tra thay vì tiếp tục báo hoàn tất. |

### 5.3.5. Thiết kế đối chiếu và báo cáo

Hàm inventory đọc ảnh của đợt và xác định khả năng tìm thấy tệp. Hàm compare kiểm tra hai đợt, nhóm dữ liệu theo location_key rồi tạo các dòng đối chiếu. Những ảnh không tạo được khóa hợp lệ được đếm riêng, tránh đưa vào một nhóm vị trí giả định. Tên ảnh, ngày và số lần xuất không làm tăng số ảnh tại vị trí khảo sát.

Hàm export_report tạo bốn trang cơ bản: Tổng quan, Chi tiết ảnh, Lịch sử xuất và Lịch sử xử lý. Khi có tham chiếu, hàm thêm Đối chiếu và Cần bổ sung. Các bảng có tiêu đề, đường kẻ, bộ lọc và cố định dòng tiêu đề. Khi không có dữ liệu, trang hiển thị thông báo tương ứng; không tạo ra số liệu giả để lấp bảng.

### 5.3.6. Triển khai và bảo trì

Ứng dụng hiện được chạy trong môi trường Python có các thư viện cần thiết, chưa phải bộ cài độc lập. Bộ khởi động tìm môi trường Python phù hợp và mở chương trình trong thư mục dự án. Khi chuyển sang máy khác, cần kiểm tra thư viện, tính tương thích PyTorch/torchvision và khả năng nạp mô hình OCR, đồng thời chuẩn bị các đường dẫn dữ liệu hợp lệ.

Tách môđun giúp thay đổi thuật toán OCR mà ít tác động đến cách lưu trữ, hoặc cải tiến báo cáo mà không thay đổi giao diện quét. Khi thay đổi lược đồ, cần có quy trình nâng phiên bản và chuyển dữ liệu. Các cải tiến ưu tiên gồm bổ sung kiểm tra tên tệp, tăng khả năng nhận dạng làn, hỗ trợ tìm lại ảnh di chuyển và đánh giá nhu cầu tách các trường JSON thành cột để truy vấn thuận tiện hơn.

# CHƯƠNG 6. KẾT QUẢ THỰC NGHIỆM

Chương này trình bày ba nhóm minh chứng: giao diện chương trình chạy với dữ liệu minh họa, kiểm thử chức năng/hồi quy được thực hiện ngày 11/11/2026, và kết quả đo OCR đã lưu trong hồ sơ thực nghiệm ngày 16/10/2026 [3]. Ba nhóm được phân biệt vì chúng phục vụ các mục tiêu kiểm chứng khác nhau.

## 6.1. Môi trường và phương pháp thực nghiệm

### 6.1.1. Môi trường kiểm tra chức năng

Bảng 6.1. Môi trường được ghi nhận ngày 11/11/2026

| Thành phần | Phiên bản hoặc cấu hình |

| --- | --- |

| Hệ điều hành | Windows-11-10.0.26200-SP0 |

| Python | 3.13.9 |

| SQLite | 3.51.0 |

| easyocr | 1.7.2 |

| torch | 2.13.0+cpu |

| torchvision | 0.28.0+cpu |

| Pillow | 12.3.0 |

| customtkinter | 6.0.0 |

| openpyxl | 3.1.5 |

Kiểm thử lưu trữ sử dụng cơ sở dữ liệu tạm và các tệp kiểm thử riêng. Kiểm thử giao diện thay đầu vào OCR bằng dữ liệu đã chuẩn bị để kiểm tra luồng chỉnh sửa, lưu, mở lại và xuất mà không tải mô hình nhận dạng. Các ảnh chụp giao diện được tạo từ bản ứng dụng thật nhưng sử dụng dự án và dữ liệu minh họa riêng, không phản ánh dữ liệu dự án thực tế của người dùng.

### 6.1.2. Bộ dữ liệu và phương pháp đo OCR

Hồ sơ thực nghiệm OCR gồm bộ 80 ảnh có nhãn lý trình, ngày và mã làn, cùng bộ bổ sung 12 ảnh được chấm lý trình. Theo tài liệu thực nghiệm, bộ bổ sung nằm ngoài bộ 80 ảnh và không dùng để điều chỉnh thuật toán sau lần đo. Hai phiên bản được chạy trên cùng ảnh, dùng chung mô hình đã nạp và phiên quét riêng; thứ tự chạy trước/sau được đảo luân phiên để giảm ảnh hưởng thứ tự [3].

Lần đo 80 ảnh dùng 12 luồng CPU; thời gian nạp mô hình được ghi riêng là 7.76 giây. Thời gian quét và thời gian trung bình trong các bảng dưới không bao gồm thời gian nạp mô hình. Tập 12 ảnh chỉ có nhãn lý trình, nên không dùng để kết luận về độ đúng của ngày hoặc mã làn.

Lưu ý về phiên bản: mã băm ocr_engine.py hiện tại khác mã băm phiên bản sau cải tiến trong hai tệp benchmark. Vì vậy, các tỷ lệ OCR bên dưới mô tả phiên bản đã được đo và lưu trong hồ sơ; lần soạn báo cáo này không chạy lại toàn bộ 92 ảnh để xác nhận các tỷ lệ cho mã hiện tại. Kiểm thử hồi quy hiện tại kiểm chứng các quy tắc xử lý, không thay thế một phép đo nhận dạng đầu-cuối trên ảnh.

## 6.2. Giao diện và kết quả các chức năng

### 6.2.1. Quản lý dự án và đợt khảo sát

Ảnh chụp ứng dụng chạy với dữ liệu minh họa; mã dự án có thể khác giữa các lần tạo dữ liệu.

![Hình 6.1. Cửa sổ chọn dự án và đợt khảo sát](minh_chung/02_chon_du_an_dot.png)

Cửa sổ cung cấp hai danh sách phụ thuộc: chọn dự án để xem các đợt thuộc dự án đó. Người sử dụng có thể tạo dự án, tạo đợt và mở đợt. Tên đợt phải khác trong cùng dự án. Khi mở, chương trình nạp lại bảng ảnh và các thiết lập thư mục, thành phần tên, thứ tự tên đã lưu.

### 6.2.2. Tiếp nhận, hiệu chỉnh và tạo tên ảnh

Bảng minh họa có 4 ảnh, gồm 3 ảnh có lý trình và 1 ảnh thiếu lý trình. Dữ liệu được chuẩn bị để minh họa giao diện, không phải kết quả của một lần OCR mới.

![Hình 6.2. Giao diện chính và bảng thông tin ảnh](minh_chung/01_giao_dien_chinh.png)

Vùng bên trái cho phép chọn thư mục nguồn, nơi lưu và quy tắc đặt tên. Bảng bên phải hiển thị tên gốc, lý trình, ngày, làn, tên dự kiến và trạng thái. Người sử dụng có thể sửa các trường ngay trên bảng. Dòng thiếu lý trình chưa có tên tự động và được đánh dấu cần kiểm tra; điều này giúp nhận biết vị trí cần bổ sung thông tin trước khi xuất.

Trong kiểm thử giao diện, một ảnh được sửa ngày và làn, đổi thứ tự tên, lưu rồi mở lại. Giá trị sau mở lại khớp dữ liệu đã chỉnh sửa. Kiểm thử cũng xác nhận ảnh mới hoàn thành OCR được bổ sung và lưu ngay, còn quét lại cùng thư mục bỏ qua đường dẫn đã ghi nhận, giữ các chỉnh sửa trước đó.

### 6.2.3. Xuất ảnh và xem lịch sử

Mỗi dòng là một chi tiết xuất; thời gian trên cửa sổ lịch sử dùng UTC.

![Hình 6.3. Bảng lịch sử xuất ảnh của đợt minh họa](minh_chung/03_lich_su_xuat.png)

Lịch sử xuất hiển thị mã lần xuất, thời điểm, tên gốc, tên yêu cầu, đường dẫn thực tế, kết quả và lỗi. Tên yêu cầu và tên thực tế có thể khác khi thư mục đích đã tồn tại tệp cùng tên. Trong kiểm thử, xuất cùng ảnh hai lần tạo bản sao có hậu tố _2 ở lần sau, trong khi số bản ghi ảnh của đợt vẫn giữ nguyên.

Dữ liệu lịch sử thể hiện thông tin tại thời điểm sự kiện; các dòng minh họa gồm lần ghi nhận và lần chỉnh sửa.

![Hình 6.4. Bảng lịch sử ghi nhận và chỉnh sửa ảnh](minh_chung/04_lich_su_xu_ly.png)

Lịch sử xử lý trình bày thời gian, thao tác, tên gốc và các trường thông tin ảnh. Kiểm thử xác nhận việc lưu lại cùng dữ liệu không tạo thêm sự kiện, còn sửa dữ liệu tạo một sự kiện mới. Snapshot của sự kiện cũ giữ giá trị trước thay đổi, cho phép phân biệt thông tin hiện hành với thông tin đã dùng ở các thời điểm trước.

### 6.2.4. Báo cáo Excel và đối chiếu

Có thể chọn Không đối chiếu hoặc một đợt khác thuộc cùng dự án.

![Hình 6.5. Hộp thoại lựa chọn báo cáo Excel](minh_chung/05_chon_bao_cao.png)

Khi không chọn đợt tham chiếu, báo cáo gồm bốn trang cơ bản. Khi có tham chiếu, hệ thống thêm Đối chiếu và Cần bổ sung. Trong bộ dữ liệu minh họa của chương này, đợt trước có 2 ảnh tại km45+500–L1TT, còn đợt hiện tại có 1 ảnh tại vị trí đó, nên báo cáo ghi cần bổ sung 1 ảnh theo số lượng. Một ảnh thiếu lý trình được thống kê riêng và chưa tham gia đối chiếu.

Trang được xuất từ tệp Bao_cao_Excel_minh_hoa.xlsx tạo bằng chức năng báo cáo của ứng dụng.

![Hình 6.6. Trang Tổng quan trong báo cáo Excel minh họa](minh_chung/06_excel_tong_quan.png)

Trang được xuất từ tệp Bao_cao_Excel_minh_hoa.xlsx tạo bằng chức năng báo cáo của ứng dụng.

![Hình 6.7. Trang Cần bổ sung trong báo cáo Excel minh họa](minh_chung/07_excel_can_bo_sung.png)

Báo cáo phân biệt ảnh cần bổ sung do chênh lệch số lượng và ảnh đã ghi nhận nhưng không còn tìm thấy tệp. Người sử dụng cần kết hợp các chỉ tiêu này để quyết định bổ sung khảo sát hay tìm lại dữ liệu. Các trường hợp thiếu làn, sai lý trình hoặc chưa xác nhận xuất được giữ rõ trạng thái thay vì tự quy thành dữ liệu hoàn chỉnh.

## 6.3. Kết quả kiểm thử chức năng

Bảng 6.2. Kết quả các bộ kiểm thử ngày 11/11/2026

| Bộ kiểm thử | Số ca | Kết quả | Phạm vi kiểm chứng |

| --- | --- | --- | --- |

| Lưu trữ và báo cáo | 10 | 10 đạt | Dữ liệu, giao dịch xuất, đối chiếu, Excel và báo cáo rỗng. |

| Hồi quy OCR | 17 | 17 đạt | Quy tắc lý trình/làn, mâu thuẫn, đọc lại và tái sử dụng bố cục. |

| Tích hợp giao diện | 1 | 1 đạt | Kịch bản nhiều bước: sửa, lưu, mở lại, xuất lặp, tự lưu, quét bổ sung và hộp thoại. |

| Tổng | 28 | 28 đạt | Không có ca thất bại, lỗi kiểm thử hoặc bỏ qua trong kết quả unittest. |

Bảng 6.3. Các tình huống tiêu biểu đã kiểm tra

| Tình huống | Kết quả quan sát |

| --- | --- |

| Mở lại và chống ghi nhận lặp | Dữ liệu sửa được giữ; cùng đường dẫn trong một đợt không sinh ảnh mới. |

| Cùng tệp ở hai đợt | Tạo mã ảnh khác nhau theo phạm vi từng đợt. |

| Xuất trùng tên và snapshot | Có hậu tố _2; dữ liệu lúc xuất không thay đổi khi ảnh được sửa sau đó. |

| Xuất sai đợt hoặc bị lỗi | Từ chối ảnh ngoài phạm vi; lưu trạng thái chờ hoặc thất bại đúng tình huống. |

| Đối chiếu thiếu ảnh, mất tệp, vị trí mới | Phân biệt đúng các trường hợp và đếm riêng ảnh thiếu khóa. |

| Đối chiếu cùng đợt/khác dự án | Từ chối yêu cầu không hợp lệ. |

| Excel có chuỗi bắt đầu bằng = | Lưu dưới dạng văn bản; tạo đủ các trang, bộ lọc và cố định tiêu đề. |

| Báo cáo rỗng | Không tạo số liệu giả; hiển thị Chưa có dữ liệu và không có trang đối chiếu khi chưa chọn tham chiếu. |

| Kết quả lý trình mâu thuẫn | Không chọn tùy ý một giá trị; yêu cầu kiểm tra. |

| Tự lưu và quét bổ sung | Giữ chỉnh sửa khi mở lại; ảnh đã ghi nhận không bị quét đè. |

Bộ hồi quy được chạy từ bản sao kiểm thử trong thư mục tạm cùng tệp abbreviations.json, do tệp kiểm thử gốc yêu cầu dữ liệu cấu hình nằm cạnh nó sau khi thư mục kiểm thử đã được di chuyển. Nội dung kiểm thử và từ điển không được thay đổi. Nhật ký đầy đủ được lưu trong minh_chung/ket_qua_kiem_thu.txt.

Số ca đạt cho thấy các tình huống đã chọn hoạt động theo kỳ vọng, không phải chứng minh mọi trường hợp đầu vào đều đúng. Kiểm thử hiện chưa đánh giá tải lớn, nhiều người sử dụng, mọi kiểu tệp hỏng hoặc mọi cách đặt tên thủ công. Các cảnh báo callback Tk phát sinh khi hủy cửa sổ trong môi trường minh họa cũng không được dùng làm bằng chứng cho chất lượng nhận dạng OCR.

## 6.4. Kết quả thực nghiệm OCR đã lưu

### 6.4.1. Kết quả trên bộ 80 ảnh

Bảng 6.4. So sánh OCR trên 80 ảnh của phiên bản đã đo

| Chỉ tiêu | Trước cải tiến | Sau cải tiến |

| --- | --- | --- |

| Lý trình đúng | 54/80 (67,50%) | 70/80 (87,50%) |

| Lý trình sai được chấp nhận | 2 | 0 |

| Lý trình để trống, cần kiểm tra | 24 | 10 |

| Ngày đúng | 80/80 (100%) | 80/80 (100%) |

| Mã làn đúng | 64/80 (80,00%) | 65/80 (81,25%) |

| Cả ba trường cùng đúng | 46/80 (57,50%) | 61/80 (76,25%) |

| Thời gian quét | 211,22 giây | 192,72 giây |

| Trung bình mỗi ảnh | 2,64 giây | 2,41 giây |

Nguồn số liệu: comparison_final.json; biểu đồ trình bày kết quả phiên bản được đo trong hồ sơ ngày 16/10/2026.

![Hình 6.8. Phân bố kết quả nhận dạng lý trình trên bộ 80 ảnh](minh_chung/08_bieu_do_ocr.png)

Tỷ lệ lý trình đúng tăng 20 điểm phần trăm, từ 67,50% lên 87,50%. Số ảnh cần kiểm tra giảm từ 24 xuống 10; trong bộ này không còn trường hợp lý trình sai được chấp nhận sau cải tiến. Thời gian quét giảm khoảng 8,76% ở lần đo đã lưu. Kết quả cho thấy cải thiện rõ ở lý trình, trong khi mức tăng độ đúng của làn còn nhỏ.

Độ đúng ngày đạt 100% trên 80 ảnh chỉ phản ánh bộ dữ liệu cụ thể và cơ chế ưu tiên EXIF/OCR được áp dụng trong lần đo. Không suy ra rằng mọi ảnh khác đều nhận dạng đúng ngày. Tương tự, 0 trường hợp lý trình sai được chấp nhận không phải bảo đảm không có lỗi trên dữ liệu mới.

### 6.4.2. Kết quả trên bộ bổ sung 12 ảnh

Bảng 6.5. So sánh lý trình trên 12 ảnh bổ sung

| Chỉ tiêu | Trước cải tiến | Sau cải tiến |

| --- | --- | --- |

| Lý trình đúng | 7/12 (58,33%) | 10/12 (83,33%) |

| Lý trình sai được chấp nhận | 1 | 0 |

| Lý trình cần kiểm tra | 4 | 2 |

| Thời gian quét | 28,89 giây | 26,96 giây |

Bộ bổ sung cho thấy xu hướng cải thiện tương tự nhưng có quy mô nhỏ. Hai ảnh chưa có lý trình sau cải tiến vẫn cần đối chiếu thủ công. Bộ này không chấm ngày và làn; do đó không gộp nó với bộ 80 ảnh để tính độ đúng chung cho cả ba trường.

### 6.4.3. Phân tích sai số và giới hạn đánh giá

Các nguyên nhân gây khó gồm chữ đè lên vật thể, nền có độ sáng gần chữ, ký tự mờ và bố cục thông tin khác mẫu thường gặp. Xác minh bằng nhiều cách đọc giúp giảm chấp nhận kết quả mâu thuẫn, nhưng có thể làm tăng số ảnh cần kiểm tra nếu chữ không đủ rõ. Đây là đánh đổi giữa tự động hóa và nguy cơ đưa dữ liệu sai vào tên ảnh hoặc khóa đối chiếu.

Thí nghiệm chưa đo mức tiết kiệm thời gian của toàn bộ quy trình so với người dùng làm thủ công, chưa có khảo sát mức hài lòng và chưa có tập kiểm tra đại diện nhiều thiết bị/công trình. Kết quả thời gian cũng chưa được tổng hợp qua nhiều lần lặp với khoảng biến thiên. Vì vậy, báo cáo chỉ kết luận trong phạm vi bộ dữ liệu và cách đo đã nêu.

## 6.5. Đánh giá mức độ đáp ứng mục tiêu

Bảng 6.6. Đối chiếu mục tiêu với kết quả

| Mục tiêu | Kết quả đạt được | Giới hạn còn lại |

| --- | --- | --- |

| MT01 – Tổ chức dữ liệu | Tạo/mở dự án và đợt, lưu và khôi phục ảnh/thiết lập. | Chưa sửa/xóa dự án trên giao diện, chưa đồng bộ nhiều máy. |

| MT02 – Nhận dạng và sửa | Có OCR, trường hiệu chỉnh và tạo tên; có số liệu benchmark và kiểm thử quy tắc. | Cần kiểm tra thủ công; số liệu OCR lưu không phải phép đo mới của mã hiện tại. |

| MT03 – Xuất ảnh | Sao chép giữ ảnh gốc, tránh tên trùng và ghi từng kết quả. | Chưa xử lý xuất đồng thời nhiều tiến trình hoặc tự tiếp tục sau gián đoạn. |

| MT04 – Lịch sử | Lưu snapshot và tra cứu theo đợt. | Chưa lọc theo khoảng ngày/người dùng; chưa có tài khoản. |

| MT05 – Báo cáo | Excel có thống kê và đối chiếu số lượng theo vị trí. | Không đánh giá đủ góc chụp hay nội dung ảnh. |

| MT06 – Phân tích, thiết kế | Có mô hình chức năng/dữ liệu, thiết kế môđun và 28 kiểm tra đạt. | Cần tiếp tục khảo sát người dùng thực tế và kiểm thử trên dữ liệu rộng hơn. |

# KẾT LUẬN

Đồ án đã xây dựng ChainageTag nhằm hỗ trợ tổ chức và xử lý ảnh khảo sát hiện trường trên máy tính cá nhân. Các công việc hoàn thành gồm mô tả bài toán, xác định yêu cầu, phân tích theo hướng chức năng, xây dựng mô hình dữ liệu và thiết kế các thành phần giao diện, OCR, lưu trữ, xuất ảnh và báo cáo. Hệ thống có 5 nhóm chức năng, 18 chức năng lá và 6 thực thể dữ liệu nghiệp vụ.

Về triển khai, ứng dụng cho phép tạo và mở đợt khảo sát, bổ sung ảnh mới, nhận dạng và hiệu chỉnh lý trình/ngày/làn, tạo tên dự kiến, lưu thông tin, xuất bản sao và tra cứu lịch sử. Báo cáo Excel hỗ trợ tổng hợp một đợt hoặc đối chiếu hai đợt cùng dự án. Cơ chế lưu bản chụp thông tin giúp giữ lại dữ liệu tại thời điểm xử lý và xuất, đồng thời phân biệt ảnh khảo sát với các bản sao kết quả.

Về kiểm chứng, 28 ca kiểm thử chức năng và hồi quy đạt trong lần kiểm tra ngày 11/11/2026. Hồ sơ OCR đã lưu cho thấy phiên bản sau cải tiến đạt 70/80 lý trình đúng ở bộ chính và 10/12 ở bộ bổ sung. Các số liệu này được sử dụng với giới hạn phiên bản và dữ liệu cụ thể; không coi là bảo đảm nhận dạng đúng trên mọi ảnh hoặc là phép đo mới của mã hiện tại.

Những hạn chế chính là độ chính xác còn phụ thuộc chất lượng ảnh, khả năng nhận dạng làn cần cải thiện, đường dẫn lưu có thể mất hiệu lực khi ảnh bị di chuyển và đối chiếu hiện mới dừng ở số lượng theo vị trí. Hệ thống cũng chưa có phân quyền, đồng bộ nhiều máy và bộ kiểm tra đầy đủ cho tên nhập thủ công. Các giới hạn này được phản ánh trong yêu cầu, thiết kế và đánh giá thay vì coi là chức năng đã hoàn thành.

Hướng phát triển trước mắt là xây dựng bộ ảnh kiểm tra đa dạng hơn, chạy lại phép đo OCR cho mỗi phiên bản, cải tiến nhận dạng làn và bổ sung kiểm tra dữ liệu đầu vào. Tiếp theo có thể hỗ trợ tìm lại tệp di chuyển, nhận biết ảnh trùng bằng mã băm, quản lý danh mục vị trí/góc chụp và bổ sung thống kê chất lượng dữ liệu. Nếu nhu cầu thực tế mở rộng nhiều người dùng, cần thiết kế lại cơ chế chia sẻ dữ liệu, xác thực, phân quyền và sao lưu có kiểm soát.

# TÀI LIỆU THAM KHẢO

Các tài liệu tiếng Việt

[1] Hướng dẫn viết báo cáo học phần Đồ án Khoa học máy tính. Tài liệu học phần do người thực hiện cung cấp, 5 trang, không ghi năm. Tệp: HƯỚNG DẪN ĐỒ ÁN KHMT.pdf.

[2] Hồ sơ mã nguồn và hướng dẫn sử dụng ChainageTag. Các tệp main.py, project_ui.py, project_store.py, ocr_engine.py, file_renamer.py, excel_report.py, adaptive_table.py và HUONG_DAN.md. Phiên bản trong thư mục đồ án được đối chiếu ngày 11/11/2026.

[3] Hồ sơ kiểm tra OCR của ChainageTag, ngày 16/10/2026. OCR_BENCHMARK.md; comparison_final.json; comparison_holdout.json; benchmark_ground_truth.json; holdout_labels.json. Tài liệu và dữ liệu thực nghiệm nội bộ của đề tài.

Các tài liệu từ Internet

[4] JaidedAI. EasyOCR – tài liệu dự án chính thức. https://github.com/JaidedAI/EasyOCR. Ngày truy cập: 11/11/2026.

[5] Python Software Foundation. tkinter — Python interface to Tcl/Tk. https://docs.python.org/3/library/tkinter.html. Ngày truy cập: 11/11/2026.

[6] Tom Schimansky. CustomTkinter Documentation Introduction. https://customtkinter.tomschimansky.com/documentation/. Ngày truy cập: 11/11/2026.

[7] SQLite. SQLite Foreign Key Support. https://sqlite.org/foreignkeys.html. Ngày truy cập: 11/11/2026.

[8] Python Software Foundation. sqlite3 — DB-API 2.0 interface for SQLite databases. https://docs.python.org/3/library/sqlite3.html. Ngày truy cập: 11/11/2026.

[9] Pillow. Pillow (PIL Fork) documentation. https://pillow.readthedocs.io/en/stable/. Ngày truy cập: 11/11/2026.

[10] openpyxl. A Python library to read/write Excel 2010 xlsx/xlsm files. https://openpyxl.readthedocs.io/en/stable/. Ngày truy cập: 11/11/2026.

# PHỤ LỤC A. LƯỢC ĐỒ CƠ SỞ DỮ LIỆU

Lược đồ được trích từ project_store.py. Đoạn mã bên dưới là tài liệu thiết kế, không thực thi trên cơ sở dữ liệu đang sử dụng.

```sql
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS projects (
id INTEGER PRIMARY KEY, name TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS surveys (
id INTEGER PRIMARY KEY, project_id INTEGER NOT NULL REFERENCES projects(id),
name TEXT NOT NULL, created_at TEXT NOT NULL, settings TEXT NOT NULL DEFAULT '{}',
UNIQUE(project_id, name));
CREATE TABLE IF NOT EXISTS images (
id INTEGER PRIMARY KEY, survey_id INTEGER NOT NULL REFERENCES surveys(id),
source_path TEXT NOT NULL, payload TEXT NOT NULL, updated_at TEXT NOT NULL,
UNIQUE(survey_id, source_path));
CREATE TABLE IF NOT EXISTS events (
id INTEGER PRIMARY KEY, image_id INTEGER NOT NULL REFERENCES images(id),
occurred_at TEXT NOT NULL, action TEXT NOT NULL, snapshot TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS exports (
id INTEGER PRIMARY KEY, survey_id INTEGER NOT NULL REFERENCES surveys(id),
created_at TEXT NOT NULL, destination TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS export_items (
id INTEGER PRIMARY KEY, export_id INTEGER NOT NULL REFERENCES exports(id),
image_id INTEGER NOT NULL REFERENCES images(id), snapshot TEXT NOT NULL,
requested_name TEXT NOT NULL, actual_path TEXT, status TEXT NOT NULL,
error TEXT, updated_at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS events_image ON events(image_id);
CREATE INDEX IF NOT EXISTS exports_survey ON exports(survey_id);
CREATE INDEX IF NOT EXISTS export_items_image ON export_items(image_id);
PRAGMA user_version = 1;
```

# PHỤ LỤC B. HƯỚNG DẪN SỬ DỤNG VÀ KIỂM CHỨNG

## B.1. Quy trình sử dụng

Bước 1. Chuẩn bị môi trường Python với các thư viện cần thiết và mô hình EasyOCR. Mở ứng dụng bằng run.bat hoặc bộ khởi động đã thiết lập.

Bước 2. Chọn Dự án / Đợt, tạo hoặc chọn dự án, tạo hoặc chọn đợt rồi mở đợt khảo sát.

Bước 3. Chọn thư mục ảnh nguồn và thực hiện quét. Các ảnh cùng đường dẫn đã ghi nhận trong đợt được giữ nguyên.

Bước 4. Kiểm tra từng dòng, mở ảnh nguồn khi cần; sửa lý trình, ngày, làn hoặc tên dự kiến. Chọn thành phần và thứ tự tên phù hợp.

Bước 5. Chọn thư mục đích, bấm Lưu ảnh đã đổi tên và xác nhận. Xem kết quả xuất, kiểm tra các dòng thất bại hoặc chưa xác nhận.

Bước 6. Mở Lịch sử để xem các lần xử lý/xuất; chọn Báo cáo Excel để lập báo cáo riêng hoặc đối chiếu với đợt khác cùng dự án.

Bước 7. Khi sao lưu, đóng ứng dụng rồi sao chép thư mục data cùng ảnh nguồn và ảnh đã xuất. Giữ hoặc kiểm tra lại đường dẫn khi phục hồi.

## B.2. Danh mục minh chứng và khả năng tái lập

Bảng B.1. Tệp minh chứng đi kèm

| Tệp | Nội dung |

| --- | --- |

| minh_chung/moi_truong_va_kiem_thu.json | Phiên bản môi trường và số ca kiểm thử của lần kiểm tra hiện tại. |

| minh_chung/ket_qua_kiem_thu.txt | Nhật ký tên từng phép kiểm thử và kết quả unittest. |

| minh_chung/01…07…png | Ảnh chụp ứng dụng và các trang Excel minh họa. |

| minh_chung/Bao_cao_Excel_minh_hoa.xlsx | Tệp báo cáo xuất bằng chương trình với dữ liệu minh họa riêng. |

| benchmark_results/comparison_final.json | Số liệu và kết quả từng ảnh của bộ 80 ảnh, nằm trong thư mục kiểm thử. |

| benchmark_results/comparison_holdout.json | Số liệu của 12 ảnh bổ sung, nằm trong thư mục kiểm thử. |

| bieu_do/*.png, *.svg | Sơ đồ phân tích và kiến trúc; SVG cho phép phóng to để đọc chi tiết. |

Mã SHA-256 giúp phân biệt phiên bản nguồn, không dùng để khẳng định hai lần đo có cùng điều kiện máy. Phiên bản sau cải tiến trong benchmark: 92f44315b39f30e4710d7ee8fb78870dda9fbbe5c973c2d6ec3882772c056fdd.

Phiên bản ocr_engine.py tại lần kiểm tra báo cáo: 6a9f5af76b267091f5af1ae3e2dbe35e3dd807addafdadd41d16d14dbeaa8d6c. Hai mã khác nhau; cần đo lại trên cùng bộ ảnh trước khi cập nhật kết luận về độ chính xác của phiên bản hiện tại.

## B.3. Đối chiếu với hướng dẫn học phần

Bảng B.2. Vị trí đáp ứng yêu cầu cấu trúc báo cáo

| Yêu cầu hướng dẫn | Vị trí trong báo cáo |

| --- | --- |

| Tổng quan: lý do, mục tiêu, nội dung, phạm vi, bố cục | Chương 1, các mục 1.1–1.5. |

| Khảo sát: nhiệm vụ, tổ chức, quy trình, hiện trạng, yêu cầu | Chương 2, các mục 2.1–2.5. |

| Lý thuyết, công nghệ và lý do chọn | Chương 3, các mục 3.1–3.6. |

| Phân tích hướng chức năng: BFD, DFD, ER, quan hệ, dữ liệu logic | Chương 4, hai phần 4.1 và 4.2. |

| Thiết kế tổng thể, giao diện, kiểm soát, tệp và môđun | Chương 5, các mục 5.1–5.3. |

| Giao diện và kết quả thực nghiệm | Chương 6, các mục 6.1–6.5. |

| Kết luận, hướng phát triển và nguồn tham khảo | Kết luận; Tài liệu tham khảo; Phụ lục A–B. |