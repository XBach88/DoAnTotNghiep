"""Edit the reviewed DOCX into explanatory student prose; retain real evidence."""
import copy
import json
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path
from lxml import etree as E
import hoan_thien_bao_cao_bach as base

HERE=Path(__file__).resolve().parent
SOURCE=HERE/'ban_hoan_thien_bach'/f'{base.NAME}.docx'
OUT=HERE/'ban_bien_tap_van_phong'
OUT.mkdir(exist_ok=True)
NAME='Đồ án_LuongXuanBach_2221050484_Bien_tap'
NS=base.NS
W='{'+NS['w']+'}'
KEEP={0,24,25,26,27,28,29,30,40,41,43,44}

# Each replacement is composed as a connected explanation, not serialized table rows.
PROSE={
1:'''Trong đề tài, kết quả nhận dạng được đánh giá riêng cho từng trường thông tin. Tỷ lệ đúng lý trình được tính bằng số ảnh có lý trình trùng với nhãn chuẩn chia cho tổng số ảnh được chấm lý trình. Cách tính này bao gồm cả những ảnh chưa đọc được, nhờ đó thể hiện được khả năng xử lý trên toàn bộ tập kiểm tra thay vì chỉ trên các ảnh đã có kết quả.

Ngoài tỷ lệ đúng, cần tách hai trường hợp là trả về một lý trình sai và không trả được lý trình. Hai trường hợp đều chưa đạt yêu cầu tự động hóa, nhưng ảnh có kết quả sai dễ bị đưa vào hồ sơ mà người dùng không nhận ra. Ngược lại, ảnh để trống lý trình buộc phải được kiểm tra trước khi tạo tên tự động. Vì vậy, số kết quả sai được chấp nhận và số ảnh cần kiểm tra được trình bày riêng trong phần thực nghiệm.

Đối với bộ ảnh có đủ nhãn lý trình, ngày và làn, báo cáo còn sử dụng tỷ lệ đúng đồng thời cả ba trường. Một ảnh chỉ được tính đúng ở chỉ tiêu này khi cả ba giá trị đều trùng nhãn chuẩn. Tỷ lệ đúng lý trình cao chưa có nghĩa toàn bộ tên ảnh đã đúng, vì ngày hoặc làn vẫn có thể bị nhận dạng sai.

Thời gian trung bình được tính bằng tổng thời gian quét chia cho số ảnh của bộ kiểm tra. Thời gian nạp mô hình được ghi riêng để tránh nhầm chi phí khởi tạo với thời gian xử lý từng ảnh. Các chỉ tiêu trên được dùng thống nhất khi trình bày kết quả ở Chương 5; việc so sánh chỉ có ý nghĩa khi biết rõ bộ dữ liệu và phiên bản chương trình đã được đo.''',
2:'''Nguồn khảo sát đầu tiên là ảnh hiện trường và bảng nhãn đi kèm. Qua nguồn này có thể xác định những thông tin cần đọc, cách lý trình và mã làn xuất hiện trên ảnh, cũng như các trường hợp chữ mờ hoặc nằm trên nền khó nhận dạng. Tuy nhiên, đặc điểm của tập ảnh hiện có chỉ đại diện cho dữ liệu của đề tài, chưa thể coi là đặc điểm chung của mọi ảnh công trường.

Hướng dẫn sử dụng và hồ sơ thử nghiệm OCR được dùng để tìm hiểu quy trình đã xây dựng. Sau đó, các mô tả được đối chiếu với mã nguồn để xác định thao tác nào đã có trên giao diện, thông tin nào được lưu và trường hợp nào mới chỉ là hướng phát triển. Chẳng hạn, chương trình đã quản lý dự án và đợt nhưng chưa có chức năng đăng nhập hoặc chia sẻ dữ liệu giữa nhiều máy.

Lược đồ SQLite cho biết mối liên hệ giữa ảnh, đợt khảo sát và lịch sử xuất. Các kết quả kiểm thử với dữ liệu minh họa giúp kiểm tra việc mở lại dữ liệu, sửa thông tin và xuất ảnh. Những nguồn này cung cấp căn cứ kỹ thuật cho phần phân tích; báo cáo không sử dụng chúng để thay thế một cuộc phỏng vấn hay nghiệm thu tại đơn vị thi công.''',
3:'''Người thu thập ảnh thực hiện việc chụp và tập hợp ảnh theo từng đợt khảo sát. Khi chuyển dữ liệu cho người xử lý, cần giữ được thông tin về dự án và đợt chụp để tránh đưa nhầm ảnh vào một lần khảo sát khác. Sản phẩm ở bước này là thư mục ảnh nguồn, chưa phải bộ ảnh đã được chuẩn hóa tên.

Người xử lý ảnh tiếp nhận thư mục, chọn đợt làm việc, chạy nhận dạng rồi kiểm tra các trường lý trình, ngày và làn. Đây là người trực tiếp sửa thông tin và quyết định tên dùng khi xuất. Việc có OCR hỗ trợ giúp giảm số lần nhập liệu, nhưng trách nhiệm đối chiếu thông tin với ảnh gốc vẫn thuộc người xử lý.

Người tổng hợp sử dụng kết quả đã lưu để xem lịch sử và lập báo cáo. Khi đối chiếu hai đợt, người này cần phân biệt vị trí thiếu số lượng ảnh với trường hợp đã có bản ghi nhưng mất tệp. Trong phạm vi đồ án, ba trách nhiệm có thể do cùng một người thực hiện; chương trình vì thế sử dụng một tác nhân Người sử dụng, không xây dựng các vai trò đăng nhập riêng.''',
4:'''Ở bước tiếp nhận thủ công, người xử lý thường sắp xếp ảnh vào các thư mục tương ứng với công việc hoặc đợt khảo sát. Nếu ảnh bị đưa nhầm thư mục, các bước đọc và đổi tên phía sau vẫn có thể được thực hiện nhưng kết quả đã thuộc sai phạm vi. Do đó, xác định đúng dự án và đợt là yêu cầu đầu tiên, trước cả việc nhận dạng chữ.

Tiếp theo, người xử lý mở từng ảnh để đọc lý trình, ngày và làn rồi nhập các thông tin vào tên tệp. Công việc này lặp lại với từng ảnh và dễ nhầm ở những chữ số gần giống nhau. Ngoài lỗi đọc, việc dùng nhiều cách viết cho cùng một làn cũng gây khó khăn khi tìm kiếm hoặc tổng hợp theo tên ảnh.

Khi sao chép sang thư mục kết quả, một vấn đề khác là nhiều ảnh có cùng lý trình, ngày và làn. Nếu chỉ ghép ba trường này thành tên, chương trình hoặc người dùng phải giải quyết tình huống trùng tên. Việc lưu bản sao cần giữ được liên hệ với ảnh nguồn và không ghi đè lên ảnh đã có.

Ở bước thống kê, số tệp trong thư mục kết quả có thể lớn hơn số ảnh khảo sát vì một ảnh được xuất nhiều lần. Người tổng hợp cũng có thể gặp một danh sách vẫn ghi nhận đủ ảnh trong khi một số tệp đã bị di chuyển. Hai vấn đề này là lý do cần quản lý thông tin ảnh và lịch sử xuất riêng, thay vì chỉ dựa vào thư mục kết quả.''',
5:'''Quy trình đề xuất bắt đầu bằng thông tin dự án, đợt và thư mục nguồn. Từ đó, ứng dụng xác định phạm vi làm việc và danh sách ảnh chưa được ghi nhận trong đợt. Người dùng không cần quét lại các ảnh đã lưu mỗi lần mở chương trình; những chỉnh sửa trước đó được nạp lại cùng với thiết lập của đợt.

Sau bước nhận dạng, dữ liệu gồm các trường đã đọc được, thông tin cần kiểm tra và tên dự kiến. Tên dự kiến chỉ là dữ liệu trên bảng, chưa tác động đến ảnh nguồn. Người sử dụng có thể mở ảnh để đối chiếu và sửa từng trường trước khi xuất. Việc tách bước nhận dạng khỏi bước xuất giúp người dùng có thời điểm kiểm tra rõ ràng.

Khi thông tin được lưu, ứng dụng cập nhật cơ sở dữ liệu và ghi lại thay đổi cần thiết. Khi xuất, ứng dụng tạo bản sao trong thư mục đích và ghi kết quả của từng ảnh. Cuối cùng, dữ liệu đã lưu được dùng để lập báo cáo cho một đợt hoặc đối chiếu với đợt khác cùng dự án. Như vậy, ảnh nguồn, thông tin nhận dạng và bản sao kết quả có vai trò khác nhau trong cùng quy trình.''',
6:'''Trước hết, hệ thống phải cho phép tạo dự án, tạo đợt và mở lại đợt đã làm việc. Khi mở lại, người dùng cần thấy thông tin ảnh và các thiết lập trước đó, thay vì bắt đầu một phiên quét mới. Đây là yêu cầu để xử lý công việc qua nhiều lần sử dụng và tránh mất các giá trị đã hiệu chỉnh.

Đối với ảnh đầu vào, ứng dụng cần nhận dạng lý trình, ngày và làn, đồng thời cho phép sửa những trường này. Chức năng quét bổ sung chỉ tiếp nhận đường dẫn mới trong cùng đợt. Kết quả OCR không được dùng để tự động ghi đè lên các chỉnh sửa trước đó chỉ vì người dùng chọn lại cùng thư mục nguồn.

Đối với đầu ra, hệ thống cần tạo bản sao mang tên mới, xử lý tên trùng và ghi nhận kết quả riêng cho từng ảnh. Người dùng phải biết một ảnh đã xuất thành công, thất bại hay chưa được xác nhận sau khi tác vụ bị gián đoạn. Tên và đường dẫn thực tế cần được lưu vì chúng có thể khác với tên yêu cầu ban đầu.

Các chức năng tra cứu và báo cáo sử dụng dữ liệu theo đợt. Lịch sử cần phản ánh thông tin tại thời điểm xử lý hoặc xuất, còn báo cáo cần tách số ảnh đã ghi nhận khỏi số ảnh còn tìm thấy tệp. Khi có đợt tham chiếu, hệ thống đối chiếu theo vị trí và mã làn để hỗ trợ xác định những nơi cần bổ sung hoặc kiểm tra lại dữ liệu.''',
7:'''Đối tượng sử dụng trực tiếp là người phụ trách xử lý ảnh hiện trường. Các yêu cầu được thực hiện trên một ứng dụng desktop chạy cục bộ, trong đó SQLite lưu thông tin nghiệp vụ còn ảnh nằm trong thư mục của máy. Cách tổ chức này phù hợp với phạm vi một người làm việc trên một máy và không yêu cầu thiết lập máy chủ riêng.

Đầu vào gồm tên dự án, tên đợt, thư mục ảnh JPG/JPEG/PNG, các giá trị hiệu chỉnh và quy tắc tạo tên. Ngoài ra, người dùng cung cấp thư mục kết quả hoặc nơi lưu báo cáo khi cần xuất dữ liệu. Đầu ra tương ứng gồm kết quả nhận dạng, thông tin đã lưu, ảnh sao chép và báo cáo Excel.

Phạm vi hiện tại chưa bao gồm phát hiện hai tệp có cùng nội dung ảnh, quản lý góc chụp bắt buộc, đồng bộ nhiều máy hoặc phân quyền người dùng. Việc ghi rõ phạm vi giúp phân biệt chức năng đã triển khai với những nhu cầu có thể phát triển sau này, đồng thời giữ các mô hình phân tích sát với sản phẩm của đồ án.''',
8:'''Một dự án có thể gồm nhiều đợt khảo sát, nhưng tên đợt không được trùng trong cùng dự án. Mã dự án và mã đợt là các giá trị dùng để liên kết dữ liệu; tên chủ yếu phục vụ nhận biết trên giao diện. Người sử dụng phải mở một đợt trước khi tiếp nhận ảnh để mọi bản ghi mới đều có phạm vi lưu trữ xác định.

Trong một đợt, một đường dẫn nguồn chỉ được ghi nhận một lần. Khi quét bổ sung, chương trình bỏ qua đường dẫn đã có để giữ kết quả và chỉnh sửa trước đó. Quy tắc này dựa trên đường dẫn, không dựa trên nội dung ảnh; vì vậy hai tệp giống nhau nhưng nằm ở hai đường dẫn khác vẫn có thể được tiếp nhận riêng.

Ngày chụp ưu tiên lấy từ EXIF khi có. Người dùng được sửa lý trình, ngày, làn và tên dự kiến sau nhận dạng. Khi tạo tên tự động, lý trình là thành phần bắt buộc, còn ngày và làn có thể bật hoặc tắt. Ba thành phần có sáu thứ tự sắp xếp; việc xuất hiện tại lựa chọn các dòng có tên không rỗng và chưa có bộ kiểm tra đầy đủ cho mọi tên nhập thủ công.

Ảnh được xuất bằng cách sao chép để giữ nguyên tệp nguồn. Nếu tên đích đã có, chương trình thêm hậu tố _2, _3… và lưu lại đường dẫn thực tế. Một ảnh có thể xuất nhiều lần, nhưng số lần xuất không được dùng thay cho số ảnh của đợt. Đây là quy tắc cần giữ khi tính số liệu báo cáo.

Thông tin ảnh được tự lưu và cũng có thể lưu bằng nút thao tác. Chỉ khi dữ liệu thay đổi mới phát sinh sự kiện xử lý mới; sự kiện giữ bản chụp thông tin ở thời điểm đó. Đối chiếu chỉ thực hiện giữa hai đợt khác nhau thuộc cùng dự án, dựa trên lý trình và mã làn đã chuẩn hóa. Ảnh thiếu khóa được thống kê riêng, còn kết quả đối chiếu được tính khi người dùng yêu cầu, không lưu thành một bảng báo cáo cố định.''',
9:'''Biểu đồ phân cấp chia hệ thống thành năm nhóm theo kết quả công việc. Nhóm quản lý dự án và đợt xác định nơi làm việc; nhóm nhận dạng và cập nhật tạo ra thông tin ảnh đã kiểm tra; nhóm xuất ảnh tạo bản sao để sử dụng bên ngoài chương trình. Hai nhóm còn lại phục vụ xem lại lịch sử và tổng hợp dữ liệu thành báo cáo.

Cách chia này đi theo quy trình sử dụng thực tế của ứng dụng. Ví dụ, thao tác nhận dạng và sửa lý trình cùng thuộc nhóm cập nhật thông tin ảnh, trong khi sao chép tệp được đưa sang nhóm xuất ảnh. Nhờ đó có thể sửa dữ liệu mà chưa xuất, hoặc xuất lại dữ liệu đã có mà không phải chạy OCR lại.

Các số 1–5 và 1.1–5.4 trên biểu đồ là mã chức năng. Chúng được giữ thống nhất giữa biểu đồ phân cấp và các DFD, không phụ thuộc số chương của báo cáo. Phần tiếp theo sử dụng các mã này để mô tả cụ thể đầu vào, cách xử lý và dữ liệu đầu ra của từng chức năng.''',
10:'''Trong các DFD, D1 là kho Dự án, chứa mã, tên và thời điểm tạo dự án. D2 là kho Đợt khảo sát, lưu dự án sở hữu, tên đợt và thiết lập làm việc. Khi mở một đợt, chương trình cần đọc cả hai kho để xác định đúng phạm vi và khôi phục cấu hình đã dùng.

D3 là kho Thông tin ảnh. Kho này lưu đường dẫn, tên gốc, lý trình, ngày, làn, tên dự kiến và thông tin OCR, tương ứng với bảng images. D3 không chứa nội dung ảnh. Tệp ảnh thực tế thuộc D6, gồm các ảnh nguồn và bản sao trên hệ thống tệp. Sự phân biệt này giải thích vì sao một bản ghi ảnh có thể vẫn tồn tại dù tệp tại đường dẫn đã lưu không còn.

D4 là kho Lịch sử xử lý, tương ứng với bảng events. Mỗi sự kiện cho biết thời điểm, thao tác và thông tin ảnh ở lần ghi nhận hoặc chỉnh sửa. D5 là kho Lịch sử xuất, được triển khai bằng hai bảng exports và export_items để tách thông tin chung của một lần xuất khỏi kết quả của từng ảnh.

Như vậy, một kho nghiệp vụ trên DFD không nhất thiết tương ứng với đúng một bảng cơ sở dữ liệu. D5 là ví dụ cần hai bảng, còn D6 nằm hoàn toàn ngoài SQLite. Cách ký hiệu D1–D6 giúp mô tả luồng đọc và ghi gọn hơn, nhưng khi triển khai vẫn phải xác định rõ dữ liệu thuộc cơ sở dữ liệu hay thuộc hệ thống tệp.''',
11:'''Ở mức ngữ cảnh, người sử dụng gửi cho hệ thống thông tin tạo hoặc mở dự án, đợt, thư mục nguồn và yêu cầu nhận dạng. Sau khi nhận kết quả, người dùng có thể gửi lại thông tin hiệu chỉnh và lựa chọn cách tạo tên. Những thao tác này được gộp trong luồng dữ liệu vào vì sơ đồ mức ngữ cảnh chưa phân rã các bước xử lý bên trong.

Yêu cầu xuất bổ sung thư mục đích và xác nhận của người dùng. Yêu cầu tra cứu xác định đợt cần xem lịch sử; yêu cầu báo cáo xác định đợt hiện tại, đợt tham chiếu nếu có và nơi lưu Excel. Các dữ liệu này cho biết hệ thống cần xử lý gì và trong phạm vi nào, thay vì chỉ thể hiện một lệnh chung như “bắt đầu”.

Theo chiều trả về, hệ thống cung cấp kết quả tạo hoặc mở đợt, bảng thông tin ảnh, kết quả nhận dạng và tên dự kiến. Với các tác vụ xuất, đầu ra còn có thông báo thành công hoặc lỗi, đường dẫn kết quả và tệp báo cáo. Khi điều kiện chưa hợp lệ, phản hồi phải giúp người dùng biết cần bổ sung thông tin nào. Sơ đồ ngữ cảnh vì thế bao quát cả kết quả thành công và phản hồi khi chưa thể thực hiện yêu cầu.''',
12:'''Ở nhóm quản lý dự án và đợt, người sử dụng cung cấp tên hoặc lựa chọn đối tượng cần mở. Tiến trình 1 đọc danh mục từ D1, D2, ghi dự án hoặc đợt mới khi cần, sau đó đọc D3 để lấy ảnh đã lưu của đợt. Dữ liệu trả về gồm phạm vi đang mở, thiết lập và bảng ảnh; việc mở lại không tạo ra một lần OCR mới.

Ở nhóm nhận dạng và cập nhật, tiến trình 2 nhận thư mục nguồn và yêu cầu quét từ người dùng. Chương trình đọc danh sách đường dẫn đã có ở D3 để lọc ảnh mới, đồng thời đọc nội dung ảnh và EXIF từ D6. Kết quả nhận dạng đi về giao diện để người dùng kiểm tra, không được ghi trực tiếp thành tên tệp nguồn.

Sau hiệu chỉnh, thông tin hiện hành được lưu vào D3, sự kiện tương ứng được ghi vào D4 và thiết lập làm việc được lưu trong D2. Ba luồng ghi có nội dung khác nhau: dữ liệu ảnh mô tả trạng thái mới nhất, lịch sử mô tả một thời điểm đã xảy ra, còn thiết lập mô tả cách làm việc của cả đợt. Việc tách chúng giúp mở lại đợt và tra cứu lịch sử mà không nhầm lẫn.

Tiến trình 3 nhận yêu cầu xuất và thư mục đích. D3 cung cấp thông tin ảnh cùng tên dự kiến, còn D6 cung cấp tệp nguồn và các tên đã có trong thư mục kết quả. Sau khi sao chép, bản sao nằm ở D6; tên thực tế, trạng thái và lỗi nếu có được ghi vào D5. Kết quả trả về người dùng là tổng kết của lần xuất, trong đó có thể đồng thời tồn tại ảnh thành công và ảnh thất bại.

Qua ba nhóm trên có thể thấy dữ liệu không chỉ đi theo một chiều từ OCR đến ảnh kết quả. Người dùng có thể quay lại sửa thông tin, lưu rồi xuất thêm một lần khác. DFD thể hiện các nơi dữ liệu được đọc và ghi để hỗ trợ những thao tác đó; thứ tự thời gian chi tiết của một phiên sử dụng được giải thích ở phần quy trình.''',
13:'''Tiến trình 4 phục vụ tra cứu sau khi đã có dữ liệu xử lý hoặc xuất. Từ mã đợt và yêu cầu của người dùng, hệ thống đọc D4 để lấy các sự kiện xử lý và D5 để lấy các lần xuất cùng kết quả từng ảnh. Đầu ra gồm hai bảng lịch sử trên giao diện. Việc xem lịch sử không tạo thêm sự kiện chỉ vì người dùng mở cửa sổ tra cứu.

Tiến trình 5 cần phạm vi rộng hơn vì báo cáo kết hợp nhiều loại thông tin. D1 và D2 cung cấp tên dự án, tên đợt và quan hệ giữa các đợt; D3 cung cấp ảnh hiện hành; D4 và D5 cung cấp lịch sử. Ngoài cơ sở dữ liệu, tiến trình còn kiểm tra tệp ở D6 để phân biệt ảnh đã ghi nhận với ảnh còn tìm thấy trên máy.

Khi có đợt tham chiếu, hệ thống kiểm tra hai đợt khác nhau và cùng dự án rồi mới đối chiếu. Nếu không chọn tham chiếu, các bước tổng hợp và xuất Excel vẫn được thực hiện cho đợt hiện tại. Báo cáo là kết quả tại thời điểm yêu cầu; khi thông tin ảnh hoặc tình trạng tệp thay đổi, cần xuất lại để nhận số liệu mới.''',
14:'''Tiến trình 1.1 bắt đầu khi người sử dụng nhập tên dự án. Dữ liệu được kiểm tra trước khi ghi vào D1; kết quả tạo được trả lại giao diện để danh sách dự án có thể cập nhật. Mã dự án do cơ sở dữ liệu quản lý là căn cứ để các đợt liên kết về đúng dự án.

Với tiến trình 1.2, đầu vào gồm mã dự án đang chọn và tên đợt mới. Chương trình cần đọc danh mục dự án ở D1 và các đợt thuộc dự án ở D2. Sau khi kiểm tra, một bản ghi đợt được tạo trong D2. Yêu cầu không trùng tên được áp dụng trong từng dự án, vì hai dự án khác nhau có thể dùng cùng một cách đặt tên đợt.

Tiến trình 1.3 đọc lại thông tin dự án, đợt và các ảnh đã lưu từ D1, D2, D3. Đầu ra là trạng thái làm việc được khôi phục trên giao diện, gồm cả thiết lập đặt tên. Đây là điểm khác với chỉ mở một thư mục ảnh: ứng dụng khôi phục thông tin đã hiệu chỉnh, chứ không chỉ liệt kê tên tệp đang có trên máy.

Ba tiến trình cùng phục vụ việc xác định phạm vi làm việc nhưng tác động dữ liệu khác nhau. Tạo dự án và tạo đợt sinh bản ghi mới; mở đợt chủ yếu đọc thông tin đã tồn tại. Phân biệt các trường hợp này giúp tránh ghi nhận trùng dữ liệu khi người dùng quay lại một công việc đang làm dở.''',
15:'''Tiến trình 2.1 nhận thư mục ảnh nguồn và yêu cầu quét. Đường dẫn các ảnh đã ghi nhận được đọc từ D3 để so sánh với danh sách tệp mới. Chỉ những đường dẫn chưa có trong đợt mới được chuyển sang tiến trình 2.2. Nếu thư mục không truy cập được hoặc không còn ảnh mới, người dùng nhận thông báo ngay ở bước tiếp nhận.

Tiến trình 2.2 thực hiện nhận dạng trên ảnh và khai thác EXIF nếu có. Đầu ra không chỉ gồm lý trình, ngày và làn mà còn giữ văn bản OCR, các ứng viên và lý do cần kiểm tra. Những thông tin phụ này giúp người sử dụng hiểu vì sao chương trình chưa chọn được một giá trị, thay vì chỉ thấy một ô trống không có giải thích.

Tiến trình 2.3 kết hợp kết quả nhận dạng, thiết lập đặt tên của đợt và giá trị người dùng sửa. Khi thay đổi thành phần hoặc thứ tự tên, tên dự kiến được tính lại trên bảng. Tại đây dữ liệu đã có thể được kiểm tra về mặt nội dung, nhưng ảnh nguồn vẫn chưa đổi tên hoặc bị sao chép.

Tiến trình 2.4 tiếp nhận thông tin hiện hành để lưu. Chương trình đọc lại dữ liệu cũ ở D3 nhằm xác định có thay đổi hay không, rồi ghi thông tin ảnh, sự kiện và thiết lập vào các kho tương ứng. Nếu người dùng lưu lại đúng dữ liệu cũ, không cần tạo thêm một sự kiện giống hệt. Nếu có sửa đổi, bản chụp mới được lưu để sau này có thể phân biệt từng lần thay đổi.

Luồng này cho phép kết quả OCR và kết quả sau hiệu chỉnh cùng có dấu vết rõ ràng. Người dùng không bị buộc phải chấp nhận một giá trị chỉ vì bộ nhận dạng đã trả về nó. Đồng thời, dữ liệu đã sửa được giữ khi mở lại đợt, tránh phải thực hiện lại toàn bộ công việc kiểm tra.''',
16:'''Tiến trình 3.1 tiếp nhận yêu cầu xuất, thư mục đích và xác nhận của người dùng. Thông tin ảnh cùng tên dự kiến được đọc từ D3. Trước khi thực hiện, chương trình kiểm tra đợt làm việc, nơi lưu và danh sách có tên không rỗng. Nếu thiếu điều kiện, yêu cầu được phản hồi tại đây, chưa chuyển sang thao tác sao chép.

Tiến trình 3.2 tạo lần xuất và các chi tiết xuất trong D5. Mỗi chi tiết giữ mã ảnh, tên yêu cầu và bản chụp thông tin tại thời điểm bắt đầu. Trạng thái ban đầu là Chưa xác nhận. Bước ghi nhận được thực hiện trước sao chép để một tác vụ bị dừng giữa chừng vẫn có dấu vết trong lịch sử.

Tiến trình 3.3 đọc tệp nguồn ở D6 và kiểm tra tên trong thư mục đích. Nếu tên yêu cầu đã tồn tại, chương trình tìm tên có hậu tố chưa được dùng rồi mới tạo bản sao. Kết quả chuyển sang tiến trình 3.4 gồm đường dẫn thực tế hoặc nội dung lỗi của từng ảnh, không chỉ có một thông báo chung cho toàn bộ lần xuất.

Tiến trình 3.4 cập nhật D5 và tổng hợp phản hồi cho người dùng. Khi việc sao chép thành công, lịch sử phải lưu đúng đường dẫn đã sử dụng, kể cả khi có hậu tố. Nếu việc cập nhật lịch sử bị lỗi, tác vụ cần dừng để kiểm tra vì tệp trên đĩa và trạng thái trong cơ sở dữ liệu có thể chưa khớp. Trình tự này giải thích vì sao xuất ảnh được chia thành bốn tiến trình riêng.''',
17:'''Tiến trình 4.1 nhận yêu cầu xem lịch sử trong phạm vi đợt đang mở. Trước khi tra cứu, chương trình cần hoàn tất tác vụ OCR đang chạy và lưu thông tin hiện hành. Nhờ đó, dữ liệu được đọc phản ánh các thao tác đã hoàn thành, tránh để người dùng xem một phần lịch sử trong khi tác vụ vẫn đang cập nhật.

Tiến trình 4.2 đọc sự kiện xử lý từ D4 và lần xuất cùng chi tiết từ D5. Với mỗi sự kiện, dữ liệu hiển thị lấy từ bản chụp ở thời điểm phát sinh. Ví dụ, nếu ngày chụp đã được sửa sau một lần xuất, lịch sử lần xuất cũ vẫn phải thể hiện giá trị đã dùng trước khi sửa, thay vì thay thế bằng ngày hiện tại của ảnh.

Tiến trình 4.3 trình bày hai nhóm dữ liệu trên cửa sổ lịch sử. Nhóm xử lý cho biết ảnh được ghi nhận hoặc hiệu chỉnh khi nào; nhóm xuất cho biết tên yêu cầu, đường dẫn kết quả và trạng thái. Cửa sổ hiện dùng thời gian UTC và chưa có bộ lọc theo người dùng hay khoảng ngày. Đây là phạm vi tra cứu đã triển khai, không phải một hệ thống quản trị nhật ký đầy đủ.''',
18:'''Tiến trình 5.1 xác định đợt hiện tại, đợt tham chiếu tùy chọn và đường dẫn lưu Excel. Thông tin các đợt được đọc từ D2 để kiểm tra quan hệ dự án. Chỉ khi phạm vi phù hợp mới chuyển sang tổng hợp, nhờ đó tránh đối chiếu hai công việc không cùng dự án hoặc so sánh một đợt với chính nó.

Tiến trình 5.2 đọc dữ liệu ảnh, lịch sử và tình trạng tệp. Một ảnh được tính là còn tệp nếu tìm thấy nguồn hoặc ít nhất một bản xuất thành công còn tồn tại. Vì vậy, tiến trình cần đọc cả D3, D4, D5 và kiểm tra D6. Việc chỉ đếm bản ghi images sẽ chưa đủ để phản ánh khả năng sử dụng bộ ảnh tại thời điểm lập báo cáo.

Tiến trình 5.3 chuẩn hóa lý trình về số mét và chuẩn hóa mã làn, sau đó nhóm các ảnh theo cặp giá trị này. Ngày chụp không nằm trong khóa đối chiếu vì hai đợt có thể chụp vào những ngày khác nhau. Ảnh thiếu hoặc sai khóa được thống kê riêng; không tự gán chúng vào một vị trí gần nhất để làm đầy số liệu.

Sau khi có kết quả tổng hợp và đối chiếu, tiến trình 5.4 tạo tệp Excel. Báo cáo cơ bản có Tổng quan, Chi tiết ảnh, Lịch sử xuất và Lịch sử xử lý. Khi chọn tham chiếu, chương trình thêm Đối chiếu và Cần bổ sung. Thời gian lịch sử trong Excel được chuyển sang giờ Việt Nam để người dùng đọc thuận tiện hơn.

Đầu ra của nhóm chức năng này là tệp báo cáo và thông báo kết quả lưu. Báo cáo hỗ trợ phát hiện chênh lệch số lượng và tệp thất lạc, nhưng chưa thể xác nhận ảnh đã đủ góc chụp hay phản ánh đúng nội dung thi công. Việc sử dụng số liệu cần gắn với giới hạn đó.''',
19:'''Khi phân rã, nhóm quản lý dự án và đợt được chia thành 1.1–1.3, vẫn chỉ sử dụng dữ liệu dự án, đợt và ảnh đã lưu ở D1–D3. Nhóm nhận dạng được chia thành 2.1–2.4, giữ các luồng liên quan đến thiết lập, thông tin ảnh, lịch sử xử lý và tệp nguồn. Các luồng trao đổi giữa những tiến trình con làm rõ cách xử lý bên trong, không tạo thêm một yêu cầu bên ngoài chưa có ở mức đỉnh.

Tương tự, nhóm xuất ảnh được chia thành 3.1–3.4 và vẫn trao đổi với D3, D5, D6. Nhóm tra cứu gồm 4.1–4.3, đọc D4 và D5 để trả lại lịch sử. Nhóm báo cáo gồm 5.1–5.4, sử dụng các kho D1–D6 vì cần tổng hợp cả thông tin nghiệp vụ lẫn sự tồn tại của tệp.

Việc kiểm tra cân bằng được thực hiện theo nội dung dữ liệu vào và ra của tiến trình cha. Một luồng tổng hợp có thể được tách thành nhiều luồng cụ thể ở mức dưới, nhưng ý nghĩa phải được giữ. Chẳng hạn, “kết quả xuất” ở mức đỉnh được giải thích rõ thành trạng thái, đường dẫn thực tế và lỗi ở mức dưới; đó là làm chi tiết dữ liệu, không phải bổ sung một chức năng khác.''',
20:'''Tại mỗi vị trí lý trình–làn, gọi N_trước là số ảnh của đợt tham chiếu, N_nay là số ảnh đã ghi nhận của đợt hiện tại và C_nay là số ảnh hiện tại còn tìm thấy tệp. Ba đại lượng được tách riêng vì một bản ghi không còn tệp vẫn là ảnh đã được ghi nhận, còn nhiều bản xuất của cùng một ảnh không được tính thành nhiều ảnh khảo sát.

Số ảnh cần bổ sung theo số lượng được tính bằng max(0, N_trước − N_nay). Nếu đợt hiện tại đã có bằng hoặc nhiều hơn số ảnh của đợt trước thì chỉ tiêu này bằng 0. Số ảnh hiện tại bị mất tệp được tính bằng N_nay − C_nay. Hai chỉ tiêu trả lời hai câu hỏi khác nhau: đã ghi nhận đủ số ảnh so với đợt trước chưa, và những ảnh đã ghi nhận còn sử dụng được không.

Từ các đại lượng trên, chương trình đưa ra nhận xét Vị trí mới, Chưa có ảnh đợt này, Ít ảnh hơn, Nhiều ảnh hơn hoặc Bằng số lượng. Những vị trí cần thêm ảnh hoặc có ảnh mất tệp được đưa vào danh sách cần chú ý. Nhận xét Bằng số lượng chỉ so sánh số ảnh, chưa đánh giá trùng nội dung hoặc đủ góc chụp.''',
21:'''Thực thể Dự án biểu diễn phạm vi công việc lớn nhất, gồm mã định danh, tên và thời điểm tạo. Đợt khảo sát biểu diễn một lần tập hợp ảnh trong dự án; ngoài tên và thời điểm, đợt còn giữ thiết lập làm việc. Việc tách hai thực thể cho phép so sánh các lần khảo sát mà vẫn giữ được quan hệ với cùng một công trình.

Ảnh khảo sát là thực thể trung tâm của phần xử lý. Mỗi ảnh có mã riêng, đường dẫn, tên gốc và các giá trị lý trình, ngày, làn, tên dự kiến, kết quả OCR. Thực thể này mô tả thông tin đang sử dụng của ảnh. Nội dung tệp không được đưa vào mô hình như một chuỗi nhị phân trong SQLite mà được tham chiếu bằng đường dẫn.

Sự kiện xử lý lưu một lần ghi nhận hoặc thay đổi thông tin ảnh. Các thuộc tính cần có là mã sự kiện, thời điểm, thao tác và bản chụp dữ liệu. Tách sự kiện khỏi ảnh giúp giữ được nhiều trạng thái theo thời gian, trong khi bản ghi ảnh vẫn cung cấp giá trị mới nhất cho giao diện.

Lần xuất ảnh lưu thông tin chung như mã lần xuất, thời điểm và thư mục đích. Chi tiết xuất lưu từng ảnh tham gia, tên yêu cầu, đường dẫn thực tế, trạng thái và lỗi. Nếu chỉ có một thực thể xuất chung, sẽ khó biểu diễn trường hợp một số ảnh thành công còn một số ảnh thất bại trong cùng tác vụ. Vì vậy, hai thực thể này được tách riêng trong mô hình.''',
22:'''Quan hệ giữa Dự án và Đợt khảo sát là một–nhiều: mỗi đợt thuộc đúng một dự án, còn dự án mới tạo có thể chưa có đợt nào. Quan hệ giữa Đợt khảo sát và Ảnh khảo sát cũng là một–nhiều. Cùng một tệp nguồn có thể được ghi nhận ở hai đợt bằng hai mã ảnh khác nhau, vì mỗi bản ghi được quản lý theo phạm vi của đợt.

Một ảnh có thể có nhiều Sự kiện xử lý. Trong luồng sử dụng thông thường, sự kiện đầu tiên được tạo khi ảnh được ghi nhận, các sự kiện sau phát sinh khi thông tin thay đổi. Tuy nhiên, ràng buộc lưu trữ thể hiện khả năng có từ không đến nhiều sự kiện; không nên đồng nhất một điều kiện trong quy trình với một ràng buộc đã được cơ sở dữ liệu ép buộc.

Một đợt có thể có nhiều Lần xuất ảnh, và mỗi lần xuất có nhiều Chi tiết xuất. Mỗi chi tiết tham chiếu một ảnh, còn một ảnh có thể xuất hiện trong nhiều lần xuất. Chi tiết xuất vì vậy là nơi nối ảnh với lần xuất, đồng thời giữ các thuộc tính riêng của quan hệ này như tên yêu cầu và kết quả sao chép.

Trên giao diện, một yêu cầu xuất hợp lệ phải có ảnh được chọn. Lược đồ cơ sở dữ liệu hiện chưa ép một lần xuất luôn có ít nhất một chi tiết bằng ràng buộc SQL. Sự khác nhau giữa quy tắc giao diện và khả năng biểu diễn của mô hình được giữ rõ để phần phân tích không mô tả quá mức những kiểm soát đang có.''',
23:'''Khi chuyển sang mô hình quan hệ, mỗi thực thể được ánh xạ thành một bảng có khóa chính id. Khóa ngoại project_id của surveys tham chiếu projects.id; survey_id của images tham chiếu surveys.id. Hai liên kết này tạo chuỗi Dự án → Đợt → Ảnh, là căn cứ để giới hạn các thao tác theo đợt đang mở.

Bảng events dùng image_id tham chiếu images.id để xác định ảnh có sự kiện xử lý. Bảng exports dùng survey_id tham chiếu surveys.id để xác định lần xuất thuộc đợt nào. Bảng export_items có hai khóa ngoại: export_id trỏ đến exports.id và image_id trỏ đến images.id. Nhờ đó có thể xem kết quả theo lần xuất hoặc tra ngược các lần một ảnh đã được xuất.

Các khóa ngoại bảo đảm bản ghi được tham chiếu có tồn tại, nhưng chưa tự bảo đảm ảnh trong chi tiết xuất thuộc cùng đợt với lần xuất. Điều kiện này được chương trình kiểm tra trước khi chèn dữ liệu. Đây là ví dụ cho thấy chuyển mô hình quan hệ thành lược đồ SQL còn cần kết hợp kiểm tra nghiệp vụ ở tầng xử lý.''',
31:'''Các quan hệ cha–con được kiểm soát bằng khóa ngoại và việc bật PRAGMA foreign_keys = ON khi mở kết nối. Hai ràng buộc UNIQUE ngăn trùng tên đợt trong dự án và trùng đường dẫn ảnh trong đợt. Tuy nhiên, tên văn bản chưa được tự quy về không dấu hoặc cùng kiểu chữ; hai cách viết khác nhau vẫn phải được người sử dụng xem xét khi đặt tên.

Trước khi tạo chi tiết xuất, hàm begin_export kiểm tra ảnh có thuộc đợt đang xuất hay không. Kiểm tra này cần thiết vì các khóa ngoại riêng lẻ chỉ xác nhận ảnh và lần xuất tồn tại, chưa ràng buộc quan hệ chéo giữa chúng. Nếu phát hiện ảnh ngoài phạm vi, yêu cầu phải dừng trước khi ghi chi tiết và sao chép tệp.

Thông tin ảnh và sự kiện thay đổi được lưu trong cùng giao dịch. Nếu dữ liệu không đổi, chương trình không ghi thêm sự kiện. Ngược lại, khi có thay đổi, bản chụp được lưu cùng thao tác cập nhật để lịch sử có căn cứ. Các bản chụp này giữ độc lập trong luồng ứng dụng, nhưng chưa có cơ chế cấm sửa trực tiếp bằng công cụ quản trị cơ sở dữ liệu bên ngoài.

Các trường JSON, chuỗi thời gian và trạng thái hiện được tạo, đọc và kiểm soát chủ yếu trong Python. Lược đồ chưa có đầy đủ CHECK cho cấu trúc JSON và miền giá trị. Việc sao chép ảnh cũng nằm ngoài giao dịch SQLite nên được theo dõi bằng trạng thái trước và sau thao tác. Giao diện chưa hỗ trợ xóa dự án hoặc đợt, và lược đồ không khai báo xóa dây chuyền; vì vậy báo cáo không coi đây là chức năng đã hoàn thành.''',
32:'''Nhìn từ các chức năng, quản lý dự án và đợt chủ yếu đọc hoặc ghi projects, surveys; khi mở đợt còn đọc images. Nhận dạng và cập nhật đọc ảnh nguồn cùng thiết lập, sau đó ghi images, events và settings của đợt. Đây là nhóm thao tác làm thay đổi thông tin đang sử dụng và lịch sử xử lý.

Xuất ảnh đọc images và tệp nguồn, ghi exports, export_items và bản sao ảnh. Tra cứu lịch sử chỉ đọc các bảng sự kiện và xuất để hiển thị, không ghi thêm lịch sử chỉ vì người dùng xem. Báo cáo đọc dữ liệu của các bảng liên quan, kiểm tra tệp rồi tạo Excel; chưa có bảng riêng để lưu kết quả so sánh.

Cách tổ chức này giúp xác định trách nhiệm của từng môđun khi triển khai. Nếu một số liệu báo cáo không đúng, cần kiểm tra dữ liệu đầu vào và quy tắc tổng hợp thay vì tìm một bảng kết quả cố định. Nếu một đường dẫn xuất không khớp, cần kiểm tra chi tiết xuất của đúng lần thao tác thay vì chỉ xem thông tin ảnh hiện tại.''',
33:'''Giao diện chính tập trung vào công việc xử lý ảnh: chọn thư mục nguồn, chọn nơi lưu, thiết lập tên và kiểm tra từng dòng kết quả. Những trường cần sửa được đặt ngay trên bảng để người dùng có thể đối chiếu nhiều ảnh mà không mở một hộp thoại riêng cho từng dòng. Thanh tiến độ và trạng thái cho biết tác vụ đang chạy hay đã hoàn thành.

Cửa sổ dự án và đợt được tách khỏi bảng ảnh để người dùng xác định phạm vi trước khi làm việc. Hai danh sách có quan hệ phụ thuộc: chọn dự án thì danh sách đợt thay đổi tương ứng. Hộp thoại nhập tên chỉ phục vụ thao tác tạo mới; dữ liệu ảnh được nạp khi người dùng mở đợt đã chọn.

Cửa sổ lịch sử dành cho việc xem lại thông tin đã xảy ra nên sử dụng hai danh sách xử lý và xuất. Các trường đường dẫn thực tế, trạng thái và lỗi cần được giữ rõ để người dùng kiểm tra kết quả của từng ảnh. Cửa sổ này không thay thế bảng hiệu chỉnh thông tin hiện hành.

Hộp thoại báo cáo chỉ yêu cầu đợt tham chiếu nếu người dùng muốn đối chiếu. Giữ tùy chọn Không đối chiếu giúp cùng một chức năng phục vụ cả tổng hợp một đợt lẫn so sánh hai đợt. Sau khi xác định phạm vi, chương trình hỏi nơi lưu Excel và thông báo kết quả tạo tệp.''',
34:'''Với dữ liệu tạo mới, chương trình loại khoảng trắng ở hai đầu rồi kiểm tra tên dự án hoặc đợt có rỗng không. Tên đợt trùng trong cùng dự án bị từ chối bởi ràng buộc duy nhất. Những kiểm tra này được thực hiện trước khi cập nhật danh sách trên giao diện để tránh xuất hiện một đối tượng nhìn như đã tạo nhưng chưa có trong dữ liệu.

Đối với quét ảnh, ứng dụng yêu cầu đã mở một đợt và chọn thư mục nguồn. Các đường dẫn có trong đợt được lọc trước khi chuyển sang OCR, đồng thời cơ sở dữ liệu có ràng buộc chống ghi nhận trùng. Khi đang quét, một số thao tác chuyển phạm vi hoặc xuất báo cáo phải chờ tác vụ hoàn tất để tránh dữ liệu được ghi vào sai đợt.

Đối với xuất ảnh, chương trình cần có thư mục đích và ít nhất một dòng có tên dự kiến. Người sử dụng được xem số lượng và nơi lưu trước khi xác nhận. Kiểm tra này chưa thay thế việc xem nội dung của tên nhập thủ công; phần kiểm tra nghiệp vụ đầu vào vẫn còn cần hoàn thiện.

Đối với đối chiếu, hai đợt phải khác nhau và thuộc cùng dự án. Kiểm tra phạm vi được thực hiện trước tổng hợp, không đợi đến lúc ghi Excel. Khi yêu cầu bị từ chối, chương trình cần thông báo điều kiện chưa đáp ứng để người dùng chọn lại, thay vì tạo một báo cáo có phạm vi không hợp lệ.''',
35:'''Một yêu cầu quan trọng là thông tin ảnh và lịch sử thay đổi phải khớp nhau. Vì vậy, cập nhật ảnh và ghi sự kiện được thực hiện trong cùng giao dịch; lưu lại dữ liệu không đổi không sinh thêm sự kiện. Bản chụp ở sự kiện cũ không được thay bằng giá trị hiện tại khi người dùng mở lịch sử.

Với xuất ảnh, cơ sở dữ liệu được ghi trạng thái Chưa xác nhận trước khi sao chép. Sau mỗi ảnh, chương trình ghi Thành công cùng đường dẫn thực tế hoặc Thất bại cùng lỗi. Tên trùng được xử lý bằng cách tìm hậu tố chưa có. Nếu tệp nguồn đã mất, kết quả cần phản ánh lỗi của ảnh đó, không thông báo rằng toàn bộ tác vụ đã hoàn tất bình thường.

Khi tạo Excel, chuỗi dữ liệu bắt đầu bằng dấu bằng được ghi như văn bản để tránh bị hiểu thành công thức. Lỗi đọc dữ liệu hoặc ghi báo cáo được thông báo cho người dùng; chương trình không báo lưu thành công nếu tệp chưa được tạo xong. Các kiểm soát này hướng đến việc người dùng nhận được kết quả có thể kiểm tra lại, thay vì chỉ thấy một thông báo kết thúc tác vụ.''',
36:'''Tệp data/chainagetag.sqlite3 là nơi lưu sáu bảng dữ liệu nghiệp vụ. Tệp được tạo khi khởi tạo kho dữ liệu, giúp ứng dụng mở lại dự án và đợt ở những lần sử dụng sau. Tệp abbreviations.json có vai trò khác: đây là cấu hình viết tắt hỗ trợ xử lý mã làn, không phải bảng chứa các ảnh khảo sát.

Ảnh nguồn và ảnh kết quả nằm ngoài SQLite. Thư mục nguồn được đọc để nhận dạng và sao chép, còn thư mục kết quả chứa các bản sao mang tên đã chọn. Cơ sở dữ liệu lưu đường dẫn để liên kết thông tin với tệp. Khi người dùng di chuyển ảnh bằng công cụ khác, ứng dụng không tự biết vị trí mới chỉ từ bản ghi đang có.

Tệp .xlsx là đầu ra của chức năng báo cáo và được tạo theo yêu cầu. Trong khi đó, các tệp mô hình EasyOCR là dữ liệu phục vụ bộ nhận dạng, cần có trước khi sử dụng ngoại tuyến. Khi bàn giao, cần phân biệt dữ liệu khảo sát cần sao lưu với các tệp môi trường và mô hình cần chuẩn bị để chạy chương trình.''',
37:'''Môđun main.py chứa lớp App và điều phối các thao tác chính của người dùng. Các hàm bắt đầu quét, nhận kết quả, tạo tên và xuất ảnh được gọi từ đây. Tuy nhiên, phần quản lý dự án, đợt, tự lưu và cửa sổ lịch sử được tách sang project_ui.py thông qua ProjectMixin để tránh đưa toàn bộ xử lý giao diện vào một tệp quá dài.

Môđun ocr_engine.py tập trung vào nhận dạng và trích xuất. Hàm extract_all nhận ảnh cùng cấu hình cần thiết, trả về các trường thông tin và dữ liệu hỗ trợ kiểm tra. Giao diện sử dụng kết quả này để hiển thị, thay vì tự thực hiện các bước đọc chữ. Sự tách biệt cho phép kiểm tra quy tắc nhận dạng mà không phải mở cửa sổ ứng dụng.

Môđun project_store.py quản lý SQLite qua lớp ProjectStore. Những thao tác như save_images, begin_export, finish_item, inventory và compare tập trung việc ghi dữ liệu, lưu lịch sử và tổng hợp theo đợt. Các phần khác gọi những thao tác này thay vì tự xây dựng câu lệnh SQL ở nhiều nơi, giúp giữ quy tắc lưu trữ thống nhất.

Môđun file_renamer.py xử lý danh sách tệp, tên đích và sao chép. Môđun excel_report.py nhận dữ liệu từ kho lưu trữ rồi tạo bảng tính bằng hàm export_report. Hai môđun cùng tạo đầu ra nhưng có trách nhiệm khác nhau: một bên thao tác với ảnh, một bên trình bày dữ liệu tổng hợp thành báo cáo.

AdaptiveTable trong adaptive_table.py hỗ trợ bố trí bảng kết quả, còn launch.ps1 và launch_app.py phục vụ khởi động chương trình trong môi trường đã chuẩn bị. Cách chia môđun này giữ được kiến trúc của một ứng dụng cục bộ, đồng thời làm rõ nơi cần sửa khi thay đổi giao diện, quy tắc OCR hoặc định dạng báo cáo.''',
38:'''Khi người dùng bắt đầu quét, chương trình kiểm tra đợt đang mở và lưu thông tin hiện hành trước. Sau đó, danh sách tệp được lấy từ thư mục nguồn và đối chiếu với các đường dẫn đã ghi nhận. Ảnh đã có được bỏ qua; danh sách còn lại mới trở thành đầu vào của phiên OCR.

Chương trình tạo OCRSession và chạy công việc nhận dạng trong luồng riêng. Với mỗi ảnh, extract_all trả về lý trình, ngày, làn cùng văn bản và thông tin cần kiểm tra. Kết quả được chuyển về luồng giao diện qua after để thêm dòng, tính tên dự kiến và lưu ảnh. Luồng nhận dạng không trực tiếp cập nhật tùy ý các thành phần giao diện.

Kết quả được lưu sau từng ảnh hoàn thành, vì vậy nếu phiên quét bị dừng thì những ảnh đã lưu vẫn có thể mở lại. Tiến độ được cập nhật trong quá trình chạy; khi kết thúc, trạng thái xử lý được trả về bình thường để người dùng tiếp tục sửa hoặc xuất. Việc lưu theo từng ảnh không có nghĩa chương trình tự tiếp tục chính xác từ vị trí dừng, mà giúp giữ phần công việc đã hoàn thành.''',
39:'''Quy trình xuất bắt đầu bằng việc kiểm tra trạng thái ứng dụng và lưu dữ liệu hiện hành. Những dòng có tên dự kiến không rỗng được đưa vào danh sách. Sau khi người dùng xác nhận số lượng và nơi lưu, begin_export kiểm tra phạm vi ảnh rồi ghi lần xuất, bản chụp và trạng thái ban đầu vào cơ sở dữ liệu.

Với từng ảnh, copy_to_folder xác định tên đích chưa tồn tại và tạo bản sao. Kết quả được chuyển cho finish_item để ghi trạng thái và đường dẫn thực tế hoặc lỗi. Cách xử lý từng ảnh giúp lịch sử thể hiện được tác vụ hoàn thành một phần, thay vì chỉ có một giá trị thành công hoặc thất bại cho cả thư mục.

Sau cùng, chương trình tổng hợp số ảnh đã xuất và những trường hợp cần kiểm tra. Nếu việc cập nhật lịch sử thất bại, tác vụ phải dừng vì tiếp tục sao chép sẽ làm tăng số tệp không có kết quả được ghi rõ. Khi đó người dùng cần đối chiếu thư mục đích với lịch sử trước khi xuất lại.''',
42:'''Nhóm kiểm thử lưu trữ kiểm tra việc mở lại và giữ các giá trị đã sửa. Kết quả trong nhật ký cho thấy cùng đường dẫn trong một đợt không tạo thêm ảnh, nhưng cùng tệp ở hai đợt được quản lý bằng hai mã ảnh khác nhau. Trường hợp lưu dữ liệu không đổi cũng được kiểm tra để tránh tạo lịch sử lặp không cần thiết.

Với xuất ảnh, các tình huống được kiểm tra gồm xuất trùng tên, lưu bản chụp, từ chối ảnh ngoài đợt và ghi trạng thái khi có lỗi. Kết quả đã lưu cho thấy lần xuất sau tạo hậu tố _2 khi tên đã tồn tại; thông tin tại lần xuất cũ vẫn được giữ khi dữ liệu ảnh được sửa về sau. Điều này kiểm chứng mối liên hệ giữa tệp kết quả và bản ghi lịch sử trong những trường hợp đã chọn.

Nhóm báo cáo kiểm tra riêng thiếu ảnh, mất tệp, vị trí mới và ảnh thiếu khóa đối chiếu. Yêu cầu đối chiếu cùng đợt hoặc khác dự án bị từ chối. Với báo cáo rỗng, chương trình không tạo số liệu thay thế mà thể hiện chưa có dữ liệu. Chuỗi bắt đầu bằng dấu bằng được ghi như văn bản; các trang, bộ lọc và tiêu đề cố định cũng được kiểm tra.

Đối với OCR và giao diện, bộ kiểm thử có tình huống các ứng viên lý trình mâu thuẫn, tự lưu và quét bổ sung. Kết quả cho thấy chương trình không tùy ý chọn một ứng viên trong trường hợp mâu thuẫn và không quét đè ảnh đã ghi nhận khi bổ sung. Đây là kết quả của những ca kiểm tra cụ thể trong hồ sơ, chưa thay thế đánh giá trên toàn bộ loại ảnh có thể gặp.''',
45:'''So với mục tiêu tổ chức dữ liệu, ứng dụng đã có thể tạo, mở dự án và đợt, lưu thông tin ảnh và khôi phục thiết lập. Người sử dụng có thể tiếp tục một công việc qua nhiều lần mở chương trình. Phần này vẫn giới hạn ở dữ liệu cục bộ; giao diện chưa hỗ trợ sửa, xóa dự án hoặc đồng bộ giữa các máy.

Đối với nhận dạng, chương trình đã kết hợp OCR với trích xuất thông tin và bước hiệu chỉnh của người dùng. Hồ sơ benchmark cho thấy kết quả của các phiên bản đã đo, còn kiểm thử hồi quy kiểm tra những quy tắc xử lý cụ thể. Khả năng nhận dạng vẫn phụ thuộc chất lượng ảnh; vì vậy mục tiêu hỗ trợ giảm nhập liệu đã có cơ sở, nhưng chưa đủ căn cứ để khẳng định thay thế hoàn toàn thao tác kiểm tra thủ công.

Đối với xuất ảnh và truy vết, sản phẩm đã giữ ảnh nguồn, tạo tên tránh trùng và lưu kết quả từng ảnh. Bản chụp dữ liệu giúp tra cứu lại các giá trị đã dùng. Giới hạn còn lại là chưa có cơ chế tự tiếp tục một lần xuất bị gián đoạn và chưa hỗ trợ nhiều tiến trình xuất đồng thời. Cửa sổ lịch sử hiện tra cứu theo đợt, chưa có bộ lọc nâng cao.

Đối với báo cáo, sản phẩm đã tổng hợp một đợt và đối chiếu hai đợt theo lý trình–làn. Kết quả giúp phân biệt chênh lệch số lượng với mất tệp, nhưng không đánh giá chất lượng ảnh hay đủ góc chụp. Phần phân tích và thiết kế đã mô tả các chức năng, dữ liệu và môđun tương ứng với sản phẩm. Những nội dung cần tiếp tục làm là mở rộng dữ liệu kiểm tra, khảo sát người dùng và đo lại OCR khi thay đổi phiên bản.''',
46:'''Trước khi làm việc, người dùng chuẩn bị môi trường và mô hình OCR rồi khởi động ứng dụng. Sau đó, chọn đúng dự án và đợt khảo sát. Việc xác định phạm vi cần thực hiện trước khi quét, vì cùng một thư mục có thể được dùng trong các công việc khác nhau và dữ liệu được lưu theo đợt đang mở.

Người dùng chọn thư mục nguồn và theo dõi quá trình nhận dạng. Chương trình không duyệt đệ quy các thư mục con, nên ảnh cần xử lý phải nằm trong thư mục đã chọn. Khi có kết quả, người dùng mở ảnh gốc để đối chiếu các trường chưa rõ, sửa lý trình, ngày và làn rồi xem lại tên dự kiến sau khi thay đổi quy tắc tạo tên.

Tiếp theo, người dùng chọn thư mục đích và xác nhận xuất. Cần kiểm tra tên thực tế trong lịch sử, vì tên có thể được thêm hậu tố nếu đã tồn tại. Với những ảnh thất bại hoặc chưa xác nhận, cần xem lỗi và tình trạng tệp trước khi xuất lại; không chỉ dựa vào tổng số tệp trong thư mục kết quả.

Sau khi dữ liệu ổn định, người dùng có thể tạo báo cáo cho đợt hiện tại hoặc chọn một đợt tham chiếu. Các mục thiếu khóa, thiếu số lượng và mất tệp cần được đọc riêng để xác định việc cần xử lý. Cuối phiên làm việc, lưu thông tin rồi đóng ứng dụng trước khi sao lưu cơ sở dữ liệu cùng các thư mục ảnh liên quan.''',
47:'''Hồ sơ kiểm chứng gồm tệp moi_truong_va_kiem_thu.json ghi môi trường và số ca kiểm thử, cùng ket_qua_kiem_thu.txt ghi kết quả chi tiết. Các tệp này nằm trong thư mục minh_chung của hồ sơ báo cáo và cho biết căn cứ của phần kiểm thử ngày 11/11/2026.

Các ảnh giao diện 01–07 và tệp Bao_cao_Excel_minh_hoa.xlsx được dùng để minh họa thao tác sản phẩm. Dữ liệu trong đó được chuẩn bị riêng cho minh họa, không phải kết quả của một lần quét OCR mới. Các sơ đồ được lưu trong thư mục bieu_do; bản vẽ của sinh viên được giữ trong bản báo cáo đã biên tập.

Hai tệp comparison_final.json và comparison_holdout.json trong benchmark_results lưu kết quả bộ 80 ảnh và 12 ảnh bổ sung. Khi muốn đo lại, cần dùng đúng bộ ảnh, nhãn và ghi rõ phiên bản chương trình. Kết quả lần đo mới phải được lưu riêng để có thể đối chiếu, không thay thế số liệu cũ mà không ghi nhận điều kiện thay đổi.''',
48:'''Báo cáo giữ năm chương theo bố cục của đề tài. Chương 1 trình bày tổng quan, Chương 2 trình bày lý thuyết và công nghệ. Nội dung khảo sát trong hướng dẫn học phần được đưa vào mục 3.1; phân tích chức năng và dữ liệu được trình bày tiếp ở mục 3.2 và 3.3.

Chương 4 trình bày thiết kế theo hướng chức năng, gồm tổng thể, giao diện, kiểm soát, tệp dữ liệu và chương trình. Chương 5 tập trung vào sản phẩm, giao diện và kết quả thực nghiệm. Kết luận đánh giá công việc đã thực hiện và hướng phát triển, còn tài liệu tham khảo và phụ lục cung cấp nguồn kiểm chứng cùng lược đồ SQL.'''
}

def text(el):return ''.join(el.xpath('.//w:t/text()',namespaces=NS))
def paragraph(value,bold=False):
    p=E.Element(W+'p'); pp=E.SubElement(p,W+'pPr')
    E.SubElement(pp,W+'pStyle',{W+'val':'Normal'})
    E.SubElement(pp,W+'ind',{W+'firstLine':'360'})
    E.SubElement(pp,W+'spacing',{W+'line':'360',W+'lineRule':'exact',W+'after':'100'})
    r=E.SubElement(p,W+'r')
    if bold:E.SubElement(E.SubElement(r,W+'rPr'),W+'b')
    E.SubElement(r,W+'t').text=value
    return p

DESIGN_DISCUSSION=[
('heading2','4.4. Giải thích một số lựa chọn trong thiết kế'),
('Normal','Các chức năng của ChainageTag có thể được triển khai theo nhiều cách. Trong phạm vi đồ án, em lựa chọn phương án phù hợp với quy trình xử lý ảnh cục bộ và khả năng kiểm tra lại kết quả. Phần này giải thích ba quyết định có ảnh hưởng trực tiếp đến cách người dùng làm việc: giữ ảnh nguồn khi xuất, kết hợp dữ liệu quan hệ với JSON và duy trì bước kiểm tra sau OCR.'),
('heading3','4.4.1. Giữ ảnh nguồn và quản lý từng lần xuất'),
('Normal','Nếu đổi tên trực tiếp tệp nguồn, chương trình có thể thực hiện với ít thao tác sao chép hơn, nhưng tên ban đầu sẽ bị thay đổi ngay sau khi xuất. Khi người dùng phát hiện một lý trình đọc sai, việc đối chiếu kết quả với bộ ảnh ban đầu sẽ khó hơn. Vì vậy, luồng xuất trên giao diện của đề tài sử dụng bản sao và giữ nguyên ảnh nguồn. Quyết định này xuất phát từ nhu cầu kiểm tra lại dữ liệu, nhất là khi OCR chưa thể bảo đảm đúng trên mọi ảnh.'),
('Normal','Giữ bản sao cũng làm phát sinh vấn đề mới: một ảnh có thể được xuất nhiều lần với những tên khác nhau. Chẳng hạn, lần đầu người dùng xuất theo lý trình và ngày, lần sau bổ sung mã làn vào tên. Nếu chỉ thống kê thư mục kết quả, hai tệp có thể bị hiểu là hai ảnh khảo sát. Thiết kế giải quyết bằng cách giữ một bản ghi ảnh của đợt và ghi riêng các lần xuất tham chiếu đến ảnh đó. Đây là lý do dữ liệu ảnh và dữ liệu xuất được tách thành những bảng khác nhau.'),
('Normal','Đổi lại, các bản sao làm tăng dung lượng lưu trữ và người dùng cần quản lý thư mục kết quả. Chương trình chưa tự xóa bản xuất cũ hoặc quyết định bản nào cần giữ lại. Khi sử dụng, cần chọn nơi lưu rõ ràng và xem lịch sử trước khi xuất lại nhiều lần. Thiết kế ưu tiên khả năng đối chiếu và giữ dữ liệu gốc, nhưng vẫn cần sự quản lý của người dùng đối với các tệp trên máy.'),
('heading3','4.4.2. Kết hợp các bảng quan hệ với dữ liệu JSON'),
('Normal','Các quan hệ ổn định như dự án có nhiều đợt, đợt có nhiều ảnh và ảnh có nhiều sự kiện được biểu diễn bằng khóa chính, khóa ngoại. Cách làm này giúp chương trình tìm được đúng dữ liệu theo phạm vi và ngăn các bản ghi con tham chiếu đến đối tượng không tồn tại. Những liên kết này là phần cốt lõi của mô hình, nên được thể hiện trực tiếp trong các bảng thay vì đưa tất cả vào một tệp JSON chung.'),
('Normal','Một số thông tin như thiết lập giao diện, kết quả OCR và bản chụp lịch sử được lưu dưới dạng JSON bên trong bảng. Với bản chụp, chương trình có thể giữ cùng một nhóm trường của ảnh tại thời điểm xảy ra thao tác. Khi mở lịch sử, dữ liệu được đọc từ bản chụp đó chứ không lấy lại giá trị mới nhất. Cách lưu này thuận tiện cho phạm vi đồ án, trong đó nhiều trường phục vụ hiển thị và kiểm tra hơn là truy vấn độc lập bằng SQL.'),
('Normal','Hạn chế là cơ sở dữ liệu không tự kiểm tra đầy đủ ý nghĩa của các giá trị bên trong JSON. Chương trình phải đọc, chuẩn hóa và kiểm tra các trường trong Python, chẳng hạn khi tạo khóa lý trình–làn để đối chiếu. Nếu sau này cần lọc số lượng lớn ảnh theo nhiều điều kiện, có thể cân nhắc đưa những thuộc tính được truy vấn thường xuyên thành cột riêng. Đây là hướng điều chỉnh thiết kế, chưa phải thay đổi đã được thực hiện trong phiên bản hiện tại.'),
('heading3','4.4.3. Duy trì bước kiểm tra sau nhận dạng'),
('Normal','Trong bài toán này, một kết quả có đúng khuôn dạng vẫn có thể sai về nội dung. Ví dụ, hai lý trình chỉ khác một chữ số đều có thể khớp quy tắc kmK+M, nhưng thuộc hai vị trí khác nhau. Vì vậy, kiểm tra định dạng không đủ để tự động xác nhận mọi kết quả. Thiết kế giữ văn bản OCR, các ứng viên và lý do cần kiểm tra để người dùng có thêm căn cứ khi đối chiếu với ảnh gốc.'),
('Normal','Bước hiệu chỉnh được đặt trước xuất ảnh nhằm tạo một điểm kiểm tra rõ ràng. Người dùng có thể sửa lý trình, ngày hoặc làn rồi xem tên dự kiến thay đổi như thế nào. Nếu chương trình chưa đọc được lý trình, việc để trống giúp người dùng nhận ra ngay phần cần bổ sung. Cách xử lý này giảm mức tự động hóa ở những ảnh khó, nhưng tránh biến một phỏng đoán chưa đủ căn cứ thành thông tin dùng để đặt tên và đối chiếu.'),
('Normal','Tuy nhiên, có bước kiểm tra không đồng nghĩa người dùng chắc chắn phát hiện mọi lỗi. Giao diện cần hỗ trợ đọc và sửa thuận tiện, còn kết quả đánh giá cần tiếp tục ghi riêng số đúng, số sai được chấp nhận và số chưa đọc được. Trong các phiên bản tiếp theo, việc cải thiện OCR nên đi cùng kiểm tra đầu vào và đo lại trên bộ ảnh có nhãn, thay vì chỉ dựa vào việc một vài ảnh minh họa đã cho kết quả tốt.')
]

def build():
    with zipfile.ZipFile(SOURCE) as z:files={n:z.read(n) for n in z.namelist()}
    root=E.fromstring(files['word/document.xml']); body=root.find('w:body',NS)
    tables=body.findall('w:tbl',NS)
    assert len(tables)==49
    changed=[]
    for idx,table in enumerate(tables):
        if idx in KEEP:continue
        assert idx in PROSE,idx
        cap=table.getprevious()
        assert cap is not None and text(cap).startswith('Bảng '),(idx,text(cap))
        changed.append(text(cap))
        location=body.index(cap)
        body.remove(cap); body.remove(table)
        for offset,value in enumerate(PROSE[idx].split('\n\n')):
            body.insert(location+offset,paragraph(value.strip()))
    # Renumber only retained table captions. Word updates the caption-style TOC.
    counts=defaultdict(int); renumber={}
    for p in body.findall('w:p',NS):
        st=p.find('w:pPr/w:pStyle',NS)
        if st is None or st.get(W+'val')!='TableCaption':continue
        old=text(p); m=re.match(r'Bảng ([\dA-Z]+)\.(\d+)\.',old)
        if not m:continue
        counts[m[1]]+=1
        new=f'Bảng {m[1]}.{counts[m[1]]}.'
        renumber[m[0]]=new
        ts=p.findall('.//w:t',NS)
        ts[0].text=old.replace(m[0],new,1)
        for t in ts[1:]:t.text=''
    # Ordinary paragraphs read as prose rather than a sequence of miniature forms.
    for p in body.findall('w:p',NS):
        pp=p.find('w:pPr',NS)
        st=pp.find('w:pStyle',NS) if pp is not None else None
        style=st.get(W+'val') if st is not None else 'Normal'
        s=text(p)
        if s.startswith('Sản phẩm phù hợp với quy trình xử lý cục bộ trên một máy'):
            ts=p.findall('.//w:t',NS)
            ts[0].text='Sản phẩm hiện phục vụ xử lý ảnh cục bộ trên một máy. Người phụ trách vẫn cần kiểm tra nội dung, góc chụp và chất lượng hồ sơ. Khả năng sử dụng ở quy mô lớn cần được đánh giá thêm về dữ liệu, hiệu năng và phục hồi.'
            for t in ts[1:]:t.text=''
        if style=='Normal' and len(s)>140 and p.find('.//w:drawing',NS) is None:
            if pp is None:pp=E.SubElement(p,W+'pPr')
            ind=pp.find('w:ind',NS)
            if ind is None:ind=E.SubElement(pp,W+'ind')
            ind.set(W+'firstLine','360')
        for t in p.findall('.//w:t',NS):
            if t.text:
                t.text=t.text.replace('Bảng luồng kèm theo cung cấp đầy đủ tên và nội dung dữ liệu.','Phần diễn giải sau sơ đồ làm rõ nội dung dữ liệu trao đổi giữa các chức năng.')
                t.text=t.text.replace('Các luồng C1/C2 chia ra ở ngữ cảnh là hợp của các luồng vào/ra người sử dụng ở mức 1.','Các luồng C1 và C2 ở mức ngữ cảnh bao quát các luồng vào, ra giữa người sử dụng và hệ thống ở mức đỉnh.')
    anchor=next(p for p in body.findall('w:p',NS) if text(p).startswith('CHƯƠNG 5.') and p.find('w:pPr/w:pStyle',NS).get(W+'val').lower()=='heading1')
    at=body.index(anchor)
    for offset,(style,value) in enumerate(DESIGN_DISCUSSION):
        p=paragraph(value)
        if style!='Normal':
            pp=p.find('w:pPr',NS)
            pp.find('w:pStyle',NS).set(W+'val',style)
            pp.remove(pp.find('w:ind',NS))
            pp.remove(pp.find('w:spacing',NS))
        body.insert(at+offset,p)
    normalize_store_names(body)
    files['word/document.xml']=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
    with zipfile.ZipFile(OUT/(NAME+'.docx'),'w',zipfile.ZIP_DEFLATED) as z:
        for n,data in files.items():z.writestr(n,data)
    (OUT/'noi_dung_bien_tap.json').write_text(json.dumps({'tables_before':49,'tables_after':12,'numbered_after':11,'converted':changed,'new_prose_words':sum(len(s.split()) for s in PROSE.values())},ensure_ascii=False,indent=2),encoding='utf-8')
    print('BUILT',OUT/(NAME+'.docx'),flush=True)

def normalize_store_names(body):
    names={'D1':'Dự án','D2':'Đợt khảo sát','D3':'Thông tin ảnh',
           'D4':'Lịch sử xử lý','D5':'Lịch sử xuất ảnh','D6':'Tệp ảnh trên máy'}
    overrides={
      'Quy ước kho dữ liệu:': 'Các kho dữ liệu trên biểu đồ được ghi bằng tên đầy đủ: Dự án, Đợt khảo sát, Thông tin ảnh, Lịch sử xử lý, Lịch sử xuất ảnh và Tệp ảnh trên máy. Phần diễn giải sử dụng thống nhất các tên này để thuận tiện đối chiếu với hình. Năm kho đầu lưu thông tin nghiệp vụ trong SQLite; kho Tệp ảnh trên máy chứa các tệp ảnh nguồn và bản sao.',
      'Trong các DFD, D1': 'Kho Dự án chứa mã, tên và thời điểm tạo dự án. Kho Đợt khảo sát lưu dự án sở hữu, tên đợt và thiết lập làm việc. Khi mở một đợt, chương trình cần đọc cả hai kho để xác định đúng phạm vi và khôi phục cấu hình đã dùng.',
      'D3 là kho': 'Kho Thông tin ảnh lưu đường dẫn, tên gốc, lý trình, ngày, làn, tên dự kiến và thông tin OCR, tương ứng với bảng images. Kho này không chứa nội dung ảnh. Tệp ảnh thực tế thuộc kho Tệp ảnh trên máy, gồm các ảnh nguồn và bản sao trên hệ thống tệp. Sự phân biệt này giải thích vì sao một bản ghi ảnh có thể vẫn tồn tại dù tệp tại đường dẫn đã lưu không còn.',
      'D4 là kho': 'Kho Lịch sử xử lý tương ứng với bảng events. Mỗi sự kiện cho biết thời điểm, thao tác và thông tin ảnh ở lần ghi nhận hoặc chỉnh sửa. Kho Lịch sử xuất ảnh được triển khai bằng hai bảng exports và export_items để tách thông tin chung của một lần xuất khỏi kết quả của từng ảnh.',
      'Như vậy, một kho nghiệp vụ trên DFD': 'Một kho nghiệp vụ trên DFD không nhất thiết tương ứng với đúng một bảng cơ sở dữ liệu. Kho Lịch sử xuất ảnh cần hai bảng, còn kho Tệp ảnh trên máy nằm ngoài SQLite. Khi triển khai cần xác định rõ nơi lưu thông tin nghiệp vụ và nơi lưu tệp ảnh thực tế; tên kho trên sơ đồ thể hiện vai trò của dữ liệu trong hệ thống.',
      'D6 là kho tệp': None,
      'Tên dữ liệu được ghi trực tiếp trên từng mũi tên. U': 'Tên dữ liệu được ghi trực tiếp trên từng mũi tên. Tác nhân Người dùng và các kho dữ liệu được nhận biết bằng tên trên hình; khi một tên được vẽ lặp lại, các ký hiệu đó vẫn chỉ cùng một tác nhân hoặc kho dữ liệu.',
    }
    count=0
    for p in body.findall('.//w:p',NS):
        old=text(p); s=old
        for prefix,replacement in overrides.items():
            if s.startswith(prefix) and replacement is not None:
                s=replacement; break
        s=s.replace('mã tác nhân và kho lặp lại vẫn chỉ cùng đối tượng',
                    'tác nhân và kho dữ liệu có cùng tên vẫn chỉ cùng một đối tượng')
        s=re.sub(r'\s*\(D[1-6]\)', '',s)
        s=re.sub(r'\bD1\s*[–—-]\s*D3\b','các kho Dự án, Đợt khảo sát và Thông tin ảnh',s)
        s=re.sub(r'\bD1\s*[–—-]\s*D6\b','sáu kho dữ liệu đã nêu',s)
        s=re.sub(r'\bbản ghi (D[1-6])\b',lambda m:'bản ghi trong kho '+names[m[1]],s)
        s=re.sub(r'\bD[1-6]\b',lambda m:'kho '+names[m[0]],s)
        s=re.sub(r'\b([Kk])ho kho\b',r'\1ho',s)
        s=s.replace('các kho các kho','các kho').replace('các kho sáu kho dữ liệu đã nêu','sáu kho dữ liệu đã nêu')
        s=s.replace('Kho Tệp ảnh trên máy là kho tệp thuộc phạm vi tài nguyên mà ứng dụng sử dụng.',
                    'Kho Tệp ảnh trên máy thuộc phạm vi tài nguyên mà ứng dụng sử dụng.')
        s=re.sub(r'(^|[.!?] )kho ',lambda m:m[1]+'Kho ',s)
        s=s.replace('Các luồng C1 và C2 ở mức ngữ cảnh','Các luồng dữ liệu vào và ra ở mức ngữ cảnh')
        s=s.replace('luồng C1/C2','luồng dữ liệu vào và ra')
        if s==old:continue
        assert p.find('.//w:drawing',NS) is None
        if p.find('.//w:hyperlink',NS) is not None or p.find('.//w:fldChar',NS) is not None:
            ts=p.findall('.//w:t',NS)
            ts[0].text=s
            for t in ts[1:]:t.text=''
            count+=1
            continue
        # Preserve paragraph properties and bookmarks; retain bold field labels.
        for r in list(p.findall('w:r',NS)):p.remove(r)
        label=re.match(r'^(Mục đích|Đầu vào|Xử lý|Đầu ra): ',s)
        parts=[(s[:label.end()],True),(s[label.end():],False)] if label else [(s,False)]
        for value,bold in parts:
            r=E.SubElement(p,W+'r')
            if bold:E.SubElement(E.SubElement(r,W+'rPr'),W+'b')
            t=E.SubElement(r,W+'t'); t.text=value
            t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
        count+=1
    assert not re.search(r'\bD[1-6]\b',' '.join(body.xpath('.//w:t/text()',namespaces=NS)))
    print('Standardized store names in',count,'paragraphs.',flush=True)

def render():
    base.OUT=OUT; base.NAME=NAME; base.render()

if __name__=='__main__':
    if '--render' in sys.argv:render()
    else:build()
