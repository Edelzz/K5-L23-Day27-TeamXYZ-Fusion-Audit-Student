# Báo cáo cá nhân · Nguyễn Hữu Lộc · 2A202603313

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hữu Lộc
- MSSV: 2A202603313
- Email: nguyenhuuloc.122004@gmail.com
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký (Team XYZ · L2-L3 · Nhánh B; phụ trách máy CVAT `sequence_02`, kiểm soát quỹ 30 lượt mở ảnh trong `ket-qua/audit_log.csv`, đối chiếu cờ với P2 và trình bày slide 2).

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ:
  - Phân tích bảng sức khỏe [track_health_02.csv](../../ket-qua/track_health_02.csv) (10 track, mỗi track 20 frame): nhóm xe đỗ ID 1–6 có vận tốc trung vị `0,41–0,57 m/s`, nhóm xe chạy ID 7–10 có vận tốc `8,64–13,06 m/s`; cả 10 track có `size_cv = 0,0`, `max_yaw_jump_deg = 0,0°`, `l_mean = 4,21–4,63 m` và `median_residual_px = 1,4–4,6 px`.
  - Đối chiếu phân bố 41 track (808 cuboid) và bảng độ lệch trung vị theo camera của `sequence_02` (`cam01`: đỗ `1,70 px` / chạy `2,31 px`; `cam03`: đỗ `1,60 px` / chạy `3,06 px`; `cam05`: đỗ `2,07 px` / chạy `2,50 px`; chênh lệch chạy − đỗ tối đa theo frame là `4,48 px`; mức giảm điểm LiDAR lớn nhất `28,4%` tại track 7 frame 18), thống nhất giữ nguyên bộ ngưỡng nhánh B trong [thresholds.yaml](../../ket-qua/thresholds.yaml): `calib_deg: 0.5`, `calib_min_frames: 3`, `moving_speed_ms: 1.0`, `moving_px: 6.0`, `size_cv: 0.05`, `yaw_jump_deg: 120`, `v_max_car_ms: 50`, `no_support_frames: 3`, `point_drop_ratio: 0.5` và `height_by_class.Car: [1.35, 1.75]`.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao):
  - Trực tiếp đóng gói `../d27-cvat/seq02.zip` và tạo task `D27-TEAMXYZ-seq02` (Task ID `70`, 10 track) trên CVAT local; kiểm chứng `sequence_02` (`cam01` frame `0` với xe đỗ ID `4` lệch `2,05 px` và frame `10` với xe chạy ID `7` tốc độ `13,06 m/s` lệch `1,34 px` — dòng 8–9 của `ket-qua/audit_log.csv`): hình chiếu khớp thân xe và cụm điểm LiDAR, xác nhận `sequence_02` sạch (0 cờ).
  - Cùng P4 đối chiếu cờ `implied_speed` trên `sequence_03` (`cam01`, frame `12`, track `6` cùng track `4`, giá trị `84 m/s` — dòng 17 của `ket-qua/audit_log.csv`): xác nhận cờ **đúng**, vì giữa frame 11 và 12 tâm XY của track 4 nhảy từ `(23,03; 5,38)` sang `(31,48; 5,32)` còn track 6 nhảy ngược từ `(31,54; 5,33)` về `(23,09; 5,30)` — lỗi hoán đổi ID (`LBL`).
- Một lần đổi ý khi thấy số liệu mới:
  - Khi bộ kiểm tra nhánh B (6 luật gốc + 2 luật bổ sung `point_drop`, `class_height`) trả về `0 cờ` trên `sequence_02`, ban đầu tôi lo ngại ngưỡng đang quá lỏng nên có thể bỏ sót lỗi nhỏ. Sau khi đối chiếu bảng trung vị 12 cặp camera × sequence (`sequence_02` chỉ `1,60–3,06 px`, chênh tối đa `4,48 px < 6,0 px`, giảm điểm tối đa `28,4% < 50%`) cùng 2 lượt kiểm ảnh đối chứng trên CVAT, tôi đổi ý: giữ nguyên ngưỡng đã chọn để tránh tăng cờ sai và kết luận `sequence_02` đạt `Release`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:
  - So sánh độ lệch hình chiếu trung vị (px) giữa **xe đỗ** và **xe chạy** trên cùng camera và cùng khoảng frame:
    - **Calibration (`SNS`)**: cả xe đỗ lẫn xe chạy đều lệch mạnh như nhau và duy trì thành bước nhảy từ một mốc frame (`seq01 cam03` f0–7 là `1,37 / 2,89 px`, sang f8–19 tăng lên `18,71 / 20,53 px`, ~`1,10°`).
    - **Đồng bộ thời gian (`SNS` hoặc `PRC`)**: xe đỗ vẫn khớp, chỉ xe chạy lệch rõ tăng theo vận tốc (`seq03 cam05` f0–9: xe đỗ `1,93 px` vs xe chạy `12,48 px`, chênh `10,55 px`; từ f10–19 chênh giảm còn `2,85 px`).

## 3. Bằng chứng

- Task CVAT local: `D27-TEAMXYZ-seq02` (Task ID `70`, 20 frame × 3 camera, 10 track từ `data/sequence_02/labels.json`, zip lưu ngoài repo tại `../d27-cvat/seq02.zip`).
- [track_health_02.csv](../../ket-qua/track_health_02.csv) (dòng 2–11): phân bố 10 track sạch của `sequence_02`.
- [audit_log.csv](../../ket-qua/audit_log.csv) (dòng 2–27): nhật ký quỹ `26 / 30` lượt cho cả 5 sequence (`seq01`: 6, `seq02`: 2, `seq03`: 8, `seq04`: 5, `seq05`: 5; mọi sequence ≤ 10, mọi track ≤ 3; còn dư `4 / 30` lượt; dòng 8–9 và 17 do P3 trực tiếp ghi nhận).
- [check_report.md](../../ket-qua/check_report.md), [flags_01..04.csv](../../ket-qua/flags_01.csv) (8/8 cờ đúng) và [flags_holdout.csv](../../ket-qua/flags_holdout.csv) (3/3 cờ đúng trên `sequence_05`: `calib_step` cam01 f12–19 `0.75 deg`, `implied_speed` track 3 & 8 f14–15 `95 / 91 m/s`).
- Ghi nhận kiểm lại: có sử dụng AI hỗ trợ kiểm tra số liệu và soạn thảo văn bản (không đưa ảnh camera vào AI); toàn bộ số liệu đã đối chiếu lại bằng `python scripts/camera_medians.py`, `python tests/test_branch_b.py`, `python -m labkit --checkpoint flags` và kiểm tra trực tiếp trên CVAT.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng là **lệch đồng bộ thời gian (time-sync)** giữa ảnh camera và LiDAR/nhãn 3D, không phải lệch calibration. Xe đỗ có vận tốc xấp xỉ 0 nên hình chiếu vẫn khớp dù lệch thời điểm chụp, còn xe chạy đã dịch chuyển trong khoảng trễ khiến hộp trượt 10 px khỏi thân xe. Mã nguyên nhân gốc là **`SNS`** (lệch đồng hồ/timestamp cảm biến) hoặc **`PRC`** (lỗi ghép cặp mốc thời gian trong quy trình xử lý).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Phải khóa ngưỡng và mã kiểm tra tại tag `lock-d27` trước khi mở và chạy `sequence_05` để đảm bảo tính độc lập của tập hold-out, tránh rò rỉ dữ liệu và tránh tối ưu quá khớp (chỉnh ngưỡng cho vừa khớp lỗi đã thấy trên 05). Nhờ khóa trước, kết quả `flags_holdout.csv` phản ánh trung thực khả năng tổng quát hóa của bộ kiểm tra trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Trong tình huống câu hỏi là 80 m/s (khác với giá trị 84 m/s khi chạy trên `sequence_03`), với bước thời gian 0,1 s tâm hộp đã nhảy ~8 m. Hai nguyên nhân có thể là: (a) **Hoán đổi track ID (ID switch)** giữa hai xe ở gần nhau; hoặc (b) **Lỗi đặt sai vị trí cuboid / nhảy tâm đơn lẻ (bad box)** ở một frame. **Một lượt mở ảnh để phân biệt**: mở đúng frame sau bước nhảy trên camera thấy rõ track đó (đối chiếu cụm điểm LiDAR); nếu thấy hai hộp vẫn bám đúng hai xe thật nhưng mã ID đổi chỗ cho nhau thì là ID switch, còn nếu hộp bật khỏi thân xe/cụm điểm sang vị trí sai thì là lỗi đặt hộp.
