"""Evidence-based results, conclusions and references."""
import hashlib
import json


def build(r, model, root, out):
    evidence = out / "minh_chung"
    resultdir = root / "tai_lieu_va_thu_nghiem" / "kiem_thu" / "benchmark_results"
    environment = json.loads((evidence / "moi_truong_va_kiem_thu.json").read_text(encoding="utf-8"))
    eighty = json.loads((resultdir / "comparison_final.json").read_text(encoding="utf-8"))
    twelve = json.loads((resultdir / "comparison_holdout.json").read_text(encoding="utf-8"))
    before, after = eighty["before"], eighty["after"]
    r.chapter(6, "Kết quả thực nghiệm")
    r.p("Chương này trình bày ba nhóm minh chứng: giao diện chương trình chạy với dữ liệu minh họa, kiểm thử chức năng/hồi quy được thực hiện ngày 11/11/2026, và kết quả đo OCR đã lưu trong hồ sơ thực nghiệm ngày 16/10/2026 [3]. Ba nhóm được phân biệt vì chúng phục vụ các mục tiêu kiểm chứng khác nhau.")
    r.h(2, "6.1. Môi trường và phương pháp thực nghiệm")
    r.h(3, "6.1.1. Môi trường kiểm tra chức năng")
    r.table("Môi trường được ghi nhận ngày 11/11/2026", ["Thành phần", "Phiên bản hoặc cấu hình"],
            [["Hệ điều hành", environment["os"]], ["Python", environment["python"]], ["SQLite", environment["sqlite"]]] +
            [[name, value] for name, value in environment["packages"].items()])
    r.p("Kiểm thử lưu trữ sử dụng cơ sở dữ liệu tạm và các tệp kiểm thử riêng. Kiểm thử giao diện thay đầu vào OCR bằng dữ liệu đã chuẩn bị để kiểm tra luồng chỉnh sửa, lưu, mở lại và xuất mà không tải mô hình nhận dạng. Các ảnh chụp giao diện được tạo từ bản ứng dụng thật nhưng sử dụng dự án và dữ liệu minh họa riêng, không phản ánh dữ liệu dự án thực tế của người dùng.")
    r.h(3, "6.1.2. Bộ dữ liệu và phương pháp đo OCR")
    r.p("Hồ sơ thực nghiệm OCR gồm bộ 80 ảnh có nhãn lý trình, ngày và mã làn, cùng bộ bổ sung 12 ảnh được chấm lý trình. Theo tài liệu thực nghiệm, bộ bổ sung nằm ngoài bộ 80 ảnh và không dùng để điều chỉnh thuật toán sau lần đo. Hai phiên bản được chạy trên cùng ảnh, dùng chung mô hình đã nạp và phiên quét riêng; thứ tự chạy trước/sau được đảo luân phiên để giảm ảnh hưởng thứ tự [3].")
    r.p(f"Lần đo 80 ảnh dùng {eighty['threads']} luồng CPU; thời gian nạp mô hình được ghi riêng là {eighty['model_load_seconds']:.2f} giây. Thời gian quét và thời gian trung bình trong các bảng dưới không bao gồm thời gian nạp mô hình. Tập 12 ảnh chỉ có nhãn lý trình, nên không dùng để kết luận về độ đúng của ngày hoặc mã làn.")
    r.p("Lưu ý về phiên bản: mã băm ocr_engine.py hiện tại khác mã băm phiên bản sau cải tiến trong hai tệp benchmark. Vì vậy, các tỷ lệ OCR bên dưới mô tả phiên bản đã được đo và lưu trong hồ sơ; lần soạn báo cáo này không chạy lại toàn bộ 92 ảnh để xác nhận các tỷ lệ cho mã hiện tại. Kiểm thử hồi quy hiện tại kiểm chứng các quy tắc xử lý, không thay thế một phép đo nhận dạng đầu-cuối trên ảnh.")
    r.h(2, "6.2. Giao diện và kết quả các chức năng")
    r.h(3, "6.2.1. Quản lý dự án và đợt khảo sát")
    r.figure(evidence / "02_chon_du_an_dot.png", "Cửa sổ chọn dự án và đợt khảo sát", "Ảnh chụp ứng dụng chạy với dữ liệu minh họa; mã dự án có thể khác giữa các lần tạo dữ liệu.", max_height=4.6)
    r.p("Cửa sổ cung cấp hai danh sách phụ thuộc: chọn dự án để xem các đợt thuộc dự án đó. Người sử dụng có thể tạo dự án, tạo đợt và mở đợt. Tên đợt phải khác trong cùng dự án. Khi mở, chương trình nạp lại bảng ảnh và các thiết lập thư mục, thành phần tên, thứ tự tên đã lưu.")
    r.h(3, "6.2.2. Tiếp nhận, hiệu chỉnh và tạo tên ảnh")
    r.figure(evidence / "01_giao_dien_chinh.png", "Giao diện chính và bảng thông tin ảnh", "Bảng minh họa có 4 ảnh, gồm 3 ảnh có lý trình và 1 ảnh thiếu lý trình. Dữ liệu được chuẩn bị để minh họa giao diện, không phải kết quả của một lần OCR mới.", max_height=5.1)
    r.p("Vùng bên trái cho phép chọn thư mục nguồn, nơi lưu và quy tắc đặt tên. Bảng bên phải hiển thị tên gốc, lý trình, ngày, làn, tên dự kiến và trạng thái. Người sử dụng có thể sửa các trường ngay trên bảng. Dòng thiếu lý trình chưa có tên tự động và được đánh dấu cần kiểm tra; điều này giúp nhận biết vị trí cần bổ sung thông tin trước khi xuất.")
    r.p("Trong kiểm thử giao diện, một ảnh được sửa ngày và làn, đổi thứ tự tên, lưu rồi mở lại. Giá trị sau mở lại khớp dữ liệu đã chỉnh sửa. Kiểm thử cũng xác nhận ảnh mới hoàn thành OCR được bổ sung và lưu ngay, còn quét lại cùng thư mục bỏ qua đường dẫn đã ghi nhận, giữ các chỉnh sửa trước đó.")
    r.h(3, "6.2.3. Xuất ảnh và xem lịch sử")
    r.figure(evidence / "03_lich_su_xuat.png", "Bảng lịch sử xuất ảnh của đợt minh họa", "Mỗi dòng là một chi tiết xuất; thời gian trên cửa sổ lịch sử dùng UTC.", max_height=4.0)
    r.p("Lịch sử xuất hiển thị mã lần xuất, thời điểm, tên gốc, tên yêu cầu, đường dẫn thực tế, kết quả và lỗi. Tên yêu cầu và tên thực tế có thể khác khi thư mục đích đã tồn tại tệp cùng tên. Trong kiểm thử, xuất cùng ảnh hai lần tạo bản sao có hậu tố _2 ở lần sau, trong khi số bản ghi ảnh của đợt vẫn giữ nguyên.")
    r.figure(evidence / "04_lich_su_xu_ly.png", "Bảng lịch sử ghi nhận và chỉnh sửa ảnh", "Dữ liệu lịch sử thể hiện thông tin tại thời điểm sự kiện; các dòng minh họa gồm lần ghi nhận và lần chỉnh sửa.", max_height=4.0)
    r.p("Lịch sử xử lý trình bày thời gian, thao tác, tên gốc và các trường thông tin ảnh. Kiểm thử xác nhận việc lưu lại cùng dữ liệu không tạo thêm sự kiện, còn sửa dữ liệu tạo một sự kiện mới. Snapshot của sự kiện cũ giữ giá trị trước thay đổi, cho phép phân biệt thông tin hiện hành với thông tin đã dùng ở các thời điểm trước.")
    r.h(3, "6.2.4. Báo cáo Excel và đối chiếu")
    r.figure(evidence / "05_chon_bao_cao.png", "Hộp thoại lựa chọn báo cáo Excel", "Có thể chọn Không đối chiếu hoặc một đợt khác thuộc cùng dự án.", max_height=3.8)
    r.p("Khi không chọn đợt tham chiếu, báo cáo gồm bốn trang cơ bản. Khi có tham chiếu, hệ thống thêm Đối chiếu và Cần bổ sung. Trong bộ dữ liệu minh họa của chương này, đợt trước có 2 ảnh tại km45+500–L1TT, còn đợt hiện tại có 1 ảnh tại vị trí đó, nên báo cáo ghi cần bổ sung 1 ảnh theo số lượng. Một ảnh thiếu lý trình được thống kê riêng và chưa tham gia đối chiếu.")
    for filename, caption in (("06_excel_tong_quan.png", "Trang Tổng quan trong báo cáo Excel minh họa"),
                              ("07_excel_can_bo_sung.png", "Trang Cần bổ sung trong báo cáo Excel minh họa")):
        if (evidence / filename).exists():
            r.figure(evidence / filename, caption, "Trang được xuất từ tệp Bao_cao_Excel_minh_hoa.xlsx tạo bằng chức năng báo cáo của ứng dụng.", max_height=5.5)
    r.p("Báo cáo phân biệt ảnh cần bổ sung do chênh lệch số lượng và ảnh đã ghi nhận nhưng không còn tìm thấy tệp. Người sử dụng cần kết hợp các chỉ tiêu này để quyết định bổ sung khảo sát hay tìm lại dữ liệu. Các trường hợp thiếu làn, sai lý trình hoặc chưa xác nhận xuất được giữ rõ trạng thái thay vì tự quy thành dữ liệu hoàn chỉnh.")
    r.h(2, "6.3. Kết quả kiểm thử chức năng")
    r.table("Kết quả các bộ kiểm thử ngày 11/11/2026", ["Bộ kiểm thử", "Số ca", "Kết quả", "Phạm vi kiểm chứng"], [
        ["Lưu trữ và báo cáo", "10", "10 đạt", "Dữ liệu, giao dịch xuất, đối chiếu, Excel và báo cáo rỗng."],
        ["Hồi quy OCR", "17", "17 đạt", "Quy tắc lý trình/làn, mâu thuẫn, đọc lại và tái sử dụng bố cục."],
        ["Tích hợp giao diện", "1", "1 đạt", "Kịch bản nhiều bước: sửa, lưu, mở lại, xuất lặp, tự lưu, quét bổ sung và hộp thoại."],
        ["Tổng", "28", "28 đạt", "Không có ca thất bại, lỗi kiểm thử hoặc bỏ qua trong kết quả unittest."]], [0.26, 0.12, 0.16, 0.46])
    r.table("Các tình huống tiêu biểu đã kiểm tra", ["Tình huống", "Kết quả quan sát"], [
        ["Mở lại và chống ghi nhận lặp", "Dữ liệu sửa được giữ; cùng đường dẫn trong một đợt không sinh ảnh mới."],
        ["Cùng tệp ở hai đợt", "Tạo mã ảnh khác nhau theo phạm vi từng đợt."],
        ["Xuất trùng tên và snapshot", "Có hậu tố _2; dữ liệu lúc xuất không thay đổi khi ảnh được sửa sau đó."],
        ["Xuất sai đợt hoặc bị lỗi", "Từ chối ảnh ngoài phạm vi; lưu trạng thái chờ hoặc thất bại đúng tình huống."],
        ["Đối chiếu thiếu ảnh, mất tệp, vị trí mới", "Phân biệt đúng các trường hợp và đếm riêng ảnh thiếu khóa."],
        ["Đối chiếu cùng đợt/khác dự án", "Từ chối yêu cầu không hợp lệ."],
        ["Excel có chuỗi bắt đầu bằng =", "Lưu dưới dạng văn bản; tạo đủ các trang, bộ lọc và cố định tiêu đề."],
        ["Báo cáo rỗng", "Không tạo số liệu giả; hiển thị Chưa có dữ liệu và không có trang đối chiếu khi chưa chọn tham chiếu."],
        ["Kết quả lý trình mâu thuẫn", "Không chọn tùy ý một giá trị; yêu cầu kiểm tra."],
        ["Tự lưu và quét bổ sung", "Giữ chỉnh sửa khi mở lại; ảnh đã ghi nhận không bị quét đè."]])
    r.p("Bộ hồi quy được chạy từ bản sao kiểm thử trong thư mục tạm cùng tệp abbreviations.json, do tệp kiểm thử gốc yêu cầu dữ liệu cấu hình nằm cạnh nó sau khi thư mục kiểm thử đã được di chuyển. Nội dung kiểm thử và từ điển không được thay đổi. Nhật ký đầy đủ được lưu trong minh_chung/ket_qua_kiem_thu.txt.")
    r.p("Số ca đạt cho thấy các tình huống đã chọn hoạt động theo kỳ vọng, không phải chứng minh mọi trường hợp đầu vào đều đúng. Kiểm thử hiện chưa đánh giá tải lớn, nhiều người sử dụng, mọi kiểu tệp hỏng hoặc mọi cách đặt tên thủ công. Các cảnh báo callback Tk phát sinh khi hủy cửa sổ trong môi trường minh họa cũng không được dùng làm bằng chứng cho chất lượng nhận dạng OCR.")
    r.h(2, "6.4. Kết quả thực nghiệm OCR đã lưu")
    r.h(3, "6.4.1. Kết quả trên bộ 80 ảnh")
    r.table("So sánh OCR trên 80 ảnh của phiên bản đã đo", ["Chỉ tiêu", "Trước cải tiến", "Sau cải tiến"], [
        ["Lý trình đúng", "54/80 (67,50%)", "70/80 (87,50%)"],
        ["Lý trình sai được chấp nhận", "2", "0"],
        ["Lý trình để trống, cần kiểm tra", "24", "10"],
        ["Ngày đúng", "80/80 (100%)", "80/80 (100%)"],
        ["Mã làn đúng", "64/80 (80,00%)", "65/80 (81,25%)"],
        ["Cả ba trường cùng đúng", "46/80 (57,50%)", "61/80 (76,25%)"],
        ["Thời gian quét", "211,22 giây", "192,72 giây"],
        ["Trung bình mỗi ảnh", "2,64 giây", "2,41 giây"]], [0.46, 0.27, 0.27])
    chart = evidence / "08_bieu_do_ocr.png"
    if chart.exists():
        r.figure(chart, "Phân bố kết quả nhận dạng lý trình trên bộ 80 ảnh", "Nguồn số liệu: comparison_final.json; biểu đồ trình bày kết quả phiên bản được đo trong hồ sơ ngày 16/10/2026.", max_height=3.8)
    r.p("Tỷ lệ lý trình đúng tăng 20 điểm phần trăm, từ 67,50% lên 87,50%. Số ảnh cần kiểm tra giảm từ 24 xuống 10; trong bộ này không còn trường hợp lý trình sai được chấp nhận sau cải tiến. Thời gian quét giảm khoảng 8,76% ở lần đo đã lưu. Kết quả cho thấy cải thiện rõ ở lý trình, trong khi mức tăng độ đúng của làn còn nhỏ.")
    r.p("Độ đúng ngày đạt 100% trên 80 ảnh chỉ phản ánh bộ dữ liệu cụ thể và cơ chế ưu tiên EXIF/OCR được áp dụng trong lần đo. Không suy ra rằng mọi ảnh khác đều nhận dạng đúng ngày. Tương tự, 0 trường hợp lý trình sai được chấp nhận không phải bảo đảm không có lỗi trên dữ liệu mới.")
    r.h(3, "6.4.2. Kết quả trên bộ bổ sung 12 ảnh")
    r.table("So sánh lý trình trên 12 ảnh bổ sung", ["Chỉ tiêu", "Trước cải tiến", "Sau cải tiến"], [
        ["Lý trình đúng", "7/12 (58,33%)", "10/12 (83,33%)"],
        ["Lý trình sai được chấp nhận", "1", "0"],
        ["Lý trình cần kiểm tra", "4", "2"],
        ["Thời gian quét", "28,89 giây", "26,96 giây"]], [0.46, 0.27, 0.27])
    r.p("Bộ bổ sung cho thấy xu hướng cải thiện tương tự nhưng có quy mô nhỏ. Hai ảnh chưa có lý trình sau cải tiến vẫn cần đối chiếu thủ công. Bộ này không chấm ngày và làn; do đó không gộp nó với bộ 80 ảnh để tính độ đúng chung cho cả ba trường.")
    r.h(3, "6.4.3. Phân tích sai số và giới hạn đánh giá")
    r.p("Các nguyên nhân gây khó gồm chữ đè lên vật thể, nền có độ sáng gần chữ, ký tự mờ và bố cục thông tin khác mẫu thường gặp. Xác minh bằng nhiều cách đọc giúp giảm chấp nhận kết quả mâu thuẫn, nhưng có thể làm tăng số ảnh cần kiểm tra nếu chữ không đủ rõ. Đây là đánh đổi giữa tự động hóa và nguy cơ đưa dữ liệu sai vào tên ảnh hoặc khóa đối chiếu.")
    r.p("Thí nghiệm chưa đo mức tiết kiệm thời gian của toàn bộ quy trình so với người dùng làm thủ công, chưa có khảo sát mức hài lòng và chưa có tập kiểm tra đại diện nhiều thiết bị/công trình. Kết quả thời gian cũng chưa được tổng hợp qua nhiều lần lặp với khoảng biến thiên. Vì vậy, báo cáo chỉ kết luận trong phạm vi bộ dữ liệu và cách đo đã nêu.")
    r.h(2, "6.5. Đánh giá mức độ đáp ứng mục tiêu")
    r.table("Đối chiếu mục tiêu với kết quả", ["Mục tiêu", "Kết quả đạt được", "Giới hạn còn lại"], [
        ["MT01 – Tổ chức dữ liệu", "Tạo/mở dự án và đợt, lưu và khôi phục ảnh/thiết lập.", "Chưa sửa/xóa dự án trên giao diện, chưa đồng bộ nhiều máy."],
        ["MT02 – Nhận dạng và sửa", "Có OCR, trường hiệu chỉnh và tạo tên; có số liệu benchmark và kiểm thử quy tắc.", "Cần kiểm tra thủ công; số liệu OCR lưu không phải phép đo mới của mã hiện tại."],
        ["MT03 – Xuất ảnh", "Sao chép giữ ảnh gốc, tránh tên trùng và ghi từng kết quả.", "Chưa xử lý xuất đồng thời nhiều tiến trình hoặc tự tiếp tục sau gián đoạn."],
        ["MT04 – Lịch sử", "Lưu snapshot và tra cứu theo đợt.", "Chưa lọc theo khoảng ngày/người dùng; chưa có tài khoản."],
        ["MT05 – Báo cáo", "Excel có thống kê và đối chiếu số lượng theo vị trí.", "Không đánh giá đủ góc chụp hay nội dung ảnh."],
        ["MT06 – Phân tích, thiết kế", "Có mô hình chức năng/dữ liệu, thiết kế môđun và 28 kiểm tra đạt.", "Cần tiếp tục khảo sát người dùng thực tế và kiểm thử trên dữ liệu rộng hơn."]])


def closing(r, model, root, out):
    r.h(1, "KẾT LUẬN")
    r.p("Đồ án đã xây dựng ChainageTag nhằm hỗ trợ tổ chức và xử lý ảnh khảo sát hiện trường trên máy tính cá nhân. Các công việc hoàn thành gồm mô tả bài toán, xác định yêu cầu, phân tích theo hướng chức năng, xây dựng mô hình dữ liệu và thiết kế các thành phần giao diện, OCR, lưu trữ, xuất ảnh và báo cáo. Hệ thống có 5 nhóm chức năng, 18 chức năng lá và 6 thực thể dữ liệu nghiệp vụ.")
    r.p("Về triển khai, ứng dụng cho phép tạo và mở đợt khảo sát, bổ sung ảnh mới, nhận dạng và hiệu chỉnh lý trình/ngày/làn, tạo tên dự kiến, lưu thông tin, xuất bản sao và tra cứu lịch sử. Báo cáo Excel hỗ trợ tổng hợp một đợt hoặc đối chiếu hai đợt cùng dự án. Cơ chế lưu bản chụp thông tin giúp giữ lại dữ liệu tại thời điểm xử lý và xuất, đồng thời phân biệt ảnh khảo sát với các bản sao kết quả.")
    r.p("Về kiểm chứng, 28 ca kiểm thử chức năng và hồi quy đạt trong lần kiểm tra ngày 11/11/2026. Hồ sơ OCR đã lưu cho thấy phiên bản sau cải tiến đạt 70/80 lý trình đúng ở bộ chính và 10/12 ở bộ bổ sung. Các số liệu này được sử dụng với giới hạn phiên bản và dữ liệu cụ thể; không coi là bảo đảm nhận dạng đúng trên mọi ảnh hoặc là phép đo mới của mã hiện tại.")
    r.p("Những hạn chế chính là độ chính xác còn phụ thuộc chất lượng ảnh, khả năng nhận dạng làn cần cải thiện, đường dẫn lưu có thể mất hiệu lực khi ảnh bị di chuyển và đối chiếu hiện mới dừng ở số lượng theo vị trí. Hệ thống cũng chưa có phân quyền, đồng bộ nhiều máy và bộ kiểm tra đầy đủ cho tên nhập thủ công. Các giới hạn này được phản ánh trong yêu cầu, thiết kế và đánh giá thay vì coi là chức năng đã hoàn thành.")
    r.p("Hướng phát triển trước mắt là xây dựng bộ ảnh kiểm tra đa dạng hơn, chạy lại phép đo OCR cho mỗi phiên bản, cải tiến nhận dạng làn và bổ sung kiểm tra dữ liệu đầu vào. Tiếp theo có thể hỗ trợ tìm lại tệp di chuyển, nhận biết ảnh trùng bằng mã băm, quản lý danh mục vị trí/góc chụp và bổ sung thống kê chất lượng dữ liệu. Nếu nhu cầu thực tế mở rộng nhiều người dùng, cần thiết kế lại cơ chế chia sẻ dữ liệu, xác thực, phân quyền và sao lưu có kiểm soát.")

    r.h(1, "TÀI LIỆU THAM KHẢO")
    r.p("Các tài liệu tiếng Việt", bold=True)
    r.p("[1] Hướng dẫn viết báo cáo học phần Đồ án Khoa học máy tính. Tài liệu học phần do người thực hiện cung cấp, 5 trang, không ghi năm. Tệp: HƯỚNG DẪN ĐỒ ÁN KHMT.pdf.")
    r.p("[2] Hồ sơ mã nguồn và hướng dẫn sử dụng ChainageTag. Các tệp main.py, project_ui.py, project_store.py, ocr_engine.py, file_renamer.py, excel_report.py, adaptive_table.py và HUONG_DAN.md. Phiên bản trong thư mục đồ án được đối chiếu ngày 11/11/2026.")
    r.p("[3] Hồ sơ kiểm tra OCR của ChainageTag, ngày 16/10/2026. OCR_BENCHMARK.md; comparison_final.json; comparison_holdout.json; benchmark_ground_truth.json; holdout_labels.json. Tài liệu và dữ liệu thực nghiệm nội bộ của đề tài.")
    r.p("Các tài liệu từ Internet", bold=True)
    references = [
        (4, "JaidedAI. EasyOCR – tài liệu dự án chính thức", "https://github.com/JaidedAI/EasyOCR"),
        (5, "Python Software Foundation. tkinter — Python interface to Tcl/Tk", "https://docs.python.org/3/library/tkinter.html"),
        (6, "Tom Schimansky. CustomTkinter Documentation Introduction", "https://customtkinter.tomschimansky.com/documentation/"),
        (7, "SQLite. SQLite Foreign Key Support", "https://sqlite.org/foreignkeys.html"),
        (8, "Python Software Foundation. sqlite3 — DB-API 2.0 interface for SQLite databases", "https://docs.python.org/3/library/sqlite3.html"),
        (9, "Pillow. Pillow (PIL Fork) documentation", "https://pillow.readthedocs.io/en/stable/"),
        (10, "openpyxl. A Python library to read/write Excel 2010 xlsx/xlsm files", "https://openpyxl.readthedocs.io/en/stable/")]
    for number, title, url in references:
        r.p(f"[{number}] {title}. {url}. Ngày truy cập: 11/11/2026.")

    r.chapter_number = "A"
    r.h(1, "PHỤ LỤC A. LƯỢC ĐỒ CƠ SỞ DỮ LIỆU")
    r.p("Lược đồ được trích từ project_store.py. Đoạn mã bên dưới là tài liệu thiết kế, không thực thi trên cơ sở dữ liệu đang sử dụng.")
    sql = model.schema_source()
    # Let Word wrap each SQL source line once, avoiding redundant manual wraps.
    sql = "PRAGMA foreign_keys = ON;\n" + "\n".join(line.strip() for line in sql.strip().splitlines())
    r.code(sql)
    r.chapter_number = "B"
    r.h(1, "PHỤ LỤC B. HƯỚNG DẪN SỬ DỤNG VÀ KIỂM CHỨNG")
    r.h(2, "B.1. Quy trình sử dụng")
    steps = [
        "Chuẩn bị môi trường Python với các thư viện cần thiết và mô hình EasyOCR. Mở ứng dụng bằng run.bat hoặc bộ khởi động đã thiết lập.",
        "Chọn Dự án / Đợt, tạo hoặc chọn dự án, tạo hoặc chọn đợt rồi mở đợt khảo sát.",
        "Chọn thư mục ảnh nguồn và thực hiện quét. Các ảnh cùng đường dẫn đã ghi nhận trong đợt được giữ nguyên.",
        "Kiểm tra từng dòng, mở ảnh nguồn khi cần; sửa lý trình, ngày, làn hoặc tên dự kiến. Chọn thành phần và thứ tự tên phù hợp.",
        "Chọn thư mục đích, bấm Lưu ảnh đã đổi tên và xác nhận. Xem kết quả xuất, kiểm tra các dòng thất bại hoặc chưa xác nhận.",
        "Mở Lịch sử để xem các lần xử lý/xuất; chọn Báo cáo Excel để lập báo cáo riêng hoặc đối chiếu với đợt khác cùng dự án.",
        "Khi sao lưu, đóng ứng dụng rồi sao chép thư mục data cùng ảnh nguồn và ảnh đã xuất. Giữ hoặc kiểm tra lại đường dẫn khi phục hồi."]
    for i, text in enumerate(steps, 1):
        r.p(f"Bước {i}. {text}")
    r.h(2, "B.2. Danh mục minh chứng và khả năng tái lập")
    r.table("Tệp minh chứng đi kèm", ["Tệp", "Nội dung"], [
        ["minh_chung/moi_truong_va_kiem_thu.json", "Phiên bản môi trường và số ca kiểm thử của lần kiểm tra hiện tại."],
        ["minh_chung/ket_qua_kiem_thu.txt", "Nhật ký tên từng phép kiểm thử và kết quả unittest."],
        ["minh_chung/01…07…png", "Ảnh chụp ứng dụng và các trang Excel minh họa."],
        ["minh_chung/Bao_cao_Excel_minh_hoa.xlsx", "Tệp báo cáo xuất bằng chương trình với dữ liệu minh họa riêng."],
        ["benchmark_results/comparison_final.json", "Số liệu và kết quả từng ảnh của bộ 80 ảnh, nằm trong thư mục kiểm thử."],
        ["benchmark_results/comparison_holdout.json", "Số liệu của 12 ảnh bổ sung, nằm trong thư mục kiểm thử."],
        ["bieu_do/*.png, *.svg", "Sơ đồ phân tích và kiến trúc; SVG cho phép phóng to để đọc chi tiết."]])
    current = hashlib.sha256((root / "chuong_trinh" / "ocr_engine.py").read_bytes()).hexdigest()
    cached = json.loads((root / "tai_lieu_va_thu_nghiem/kiem_thu/benchmark_results/comparison_final.json").read_text(encoding="utf-8"))
    r.p("Mã SHA-256 giúp phân biệt phiên bản nguồn, không dùng để khẳng định hai lần đo có cùng điều kiện máy. Phiên bản sau cải tiến trong benchmark: " + cached["after"]["source_sha256"] + ".")
    r.p("Phiên bản ocr_engine.py tại lần kiểm tra báo cáo: " + current + ". Hai mã khác nhau; cần đo lại trên cùng bộ ảnh trước khi cập nhật kết luận về độ chính xác của phiên bản hiện tại.")
    r.h(2, "B.3. Đối chiếu với hướng dẫn học phần")
    r.table("Vị trí đáp ứng yêu cầu cấu trúc báo cáo", ["Yêu cầu hướng dẫn", "Vị trí trong báo cáo"], [
        ["Tổng quan: lý do, mục tiêu, nội dung, phạm vi, bố cục", "Chương 1, các mục 1.1–1.5."],
        ["Khảo sát: nhiệm vụ, tổ chức, quy trình, hiện trạng, yêu cầu", "Chương 2, các mục 2.1–2.5."],
        ["Lý thuyết, công nghệ và lý do chọn", "Chương 3, các mục 3.1–3.6."],
        ["Phân tích hướng chức năng: BFD, DFD, ER, quan hệ, dữ liệu logic", "Chương 4, hai phần 4.1 và 4.2."],
        ["Thiết kế tổng thể, giao diện, kiểm soát, tệp và môđun", "Chương 5, các mục 5.1–5.3."],
        ["Giao diện và kết quả thực nghiệm", "Chương 6, các mục 6.1–6.5."],
        ["Kết luận, hướng phát triển và nguồn tham khảo", "Kết luận; Tài liệu tham khảo; Phụ lục A–B."]])
