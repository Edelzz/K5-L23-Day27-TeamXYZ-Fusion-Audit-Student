# Team XYZ · Kiểm định nhánh B trên sequence 01–04

**Bản trước khi kiểm CVAT.** 41 track, 808 cuboid, 8 cờ máy. Nhóm cần đối chiếu từng cờ với ảnh và điểm LiDAR, sau đó cập nhật checked, correct và bảng dưới. Dấu — biểu thị chưa có kết quả. Precision chỉ tính khi mẫu số lớn hơn 0.

| Luật | Sequence có cờ | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) |
|---|---|---:|---:|---:|---:|---|
| calib_step | 01 | 1 | 0 | — | — | — |
| moving_only | 03 | 1 | 0 | — | — | — |
| size_plausible | 04 | 1 | 0 | — | — | — |
| size_drift | 01 | 1 | 0 | — | — | — |
| yaw_flip (từ size_drift) | 03 | 1 | 0 | — | — | — |
| implied_speed | 03 | 2 | 0 | — | — | — |
| no_support | 04 | 1 | 0 | — | — | — |
| point_drop | — | 0 | 0 | — | — | — |
| class_height | — | 0 | 0 | — | — | — |

## Độ lệch trung vị theo camera

Mỗi mẫu n là một cặp hình chiếu cuboid và detection gần nhất trong phạm vi 120 px tại một frame. Xe chạy có tốc độ trung vị trên 1 m/s. Bảng gộp mọi cặp hợp lệ theo nhóm trong đoạn. Luật moving_only tính chênh lệch hai trung vị tại từng frame rồi lấy trung vị các chênh lệch, nên giá trị cờ có thể khác hiệu hai cột dưới đây.

| Seq | Camera | Frame | n đỗ | Đỗ (px) | n chạy | Chạy (px) |
|---|---|---|---:|---:|---:|---:|
| 01 | cam01 | 0–19 | 120 | 2.41 | 69 | 2.01 |
| 01 | cam03 | 0–19 | 80 | 15.84 | 69 | 13.28 |
| 01 | cam05 | 0–19 | 100 | 2.44 | 60 | 2.15 |
| 02 | cam01 | 0–19 | 100 | 1.70 | 70 | 2.31 |
| 02 | cam03 | 0–19 | 60 | 1.60 | 71 | 3.06 |
| 02 | cam05 | 0–19 | 80 | 2.07 | 60 | 2.50 |
| 03 | cam01 | 0–19 | 120 | 2.19 | 69 | 1.71 |
| 03 | cam03 | 0–19 | 80 | 2.05 | 69 | 2.23 |
| 03 | cam05 | 0–19 | 100 | 2.08 | 61 | 9.59 |
| 04 | cam01 | 0–19 | 120 | 2.58 | 76 | 2.09 |
| 04 | cam03 | 0–19 | 60 | 1.79 | 76 | 2.92 |
| 04 | cam05 | 0–19 | 80 | 3.08 | 63 | 2.31 |

### Đối chiếu hai đoạn quanh mốc nghi vấn của lần chạy thử

| Seq | Camera | Frame | n đỗ | Đỗ (px) | n chạy | Chạy (px) |
|---|---|---|---:|---:|---:|---:|
| 01 | cam03 | 0–7 | 32 | 1.37 | 32 | 2.89 |
| 01 | cam03 | 8–19 | 48 | 18.71 | 37 | 20.53 |
| 03 | cam05 | 0–9 | 50 | 1.93 | 35 | 12.48 |
| 03 | cam05 | 10–19 | 50 | 2.13 | 26 | 4.98 |

- **01, cam03** — Từ frame 8, nhóm đỗ tăng từ 1,37 lên 18,71 px và nhóm chạy từ 2,89 lên 20,53 px. Nghi lệch calibration. Kiểm track 2 và 7 ở hai phía mốc 8.
- **03, cam05** — Ở frame 0–9, nhóm chạy lệch 12,48 px trong khi nhóm đỗ lệch 1,93 px. Từ frame 10, nhóm chạy còn 4,98 px. Nghi lệch đồng bộ. Kiểm track 1 và 7, loại trừ ghép nhầm.
- **02** — Không có cờ. Chênh trung vị theo frame tối đa 4,48 px, dưới 6 px. Mức giảm điểm lớn nhất 28,4% tại track 7, frame 18. Giữ ngưỡng dự thảo, kiểm thêm mẫu đối chứng trước khi kết luận.
- **04** — ID 5 có chiều dài 9,50 m. ID 90 có 0 điểm hỗ trợ trong 8 frame, cần phân biệt box ma với che khuất hoặc thiếu vùng nhìn.

## P1 · Kiểm tra chi tiết sequence 01

Các số dưới đây tính từ nhãn, detection 2D và điểm LiDAR. Chưa xác nhận đúng/sai trên CVAT. Hai cờ nằm ở dòng 2 và 3 của `flags_01.csv`.

| cam03 | Track 2, xe đỗ (px) | Track 7, xe chạy (px) | Trung vị nhóm đỗ (px) | Trung vị nhóm chạy (px) |
|---|---:|---:|---:|---:|
| Frame 7 | 0,79 | 3,03 | 1,46 | 3,49 |
| Frame 8 | 15,79 | 23,64 | 19,09 | 22,17 |
| Frame 19 | 15,95 | 22,45 | 18,01 | 20,45 |

Từ frame 7 sang 8, trung vị hai nhóm cùng tăng hơn 17 px. Đến frame 19 cả hai vẫn lệch. Kiểm xem cuboid còn ôm cụm điểm LiDAR khi hình chiếu trên cam03 lệch khỏi cả hai xe không. Nếu đúng, ưu tiên kiểm calibration cam03 từ frame 8.

| Track 3, cam01 | Dài (m) | Rộng (m) | Cao (m) | Điểm trong hộp sau lọc |
|---|---:|---:|---:|---:|
| Frame 9 | 4,352 | 1,924 | 1,538 | 358 |
| Frame 10 | 5,440 | 1,924 | 1,538 | 352 |
| Frame 19 | 5,440 | 1,924 | 1,538 | 377 |

Chiều dài tăng 25% so với trung vị ba frame đầu. Giá trị 5,440 m vẫn nằm trong dải 3–6 m của luật kích thước tuyệt đối. Luật `size_drift` phát hiện thay đổi vì 25% vượt 2 × 0,05 = 10%. Cần kiểm hai đầu hộp so với thân xe và cụm điểm, đồng thời xác minh ID 3 vẫn là cùng một xe.

P1 dự kiến báo P3 trước khi mở cam03 ở frame 7, 8, 19 với ID chính 2 và cam01 ở frame 9, 10, 19 với ID chính 3. Sáu lượt dự kiến này chưa ghi vào nhật ký. Ghi cả ID 7 trong phát hiện nếu quan sát được trong cùng ảnh cam03.

## Hai luật bổ sung

1. **point_drop** so số điểm sau lọc mặt đường với trung vị ba frame liền trước của chính track, yêu cầu nền ít nhất 10 điểm và giảm ≥ 50%. ID 90 không có nền đủ mạnh, do đó chỉ no_support báo. Cần kiểm che khuất khi có cờ.
2. **class_height** gom các frame liên tiếp có chiều cao ngoài dải của lớp. Chỉ lớp Car có dữ liệu để chọn dải 1,35–1,75 m. Luật này nhạy hơn biên chiều cao 1,2–2,2 m của size_plausible. Xe cao hợp lệ có thể gây cờ sai. Lớp chưa cấu hình được bỏ qua.

Hai luật mới chưa có cờ trên 01–04. Kiểm thử giả lập xác minh điều kiện kích hoạt, chưa đo được precision thực tế của chúng.

## Kiểm tra lại

- Từ gốc repo sau khi giải nén practice vào data, chạy `python scripts/camera_medians.py` để in lại hai bảng và `python tests/test_branch_b.py` để kiểm logic.
- Có sử dụng AI hỗ trợ viết mã và phân tích số liệu. Chưa đưa ảnh camera vào AI. Nhóm cần đối chiếu kết quả với CSV và CVAT, ghi lại các thay đổi ngưỡng trước khi khóa.
