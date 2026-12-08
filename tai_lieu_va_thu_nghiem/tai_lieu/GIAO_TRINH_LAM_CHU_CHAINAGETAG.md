# Từ con số 0 đến làm chủ ChainageTag

**Giáo trình tự học và luyện bảo vệ dự án — đối chiếu mã nguồn ngày 24/10/2026.**

Bạn không cần biết lập trình trước khi bắt đầu. Mục tiêu là tự giải thích được chương trình, lần theo được giá trị của biến, nhận ra được lỗi và tự làm lại được những phần chính. Đọc xong một lần chưa đồng nghĩa với thành thạo: hãy làm bài tập và nói lại bằng lời của mình.

Tài liệu nói về ứng dụng **ChainageTag trong thư mục mã nguồn này**. Hai tệp Word sẵn có mang đề tài khác, không được dùng làm căn cứ mô tả chương trình. Số liệu thực nghiệm được ghi rõ nguồn và phạm vi ở chương 16.

**Cách sử dụng:** bắt đầu ở chương 0, rồi học lần lượt chương 1–12; dùng chương 13–18 để thực hành và kiểm tra; luyện chương 19–21 trước buổi bảo vệ. Mỗi lần học chỉ cần hiểu một khái niệm và làm được ví dụ của nó. Trong bản HTML, nhấp mục lục để đến bài; nhấn **Ctrl+F** để tìm tên hàm, **Ctrl+P** để in hoặc lưu PDF. Chỉ cần trình duyệt để đọc tài liệu, không cần Internet.

**Bản giải thích mở rộng ngày 26/10/2026:** bổ sung ví dụ từng bước và cách phân biệt thuật ngữ. Các ví dụ ghi “minh họa” dùng để học, không phải kết quả chạy OCR trên ảnh thật hay số đo mới.

[TOC]

## 0. Bắt đầu từ đâu khi chưa hiểu các khái niệm?

### 0.1. Đừng bắt đầu bằng việc học thuộc tên hàm

Hãy tưởng tượng bạn đang mở một ảnh tên `IMG_001.jpg`. Bạn nhìn thấy chữ “Km45+500”, ngày “28 July 2026” và “Làn 1 trái tuyến”. Bạn muốn đặt tên ảnh sao cho lần sau chỉ nhìn tên cũng biết nội dung.

Nếu làm bằng tay, bạn **nhìn ảnh → đọc chữ → chọn thông tin cần dùng → viết tên mới → lưu bản sao**. Chương trình chia công việc đó thành các bước tương ứng. Tên kỹ thuật chỉ là cách gọi chính xác từng bước:

| Việc bạn làm bằng tay | Tên trong lập trình | Đầu ra của bước đó |
| --- | --- | --- |
| Nhìn vùng có chữ trên ảnh | Phát hiện vùng chữ | Tọa độ vùng chữ |
| Đọc xem chữ ghi gì | OCR, nhận dạng chữ | Chuỗi `"Km45+500"` |
| Tách km và mét từ dòng chữ | Phân tích chuỗi, hay parsing | Phần km là 45, phần mét là 500 |
| Viết các kết quả về cùng một kiểu | Chuẩn hóa, hay normalization | `"km45+500"` |
| Đối chiếu để quyết định có dùng kết quả không | Kiểm chứng | Giá trị được chấp nhận, hoặc cần kiểm tra |
| Ghép lý trình, ngày và làn thành tên | Tạo tên tệp | Chuỗi `"km45+500_28-07-2026_L1TT.jpg"` |
| Tạo bản sao mang tên đó | Ghi tệp | Một tệp ảnh thật trong thư mục kết quả |

Đây là bản đồ khái niệm. Luồng thực tế có bước thử lại và trả về sớm; chương 8–9 giải thích các nhánh ấy. Trước mắt, hãy nhớ **mỗi bước nhận một thứ và tạo ra một thứ khác**.

### 0.2. Bốn thứ nhìn giống nhau nhưng khác nhau

1. **Ảnh có chữ:** các chấm màu tạo hình chữ. Máy tính chưa có sẵn chuỗi `"Km45+500"` chỉ vì mắt ta đọc được nó.
2. **Chuỗi chữ OCR:** dữ liệu văn bản có thể tìm kiếm, tách và nối. Chuỗi này có thể đọc sai ảnh, ví dụ thành `"Km45+800"`.
3. **Thông tin đã trích xuất:** chương trình đã xác định chuỗi nào là lý trình, chuỗi nào là ngày, chuỗi nào là làn. Mỗi mục được gọi là một **trường dữ liệu**.
4. **Tên mới và tệp mới:** tên mới ban đầu chỉ là một chuỗi trong bộ nhớ. Phải thực hiện thao tác sao chép thì mới có tệp mới trên ổ đĩa.

**Tự kiểm tra:** bảng đã hiện tên mới nhưng bạn chưa bấm lưu. Thư mục kết quả đã có bản sao ảnh chưa? **Đáp án:** riêng việc tạo tên trên bảng chưa tạo bản sao; bản sao được tạo trong bước lưu.

### 0.3. Học mỗi khái niệm bằng năm câu hỏi

Với một từ mới, hãy trả lời: **Nó là gì? Vì sao cần nó? Ví dụ nhỏ nhất là gì? Trong dự án nó nằm ở đâu? Nó khác thứ dễ nhầm ở điểm nào?** Nếu mới đọc định nghĩa mà chưa trả lời được ví dụ, hãy dừng lại ở khái niệm đó.

Ví dụ với **hàm**: đó là một nhóm lệnh được đặt tên; cần để gọi lại cùng một cách xử lý; `simple_name("km45+500")` trả `"km45+500.jpg"`; dự án có `build_new_filename`; hàm tạo tên khác hàm lưu ảnh vì giá trị trả về và tác động của chúng khác nhau.

Lượt đọc đầu chỉ cần chương 1, 2, 4 và 7 để hiểu dữ liệu, câu lệnh và OCR. Ở chương 4, nếu phần cú pháp vẫn khó, bắt đầu bằng ví dụ từng dòng ở mục 4.10, rồi đọc các mục 4.11–4.14 trước khi quay lại tra cú pháp. Ở chương 7, mục 7.5–7.7 giải thích bằng hình dung và số nhỏ. Lượt tiếp theo đọc chương 5–11 để nối thành luồng chạy. Những công thức ngưỡng, cách chia cột và số liệu đánh giá có thể học sau khi bạn đã kể được một ảnh đi qua chương trình như thế nào.

## 1. Hiểu bài toán trước khi nhìn code

### 1.1. Người dùng đang gặp vấn đề gì?

Một kỹ sư có hàng trăm ảnh hiện trường. Tên ảnh như `IMG_001.jpg` không nói ảnh được chụp ở đâu trên tuyến đường. Trên ảnh có thể có chữ:

```text
28 July 2026
Làn 1 trái tuyến
Km45+500
```

Nếu đổi tên bằng tay, người dùng phải mở từng ảnh, đọc chữ, rồi gõ tên. ChainageTag hỗ trợ đọc chữ và đề xuất:

```text
km45+500_28-07-2026_L1TT.jpg
```

Giải nghĩa:

| Thành phần | Ý nghĩa |
| --- | --- |
| `km45+500` | Lý trình: vị trí tại km 45 cộng 500 m tính theo mốc tuyến; không phải phép cộng hai số cùng đơn vị |
| `28-07-2026` | Ngày được lấy từ metadata ảnh nếu đọc được, nếu không thì lấy từ chữ OCR |
| `L1TT` | Làn 1 trái tuyến theo quy ước viết tắt |
| `.jpg` | Phần mở rộng của tệp ảnh |

“Trái/phải tuyến” phải hiểu theo quy ước nghiệp vụ của tuyến đường, không tự suy ra từ phía trái/phải của bức ảnh.

### 1.2. Đầu vào, xử lý, đầu ra

```text
Thư mục ảnh JPG/JPEG/PNG + bảng viết tắt + lựa chọn người dùng
                              ↓
Đọc ảnh → OCR → kiểm tra lý trình → tách ngày/làn → tạo tên dự kiến
                              ↓
Hiển thị bảng → người dùng đối chiếu/sửa → xác nhận lưu
                              ↓
Các bản sao ảnh mang tên mới trong thư mục kết quả
```

Điểm phải nhớ: nút **Lưu ảnh đã đổi tên** gọi hàm sao chép. Ảnh nguồn giữ nguyên trong luồng giao diện hiện tại. Có hàm đổi tên tại chỗ trong dự án nhưng nút này không dùng nó.

### 1.3. Quy tắc nghiệp vụ đang có

1. Luồng tạo tên tự động cần lý trình; không có lý trình thì chưa tạo được tên.
2. Ngày và làn đường là thành phần tùy chọn; có thể tắt bằng ô chọn.
3. Kết quả không rõ phải để người dùng kiểm tra, không đoán lý trình theo ảnh trước.
4. Tên đích trùng thì thử hậu tố `_2`, `_3`…
5. Khi chọn nguồn, mặc định nơi lưu là thư mục con `đã_đổi_tên`.
6. Chỉ đọc tệp trong thư mục vừa chọn, không tự quét các thư mục con.

**Phân biệt ý định và mức kiểm soát thực tế:** người dùng có thể sửa trực tiếp ô “Tên mới”. Khi lưu, code chỉ lấy những ô tên mới không rỗng, chưa kiểm tra lại đầy đủ quy tắc lý trình. Vì vậy, “lý trình bắt buộc” là quy tắc của luồng tạo tên tự động, chưa phải ràng buộc tuyệt đối của mọi tên nhập tay.

**Tự kiểm tra:** đóng tài liệu và nói trong 30 giây: ai dùng chương trình, họ đưa vào gì, chương trình làm gì, kết quả ở đâu?

## 2. Những khái niệm máy tính cần biết từ đầu

### 2.1. Tệp, thư mục, đường dẫn

**Tệp/file** là một đơn vị dữ liệu lưu trên ổ đĩa. **Thư mục/folder** chứa tệp hoặc thư mục khác. **Đường dẫn/path** chỉ vị trí của chúng.

```text
D:\Tài liệu học\Đồ án\Test1\main.py
└ ổ đĩa       └ các thư mục       └ tên tệp
```

Đường dẫn tuyệt đối bắt đầu từ vị trí gốc của ổ đĩa. Đường dẫn tương đối như `assets/chainagetag.ico` phải được hiểu từ một vị trí nền. **Thư mục làm việc hiện tại** và **thư mục chứa file Python** có thể khác nhau.

Trong `main.py`, `os.path.dirname(__file__)` tìm thư mục của chính file mã nguồn. Nhờ vậy, bảng viết tắt không bị tìm nhầm chỉ vì bạn khởi động chương trình từ nơi khác.

Phần mở rộng không tự biến đổi nội dung: đổi tên `.jpg` thành `.png` không phải chuyển đổi ảnh JPEG sang PNG. Chương trình sao chép dữ liệu ảnh, không mã hóa lại ảnh thành định dạng khác.

### 2.2. Mã nguồn, Python, thư viện

- **Mã nguồn/code:** các câu lệnh con người viết, chẳng hạn nội dung `main.py`.
- **Python:** ngôn ngữ dùng để viết chương trình; cũng thường được dùng để gọi chương trình thông dịch thực thi mã đó.
- **Trình thông dịch/interpreter:** phần mềm đọc và thực thi chương trình Python.
- **Thư viện/library:** mã người khác đã xây dựng để mình dùng lại, ví dụ EasyOCR.
- **Module:** đơn vị mã có thể `import`, thường là một file `.py`.
- **Package:** gói tổ chức nhiều module và tài nguyên.
- **Dependency:** thành phần chương trình cần để chạy; cài một gói có thể kéo theo các gói phụ thuộc.

Ví dụ thực tế: bạn viết quy tắc chọn vùng ảnh, kiểm tra kết quả và đặt tên; EasyOCR cung cấp khả năng nhận dạng chữ. Không phải cứ dùng thư viện là toàn bộ chương trình do thư viện làm thay.

### 2.3. RAM, ổ đĩa, CPU, GPU

| Khái niệm | Hiểu đơn giản | Liên hệ dự án |
| --- | --- | --- |
| Ổ đĩa | Nơi giữ tệp sau khi tắt máy | Mã nguồn, ảnh, mô hình tải về |
| RAM | Bộ nhớ làm việc khi chương trình chạy | Ảnh đang xử lý, bảng kết quả, Reader OCR |
| CPU | Bộ xử lý thực hiện tính toán | Reader hiện được cấu hình `gpu=False` |
| GPU | Bộ xử lý phù hợp với nhiều phép tính song song | Không được bật trong cấu hình Reader hiện tại |
| Tiến trình/process | Một chương trình đang chạy | Phiên Python mở ChainageTag |
| Luồng/thread | Một dòng thực thi trong tiến trình | Luồng giao diện và luồng quét OCR |

Đóng ứng dụng sẽ mất bảng kết quả đang giữ trong RAM; các bản sao đã lưu trên ổ đĩa vẫn còn. Dự án chưa có chức năng lưu và khôi phục cả phiên làm việc.

### 2.4. Terminal và môi trường Python

Terminal là cửa sổ nhập lệnh. PowerShell là một bộ xử lý lệnh trên Windows. Lệnh PowerShell và lệnh Python là hai loại khác nhau.

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' -B main.py
```

Đọc: dùng `&` để chạy chương trình ở đường dẫn trong dấu nháy; `-B` không ghi tệp bytecode `.pyc`; `main.py` là file cần chạy. `-B` không có nghĩa là chạy nhanh hơn hoặc tắt OCR.

Một máy có thể có nhiều Python. Cài thư viện vào Python A rồi chạy Python B vẫn có thể báo thiếu thư viện. Vì vậy nên dùng `đường_dẫn_python -m pip ...` để gắn việc cài thư viện với đúng Python.

**Môi trường ảo** là môi trường có bộ thư viện riêng cho dự án. `.venv` và `venv` là tên thư mục thường gặp. Anaconda cũng có thể cung cấp môi trường Python. Không cần tạo lại môi trường nếu môi trường đang dùng đã chạy tốt.

### 2.5. Ghép các khái niệm máy tính thành một tình huống

Bạn nhấp biểu tượng để mở app. Mã nguồn đang nằm trên **ổ đĩa**. **Trình thông dịch Python** thực hiện các câu lệnh trong mã nguồn. Khi chương trình mở ảnh, dữ liệu cần xử lý được đưa vào **RAM**. **CPU** thực hiện tính toán. Khi bấm lưu, dữ liệu bản sao được ghi ra **ổ đĩa**.

Có thể hình dung ổ đĩa như tủ hồ sơ, RAM như mặt bàn đang làm việc, CPU như người thực hiện các phép tính. Phép ví von này giúp phân biệt vai trò: có nhiều chỗ trên bàn không có nghĩa người làm việc tính nhanh hơn, cũng như tăng RAM không tự bảo đảm OCR chạy nhanh hơn.

**Một chương trình đang chạy** là một tiến trình. Bên trong tiến trình ChainageTag có luồng xử lý giao diện và luồng làm OCR. Hai luồng cùng phục vụ ứng dụng đó. Trong mã hiện tại, luồng OCR lần lượt xử lý từng ảnh; việc có luồng nền giúp giao diện phản hồi trong khi quét, chưa có nghĩa nhiều ảnh được OCR đồng thời.

### 2.6. Phân biệt ngôn ngữ, thư viện, module và môi trường

Hãy đọc câu `from file_renamer import copy_to_folder` thành: “Từ module `file_renamer`, lấy hàm `copy_to_folder` để dùng”. Trong dự án, module đó được viết trong tệp `file_renamer.py`. `import` cho phép dùng mã; nó không sao chép ảnh ngay tại dòng này.

**Python là ngôn ngữ** quy định cách viết `if`, `for`, `def`. **Thư viện** cung cấp những khả năng viết sẵn: Pillow đọc và xử lý ảnh, EasyOCR nhận dạng chữ, CustomTkinter dựng giao diện. **Package** là cách tổ chức mã thành gói có thể chứa các module; “thư viện” nói về chức năng dùng lại, còn “package” nói về cách tổ chức. Hai từ có liên quan nhưng không phải mọi cách dùng đều thay thế được nhau.

**Môi trường Python** là nơi có trình chạy Python và bộ thư viện mà nó dùng. Ví dụ có hai hộp dụng cụ A và B: cất EasyOCR vào A không làm EasyOCR tự xuất hiện trong B. Đó là lý do máy đã cài thư viện mà chương trình vẫn có thể báo thiếu nếu chạy bằng Python khác.

**Tự kiểm tra:** bạn sửa nội dung `main.py` nhưng chưa chạy lại app. Cửa sổ đang mở có tự thực hiện mã mới không? **Đáp án:** trong cách khởi động hiện tại, cần đóng và mở lại ứng dụng để chạy phiên bản mã vừa sửa; file đã lưu và tiến trình đang chạy là hai thứ khác nhau.

## 3. Bản đồ dự án: file nào làm gì?

| File/nhóm file | Vai trò | Khi nào cần đọc |
| --- | --- | --- |
| `main.py` | Giao diện, nhận thao tác, gọi OCR, tạo dòng kết quả, lưu ảnh | Hiểu luồng sử dụng |
| `ocr_engine.py` | OCR, kiểm chứng lý trình, trích xuất ngày/làn, tạo tên | Hiểu thuật toán |
| `file_renamer.py` | Liệt kê ảnh, tránh trùng tên, sao chép/đổi tên | Hiểu tác động lên tệp |
| `adaptive_table.py` | Bảng co giãn cột, cuộn, tên rút gọn, tooltip | Hiểu hiển thị |
| `abbreviations.json` | Cấu hình cách viết tắt làn/hướng | Thay quy ước nghiệp vụ |
| `run.bat` | Gọi bộ khởi động PowerShell | Mở ứng dụng |
| `launch.ps1` | Tìm Python phù hợp, chạy ứng dụng hoặc tạo shortcut | Điều tra lỗi khởi động |
| `launch_app.py` | Chạy `main.py`, ghi lỗi khởi động ra log | Khi nhấp biểu tượng mà app lỗi |
| `create_shortcut.bat` | Gọi chức năng tạo shortcut | Tạo biểu tượng Desktop |
| `install.bat` | Gọi `pip install` các thư viện chính | Tham khảo cách cài; chưa bảo đảm đúng môi trường |
| `assets/chainagetag.ico` | Biểu tượng ứng dụng | Đổi hình biểu tượng |
| `test_ocr_regressions.py` | Kiểm thử có khẳng định kết quả mong đợi | Kiểm tra logic sau khi sửa |
| `test_ocr.py`, `test_ocr2.py`, `debug*.py` | Script chẩn đoán, một số gắn đường dẫn máy cụ thể | Xem OCR trên ảnh thực tế |
| `benchmark_ocr.py` | Chạy đo một engine trên bộ ảnh | Đo chất lượng/tốc độ |
| `benchmark_compare.py` | Đối chiếu hai phiên bản engine | Đo trước/sau thay đổi |
| `benchmark_ground_truth.json` | Nhãn đúng dùng để chấm | Hiểu đánh giá |
| `benchmark_results/` | Báo cáo đo, ảnh ghép kiểm tra, mã baseline | Đối chiếu bằng chứng |
| `compare_ocr.ipynb`, `SoSanhOCR.ipynb` | Thí nghiệm so sánh EasyOCR/Tesseract | Phần nghiên cứu, không phải đường chạy GUI |
| `__pycache__/` | Bytecode Python sinh ra | Không phải nơi sửa mã nguồn |
| `.git/` | Dữ liệu quản lý phiên bản | Không sửa thủ công |

Ứng dụng desktop hiện không có máy chủ web, đăng nhập hay cơ sở dữ liệu SQL. JSON là file cấu hình/báo cáo trong dự án; không tự đồng nghĩa với một hệ quản trị cơ sở dữ liệu.

Các notebook chạy theo từng ô lệnh, có biến tồn tại trong phiên notebook. Kết quả có thể phụ thuộc thứ tự chạy các ô. Muốn tái lập thí nghiệm, phải kiểm tra cấu hình, dữ liệu và chạy lại theo đúng thứ tự. Hàm cùng tên trong notebook có thể khác hàm trong `ocr_engine.py`.

**Bài tập:** nếu muốn đổi màu nút, sửa quy tắc viết tắt, sửa cách đọc ngày và sửa tránh trùng tên, lần lượt tìm file nào?

**Đáp án:** `main.py`; `abbreviations.json` và logic tra cứu khi cần; `ocr_engine.py`; `file_renamer.py`.

## 4. Python căn bản qua chính dữ liệu của dự án

**Lối đọc cho người mới:** mục 4.10 có một đoạn code được giải thích từng dòng; mục 4.11–4.14 giải thích các khái niệm bằng tình huống cụ thể. Bạn có thể bắt đầu ở đó, rồi dùng mục 4.1–4.9 để tra từng ký hiệu gặp trong code.

### 4.1. Biến và kiểu dữ liệu

Biến là tên gắn với một giá trị. Dấu `=` là gán; dấu `==` là hỏi hai giá trị có bằng nhau không.

```python
chainage = "km45+500"     # str: chuỗi ký tự
count = 3                 # int: số nguyên
confidence = 0.92         # float: số thực
processing = False        # bool: đúng/sai
date = None               # chưa có giá trị
```

`"3"` là chuỗi; `3` là số. `"3" + "2"` ra `"32"`; `3 + 2` ra `5`. `None` khác `"None"`: cái sau chỉ là bốn ký tự. `""` là chuỗi rỗng.

Python phân biệt chữ hoa/thường: `date` và `Date` là hai tên khác nhau. Chú thích sau `#` giúp người đọc; không phải lệnh xử lý.

### 4.2. Bốn kiểu chứa nhiều giá trị

```python
lines = ["28 July 2026", "Làn 1 trái tuyến", "Km45+500"]  # list
pair = (True, "D:/ket_qua/anh.jpg")                       # tuple
candidates = {"km45+500", "km45+500"}                    # set
info = {"chainage": "km45+500", "date": None}            # dict
```

| Kiểu | Tính chất cần nhớ | Chỗ dùng |
| --- | --- | --- |
| `list` | Có thứ tự, cho phép trùng, sửa được | Dòng OCR, `self.rows` |
| `tuple` | Có thứ tự, không gán lại từng phần tử | Cặp `(ok, result)` |
| `set` | Giữ giá trị phân biệt, không dựa vào thứ tự | Tập ứng viên lý trình |
| `dict` | Tra giá trị bằng khóa | `info["chainage"]`, dữ liệu một dòng |

Chỉ số list bắt đầu từ 0: `lines[0]` là ngày, `lines[2]` là lý trình. `lines[0:2]` lấy hai phần tử đầu, không lấy vị trí 2. `lines[-1]` là phần tử cuối.

Hai chuỗi giống nhau trong set chỉ còn một giá trị. Nhưng hai lần OCR đọc giống nhau vẫn phải được lưu trong list `observations` để đếm sự hỗ trợ. Đây là lý do code cần cả list lẫn set.

`info["missing"]` gây `KeyError` nếu thiếu khóa. `info.get("missing")` trả `None`; `info.get("missing", [])` trả `[]` khi khóa không tồn tại.

### 4.3. Điều kiện và thụt lề

```python
if not chainage:
    new_name = None
else:
    new_name = chainage + ".jpg"
```

Nếu `chainage` rỗng hoặc `None`, nhánh đầu chạy. Các dòng thụt vào thuộc khối điều kiện. Python dùng thụt lề để xác định cấu trúc; không được căn lề tùy ý như soạn văn bản.

Các giá trị như `None`, `False`, `0`, `""`, `[]` được coi là sai khi kiểm tra điều kiện. Đây là cách `if date:` quyết định có thêm ngày hay không.

```python
date = exif_date or ocr_date
```

`or` trả toán hạng đầu nếu nó có giá trị đúng theo điều kiện; nếu không, trả toán hạng thứ hai. Nó không luôn trả `True/False`. Trong `extract_all`, nếu EXIF có ngày thì không gọi `extract_date(lines)` ở vế sau.

`and` cần các điều kiện cùng đúng; `or` cần ít nhất một điều kiện đúng; `not` đảo đúng/sai. `and` được ưu tiên trước `or`; khi giải thích một công thức dài nên tự thêm ngoặc để hiểu rõ.

### 4.4. Vòng lặp và biến đếm

```python
files = ["a.jpg", "b.jpg"]
for i, path in enumerate(files):
    print(i, path)
```

In ra `0 a.jpg`, rồi `1 b.jpg`. Chỉ số nội bộ bắt đầu từ 0, nhưng giao diện dùng `i+1` để người dùng thấy ảnh số 1, số 2.

`continue` bỏ phần còn lại của lượt hiện tại và sang lượt tiếp theo. `break` thoát vòng lặp. `return` kết thúc cả hàm. `while True` lặp đến khi gặp `return`, `break` hoặc lỗi; trong `get_unique_path`, nó thử tên đến khi tìm được tên chưa tồn tại.

### 4.5. Hàm: đầu vào → thao tác → đầu ra

```python
def simple_name(chainage, ext=".jpg"):
    if not chainage:
        return None
    return chainage + ext

result = simple_name("km45+500")
```

`def` định nghĩa hàm. `chainage` và `ext` là tham số; `"km45+500"` là đối số truyền vào khi gọi. `ext=".jpg"` là giá trị mặc định. `return` đưa kết quả về nơi gọi. `print` chỉ in ra, không thay cho `return`.

Định nghĩa hàm chưa chạy thân hàm. `simple_name` là đối tượng hàm; `simple_name(...)` mới là gọi hàm. Phân biệt này rất quan trọng khi gắn nút giao diện.

Một hàm có thể trả tuple:

```python
ok, result = (True, "D:/ket_qua/anh.jpg")
```

Python tách hai phần tử vào hai biến. Trong app, `ok, result = copy_to_folder(...)` dùng đúng cách này.

### 4.6. Thao tác chuỗi thường gặp

| Lệnh | Kết quả/ý nghĩa |
| --- | --- |
| `"  KM45+500  ".strip()` | `"KM45+500"`, bỏ khoảng trắng hai đầu |
| `"JPG".lower()` | `"jpg"` |
| `"7".zfill(2)` | `"07"` |
| `"_".join(["km45+500", "L1TT"])` | `"km45+500_L1TT"` |
| `f"km{45}+{50:03d}"` | `"km45+050"` |
| `text.replace("O", "0")` | Tạo chuỗi mới thay chữ O bằng số 0 |

Chuỗi không bị sửa tại chỗ bởi `.strip()` hay `.lower()`: phải dùng giá trị trả về. `:03d` nghĩa là biểu diễn số nguyên với tối thiểu 3 chữ số, đệm 0 bên trái; không cắt bỏ chữ số nếu số dài hơn.

### 4.7. Cú pháp ngắn trong code

```python
values = {value for value, confidence in observations}
```

Đọc: duyệt từng cặp trong `observations`, lấy `value`, đưa vào set. Bản viết dài:

```python
values = set()
for value, confidence in observations:
    values.add(value)
```

```python
ok_count = sum(1 for r in rows if r["new_name"])
```

Đọc: với mỗi dòng có tên mới không rỗng, đóng góp 1; cộng lại. `lambda` là hàm ngắn không đặt tên, ví dụ `lambda: var.get()` tương đương một hàm không tham số trả `var.get()`.

`*args` thu nhiều đối số vị trí; `**kwargs` thu các đối số có tên. Trong callback `lambda *_: ...`, tác giả nhận rồi bỏ qua các đối số sự kiện không cần dùng.

### 4.8. Import, ngoại lệ và mở tệp

```python
import json
from pathlib import Path

try:
    with open("abbreviations.json", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError as e:
    print(e)
```

`import` cho phép dùng mã trong module. Khi import lần đầu trong một tiến trình, các câu lệnh ở mức module cũng được thực hiện. `with` giúp đóng tài nguyên đúng lúc. `encoding="utf-8"` giúp đọc tiếng Việt đúng cách.

**Ngoại lệ/exception** là thông báo luồng chạy gặp lỗi. `try/except` cho phép xử lý lỗi. Bắt lỗi không tự làm thao tác thất bại trở thành thành công: chương trình cần trả trạng thái hoặc thông báo rõ.

Trong `extract_all`, lỗi được ghi vào trường `error`. Trong `copy_to_folder`, lỗi được trả thành `(False, thông_báo)`. Trong `main.py`, phần nạp JSON ở đầu file chưa có `try/except` riêng, nên JSON hỏng có thể làm app không khởi động.

### 4.9. Lớp, đối tượng, self và kế thừa

Hãy tưởng tượng một “phiên quét” có dữ liệu và hành động. **Lớp/class** mô tả kiểu đối tượng đó; **đối tượng/instance** là một phiên cụ thể được tạo ra.

```python
class ScanState:
    def __init__(self):
        self.count = 0

    def add_one(self):
        self.count += 1

s = ScanState()
s.add_one()
print(s.count)  # 1
```

`__init__` khởi tạo dữ liệu. `self` là đối tượng đang được thao tác. `self.count` giữ trạng thái giữa các lần gọi phương thức. Biến cục bộ trong hàm thường chỉ tồn tại trong lần gọi đó.

`class App(ctk.CTk)` nghĩa là `App` kế thừa khả năng của cửa sổ `CTk`. `super().__init__()` khởi tạo phần lớp cha. `OCRLines(list)` kế thừa list để vừa chứa các dòng chữ, vừa mang thêm `chainage`, `candidates`, `reason`.

`self.rows.append(row_data)` giữ tham chiếu tới chính dict đó. Khi `_add_row` thêm `var_chainage` vào dict, dữ liệu trong `self.rows` cũng nhìn thấy thay đổi. Đây không phải hai bản sao độc lập.

**Bài tập dự đoán:** `x = {"name": "a"}; y = x; y["name"] = "b"` thì `x["name"]` là gì? **Đáp án:** `"b"`, vì cả hai tên cùng trỏ tới một dict.

### 4.10. Đọc một đoạn Python thật chậm, từng dòng một

Nếu các mục trên vẫn khó, hãy dùng ví dụ độc lập này. Đây là mã minh họa cách tạo tên, chưa phải toàn bộ logic của ứng dụng:

```python
def make_name(chainage, date=None):
    if not chainage:
        return None
    parts = [chainage]
    if date:
        parts.append(date)
    return "_".join(parts) + ".jpg"

new_name = make_name("km45+500", "28-07-2026")
print(new_name)
```

Trước hết, `def` đăng ký cách làm mang tên `make_name`; phần thụt vào chưa chạy. Đến dòng `new_name = make_name(...)`, Python gọi hàm và thực hiện thân hàm:

| Bước | Câu lệnh đang xét | Điều xảy ra với lần gọi này |
| --- | --- | --- |
| 1 | Nhận đối số | `chainage` nhận `"km45+500"`; `date` nhận `"28-07-2026"` |
| 2 | `if not chainage` | Chuỗi lý trình có nội dung, nên điều kiện sai; bỏ qua `return None` |
| 3 | `parts = [chainage]` | Tạo list có một phần tử: `["km45+500"]` |
| 4 | `if date` | Ngày có nội dung, nên chạy dòng thụt vào bên dưới |
| 5 | `parts.append(date)` | List thành `["km45+500", "28-07-2026"]` |
| 6 | `"_".join(parts)` | Nối các phần tử, chèn `_` giữa chúng: `"km45+500_28-07-2026"` |
| 7 | `return ... + ".jpg"` | Thêm đuôi ảnh rồi đưa chuỗi về nơi gọi; hàm kết thúc |
| 8 | `new_name = ...` | Tên biến `new_name` được gắn với chuỗi vừa trả về |
| 9 | `print(new_name)` | Hiển thị `km45+500_28-07-2026.jpg` trong cửa sổ lệnh |

Gọi `make_name("km45+500")` thì `date` dùng mặc định `None`: bước thêm ngày bị bỏ qua, kết quả là `"km45+500.jpg"`. Gọi `make_name(None)` thì hàm kết thúc ngay ở `return None`; các dòng tạo list và nối chuỗi không chạy.

**Điều cần hiểu:** `None` là kết quả biểu thị chưa có tên; `print` chỉ hiển thị; đoạn mã này chưa tạo bất kỳ tệp ảnh nào.

### 4.11. Biến, giá trị, kiểu dữ liệu và cấu trúc chứa dữ liệu

Trong `count = 3`, **biến** là tên `count`, **giá trị** là `3`, **kiểu** của giá trị là `int`. Khi viết `count = count + 1`, Python đọc giá trị cũ 3 ở bên phải, tính ra 4, rồi gắn tên `count` với 4. Đây là thao tác cập nhật, không phải phương trình toán học “count bằng count cộng một”.

Kiểu dữ liệu quyết định thao tác có ý nghĩa gì. Chuỗi `"45"` dùng để biểu diễn chữ số dưới dạng văn bản; số `45` dùng để tính toán. `int("45")` chuyển chuỗi hợp lệ thành số; `str(45)` chuyển số thành chuỗi. Không thể lấy `int("km45+500")` trực tiếp: phải tách phần cần chuyển trước.

Khi cần giữ nhiều thông tin, chọn cấu trúc theo cách sẽ dùng:

| Nhu cầu | Cấu trúc phù hợp trong ví dụ | Cách đọc một giá trị |
| --- | --- | --- |
| Giữ các dòng chữ theo thứ tự OCR | `lines = ["ngày", "làn", "lý trình"]` — list | `lines[0]` lấy `"ngày"`; 0 là vị trí đầu |
| Trả hai kết quả gắn với nhau | `result = (True, "D:/out/a.jpg")` — tuple | `ok, path = result` tách lần lượt thành hai biến |
| Biết có bao nhiêu lý trình khác nhau | `values = {"km45+500", "km45+500"}` — set | `len(values)` là 1 vì giá trị trùng chỉ giữ một |
| Giữ thông tin có tên trường | `info = {"chainage": "km45+500", "date": None}` — dict | `info["chainage"]` tra bằng khóa, không tra vị trí |

**Khóa/key** là tên dùng để tra trong dict; **giá trị/value** là dữ liệu được tìm thấy. Trong ví dụ, `"chainage"` là khóa, `"km45+500"` là giá trị. Tên khóa không tự phân tích ảnh: code phải tính kết quả rồi đặt vào trường đó.

**Tự kiểm tra:** hai lần OCR cùng đọc `km45+500` có phải hai ứng viên khác nhau không? **Đáp án:** có hai lần quan sát nhưng chỉ một giá trị ứng viên. List giúp giữ hai lần quan sát; set giúp đếm giá trị phân biệt.

### 4.12. Hàm, phương thức, lớp và đối tượng khác nhau ở đâu?

**Hàm** là một cách xử lý được đặt tên. **Lớp** mô tả một loại đối tượng có dữ liệu và cách xử lý đi kèm. **Đối tượng** là một trường hợp cụ thể của lớp. **Phương thức** là hàm được định nghĩa trong lớp, thường thao tác trên dữ liệu của đối tượng đó.

Dùng lại lớp `ScanState` ở mục 4.9:

```python
a = ScanState()
b = ScanState()
a.add_one()
a.add_one()
print(a.count)  # 2
print(b.count)  # 0
```

`ScanState` là lớp; `a` và `b` là hai đối tượng khác nhau. `count` là **thuộc tính**, tức dữ liệu gắn với mỗi đối tượng. `add_one` là phương thức. Khi gọi `a.add_one()`, `self` trong phương thức chỉ đối tượng `a`, nên tăng `a.count`. Giá trị của `b.count` vẫn là 0.

Trong dự án, `session = OCRSession()` tạo một đối tượng giữ bố cục của một lượt quét. `session.learn(...)` ghi lại bố cục phù hợp; `session.read(...)` dùng bố cục đã giữ để thử đọc ảnh mới. Dùng đối tượng giúp dữ liệu và các thao tác cần dữ liệu đó ở cùng một chỗ.

**Kế thừa** nghĩa là tạo lớp mới dựa trên lớp có sẵn. `OCRLines(list)` có thể giữ các phần tử như list, đồng thời giữ thêm thuộc tính như `.chainage`. Đây là lý do một giá trị vừa chứa các dòng chữ vừa có thể chứa quyết định “lý trình chưa được chấp nhận”.

### 4.13. Tham số, đối số, trả về và tác động của hàm

Trong `def simple_name(chainage, ext=".jpg")`, `chainage` và `ext` là **tham số**, tức các tên nhận dữ liệu. Trong `simple_name("km45+500", ".png")`, hai chuỗi là **đối số**, tức dữ liệu cụ thể đưa vào lần gọi. Có thể hình dung tham số là ô trống trên phiếu, đối số là nội dung điền vào ô.

**Giá trị trả về** là thứ người gọi nhận được qua `return`. **Tác động** là thay đổi xảy ra khi hàm chạy: cập nhật một list, đổi giao diện hoặc ghi tệp. Hai việc này cần hỏi riêng. `build_new_filename(...)` trả chuỗi tên; `copy_to_folder(...)` vừa tạo bản sao trên ổ đĩa, vừa trả cặp trạng thái và đường dẫn hoặc thông báo lỗi.

**Biến cục bộ** là tên dùng trong phạm vi hàm. Trong ví dụ `make_name`, `parts` phục vụ lần gọi đó. **Trạng thái của đối tượng** như `self.rows` được giữ để các phương thức dùng qua nhiều lần thao tác. **Biến mức module** như `_reader` được dùng để giữ Reader giữa các lần gọi OCR trong tiến trình.

### 4.14. Ngoại lệ và JSON qua một lỗi cụ thể

**JSON** là cách viết dữ liệu có cấu trúc vào tệp văn bản. Ví dụ `{"Làn 1 trái tuyến": "L1TT"}` mô tả một cặp khóa–giá trị. Khi đọc JSON bằng `json.load`, Python tạo cấu trúc dữ liệu để code tra cứu. JSON không tự chạy quy tắc và không tự đọc ảnh.

Giả sử code định mở `abbreviations.json` nhưng tệp không tồn tại. Python phát sinh **ngoại lệ** `FileNotFoundError`. Các lệnh tiếp theo trong khối `try` bị bỏ qua, rồi Python tìm `except` phù hợp để xử lý. Nếu không có nơi bắt lỗi, lỗi có thể làm thao tác hoặc chương trình dừng.

`try/except` giống việc chuẩn bị một cách phản hồi khi công việc thất bại. Nó không làm tệp bị mất tự xuất hiện. Vì thế khi đọc `except`, hãy tìm xem code báo lỗi, trả `None`, trả trạng thái thất bại hay bỏ qua; những cách ấy có hậu quả khác nhau.

## 5. Khởi động chương trình: chuyện gì xảy ra trước khi thấy cửa sổ?

### 5.1. Đường chạy từ biểu tượng hoặc run.bat

```text
run.bat / shortcut
      ↓
launch.ps1: tìm Python có các module cần thiết
      ↓
pythonw.exe (hoặc python.exe) chạy launch_app.py
      ↓
đổi thư mục làm việc về thư mục dự án
      ↓
runpy.run_path(...main.py..., run_name="__main__")
      ↓
import → đọc JSON → App() → mainloop()
```

`launch.ps1` ưu tiên môi trường `.venv`, `venv`, môi trường Conda và một số vị trí Python thông dụng. Nó bỏ qua alias WindowsApps có thể mở Store. Bước dò dùng `find_spec` để xem module có thể được tìm thấy; chưa bảo đảm mọi module thực sự import và hoạt động thành công.

`pythonw.exe` chạy ứng dụng không kèm cửa sổ console. Nếu cần nhìn lỗi trực tiếp, chạy bằng `python.exe` trong PowerShell. `launch_app.py` ghi lỗi khởi động vào `%LOCALAPPDATA%\ChainageTag\startup.log` và hiện thông báo.

Shortcut là lối tắt trỏ tới bộ khởi động. Nó không chứa toàn bộ chương trình và không biến dự án thành bộ cài độc lập. Di chuyển thư mục dự án có thể làm shortcut cũ không còn đúng.

### 5.2. Điểm bắt đầu ở main.py

```python
if __name__ == "__main__":
    app = App()
    app.mainloop()
```

Khi chạy file như chương trình chính, `__name__` là `"__main__"`. Khi import bằng tên module thông thường, khối này không chạy. Nhờ vậy, import `main` không tự tạo cửa sổ bằng đoạn cuối file, dù các câu lệnh mức module phía trên vẫn chạy.

`App()` tạo đối tượng, thiết lập biến trạng thái và dựng giao diện. `mainloop()` bắt đầu vòng xử lý sự kiện: chờ bấm nút, gõ chữ, kéo cửa sổ; gọi hàm tương ứng khi sự kiện tới.

### 5.3. Khi nào mô hình OCR được nạp?

Trong `ocr_engine.py`, `_reader` ban đầu là `None`. `get_reader()` chỉ tạo Reader khi chưa có:

```python
if _reader is None:
    import easyocr
    _reader = easyocr.Reader(["vi", "en"], gpu=False, verbose=False)
return _reader
```

Đây là **khởi tạo khi cần** và **tái sử dụng đối tượng**. Không tạo mô hình mới cho từng ảnh. `global _reader` cho phép hàm gán lại biến mức module. Chỉ đọc biến toàn cục thì không nhất thiết phải khai báo `global`; gán lại trong hàm mới cần ở đây.

Reader hỗ trợ tiếng Việt và tiếng Anh, chạy CPU. EasyOCR có thể tự tải dữ liệu mô hình nếu máy chưa có; cần chuẩn bị mô hình trước buổi trình diễn. Khi thư viện và mô hình đã có, luồng nhận dạng được viết trong dự án xử lý tại máy. Xem [API EasyOCR](https://www.jaided.ai/easyocr/documentation/) về cấu hình Reader và tải mô hình.

Đừng nói “mở app là chưa có gì nặng”: code tương thích ở đầu `ocr_engine.py` vẫn thử import Torch/Torchvision. Nạp Reader trì hoãn không có nghĩa toàn bộ import đều nhẹ.

## 6. Từ nút bấm đến một dòng kết quả

### 6.1. Sự kiện và callback

```python
command=self._start_scan
```

Câu này giao cho nút một hàm để gọi sau. Nếu viết `command=self._start_scan()`, Python gọi hàm ngay khi dựng nút rồi dùng giá trị trả về làm `command`; đó thường là sai ý định.

**Callback** là hàm được gọi khi một sự kiện xảy ra. `_pick_folder`, `_start_scan`, `_rename_all` là các callback của nút. Dấu `_` đầu tên hàm là quy ước đánh dấu dùng nội bộ, không phải khóa cấm truy cập.

### 6.2. Khi chọn thư mục

`_pick_folder()` mở hộp chọn. Nếu người dùng hủy, không có đường dẫn nên không thay đổi. Nếu chọn thành công, hàm lưu đường dẫn, đặt nơi xuất mặc định, xóa bảng cũ, bật nút quét, tắt nút lưu và đưa tiến độ về 0.

`StringVar` là biến có thể liên kết với giao diện. `.get()` đọc giá trị; `.set(...)` cập nhật. `BooleanVar` giữ trạng thái bật/tắt ô chọn. Một chuỗi Python thông thường không tự thông báo cho ô nhập khi nó bị gán lại; biến Tk hỗ trợ cơ chế liên kết này.

### 6.3. Khi bấm quét

`_start_scan()` thực hiện theo thứ tự:

1. Nếu `self.processing` đang đúng thì thoát, tránh khởi động thêm lượt quét.
2. Đọc thư mục nguồn; nếu thiếu thì báo.
3. Gọi `get_image_files(folder)`; nếu danh sách rỗng thì báo.
4. Xóa bảng, vô hiệu hóa nút quét và nút lưu.
5. Đặt `processing=True`, lưu thời điểm bắt đầu bằng `time.perf_counter()`.
6. Tạo một luồng nền chạy `_scan_worker(files)`.

`args=(files,)` là tuple có một phần tử. Dấu phẩy làm nó thành tuple; `(files)` chỉ là biểu thức trong ngoặc.

### 6.4. Vì sao cần luồng nền?

Vòng sự kiện của giao diện phải liên tục xử lý thao tác và vẽ lại cửa sổ. Nếu OCR chạy lâu ngay trong callback nút, giao diện sẽ chậm phản hồi. Luồng nền nhận phần việc OCR; cập nhật giao diện được lên lịch bằng `self.after(...)`.

```python
self.after(0, self._add_row, i, row_data)
```

Nghĩa là đề nghị vòng sự kiện gọi `_add_row(i, row_data)` khi có thể. `0` không cam kết thực hiện ngay tại dòng này. `after` không phải tạo một luồng OCR mới.

Tkinter gắn với vòng sự kiện và mô hình luồng của Tcl/Tk; gọi từ luồng khác có điều kiện và giới hạn, đặc biệt lúc đóng cửa sổ. Bản hiện tại dùng `after` từ worker; cách cải tiến là worker đẩy kết quả vào hàng đợi, luồng giao diện tự lấy bằng lịch `after`. Xem [mô hình luồng của Tkinter](https://docs.python.org/3/library/tkinter.html#threading-model).

`daemon=True` nghĩa là luồng này không giữ tiến trình sống khi chỉ còn các luồng daemon. Không phải cơ chế tạm dừng, lưu tiến độ hay hủy an toàn. App chưa có nút hủy quét.

**Một luồng OCR xử lý từng ảnh nối tiếp** trong vòng `for`. Không có chuyện code Python này tạo một luồng cho mỗi ảnh. Torch có thể dùng nhiều luồng tính toán nội bộ trên CPU; đó là tầng khác.

### 6.5. Worker xử lý một ảnh thế nào?

```text
Tạo OCRSession một lần cho cả lượt quét
      ↓
Với mỗi img_path:
  lên lịch cập nhật tiến độ
  info = extract_all(..., session=session)
  ext = phần mở rộng viết thường
  new_name = build_new_filename(...)
  tạo dict row_data
  thêm dict vào self.rows
  lên lịch _add_row(i, row_data)
      ↓
Lên lịch _scan_done(total)
```

`row_data` gồm dữ liệu ảnh, kết quả OCR, tên dự kiến, lý do cần kiểm tra, các ứng viên và chỗ giữ biến giao diện. `_add_row` tạo các ô và gắn biến vào dict đó. Đây là cầu nối từ dữ liệu xử lý sang phần hiển thị.

Lần tạo tên trong worker chưa áp dụng hai ô chọn ngày/làn. `_scan_done()` gọi `_rebuild_names()` để áp dụng định dạng đang chọn cho toàn bộ bảng. Vì vậy khi giải thích kết quả cuối cùng phải nhắc cả bước kết thúc.

### 6.6. Sửa lý trình và sửa tên mới khác nhau

Khi gõ vào ô lý trình, `trace_add("write", callback)` gọi `_compute_name`. Hàm đọc lý trình từ `StringVar`, chuẩn hóa sơ bộ, lấy ngày/làn sẵn có, xét các ô chọn rồi ghi lại tên mới.

Khi gõ trực tiếp ô tên mới, callback được gắn chỉ yêu cầu bảng bố trí lại. Nó không phân tích tên để cập nhật ngược lý trình, ngày hoặc làn. Nếu sau đó đổi lý trình hoặc bật/tắt thành phần tên, tên nhập tay có thể bị ghi đè bởi tên tính lại.

Ô ngày và làn là nhãn hiển thị, chưa phải ô sửa trực tiếp. Người dùng có thể điều chỉnh tên mới, nhưng điều đó không thay đổi dữ liệu ngày/làn gốc trong dòng.

### 6.7. Diễn lại sự kiện, callback và luồng bằng một lần bấm nút

**Sự kiện/event** là việc vừa xảy ra: người dùng bấm nút Quét. **Vòng sự kiện/event loop** là cơ chế tiếp nhận và xử lý những việc như vậy. **Callback** là hàm được đăng ký để phản ứng: ở đây là `_start_scan`.

Trình tự dễ hình dung:

```text
Bạn bấm Quét
    → vòng sự kiện gọi _start_scan
    → _start_scan khởi động luồng OCR rồi trả về
    → giao diện tiếp tục xử lý thao tác
    → luồng OCR đọc một ảnh và có row_data
    → after lên lịch đưa row_data lên bảng
    → vòng sự kiện thực hiện _add_row khi xử lý tới lịch đó
```

**Worker** chỉ phần làm công việc được giao; trong app, `_scan_worker` chạy trong luồng nền. **Lên lịch** nghĩa là yêu cầu làm sau khi vòng sự kiện có thể xử lý, không đồng nghĩa lời gọi đã hoàn thành ngay. Vì vậy `after(0, ...)` không có nghĩa kết quả được vẽ xong sau đúng 0 mili giây.

**Trạng thái/state** là dữ liệu mô tả ứng dụng ở thời điểm đó. `processing=True` biểu thị đang quét; `self.rows` chứa các dòng kết quả. Khi đọc code giao diện, hãy tự hỏi “thao tác này đổi trạng thái nào?” rồi mới hỏi “nút nào đổi màu?”.

**Tự kiểm tra:** `command=self._start_scan` có quét ngay khi dựng nút không? **Đáp án:** không; nó đưa hàm cho nút gọi khi bấm. Cặp ngoặc `()` mới yêu cầu gọi hàm ngay trong biểu thức.

## 7. Ảnh số và OCR: hiểu đủ để giải thích thuật toán

### 7.1. Ảnh là một bảng điểm ảnh

Một ảnh rộng 1.000, cao 800 có 800.000 điểm ảnh, gọi là pixel. Ảnh RGB dùng ba kênh đỏ, lục, lam; ảnh xám `L` ở đây dùng một mức sáng 0–255, với 0 là đen và 255 là trắng.

Tọa độ gốc nằm ở góc trên trái. `x` tăng sang phải, `y` tăng xuống dưới. `img.size` là `(width, height)`, còn mảng ảnh NumPy thường có chiều `(height, width, channels)`. Nhầm hai thứ này sẽ cắt sai vùng.

```python
img.crop((left, top, right, bottom))
```

Đây là thứ tự tọa độ Pillow. Riêng `horizontal_list` dùng trong `OCRSession` lưu `[x_min, x_max, y_min, y_max]`. Hai cách biểu diễn không giống nhau; hãy nhìn API đang được gọi.

### 7.2. EXIF và xoay ảnh

EXIF là metadata, tức dữ liệu mô tả kèm theo ảnh: có thể có thời gian, hướng xoay và thông số máy ảnh. Chữ ngày viết trên ảnh là pixel; ngày EXIF là metadata. Chúng có thể khác nhau hoặc một bên bị thiếu.

`ImageOps.exif_transpose(source)` điều chỉnh hướng pixel theo thông tin Orientation nếu cần. Sau đó `.convert("RGB")` đưa ảnh về dạng màu thống nhất. Thao tác này được dùng trên ảnh trong bộ nhớ để OCR; file nguồn không được lưu đè. Xem [Pillow: exif_transpose](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.exif_transpose).

### 7.3. Hai việc khác nhau trong OCR

1. **Phát hiện chữ/detection:** tìm chữ nằm ở vùng nào của ảnh.
2. **Nhận dạng/recognition:** biến pixel trong vùng chữ thành chuỗi ký tự.

Kết quả chi tiết mà code xử lý có dạng:

```python
(box, text, confidence)
# Ví dụ minh họa:
([[20, 20], [250, 20], [250, 60], [20, 60]], "Km45+500", 0.95)
```

`box` có bốn điểm bao vùng chữ. `text` là chuỗi OCR đọc ra. `confidence` là điểm tin cậy do mô hình trả về. `0.95` không có nghĩa đã chứng minh chính xác 95% với mọi ảnh của dự án.

EasyOCR là phần mô hình học từ dữ liệu có sẵn. Mã dự án không chứa quy trình tự huấn luyện mạng OCR. Regex, luật kiểm chứng, bố cục và ghép tên là phần xử lý do chương trình tổ chức quanh kết quả mô hình.

Nếu thầy hỏi sâu về học máy: **huấn luyện** là điều chỉnh tham số mô hình từ dữ liệu; **suy luận** là dùng tham số đã học để dự đoán trên đầu vào mới. Dự án đang dùng suy luận. Không nói mình đã huấn luyện CNN/RNN nếu không có mã và bằng chứng thực hiện.

### 7.4. Các lệnh OCR thực sự được dùng

`_read_region()` gọi `readtext` để đọc vùng ảnh, yêu cầu kết quả chi tiết, không gộp thành đoạn văn, đặt `canvas_size=640`, rồi sắp xếp kết quả theo tọa độ từ trên xuống, từ trái sang.

`recognize` được gọi khi đã có vùng chữ hoặc các tọa độ để đọc. `allowlist` giới hạn bộ ký tự; `blocklist` loại một số ký tự. `greedy` chọn phương án cục bộ tốt nhất trong giải mã; `beamsearch` giữ nhiều hướng ứng viên hơn để tìm kết quả. Trong code, xác minh lý trình dùng greedy; đọc lại làn trong cache có nhánh dùng beamsearch. Các tùy chọn này được mô tả trong [API EasyOCR](https://www.jaided.ai/easyocr/documentation/).

`canvas_size=640` không có nghĩa file gốc bị đổi thành ảnh 640×640 hoặc ký tự bị giới hạn ở 640 chữ. Đây là cấu hình kích thước xử lý ở bước phát hiện; file ảnh nguồn giữ nguyên.

### 7.5. Pixel, kênh màu, mảng và vùng cắt bằng số nhỏ

**Pixel** là một điểm ảnh. **Kênh màu/channel** là một thành phần dùng biểu diễn màu của điểm đó. Với ảnh RGB 8 bit, pixel `(255, 0, 0)` biểu diễn màu đỏ, `(255, 255, 255)` biểu diễn trắng. Ảnh xám chỉ cần một mức sáng cho mỗi pixel.

**Mảng/array** là cấu trúc lưu các giá trị theo nhiều chiều. Hãy tưởng tượng ảnh xám nhỏ có 3 hàng và 4 cột:

```text
          x=0  x=1  x=2  x=3
y=0        20   20  245  245
y=1        20   80  220  245
y=2        20   20   20   20
```

Ảnh có chiều rộng 4, chiều cao 3. `img.size` sẽ là `(4, 3)`, nhưng mảng xám có hình dạng `(3, 4)` vì ghi số hàng trước số cột. Vị trí `(x=2, y=1)` có mức sáng 220. Cắt bằng Pillow với `(left=1, top=0, right=3, bottom=2)` lấy cột 1–2 và hàng 0–1: rộng `3−1=2`, cao `2−0=2`. Biên phải và dưới là biên kết thúc, không lấy thêm cột 3 hoặc hàng 2.

**ROI** là vùng ảnh mình muốn tập trung xử lý, ví dụ góc trên phải. **Bounding box** là khung bao một đối tượng, ví dụ riêng dòng `Km45+500`. ROI có thể chứa nhiều box. **Crop** là thao tác lấy dữ liệu vùng ảnh đó thành một ảnh nhỏ để xử lý.

### 7.6. OCR, mô hình, huấn luyện và suy luận

**OCR** là công việc biến hình chữ trong ảnh thành văn bản. Khi mắt bạn thấy chữ “5”, máy chỉ nhận các giá trị pixel. **Mô hình** là hệ thống tính toán đã có các tham số giúp đưa ra dự đoán từ dữ liệu đầu vào. Trong dự án, EasyOCR cung cấp mô hình đã học sẵn.

**Huấn luyện/training** là dùng dữ liệu để điều chỉnh các tham số ấy, tương tự quá trình luyện đọc qua nhiều ví dụ. **Suy luận/inference** là dùng mô hình đã học để đọc một ảnh mới. ChainageTag đang dùng bước suy luận. Hàm `OCRSession.learn` có chữ “learn” nhưng chỉ ghi nhớ tọa độ bố cục; nó không huấn luyện lại mô hình OCR.

**Phát hiện** trả lời “chữ ở đâu?”, còn **nhận dạng** trả lời “đó là chữ gì?”. Một box có thể nằm đúng vị trí nhưng chữ vẫn bị đọc sai. Ngược lại, một dòng bị bỏ sót ở bước phát hiện thì chưa có vùng tương ứng để nhận dạng theo đường chạy đó.

**Confidence** là điểm mô hình gán cho kết quả đọc. **Độ chính xác đo được** cần ảnh đã biết đáp án để so sánh. Ví dụ một kết quả có confidence 0.95 vẫn có thể đọc `3` thành `8`; chỉ khi đối chiếu ảnh mới biết đúng hay sai. Không chuyển điểm 0.95 thành lời khẳng định “ảnh này chắc chắn đúng 95%”.

### 7.7. Tiền xử lý và hậu xử lý nằm trước hay sau chữ?

**Tiền xử lý** thay đổi cách biểu diễn ảnh trước một lần nhận dạng: xoay đúng hướng, cắt vùng, đổi ảnh xám, tạo ảnh theo ngưỡng sáng. **Hậu xử lý** làm việc với kết quả đã đọc: tách ngày, sửa cách biểu diễn ký tự theo quy tắc, kiểm tra lý trình, ghép tên.

Trong dự án, quá trình có thể lặp: đọc chữ lần đầu → xử lý lại vùng ảnh → đọc lại → so sánh các kết quả. “Trước” và “sau” ở đây tính theo từng lần nhận dạng, không có nghĩa toàn chương trình chỉ có đúng một bước trước và một bước sau.

**Tự kiểm tra:** regex có tự đọc được chữ trong file JPG không? **Đáp án:** không; regex xét chuỗi văn bản. OCR tạo chuỗi từ pixel trước, rồi regex mới tìm mẫu trong chuỗi.

## 8. Lần theo run_ocr và cache vị trí

### 8.1. Đường chạy không dùng được cache

`run_ocr(image_path, session)` mở ảnh, chỉnh hướng EXIF, chuyển RGB rồi thử đọc theo vị trí đã học. Nếu không dùng được cache, nó chuẩn bị hai vùng:

1. Vùng góc trên phải: từ `x = 0.42 × chiều rộng` đến mép phải, từ mép trên đến `y = 0.40 × chiều cao`.
2. Toàn bộ ảnh, làm phương án dự phòng.

Ví dụ ảnh 1.000×800: vùng đầu là `(420, 0, 1000, 320)`, rộng 580 và cao 320. Tỷ lệ diện tích là `0.58 × 0.40 = 23.2%`, không phải 40% diện tích ảnh.

Với mỗi vùng, code đọc chữ, lưu các dòng chữ và chọn những box “có vẻ là lý trình”. Nếu có hơn 3 box nghi là lý trình, trả kết quả cần kiểm tra. Nếu có box, từng box được `_verify_chainage` kiểm chứng.

- Chỉ có một **giá trị được chấp nhận phân biệt**: trả giá trị đó.
- Có box nghi là lý trình nhưng chưa kết luận được hoặc có nhiều giá trị được chấp nhận: trả cần kiểm tra ngay.
- Không có box nghi lý trình trong vùng đầu: mới tiếp tục tới vùng toàn ảnh.

**Điểm dễ nói sai:** không phải “vùng đầu OCR không chắc thì luôn quét toàn ảnh”. Có ứng viên nhưng mâu thuẫn là một nhánh trả về sớm. Hai vùng là tối đa ở vòng dò vùng; bên trong mỗi vùng vẫn có thể có nhiều lần đọc để xác minh.

### 8.2. Hai loại tái sử dụng khác nhau

| Đối tượng | Giữ lại cái gì? | Phạm vi |
| --- | --- | --- |
| `_reader` | Mô hình OCR đã nạp | Trong tiến trình Python |
| `OCRSession` | Kích thước ảnh, tọa độ vùng ngày/làn/lý trình, thống kê cache | Một lượt quét |

Cache là giữ thứ có thể tái sử dụng để tiết kiệm xử lý. `OCRSession` không lấy ngày/làn/lý trình của ảnh trước điền sang ảnh sau.

### 8.3. learn học gì?

`session.learn(img, items, offset, km_item)` chỉ cố ghi nhớ bố cục khi đã có box lý trình được chấp nhận trong nhánh phù hợp. Nó tìm một dòng ngày và một dòng làn. Nếu detector tách làn thành nhiều mảnh, code thử tìm hàng phía trên lý trình và ghép vùng của các mảnh.

`offset` đổi tọa độ của ảnh cắt về tọa độ ảnh gốc: nếu crop bắt đầu ở x=420 thì x=20 trong crop tương ứng x=440 trên ảnh. Code thêm khoảng đệm và kiểm tra các mép phải không lệch quá 12% chiều rộng ảnh, rồi mới lưu `size` và `boxes`.

Đây là luật bố cục phù hợp dạng chữ phủ trên ảnh đang nghiên cứu. Nó không phải một thuật toán hiểu mọi bố cục tài liệu.

### 8.4. read kiểm tra thế nào?

`session.read(img)` yêu cầu có tọa độ đã học và kích thước ảnh khớp. Sau đó đọc lại ngày/làn trên **ảnh hiện tại**, kiểm tra dấu hiệu chữ phù hợp. Nếu làn chưa đọc được, có thể cắt bớt chiều cao box và đọc lại. Vùng lý trình được cắt theo vị trí học, phát hiện và xác minh lại chữ hiện tại.

Các lý do cache không dùng được gồm `no_layout`, `box_count`, `anchors`, `km_position`. `layout_misses` đếm từng lý do; trả `None` để `run_ocr` dò vùng như bình thường.

Nếu cache đọc được cấu trúc nhưng lý trình vẫn không chắc, nó trả một `OCRLines` với `chainage=None`; `run_ocr` nhận đối tượng này và trả luôn. Cần phân biệt **không có kết quả cache** (`None`) với **kết quả cache yêu cầu kiểm tra** (`OCRLines` có lý trình rỗng).

`layout_hits` tăng khi đi đến cuối nhánh đọc cache, kể cả khi lý trình chưa được chấp nhận. Nó là thống kê sử dụng nhánh, không phải số ảnh OCR đúng.

### 8.5. Cache, fallback và khởi tạo khi cần qua hai ảnh liên tiếp

Giả sử ảnh A và B cùng kích thước, cùng đặt ba dòng thông tin ở góc trên phải. Ảnh A ghi `km45+500`, ảnh B ghi `km45+600`.

Ở ảnh A, chương trình tìm vùng chữ và có thể lưu tọa độ ba dòng vào `OCRSession` nếu đủ điều kiện. Sang ảnh B, nó thử đọc tại các tọa độ đó **trên pixel của B**. Đó là **cache vị trí**: giữ thông tin giúp bớt công việc tìm kiếm lặp lại. Nội dung `km45+500` không được lấy làm đáp án của B.

Nếu B có kích thước khác, cache vị trí không dùng được; `run_ocr` quay về đường dò vùng. Đó là **fallback**, tức phương án dự phòng khi điều kiện của đường trước không đạt. Nếu cache đã trả một kết quả yêu cầu kiểm tra thì `run_ocr` trả kết quả ấy luôn; không phải mọi kết quả trống đều kích hoạt dò toàn ảnh.

**Khởi tạo khi cần/lazy initialization** nói về thời điểm tạo Reader: chưa cần OCR thì `_reader` vẫn chưa được tạo bởi `get_reader`; lần đầu cần thì tạo, những lần sau dùng lại. Việc này khác cache vị trí: một bên giữ công cụ nhận dạng, một bên giữ chỗ nên tìm chữ.

**Tự kiểm tra:** đổi ảnh nhưng giữ nguyên vị trí chữ có được dùng lại lý trình cũ không? **Đáp án:** không. Chỉ vị trí được thử dùng lại; giá trị phải đọc và kiểm chứng từ ảnh hiện tại.

## 9. Regex và kiểm chứng lý trình

**Lối đọc cho người mới:** mục 9.8 tách một regex ngắn thành từng mảnh; mục 9.9 tính tay một quyết định OCR. Hãy làm hai ví dụ đó trước nếu bạn chưa hình dung được các bảng ký hiệu và công thức bên dưới.

### 9.1. Regex là gì?

Regex là cách mô tả mẫu chuỗi cần tìm. Nó làm việc trên chữ OCR trả về; không nhìn trực tiếp ảnh.

| Cú pháp | Cách hiểu | Ví dụ |
| --- | --- | --- |
| `\d` | Một chữ số theo quy tắc regex | `\d+` tìm một hoặc nhiều chữ số |
| `[0-9]` | Một chữ số ASCII 0–9 | Dùng trong mẫu lý trình |
| `\s` | Một ký tự khoảng trắng | `\s*` chấp nhận cả không có khoảng trắng |
| `+` | Lặp ít nhất một lần | `\d+` |
| `\+` | Dấu cộng theo nghĩa ký tự | Dấu nối km và mét |
| `?` | Không có hoặc có một lần | Nhóm tiền tố tùy chọn |
| `{2,3}` | Từ 2 đến 3 ký tự | Phần mét trong mẫu |
| `^`, `$` | Đầu và cuối chuỗi | Kiểm tra cả cấu trúc nhập |
| `(?P<km>...)` | Nhóm đặt tên là km | Lấy bằng `match["km"]` |
| `(?<!...)`, `(?!...)` | Ràng buộc không có mẫu ở phía trước/sau | Tránh cắt một đoạn trong chuỗi số dài |

`r"..."` là chuỗi raw, giúp dấu `\` trong regex không bị Python diễn giải như escape thông thường. `search` tìm ở đâu đó trong chuỗi; `match` tìm từ đầu; `fullmatch` đòi toàn bộ chuỗi khớp; `sub` thay phần khớp.

### 9.2. _chainage_candidates chấp nhận điều gì?

Hàm chuẩn hóa dấu cộng toàn chiều rộng `＋` và nhiều dấu cộng liên tiếp. Mẫu cho phép tiền tố bắt đầu bằng K/k/Y/y kèm một ít chữ, phần km 1–4 ký tự, dấu `+`, phần mét 2–3 ký tự. Nó chấp nhận một số ký tự OCR dễ nhầm ở vị trí số rồi đổi `O/o→0`, `I/l/|→1`.

Nếu không có tiền tố, cặp số phải chiếm toàn bộ nội dung box. Điều này giúp giảm việc nhận nhầm một đoạn số trong địa chỉ hoặc chuỗi dài.

| Đầu vào cho `extract_chainage` với list thường | Kết quả |
| --- | --- |
| `["Km45+500"]` | `"km45+500"` |
| `["Krn48+7OO"]` | `"km48+700"` |
| `["Km41+50"]` | `"km41+050"` |
| `["48+700"]` | `"km48+700"` |
| `["Km549+500"]` | `"km549+500"`, không xóa chữ số 5 đầu |
| `["Km404050"]` | `None`, thiếu dấu cộng |
| `["Km40+8001"]` | `None`, phần mét quá dài |
| `["28-07-2026"]` | `None` |
| `["Km39+800", "Km89+800"]` | `None`, có hai giá trị khác nhau |

Chuyển số qua `int()` rồi định dạng lại có thể bỏ số 0 đệm ở phần km và thêm số 0 đệm ở phần mét. Câu “không bịa/xóa chữ số” nên hiểu là không tùy tiện sửa giá trị để ép về một lý trình mong muốn; không phải giữ nguyên mọi ký tự hiển thị của chuỗi đầu vào.

### 9.3. Vì sao có _verify_chainage?

Một chuỗi khớp mẫu vẫn có thể sai ảnh thật. `Km89+800` và `Km39+800` đều đúng định dạng. Vì vậy chương trình đọc lại vùng chữ theo vài cách xử lý và so sánh kết quả.

Các bước:

1. Lấy box, chữ và confidence của lần đọc ban đầu.
2. Nếu chữ phân tích ra đúng một ứng viên, thêm cặp `(giá_trị, confidence)` vào `observations`.
3. Cắt bớt khoảng 10% chiều cao ở trên và dưới box; nếu hình chữ nhật không còn hợp lệ thì từ chối.
4. Đổi vùng cắt thành ảnh xám.
5. Chuẩn bị hai biến thể ngưỡng 230, 210 và một bản xám gốc.
6. Đọc từng biến thể, gom các quan sát, có thể dừng sớm khi đủ điều kiện.
7. Nếu chưa dừng sớm, áp dụng quy tắc quyết định cuối.

### 9.4. Phép ngưỡng ảnh hoạt động ra sao?

```python
np.where(gray > threshold, 0, 255).astype(np.uint8)
```

Nếu pixel sáng hơn ngưỡng thì biến thành 0 (đen), còn lại thành 255 (trắng). Mục đích trong trường hợp này là biến nét chữ trắng sáng thành chữ đen trên nền trắng, giảm ảnh hưởng nền/bóng. `uint8` là kiểu số nguyên không dấu 8 bit, biểu diễn 0–255.

| Pixel xám | Với ngưỡng 230 | Với ngưỡng 210 |
| --- | --- | --- |
| 245 | 0 | 0 |
| 220 | 255 | 0 |
| 80 | 255 | 255 |

Điều kiện là `>` nên pixel đúng bằng ngưỡng sẽ thành 255. Ngưỡng thấp hơn giữ thêm nét sáng vừa phải nhưng có thể nhận thêm nhiễu. Bản xám là phương án dự phòng vì không phải ảnh nào cũng có chữ trắng sáng.

Đây là ngưỡng cố định theo kinh nghiệm, không tự thích nghi hoàn hảo với mọi ảnh. Hai lần đọc ảnh đã biến đổi vẫn dùng cùng mô hình và cùng thông tin ảnh; không thể xem chúng là hai phép đo độc lập hoàn toàn.

### 9.5. Điều kiện dừng sớm

Hàm trả ngay khi:

- Tất cả quan sát hợp lệ đến lúc đó chỉ cho một giá trị phân biệt.
- Có ít nhất hai quan sát.
- Có ít nhất hai quan sát đạt confidence ≥ 0.8.

Ví dụ lần gốc `km45+500, 0.95`, lần ngưỡng 230 `km45+500, 0.93`: đủ điều kiện, không cần đọc các biến thể còn lại. Nó không chứng minh các lần chưa đọc chắc chắn sẽ đồng ý; đây là sự đánh đổi thời gian và mức bằng chứng.

### 9.6. Điều kiện quyết định cuối

`best` giữ confidence cao nhất của từng giá trị. `winner` là giá trị có confidence tốt nhất. `support` đếm số quan sát cho winner với confidence ≥ 0.5. `runner_up` là confidence tốt nhất trong các giá trị khác, hoặc 0 nếu không có.

Chấp nhận khi thỏa một trong hai nhóm:

```text
A: support ≥ 2 VÀ best[winner] ≥ 0.75 VÀ runner_up < 0.70
HOẶC
B: best[winner] ≥ 0.85 VÀ best[winner] − runner_up ≥ 0.25
```

Ví dụ A: cùng một giá trị được đọc 0.78 và 0.60, đối thủ tốt nhất 0.65 → chấp nhận theo A. Ví dụ B: winner 0.92, đối thủ 0.60 → chấp nhận theo B. Hai đối thủ 0.95 và 0.95 → không đạt A/B, trả `None`.

Vì có nhánh B, **không phải mọi trường hợp được chấp nhận đều cần hai lần đọc cùng giá trị**. Và vì có ngưỡng cho đối thủ, **không phải cứ xuất hiện bất kỳ mâu thuẫn nào cũng bị loại**. Phải trình bày đúng công thức.

### 9.7. OCRLines giữ quyết định cuối

```python
lines = OCRLines(
    ["Km89+800"],
    chainage=None,
    candidates=["km39+800", "km89+800"],
    reason="Cần kiểm tra"
)
```

`extract_chainage(lines)` thấy đây là `OCRLines` thì trả ngay `lines.chainage`, ở ví dụ là `None`. Nó không đọc lại chuỗi đầu tiên để bỏ qua quyết định từ chối của bước kiểm chứng.

Nếu tham số là list thông thường, hàm mới phân tích các chuỗi và chỉ trả khi có một ứng viên duy nhất. Phân biệt kiểu đối tượng đầu vào là một câu hỏi vấn đáp rất hay.

### 9.8. Tự đọc một regex đơn giản trước khi đọc mẫu thật

Xét mẫu minh họa `r"Km([0-9]+)\+([0-9]{3})"`. Mẫu này được cố ý viết ngắn để học, chưa có đầy đủ quy tắc của `_chainage_candidates`.

| Mảnh mẫu | Máy sẽ tìm gì? | Với chuỗi `Km45+500` |
| --- | --- | --- |
| `Km` | Hai ký tự K và m đúng như viết | Khớp `Km` |
| `([0-9]+)` | Một nhóm chứa ít nhất một chữ số | Nhóm 1 giữ `45` |
| `\+` | Dấu cộng thật trong văn bản | Khớp `+` |
| `([0-9]{3})` | Một nhóm chứa đúng ba chữ số | Nhóm 2 giữ `500` |

```python
import re

match = re.fullmatch(r"Km([0-9]+)\+([0-9]{3})", "Km45+500")
if match:
    print(match.group(1))  # 45, vẫn là chuỗi
    print(match.group(2))  # 500, vẫn là chuỗi
```

`fullmatch` yêu cầu toàn bộ chuỗi khớp. Với mẫu minh họa này, `Km45+50` bị từ chối vì phần mét chỉ có hai chữ số; `km45+500` bị từ chối vì chữ k viết thường. Mẫu thật trong dự án chấp nhận nhiều biến thể hơn. Vì vậy không thay mẫu thật bằng mẫu ngắn này khi chưa xét các trường hợp đang được hỗ trợ.

**Parser** là phần phân tích thông tin: nó có thể dùng regex để tìm nhóm, chuyển nhóm thành số và định dạng lại. **Chuẩn hóa** làm các cách viết tương đương về cùng một dạng. **Kiểm tra định dạng** hỏi chuỗi có đúng khuôn không. **Kiểm chứng với ảnh** hỏi kết quả có đủ bằng chứng để sử dụng không. `Km89+800` đúng khuôn vẫn có thể là OCR đọc nhầm ảnh ghi `Km39+800`.

### 9.9. Tính tay candidate, observation, support và margin

**Candidate/ứng viên** là một giá trị có thể là đáp án. **Observation/quan sát** là một kết quả của một lần đọc, kèm confidence. Một ứng viên có thể được nhiều quan sát ủng hộ.

Giả sử sau các lần đọc, hàm gom được dữ liệu minh họa:

| Quan sát | Giá trị | Confidence |
| --- | --- | --- |
| 1 | `km45+500` | 0.78 |
| 2 | `km45+500` | 0.60 |
| 3 | `km45+800` | 0.65 |

Tính lần lượt như code:

1. Có **3 quan sát**, nhưng chỉ **2 ứng viên** khác nhau.
2. `best["km45+500"] = 0.78`: lấy điểm cao nhất của ứng viên này, không lấy trung bình hai điểm.
3. `best["km45+800"] = 0.65`. Vì 0.78 cao hơn 0.65, `winner` là `km45+500`.
4. `support = 2`: cả 0.78 và 0.60 đều đạt mức tối thiểu 0.5 để được đếm ủng hộ winner.
5. `runner_up = 0.65`: điểm tốt nhất của ứng viên còn lại. Khoảng cách điểm, thường gọi là **margin**, là `0.78 − 0.65 = 0.13`.
6. Nhánh A yêu cầu `2 ≥ 2`, `0.78 ≥ 0.75` và `0.65 < 0.70`: cả ba đúng, nên chấp nhận.
7. Nhánh B không đạt vì 0.78 chưa tới 0.85. Chỉ cần A **hoặc** B đạt, nên kết quả vẫn được chấp nhận.

Nếu thay điểm đối thủ 0.65 bằng 0.74, A không đạt vì `0.74 < 0.70` sai; B vẫn không đạt. Hàm trả `None`. “Điểm cao nhất” mới chọn ứng viên để xét, chưa tự động có nghĩa “được chấp nhận”.

**Threshold/ngưỡng** là mốc dùng để ra quyết định. Ngưỡng ảnh 230 so với mức sáng pixel; ngưỡng confidence 0.75 so với điểm mô hình. Chúng cùng là mốc so sánh nhưng đo hai đại lượng khác nhau. Các mốc trong dự án là **heuristic**, tức quy tắc thực dụng được lựa chọn; vượt mốc không phải bằng chứng toán học rằng đáp án chắc chắn đúng.

**Tự kiểm tra:** hai lần đọc đều sai cùng một số có thể đồng ý với nhau không? **Đáp án:** có. Đồng thuận là thêm bằng chứng để quyết định, không thay thế hoàn toàn việc đánh giá bằng ảnh có nhãn đúng.

## 10. Ngày, làn đường và tên ảnh

### 10.1. Ngày lấy ở đâu?

Trong `extract_all`:

```python
result["date"] = extract_exif_date(image_path) or extract_date(lines)
```

`extract_exif_date` thử lần lượt các tag 36867, 36868, 306 mà `getexif()` cung cấp, phân tích dạng `2026:07:28 16:32:47`, đổi sang `28-07-2026`. Tag không đọc được hoặc sai định dạng thì tiếp tục. Đây không phải bảo đảm đọc mọi cách lưu EXIF trong mọi máy ảnh.

Nếu EXIF không dùng được, `extract_date` tìm theo từng dòng OCR, ưu tiên mẫu tiếng Việt, rồi tiếng Anh, rồi dạng số trong mỗi dòng:

| Chữ đọc được | Ngày chuẩn hóa |
| --- | --- |
| `2 thg 8, 2026` | `02-08-2026` |
| `28 July 2026` | `28-07-2026` |
| `17 Jul 2026 at 07:41:14` | `17-07-2026` |
| `28/07/2026` | `28-07-2026` |

`MONTH_MAP` đổi tên tháng thành số tháng. `zfill(2)` đệm ngày/tháng. Hàm trả mẫu khớp đầu tiên; không so sánh tất cả ngày để chọn ngày hợp lý nhất.

**Giới hạn:** nhánh OCR dùng regex chưa kiểm tra lịch bằng `datetime`, nên `31/02/2026` vẫn có thể thành `31-02-2026`. EXIF được ưu tiên theo chính sách code nhưng vẫn có thể sai do đồng hồ máy ảnh. Code chưa báo xung đột khi EXIF và chữ trên ảnh khác nhau.

### 10.2. Chuẩn hóa tiếng Việt

`_normalize_lane` thay dấu chấm, gạch dưới, gạch ngang, dấu phẩy bằng khoảng trắng, rồi gom khoảng trắng. `_fold_text` chuyển chữ thường, phân rã Unicode theo NFD, bỏ dấu kết hợp và đổi `đ` thành `d`.

Vì vậy `Làn 1 trái tuyến` và `lan 1 trai tuyen` có thể được so sánh sau chuẩn hóa. NFD/NFC là các cách biểu diễn Unicode tương đương về chữ hiển thị; đây không phải mã hóa ảnh hoặc dịch sang tiếng Anh.

### 10.3. Thứ tự nhận dạng làn

`extract_lane` duyệt các dòng:

1. Sửa dấu nét dọc có khả năng là số 1 trong ngữ cảnh từ “làn”.
2. Tìm mẫu rõ `Lan/Làn + số`.
3. Nếu không có, thử mẫu rộng cho các lỗi như `Lair 2 ...`.
4. Thử dạng viết tắt có số như `2tt`, `L1PT`.
5. Sau khi xét các dòng mà chưa có kết quả, mới xét hướng không có số và một số giá trị cấu hình đứng riêng.

Nhánh lấy phần làn cắt trước đoạn lý trình nếu tìm được ranh giới km. Mục tiêu là tránh gom số lý trình vào số làn.

`_lookup_abbreviation` ưu tiên ánh xạ trong JSON sau chuẩn hóa; tiếp theo là alias rõ; cuối cùng mới tự tạo tên từ số và hướng. Các khóa bắt đầu bằng `_` được bỏ qua như thông tin chú thích.

### 10.4. So khớp gần đúng là gì?

Nếu OCR viết sai một vài chữ, `_has_fuzzy_word` dùng `SequenceMatcher` để so độ giống của từng từ với từ đích. Ngưỡng mặc định là 0.64. Đây là điểm giống chuỗi, không phải xác suất nghiệp vụ đúng 64%.

Code còn dùng các dòng lân cận làm ngữ cảnh để tìm “trai”, “phai”, “tuyen”. Cách này giúp khi OCR tách chữ sang dòng khác, nhưng cũng có khả năng lấy nhầm ngữ cảnh. Làn đường vì vậy vẫn là trường cần kiểm tra.

| Chữ làn | Kết quả tiêu biểu |
| --- | --- |
| `Làn 1 trái tuyến` | `L1TT` |
| `2tt` | `L2TT` |
| `1pt` | `L1PT` |
| `Phải tuyến` | `PT`, không tự thêm số làn 1 |
| `Lề phải` | `LP` theo JSON hiện có |
| `Km40+050` | Không phải làn |

### 10.5. Tạo tên bằng build_new_filename

Hàm kiểm tra có lý trình, tạo `parts=[chainage]`, thêm ngày nếu có, thêm làn nếu có và khác `LX`. Sau đó nối bằng `_`, loại các ký tự `<>:"/\|?*` trong phần tên, rồi ghép phần mở rộng được truyền vào.

```python
build_new_filename("km45+500", "28-07-2026", "L1TT", ".jpg")
# "km45+500_28-07-2026_L1TT.jpg"

build_new_filename("km45+500", None, "LX", ".jpg")
# "km45+500.jpg"

build_new_filename(None, "28-07-2026", "L1TT", ".jpg")
# None
```

Hàm này không đọc ảnh, không lưu tệp và không tự giải quyết trùng tên. Nó chỉ tạo chuỗi đề xuất.

### 10.6. Chuẩn hóa trên giao diện chưa giống parser OCR

`normalize_chainage` trong `main.py` chỉ bỏ khoảng trắng đầu/cuối, thêm `km` cho dạng `số+số` hoặc `số-số`, rồi đưa tiền tố km về chữ thường.

| Gõ vào ô lý trình | Sau normalize_chainage |
| --- | --- |
| `  KM45+500  ` | `km45+500` |
| `45+500` | `km45+500` |
| `45-500` | `km45-500` |
| `abc` | `abc` |

Vì vậy `normalize_chainage` không phải bộ kiểm tra hợp lệ. `_compute_name` trên GUI tự ghép tên, không gọi lại bước loại ký tự cấm của `build_new_filename`. Đây là phần nên thống nhất khi phát triển tiếp.

### 10.7. Phân biệt metadata, chuẩn hóa và tìm gần đúng

**Metadata** là dữ liệu mô tả một dữ liệu khác. Ảnh là dữ liệu chính; thời gian chụp lưu trong EXIF là một phần mô tả đi kèm. Hãy hình dung dòng ngày in ngay trên tấm ảnh khác với thông tin ghi ở mặt sau: sửa hoặc mất một bên không có nghĩa bên kia cũng thay đổi. Trong app, ngày EXIF đọc được được ưu tiên theo quy tắc code; quy tắc ưu tiên không bảo đảm đồng hồ máy ảnh đã đặt đúng.

**Unicode** quy định cách nhận diện các ký tự như `à`, `đ`. **UTF-8** quy định cách biểu diễn chúng thành các byte để lưu hoặc truyền. **NFD** tách một số chữ có dấu thành chữ nền và dấu kết hợp. Ví dụ chữ `à` có thể được biểu diễn bằng `a` kèm dấu huyền. `_fold_text` dùng việc này để bỏ dấu khi so sánh, đồng thời đổi riêng `đ` thành `d`.

Sau chuẩn hóa, `Làn 1 trái tuyến` có thể so với `lan 1 trai tuyen`. Nhưng nếu OCR đọc thành `Lair`, chỉ bỏ dấu chưa làm nó thành `lan`. **Tìm gần đúng/fuzzy matching** cho phép xét mức giống nhau giữa các chuỗi thay vì đòi giống hệt. Trong dự án, `_has_fuzzy_word` dùng điểm so sánh của `SequenceMatcher`; đó là mức giống chuỗi theo phép so sánh ấy, không phải confidence của mô hình OCR.

**Ánh xạ/mapping** là quan hệ tra từ giá trị này sang giá trị khác: `"Làn 1 trái tuyến" → "L1TT"`. **Bí danh/alias** là cách gọi khác được quy về một dạng chung. Bảng JSON lưu quy ước; logic trong `extract_lane` và các hàm tra cứu quyết định cách áp dụng quy ước đó.

**Tự kiểm tra:** chuyển `31/02/2026` thành `31-02-2026` đã chứng minh ngày hợp lệ chưa? **Đáp án:** chưa; đó mới là đổi cách viết. Kiểm tra lịch phải xét tháng 2 có ngày 31 hay không.

## 11. Lưu tệp và xử lý trùng tên

### 11.1. Lấy danh sách ảnh

`get_image_files` dùng `os.listdir(folder)`, sắp xếp tên bằng `sorted`, giữ phần mở rộng thuộc tập `.jpg`, `.jpeg`, `.png` và các bản viết hoa hoàn toàn. Sau đó ghép tên với đường dẫn thư mục.

Thứ tự này là thứ tự chuỗi tên file, không phải ngày chụp. Hàm không đi xuống thư mục con. Nó chưa chuẩn hóa `.lower()` trước khi so nên đuôi hỗn hợp như `.JpG` bị bỏ qua; chưa kiểm tra `isfile`, nên thư mục có tên kết thúc `.jpg` cũng có thể bị đưa vào danh sách rồi lỗi khi mở ảnh.

Trong benchmark có nơi dùng `suffix.lower()`, nhưng không được lấy hành vi đó gán cho GUI: phải đọc đúng hàm được GUI gọi.

### 11.2. Thuật toán get_unique_path

```python
if not os.path.exists(dest_path):
    return dest_path
base, ext = os.path.splitext(dest_path)
counter = 2
while True:
    new_path = f"{base}_{counter}{ext}"
    if not os.path.exists(new_path):
        return new_path
    counter += 1
```

Giả sử đã có `km45+500.jpg`, `km45+500_2.jpg`; yêu cầu lưu `km45+500.jpg` thì thử tên gốc, `_2`, rồi trả `_3`. Nếu chỉ tên gốc và `_3` tồn tại, nó trả `_2`, không nhất thiết lấy số lớn nhất cộng 1.

`splitext` tách phần mở rộng cuối cùng. Hàm chỉ trả đường dẫn chưa tồn tại tại thời điểm kiểm tra, chưa tạo file.

### 11.3. copy_to_folder và rename_file

`copy_to_folder` tạo thư mục đích nếu chưa có bằng `os.makedirs(..., exist_ok=True)`, ghép đường dẫn, lấy tên không trùng, gọi `shutil.copy2`, rồi trả `(True, dest_path)`. Khi lỗi, trả `(False, str(e))`.

`copy2` sao chép dữ liệu và cố giữ metadata hệ thống tệp mà nền tảng hỗ trợ. Không nên hứa nó giữ mọi loại quyền và thuộc tính trên mọi hệ thống. Ảnh không bị OCR ghi lại; thay đổi pixel phục vụ nhận dạng chỉ nằm trong bộ nhớ.

`rename_file` dùng `os.rename` để đổi tên tại thư mục nguồn. Trong `main.py`, hàm này được import nhưng không được dùng trong hành động lưu hiện tại. Tên phương thức `_rename_all` có thể gây hiểu nhầm: phải nhìn lời gọi bên trong, thực tế là `copy_to_folder`.

### 11.4. Khi bấm lưu

`_rename_all` lấy nơi lưu, lọc các dòng có tên mới không rỗng, hỏi xác nhận, sao chép lần lượt, đếm thành công/thất bại và có thể mở thư mục đích.

Một file lỗi không hoàn tác các file đã sao chép trước đó. Đây không phải giao dịch tất cả-hoặc-không. Nhấn lưu thêm lần nữa có thể tạo thêm bản `_2`, `_3`. Code chưa đánh dấu dòng nào đã lưu để tránh lặp.

Tên sửa trực tiếp phải là tên file, nhưng code chưa ép ràng buộc này. Nếu nhập đường dẫn tuyệt đối hoặc `..`, việc ghép đường dẫn có thể đi ra ngoài thư mục đích dự kiến. Phần hoàn thiện nên kiểm tra tên, đường dẫn sau khi chuẩn hóa, tên dành riêng của Windows và ký tự không hợp lệ trước khi copy.

Tránh trùng tên hiện tại gồm hai thao tác “kiểm tra tồn tại” rồi “ghi”. Nếu chương trình khác tạo cùng tên giữa hai thao tác, không có bảo đảm chống đua tuyệt đối. Với luồng lưu tuần tự thông thường của app, cơ chế hậu tố xử lý tình huống trùng tên thường gặp.

## 12. Giao diện và bảng tự co giãn

### 12.1. Widget và bố cục

Widget là thành phần giao diện: cửa sổ, nút, nhãn, ô nhập, thanh cuộn. `CTkFrame` là khung chứa; `CTkLabel` hiển thị chữ; `CTkEntry` cho nhập; `CTkButton` là nút.

`pack` sắp các phần theo cạnh, `grid` theo hàng/cột, `place` theo vị trí. Dự án dùng các cơ chế khác nhau ở những khung phù hợp; không tùy tiện trộn `pack` và `grid` cho các widget anh em chung một cha. `weight=1` cho phép hàng/cột nhận thêm không gian khi cửa sổ lớn lên. `sticky="nsew"` kéo widget về bốn hướng trong ô grid.

### 12.2. Vì sao có AdaptiveTable?

Tên ảnh có thể rất dài; cửa sổ có thể nhỏ. Bảng cần giữ tiêu đề, cho cuộn, điều chỉnh cột theo nội dung và vẫn sửa được dữ liệu.

`AdaptiveTable` dùng hai canvas cho tiêu đề và thân bảng. Cuộn ngang điều khiển cả hai để cột vẫn thẳng hàng; cuộn dọc chỉ di chuyển thân. Kích thước cột bắt đầu từ `MINIMUM`, tính độ rộng mong muốn từ chữ và giới hạn nội dung bởi `MAXIMUM` ở bước đo.

### 12.3. fit_columns chia chiều rộng

`target = max(available, sum(minimum))`. Khi cửa sổ quá hẹp, tổng cột vẫn không nhỏ hơn tổng tối thiểu; bảng dùng cuộn ngang.

Nếu tổng độ rộng mong muốn lớn hơn target, từng cột co theo phần có thể co:

```text
spare = tổng(preferred − minimum)
fraction = (target − tổng minimum) / max(spare, 1)
width[i] = minimum[i] + int((preferred[i] − minimum[i]) × fraction)
```

Phần dư sau làm tròn hoặc không gian còn trống được chia 40% cho cột tên gốc (chỉ số 1), phần còn lại cho cột tên mới (chỉ số 5). `MAXIMUM` dùng để chặn độ rộng mong muốn khi đo; không phải giới hạn cứng cuối cùng, vì phần dư vẫn có thể được cộng vào hai cột tên.

### 12.4. Rút gọn tên bằng tìm kiếm nhị phân

`shorten_filename` đo độ rộng chữ bằng font, không chỉ đếm số ký tự. Nếu tên không vừa, nó giữ một phần đầu và đuôi với dấu `…` ở giữa.

Thay vì thử từng độ dài, nó duy trì `low/high`, thử điểm giữa: nếu vừa thì thử giữ thêm chữ, nếu không vừa thì giảm. Đây là **tìm kiếm nhị phân**. Phần đuôi lấy khoảng một phần ba số ký tự giữ lại. Tên thực trong dữ liệu không bị đổi; chỉ nhãn hiển thị rút gọn.

`measure` được truyền vào như một hàm đo. Ví dụ minh họa dùng `len` để giả sử mọi ký tự rộng bằng nhau; giao diện thật dùng phép đo pixel của font.

### 12.5. Trì hoãn cập nhật và cache độ rộng

`schedule_layout` chỉ đặt một lịch `_layout` sau 80 ms khi chưa có lịch chờ. Nhiều lần gõ/thêm dòng gần nhau được gom lại, tránh bố trí lại ở từng sự kiện. Đây là gom cập nhật; không phải chạy một tác vụ OCR mỗi 80 ms.

`_width_cache` nhớ kết quả đo theo cặp `(cột, chuỗi)`. Nếu chiều rộng/scale không đổi thì không bố trí lại toàn bộ các ô. Tooltip sau 500 ms cho xem tên đầy đủ. `clear` và `destroy` hủy các lịch/tài nguyên liên quan để tránh callback vào thành phần đã bị xóa.

**Giới hạn quy mô:** code vẫn giữ widget cho mọi dòng, và mỗi lượt tính bố cục xem dữ liệu các dòng. Đây chưa phải bảng chỉ dựng các dòng đang nhìn thấy. Với rất nhiều ảnh, giao diện và bộ nhớ có thể là điểm nghẽn.

### 12.6. Hiểu thuật toán giao diện bằng ví dụ nhỏ

**Thuật toán/algorithm** là trình tự bước để giải một việc. Không phải thuật toán nào cũng liên quan đến AI: thử `a.jpg`, rồi `a_2.jpg` để tránh trùng tên cũng là một thuật toán.

**Tìm kiếm nhị phân/binary search** giảm phạm vi tìm khoảng một nửa mỗi lần. Ví dụ đang tìm số ký tự nhiều nhất có thể giữ, từ 0 đến 12: thử giữ 6; nếu vừa thì tìm tiếp trong 6–12, nếu quá rộng thì tìm trong 0–5. Làm tiếp đến khi không thể giữ thêm. Trong bảng thật, `shorten_filename` đo độ rộng bằng font; chữ `W` và `i` không nhất thiết chiếm cùng chiều rộng.

**Bố cục/layout** là cách xếp và chia không gian cho thành phần giao diện. Trong `fit_columns`, `minimum` là độ rộng tối thiểu, `preferred` là độ rộng mong muốn, `available` là chỗ hiện có. Giả sử một cột có tối thiểu 100 và mong muốn 160 pixel, phần có thể co là 60. Nếu hệ số giữ phần dư là 0.5, cột đó nhận `100 + 60 × 0.5 = 130` pixel trước bước chia phần dư chung.

**Cache độ rộng** giữ kết quả đo một chuỗi để dùng lại. **Gom cập nhật** giảm số lần bố trí lại khi nhiều sự kiện đến gần nhau. Hai việc tiết kiệm công việc khác nhau: một việc tránh đo lại cùng nội dung, một việc tránh xếp lại bảng quá thường xuyên.

**Tooltip** là hộp thông tin xuất hiện khi giữ chuột trên thành phần. Nhãn hiển thị `IMG_…jpg` có thể được rút gọn để vừa cột; tên đầy đủ vẫn được giữ trong dữ liệu và hiện qua tooltip. Rút gọn trên màn hình chưa đổi tên tệp trên ổ đĩa.

## 13. Tập “chạy code bằng mồm” từng bước

### 13.1. Công thức trả lời một hàm bất kỳ

Luôn nói theo 6 câu: **Ai gọi? Nhận gì? Biến nào đang giữ gì? Điều kiện chọn nhánh nào? Trả gì? Có thay đổi ảnh/tệp/giao diện hay không?** Nếu có vòng lặp, nói rõ lượt đầu, điều kiện tiếp tục và điều kiện thoát.

Đừng chỉ đọc tên lệnh. Câu “gọi build_new_filename” chưa chứng minh hiểu; câu “hàm nhận ba trường đã trích xuất, bỏ trường tùy chọn rỗng, nối bằng gạch dưới và trả chuỗi, chưa lưu file” thể hiện hiểu hơn.

### 13.2. Tình huống A — nhận dạng rõ một ảnh

Giả sử ảnh `A.JPG` không có ngày EXIF đọc được. Đây là **dữ liệu giả định để theo dõi**, không phải cam kết OCR luôn đọc đúng ảnh như vậy:

```text
Chữ OCR: 28 July 2026 / Làn 1 trái tuyến / Km45+500
Lần gốc lý trình: km45+500, 0.95
Lần đọc ngưỡng 230: km45+500, 0.93
Ô ngày và ô làn đều bật.
```

| Bước | Hàm/biến | Giá trị hoặc hành động |
| --- | --- | --- |
| 1 | `_start_scan` | `files=[.../A.JPG]`, `processing=True` |
| 2 | `_scan_worker` | `i=0`, `total=1`, tạo session cho lượt quét |
| 3 | `extract_all` | Tạo dict kết quả với các trường chưa có giá trị |
| 4 | `session.read` | Chưa có boxes → trả `None` |
| 5 | `run_ocr` | Đọc vùng trên phải, thấy box lý trình |
| 6 | `_verify_chainage` | Hai quan sát cùng giá trị, cả hai ≥0.8 → dừng sớm |
| 7 | `run_ocr` | Trả `OCRLines` có `chainage="km45+500"` |
| 8 | `extract_all` | EXIF không có → ngày OCR `28-07-2026`; làn `L1TT` |
| 9 | Worker | `.JPG` thành `.jpg`, tạo tên `km45+500_28-07-2026_L1TT.jpg` |
| 10 | `_add_row` | Tạo ô nhập, biến Tk và nhãn cho dòng 1 |
| 11 | `_scan_done` | Tính lại tên theo ô chọn, bật lưu, tiến độ 1 |
| 12 | `_rename_all` | Sau xác nhận mới gọi copy, ghi ảnh mới trên ổ đĩa |

Nói được câu này là quan trọng: “Trước bước 12, app mới đọc ảnh và hiển thị chuỗi tên; chưa tạo ảnh kết quả.” Việc Reader tải mô hình ở lần đầu là hoạt động môi trường riêng, không phải ghi bản sao ảnh.

### 13.3. Tình huống B — hai số mâu thuẫn

Quan sát gốc là `km39+800, 0.95`; ba lần đọc sau là `km89+800, 0.95`.

```text
observations = [(39..., .95), (89..., .95), (89..., .95), (89..., .95)]
values = {km39+800, km89+800}
best = {km39+800: .95, km89+800: .95}
```

Không dừng sớm vì có hai giá trị. Dù winner nào được chọn khi bằng điểm, đối thủ vẫn 0.95: A thất bại vì runner_up không <0.7; B thất bại vì chênh lệch 0. `chainage=None`.

Các dòng ngày/làn vẫn được giữ. `build_new_filename(None, ...)` trả `None`, worker dùng chuỗi rỗng cho tên mới và gắn `warn`. Người dùng xem ảnh rồi nhập lý trình. Không được nói “89 được đọc nhiều hơn nên chắc chắn được chọn”: thuật toán không phải bỏ phiếu đa số đơn thuần.

### 13.4. Tình huống C — nhập tay và tắt ngày

Dòng có `date="28-07-2026"`, `lane="L1TT"`, `ext=".jpg"`; bạn nhập `45+500`, tắt ngày và giữ làn.

1. `var_chainage.get()` trả `"45+500"`.
2. `normalize_chainage` trả `"km45+500"`.
3. `_compute_name` tạo `parts=["km45+500"]`.
4. Ô ngày tắt → không thêm ngày, dù `data["date"]` vẫn có dữ liệu.
5. Ô làn bật và làn hợp lệ theo điều kiện → thêm `"L1TT"`.
6. `var_new.set("km45+500_L1TT.jpg")`.

Ô lý trình không nhất thiết tự đổi chữ đang hiển thị sang dạng có `km`: hàm dùng biến cục bộ `ch` để tạo tên, không `.set()` lại `var_chainage`. Nhãn trạng thái ban đầu cũng chưa được tính lại toàn diện khi sửa tay.

### 13.5. Tình huống D — tên đích trùng hai lần

Đích đã có tên gốc và `_2`. `get_unique_path` thử gốc → tồn tại; thử `_2` → tồn tại; tăng counter lên 3; thử `_3` → chưa tồn tại; trả `_3`; `copy2` tạo bản sao. Tên trong ô giao diện có thể vẫn là tên dự kiến vì `_rename_all` chưa cập nhật ô bằng đường dẫn thực mà hàm copy trả về.

### 13.6. Tình huống E — ảnh bị hỏng

`Image.open` phát sinh lỗi; `extract_all` bắt lỗi, ghi `error`, trả dict. Worker thường vẫn tạo dòng có tên rỗng, ghi lý do và tiếp tục ảnh sau. Nhưng lỗi xảy ra bên ngoài `extract_all`, chẳng hạn lỗi gọi giao diện lúc đóng app, không được bảo đảm xử lý bởi khối bắt lỗi này.

### 13.7. Tình huống F — cache có và không có

Ảnh đầu giúp học ba vùng. Ảnh sau cùng kích thước và bố cục phù hợp: đọc mới chữ tại tọa độ đó, xác minh lý trình và trả giá trị của ảnh sau. Nếu ảnh sau đổi kích thước: `read` báo `no_layout`, trả `None`, `run_ocr` lại dò vùng. Nếu cùng kích thước nhưng lý trình mâu thuẫn sau khi đọc cache: có thể trả `OCRLines` cần kiểm tra mà không dò toàn ảnh.

### 13.8. Tình huống G — không thấy chữ lý trình

Vùng trên phải không có box nghi lý trình → thử toàn ảnh. Toàn ảnh cũng không có → trả `OCRLines` với lý do không tìm thấy dòng rõ. Không có vòng lặp quét mãi. Hai lần gọi `_read_region` trong nhánh này không có nghĩa mọi tình huống OCR chỉ dùng đúng hai lần nhận dạng.

## 14. Thực hành trên máy từ số 0

### 14.1. Chuẩn bị nơi tập

Tạo thư mục `bai_tap` trong dự án bằng File Explorer. Tạo thư mục ảnh thử chứa **bản sao** 3–5 ảnh: một ảnh rõ, một ảnh khó và hai ảnh có thể sinh tên giống nhau. Chỉ cần dùng bản sao để dễ làm lại bài, không phải vì nút lưu hiện tại cố ý đổi ảnh gốc.

Để tạo file Python, mở Notepad, dán code, Save As, chọn “All files”, chọn UTF-8 và đặt tên `bai_01.py`. Bật hiển thị phần mở rộng trong File Explorer để tránh tên thật là `bai_01.py.txt`.

Mở PowerShell trong thư mục dự án, hoặc chạy:

```powershell
Set-Location -LiteralPath 'D:\Tài liệu học\Đồ án\Test1'
```

Các lệnh dưới đây dùng Python đã tìm thấy trên máy tại lúc soạn tài liệu. Nếu chuyển sang máy khác, thay đường dẫn Python theo kết quả kiểm tra, không chép tên tài khoản `Admin` một cách máy móc.

### 14.2. Kiểm tra và mở ứng dụng

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\launch.ps1 -CheckOnly
```

Lệnh này chỉ dò và báo Python được chọn; không mở cửa sổ ứng dụng. `ExecutionPolicy Bypass` ở lệnh này áp dụng cho tiến trình PowerShell được gọi, không phải hướng dẫn đổi vĩnh viễn chính sách của máy.

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' --version
& 'C:\Users\Admin\anaconda3\python.exe' -B main.py
```

Hoặc nhấp đúp `run.bat`. Nếu dùng dòng lệnh, để cửa sổ terminal mở để xem lỗi.

Khi môi trường thực sự thiếu thư viện, cài bằng đúng Python sẽ chạy app:

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' -m pip install easyocr customtkinter pillow
```

Không cần chạy lệnh cài nếu ứng dụng đã hoạt động. Dự án chưa có bộ phiên bản phụ thuộc được khóa để đảm bảo cài mới trên mọi máy giống nhau. `install.bat` dùng `pip` chung và thông báo hoàn tất chưa kiểm tra đầy đủ mã lỗi; luôn đọc kết quả cài thực tế.

### 14.3. Bài 1 — tự ghép tên, không dùng OCR

Lưu đoạn này vào `bai_tap/bai_01.py`:

```python
chainage = "km45+500"
date = "28-07-2026"
lane = "L1TT"
parts = [chainage]
if date:
    parts.append(date)
if lane:
    parts.append(lane)
new_name = "_".join(parts) + ".jpg"
print(new_name)
```

Chạy:

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' -B .\bai_tap\bai_01.py
```

**Đạt khi:** đoán được đầu ra trước khi chạy; đổi `date=None` và giải thích vì sao ngày biến mất; chỉ ra đoạn này chưa đọc hoặc sao chép ảnh.

### 14.4. Bài 2 — tự viết hàm có kiểm tra

Viết hàm `make_name(chainage, date, lane)` trả `None` nếu thiếu lý trình, bỏ ngày/làn rỗng. Gọi ít nhất 4 trường hợp: đủ dữ liệu, thiếu ngày, thiếu làn, thiếu lý trình.

**Gợi ý đáp án:** đưa đoạn bài 1 vào hàm, thêm `if not chainage: return None`, rồi `return new_name`. Thử `assert make_name(None, "28-07-2026", "L1TT") is None`. `assert` yêu cầu biểu thức đúng; sai sẽ báo `AssertionError`.

### 14.5. Bài 3 — dùng parser thật, chưa nạp mô hình OCR

Tạo file `hoc_parser.py` **ngay cạnh `ocr_engine.py` ở thư mục gốc dự án** để import dễ dàng:

```python
from ocr_engine import extract_chainage, extract_date, extract_lane, build_new_filename

lines = ["28 July 2026", "Làn 1 trái tuyến", "Krn48+7OO"]
chainage = extract_chainage(lines)
date = extract_date(lines)
raw, lane = extract_lane(lines, {})
print(chainage)
print(date)
print(lane)
print(build_new_filename(chainage, date, lane, ".jpg"))
```

Chạy `& 'C:\Users\Admin\anaconda3\python.exe' -B .\hoc_parser.py`. Dự đoán lần lượt: `km48+700`, `28-07-2026`, `L1TT`, `km48+700_28-07-2026_L1TT.jpg`.

Import engine vẫn thử nạp thư viện Torch để xử lý tương thích; bài này không gọi `get_reader` nên không cần nạp mô hình EasyOCR. Đổi thêm một dòng `Km89+800` và giải thích vì sao lý trình trở thành `None`.

### 14.6. Bài 4 — tự viết tránh trùng tên

Trước tiên mô phỏng bằng tập tên, chưa ghi tệp:

```python
existing = {"anh.jpg", "anh_2.jpg", "anh_4.jpg"}
counter = 2
candidate = "anh.jpg"
while candidate in existing:
    candidate = f"anh_{counter}.jpg"
    counter += 1
print(candidate)
```

**Đáp án:** `anh_3.jpg`. Lập bảng giá trị `candidate`, `counter` qua từng lượt. Sau đó so với `get_unique_path`: chương trình thật kiểm tra ổ đĩa bằng `os.path.exists`.

### 14.7. Bài 5 — thêm cấu hình nghiệp vụ

Sao lưu `abbreviations.json`, thêm một ánh xạ thử như `"Làn 5 trái tuyến": "L5TT"` với dấu phẩy đúng vị trí. Đóng rồi mở lại app vì JSON được nạp ở đầu chương trình. Dùng bài parser để thử ánh xạ. Không thêm chú thích `//` vào JSON; JSON này cần đúng cú pháp.

**Đạt khi:** giải thích được vì sao sửa JSON không cần sửa thuật toán, và vì sao giá trị chưa tự cập nhật ở app đang mở.

### 14.8. Bài 6 — thêm kiểm tra ngày hợp lệ trong bản tập

Trong file bài tập riêng, viết hàm nhận chuỗi `dd-mm-yyyy`, dùng `datetime.strptime(value, "%d-%m-%Y")`. Trả `True` nếu phân tích được, bắt `ValueError` để trả `False`.

**Ca kiểm tra:** `28-07-2026` đúng; `31-02-2026` sai; `29-02-2024` đúng; `29-02-2026` sai. Đây là bài cải tiến đề xuất, chưa phải chức năng đã có trong parser ngày OCR hiện tại.

### 14.9. Bài 7 — tự dựng lại phiên bản nhỏ

Làm theo thứ tự để mỗi bước đều có chương trình chạy được:

1. Một script ghép tên từ ba chuỗi nhập sẵn.
2. Thêm hàm lấy danh sách ảnh trong thư mục thử.
3. Thêm copy và hậu tố trùng tên, báo tên thực đã tạo.
4. Thêm parser với các dòng chữ giả lập.
5. Thay dòng giả lập bằng `extract_all` trên một ảnh.
6. Lặp nhiều ảnh và in kết quả; kiểm tra trước khi lưu.
7. Tạo cửa sổ có nút chọn thư mục và bảng đơn giản.
8. Đưa OCR sang worker, cập nhật giao diện qua lịch sự kiện.
9. Thêm sửa tay, định dạng tên, thông báo lỗi, kiểm thử.

**Tiêu chuẩn hoàn thành:** tự viết được bản đơn giản có cùng luồng nghiệp vụ và giải thích phần mình dùng từ thư viện. Không cần tự tái tạo mô hình OCR để làm chủ ứng dụng này.

## 15. Đọc lỗi, kiểm thử và sửa có kiểm soát

### 15.1. Ba loại lỗi

| Loại | Ví dụ | Cách tiếp cận |
| --- | --- | --- |
| Lỗi cú pháp | Thiếu `:`, thụt lề sai, dấu nháy chưa đóng | Python thường báo trước khi chạy đến chức năng |
| Lỗi lúc chạy | Không tìm thấy ảnh, thiếu module, JSON sai | Xem traceback và dữ liệu gây lỗi |
| Lỗi logic | Chạy được nhưng chọn sai lý trình hoặc ngày | Có đầu vào cụ thể và kết quả mong đợi để đối chiếu |

Traceback là chuỗi lời gọi dẫn tới lỗi. Đọc dòng cuối để biết loại lỗi, rồi tìm dòng gần nhất thuộc code của mình, kiểm tra biến đầu vào tại đó. Đừng thấy tên thư viện ở traceback rồi kết luận ngay thư viện bị lỗi.

### 15.2. Bảng chẩn đoán nhanh

| Hiện tượng | Kiểm tra đầu tiên |
| --- | --- |
| Nhấp app không mở | `startup.log`, chạy `main.py` bằng Python có console |
| `ModuleNotFoundError` | Đang dùng Python nào, thư viện đã cài đúng môi trường chưa |
| `JSONDecodeError` | Dấu phẩy, dấu nháy, ngoặc trong JSON |
| Không có ảnh | Chọn đúng thư mục trực tiếp, đúng phần mở rộng chưa |
| Quét lần đầu lâu | Import thư viện, nạp/tải mô hình; kiểm tra thông báo thực tế |
| Ngày khác chữ trên ảnh | EXIF có đang được ưu tiên không |
| Có ngày/làn nhưng tên trống | Lý trình chưa được chấp nhận |
| Chữ tên gốc có `…` | Đây có thể chỉ là rút gọn hiển thị, rê chuột để xem đầy đủ |
| Lưu thất bại | Quyền ghi, tên nhập tay, đường dẫn, ảnh còn tồn tại, dung lượng |
| Tên lưu có `_2` | Có tên đó ở thư mục đích hoặc đã bấm lưu trước |
| Đổi tên tay rồi mất sửa | Đổi lý trình/ô chọn kích hoạt tính lại tên |

### 15.3. Chạy kiểm thử hồi quy

Tại thư mục gốc dự án:

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' -B -m unittest test_ocr_regressions -v
```

Tại lần kiểm tra khi soạn tài liệu, **17/17 test đạt**. Thời gian phần test báo khoảng 0.353 giây; không bao gồm toàn bộ thời gian khởi động/import của lệnh. Đây là kiểm thử logic, không phải đo OCR trên 17 ảnh thật.

`unittest.TestCase` tổ chức các bài kiểm tra; phương thức bắt đầu `test_` là test. `assertEqual` so kết quả, `assertIsNone` yêu cầu chưa có giá trị. `subTest` cho chạy nhiều tình huống con nhưng số phương thức test vẫn là 17.

### 15.4. Mock là gì và tại sao cần?

Một số test dùng `unittest.mock.patch` để thay hàm OCR bằng kết quả có kiểm soát. Ví dụ giả lập lần đọc thứ nhất là 39+800 và các lần sau là 89+800, rồi xem logic có từ chối không.

Lợi ích: chạy nhanh, không phụ thuộc mô hình đọc cùng ảnh mỗi lần, tạo được đúng tình huống lỗi muốn kiểm tra. Giới hạn: test như vậy kiểm tra luật xử lý và luồng gọi, không chứng minh mô hình OCR thật đọc đúng ảnh.

`TemporaryDirectory` tạo thư mục thử tạm; test tạo ảnh ở đó và tự dọn sau khi xong. Không cần dùng ảnh cá nhân để kiểm thử các nhánh thuần logic.

### 15.5. Các nhóm test hiện có

| Nhóm | Nội dung được kiểm tra |
| --- | --- |
| `ChainageTests` | Không bịa lý trình từ chuỗi sai; giữ giá trị số; từ chối nhiều ứng viên; tôn trọng quyết định OCRLines |
| `LaneAliasTests` | Alias có số/không số; không nhận số ngày/km làm làn; tôn trọng JSON |
| `PipelineTests` | Số lần dò vùng; fallback toàn ảnh; giữ ngày/làn khi lý trình mơ hồ; mâu thuẫn/dừng sớm; cache đọc dữ liệu mới |

Các script `test_ocr.py`, `test_ocr2.py` chủ yếu in kết quả trên đường dẫn ảnh cụ thể. Tên file có `test` không tự làm nó thành bộ kiểm thử có khẳng định mong đợi như `unittest`.

### 15.6. Quy trình sửa một lỗi

1. Ghi lại ảnh hoặc chuỗi đầu vào gây lỗi và kết quả đúng đã đối chiếu.
2. Tìm tầng gây lỗi: OCR đọc sai chữ, parser sai luật, tên ghép sai hay copy thất bại.
3. Nếu lỗi logic tái hiện được bằng chuỗi, viết test cho đúng lỗi đó.
4. Sửa phần nhỏ nhất có liên quan, không chỉnh nhiều ngưỡng cùng lúc rồi không biết cái nào có tác dụng.
5. Chạy test liên quan và bộ hồi quy; nếu sửa OCR ảnh thì đo thêm trên ảnh thật.
6. Kiểm tra có tăng số kết quả sai được chấp nhận hay không, không chỉ nhìn số trường được điền tăng lên.

Git giúp xem thay đổi và giữ lịch sử. `git status --short` cho biết file thay đổi; `git diff -- ocr_engine.py` cho xem khác biệt. Commit là mốc ghi lại thay đổi có chủ đích, không đồng nghĩa đã tải dự án lên Internet. Khi đang có thay đổi của người khác, không dùng lệnh hoàn tác toàn bộ để “làm sạch” mà chưa hiểu chúng.

### 15.7. Test, mock và regression qua cùng một yêu cầu

Yêu cầu: khi không có lý trình, hàm tạo tên phải trả `None`. Một **test/kiểm thử** đưa đầu vào cụ thể vào hàm và so kết quả với điều mong đợi:

```python
assert build_new_filename(None, "28-07-2026", "L1TT", ".jpg") is None
```

`assert` ở đây hỏi “kết quả có đúng là `None` không?”. Nếu sai, test báo thất bại. Test này kiểm tra quy tắc tạo tên, không kiểm tra máy có đọc đúng chữ trong ảnh.

**Mock** là thành phần thay thế được điều khiển trong kiểm thử. Ví dụ cho bộ đọc giả trả hai lần `km45+500` với điểm 0.95 và 0.93 để kiểm tra nhánh dừng sớm. Ta biết trước bộ đọc giả trả gì nên dễ kiểm tra logic; ta chưa đo chất lượng nhận dạng ảnh thật bằng phép thử ấy.

**Regression/hồi quy** trong ngữ cảnh kiểm thử là việc một thay đổi làm hỏng hành vi từng đúng. Giữ ca test này giúp lần sau sửa code vẫn phát hiện nếu hàm vô tình tạo tên khi thiếu lý trình. Các test đạt chỉ cho biết những ca đã kiểm tra đạt, không chứng minh mọi đầu vào có thể có đều đúng.

**Debug/gỡ lỗi** là lần theo một lỗi cụ thể để tìm nguyên nhân. **Log** là thông tin được ghi lại khi chương trình chạy, ví dụ lỗi khởi động. **Traceback** cho biết chuỗi lời gọi dẫn đến ngoại lệ. Cả ba hỗ trợ tìm lỗi nhưng không tự xác định đáp án OCR đúng; việc đó vẫn cần đối chiếu ảnh.

## 16. Đánh giá OCR và đọc đúng số liệu

### 16.1. Ground truth và benchmark

**Ground truth** là nhãn đúng do người kiểm tra xác lập từ ảnh. **Benchmark** là phép đo trên bộ dữ liệu có cách chấm và cách tính thời gian rõ ràng. Không dùng đầu ra OCR làm nhãn đúng cho chính OCR rồi kết luận nó tốt.

`benchmark_compare.py` nạp một Reader dùng chung, tạo session riêng cho mỗi engine, chạy hai phiên bản trên cùng ảnh và đảo thứ tự trước/sau ở mỗi ảnh. Cách này giảm một số khác biệt do thứ tự đo; không loại bỏ toàn bộ biến động của CPU và hệ thống.

Script nhận diện nhãn lý trình bằng 13 ký tự đầu tên ảnh. Đây là cách ghép kết quả với nhãn trong đánh giá, **không phải nguồn mà thuật toán OCR dùng để đoán lý trình**. Nếu quy ước tên ảnh đổi hoặc trùng prefix, phải kiểm tra lại phép ghép nhãn.

### 16.2. Số liệu đã lưu của bộ 80 ảnh

Nguồn: `benchmark_results/comparison_final.json`, được mô tả trong `OCR_BENCHMARK.md` ngày 16/10/2026.

| Chỉ tiêu | Trước | Sau trong báo cáo |
| --- | --- | --- |
| Lý trình đúng | 54/80 = 67.5% | 70/80 = 87.5% |
| Lý trình sai nhưng được chấp nhận | 2 | 0 |
| Lý trình để trống | 24 | 10 |
| Ngày đúng | 80/80 | 80/80 |
| Làn đúng | 64/80 | 65/80 |
| Cả ba trường cùng đúng | 46/80 | 61/80 = 76.25% |
| Thời gian quét, không gồm nạp mô hình | 211.22 giây | 192.72 giây |
| Trung bình/ảnh | 2.64 giây | 2.41 giây |

Nạp mô hình được ghi riêng khoảng 7.76 giây; lần đo ghi nhận 12 luồng Torch. Giảm thời gian `(211.22−192.72)/211.22 ×100 ≈ 8.76%`. Tăng tỷ lệ lý trình đúng từ 67.5% lên 87.5% là **20 điểm phần trăm**, không phải 20% tăng tương đối.

Độ chính xác lý trình trên toàn bộ ảnh = đúng / số ảnh có nhãn. Tỷ lệ sai được chấp nhận = sai nhưng có kết quả / số ảnh có nhãn. Tỷ lệ cần kiểm tra = để trống / số ảnh có nhãn. Ba nhóm đúng/sai/trống cộng lại bằng 80 ở bộ này.

70 kết quả được điền đều đúng trong lần đo này không có nghĩa hệ thống chính xác 100% trên toàn bộ ảnh: còn 10 ảnh chưa có lý trình, và trên dữ liệu mới vẫn có thể sai. Cũng không được dùng 87.5% của một trường thay cho tỷ lệ đúng cả ba trường.

### 16.3. Bộ bổ sung 12 ảnh

Nguồn: `benchmark_results/comparison_holdout.json`. Báo cáo ghi lý trình đúng tăng 7/12 → 10/12; sai được chấp nhận 1 → 0; để trống 4 → 2; thời gian quét 28.89 → 26.96 giây. Bộ này chỉ có nhãn chấm lý trình. Các số 0 ở phần chấm ngày/làn không có nghĩa tất cả ngày/làn đều nhận sai; không có tập nhãn trường đó để chấm.

**Holdout** là bộ giữ riêng để kiểm tra sau khi điều chỉnh. Nếu xem lỗi trên holdout rồi tiếp tục chỉnh theo nó, bộ đó không còn là kiểm tra độc lập cho phiên bản mới; cần thêm dữ liệu kiểm tra khác.

### 16.4. Điều phải nói rõ khi dùng số liệu để bảo vệ

Mã `ocr_engine.py` tại lúc soạn tài liệu có SHA-256:

```text
f3164a8badffbbcb44a121d07e443de83ce8b37314338d262fd6f083e17a4aaa
```

Mã “after” được ghi trong cả hai báo cáo có SHA-256:

```text
92f44315b39f30e4710d7ee8fb78870dda9fbbe5c973c2d6ec3882772c056fdd
```

SHA-256 là dấu vân tay của nội dung file; hai giá trị khác nhau cho thấy nội dung không giống hệt nhau. Nó không tự chứng minh phiên bản mới tốt hơn hoặc tệ hơn.

**Kết luận đúng:** các bảng trên là kết quả thực nghiệm đã lưu cho phiên bản được ghi trong báo cáo; chưa phải phép đo lại xác nhận cho mã hiện tại. Trong đợt viết tài liệu này đã chạy 17 test logic, **chưa chạy lại benchmark OCR ảnh thật**. Tài liệu cũ nói 13 test là mốc trước, không phải số test hiện tại.

### 16.5. Muốn đo lại thì làm gì?

Kiểm tra tất cả đường dẫn ảnh trong file inputs còn tồn tại, nhãn đúng và đầu ra sẽ ghi vào file mới. Ví dụ chạy một engine trên thư mục ảnh do bạn chuẩn bị:

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' -B benchmark_ocr.py --folder '.\anh_thu' --output '.\benchmark_results\hoc_current.json' --limit 10
```

Phải tự tạo `anh_thu` và đặt ảnh trước khi chạy. Nhãn mặc định là `benchmark_ground_truth.json`; nếu ảnh không có nhãn khớp thì không được diễn giải các bộ đếm “đúng” như phép đo chính xác cho toàn bộ ảnh đó. Cần cung cấp `--labels` với nhãn đúng theo cấu trúc script mong đợi.

Đối chiếu hai phiên bản với danh sách ảnh và nhãn sẵn có, sau khi kiểm tra đường dẫn:

```powershell
& 'C:\Users\Admin\anaconda3\python.exe' -B benchmark_compare.py --baseline benchmark_results/engine_before_tuning.py --inputs benchmark_results/baseline_current.json --output benchmark_results/comparison_hoc_lai.json
```

Không chạy các lượt benchmark OCR đồng thời khi muốn so tốc độ. Ghi lại máy, Python, phiên bản thư viện, mã nguồn, số ảnh, nhãn, thời gian nạp và thời gian quét. Đồng hồ trong GUI gồm thêm công việc theo luồng giao diện và có thể gồm nạp Reader ở lần đầu; không coi nó hoàn toàn tương đương số thời gian trong script benchmark.

### 16.6. Tự tính một bảng đánh giá và hiểu mẫu số

**Ground truth/nhãn đúng** là đáp án dùng để chấm, chẳng hạn người kiểm tra đọc ảnh và xác nhận lý trình là `km45+500`. **Benchmark** là phép đánh giá có quy trình trên một bộ dữ liệu xác định. **Baseline** là phiên bản mốc để so sánh. **Holdout** là dữ liệu giữ riêng để đánh giá, không dùng đi dùng lại để chỉnh quy tắc rồi vẫn coi là dữ liệu chưa từng biết.

Ví dụ học tính, **không phải báo cáo thực nghiệm mới**: có 10 ảnh đã biết lý trình đúng. Chương trình trả đúng 7 ảnh, trả sai 1 ảnh và để trống 2 ảnh.

| Câu hỏi cần trả lời | Phép tính | Cách hiểu |
| --- | --- | --- |
| Bao nhiêu ảnh trong cả bộ được trả đúng? | `7 / 10 = 70%` | Tỷ lệ đúng trên toàn bộ ảnh |
| Bao nhiêu ảnh có kết quả không trống? | `(7 + 1) / 10 = 80%` | Mức bao phủ: chương trình đã đưa ra đáp án cho 8 ảnh |
| Trong các đáp án đã đưa ra, bao nhiêu đúng? | `7 / 8 = 87.5%` | Tỷ lệ đúng khi có trả kết quả |
| Bao nhiêu ảnh còn cần bổ sung kết quả? | `2 / 10 = 20%` | Tỷ lệ trống, khác với trả một giá trị sai |

Ba con số 70%, 80% và 87.5% đều có thể đúng nhưng trả lời ba câu hỏi khác nhau. Khi trình bày, luôn nói rõ tử số và mẫu số. Nếu chương trình để trống cả 10 ảnh thì tỷ lệ đúng trong các kết quả đã trả không xác định vì mẫu số bằng 0; không được gọi là chính xác 100%.

**Overfitting/quá khớp** trong việc chỉnh quy tắc có thể hiểu là sửa quá sát những ảnh đã xem: các ảnh quen tốt lên nhưng ảnh mới chưa chắc tốt. Bộ holdout giúp quan sát điều này khi được giữ riêng đúng cách. Dự án dùng mô hình đã huấn luyện sẵn vẫn có thể chỉnh các quy tắc quá sát bộ ảnh quen.

**SHA-256** tạo dấu vân tay từ nội dung tệp. Nếu mã thay đổi, dấu vân tay giúp phát hiện mình đang đánh giá một nội dung khác. Nó không nói chương trình tốt hay xấu. **Tái lập kết quả/reproducibility** là có đủ mã, dữ liệu, cấu hình và cách đo để chạy lại và đối chiếu; giữ mỗi một con số phần trăm là chưa đủ.

**Tự kiểm tra:** có thể so bản A trên 10 ảnh rõ với bản B trên 100 ảnh mờ rồi kết luận B kém hơn chỉ từ tỷ lệ đúng không? **Đáp án:** chưa có cơ sở so sánh công bằng; cần cùng bộ ảnh, cách chấm và điều kiện phù hợp, đồng thời ghi rõ phiên bản.

## 17. Những giới hạn nên chủ động hiểu khi bảo vệ

### 17.1. Tách ba mức: đã có, chưa chặt, đề xuất

| Chủ đề | Bản hiện tại | Hướng cải tiến có thể giải thích |
| --- | --- | --- |
| OCR mơ hồ | Có từ chối và lưu bằng chứng | Bổ sung bộ ảnh khó, đo cả sai được chấp nhận |
| Lý trình nhập tay | Chuẩn hóa sơ bộ, chưa xác thực chặt | Dùng một parser/validator thống nhất, báo lỗi ngay |
| Tên file | Hai đường ghép tên; đầu vào tay chưa được bảo vệ đầy đủ | Một hàm xây tên dùng chung, kiểm tra tên và phạm vi thư mục trước copy |
| Ngày | EXIF ưu tiên; OCR chưa kiểm tra lịch | Kiểm tra lịch, hiển thị nguồn ngày và xung đột |
| Trạng thái sau sửa | Tên cập nhật nhưng nhãn trạng thái/tổng đếm có thể còn cũ | Tính lại trạng thái từ dữ liệu hiện tại |
| Trùng tên | Có hậu tố khi copy | Hiện tên thực đã lưu, chặn lưu lặp không chủ ý |
| Lỗi copy | Hàm trả thông báo, GUI chủ yếu đếm lỗi | Hiển thị lỗi từng dòng và cho thử lại |
| Lưu nhiều file | Chạy trong luồng giao diện | Worker riêng cho copy, tiến độ và hủy có kiểm soát |
| Quét đang chạy | Chặn quét lặp, chưa khóa mọi thao tác liên quan | Quản lý trạng thái, không để đổi nguồn gây trộn dữ liệu |
| Đóng app lúc quét | Worker daemon, chưa có cơ chế hủy hoàn chỉnh | Cờ hủy, hàng đợi, kiểm tra vòng đời widget |
| Cài môi trường | Có dò module, chưa khóa phiên bản | Ghi bộ phiên bản chạy tốt và kiểm tra import thực |
| Hàng nghìn dòng | Dựng widget cho mọi dòng | Phân trang hoặc chỉ dựng các dòng đang hiển thị |

Các mục “cải tiến” là đề xuất học tập, không phải tính năng đã được triển khai trong lần soạn tài liệu này.

### 17.2. Hai đoạn xử lý tương thích phải hiểu đúng

`KMP_DUPLICATE_LIB_OK="TRUE"` được đặt trước một số import để cho phép tiếp tục trong tình huống trùng runtime OpenMP. Đây là biến môi trường phục vụ tương thích, không phải thuật toán tăng độ chính xác OCR và không thay cho việc sửa môi trường phụ thuộc.

`_fix_torchvision_import` thử thay tạm phương thức nội bộ `_register_fake` để bỏ qua một loại `RuntimeError`, rồi import Torchvision và khôi phục phương thức. Bình luận code nêu một vấn đề thứ tự import ở phiên bản cụ thể; không suy rộng rằng mọi Torchvision đều cần bản vá này.

Khối ngoài bắt `Exception` rồi bỏ qua. Đoạn khôi phục không nằm trong `finally`, nên nếu có lỗi trước lúc khôi phục, patch có thể còn tồn tại. Khi nâng cấp môi trường cần kiểm tra lại. Cách nói phù hợp: “Đây là biện pháp tương thích trong bản hiện tại, có giới hạn; hướng tốt hơn là xác lập bộ phiên bản chạy ổn định và thu hẹp bản vá.”

### 17.3. Về độ phức tạp và hiệu năng

Với `n` ảnh, worker gọi xử lý từng ảnh nên số lượt xử lý tăng theo `n`. Nếu coi chi phí mỗi ảnh gần cố định, tổng thời gian gần `n × thời_gian_trung_bình`. Thực tế mỗi ảnh có kích thước, số box và số lần đọc lại khác nhau nên đây chỉ là ước lượng.

`get_image_files` có bước sắp xếp `n` tên, thường phân tích là O(n log n). `get_unique_path` cần O(k) lần thử khi phải đi qua k hậu tố liên tiếp đã tồn tại. `shorten_filename` dùng O(log L) vòng thử với L là số ký tự, nhưng mỗi phép tạo/đo chuỗi cũng tốn chi phí; không nên nói cả công việc đo chuỗi là O(1) tuyệt đối.

Cache tọa độ giảm chi phí tìm vị trí khi bố cục phù hợp; dừng sớm giảm lần nhận dạng; cache Reader tránh nạp mô hình lặp. Đó là các tối ưu khác nhau, cần chỉ đúng hàm khi trình bày.

### 17.4. Cách trả lời khi gặp giới hạn

Một câu trả lời vững gồm ba phần: “Bản hiện tại làm X. Tình huống Y còn giới hạn. Em đề xuất Z và sẽ kiểm tra bằng các ca A/B.” Không cần che lỗi hay hứa một thay đổi chưa được đo.

Ví dụ: “Bản hiện tại chuẩn hóa ngày OCR bằng regex, chưa xác thực ngày theo lịch. Em sẽ thêm bước `datetime.strptime` và kiểm thử ngày 31/02 cùng năm nhuận. Việc đó vẫn cần kiểm tra tác động lên bộ ảnh thực.”

## 18. Lộ trình 28 buổi để thực sự làm chủ

Mỗi buổi có thể dành 60–90 phút: khoảng 20 phút đọc, 30–45 phút thực hành, phần còn lại nói lại không nhìn tài liệu. Người mới hoàn toàn có thể cần chia một buổi thành nhiều ngày. Chỉ chuyển bài khi đạt đầu ra, không chạy theo số ngày.

| Buổi | Nội dung | Sản phẩm phải tự làm được |
| --- | --- | --- |
| 1 | Bài toán và file/thư mục | Nói được đầu vào–xử lý–đầu ra, chỉ đúng thư mục nguồn/đích |
| 2 | Python, thư viện, terminal | Mở app và giải thích lệnh chạy |
| 3 | Biến, chuỗi, số, None | Tự sửa và dự đoán 10 biểu thức nhỏ |
| 4 | List, tuple, set, dict | Tạo dict cho một ảnh và đọc từng trường |
| 5 | Điều kiện và vòng lặp | In danh sách ảnh, đánh số từ 1 |
| 6 | Hàm và return | Hoàn thành bài ghép tên có trường tùy chọn |
| 7 | Import, JSON, lỗi | Đọc bảng viết tắt, nhận ra JSON sai cú pháp |
| 8 | Class, self, tham chiếu | Giải thích App, OCRSession và dict row_data |
| 9 | Bản đồ mã nguồn | Tìm hàm theo một yêu cầu sửa mà không đoán mò |
| 10 | Khởi động và mainloop | Vẽ đường từ run.bat tới cửa sổ |
| 11 | Sự kiện và biến Tk | Giải thích command, bind, trace_add |
| 12 | Luồng quét | Vẽ worker và các callback giao diện |
| 13 | Ảnh số và tọa độ | Tính đúng crop của một ảnh giả định |
| 14 | OCR và tiền xử lý | Phân biệt detection/recognition, tính ngưỡng pixel |
| 15 | Regex | Giải thích 8 mẫu lý trình nhận/loại |
| 16 | Xác minh lý trình | Tính tay dừng sớm, support, runner_up |
| 17 | Cache | Phân biệt cache vị trí, mô hình và giá trị |
| 18 | Ngày và EXIF | Chạy parser, nêu được giới hạn ngày không tồn tại |
| 19 | Làn và JSON | Thử alias, hướng không số, cấu hình tùy chỉnh |
| 20 | Tạo tên và lưu ảnh | Chạy thử trùng tên, chứng minh file nguồn còn |
| 21 | AdaptiveTable | Giải thích co cột, cuộn, rút gọn, lịch cập nhật |
| 22 | Test và đọc lỗi | Chạy 17 test, giải thích ít nhất một mock |
| 23 | Benchmark | Tính đúng tỷ lệ đúng/sai/trống và thời gian |
| 24 | Giới hạn và thiết kế | Chọn một điểm cần cải tiến, viết tiêu chí kiểm tra |
| 25 | Dựng bản mini | Có script từ ảnh đến tên đề xuất và copy có kiểm tra |
| 26 | Luyện chạy code | Giải 7 tình huống chương 13 không nhìn đáp án |
| 27 | Bảo vệ thử | Ghi âm phần 3 phút và trả lời 15 câu ngẫu nhiên |
| 28 | Tự chấm và bù lỗ hổng | Chỉ ra chính xác file/hàm cho mọi câu mình trả lời |

**Bốn cổng tự kiểm tra:** sau buổi 7 viết được hàm ghép tên; sau buổi 14 giải thích được cả luồng và tọa độ; sau buổi 21 tự theo dõi dữ liệu qua giao diện–OCR–copy; sau buổi 28 sửa được một hành vi nhỏ và chứng minh bằng kiểm tra phù hợp.

Nếu ngày bảo vệ rất gần, ưu tiên chương 1, 3, 6, 8–11, 13, 16–17, 19–20. Đây là thứ tự ôn trọng tâm; không thay thế thời gian thực hành nền tảng.

## 19. 50 câu vấn đáp kèm câu trả lời mẫu

Đọc câu hỏi, che đáp án, trả lời thành tiếng và chỉ ra hàm liên quan. Câu mẫu là khung; hãy dùng từ của bạn và chuẩn bị ví dụ.

### Nhóm A — bài toán và kiến trúc

**1. Chương trình giải quyết bài toán gì?** Hỗ trợ tổ chức ảnh hiện trường bằng cách trích xuất lý trình, ngày, làn để đề xuất tên ảnh; người dùng kiểm tra rồi lưu bản sao. Mục đích là giảm thao tác đọc/gõ thủ công.

**2. Đầu vào và đầu ra là gì?** Đầu vào là thư mục ảnh hỗ trợ, bảng viết tắt và lựa chọn định dạng. Đầu ra là bảng kết quả cùng các bản sao tên mới sau khi người dùng lưu.

**3. Phần AI nằm ở đâu?** EasyOCR nhận dạng chữ từ pixel thông qua Reader. Regex, kiểm chứng nhiều lần đọc và ghép tên là xử lý sau nhận dạng trong code ứng dụng.

**4. Em có tự huấn luyện mô hình không?** Mã hiện tại dùng mô hình EasyOCR có sẵn để suy luận; không có quy trình huấn luyện OCR riêng. Phần cần trình bày là cách tích hợp, chọn vùng, kiểm chứng và xử lý nghiệp vụ.

**5. Tại sao tách nhiều file?** Giao diện, OCR, thao tác tệp và bảng hiển thị có trách nhiệm khác nhau. Tách ra giúp đọc, sửa và kiểm tra từng phần mà ít ảnh hưởng phần còn lại.

**6. Dự án có database hay backend không?** Bản desktop này chưa có hệ quản trị cơ sở dữ liệu hoặc máy chủ web. JSON giữ cấu hình và báo cáo; trạng thái bảng nằm trong RAM.

**7. Tesseract có chạy khi bấm quét trên app không?** Không trong đường gọi hiện tại: GUI gọi engine EasyOCR. Tesseract nằm trong các notebook thí nghiệm riêng.

**8. Khởi động từ đâu?** Dùng run.bat/shortcut qua launch.ps1 và launch_app.py, hoặc chạy main.py trực tiếp. Điểm tạo cửa sổ là App() rồi mainloop() dưới điều kiện `__name__`.

### Nhóm B — Python và giao diện

**9. Vì sao `command=self._start_scan` không có ngoặc?** Để đưa hàm cho nút gọi khi bấm. Có ngoặc thì hàm bị gọi ngay lúc xây nút.

**10. self là gì?** Là đối tượng hiện tại của phương thức; `self.rows` là danh sách thuộc cửa sổ App đó, giữ được giữa các callback.

**11. None khác chuỗi rỗng thế nào?** None biểu thị chưa có giá trị; chuỗi rỗng vẫn là kiểu chuỗi với độ dài 0. Code thường đổi None sang chuỗi rỗng khi đưa lên ô nhập.

**12. Vì sao dùng dict cho kết quả OCR?** Có nhiều trường với ý nghĩa riêng; khóa như chainage/date/error giúp nơi gọi truy cập rõ ràng. Đổi lại phải thống nhất khóa và kiểu giá trị.

**13. Vì sao dùng set cho ứng viên?** Để đếm các giá trị khác nhau, không nhầm nhiều lần đọc cùng một giá trị thành nhiều ứng viên. Số lần hỗ trợ vẫn được đếm từ list observations.

**14. Vì sao luồng nền giúp giao diện phản hồi?** Công việc OCR dài chạy ngoài callback chính; vòng sự kiện tiếp tục xử lý giao diện, các cập nhật được lên lịch bằng after.

**15. App có OCR nhiều ảnh cùng lúc không?** Worker hiện duyệt ảnh nối tiếp. Thư viện tính toán có thể dùng nhiều luồng CPU nội bộ, khác với xử lý đồng thời nhiều ảnh ở vòng Python.

**16. after(0, ...) có chạy ngay không?** Nó lên lịch callback, thực thi khi vòng sự kiện xử lý được. Không bảo đảm chạy trước câu lệnh kế tiếp trong worker.

**17. trace_add dùng để làm gì?** Theo dõi thay đổi biến Tk, chẳng hạn gõ lý trình thì tính lại tên, bật/tắt thành phần tên thì dựng lại tên các dòng.

**18. Đổi ô ngày có làm mất ngày OCR không?** Không. Ô chọn quyết định có đưa ngày vào tên hay không; `data['date']` vẫn giữ dữ liệu đã đọc.

### Nhóm C — OCR và lý trình

**19. OCR khác regex thế nào?** OCR đọc pixel thành chữ; regex tìm cấu trúc trong chuỗi chữ đã có. Regex không tự nhìn được nét số bị mờ trong ảnh.

**20. Vì sao cắt vùng ảnh?** Ưu tiên vùng thường có chữ để giảm vùng phát hiện và nhiễu. Nếu không có box lý trình thì có fallback toàn ảnh.

**21. Tại sao vùng đầu rộng 58%, cao 40%?** Code bắt đầu tại x=42% chiều rộng và kết thúc ở mép phải, nên phần còn lại là 58%. Đây là lựa chọn bố cục của dự án, không phải quy luật của OCR.

**22. Vì sao phải xử lý hướng EXIF?** Pixel và hướng hiển thị có thể khác nhau; chỉnh hướng trước giúp vùng tọa độ tương ứng với ảnh nhìn đúng chiều.

**23. Confidence 0.9 có nghĩa đúng 90% không?** Không thể khẳng định. Đó là điểm mô hình dùng làm một nguồn bằng chứng, chưa được hiệu chuẩn thành xác suất đúng trên dữ liệu dự án.

**24. Vì sao dùng hai ngưỡng 230 và 210?** Để giữ nét chữ trắng ở hai mức sáng khác nhau và giảm nền/bóng. Bản xám dự phòng giúp khi ngưỡng cố định không phù hợp.

**25. Vì sao pixel sáng lại biến thành 0?** Code đảo biểu diễn để nét chữ trắng thành chữ đen trên nền trắng. 0 là màu đen trong ảnh xám 8 bit.

**26. Khi nào xác minh dừng sớm?** Khi tất cả quan sát hợp lệ chỉ cho một giá trị và có ít nhất hai quan sát confidence ≥0.8. Khi đó không đọc tiếp các biến thể còn lại.

**27. Khi nào có thể chấp nhận dù không có hai lần đọc chắc?** Nhánh cuối B cho phép nếu best ≥0.85 và hơn đối thủ ít nhất 0.25. Phải đọc đúng cả hai nhánh công thức.

**28. Tại sao không chọn chuỗi OCR đầu tiên?** Chuỗi đầu có thể đúng định dạng nhưng sai số. Bước kiểm chứng giữ quyền từ chối; OCRLines mang quyết định này để parser không tự chấp nhận lại.

**29. “Km549+500” có bị sửa thành “km49+500” không?** Không theo parser hiện tại; km549 là giá trị hợp lệ theo mẫu và được giữ. Không xóa số chỉ vì nghĩ tuyến đường thường ngắn hơn.

**30. Nếu chỉ có “2026” thì sao?** Không có cặp km+mét với dấu cộng nên không được nhận làm lý trình. Đây là một trường hợp được kiểm thử.

**31. Cache có đoán từ ảnh trước không?** OCRSession giữ tọa độ và kích thước, đọc lại pixel ảnh hiện tại. `_reader` riêng giữ mô hình đã nạp. Không cache giá trị lý trình để điền ảnh sau.

**32. Cache đọc mơ hồ thì luôn quay lại toàn ảnh không?** Không. Cache không dùng được thì trả None để dò lại; cache trả OCRLines nhưng chainage=None thì quyết định cần kiểm tra được giữ và trả luôn.

### Nhóm D — ngày, làn và tệp

**33. Nếu EXIF và chữ ngày khác nhau thì chọn gì?** Nếu đọc được ngày EXIF theo cách hiện tại thì chọn EXIF. Bản hiện tại chưa đưa ra cảnh báo so sánh hai nguồn.

**34. “31/02/2026” có bị loại không?** Nhánh regex ngày OCR hiện chưa xác thực lịch nên có thể trả `31-02-2026`. Cần bổ sung kiểm tra datetime để hoàn thiện.

**35. “Phải tuyến” không có số làn thì ra gì?** PT, không tự biến thành L1PT. Alias và test hiện có bảo vệ trường hợp không bịa số làn.

**36. Vì sao bỏ dấu tiếng Việt khi tra bảng?** Để các biến thể có dấu/không dấu so khớp bền hơn. Việc này phục vụ đối chiếu, không có nghĩa xóa tiếng Việt khỏi toàn bộ giao diện.

**37. Lưu ảnh có thay đổi ảnh gốc không?** Nút lưu hiện gọi copy_to_folder và shutil.copy2; tạo bản sao. Hàm rename_file có trong module nhưng không được dùng ở thao tác này.

**38. Hai ảnh cho cùng tên thì sao?** get_unique_path chọn hậu tố `_2`, `_3`… chưa tồn tại rồi copy. Code chưa hiển thị lại đầy đủ tên thực sau thêm hậu tố trên mỗi dòng.

**39. Thiếu lý trình nhưng có ngày và làn thì tạo tên tự động không?** Không, build_new_filename trả None. Tuy nhiên tên gõ trực tiếp vẫn có thể được lưu vì bước lưu chưa kiểm tra lại quy tắc lý trình.

**40. Tên rút gọn có làm hỏng tên file không?** Không, shorten_filename chỉ thay chữ hiển thị ở nhãn. Dữ liệu tên đầy đủ vẫn được giữ để xử lý và xem qua tooltip.

### Nhóm E — kiểm thử, đánh giá và phản biện

**41. 17 test đạt chứng minh được gì?** Các ca logic đã viết cho parser, kiểm chứng và luồng điều phối đạt ở lần chạy. Chưa chứng minh mọi ảnh OCR đúng hoặc mọi thao tác GUI đều không lỗi.

**42. Mock OCR có phải làm giả độ chính xác không?** Mock nhằm kiểm tra logic trong tình huống kiểm soát được; không dùng nó làm số liệu độ chính xác mô hình. Đo chất lượng OCR cần ảnh thật và nhãn đúng.

**43. Tại sao phải chấm cả sai được chấp nhận và để trống?** Điền nhiều trường hơn có thể tăng cả số sai nguy hiểm. Để trống yêu cầu người dùng kiểm tra; hai loại cần được báo riêng để đánh giá đánh đổi.

**44. Kết quả 87.5% có phải của code hiện tại không?** Đây là tỷ lệ lý trình đúng trong báo cáo đã lưu; SHA-256 mã hiện tại khác mã báo cáo. Cần chạy lại mới xác nhận được kết quả cho bản hiện tại.

**45. Vì sao ngày 100% không có nghĩa cả chương trình 100%?** Ngày chỉ là một trường trên bộ mẫu cụ thể. Lý trình, làn và tỷ lệ đúng đồng thời có chỉ số khác.

**46. Vì sao dùng holdout?** Để xem các điều chỉnh có hiệu quả trên dữ liệu chưa dùng để chỉnh không. Nếu tiếp tục chỉnh dựa trên nó thì cần thêm bộ kiểm tra độc lập khác.

**47. Tối ưu nào quan trọng trong code?** Nạp Reader một lần, ưu tiên vùng nhỏ, dùng lại vị trí có kiểm tra, dừng đọc lại khi đủ bằng chứng, gom cập nhật bảng. Mỗi tối ưu tác động một phần chi phí khác nhau.

**48. Làm sao phân biệt lỗi mô hình và lỗi parser?** Xem ocr_lines cùng ảnh gốc. Nếu chữ OCR đã sai thì lỗi nhận dạng/tiền xử lý; nếu chữ đúng mà trường sai thì tìm parser; nếu trường đúng mà tên sai thì tìm logic ghép tên.

**49. Nếu được cải tiến trước một việc, chọn gì?** Có thể ưu tiên thống nhất và kiểm tra đầu vào tên/lý trình trước lưu, vì ảnh hưởng trực tiếp dữ liệu xuất. Nêu ca kiểm tra tên hợp lệ, trống, chứa ký tự cấm, có đường dẫn và trùng tên.

**50. Nếu không biết câu trả lời thì làm gì?** Nói rõ phần mình biết, giả thiết và nơi cần kiểm chứng. Ví dụ: “Em chưa khẳng định được cấu trúc nội bộ đúng với phiên bản EasyOCR đang cài; em kiểm tra phiên bản và mã thư viện trước. Trong dự án, lời gọi cụ thể nằm ở get_reader và _read_region.” Không đoán để lấp chỗ trống.

## 20. Kịch bản bảo vệ và tự chấm

### 20.1. Bài nói mở đầu khoảng 3 phút

“ChainageTag hỗ trợ đổi tên ảnh hiện trường dựa trên thông tin xuất hiện trong ảnh. Với nhiều ảnh tên gốc dài và khó nhận biết, chương trình đọc lý trình, ngày và làn đường để tạo tên có cấu trúc. Người dùng được xem lại, sửa và lưu các bản sao, giữ nguyên ảnh nguồn trong luồng giao diện hiện tại.

Chương trình có bốn phần chính: main.py điều phối giao diện; ocr_engine.py đọc ảnh và trích xuất thông tin; file_renamer.py xử lý tệp; adaptive_table.py hiển thị bảng. Bảng viết tắt tách trong JSON để thay đổi quy ước mà không phải sửa toàn bộ thuật toán.

Khi bấm quét, ứng dụng tạo một worker xử lý từng ảnh để giao diện tiếp tục phản hồi. Ảnh được chỉnh hướng theo EXIF. Engine thử dùng vị trí chữ đã học trong phiên quét; khi không dùng được sẽ tìm trong vùng trên phải rồi có phương án toàn ảnh. EasyOCR đọc chữ; riêng lý trình được đọc lại trên các biến thể ảnh và kiểm chứng bằng mức đồng thuận, confidence và chênh lệch giữa các ứng viên. Chưa đủ bằng chứng thì để trống để người dùng kiểm tra.

Ngày ưu tiên EXIF, sau đó mới đọc từ chữ; làn được nhận dạng bằng mẫu và bảng viết tắt. Tên mới ghép từ các trường và lựa chọn người dùng. Khi lưu, chương trình kiểm tra trùng tên và sao chép sang thư mục đích.

Em phân biệt kiểm thử logic với thực nghiệm ảnh thật. Bộ hồi quy hiện có 17 test đạt ở lần kiểm tra ghi trong tài liệu. Báo cáo 80 ảnh đã lưu cho thấy 70 lý trình đúng ở phiên bản được ghi nhận, nhưng mã hiện tại đã khác dấu vân tay nên cần đo lại trước khi gắn kết quả đó cho bản mới. Các hướng hoàn thiện gồm kiểm tra đầu vào tay, xác thực ngày theo lịch và quản lý trạng thái quét/lưu rõ hơn.”

Hãy sửa bài nói thành lời của bạn. Nếu chưa trực tiếp thực hiện phần nào, nói “dự án có”, “code hiện thực hiện” hoặc “em đã tìm hiểu”, không nhận đã tự làm công việc mình chưa làm.

### 20.2. Kịch bản demo 5–7 phút

1. Mở ứng dụng và chỉ nguồn/đích, hai ô chọn và bảng.
2. Chọn thư mục 3–5 ảnh đã chuẩn bị, nêu ảnh nào rõ và ảnh nào cần xem lại.
3. Quét, chỉ tiến độ và kết quả. Mở ảnh gốc bằng tên file.
4. Bấm trạng thái để xem chữ OCR, ứng viên và lý do kiểm tra.
5. Sửa một lý trình; giải thích tên mới cập nhật qua trace/callback.
6. Tắt ngày hoặc làn; giải thích dữ liệu gốc vẫn còn nhưng tên bỏ trường đó.
7. Lưu vào thư mục thử; mở kết quả và xác nhận ảnh nguồn còn nguyên.
8. Chỉ một ví dụ trùng tên nếu đã chuẩn bị và giải thích hậu tố.
9. Mở code tại hàm thầy cô yêu cầu, lần theo dữ liệu theo mẫu 6 câu.

Trước buổi demo, chạy thử mô hình trên chính máy trình bày. Đừng đợi đến buổi bảo vệ mới tải mô hình hoặc cài lại thư viện. Giữ sẵn log và ảnh ví dụ để giải thích nếu dữ liệu khó.

### 20.3. Bài kiểm tra kín: tự trả lời trước khi xem đáp án

1. `extract_chainage(["Km41+50"])` trả gì?
2. `extract_chainage(["Km39+800", "Km89+800"])` trả gì?
3. `OCRLines(["Km39+800"], chainage=None)` qua extract_chainage trả gì?
4. Quan sát 0.91 và 0.88 cùng một giá trị, không đối thủ: dừng sớm không?
5. Winner 0.92, đối thủ 0.80, hai quan sát winner ≥0.5: chấp nhận cuối không?
6. Pixel 220 với ngưỡng 230 thành bao nhiêu?
7. Ảnh 2.000×1.000 thì crop đầu của run_ocr có tọa độ gì?
8. EXIF có 29-07-2026, OCR có 28-07-2026: date là gì?
9. Đích có `a.jpg`, `a_2.jpg`, `a_4.jpg`: đường dẫn được chọn cho `a.jpg` là gì?
10. Gõ `abc` vào ô lý trình có bị normalize_chainage loại không?
11. 70 đúng, 0 sai, 10 trống: tỷ lệ đúng trên toàn bộ 80 ảnh là bao nhiêu?
12. 17 test mock đạt có thể thay benchmark không?

**Đáp án:** (1) km41+050; (2) None; (3) None; (4) có; (5) không, A bị đối thủ 0.80 chặn và B chỉ chênh 0.12; (6) 255; (7) `(840, 0, 2000, 400)`; (8) 29-07-2026 nếu EXIF đọc được; (9) a_3.jpg; (10) không, trả abc; (11) 87.5%; (12) không.

### 20.4. Thang tự chấm 100 điểm

| Năng lực | Điểm tối đa | Bằng chứng |
| --- | --- | --- |
| Nói đúng bài toán và phạm vi | 10 | Giới thiệu 1 phút không nhầm copy/rename |
| Đọc Python cơ bản | 20 | Dự đoán biến, nhánh, vòng lặp, giá trị trả về |
| Lần theo luồng chương trình | 20 | Tự vẽ từ nút quét tới file kết quả |
| Giải thích OCR và quyết định | 20 | Tính tay các ca confidence/regex/cache |
| Thực hành và điều tra lỗi | 15 | Tự chạy, sửa một bài nhỏ, kiểm tra kết quả |
| Hiểu số liệu và giới hạn | 15 | Không nhầm test/benchmark hay phiên bản số liệu |

Mốc tham khảo: 80 điểm trở lên và không có nhóm nào dưới một nửa là dấu hiệu đã hiểu tương đối chắc. Để tự tin, hãy trả lời đúng cả câu hỏi biến đổi đầu vào, không chỉ thuộc câu mẫu.

## 21. Tra cứu nhanh theo hàm và thuật ngữ

### 21.1. Thầy chỉ chức năng, mình tìm hàm nào?

| Muốn tìm | File và tên để Ctrl+F |
| --- | --- |
| Tạo cửa sổ và trạng thái đầu | `main.py`: `App.__init__`, `_build_ui` |
| Chọn thư mục và đặt đích mặc định | `main.py`: `_pick_folder` |
| Bấm quét và tạo luồng | `main.py`: `_start_scan` |
| Xử lý từng ảnh | `main.py`: `_scan_worker` |
| Tạo ô/nhãn của một dòng | `main.py`: `_add_row` |
| Chi tiết kết quả chưa chắc | `main.py`: `_show_ocr_details` |
| Sửa lý trình sinh tên | `main.py`: `normalize_chainage`, `_compute_name` |
| Đổi định dạng toàn bảng | `main.py`: `_rebuild_names` |
| Kết thúc quét | `main.py`: `_scan_done` |
| Sao chép cả danh sách | `main.py`: `_rename_all` |
| Khởi tạo mô hình | `ocr_engine.py`: `get_reader` |
| Phát hiện và đọc vùng | `ocr_engine.py`: `_read_region` |
| Điều phối vùng OCR | `ocr_engine.py`: `run_ocr` |
| Học và dùng lại vị trí | `ocr_engine.py`: `OCRSession.learn`, `OCRSession.read` |
| Xác minh từ pixel | `ocr_engine.py`: `_verify_chainage` |
| Phân tích chuỗi lý trình | `ocr_engine.py`: `_chainage_candidates`, `extract_chainage` |
| Ngày | `ocr_engine.py`: `extract_exif_date`, `extract_date`, `MONTH_MAP` |
| Làn và viết tắt | `ocr_engine.py`: `extract_lane`, `_lookup_abbreviation`, `_canonical_lane_alias` |
| Chuẩn hóa chữ/gần đúng | `ocr_engine.py`: `_normalize_lane`, `_fold_text`, `_has_fuzzy_word` |
| Gói kết quả một ảnh | `ocr_engine.py`: `extract_all`, `OCRLines` |
| Tên đề xuất ban đầu | `ocr_engine.py`: `build_new_filename` |
| Tránh trùng và ghi tệp | `file_renamer.py`: `get_unique_path`, `copy_to_folder` |
| Lấy ảnh nguồn | `file_renamer.py`: `get_image_files` |
| Co cột/rút gọn | `adaptive_table.py`: `fit_columns`, `shorten_filename`, `_layout` |
| Cuộn đồng bộ/tooltip | `adaptive_table.py`: `_scroll_x`, `_on_xview`, `_show_tip` |
| Đo và chấm | `benchmark_compare.py`: `main`, `score`; `benchmark_ocr.py`: `main` |

`crop_region` và `_ocr_image` trong engine là các hàm hỗ trợ/giữ tương thích với script chẩn đoán; luồng `run_ocr` hiện tự cắt vùng và dùng `_read_region`. Có hàm trong file không có nghĩa hàm đó luôn chạy khi bấm quét.

### 21.2. Tra cứu thuật ngữ bằng ví dụ

Bảng này dùng để nhớ lại sau khi học. Nếu một từ vẫn chưa rõ, hãy quay về mục được ghi ở cột cuối và làm ví dụ, thay vì cố học thuộc một câu định nghĩa.

| Thuật ngữ | Nghĩa và ví dụ cụ thể | Đọc chậm ở mục |
| --- | --- | --- |
| GUI | Giao diện đồ họa: bạn bấm nút Quét và xem bảng trong cửa sổ | 6.7, 12.1 |
| CLI | Giao diện dòng lệnh: bạn gõ lệnh chạy Python trong PowerShell | 2.4, 14.2 |
| API | Cách một phần mềm cho phần mềm khác gọi chức năng: `reader.readtext(...)` nhận tham số rồi trả kết quả; không cần là dịch vụ web | 7.4 |
| OCR | Đọc hình chữ từ pixel để tạo chuỗi văn bản, ví dụ hình chữ trên ảnh thành `"Km45+500"` | 7.6 |
| ROI | Vùng tập trung xử lý, ví dụ góc trên phải của ảnh | 7.5, 8.1 |
| Bounding box | Khung tọa độ bao chữ, ví dụ riêng một dòng lý trình trong ROI | 7.3, 7.5 |
| Overlay | Thông tin được phủ lên ảnh thành phần nhìn thấy, như ba dòng ngày/làn/lý trình | 0.1, 8.3 |
| Pipeline | Chuỗi bước nối đầu ra bước trước với đầu vào bước sau: ảnh → chữ → các trường → tên | 0.1 |
| Parser | Phần phân tích chuỗi: tách `Km45+500` thành km và mét để dùng tiếp | 9.8 |
| Normalization | Chuẩn hóa cách viết: `Km41+50` được parser OCR đưa về `km41+050` | 9.2, 9.8 |
| Validation | Kiểm tra hợp lệ: hỏi ngày 31 tháng 2 có tồn tại; chỉ đổi dấu `/` thành `-` chưa làm việc này | 10.7 |
| Heuristic | Quy tắc theo kinh nghiệm: thử góc trên phải trước vì nhiều ảnh có chữ ở đó; ảnh khác có thể không phù hợp | 8.1, 9.9 |
| Threshold | Mốc so sánh: mức sáng lớn hơn 230 được đổi thành đen trong phép ngưỡng này | 9.4, 9.9 |
| Confidence | Điểm mô hình cho một lần đọc, ví dụ 0.95; không phải tỷ lệ đúng đã đo trên bộ ảnh | 7.6 |
| Candidate | Một đáp án đang được xét, như `km45+500` hoặc `km45+800` | 9.9 |
| Observation | Một lần quan sát có giá trị và điểm; nhiều quan sát có thể cùng ủng hộ một candidate | 9.9 |
| Fallback | Đường dự phòng: cache không có bố cục phù hợp thì quay về dò vùng | 8.5 |
| Cache | Giữ thứ có thể dùng lại: tọa độ chữ được giữ, nội dung của ảnh mới vẫn phải đọc | 8.5 |
| Lazy initialization | Đợi lần đầu cần OCR mới tạo Reader trong `get_reader`, rồi dùng lại Reader đó | 5.3, 8.5 |
| Callback | Hàm đăng ký để gọi khi có sự kiện, như `_start_scan` khi bấm Quét | 6.7 |
| Event loop | Vòng tiếp nhận thao tác và lịch cập nhật; nó gọi hàm phù hợp khi xử lý sự kiện | 6.7 |
| Thread | Một luồng thực hiện công việc trong tiến trình; app có luồng giao diện và luồng OCR | 2.5, 6.7 |
| Race condition | Tình huống phụ thuộc thứ tự xen kẽ: app thấy tên đích chưa có, nhưng chương trình khác tạo tên đó trước khi app ghi | 11.4 |
| EXIF | Metadata có thể kèm ngày chụp và hướng ảnh; khác ngày nhìn thấy bằng mắt trên ảnh | 7.2, 10.7 |
| Unicode/UTF-8 | Unicode xác định ký tự; UTF-8 biểu diễn chúng thành byte để lưu, như lưu chữ tiếng Việt trong JSON | 4.14, 10.7 |
| JSON | Văn bản có cấu trúc, ví dụ cặp `"Làn 1 trái tuyến": "L1TT"` trong một đối tượng JSON | 4.14 |
| Mock | Bộ đọc giả trả dữ liệu định trước để kiểm tra nhánh quyết định, chưa đo khả năng OCR thật | 15.7 |
| Regression test | Test giữ lại để phát hiện một thay đổi làm hỏng hành vi cũ, như tạo tên dù thiếu lý trình | 15.7 |
| Baseline | Phiên bản mốc: giữ kết quả của bản A để so bản B trên cùng bộ ảnh | 16.6 |
| Ground truth | Đáp án dùng để chấm, như lý trình đã được người kiểm tra xác nhận trên ảnh | 16.6 |
| Holdout | Bộ ảnh giữ riêng để đánh giá sau khi chỉnh trên bộ khác | 16.6 |
| SHA-256 | Dấu vân tay nội dung tệp giúp đối chiếu phiên bản mã; không đo chất lượng OCR | 16.6 |

### 21.3. Nguồn học và cách dùng nguồn

Nguồn chính để hiểu hành vi ứng dụng là mã nguồn trong thư mục này. Khi code và câu mô tả cũ khác nhau, đối chiếu đường gọi thực sự và phép thử cụ thể. Không lấy mọi lời chú thích làm bằng chứng tính năng đã chạy đúng.

- [Python Tutorial chính thức](https://docs.python.org/3/tutorial/): đọc thêm về biến, điều kiện, hàm, lớp sau phần nền tảng trong tài liệu này; hướng dẫn gốc có giả định người đọc đã biết lập trình cơ bản.
- [Tkinter chính thức](https://docs.python.org/3/library/tkinter.html): tra cơ chế cửa sổ, sự kiện, biến và mô hình luồng.
- [EasyOCR API chính thức](https://www.jaided.ai/easyocr/documentation/): tra Reader, readtext, recognize và tham số.
- [Pillow ImageOps](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html): tra xử lý hướng EXIF.
- `test_ocr_regressions.py`: các ví dụ đầu vào–kết quả mong đợi cụ thể của dự án.
- `OCR_BENCHMARK.md` và JSON trong `benchmark_results`: bằng chứng phép đo lịch sử, luôn đọc cùng thông tin phiên bản.

## 22. Phiếu một trang trước khi vào bảo vệ

**Mình phải nói đúng:** ChainageTag là app desktop Python; GUI gọi EasyOCR chạy CPU; không huấn luyện mô hình trong mã này; quét ảnh nối tiếp bằng worker; cache chỉ nhớ mô hình/vị trí; đầu ra tự động cần lý trình; ngày/làn tùy chọn; nút lưu copy ảnh; sai và trống là hai loại khác nhau; số liệu phải gắn với phiên bản đã đo.

**Mình phải vẽ được:** chọn thư mục → `_start_scan` → `_scan_worker` → `extract_all` → `run_ocr` → kiểm chứng → ngày/làn → tên → bảng → sửa → `_rename_all` → `copy_to_folder`.

**Mình phải tính được:** crop 42%–100% chiều rộng và 0%–40% chiều cao; chuẩn hóa 41+50 thành km41+050 trong parser OCR; ngưỡng sáng >230; điều kiện dừng sớm; hai nhánh quyết định cuối; hậu tố trùng tên; tỷ lệ 70/80.

**Mình phải chỉ được:** một hàm giao diện, một hàm OCR, một hàm parser, một hàm thao tác tệp và một test liên quan đến câu đang trả lời.

**Mình phải biết giới hạn:** ngày OCR chưa xác thực lịch; nhập tay chưa kiểm tra đầy đủ; trạng thái sau sửa chưa đồng bộ hết; số liệu benchmark lưu trước không đồng nhất mã hiện tại; 17 test logic không thay được đánh giá ảnh thật.

**Bài tập cuối:** không nhìn tài liệu, tự lấy một ảnh, dự đoán từng bước xử lý, chạy ứng dụng để kiểm tra, giải thích một kết quả không như dự đoán và chỉ đúng chỗ cần sửa. Làm được điều đó là bằng chứng bạn đang làm chủ dự án, thay vì chỉ nhớ lời mô tả.
