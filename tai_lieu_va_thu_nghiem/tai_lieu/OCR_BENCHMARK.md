# Kiểm tra OCR — 16/10/2026

Bản đối chiếu là mã đang có trong workspace khi bắt đầu sửa, được lưu tại
`benchmark_results/engine_before_tuning.py`. Các ảnh nguồn chỉ được đọc.

Thay đổi tập trung vào bước xác minh lý trình: tách chữ trắng khỏi nền và bóng
đổ bằng hai mức sáng, giữ ảnh xám làm phương án dự phòng, dùng bộ giải mã greedy
và dừng sớm khi có hai lần đọc rõ, thống nhất. Không sửa chuỗi số dựa theo ảnh
trước hoặc tên file. Các kết quả mâu thuẫn vẫn được đưa vào diện kiểm tra.

## Kết quả 80 ảnh

Nguồn: `benchmark_results/comparison_final.json`, hai bản cùng mô hình CPU,
12 luồng, nạp mô hình chung 7,76 giây.

| Chỉ tiêu | Trước | Sau |
| --- | ---: | ---: |
| Lý trình đúng | 54/80 (67,5%) | 70/80 (87,5%) |
| Lý trình sai được chấp nhận | 2 | 0 |
| Lý trình để trống, cần kiểm tra | 24 | 10 |
| Ngày đúng | 80/80 | 80/80 |
| Làn đường đúng | 64/80 | 65/80 |
| Cả ba trường cùng đúng | 46/80 | 61/80 |
| Thời gian OCR, không gồm nạp mô hình | 211,22 giây | 192,72 giây |
| Trung bình mỗi ảnh | 2,64 giây | 2,41 giây |

Thời gian giảm 8,76% trong lần đo này. Độ chính xác lý trình cải thiện rõ;
tốc độ chỉ cải thiện nhẹ và làn đường vẫn cần cải thiện. Không diễn giải kết
quả 0 lỗi lý trình trên bộ này thành bảo đảm không có lỗi ở ảnh khác.

13 kiểm tra hồi quy đã chạy thành công, gồm giữ nguyên chữ số, từ chối kết
quả mâu thuẫn, không dùng giá trị từ ảnh trước và dừng đọc sớm khi đã thống nhất.

## Kiểm tra thêm 12 ảnh

Nguồn: `benchmark_results/comparison_holdout.json`. Không điều chỉnh thuật toán
sau khi chạy bộ ảnh bổ sung này.

| Chỉ tiêu | Trước | Sau |
| --- | ---: | ---: |
| Lý trình đúng | 7/12 | 10/12 |
| Lý trình sai được chấp nhận | 1 | 0 |
| Cần kiểm tra | 4 | 2 |
| Thời gian OCR | 28,89 giây | 26,96 giây |

## Cách đo

`benchmark_compare.py` nạp một mô hình OCR dùng chung, giữ phiên quét riêng cho
hai bản, chạy cùng ảnh và đảo thứ tự trước/sau ở mỗi ảnh. Thời gian quét không
gồm thời gian nạp mô hình; thời gian nạp được ghi riêng trong JSON. Không chạy
hai tiến trình OCR cùng lúc khi đo tốc độ.

Từ thư mục dự án, chuyển vào thư mục kiểm thử rồi chạy bằng Python đã cài
đủ thư viện. Các script tự tìm mã nguồn trong `chuong_trinh/`:

```powershell
Set-Location tai_lieu_va_thu_nghiem/kiem_thu
& 'C:\Users\Admin\anaconda3\python.exe' -B benchmark_compare.py --baseline benchmark_results/engine_before_tuning.py --inputs benchmark_results/baseline_current.json --output benchmark_results/comparison_final.json
& 'C:\Users\Admin\anaconda3\python.exe' -B benchmark_compare.py --baseline benchmark_results/engine_before_tuning.py --inputs benchmark_results/holdout_paths.json --labels benchmark_results/holdout_labels.json --output benchmark_results/comparison_holdout.json
& 'C:\Users\Admin\anaconda3\python.exe' -B -m unittest test_ocr_regressions -v
```

80 ảnh đầu dùng nhãn có sẵn trong `benchmark_ground_truth.json`. 12 ảnh kiểm
tra bổ sung nằm ngoài bộ 80 ảnh; lý trình được đọc trực tiếp trên
`benchmark_results/holdout_sheet.jpg` và lưu trong `holdout_labels.json`.
Bộ bổ sung chỉ chấm lý trình, không chấm ngày hoặc làn đường.

Kết quả trên các bộ này không đại diện cho mọi loại ảnh. Chữ bị đè lên biển xe,
ảnh mờ hoặc bố cục khác vẫn có thể cần đối chiếu thủ công. Ngưỡng tin cậy OCR
không phải xác suất đúng đã được hiệu chuẩn.
