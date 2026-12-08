BỘ GIÁO DỤC VÀ ĐÀO TẠO

TRƯỜNG ĐẠI HỌC MỎ - ĐỊA CHẤT

────────────────────

![Hình 1.1. ](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/5_image1.jpeg)

ĐỒ ÁN TỐT NGHIỆP

CHUYÊN NGÀNH: KHOA HỌC MÁY TÍNH

XÂY DỰNG ỨNG DỤNG TỰ ĐỘNG NHẬN DẠNG VÀ ĐẶT TÊN ẢNH HIỆN TRƯỜNG THI CÔNG CẦU ĐƯỜNG SỬ DỤNG KỸ THUẬT OCR

Sinh viên thực hiện: LƯƠNG XUÂN BÁCH

Mã sinh viên: 2221050484

Lớp: DCCTCT 67-07B

Giảng viên hướng dẫn: ThS. Đặng Văn Nam

HÀ NỘI, 2026



BỘ GIÁO DỤC VÀ ĐÀO TẠO

TRƯỜNG ĐẠI HỌC MỎ - ĐỊA CHẤT

────────────────────

![Hình 1.1. ](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/5_image1.jpeg)

ĐỒ ÁN TỐT NGHIỆP

CHUYÊN NGÀNH: KHOA HỌC MÁY TÍNH

XÂY DỰNG ỨNG DỤNG TỰ ĐỘNG NHẬN DẠNG VÀ ĐẶT TÊN ẢNH HIỆN TRƯỜNG THI CÔNG CẦU ĐƯỜNG SỬ DỤNG KỸ THUẬT OCR

Sinh viên thực hiện: LƯƠNG XUÂN BÁCH

Mã sinh viên: 2221050484

Lớp: DCCTCT 67-07B

Giảng viên hướng dẫn: ThS. Đặng Văn Nam

HÀ NỘI, 2026

# LỜI CẢM ƠN

Trong suốt quá trình học tập và thực hiện đồ án tốt nghiệp, em đã nhận được rất nhiều sự quan tâm, giúp đỡ và động viên quý báu từ các thầy cô, gia đình và bạn bè. Đây chính là nguồn động lực to lớn giúp em hoàn thành đồ án này.

Trước hết, em xin bày tỏ lòng biết ơn sâu sắc tới ThS. Đặng Văn Nam – giảng viên Bộ môn Khoa học máy tính ứng dụng, Trường Đại học Mỏ - Địa chất, người đã trực tiếp hướng dẫn, tận tình chỉ bảo và hỗ trợ em trong suốt quá trình thực hiện đồ án. Những ý kiến đóng góp quý báu và sự hướng dẫn tận tâm của thầy đã giúp em định hướng tốt hơn và hoàn thiện đề tài của mình.

Em cũng xin gửi lời cảm ơn chân thành tới quý thầy cô Trường Đại học Mỏ - Địa chất, đặc biệt là các thầy cô trong Bộ môn Khoa học máy tính ứng dụng đã truyền đạt cho em những kiến thức quý giá trong suốt quá trình học tập tại trường. Những kiến thức đó chính là nền tảng quan trọng giúp em có thể thực hiện và hoàn thành đồ án tốt nghiệp này.

Bên cạnh đó, em xin chân thành cảm ơn gia đình và bạn bè đã luôn bên cạnh, động viên, hỗ trợ và tạo điều kiện thuận lợi để em có thể yên tâm học tập và hoàn thành tốt nhiệm vụ học tập của mình.

Mặc dù đã rất cố gắng, nhưng do hạn chế về thời gian cũng như kinh nghiệm thực tế nên đồ án không thể tránh khỏi những thiếu sót. Em rất mong nhận được những ý kiến đóng góp quý báu từ quý thầy cô để đề tài được hoàn thiện hơn.

Em xin chân thành cảm ơn!

Hà Nội, năm 2026

Sinh viên: Lương Xuân Bách – 2221050484

# MỤC LỤC



# DANH MỤC HÌNH ẢNH



# DANH MỤC BẢNG BIỂU



# DANH MỤC TỪ VIẾT TẮT

Bảng 1.1. Các thuật ngữ sử dụng trong báo cáo

| Viết tắt | Tên đầy đủ / ý nghĩa |

| --- | --- |

| OCR | Optical Character Recognition – nhận dạng ký tự quang học |

| CSDL | Cơ sở dữ liệu |

| BFD | Business Function Diagram – biểu đồ phân cấp chức năng |

| DFD | Data Flow Diagram – biểu đồ luồng dữ liệu |

| ER | Entity–Relationship – mô hình thực thể liên kết |

| GUI | Graphical User Interface – giao diện đồ họa |

| CPU | Central Processing Unit – bộ xử lý trung tâm |

| GPU | Graphics Processing Unit – bộ xử lý đồ họa |

| EXIF | Exchangeable Image File Format – siêu dữ liệu ảnh |

| SQL | Structured Query Language – ngôn ngữ truy vấn có cấu trúc |

| JSON | JavaScript Object Notation – định dạng trao đổi dữ liệu |

| ROI | Region of Interest – vùng quan tâm |

| UTC | Coordinated Universal Time – giờ quốc tế phối hợp |

| PK / FK | Primary Key / Foreign Key – khóa chính / khóa ngoại |

| GT | Ground truth – nhãn đối chiếu được xác lập trước phép đo |

# CHƯƠNG 1. TỔNG QUAN VỀ ĐỀ TÀI

## 1.1. Lý do chọn đề tài

Trong công tác thi công và giám sát đường bộ, ảnh hiện trường là nguồn tư liệu hỗ trợ theo dõi tiến độ và đối chiếu hồ sơ. Ảnh cần được tổ chức theo vị trí lý trình, thời điểm và làn đường để người phụ trách có thể tìm lại khi cần. Khi mỗi đợt khảo sát có nhiều ảnh, việc quản lý bằng tên mặc định của thiết bị trở nên khó khăn; số lượng ảnh tiếp tục tăng khi cùng một đoạn tuyến được khảo sát ở nhiều thời điểm.

Tuy nhiên, thực tế cho thấy phần lớn ảnh hiện trường được lưu theo tên mặc định do thiết bị tự đặt, thường có dạng IMG_0001.jpg, DSC_0042.jpg hay một dãy số tự tăng tương tự. Những tên này hoàn toàn không mang thông tin về vị trí hay nội dung, khiến người dùng không thể biết ảnh đó chụp ở lý trình nào, ngày nào, hay thuộc làn đường nào chỉ bằng cách nhìn vào tên file. Hậu quả là khi cần tổng hợp hồ sơ hoặc tra cứu một đoạn tuyến cụ thể, người phụ trách phải mở từng ảnh để xem nội dung — một việc làm mất rất nhiều thời gian và rất dễ gây nhầm lẫn khi số lượng ảnh lớn.

Để khắc phục vấn đề trên, giải pháp phổ biến hiện nay tại các đơn vị thi công là đổi tên file thủ công theo quy ước nội bộ, chẳng hạn đặt tên theo dạng km45+500_28-07-2026_L1TT.jpg. Công việc này tuy đơn giản nhưng lại lặp đi lặp lại, chiếm nhiều thời gian của kỹ thuật viên, và tiềm ẩn nguy cơ sai sót cao — đặc biệt khi thực hiện vào cuối ngày với hàng trăm ảnh cùng lúc. Một ký tự sai trong lý trình hay nhầm làn đường có thể dẫn đến sai lệch trong hồ sơ nghiệm thu, ảnh hưởng trực tiếp đến tiến độ và chất lượng bàn giao công trình.

Nhiều ảnh trong bộ dữ liệu của đề tài chứa chữ phủ trên ảnh thể hiện lý trình, ngày chụp và làn đường. Ngoài ra, một số ảnh có ngày chụp trong siêu dữ liệu EXIF. Đây là cơ sở để áp dụng OCR trích xuất văn bản, kết hợp quy tắc chuẩn hóa và bước kiểm tra của người dùng trước khi tạo tên ảnh.

EasyOCR cung cấp khả năng nhận dạng văn bản từ ảnh và tích hợp vào chương trình Python [4]. Sau khi đã cài các thư viện và có tệp mô hình, quá trình nhận dạng có thể chạy cục bộ. Đề tài kết hợp kết quả đọc với kiểm tra định dạng, xác minh vùng ảnh và đối chiếu các lần đọc; trường hợp không đủ căn cứ được chuyển cho người sử dụng kiểm tra thay vì tự đoán một giá trị.

Từ những phân tích trên, em quyết định xây dựng ứng dụng ChainageTag — một công cụ desktop dành cho hệ điều hành Windows, giúp người dùng tải lên thư mục ảnh hiện trường, tự động nhận diện lý trình, ngày chụp và làn đường từ từng ảnh bằng OCR, sau đó cho phép xem lại, chỉnh sửa và lưu ảnh với tên mới theo đúng quy chuẩn. Ứng dụng được thiết kế để phù hợp với người dùng không có nền tảng kỹ thuật, với giao diện trực quan và quy trình thao tác đơn giản chỉ qua vài bước bấm nút.

Đề tài là cơ hội vận dụng kiến thức xử lý ảnh, nhận dạng văn bản, phân tích hệ thống và xây dựng phần mềm desktop vào một bài toán cụ thể. Sản phẩm được triển khai và kiểm tra trong môi trường phát triển của đồ án; khả năng áp dụng rộng hơn cần tiếp tục được đánh giá trên nhiều thiết bị và nguồn ảnh.

## 1.2. Mục tiêu của đề tài

Đề tài hướng đến việc xây dựng một ứng dụng desktop hoàn chỉnh có tên ChainageTag, phục vụ nhu cầu tổ chức và đặt tên ảnh hiện trường trong công tác giám sát thi công đường bộ. Cụ thể, đề tài đặt ra các mục tiêu sau:

MT01 – Tổ chức dữ liệu: quản lý dự án và đợt khảo sát, lưu kết quả và mở lại phiên làm việc.

MT02 – Nhận dạng và hiệu chỉnh: trích xuất lý trình, ngày và làn bằng OCR/EXIF; hiển thị thông tin cần kiểm tra và cho phép sửa trực tiếp.

MT03 – Xuất ảnh: tạo tên theo quy tắc lựa chọn, sao chép sang thư mục kết quả và giữ nguyên tệp nguồn.

MT04 – Truy vết: lưu lịch sử xử lý, bản chụp dữ liệu và kết quả từng lần xuất.

MT05 – Báo cáo: xuất Excel, tổng hợp dữ liệu và đối chiếu số lượng ảnh theo lý trình–làn giữa hai đợt cùng dự án. MT06 – Phân tích, thiết kế và đánh giá: hoàn thiện các mô hình chức năng/dữ liệu, thiết kế môđun và đánh giá bằng hồ sơ kiểm thử, thực nghiệm có căn cứ.

## 1.3. Nội dung nghiên cứu

Để đạt được các mục tiêu đề ra, đề tài tập trung nghiên cứu và thực hiện các nội dung sau:

1. Nghiên cứu công nghệ OCR phù hợp với bài toán Tìm hiểu, so sánh và lựa chọn thư viện OCR phù hợp (EasyOCR, Tesseract, PaddleOCR,...) để nhận dạng chữ overlay trên ảnh chụp hiện trường, có hỗ trợ tiếng Việt và hoạt động offline.

2. Phân tích đặc điểm ảnh đầu vào và xây dựng quy trình xử lý Phân tích cấu trúc chữ overlay thường gặp trên ảnh camera giám sát (vị trí, màu sắc, phông chữ), từ đó xây dựng quy trình tiền xử lý ảnh (cắt vùng, tăng tương phản,...) nhằm nâng cao tỉ lệ nhận dạng đúng.

3. Xây dựng cơ chế lọc và xác minh kết quả OCR Nghiên cứu và triển khai các phương pháp đánh giá độ tin cậy của kết quả đọc, bao gồm: ngưỡng confidence, phân tích độ sáng vùng ảnh, đối chiếu định dạng chuẩn (lý trình, ngày tháng, ký hiệu làn đường).

4. Thiết kế và lập trình ứng dụng desktop Xây dựng ứng dụng GUI trên Python (Tkinter/CustomTkinter) với các chức năng: nhập thư mục ảnh, hiển thị kết quả nhận dạng, cho phép chỉnh sửa thủ công, và thực hiện đổi tên hàng loạt.

5. Kiểm thử và đánh giá Thử nghiệm ứng dụng trên bộ ảnh thực tế, xây dựng bộ ground truth để đo tỉ lệ nhận đúng, phân tích các trường hợp lỗi và đề xuất hướng cải thiện.

## 1.4. Phạm vi nghiên cứu

Phạm vi không gian: Ứng dụng được xây dựng hướng đến các kỹ thuật viên, giám sát viên tại các đơn vị thi công và giám sát công trình đường bộ tại Việt Nam.

Phạm vi nội dung gồm nhận dạng ảnh JPG/JPEG/PNG, quản lý thông tin ảnh theo dự án và đợt, hiệu chỉnh kết quả, tạo tên, xuất bản sao, tra cứu lịch sử và lập báo cáo Excel. Hệ thống chạy cục bộ trên Windows, sử dụng SQLite để lưu thông tin; không bao gồm đồng bộ đám mây, tài khoản nhiều người dùng hoặc đánh giá chất lượng thi công từ nội dung ảnh.

## 1.5. Bố cục của đồ án

Báo cáo được trình bày thành 5 chương chính, cụ thể như sau:

Chương 1 – Tổng quan về đề tài: lý do lựa chọn, mục tiêu, nội dung nghiên cứu và phạm vi thực hiện.

Chương 2 – Cơ sở lý thuyết và công nghệ: kiến trúc desktop, OCR, Python, các thư viện và cơ sở lựa chọn công nghệ.

Chương 3 – Phân tích hệ thống: khảo sát nghiệp vụ, xác định yêu cầu, phân cấp chức năng, luồng dữ liệu và mô hình dữ liệu.

Chương 4 – Thiết kế hệ thống: thiết kế tổng thể, giao diện, kiểm soát, tệp dữ liệu và các môđun chương trình.

Chương 5 – Sản phẩm và kết quả thực nghiệm: môi trường triển khai, giao diện, quy trình sử dụng, kết quả kiểm thử và đánh giá OCR.

Cuối cùng là phần Kết luận và Tài liệu tham khảo nhằm tổng kết lại kết quả đạt được và liệt kê các nguồn tài liệu đã sử dụng.

Trong chương này, đề tài đã trình bày tổng quan về lý do lựa chọn, mục tiêu, nội dung nghiên cứu và phạm vi thực hiện của ứng dụng tự động nhận dạng và đặt tên ảnh hiện trường thi công cầu đường theo lý trình bằng kỹ thuật OCR. Đây là cơ sở quan trọng để triển khai các bước phân tích, thiết kế và xây dựng hệ thống trong các chương tiếp theo.

# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ

## 2.1. Tổng quan về app desktop

Desktop app là ứng dụng được thiết kế để cài đặt và chạy trực tiếp trên máy tính.

Desktop app có thể hoạt động mà không cần sử dụng internet.

Truy cập được các tài nguyên của máy tính như là CPU, RAM, ổ cứng.

Giao tiếp được với máy in, máy quét và camera.

Dữ liệu có thể được lưu cục bộ dưới dạng tệp hoặc cơ sở dữ liệu nhúng.

Có giao diện gồm cửa sổ, nút bấm.

## 2.2. Mô hình kiến trúc hệ thống

ChainageTag được xây dựng theo kiến trúc ứng dụng độc lập (standalone application). Các môđun giao diện, nghiệp vụ và truy cập dữ liệu được tổ chức trong cùng một chương trình chạy trên máy cá nhân [2].

Mô hình Standalone Application

Mã nguồn được chia thành ba nhóm trách nhiệm: giao diện người dùng, xử lý nghiệp vụ và truy cập tệp/cơ sở dữ liệu. Việc phân chia theo trách nhiệm giúp thay đổi cách nhận dạng hoặc xuất báo cáo mà không phải viết lại toàn bộ giao diện.

Luồng hoạt động:

Người dung chọn thư mục ảnh

Chương trình đọc và xử lý ảnh

Kết quả nhận dạng được chuyển về bảng thông tin ảnh để người sử dụng theo dõi.

Người dung tự kiểm tra và sửa

Chương trình sao chép ảnh sang thư mục kết quả theo tên đã kiểm tra; ảnh nguồn được giữ nguyên.

## 2.3. Ngôn ngữ Python – Ngôn ngữ lập trình chính

Python là ngôn ngữ lập trình được sử dụng để triển khai các môđun của ChainageTag. Cú pháp rõ ràng, thư viện phong phú và khả năng tích hợp giao diện, xử lý ảnh, OCR và SQLite giúp đề tài xây dựng toàn bộ quy trình trong cùng môi trường.

Trong đề tài, phiên bản môi trường được ghi cụ thể tại Chương 5 để phục vụ tái lập kết quả. Việc lựa chọn phiên bản cần tương thích đồng thời với PyTorch, EasyOCR và các thư viện giao diện.

Các tính năng chính của python:

Cú pháp đơn giản dễ học, gần gũi với ngôn ngữ tự nhiên. Giúp người học dễ học dễ viết và bảo trì

Ngôn ngữ thông dịch: Mã nguồn thường được thực thi thông qua trình thông dịch Python mà không cần bước biên dịch thủ công như C/C++

Chạy được đa nền tảng như Windows, macOS, Linux,…

Lập trình hướng đối tượng: hỗ trợ lớp, đối tượng, đa hình và đóng gói

Thư viện phong phú như NumPy, Pandas, Matplotlib, OpenCV, Pillow, PyTorch,…

Khả năng mở rộng và tích hợp với C/C++, API, cơ sở dữ liệu và các hệ thống khác.

Có mã nguồn mở và miễn phí bởi được phát triển bởi nhiều cộng đồng lớn, tài liệu phong phú

![Hình 2.1. Ngôn ngữ lập trình Python](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/193_image2.png)

## 2.4. EasyOCR (Easy Optical Character Recognition)

EasyOCR là một thư viện mã nguồn mở được phát triển bằng ngôn ngữ Python, sử dụng công nghệ nhận dạng ký tự quang học (OCR) kết hợp với Deep Learning (học sâu) để phát hiện và nhận dạng văn bản từ hình ảnh.

EasyOCR do JaidedAI phát triển, cung cấp mô hình phát hiện và nhận dạng văn bản cho nhiều ngôn ngữ [4]. Chương trình sử dụng thư viện để lấy văn bản cùng thông tin vùng chữ, sau đó áp dụng quy tắc nghiệp vụ riêng để trích xuất các trường cần thiết.

![Hình 2.2. Thư viện EasyOCR](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/199_image3.jpg)

Thư viện có khả năng nhận dạng văn bản từ ảnh chụp, tài liệu được quét, biển báo, nhãn sản phẩm và các hình ảnh chứa ký tự.

Các tính năng của OCR này:

Nhận dạng đa ngôn ngữ: lựa chọn danh sách ngôn ngữ phù hợp khi khởi tạo bộ đọc.

Phát hiện văn bản, Xác định tọa độ vùng chứa chữ

Nhận dạng ký tự Chuyển nội dung ảnh thành văn bản

Sử dụng các mô hình học sâu Deeplearning để nhận dạng

Có thể tăng tốc xử lý bằng GPU CUDA tương thích

Hoạt động được khi không có GPU

Tích hợp Python

Lý do chọn EasyOCR mà không sử dụng OCR khác:

Bản thảo ban đầu trình bày thử nghiệm lựa chọn OCR từ bộ dữ liệu sau làm sạch gồm 2.332 bản ghi và một mẫu 100 ảnh. Các hình dưới đây được giữ từ bản thảo; notebook SoSanhOCR.ipynb mô tả cách lấy mẫu theo nhóm làn với hạt giống ngẫu nhiên 42 [11]. Notebook hiện không lưu đầu ra các ô, vì vậy số liệu trên hình được trình bày như kết quả thử nghiệm ban đầu, tách biệt với bộ benchmark 80 ảnh và 12 ảnh có dữ liệu chi tiết tại Chương 5.

Hình được giữ từ bản báo cáo gốc của sinh viên.

![Hình 2.3. Chuẩn bị và làm sạch dữ liệu trong thử nghiệm lựa chọn OCR](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/212_image4.png)

Mẫu được lấy theo từng nhóm làn, với số lượng tối đa phụ thuộc số ảnh có trong từng nhóm. Sau khi lấy mẫu, thứ tự được xáo trộn bằng cùng hạt giống để có thể lặp lại cách chọn khi dùng cùng bộ dữ liệu.

Hình được giữ từ bản báo cáo gốc của sinh viên.

![Hình 2.4. Lấy mẫu ảnh theo nhóm làn trong notebook](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/215_image5.png)

Hai bộ nhận dạng được gọi trên cùng ảnh; đầu ra được đưa qua hàm trích xuất lý trình và ngày trước khi so sánh với nhãn chuẩn.

Hình được giữ từ bản báo cáo gốc của sinh viên.

![Hình 2.5. Đoạn chương trình chạy hai bộ nhận dạng trên cùng ảnh](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/217_image6.png)

Ví dụ trong hình cho thấy đầu ra văn bản thô của hai bộ nhận dạng khác nhau. Một trường hợp minh họa không đủ để suy ra chất lượng trên toàn bộ tập ảnh.

Kết quả EasyOCR trong ví dụ chứa thông tin thuận lợi hơn cho bước trích xuất lý trình.

Kết quả Tesseract trong ví dụ chưa trùng nhãn mong đợi với cấu hình đang sử dụng; điều này không đồng nghĩa thư viện không phù hợp với mọi loại ảnh.

Hình được giữ từ bản báo cáo gốc của sinh viên.

![Hình 2.6. Ví dụ kết quả đọc của EasyOCR và Tesseract trong bản thảo](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/222_image7.png)

Biểu đồ trong bản thảo tổng hợp tỷ lệ nhận đúng lý trình và ngày của mẫu đã thử nghiệm. Kết quả phụ thuộc bộ ảnh, bước tiền xử lý và cấu hình của từng bộ nhận dạng.

Hình được giữ từ bản báo cáo gốc của sinh viên.

![Hình 2.7. Biểu đồ so sánh hai bộ nhận dạng trên mẫu 100 ảnh trong bản thảo](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/224_image8.png)

EasyOCR được lựa chọn cho ChainageTag dựa trên khả năng tích hợp Python, đầu ra vùng chữ và kết quả thử nghiệm ban đầu phù hợp với ảnh của đề tài. Việc đánh giá các cải tiến trong quy trình xử lý được trình bày riêng ở Chương 5; không gộp các bộ dữ liệu khác nhau để tính một tỷ lệ chung.

## 2.5. PyTorch, TorchVision

PyTorch và Torchvision là hai thư viện thuộc hệ sinh thái học sâu (Deep Learning), được sử dụng rộng rãi trong lĩnh vực trí tuệ nhân tạo (AI), học máy (Machine Learning) và thị giác máy tính (Computer Vision).

![Hình 2.8. PyTorch và TorchVision](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/228_image9.jpg)

PyTorch là một framework học sâu mã nguồn mở, cung cấp các công cụ để xây dựng, huấn luyện và triển khai mô hình mạng nơ-ron nhân tạo

PyTorch hỗ trợ thực hiện các phép toán trên Tensor, tự động tính đạo hàm và tăng tốc tính toán bằng GPU tương thích.

Torchvision là thư viện thuộc hệ sinh thái PyTorch, được thiết kế nhằm hỗ trợ các bài toán liên quan đến hình ảnh và thị giác máy tính.

Torchvision cung cấp các công cụ xử lý và biến đổi ảnh, bộ dữ liệu mẫu cùng các mô hình thị giác máy tính được xây dựng sẵn.

Việc sử dụng PyTorch và Torchvision giúp hệ thống tận dụng các mô hình học sâu đã được xây dựng và huấn luyện sẵn, giảm nhu cầu phát triển thuật toán nhận dạng từ đầu. Đồng thời, hệ thống có thể thực hiện quá trình nhận dạng trên CPU hoặc GPU tương thích, tùy thuộc vào cấu hình phần cứng của máy tính.

## 2.6. Pillow – PIL

Pillow là một thư viện xử lý hình ảnh mã nguồn mở dành cho ngôn ngữ lập trình Python, được phát triển dựa trên thư viện Python Imaging Library (PIL). Thư viện cung cấp nhiều chức năng hỗ trợ đọc, chỉnh sửa, chuyển đổi và lưu trữ hình ảnh dưới các định dạng phổ biến như JPEG, PNG, BMP và TIFF.

Pillow cho phép thực hiện các thao tác xử lý ảnh cơ bản như cắt vùng ảnh, thay đổi kích thước, xoay ảnh, chuyển đổi chế độ màu và áp dụng các bộ lọc hình ảnh. Bên cạnh đó, thư viện còn hỗ trợ truy xuất siêu dữ liệu (metadata), đọc thông tin EXIF và điều chỉnh hướng hiển thị của ảnh dựa trên thông tin EXIF được lưu trong tệp.

Trong hệ thống ứng dụng Desktop xử lý ảnh, Pillow được sử dụng để hỗ trợ quá trình đọc, chuẩn hóa và xử lý hình ảnh đầu vào. Các chức năng như cắt vùng ảnh, chuyển ảnh sang thang xám và điều chỉnh hướng ảnh giúp chuẩn bị dữ liệu trước khi đưa vào các bước xử lý hoặc nhận dạng văn bản.

Ngoài ra, khả năng đọc siêu dữ liệu của Pillow giúp hệ thống khai thác các thông tin liên quan đến hình ảnh như kích thước, định dạng và thông tin EXIF khi có sẵn. Việc kết hợp Pillow với NumPy và EasyOCR tạo điều kiện xây dựng quy trình xử lý ảnh và trích xuất văn bản linh hoạt, phù hợp với yêu cầu của ứng dụng.

Nhờ cú pháp đơn giản, khả năng tích hợp tốt với Python và các chức năng xử lý hình ảnh đa dạng, Pillow là một thư viện hữu ích trong quá trình phát triển các công cụ xử lý ảnh trên nền tảng Desktop.

## 2.7. Thư viện NumPy

NumPy (Numerical Python) là một thư viện mã nguồn mở của ngôn ngữ lập trình Python, được phát triển nhằm hỗ trợ các phép tính toán số học, xử lý mảng đa chiều và các phép toán ma trận với hiệu suất cao. Thư viện cung cấp cấu trúc dữ liệu ndarray, cho phép lưu trữ và thao tác trên các tập dữ liệu số một cách hiệu quả.

![Hình 2.9. Thư viện NumPy](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/242_image10.png)

Một trong những đặc điểm nổi bật của NumPy là khả năng thực hiện các phép toán trực tiếp trên toàn bộ mảng dữ liệu mà không cần sử dụng nhiều vòng lặp thủ công. Bên cạnh đó, NumPy còn hỗ trợ các phép toán đại số tuyến tính, thống kê và biến đổi dữ liệu, góp phần nâng cao hiệu quả xử lý trong các ứng dụng tính toán khoa học và xử lý hình ảnh.

Trong lĩnh vực xử lý ảnh, NumPy được sử dụng để biểu diễn hình ảnh kỹ thuật số dưới dạng mảng nhiều chiều. Đối với ảnh xám, dữ liệu thường được biểu diễn bằng mảng hai chiều, trong khi ảnh màu RGB thường được biểu diễn bằng mảng ba chiều tương ứng với chiều cao, chiều rộng và các kênh màu. Thông qua cấu trúc này, chương trình có thể truy cập, phân tích và thay đổi giá trị của từng điểm ảnh.

Trong hệ thống ứng dụng Desktop xử lý ảnh, NumPy đóng vai trò hỗ trợ biểu diễn và xử lý dữ liệu hình ảnh, đồng thời tạo điều kiện trao đổi dữ liệu giữa các thư viện như Pillow, thư viện nhận dạng và EasyOCR. Việc sử dụng NumPy giúp hệ thống thực hiện các thao tác tính toán trên pixel, chuyển đổi dữ liệu và chuẩn bị hình ảnh cho quá trình nhận dạng văn bản.

Nhờ khả năng xử lý mảng hiệu quả, tính linh hoạt và khả năng tích hợp với nhiều thư viện Python, NumPy là một thành phần quan trọng trong quá trình xây dựng và phát triển các ứng dụng xử lý ảnh và thị giác máy tính.

## 2.8. CustomTkinter

Tkinter là thư viện giao diện đồ họa tiêu chuẩn của ngôn ngữ lập trình Python, được sử dụng để xây dựng các ứng dụng Desktop có khả năng tương tác trực tiếp với người dùng. Thư viện cung cấp các thành phần giao diện cơ bản như cửa sổ, nút bấm, nhãn, ô nhập liệu, bảng dữ liệu, menu và hộp thoại.

![Hình 2.10. Thư viện CustomTkinter](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/249_image11.png)

CustomTkinter là thư viện giao diện được phát triển dựa trên Tkinter, cung cấp các thành phần giao diện có thiết kế hiện đại, hỗ trợ tùy chỉnh màu sắc, kiểu dáng và chế độ hiển thị sáng hoặc tối. Việc sử dụng CustomTkinter giúp cải thiện tính trực quan và khả năng tương tác của ứng dụng.

Trong hệ thống ứng dụng Desktop xử lý ảnh, CustomTkinter và Tkinter được sử dụng để xây dựng tầng giao diện người dùng (Presentation Layer). Các thành phần giao diện cho phép người dùng lựa chọn hình ảnh hoặc thư mục đầu vào, thiết lập các tùy chọn xử lý, khởi chạy quá trình nhận dạng và theo dõi trạng thái thực hiện.

Trong mã nguồn thực tế, bảng kết quả sử dụng các hàng gồm nhãn và ô nhập CustomTkinter, kết hợp AdaptiveTable để điều chỉnh bố cục. Các cửa sổ lịch sử dùng bảng danh sách; hộp thoại chọn tệp và thông báo hỗ trợ tương tác với hệ điều hành. Nhờ vậy, người dùng có thể sửa dữ liệu ngay tại từng ảnh [2].

Việc kết hợp CustomTkinter và Tkinter giúp hệ thống xây dựng giao diện Desktop trực quan, dễ sử dụng và thuận tiện trong việc tích hợp với các thư viện xử lý ảnh như Pillow, NumPy và EasyOCR. Đồng thời, cách tổ chức này tạo điều kiện phân tách rõ ràng giữa tầng giao diện và các thành phần xử lý nghiệp vụ, góp phần nâng cao khả năng bảo trì và mở rộng ứng dụng.

## 2.9. SQLite

![Hình 2.11. SQLite](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/255_image12.jpg)

SQLite là hệ quản trị cơ sở dữ liệu nhúng được sử dụng trong ChainageTag qua môđun sqlite3. Chương trình lưu dữ liệu nghiệp vụ trong một tệp cục bộ, không cần triển khai máy chủ cơ sở dữ liệu riêng. Quyền truy cập trong phạm vi ứng dụng phụ thuộc tài khoản hệ điều hành và quyền đối với tệp [7], [8].

Việc lựa chọn SQLite phù hợp với phạm vi một người sử dụng trên máy cá nhân. Ảnh nguồn và ảnh xuất nằm ngoài cơ sở dữ liệu; SQLite lưu đường dẫn, thông tin trích xuất, thiết lập và lịch sử. Cách tổ chức này giúp mở lại một đợt mà không cần nhận dạng lại toàn bộ ảnh.

Các thay đổi có liên quan được đặt trong giao dịch để có thể hoàn tất hoặc hoàn tác cùng nhau. Thao tác sao chép tệp ảnh nằm ngoài giao dịch SQLite, vì vậy lịch sử xuất cần trạng thái riêng để phản ánh tình huống gián đoạn.

Khóa chính, khóa ngoại và ràng buộc duy nhất hỗ trợ bảo đảm tính nhất quán. Ứng dụng bật kiểm tra khóa ngoại trên mỗi kết nối bằng PRAGMA foreign_keys = ON [7].

Các bảng projects, surveys, images, events, exports và export_items biểu diễn dự án, đợt, ảnh và lịch sử. Thiết kế chi tiết được trình bày trong Chương 3 và Chương 4.

Lựa chọn cơ sở dữ liệu cần xét cách truy cập thực tế và khả năng sao lưu, không chỉ dung lượng tối đa mà phần mềm có thể hỗ trợ.

Tích hợp trong chương trình

Môđun sqlite3 cung cấp kết nối, truy vấn tham số hóa và quản lý giao dịch.

Các chỉ mục được tạo để hỗ trợ truy xuất lịch sử theo ảnh và theo đợt. Hiệu năng trên tập dữ liệu lớn vẫn cần được đo trong thử nghiệm mở rộng.

Các trường JSON giữ dữ liệu linh hoạt và bản chụp tại thời điểm xử lý.

Khi sao lưu cần sao chép tệp cơ sở dữ liệu cùng các thư mục ảnh liên quan.

Việc thay đổi vị trí ảnh có thể làm đường dẫn đã lưu mất hiệu lực; ứng dụng kiểm tra sự tồn tại của tệp khi lập báo cáo.

Trong phạm vi đồ án, môi trường triển khai và kiểm tra là Windows. Khả năng sử dụng trên hệ điều hành khác cần được kiểm chứng riêng.

## 2.10. openpyxl

![Hình 2.12. Thư viện openpyxl](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/276_image13.png)

openpyxl là thư viện Python hỗ trợ đọc và ghi tệp bảng tính Office Open XML [10]. Trong ChainageTag, thư viện được dùng để tạo báo cáo .xlsx từ dữ liệu SQLite và tình trạng tệp ảnh tại thời điểm xuất.

Đọc và ghi file Excel: Cho phép mở file có sẵn, sửa đổi dữ liệu hoặc tạo một file Excel hoàn toàn mới từ đầu.

Định dạng và tùy biến giao diện: Hỗ trợ thay đổi font chữ, màu sắc ô, kẻ khung (border), căn chỉnh, và trộn ô.

Tạo biểu đồ (Chart): Cho phép chèn các loại biểu đồ trực quan hóa dữ liệu từ bảng tính.

Quản lý siêu dữ liệu (Metadata): Đọc và chỉnh sửa thông tin thuộc tính của tài liệu như tác giả, tiêu đề, ngày tạo.

Việc tạo tệp Excel bằng openpyxl không yêu cầu khởi chạy Microsoft Excel.

Chương trình ghi trực tiếp các bảng dữ liệu và định dạng bằng openpyxl; pandas được sử dụng trong notebook nghiên cứu, không phải thành phần bắt buộc của quy trình xuất báo cáo hiện tại.

## 2.11. Cơ sở trích xuất thông tin và đánh giá kết quả

OCR chuyển vùng chữ trong ảnh thành văn bản, nhưng văn bản chưa phải dữ liệu nghiệp vụ hoàn chỉnh. ChainageTag cần nhận biết lý trình, ngày và mã làn, chuẩn hóa cách biểu diễn rồi kiểm tra tính nhất quán. Lỗi ở một ký tự của lý trình có thể chuyển ảnh sang vị trí khác trong báo cáo, vì vậy chất lượng bước trích xuất quan trọng không kém chất lượng nhận dạng chữ.

Lý trình dạng kmK+M được quy đổi về số mét bằng L = 1000 × K + M. Ví dụ km45+500 được quy đổi thành 45.500 m. Khóa đối chiếu dùng cặp (L, mã làn chuẩn hóa); ngày chụp là thông tin mô tả và không nằm trong khóa để có thể so sánh cùng vị trí giữa các đợt khác ngày.

Vùng quan tâm là phần ảnh có khả năng chứa chữ cần đọc. Cắt vùng phù hợp giúp giảm lượng nền không liên quan, nhưng cắt sai có thể bỏ mất ký tự. Các biến đổi độ sáng, tương phản hoặc kích thước chỉ hỗ trợ việc đọc; kết quả sau biến đổi vẫn phải được kiểm tra về định dạng và sự đồng thuận của các ứng viên.

Cần phân biệt độ tin cậy do bộ nhận dạng trả về với tỷ lệ đúng đo trên dữ liệu có nhãn. Điểm tin cậy cao không tự bảo đảm đúng lý trình. Khi có nhiều kết quả hợp lệ nhưng khác nhau, hướng xử lý thận trọng là để người sử dụng kiểm tra ảnh thay vì lựa chọn theo thứ tự xuất hiện.

Bảng 2.1. Các chỉ tiêu đánh giá sử dụng trong đề tài

| Chỉ tiêu | Cách tính và ý nghĩa |

| --- | --- |

| Tỷ lệ đúng lý trình | Số ảnh có lý trình trùng nhãn chuẩn / tổng số ảnh có nhãn lý trình. |

| Số kết quả sai được chấp nhận | Số ảnh có lý trình không rỗng nhưng khác nhãn chuẩn. |

| Số ảnh cần kiểm tra | Số ảnh chưa trả được lý trình; được tách khỏi nhóm sai được chấp nhận. |

| Tỷ lệ đúng đồng thời | Số ảnh đúng cả lý trình, ngày và làn / số ảnh có đủ ba nhãn. |

| Thời gian xử lý trung bình | Tổng thời gian quét / số ảnh; ghi riêng thời gian nạp mô hình. |

## 2.12. Kết luận lựa chọn công nghệ

Python được chọn làm ngôn ngữ chung để kết nối các thành phần. EasyOCR đảm nhiệm nhận dạng, Pillow và NumPy hỗ trợ thao tác ảnh, CustomTkinter/Tkinter đảm nhiệm tương tác, SQLite lưu thông tin và lịch sử, còn openpyxl tạo báo cáo. Các thành phần phối hợp trong kiến trúc desktop cục bộ phù hợp với phạm vi đề tài [2], [4]–[10].

Lựa chọn này tận dụng mô hình đã huấn luyện và các thư viện sẵn có, giúp tập trung vào xử lý nghiệp vụ ảnh hiện trường. Đổi lại, chất lượng kết quả phụ thuộc dữ liệu đầu vào và cấu hình, môi trường cần chuẩn bị mô hình trước khi sử dụng ngoại tuyến, còn người dùng vẫn phải kiểm tra các trường hợp không rõ. Các giới hạn đó được đưa vào phân tích yêu cầu và thiết kế kiểm soát ở các chương tiếp theo.

# CHƯƠNG 3. PHÂN TÍCH HỆ THỐNG

## 3.1. Khảo sát nghiệp vụ và yêu cầu hệ thống

Phần khảo sát được xây dựng từ bộ ảnh, quy trình mô tả trong hồ sơ đề tài và mã nguồn ứng dụng. Báo cáo chưa có biên bản phỏng vấn hoặc số liệu khảo sát tại một đơn vị thi công cụ thể; vì vậy các vai trò dưới đây mô tả trách nhiệm nghiệp vụ cần hỗ trợ, không khẳng định cơ cấu tổ chức của một doanh nghiệp đã được khảo sát.

Hệ thống được phân tích theo hướng chức năng, từ mô tả bài toán và quy tắc nghiệp vụ đến BFD, các DFD và mô hình dữ liệu. Các mã chức năng 1–5 và 1.1–5.4 là mã nghiệp vụ trên sơ đồ; chúng không thay đổi theo số chương của báo cáo. Các mô hình được đối chiếu với mã nguồn hiện hành [2].

## 3.1. Phân tích hệ thống về chức năng

### 3.1.1. Bài toán và phương pháp tiếp cận

ChainageTag có thể được xem là một hệ thống thông tin quy mô nhỏ hỗ trợ quản lý ảnh hiện trường: người sử dụng cung cấp dữ liệu, chương trình thực hiện các quy trình xử lý, dữ liệu được lưu trữ và kết quả được cung cấp dưới dạng ảnh đã đặt tên, lịch sử và báo cáo. Việc bổ sung cơ sở dữ liệu làm rõ khả năng lưu trữ lâu dài; các chức năng phối hợp qua dữ liệu nghiệp vụ được quản lý thống nhất.

Phân tích theo hướng chức năng vẫn phù hợp. Hệ thống được phân rã từ chức năng tổng quát thành các chức năng con, sau đó mô tả dữ liệu đi vào, đi ra và các kho dữ liệu mà từng chức năng sử dụng. Mô hình dữ liệu được xây dựng để phục vụ các chức năng đó. 

Bài toán đặt ra là giảm thao tác đặt tên ảnh thủ công, tổ chức ảnh theo dự án và đợt khảo sát, lưu dấu vết xử lý và hỗ trợ kiểm tra số lượng ảnh giữa các đợt. Đối chiếu theo lý trình và mã làn chỉ phát hiện chênh lệch số lượng hoặc file không còn tìm thấy; chưa đánh giá đủ góc chụp, chất lượng hay nội dung ảnh.

Bảng 3.6. Phạm vi và thành phần của bài toán

| Thành phần | Phạm vi thực hiện |

| --- | --- |

| Người sử dụng | Cán bộ/nhân viên xử lý ảnh hiện trường, trực tiếp tạo dự án, chọn đợt, quét ảnh, hiệu chỉnh và xuất kết quả. |

| Môi trường | Ứng dụng desktop Python; dữ liệu nghiệp vụ lưu trong SQLite; ảnh nguồn và ảnh kết quả lưu trong thư mục trên máy. |

| Đầu vào | Tên dự án, tên đợt, thư mục ảnh JPG/JPEG/PNG, thông tin hiệu chỉnh, thiết lập tên file và yêu cầu báo cáo. |

| Đầu ra | Kết quả OCR, tên dự kiến, bản sao ảnh theo tên mới, lịch sử xử lý/xuất và báo cáo .xlsx. |

| Giới hạn hiện tại | Chưa có tài khoản/phân quyền, đồng bộ nhiều máy, sửa/xóa dự án trên giao diện, phát hiện ảnh trùng nội dung hay quản lý danh mục góc chụp bắt buộc. |

### 3.1.2. Yêu cầu và quy tắc nghiệp vụ

Bảng 3.7. Quy tắc nghiệp vụ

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

### 3.1.3. Biểu đồ phân cấp chức năng

Biểu đồ phân cấp thể hiện quan hệ chức năng cha–con, không mô tả thứ tự thời gian hay luồng dữ liệu. Các số 1–5 tiếp tục được sử dụng làm mã tiến trình trong DFD.

![Hình 3.1. Biểu đồ phân cấp chức năng (BFD)](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/298_image14.png)

Bảng 3.8. Các nhóm chức năng chính và kết quả

| Chức năng | Kết quả chính |

| --- | --- |

| 1. Quản lý dự án và đợt | Danh mục và đợt đang làm việc |

| 2. Nhận dạng và cập nhật | Thông tin ảnh, tên dự kiến và sự kiện xử lý |

| 3. Xuất ảnh | Ảnh sao chép và lịch sử xuất |

| 4. Tra cứu lịch sử | Bảng lịch sử theo đợt |

| 5. Đối chiếu và báo cáo | Báo cáo Excel; chênh lệch số lượng |

Quy ước kho dữ liệu: D1–D6 là mã các nơi lưu dữ liệu trong DFD, không phải số thứ tự thao tác. Mã được dùng trong mô tả chức năng lá để chỉ nơi đọc hoặc ghi dữ liệu. D1–D5 là các kho dữ liệu nghiệp vụ trong SQLite; D6 chứa tệp ảnh trên máy.

Bảng 3.9. Giải thích các kho dữ liệu D1–D6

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

#### 3.1.3.1. Mô tả chức năng lá — Quản lý dự án và đợt khảo sát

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

#### 3.1.3.2. Mô tả chức năng lá — Nhận dạng và cập nhật thông tin ảnh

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

#### 3.1.3.3. Mô tả chức năng lá — Xuất ảnh theo tên mới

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

#### 3.1.3.4. Mô tả chức năng lá — Tra cứu lịch sử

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

#### 3.1.3.5. Mô tả chức năng lá — Đối chiếu và lập báo cáo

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

### 3.1.4. Biểu đồ luồng dữ liệu các mức

Quy ước trong chương: sơ đồ ngữ cảnh là sơ đồ toàn hệ thống (có tài liệu gọi là DFD mức 0); DFD mức 1 phân rã thành 5 tiến trình chính; DFD mức 2 phân rã từng tiến trình chính. Khi ghép vào báo cáo dùng quy ước mức khác, chỉ đổi tên mức một cách thống nhất, không thay đổi nội dung luồng.

Ký hiệu: hình chữ nhật là tác nhân ngoài; hình bo góc là tiến trình; hai đường ngang có cạnh trái là kho dữ liệu; mũi tên có hướng là luồng dữ liệu. Mỗi mũi tên ghi tên dữ liệu trực tiếp; luồng tổng hợp ở mức đỉnh có tên ngắn trên hình và nội dung đầy đủ trong bảng kèm theo. Trong chương, mức 1 tương ứng mức đỉnh và mức 2 tương ứng mức dưới đỉnh. DFD thể hiện dữ liệu, không phải lưu đồ điều kiện hay chuỗi thao tác trên giao diện.

D6 là kho tệp thuộc phạm vi tài nguyên mà ứng dụng sử dụng. Ảnh nguồn đã có trên máy trước khi chạy chương trình; tiếp nhận ảnh không có nghĩa là ứng dụng sao chép ảnh nguồn vào SQLite. Từ điển viết tắt làn trong abbreviations.json được coi là quy tắc cấu hình của OCR, không phải thực thể nghiệp vụ mới. File Excel là đầu ra giao cho người dùng, chưa phải một kho lịch sử báo cáo của hệ thống.

#### 3.1.4.1. Sơ đồ ngữ cảnh

OCR, SQLite và xuất Excel đều là thành phần bên trong; không vẽ chúng thành tác nhân ngoài.

![Hình 3.2. DFD ngữ cảnh](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/394_image15.png)

Bảng 3.10. Dữ liệu vào và ra ở sơ đồ ngữ cảnh

| Luồng | Nội dung |

| --- | --- |

| C1. Người sử dụng → Hệ thống | Tên dự án mới; Mã dự án và tên đợt mới; Mã dự án và mã đợt cần mở; Thư mục ảnh nguồn và yêu cầu quét; Thông tin hiệu chỉnh và tùy chọn tên file; Yêu cầu xuất, thư mục đích và xác nhận; Mã đợt và yêu cầu xem lịch sử; Đợt hiện tại, đợt tham chiếu tùy chọn và nơi lưu Excel |

| C2. Hệ thống → Người sử dụng | Kết quả tạo dự án; Kết quả tạo đợt; Thông tin đợt đang mở và bảng ảnh đã lưu; Thông báo tiếp nhận ảnh hoặc lỗi; Kết quả nhận dạng và tên ảnh dự kiến; Kết quả lưu thông tin; Thông báo điều kiện xuất chưa hợp lệ; Tổng kết xuất ảnh và thư mục kết quả; Bảng lịch sử xử lý và lịch sử xuất; Thông báo phạm vi báo cáo không hợp lệ; File báo cáo Excel và kết quả xuất báo cáo |

#### 3.1.4.2. DFD mức 1

Các tiến trình trao đổi dữ liệu qua các kho dùng chung. Mã đợt đang chọn là một phần ngữ cảnh của yêu cầu nghiệp vụ; không xem việc bấm nút hay đổi cửa sổ là một luồng dữ liệu độc lập.

Sơ đồ mức đỉnh được trình bày theo các nhóm tiến trình để giảm mật độ đường nối. Các phần cùng thuộc một mức phân rã; mã tác nhân và kho lặp lại vẫn chỉ cùng đối tượng. Bảng luồng kèm theo cung cấp đầy đủ tên và nội dung dữ liệu.

Các hình mức đỉnh là những phần của cùng một DFD; tác nhân và kho dữ liệu được lặp lại để dễ đọc.

![Hình 3.3. Biểu đồ luồng dữ liệu mức đỉnh – nhóm chức năng 1](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/398_image16.png)

Các hình mức đỉnh là những phần của cùng một DFD; tác nhân và kho dữ liệu được lặp lại để dễ đọc.

![Hình 3.4. Biểu đồ luồng dữ liệu mức đỉnh – nhóm chức năng 2](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/400_image17.png)

Các hình mức đỉnh là những phần của cùng một DFD; tác nhân và kho dữ liệu được lặp lại để dễ đọc.

![Hình 3.5. Biểu đồ luồng dữ liệu mức đỉnh – nhóm chức năng 3](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/402_image18.png)

Các hình mức đỉnh là những phần của cùng một DFD; tác nhân và kho dữ liệu được lặp lại để dễ đọc.

![Hình 3.6. Biểu đồ luồng dữ liệu mức đỉnh – nhóm chức năng 4](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/404_image19.png)

Các hình mức đỉnh là những phần của cùng một DFD; tác nhân và kho dữ liệu được lặp lại để dễ đọc.

![Hình 3.7. Biểu đồ luồng dữ liệu mức đỉnh – nhóm chức năng 5](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/406_image20.png)

Bảng 3.11. Các luồng dữ liệu – DFD mức 1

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

Bảng 3.12. Các luồng dữ liệu – DFD mức 1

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

#### 3.1.4.3. DFD mức 2 — chức năng 1: Quản lý dự án và đợt khảo sát

Các thao tác tạo dự án, tạo đợt và mở đợt là các yêu cầu độc lập. Khi mở đợt, hệ thống nạp lại cấu hình và ảnh đã lưu; chưa có chức năng sửa/xóa dự án, đợt trên giao diện.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 3.8. DFD mức 2 của chức năng 1](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/409_image21.png)

Bảng 3.13. Các luồng dữ liệu – DFD mức 2 — chức năng 1: Quản lý dự án và đợt khảo sát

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

#### 3.1.4.4. DFD mức 2 — chức năng 2: Nhận dạng và cập nhật thông tin ảnh

Ảnh đã ghi nhận theo đường dẫn trong đợt được bỏ qua khi quét bổ sung. OCR sinh dữ liệu ban đầu; người dùng có thể sửa nhiều lần. Sơ đồ biểu diễn phép biến đổi dữ liệu, không yêu cầu người dùng phải sửa rồi mới được lưu: kết quả OCR cũng được lưu ngay sau mỗi ảnh.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 3.9. DFD mức 2 của chức năng 2](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/412_image22.png)

Bảng 3.14. Các luồng dữ liệu – DFD mức 2 — chức năng 2: Nhận dạng và cập nhật thông tin ảnh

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

#### 3.1.4.5. DFD mức 2 — chức năng 3: Xuất ảnh theo tên mới

Trước khi sao chép, hệ thống lưu ảnh hiện hành và ghi chi tiết xuất với trạng thái Chưa xác nhận. Sau từng ảnh, trạng thái được cập nhật thành Thành công hoặc Thất bại. Nếu bị gián đoạn giữa sao chép và cập nhật, trạng thái chưa xác nhận vẫn có thể tồn tại.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 3.10. DFD mức 2 của chức năng 3](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/414_image23.png)

Bảng 3.15. Các luồng dữ liệu – DFD mức 2 — chức năng 3: Xuất ảnh theo tên mới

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

#### 3.1.4.6. DFD mức 2 — chức năng 4: Tra cứu lịch sử

Người dùng xem hai nhóm lịch sử của đợt đang mở: sự kiện ghi nhận/chỉnh sửa và các lần xuất ảnh. Giao diện hiện tại chưa có bộ lọc lịch sử theo khoảng ngày hay theo người dùng.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 3.11. DFD mức 2 của chức năng 4](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/416_image24.png)

Bảng 3.16. Các luồng dữ liệu – DFD mức 2 — chức năng 4: Tra cứu lịch sử

| Từ → Đến | Tên luồng dữ liệu |

| --- | --- |

| U → 4.1 | Mã đợt và yêu cầu xem lịch sử |

| 4.1 → 4.2 | Phạm vi tra cứu lịch sử |

| D4 → 4.2 | Sự kiện xử lý ảnh trong đợt |

| D5 → 4.2 | Các lần xuất và kết quả từng ảnh |

| 4.2 → 4.3 | Dữ liệu lịch sử theo đợt |

| 4.3 → U | Bảng lịch sử xử lý và lịch sử xuất |

#### 3.1.4.7. DFD mức 2 — chức năng 5: Đối chiếu và lập báo cáo

Nếu có tham chiếu, hai đợt phải khác nhau và cùng dự án. Không có tham chiếu thì vẫn tổng hợp và xuất báo cáo, chỉ bỏ phần đối chiếu. Kho D6 chỉ cung cấp tình trạng file tại thời điểm báo cáo; không đánh giá nội dung ảnh.

Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U và các kho cùng mã được vẽ lặp để giảm giao cắt; vẫn là cùng một tác nhân/kho.

![Hình 3.12. DFD mức 2 của chức năng 5](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/418_image25.png)

Bảng 3.17. Các luồng dữ liệu – DFD mức 2 — chức năng 5: Đối chiếu và lập báo cáo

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

#### 3.1.4.8. Kiểm tra cân bằng giữa các mức

Các luồng C1/C2 của sơ đồ ngữ cảnh là hợp của các luồng vào/ra người sử dụng ở mức 1. Với mỗi tiến trình mức 1, thay mã tiến trình con ở mức 2 bằng mã tiến trình cha sẽ thu được đúng các luồng qua ranh giới của tiến trình cha. Các luồng chỉ nối hai tiến trình con là nội bộ và không xuất hiện ở mức trên.

Bảng 3.18. Đối chiếu tiến trình cha và các tiến trình con

| Tiến trình cha | Các tiến trình con | Kho liên quan |

| --- | --- | --- |

| 1. Quản lý dự án và đợt khảo sát | 1.1, 1.2, 1.3 | D1, D2, D3 |

| 2. Nhận dạng và cập nhật thông tin ảnh | 2.1, 2.2, 2.3, 2.4 | D2, D3, D4, D6 |

| 3. Xuất ảnh theo tên mới | 3.1, 3.2, 3.3, 3.4 | D3, D5, D6 |

| 4. Tra cứu lịch sử | 4.1, 4.2, 4.3 | D4, D5 |

| 5. Đối chiếu và lập báo cáo | 5.1, 5.2, 5.3, 5.4 | D1, D2, D3, D4, D5, D6 |

### 3.1.5. Đặc tả ngắn chức năng đối chiếu

Khóa đối chiếu là (lý trình theo mét, mã làn). Ví dụ KM045 + 500 và km45+500 được chuẩn hóa về cùng lý trình 45.500 m; mã làn được bỏ khoảng trắng và chuyển chữ hoa. Các cách gọi làn khác nghĩa hoặc khác mã chưa được tự suy luận là tương đương. Ngày chụp và thứ tự thành phần trong tên file không thuộc khóa đối chiếu.

Bảng 3.19. Quy tắc tính số liệu đối chiếu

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

## 3.2. Phân tích hệ thống về dữ liệu

### 3.2.1. Xây dựng mô hình thực thể–liên kết

Từ các chức năng và kho dữ liệu, xác định 6 thực thể nghiệp vụ: Dự án, Đợt khảo sát, Ảnh khảo sát, Sự kiện xử lý, Lần xuất ảnh và Chi tiết xuất. Người sử dụng là tác nhân nghiệp vụ nhưng chưa phải thực thể được lưu, do ứng dụng hiện chưa quản lý tài khoản.

Bảng 3.20. Thực thể, thuộc tính và định danh

| Thực thể | Thuộc tính nghiệp vụ chính | Định danh |

| --- | --- | --- |

| Dự án | Tên dự án, thời điểm tạo | Mã dự án |

| Đợt khảo sát | Tên đợt, thời điểm tạo, thiết lập làm việc | Mã đợt |

| Ảnh khảo sát | Tên gốc, đường dẫn, lý trình, ngày chụp, làn, tên dự kiến, kết quả OCR | Mã ảnh |

| Sự kiện xử lý | Thời điểm, thao tác, thông tin ảnh tại thời điểm thao tác | Mã sự kiện |

| Lần xuất ảnh | Thời điểm, thư mục kết quả | Mã lần xuất |

| Chi tiết xuất | Tên yêu cầu, đường dẫn thực tế, kết quả, lỗi, thông tin ảnh tại lúc xuất | Mã chi tiết xuất |

Bội số 1 ở phía cha và 0..N ở phía con: một cha có thể có nhiều con; mỗi con thuộc đúng một cha. Thuộc tính trong hình là thuộc tính nghiệp vụ, chưa khẳng định mỗi thuộc tính là một cột SQLite.

![Hình 3.13. Mô hình thực thể–liên kết (ER)](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/anh_ban_goc/420_image26.png)

Bảng 3.21. Bội số các liên kết thực thể

| Liên kết | Bội số và ý nghĩa |

| --- | --- |

| Dự án — Đợt khảo sát | 1 : 0..N. Mỗi đợt thuộc đúng một dự án; dự án mới có thể chưa có đợt. |

| Đợt khảo sát — Ảnh khảo sát | 1 : 0..N. Mỗi ảnh thuộc đúng một đợt; cùng file nguồn có thể được ghi nhận ở các đợt khác nhau bằng các mã ảnh khác nhau. |

| Ảnh khảo sát — Sự kiện xử lý | 1 : 0..N theo ràng buộc lưu trữ. Luồng ứng dụng thông thường tạo một sự kiện khi ghi nhận ảnh lần đầu. |

| Đợt khảo sát — Lần xuất ảnh | 1 : 0..N. Một đợt có thể được xuất nhiều lần. |

| Lần xuất ảnh — Chi tiết xuất | 1 : 0..N theo cơ sở dữ liệu. Trên giao diện, một lần xuất hợp lệ có ít nhất một ảnh; điều này chưa được ép bằng ràng buộc SQL. |

| Ảnh khảo sát — Chi tiết xuất | 1 : 0..N. Một ảnh có thể xuất nhiều lần; mỗi chi tiết xuất chỉ ghi một ảnh. |

Quan hệ nhiều–nhiều giữa Lần xuất ảnh và Ảnh khảo sát được biểu diễn bằng thực thể Chi tiết xuất. Bản triển khai dùng mã chi tiết riêng; chưa đặt UNIQUE(export_id, image_id), vì vậy không coi cặp này là khóa ứng viên đã được đảm bảo bởi SQLite. Làn và lý trình hiện là thuộc tính của ảnh, chưa có danh mục tuyến/làn riêng.

### 3.2.2. Xây dựng mô hình quan hệ

Quy tắc chuyển đổi: mỗi thực thể thành một quan hệ; định danh thành khóa chính; phía nhiều mang khóa ngoại đến phía một. Chi tiết xuất chứa khóa ngoại đến cả lần xuất và ảnh. Báo cáo Excel, kết quả so sánh và trạng thái file còn tồn tại là dữ liệu suy dẫn, không tạo thêm quan hệ lưu trữ trong phiên bản hiện tại.

PROJECTS(id [PK], name, created_at)

SURVEYS(id [PK], project_id [FK], name, created_at, settings)

IMAGES(id [PK], survey_id [FK], source_path, payload, updated_at)

EVENTS(id [PK], image_id [FK], occurred_at, action, snapshot)

EXPORTS(id [PK], survey_id [FK], created_at, destination)

EXPORT_ITEMS(id [PK], export_id [FK], image_id [FK], snapshot, requested_name, actual_path, status, error, updated_at)

PK: khóa chính; FK: khóa ngoại. Mũi tên đi từ quan hệ chứa khóa ngoại đến quan hệ được tham chiếu.

![Hình 3.14. Mô hình quan hệ theo lược đồ SQLite hiện tại](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/bieu_do/10_mo_hinh_quan_he.png)

Bảng 3.22. Ánh xạ khóa ngoại trong mô hình quan hệ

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

### 3.2.3. Xây dựng cơ sở dữ liệu logic

Cơ sở dữ liệu logic xác định các quan hệ, thuộc tính, kiểu dữ liệu, khóa và ràng buộc. Phần dưới sử dụng tên cột thực tế để có thể kiểm tra với chương trình. SQLite lưu dữ liệu tại data/chainagetag.sqlite3. Nội dung file ảnh nằm ngoài SQLite; cơ sở dữ liệu lưu đường dẫn và thông tin mô tả.

#### 3.2.3.1. Quan hệ projects

Bảng 3.23. Đặc tả thuộc tính – Quan hệ projects

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã dự án |

| name | TEXT | NOT NULL | Tên dự án; có thể trùng giữa các mã dự án |

| created_at | TEXT | NOT NULL | Thời điểm tạo (UTC) |

#### 3.2.3.2. Quan hệ surveys

Bảng 3.24. Đặc tả thuộc tính – Quan hệ surveys

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã đợt |

| project_id | INTEGER | NOT NULL; FK → projects.id | Dự án sở hữu |

| name | TEXT | NOT NULL | Tên đợt trong dự án |

| created_at | TEXT | NOT NULL | Thời điểm tạo (UTC) |

| settings | TEXT | NOT NULL; DEFAULT '{}' | Chuỗi JSON thiết lập làm việc; mặc định {} |

Ràng buộc bổ sung: UNIQUE(project_id, name). Tên đợt được kiểm tra không rỗng ở ứng dụng; SQL chỉ quy định NOT NULL và duy nhất trong dự án.

#### 3.2.3.3. Quan hệ images

Bảng 3.25. Đặc tả thuộc tính – Quan hệ images

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã ảnh trong cơ sở dữ liệu |

| survey_id | INTEGER | NOT NULL; FK → surveys.id | Đợt sở hữu |

| source_path | TEXT | NOT NULL | Đường dẫn tuyệt đối được chuẩn hóa bằng normcase/abspath |

| payload | TEXT | NOT NULL | Chuỗi JSON thông tin ảnh hiện hành |

| updated_at | TEXT | NOT NULL | Thời điểm lưu thay đổi gần nhất (UTC) |

Ràng buộc bổ sung: UNIQUE(survey_id, source_path). Đây là chống ghi nhận lặp theo đường dẫn, không phải so sánh nội dung hoặc mã băm của file.

#### 3.2.3.4. Quan hệ events

Bảng 3.26. Đặc tả thuộc tính – Quan hệ events

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã sự kiện |

| image_id | INTEGER | NOT NULL; FK → images.id | Ảnh được ghi nhận/chỉnh sửa |

| occurred_at | TEXT | NOT NULL | Thời điểm sự kiện (UTC) |

| action | TEXT | NOT NULL | Tên thao tác |

| snapshot | TEXT | NOT NULL | Chuỗi JSON bản chụp thông tin ảnh ở thời điểm sự kiện |

#### 3.2.3.5. Quan hệ exports

Bảng 3.27. Đặc tả thuộc tính – Quan hệ exports

| Thuộc tính | Kiểu | Ràng buộc | Ý nghĩa |

| --- | --- | --- | --- |

| id | INTEGER | PK, tự sinh khi bỏ qua id | Mã lần xuất ảnh |

| survey_id | INTEGER | NOT NULL; FK → surveys.id | Đợt được xuất |

| created_at | TEXT | NOT NULL | Thời điểm bắt đầu lần xuất (UTC) |

| destination | TEXT | NOT NULL | Thư mục đích |

#### 3.2.3.6. Quan hệ export_items

Bảng 3.28. Đặc tả thuộc tính – Quan hệ export_items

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

#### 3.2.3.7. Ánh xạ thuộc tính nghiệp vụ vào JSON

Bảng 3.29. Ánh xạ dữ liệu nghiệp vụ vào JSON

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

#### 3.2.3.8. Ràng buộc toàn vẹn và trách nhiệm kiểm tra

Bảng 3.30. Cơ chế bảo đảm ràng buộc dữ liệu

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

### 3.2.4. Liên hệ giữa chức năng và dữ liệu

Bảng 3.31. Quan hệ giữa chức năng và dữ liệu

| Chức năng | Đọc | Ghi/cập nhật |

| --- | --- | --- |

| 1. Quản lý dự án/đợt | projects, surveys, images khi mở đợt | projects, surveys |

| 2. Nhận dạng/cập nhật ảnh | surveys, images, ảnh nguồn | images, events, surveys.settings |

| 3. Xuất ảnh | images, ảnh nguồn, thư mục đích | exports, export_items, bản sao ảnh |

| 4. Tra cứu lịch sử | events, exports, export_items; liên kết ảnh để xác định đợt | Không ghi dữ liệu lịch sử chỉ vì xem |

| 5. Đối chiếu/báo cáo | projects, surveys, images, events, exports, export_items, tình trạng file | File Excel; không có bảng lưu riêng kết quả so sánh |

# CHƯƠNG 4. THIẾT KẾ HỆ THỐNG

Thiết kế được thực hiện theo hướng chức năng đã chọn ở Chương 3. Trọng tâm là tổ chức môđun, xác định dữ liệu trao đổi, thiết kế giao diện và kiểm soát các tình huống lỗi. Các tên tệp, hàm và cấu trúc dữ liệu trong chương tương ứng với phiên bản mã nguồn hiện hành [2].

## 4.1. Thiết kế hệ thống

### 4.1.1. Thiết kế tổng thể

Hệ thống được triển khai như một ứng dụng desktop trên máy người sử dụng. Giao diện nhận yêu cầu và điều phối các môđun xử lý OCR, lưu trữ, thao tác tệp và xuất báo cáo. Cơ sở dữ liệu SQLite lưu thông tin nghiệp vụ; ảnh nguồn và ảnh kết quả nằm trong các thư mục trên máy. Thiết kế không có máy chủ web hoặc dịch vụ mạng riêng.

Mũi tên biểu diễn quan hệ gọi hoặc sử dụng thành phần; đây là sơ đồ kiến trúc, không phải DFD.

![Hình 4.1. Kiến trúc môđun của ứng dụng ChainageTag](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/bieu_do/11_kien_truc_he_thong.png)

main.py chịu trách nhiệm bố trí màn hình và điều phối luồng quét, hiệu chỉnh, tạo tên và xuất ảnh. project_ui.py đóng gói các thao tác dự án, đợt, tự lưu, lịch sử và hộp thoại báo cáo. ocr_engine.py cung cấp kết quả nhận dạng độc lập với cách trình bày. project_store.py tập trung truy vấn và giao dịch SQLite để các phần khác không phải tự quản lý câu lệnh lưu trữ.

Luồng OCR được tách khỏi luồng giao diện bằng threading.Thread. Kết quả từng ảnh được chuyển về giao diện qua cơ chế after để thêm dòng và lưu thông tin. Trạng thái processing dùng để hạn chế các thao tác có thể làm thay đổi đợt trong khi đang quét. Mô hình OCR được nạp khi cần và sử dụng lại; OCRSession được tạo cho từng phiên quét.

### 4.1.2. Thiết kế giao diện

Giao diện chính có thanh quản lý dự án/đợt ở trên, vùng thiết lập ở bên trái và bảng kết quả ở bên phải. Người sử dụng có thể nhìn đồng thời tên ảnh gốc, lý trình, ngày, làn, tên dự kiến và trạng thái. Tên tệp nguồn có thể được chọn để mở ảnh bằng ứng dụng mặc định của hệ điều hành, phục vụ đối chiếu khi cần.

Bảng 4.1. Đặc tả các màn hình

| Màn hình | Dữ liệu và điều khiển chính | Kết quả thao tác |

| --- | --- | --- |

| Giao diện chính | Thư mục nguồn/đích, thành phần tên, thứ tự tên, bảng ảnh và tiến độ. | Quét bổ sung, sửa thông tin, tạo tên và xuất ảnh. |

| Dự án và đợt khảo sát | Danh sách dự án, danh sách đợt, các nút tạo và mở. | Chọn phạm vi làm việc, tải thông tin và thiết lập đã lưu. |

| Nhập tên dự án/đợt | Ô nhập tên và nút xác nhận/hủy. | Tạo bản ghi khi tên đáp ứng các kiểm tra. |

| Lịch sử | Hai thẻ lịch sử xuất và lịch sử xử lý; bảng có thanh cuộn. | Xem dữ liệu tại thời điểm sự kiện và kết quả từng lần xuất. |

| Báo cáo Excel | Đợt tham chiếu tùy chọn, nút Xuất Excel và nơi lưu. | Tạo báo cáo cho đợt hiện tại, thêm đối chiếu khi có tham chiếu. |

Quy tắc tương tác: phải có đợt đang mở trước khi tiếp nhận ảnh; nút quét chỉ sử dụng khi có thư mục nguồn; các thao tác chuyển đợt, lịch sử, báo cáo và xuất yêu cầu hoàn tất quét đang chạy. Trước khi chuyển ngữ cảnh, hệ thống lưu thông tin hiện hành. Việc thay đổi thành phần hoặc thứ tự tên sẽ tính lại tên tự động từ dữ liệu trên bảng.

Trạng thái Có kết quả hoặc Kiểm tra phản ánh kết quả nhận dạng ban đầu, không phải một quy trình duyệt chính thức. Người sử dụng cần xem nội dung ảnh và các trường dữ liệu trước khi xuất. Các trường nhập thủ công hiện chưa có bộ kiểm tra nghiệp vụ đầy đủ cho mọi trường hợp; đây là điểm cần tăng cường khi hoàn thiện sản phẩm.

### 4.1.3. Thiết kế kiểm soát

Bảng 4.2. Cơ chế kiểm soát đầu vào và phạm vi thao tác

| Tình huống | Cơ chế hiện có | Phản hồi |

| --- | --- | --- |

| Tên dự án/đợt để trống | Loại khoảng trắng hai đầu rồi kiểm tra nội dung. | Từ chối tạo và hiển thị lỗi. |

| Tên đợt trùng trong một dự án | Ràng buộc UNIQUE(project_id, name). | Không chèn bản ghi trùng; báo lỗi. |

| Đường dẫn ảnh đã có trong đợt | Lọc trước quét và UNIQUE(survey_id, source_path). | Giữ ảnh đã lưu, chỉ nhận ảnh mới. |

| Chưa chọn đợt hoặc đang quét | Kiểm tra _require_survey và _idle_required. | Yêu cầu chọn đợt hoặc chờ quét hoàn tất. |

| Xuất ảnh chưa đủ thông tin | Yêu cầu thư mục đích; chọn các dòng có tên không rỗng và xác nhận. | Thông báo điều kiện chưa đáp ứng hoặc danh sách cần xuất. |

| So sánh sai phạm vi | Hai đợt khác nhau và cùng project_id. | Từ chối đối chiếu không hợp lệ. |

Bảng 4.3. Cơ chế kiểm soát dữ liệu và lỗi xử lý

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

## 4.2. Thiết kế các tệp dữ liệu

### 4.2.1. Môi trường phát triển và hệ quản trị dữ liệu

Môi trường phát triển là Python trên Windows. Hệ quản trị được lựa chọn là SQLite, truy cập bằng sqlite3. Mỗi kết nối kích hoạt PRAGMA foreign_keys = ON; cấu trúc được tạo bằng các lệnh CREATE TABLE IF NOT EXISTS. Trường user_version được dùng để kiểm tra phiên bản lược đồ, tránh mở bằng ứng dụng cũ khi cơ sở dữ liệu mang phiên bản mới hơn.

Bảng 4.4. Tệp dữ liệu, cấu hình và sản phẩm đầu ra

| Tệp hoặc thư mục | Nội dung | Cách sử dụng |

| --- | --- | --- |

| data/chainagetag.sqlite3 | Sáu bảng projects, surveys, images, events, exports, export_items. | Tạo tự động khi ứng dụng khởi tạo lưu trữ. |

| abbreviations.json | Từ điển viết tắt và quy tắc hỗ trợ mã làn. | Đọc khi ứng dụng khởi động; không phải bảng nghiệp vụ. |

| Thư mục ảnh nguồn | Ảnh JPG/JPEG/PNG do người dùng cung cấp. | Đọc để nhận dạng và sao chép; giữ nguyên tệp nguồn. |

| Thư mục ảnh kết quả | Bản sao theo tên đã chọn hoặc tên có hậu tố tránh trùng. | Tạo khi xuất; lưu đường dẫn thực tế vào lịch sử. |

| Tệp báo cáo .xlsx | Thống kê, chi tiết, lịch sử và đối chiếu tùy chọn. | Tạo khi yêu cầu, không lưu thành bảng báo cáo trong SQLite. |

| Tệp mô hình EasyOCR | Trọng số mô hình nhận dạng đã tải. | Do thư viện quản lý; lần sử dụng đầu cần có mô hình để nạp. |

### 4.2.2. Thiết kế lưu trữ vật lý

Mỗi quan hệ có khóa id kiểu INTEGER PRIMARY KEY. Hai ràng buộc duy nhất kiểm soát tên đợt trong dự án và đường dẫn ảnh trong đợt. Ba chỉ mục events_image, exports_survey và export_items_image phục vụ truy xuất lịch sử theo ảnh hoặc theo đợt. Lược đồ SQL đầy đủ được đưa ở Phụ lục A; bảng thuộc tính, kiểu và ràng buộc đã được đặc tả trong mục 3.2.

Các trường settings, payload và snapshot lưu chuỗi JSON. Cách lưu này giữ được cấu trúc dữ liệu giao diện và bản chụp lịch sử mà không cần tạo một cột cho mỗi giá trị phụ trợ. Đổi lại, truy vấn theo lý trình, ngày, làn và kiểm tra miền giá trị chủ yếu do mã Python đảm nhiệm; thiết kế chưa đưa toàn bộ thuộc tính nghiệp vụ thành cột độc lập.

Thời điểm tạo, xử lý và xuất được lưu dạng văn bản ISO 8601 theo UTC. Ngày chụp là thông tin nghiệp vụ riêng trong payload. Khi hiển thị lịch sử trên giao diện, thời gian giữ UTC; khi lập báo cáo Excel, chương trình chuyển sang giờ Việt Nam. Phân biệt hai loại thời gian giúp tránh nhầm ngày chụp với thời điểm người sử dụng sửa hoặc xuất ảnh.

### 4.2.3. Giao dịch và khôi phục trạng thái

Hàm save_images so sánh dữ liệu mới với payload cũ để quyết định thêm ảnh hoặc cập nhật ảnh. Khi có thay đổi, sự kiện tương ứng được tạo trong cùng giao dịch. Hàm begin_export tạo bản ghi lần xuất và chi tiết ban đầu trước khi tác động lên tệp; hàm finish_item ghi nhận kết quả từng ảnh. Chương trình mở lại đợt bằng dữ liệu đã lưu, không cần nhận dạng lại toàn bộ ảnh.

Nếu một lần quét bị gián đoạn, những ảnh đã hoàn thành và lưu thành công vẫn có thể được mở lại. Nếu một lần xuất bị gián đoạn, người sử dụng kiểm tra các mục chưa xác nhận và thư mục đích trước khi xuất lại. Đây là cơ chế phục hồi dựa trên dữ liệu đã ghi, chưa phải cơ chế tự động tiếp tục tác vụ từ điểm dừng.

## 4.3. Thiết kế chương trình

### 4.3.1. Đặc tả và đóng gói môđun

Bảng 4.5. Trách nhiệm và giao tiếp các môđun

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

### 4.3.2. Thiết kế xử lý tiếp nhận và nhận dạng ảnh

Bảng 4.6. Đặc tả quy trình quét bổ sung

| Bước | Xử lý |

| --- | --- |

| 1 | Kiểm tra đợt, lưu dữ liệu hiện hành và kiểm tra thư mục ảnh. |

| 2 | Liệt kê tệp ảnh hỗ trợ; chuẩn hóa đường dẫn để lọc các ảnh đã ghi nhận trong đợt. |

| 3 | Tạo OCRSession và luồng làm việc; cập nhật trạng thái đang quét. |

| 4 | Với từng ảnh, gọi extract_all để lấy lý trình, ngày, làn, văn bản OCR và thông tin kiểm tra. |

| 5 | Chuyển dữ liệu về giao diện qua after; thêm dòng, tạo tên dự kiến và lưu kết quả ảnh. |

| 6 | Cập nhật tiến độ, kết thúc quét và cho phép các thao tác tiếp theo. |

Hàm extract_all trả một cấu trúc dữ liệu thống nhất, kể cả khi không nhận dạng được hoặc gặp lỗi đọc ảnh. Các trường error, review_reason và chainage_candidates hỗ trợ phân biệt lỗi thực thi với tình huống thông tin chưa rõ. Trong thiết kế giao diện hiện tại, người sử dụng cần kiểm tra các dòng cảnh báo; dữ liệu này không phải xác nhận tự động về độ đúng của từng trường.

### 4.3.3. Thiết kế tạo tên và lưu thông tin

Tên tự động được ghép từ lý trình, ngày và làn theo một trong sáu thứ tự lựa chọn. Lý trình là thành phần bắt buộc; ngày và làn có thể bỏ qua. Dấu gạch dưới phân cách các thành phần có giá trị và phần mở rộng của ảnh được giữ lại. Ví dụ với thứ tự lý trình–ngày–làn, dữ liệu km45+500, 10-11-2026, L1TT tạo tên km45+500_10-11-2026_L1TT.jpg.

Người sử dụng có thể sửa trực tiếp tên dự kiến, vì vậy không coi mọi tên trên bảng đều đã vượt qua bộ kiểm tra định dạng chặt chẽ. Hàm tạo tên trên giao diện hiện chủ yếu chuẩn hóa tiền tố và ghép chuỗi. Khi thay đổi thiết lập định dạng, chương trình tính lại tên tự động; người dùng nên kiểm tra lại các tên đã sửa thủ công trước khi xuất.

Cơ chế tự lưu hủy lịch gọi trước và đặt lịch mới sau khoảng 700 ms khi có chỉnh sửa. Khi đang tải đợt, cờ _loading_project ngăn phát sinh lưu ngoài ý muốn. Hàm _serialize_row chỉ lấy dữ liệu nghiệp vụ cần lưu, không ghi các đối tượng giao diện như StringVar vào JSON.

### 4.3.4. Thiết kế xuất ảnh và ghi lịch sử

Bảng 4.7. Đặc tả quy trình xuất ảnh

| Bước | Xử lý và trạng thái |

| --- | --- |

| 1 | Kiểm tra trạng thái ứng dụng, lưu dữ liệu và lấy các dòng có tên dự kiến không rỗng. |

| 2 | Nhận xác nhận về số lượng và thư mục đích. |

| 3 | begin_export kiểm tra phạm vi ảnh và ghi lần xuất, snapshot, tên yêu cầu, trạng thái Chưa xác nhận. |

| 4 | copy_to_folder tạo bản sao; chọn hậu tố khi tên đích đã có. |

| 5 | finish_item ghi Thành công và đường dẫn thực tế, hoặc Thất bại và lỗi. |

| 6 | Tổng hợp kết quả; nếu cập nhật lịch sử thất bại thì dừng để kiểm tra thay vì tiếp tục báo hoàn tất. |

### 4.3.5. Thiết kế đối chiếu và báo cáo

Hàm inventory đọc ảnh của đợt và xác định khả năng tìm thấy tệp. Hàm compare kiểm tra hai đợt, nhóm dữ liệu theo location_key rồi tạo các dòng đối chiếu. Những ảnh không tạo được khóa hợp lệ được đếm riêng, tránh đưa vào một nhóm vị trí giả định. Tên ảnh, ngày và số lần xuất không làm tăng số ảnh tại vị trí khảo sát.

Hàm export_report tạo bốn trang cơ bản: Tổng quan, Chi tiết ảnh, Lịch sử xuất và Lịch sử xử lý. Khi có tham chiếu, hàm thêm Đối chiếu và Cần bổ sung. Các bảng có tiêu đề, đường kẻ, bộ lọc và cố định dòng tiêu đề. Khi không có dữ liệu, trang hiển thị thông báo tương ứng; không tạo ra số liệu giả để lấp bảng.

### 4.3.6. Triển khai và bảo trì

Ứng dụng hiện được chạy trong môi trường Python có các thư viện cần thiết, chưa phải bộ cài độc lập. Bộ khởi động tìm môi trường Python phù hợp và mở chương trình trong thư mục dự án. Khi chuyển sang máy khác, cần kiểm tra thư viện, tính tương thích PyTorch/torchvision và khả năng nạp mô hình OCR, đồng thời chuẩn bị các đường dẫn dữ liệu hợp lệ.

Tách môđun giúp thay đổi thuật toán OCR mà ít tác động đến cách lưu trữ, hoặc cải tiến báo cáo mà không thay đổi giao diện quét. Khi thay đổi lược đồ, cần có quy trình nâng phiên bản và chuyển dữ liệu. Các cải tiến ưu tiên gồm bổ sung kiểm tra tên tệp, tăng khả năng nhận dạng làn, hỗ trợ tìm lại ảnh di chuyển và đánh giá nhu cầu tách các trường JSON thành cột để truy vấn thuận tiện hơn.

# CHƯƠNG 5. KẾT QUẢ THỰC NGHIỆM

Chương này trình bày ba nhóm minh chứng: giao diện chương trình chạy với dữ liệu minh họa, kiểm thử chức năng/hồi quy được thực hiện ngày 11/11/2026, và kết quả đo OCR đã lưu trong hồ sơ thực nghiệm ngày 16/10/2026 [3]. Ba nhóm được phân biệt vì chúng phục vụ các mục tiêu kiểm chứng khác nhau.

## 5.1. Môi trường và phương pháp thực nghiệm

### 5.1.1. Môi trường kiểm tra chức năng

Bảng 5.1. Môi trường được ghi nhận ngày 11/11/2026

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

### 5.1.2. Bộ dữ liệu và phương pháp đo OCR

Hồ sơ thực nghiệm OCR gồm bộ 80 ảnh có nhãn lý trình, ngày và mã làn, cùng bộ bổ sung 12 ảnh được chấm lý trình. Theo tài liệu thực nghiệm, bộ bổ sung nằm ngoài bộ 80 ảnh và không dùng để điều chỉnh thuật toán sau lần đo. Hai phiên bản được chạy trên cùng ảnh, dùng chung mô hình đã nạp và phiên quét riêng; thứ tự chạy trước/sau được đảo luân phiên để giảm ảnh hưởng thứ tự [3].

Lần đo 80 ảnh dùng 12 luồng CPU; thời gian nạp mô hình được ghi riêng là 7.76 giây. Thời gian quét và thời gian trung bình trong các bảng dưới không bao gồm thời gian nạp mô hình. Tập 12 ảnh chỉ có nhãn lý trình, nên không dùng để kết luận về độ đúng của ngày hoặc mã làn.

Lưu ý về phiên bản: mã băm ocr_engine.py hiện tại khác mã băm phiên bản sau cải tiến trong hai tệp benchmark. Vì vậy, các tỷ lệ OCR bên dưới mô tả phiên bản đã được đo và lưu trong hồ sơ; lần soạn báo cáo này không chạy lại toàn bộ 92 ảnh để xác nhận các tỷ lệ cho mã hiện tại. Kiểm thử hồi quy hiện tại kiểm chứng các quy tắc xử lý, không thay thế một phép đo nhận dạng đầu-cuối trên ảnh.

## 5.2. Giao diện và kết quả các chức năng

### 5.2.1. Quản lý dự án và đợt khảo sát

Ảnh chụp ứng dụng chạy với dữ liệu minh họa; mã dự án có thể khác giữa các lần tạo dữ liệu.

![Hình 5.1. Cửa sổ chọn dự án và đợt khảo sát](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/02_chon_du_an_dot.png)

Cửa sổ cung cấp hai danh sách phụ thuộc: chọn dự án để xem các đợt thuộc dự án đó. Người sử dụng có thể tạo dự án, tạo đợt và mở đợt. Tên đợt phải khác trong cùng dự án. Khi mở, chương trình nạp lại bảng ảnh và các thiết lập thư mục, thành phần tên, thứ tự tên đã lưu.

### 5.2.2. Tiếp nhận, hiệu chỉnh và tạo tên ảnh

Bảng minh họa có 4 ảnh, gồm 3 ảnh có lý trình và 1 ảnh thiếu lý trình. Dữ liệu được chuẩn bị để minh họa giao diện, không phải kết quả của một lần OCR mới.

![Hình 5.2. Giao diện chính và bảng thông tin ảnh](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/01_giao_dien_chinh.png)

Vùng bên trái cho phép chọn thư mục nguồn, nơi lưu và quy tắc đặt tên. Bảng bên phải hiển thị tên gốc, lý trình, ngày, làn, tên dự kiến và trạng thái. Người sử dụng có thể sửa các trường ngay trên bảng. Dòng thiếu lý trình chưa có tên tự động và được đánh dấu cần kiểm tra; điều này giúp nhận biết vị trí cần bổ sung thông tin trước khi xuất.

Trong kiểm thử giao diện, một ảnh được sửa ngày và làn, đổi thứ tự tên, lưu rồi mở lại. Giá trị sau mở lại khớp dữ liệu đã chỉnh sửa. Kiểm thử cũng xác nhận ảnh mới hoàn thành OCR được bổ sung và lưu ngay, còn quét lại cùng thư mục bỏ qua đường dẫn đã ghi nhận, giữ các chỉnh sửa trước đó.

### 5.2.3. Xuất ảnh và xem lịch sử

Mỗi dòng là một chi tiết xuất; thời gian trên cửa sổ lịch sử dùng UTC.

![Hình 5.3. Bảng lịch sử xuất ảnh của đợt minh họa](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/03_lich_su_xuat.png)

Lịch sử xuất hiển thị mã lần xuất, thời điểm, tên gốc, tên yêu cầu, đường dẫn thực tế, kết quả và lỗi. Tên yêu cầu và tên thực tế có thể khác khi thư mục đích đã tồn tại tệp cùng tên. Trong kiểm thử, xuất cùng ảnh hai lần tạo bản sao có hậu tố _2 ở lần sau, trong khi số bản ghi ảnh của đợt vẫn giữ nguyên.

Dữ liệu lịch sử thể hiện thông tin tại thời điểm sự kiện; các dòng minh họa gồm lần ghi nhận và lần chỉnh sửa.

![Hình 5.4. Bảng lịch sử ghi nhận và chỉnh sửa ảnh](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/04_lich_su_xu_ly.png)

Lịch sử xử lý trình bày thời gian, thao tác, tên gốc và các trường thông tin ảnh. Kiểm thử xác nhận việc lưu lại cùng dữ liệu không tạo thêm sự kiện, còn sửa dữ liệu tạo một sự kiện mới. Snapshot của sự kiện cũ giữ giá trị trước thay đổi, cho phép phân biệt thông tin hiện hành với thông tin đã dùng ở các thời điểm trước.

### 5.2.4. Báo cáo Excel và đối chiếu

Có thể chọn Không đối chiếu hoặc một đợt khác thuộc cùng dự án.

![Hình 5.5. Hộp thoại lựa chọn báo cáo Excel](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/05_chon_bao_cao.png)

Khi không chọn đợt tham chiếu, báo cáo gồm bốn trang cơ bản. Khi có tham chiếu, hệ thống thêm Đối chiếu và Cần bổ sung. Trong bộ dữ liệu minh họa của chương này, đợt trước có 2 ảnh tại km45+500–L1TT, còn đợt hiện tại có 1 ảnh tại vị trí đó, nên báo cáo ghi cần bổ sung 1 ảnh theo số lượng. Một ảnh thiếu lý trình được thống kê riêng và chưa tham gia đối chiếu.

Trang được xuất từ tệp Bao_cao_Excel_minh_hoa.xlsx tạo bằng chức năng báo cáo của ứng dụng.

![Hình 5.6. Trang Tổng quan trong báo cáo Excel minh họa](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/06_excel_tong_quan.png)

Trang được xuất từ tệp Bao_cao_Excel_minh_hoa.xlsx tạo bằng chức năng báo cáo của ứng dụng.

![Hình 5.7. Trang Cần bổ sung trong báo cáo Excel minh họa](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/07_excel_can_bo_sung.png)

Báo cáo phân biệt ảnh cần bổ sung do chênh lệch số lượng và ảnh đã ghi nhận nhưng không còn tìm thấy tệp. Người sử dụng cần kết hợp các chỉ tiêu này để quyết định bổ sung khảo sát hay tìm lại dữ liệu. Các trường hợp thiếu làn, sai lý trình hoặc chưa xác nhận xuất được giữ rõ trạng thái thay vì tự quy thành dữ liệu hoàn chỉnh.

## 5.3. Kết quả kiểm thử chức năng

Bảng 5.2. Kết quả các bộ kiểm thử ngày 11/11/2026

| Bộ kiểm thử | Số ca | Kết quả | Phạm vi kiểm chứng |

| --- | --- | --- | --- |

| Lưu trữ và báo cáo | 10 | 10 đạt | Dữ liệu, giao dịch xuất, đối chiếu, Excel và báo cáo rỗng. |

| Hồi quy OCR | 17 | 17 đạt | Quy tắc lý trình/làn, mâu thuẫn, đọc lại và tái sử dụng bố cục. |

| Tích hợp giao diện | 1 | 1 đạt | Kịch bản nhiều bước: sửa, lưu, mở lại, xuất lặp, tự lưu, quét bổ sung và hộp thoại. |

| Tổng | 28 | 28 đạt | Không có ca thất bại, lỗi kiểm thử hoặc bỏ qua trong kết quả unittest. |

Bảng 5.3. Các tình huống tiêu biểu đã kiểm tra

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

## 5.4. Kết quả thực nghiệm OCR đã lưu

### 5.4.1. Kết quả trên bộ 80 ảnh

Bảng 5.4. So sánh OCR trên 80 ảnh của phiên bản đã đo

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

![Hình 5.8. Phân bố kết quả nhận dạng lý trình trên bộ 80 ảnh](D:/Tài liệu học/Đồ án/Test1/tai_lieu_va_thu_nghiem/tai_lieu/bao_cao_do_an/minh_chung/08_bieu_do_ocr.png)

Tỷ lệ lý trình đúng tăng 20 điểm phần trăm, từ 67,50% lên 87,50%. Số ảnh cần kiểm tra giảm từ 24 xuống 10; trong bộ này không còn trường hợp lý trình sai được chấp nhận sau cải tiến. Thời gian quét giảm khoảng 8,76% ở lần đo đã lưu. Kết quả cho thấy cải thiện rõ ở lý trình, trong khi mức tăng độ đúng của làn còn nhỏ.

Độ đúng ngày đạt 100% trên 80 ảnh chỉ phản ánh bộ dữ liệu cụ thể và cơ chế ưu tiên EXIF/OCR được áp dụng trong lần đo. Không suy ra rằng mọi ảnh khác đều nhận dạng đúng ngày. Tương tự, 0 trường hợp lý trình sai được chấp nhận không phải bảo đảm không có lỗi trên dữ liệu mới.

### 5.4.2. Kết quả trên bộ bổ sung 12 ảnh

Bảng 5.5. So sánh lý trình trên 12 ảnh bổ sung

| Chỉ tiêu | Trước cải tiến | Sau cải tiến |

| --- | --- | --- |

| Lý trình đúng | 7/12 (58,33%) | 10/12 (83,33%) |

| Lý trình sai được chấp nhận | 1 | 0 |

| Lý trình cần kiểm tra | 4 | 2 |

| Thời gian quét | 28,89 giây | 26,96 giây |

Bộ bổ sung cho thấy xu hướng cải thiện tương tự nhưng có quy mô nhỏ. Hai ảnh chưa có lý trình sau cải tiến vẫn cần đối chiếu thủ công. Bộ này không chấm ngày và làn; do đó không gộp nó với bộ 80 ảnh để tính độ đúng chung cho cả ba trường.

### 5.4.3. Phân tích sai số và giới hạn đánh giá

Các nguyên nhân gây khó gồm chữ đè lên vật thể, nền có độ sáng gần chữ, ký tự mờ và bố cục thông tin khác mẫu thường gặp. Xác minh bằng nhiều cách đọc giúp giảm chấp nhận kết quả mâu thuẫn, nhưng có thể làm tăng số ảnh cần kiểm tra nếu chữ không đủ rõ. Đây là đánh đổi giữa tự động hóa và nguy cơ đưa dữ liệu sai vào tên ảnh hoặc khóa đối chiếu.

Thí nghiệm chưa đo mức tiết kiệm thời gian của toàn bộ quy trình so với người dùng làm thủ công, chưa có khảo sát mức hài lòng và chưa có tập kiểm tra đại diện nhiều thiết bị/công trình. Kết quả thời gian cũng chưa được tổng hợp qua nhiều lần lặp với khoảng biến thiên. Vì vậy, báo cáo chỉ kết luận trong phạm vi bộ dữ liệu và cách đo đã nêu.

## 5.5. Đánh giá mức độ đáp ứng mục tiêu

Bảng 5.6. Đối chiếu mục tiêu với kết quả

| Mục tiêu | Kết quả đạt được | Giới hạn còn lại |

| --- | --- | --- |

| MT01 – Tổ chức dữ liệu | Tạo/mở dự án và đợt, lưu và khôi phục ảnh/thiết lập. | Chưa sửa/xóa dự án trên giao diện, chưa đồng bộ nhiều máy. |

| MT02 – Nhận dạng và sửa | Có OCR, trường hiệu chỉnh và tạo tên; có số liệu benchmark và kiểm thử quy tắc. | Cần kiểm tra thủ công; số liệu OCR lưu không phải phép đo mới của mã hiện tại. |

| MT03 – Xuất ảnh | Sao chép giữ ảnh gốc, tránh tên trùng và ghi từng kết quả. | Chưa xử lý xuất đồng thời nhiều tiến trình hoặc tự tiếp tục sau gián đoạn. |

| MT04 – Lịch sử | Lưu snapshot và tra cứu theo đợt. | Chưa lọc theo khoảng ngày/người dùng; chưa có tài khoản. |

| MT05 – Báo cáo | Excel có thống kê và đối chiếu số lượng theo vị trí. | Không đánh giá đủ góc chụp hay nội dung ảnh. |

| MT06 – Phân tích, thiết kế | Có mô hình chức năng/dữ liệu, thiết kế môđun và 28 ca kiểm thử đạt trong hồ sơ ngày 11/11/2026. | Cần tiếp tục khảo sát người dùng thực tế và kiểm thử trên dữ liệu rộng hơn. |

## 5.6. Quy trình vận hành sản phẩm

Một phiên làm việc hoàn chỉnh bắt đầu từ lựa chọn dự án và đợt, kết thúc khi dữ liệu đã được lưu, các ảnh kết quả được kiểm tra và báo cáo Excel được tạo nếu cần. Các bước dưới đây kết nối các màn hình ở mục 5.2 thành một quy trình sử dụng liên tục.

Bảng 5.7. Quy trình vận hành và điểm kiểm tra

| Giai đoạn | Thao tác | Điểm kiểm tra |

| --- | --- | --- |

| Chuẩn bị | Cài thư viện và chuẩn bị mô hình; mở ứng dụng. | Kiểm tra cửa sổ khởi động, quyền đọc/ghi thư mục và dung lượng trống. |

| Chọn phạm vi | Tạo/chọn dự án, tạo/chọn đợt rồi mở. | Xác nhận đúng tên dự án và đợt trước khi bổ sung ảnh. |

| Tiếp nhận ảnh | Chọn thư mục nguồn, bắt đầu quét. | Theo dõi số ảnh mới và tiến độ; ảnh ở thư mục con không được duyệt đệ quy. |

| Hiệu chỉnh | Mở ảnh nguồn, sửa lý trình/ngày/làn. | Kiểm tra từng trường; trạng thái OCR không thay thế việc duyệt dữ liệu. |

| Tạo tên | Chọn thứ tự và các thành phần tên. | Xem lại tên dự kiến trước khi xuất; đuôi tệp theo ảnh đầu vào. |

| Xuất ảnh | Chọn thư mục đích và xác nhận xuất. | Kiểm tra tên thực tế, hậu tố tránh trùng và số ảnh thất bại. |

| Báo cáo | Chọn đợt tham chiếu nếu cần, xuất Excel. | Đọc riêng ảnh thiếu khóa, thiếu số lượng và mất tệp. |

| Kết thúc | Lưu thông tin, đóng ứng dụng và sao lưu. | Sao lưu cơ sở dữ liệu cùng ảnh; kiểm tra đường dẫn khi phục hồi. |

### 5.6.1. Xử lý các tình huống thường gặp

Nếu mở lại đợt nhưng không thấy ảnh nguồn, trước tiên kiểm tra tệp có bị di chuyển hoặc đổi tên ngoài ứng dụng hay không. Bản ghi trong SQLite không chứa nội dung ảnh, do đó việc còn thông tin trên bảng không chứng minh tệp vẫn tồn tại. Cần tìm lại tệp hoặc bản xuất còn tồn tại trước khi thực hiện các thao tác phụ thuộc ảnh.

Nếu ảnh chưa có lý trình hoặc có nhiều ứng viên mâu thuẫn, mở ảnh gốc và xem chi tiết OCR để xác định thông tin. Khi sửa lý trình, ngày hoặc làn, tên dự kiến có thể được tính lại theo cấu hình; vì vậy cần xem lại tên cuối cùng. Trường hợp tên nhập thủ công không phù hợp, chương trình có thể chỉ phản ánh lỗi ở bước xuất, do bộ kiểm tra tên chưa bao phủ mọi quy tắc nghiệp vụ.

Nếu lần xuất có mục Chưa xác nhận, cần kiểm tra cả lịch sử và thư mục đích. Trạng thái này có thể xuất hiện khi tác vụ bị gián đoạn giữa sao chép tệp và cập nhật dữ liệu. Xuất lại có thể tạo tên mang hậu tố, vì vậy không nên coi mỗi tệp trong thư mục kết quả là một ảnh khảo sát độc lập khi thống kê.

### 5.6.2. Điều kiện bàn giao và phạm vi sử dụng

Gói bàn giao cần có mã nguồn, hướng dẫn khởi động, danh sách thư viện, mô hình OCR đã chuẩn bị, tệp cấu hình viết tắt và dữ liệu minh họa. Người sử dụng cần được hướng dẫn sự khác nhau giữa lưu thông tin và xuất ảnh, giữa ảnh trong đợt và bản sao đã xuất, cũng như giữa thời điểm xử lý và ngày chụp.

Sản phẩm phù hợp với quy trình xử lý cục bộ trên một máy trong phạm vi đồ án. Các kết quả nhận dạng là thông tin hỗ trợ người dùng tổ chức ảnh; việc xác nhận đầy đủ nội dung, góc chụp và chất lượng hồ sơ cần do người phụ trách nghiệp vụ thực hiện. Việc đưa vào sử dụng ở quy mô lớn cần kiểm thử thêm về dữ liệu, hiệu năng và cơ chế phục hồi.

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

| Phân tích hướng chức năng: BFD, DFD, ER, quan hệ, dữ liệu logic | Chương 3, hai phần 4.1 và 4.2. |

| Thiết kế tổng thể, giao diện, kiểm soát, tệp và môđun | Chương 4, các mục 4.1–5.3. |

| Giao diện và kết quả thực nghiệm | Chương 5, các mục 5.1–6.5. |

| Kết luận, hướng phát triển và nguồn tham khảo | Kết luận; Tài liệu tham khảo; Phụ lục A–B. |