# Team XYZ · Kiểm định nhánh B trên sequence 01–04

## Kết quả đối chiếu 01–04

**Nhóm xác nhận đúng 8/8 cờ đã xem** trên 41 track và 808 cuboid. Không có cờ sai trong mẫu. Precision tính theo từng dòng cờ được xác nhận trong [nhật ký P3](audit_log.csv), không tính theo lượt mở ảnh. Hai cờ vận tốc của ID 4 và 6 cùng mô tả một lần đổi ID. Kết quả này chưa cho biết có bao nhiêu lỗi bị bỏ sót.

| Luật | Sequence và phạm vi | Cờ báo | Đã xem | Đúng | Sai | Precision | Dòng nhật ký |
|---|---|---:|---:|---:|---:|---|---|
| calib_step | 01 · cam03 · 8–19 | 1 | 1 | 1 | 0 | 1/1 | 2–4 |
| size_drift | 01 · ID 3 · 10–19 | 1 | 1 | 1 | 0 | 1/1 | 5–7 |
| moving_only | 03 · cam05 · 0–9 | 1 | 1 | 1 | 0 | 1/1 | 10–12 |
| yaw_flip (từ size_drift) | 03 · ID 2 · 6–9 | 1 | 1 | 1 | 0 | 1/1 | 13–15 |
| implied_speed | 03 · ID 4 và 6 · 11–12 | 2 | 2 | 2 | 0 | 2/2 | 16–17 |
| size_plausible | 04 · ID 5 · 0–19 | 1 | 1 | 1 | 0 | 1/1 | 18–19 |
| no_support | 04 · ID 90 · 4–11 | 1 | 1 | 1 | 0 | 1/1 | 20–22 |
| point_drop | 01–04 | 0 | 0 | 0 | 0 | — | — |
| class_height | 01–04 | 0 | 0 | 0 | 0 | — | — |
| **Tổng** | **01–04** | **8** | **8** | **8** | **0** | **8/8** | |

**Quỹ ảnh** đã dùng 21/30 lượt, còn 9. Theo thứ tự 01–04, mỗi sequence dùng 6, 2, 8 và 5 lượt. Không có tổ hợp sequence, frame, camera trùng. Mỗi track dùng nhiều nhất 3 lượt. Hai lượt đối chứng của 02 ở dòng 8–9 không tính vào mẫu số precision.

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

- **01, cam03** — Từ frame 8, nhóm đỗ tăng từ 1,37 lên 18,71 px và nhóm chạy từ 2,89 lên 20,53 px. Nhật ký dòng 2–4 xác nhận lệch calibration trên cả xe đỗ ID 2 và xe chạy ID 7 (SNS).
- **03, cam05** — Ở frame 0–9, nhóm chạy lệch 12,48 px trong khi nhóm đỗ lệch 1,93 px. Từ frame 10, nhóm chạy còn 4,98 px. Dòng 10–12 ghi nhận xe đỗ ID 1 khớp trong khi xe chạy ID 7 lệch, phù hợp lỗi đồng bộ (SNS/PRC).
- **02** — Không có cờ. Chênh trung vị theo frame tối đa 4,48 px, dưới 6 px. Mức giảm điểm lớn nhất 28,4% tại track 7, frame 18. Dòng 8–9 ghi nhận cam01 khớp ở frame 0 và 10. Giữ bộ ngưỡng vì cả hai mẫu đối chứng đều phù hợp. Hai lượt này chưa bao phủ hết sequence.
- **03, cam01** — ID 2 đảo hướng 180° từ frame 6 và trở lại ở frame 10. Giữa frame 11 và 12, tọa độ X của ID 4 đổi từ 23,03 sang 31,48 m trong khi ID 6 đổi từ 31,54 về 23,09 m. Hai bước nhảy ngược chiều cùng 84 m/s phù hợp hoán đổi ID (LBL).
- **04** — ID 5 dài 9,50 m, vượt giới hạn 6 m trong cả đoạn 0–19 (LBL). ID 90 có 0 điểm hỗ trợ trong 8 frame. Dòng 20–22 ghi nhận không có xe ở vị trí chiếu và không bị che khuất, phù hợp box ma (LBL/MDL).

## P1 · T1 · Đối chiếu tại frame 0 của sequence 01

[Job 93 trên CVAT local](http://localhost:8080/tasks/90/jobs/93) có 10 track × 20 frame. Đối chiếu từng cặp ID và frame cho thấy cả 200 bộ tọa độ cuboid trong CVAT khớp dữ liệu nạp từ labels.json. Đây là bước kiểm tra quá trình nạp, độ chính xác của nhãn cần được đánh giá riêng.

Tại frame 0, track 2 và 7 lần lượt chứa 368 và 380 điểm LiDAR sau khi lọc mặt đường. Bảng dưới ghi khoảng cách từ tâm hình chiếu cuboid đến tâm detection 2D gần nhất, tính bằng script.

| Camera | Xe đỗ · ID 2 | Xe chạy · ID 7 |
|---|---:|---:|
| cam01 | 0,87 px | 0,78 px |
| cam03 | 1,07 px | 2,95 px |
| cam05 | Không đủ vùng nhìn | 2,27 px |

Cả năm cặp ghép hợp lệ đều lệch dưới 3 px. Trên cam05, hình chiếu ID 2 chỉ có khoảng 13 px nằm trong mép trái ảnh nên không đủ căn cứ đánh giá. Các số đo T1 chỉ dùng làm mốc đối chiếu.

## P1 · T3 · Kiểm tra chi tiết sequence 01

Nguyễn Văn Nhất (P1) đã trực tiếp kiểm tra bằng mắt trên [job 93 của CVAT](http://localhost:8080/tasks/90/jobs/93) và xác nhận đúng cả hai cờ trong [flags_01.csv](flags_01.csv). P3 ghi lại sáu lượt xem tại [dòng 2–7 của nhật ký](audit_log.csv#L2-L7).

- **cam03, frame 7, 8 và 19** — Trước mốc 8, hình chiếu bám xe đỗ ID 2 và xe chạy ID 7. Từ frame 8, cả hai cùng lệch và vẫn lệch ở frame 19.
- **cam01, frame 9, 10 và 19** — Ở frame 9, hộp ID 3 ôm sát cụm điểm và thân xe. Từ frame 10, hộp dài thêm 25% trong khi chiều rộng và chiều cao giữ nguyên. Tình trạng này còn xuất hiện ở frame 19.

Các bảng dưới đây đối chiếu ghi nhận trong nhật ký với số đo từ dữ liệu gốc.

| cam03 | Track 2, xe đỗ (px) | Track 7, xe chạy (px) | Trung vị nhóm đỗ (px) | Trung vị nhóm chạy (px) |
|---|---:|---:|---:|---:|
| Frame 7 | 0,79 | 3,03 | 1,46 | 3,49 |
| Frame 8 | 15,79 | 23,64 | 19,09 | 22,17 |
| Frame 19 | 15,95 | 22,45 | 18,01 | 20,45 |

Từ frame 7 sang 8, độ lệch trung vị của cả xe đỗ và xe chạy tăng hơn 17 px. Đến frame 19 cả hai nhóm vẫn lệch. Ma trận xoay trong `calib_log.json` thay đổi 0,90° đúng tại frame 8 trên cam03, hai camera còn lại không có bước xoay. Giá trị 1,10° trong `flags_01.csv` là góc ước lượng từ độ lệch ảnh, vượt ngưỡng 0,5°.

**Quyết định cuối cùng của nhóm — Rework cam03, frame 8–19 (SNS).** Kết quả kiểm tại [dòng 2–4 của nhật ký](audit_log.csv#L2-L4) và bước xoay tại frame 8 xác nhận lỗi ngoại chuẩn. Hiệu chỉnh cam03 từ frame 8 và chỉ bàn giao lại khi độ lệch trung vị từng frame trong đoạn 8–19 không vượt 0,5° (khoảng 8,7 px). Xem [phiếu QC](qc6.csv#L3) và [quyết định bàn giao](decision.md#L7).

| Track 3, cam01 | Dài (m) | Rộng (m) | Cao (m) | Điểm trong hộp sau lọc |
|---|---:|---:|---:|---:|
| Frame 9 | 4,352 | 1,924 | 1,538 | 358 |
| Frame 10 | 5,440 | 1,924 | 1,538 | 352 |
| Frame 19 | 5,440 | 1,924 | 1,538 | 377 |

Chiều dài tăng 25% so với trung vị ba frame đầu. Giá trị 5,440 m vẫn nằm trong dải 3–6 m của luật kích thước tuyệt đối. Luật `size_drift` phát hiện thay đổi vì 25% vượt 2 × 0,05 = 10%. Nhật ký dòng 5–7 xác nhận chiều rộng và chiều cao không đổi khi chiều dài nhảy ở frame 10.

Đối chứng cho track 3 giữ nguyên tâm, hướng, chiều rộng và chiều cao tại từng frame, chỉ đưa chiều dài về trung vị ba frame đầu. Trong cả 10 frame từ 10 đến 19, hộp dài hơn 1,088 m chứa thêm đúng 0 điểm so với hộp đối chứng sau lọc mặt đường và dùng cùng biên 0,1 m. Đề xuất Rework ID 3 đoạn 10–19 (LBL). Sau sửa, kiểm lại hai đầu hộp và yêu cầu độ lệch từng chiều so với ba frame đầu không vượt 10%.

## Độ nhạy của ngưỡng trên 01–04

Thay từng ngưỡng trong bộ nhớ, giữ nguyên các ngưỡng còn lại. So sánh cả luật, camera, ID và khoảng frame.

| moving_px | Tổng cờ | Khoảng moving_only trên sequence 03, cam05 |
|---:|---:|---|
| 4 | 8 | 0–11 |
| 5 | 8 | 0–9 |
| 6 | 8 | 0–9 |
| 7 | 9 | 0–5 và 7–9 |
| 8 | 8 | 0–5 |

Đề xuất giữ 6 px. Mốc này cao hơn 4,48 px là mức lớn nhất ở các cặp camera và sequence còn lại, đồng thời giữ đoạn liên tục như mốc 5. Thử riêng calib_min_frames 2/4, size_cv 0,04/0,06, yaw_jump_deg 100/140, v_max_car_ms 40/60, no_support_frames 2/4 và point_drop_ratio 0,4/0,6 đều giữ nguyên tám cờ và phạm vi. Kết quả này chỉ đo độ ổn định trên bộ thực hành.

## Hai luật bổ sung

1. **point_drop** so số điểm sau lọc mặt đường với trung vị ba frame liền trước của chính track, yêu cầu nền ít nhất 10 điểm và giảm ≥ 50%. ID 90 không có nền đủ mạnh, do đó chỉ no_support báo. Cần kiểm che khuất khi có cờ.
2. **class_height** gom các frame liên tiếp có chiều cao ngoài dải của lớp. Chỉ lớp Car có dữ liệu để chọn dải 1,35–1,75 m. Luật này nhạy hơn biên chiều cao 1,2–2,2 m của size_plausible. Xe cao hợp lệ có thể gây cờ sai. Lớp chưa cấu hình được bỏ qua.

Hai luật mới chưa có cờ trên 01–04. Kiểm thử giả lập xác minh điều kiện kích hoạt, chưa đo được precision thực tế của chúng.

## Kiểm tra lại

- Từ gốc repo sau khi giải nén practice vào data, chạy `python scripts/camera_medians.py` để in lại bảng trung vị và `python tests/test_branch_b.py` để kiểm logic.
- Chạy `python scripts/p1_review.py` để kiểm lại góc xoay, đối chứng chiều dài và độ nhạy ngưỡng trên 01–04. Thêm `--t1` để đo tương phản cục bộ riêng tại frame 0 của sequence 01. Script chỉ in số liệu.
- Có sử dụng AI hỗ trợ viết mã và phân tích số liệu. Chưa đưa ảnh camera vào AI. Đã đối chiếu phạm vi cờ với 21 dòng nhật ký, chạy lại các luật trên 01–04 và so sánh kết quả với CSV. Không đổi giá trị ngưỡng sau thử nghiệm độ nhạy.
