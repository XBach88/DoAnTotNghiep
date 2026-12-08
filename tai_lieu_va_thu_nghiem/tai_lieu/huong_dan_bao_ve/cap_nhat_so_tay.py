"""Cập nhật nội dung sổ tay cho hai chế độ và phiên quét, có thể chạy lại."""
from pathlib import Path

OUT = Path(__file__).resolve().parent


def main():
    path = OUT / 'noi_dung.html'
    text = path.read_text(encoding='utf-8')
    marker = '<h2>6.6. Phiên làm việc khác hồ sơ đợt khảo sát</h2>'
    if marker not in text:
        pos = text.index('</section>', text.index('<h2>6.5.'))
        text = text[:pos] + '''<h2>6.6. Phiên làm việc khác hồ sơ đợt khảo sát</h2>
<p>Khi bảng đang có ảnh, chọn thư mục mới đưa ra hai lựa chọn:</p>
<ul><li><strong>Tiếp tục với phiên cũ:</strong> giữ các hàng đang có và bổ sung ảnh mới khi bấm Quét ảnh bằng OCR. Khi xuất, những hàng có tên mới của cả danh sách được xử lý.</li>
<li><strong>Chỉ quét thư mục mới:</strong> làm trống bảng rồi quét thư mục vừa chọn. Trong chế độ dự án, hồ sơ ảnh cũ vẫn ở SQLite. Trong chế độ nhanh, thông tin chỉnh sửa của danh sách cũ bị bỏ.</li></ul>
<p>Hủy chọn hoặc chọn thư mục không có ảnh giữ nguyên phiên hiện tại. Chọn thư mục chưa tự chạy OCR. _clear_table chỉ xóa widget và self.rows, không xóa bản ghi của đợt.</p>
<p><strong>Ví dụ:</strong> đợt có 10 ảnh ở thư mục A. Chọn chỉ quét thư mục B có 3 ảnh mới: bảng có 3 ảnh, xuất theo bảng xử lý 3 ảnh có tên hợp lệ, nhưng hồ sơ đợt có 13 ảnh. Mở lại đợt hiển thị 13 ảnh; lịch sử và Excel lấy toàn bộ đợt. Chọn lại A sẽ khôi phục các thông tin đã sửa.</p>
''' + text[pos:]
    text = text.replace('_rename_all kiểm tra đang rảnh, đã có đợt, và lưu thông tin mới nhất.', '_rename_all kiểm tra đang rảnh và lưu thông tin nếu có đợt; chế độ nhanh cũng được xuất ảnh.')
    text = text.replace('begin_export tạo exports', 'Trong chế độ dự án, begin_export tạo exports')
    text = text.replace('finish_item ghi “Thành công”', 'Trong chế độ dự án, finish_item ghi “Thành công”')
    marker = '<h2>9.5. Phân biệt thiếu số lượng và mất tệp</h2>'
    if marker not in text:
        pos = text.index('</section>', text.index('<h2>9.4.'))
        text = text[:pos] + '''<h2>9.5. Phân biệt thiếu số lượng và mất tệp</h2>
<p>Tại mỗi cặp lý trình và mã làn, gọi N_trước là số ảnh ghi nhận của đợt tham chiếu, N_nay là số ảnh ghi nhận hiện tại, C_nay là số ảnh hiện tại còn tìm thấy nguồn hoặc ít nhất một bản xuất thành công.</p>
<pre>Cần bổ sung theo số lượng = max(0, N_trước − N_nay)
Đã ghi nhận nhưng mất tệp = N_nay − C_nay</pre>
<p>Ví dụ minh họa: đợt trước có 5 ảnh, đợt này ghi nhận 3 ảnh và còn tìm thấy tệp của 2 ảnh. Kết quả là cần bổ sung 2 ảnh theo số lượng và có 1 ảnh đã ghi nhận nhưng mất tệp. Không gộp hai chỉ tiêu rồi gọi chung là số ảnh chưa khảo sát.</p>
<p>Đợt tham chiếu chưa phải định mức bắt buộc nếu nghiệp vụ chưa quy định. Bằng số lượng không xác nhận đủ góc chụp, nội dung hoặc chất lượng. Ảnh thiếu/sai lý trình hoặc thiếu mã làn được thống kê riêng, chưa đủ điều kiện đối chiếu.</p>
''' + text[pos:]
    text = text.replace('<tr><td>benchmark_ocr.py / benchmark_compare.py</td>', '<tr><td>test_scan_sessions.py</td><td>Kiểm tra chế độ nhanh, tiếp tục/thay phiên, khôi phục ảnh đã lưu và phạm vi xuất.</td><td>Không đo độ chính xác OCR ảnh thật.</td></tr>\n<tr><td>benchmark_ocr.py / benchmark_compare.py</td>') if '<td>test_scan_sessions.py</td>' not in text else text
    text = text.replace('Ở lần kiểm tra sau sắp xếp thư mục, 28 kiểm thử trên đã đạt.', 'Hồ sơ kiểm tra trước đây ghi nhận 28 kiểm thử đạt sau sắp xếp thư mục; đó là kết quả lịch sử, chưa bao gồm bộ test_scan_sessions.py mới.')
    path.write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
