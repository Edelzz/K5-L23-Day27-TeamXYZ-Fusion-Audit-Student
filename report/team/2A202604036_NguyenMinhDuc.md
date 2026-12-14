# Báo cáo cá nhân — NguyenMinhDuc-2A202604036

## 1. Thông tin thành viên

- Họ tên: Nguyễn Minh Đức
- MSSV: 2A202604036
- Email: nmduc2504 (tài khoản CVAT local theo nhóm Team XYZ)
- Bí danh & vai trò trong nhóm: P5 · Điều phối, giữ giờ, kiểm nguồn số liệu trên 5 slide, tổng hợp `report/team/group_report.md`, xuất `ket-qua/present.pdf` và kiểm tra nộp LMS (xem lại CVAT cùng P1 tại máy `sequence_01`, không tạo task riêng).

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đối chiếu tổng **41 track / 808 cuboid** trên `track_health_01..04.csv` và thống nhất cùng P1 khóa bộ ngưỡng nhánh B trong `ket-qua/thresholds.yaml`: `calib_deg: 0.5` (tiêu chí lô), `calib_min_frames: 3` (tách nhiễu 1–2 frame khỏi bước lệch 12 frame ở `cam03/01` > `8.73 px`), `moving_px: 6.0` (chênh tối đa các cam sạch là `4.48 px`, tách hẳn mức `9.7 px` của `cam05/03`), `moving_speed_ms: 1.0` (xe đỗ `0.36–0.75 m/s`, xe chạy `6.77–13.36 m/s`), `size_cv: 0.05` (`40/41` track `<= 0.021`, tách track `3` = `0.1111`), `yaw_jump_deg: 120` (`40/41` track `0°`, tách track `2/03` = `180°`), `v_max_car_ms: 50` (giữa max trung vị `13.36 m/s` và bước nhảy `84 m/s`), `no_support_frames: 3` (track `90/04` có `8` frame `0` điểm), `point_drop_ratio: 0.5` và `height_by_class.Car: [1.35, 1.75]` (`808` cuboid `Car` cao `1.455–1.595 m`).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_01` / frame `7` và `8` (cùng đối chiếu mốc cuối `19`) / track `2` (xe đỗ) và track `7` (xe chạy) / `cam03` — cờ `calib_step` (`1.10 deg`): **Đúng**. Tôi cùng P1 kiểm tra trực tiếp trên máy `01` ([Task 90, job 93](http://localhost:8080/tasks/90/jobs/93), dùng lại đúng ảnh đã mở nên không phát sinh thêm lượt). Tại frame `7`, hình chiếu bám sát thân xe (`ID 2: 0.79 px`, `ID 7: 3.03 px`); sang frame `8`, cả xe đỗ lẫn xe chạy đều lệch mạnh (`ID 2: 15.79 px`, `ID 7: 23.64 px`; trung vị đỗ `19.09 px`, chạy `22.17 px`) và duy trì tới frame `19`, phù hợp bước xoay `0.90°` trong `calib_log.json` → lỗi calibration (`SNS`).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu khi lập khung slide 2 cho nhánh B, tôi dự kiến tính precision chung cho toàn bộ 8 luật (kể cả 2 luật mới `point_drop` và `class_height`). Sau khi rà lại `check_report.md` thấy mức giảm điểm tối đa trên `01–04` chỉ là `28.4%` (`< 50%`) và toàn bộ `808` hộp `Car` nằm gọn trong `1.455–1.595 m` nên hai luật mới phát `0` cờ trên cả `01–04` và `05`, tôi đổi cách trình bày trên slide 2 và `group_report.md`: tách riêng `8/8` (`precision = 8/8`) cho các luật đã phát cờ và ghi rõ `0` cờ / chưa tính được precision thực tế cho 2 luật nhánh B. Tương tự, khi rà soát các commit bổ sung của nhóm (`8897b25` của P1 và `67453e7` của P3), tôi đã cập nhật lại `group_report.md` và `present.pdf` để phản ánh đúng `26/30` lượt trong `audit_log.csv` (gồm 5 lượt `sequence_05` ở dòng `23–27`) và quyết định thống nhất `Rework (SNS)` cho `sequence_01 cam03`.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh độ lệch hình chiếu (px) của **xe đỗ** và **xe chạy** trên cùng camera và cùng khoảng frame:
  - **Lệch calibration (`SNS`):** cả xe đỗ lẫn xe chạy đều lệch cùng lúc với biên độ tương đương (`seq01 cam03 f8–19`: đỗ `18.71 px`, chạy `20.53 px`; `seq05 cam01 f12–19`: đỗ `12.4–16.2 px`, chạy `10.4–13.0 px`).
  - **Lệch đồng bộ (`SNS`/`PRC`):** xe đỗ đứng yên vẫn khớp ảnh, chỉ xe chạy lệch rõ theo vận tốc (`seq03 cam05 f0–9`: đỗ `1.93 px`, chạy `12.48 px`, chênh `9.7 px`).

## 3. Bằng chứng

- [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv) (dòng `2–4` cho `cam03` `seq01`, tổng quỹ `26/30` lượt từ dòng `2–27` gồm cả `5` lượt `seq05` ở dòng `23–27`).
- [ket-qua/check_report.md](../../ket-qua/check_report.md) (dòng `7–18`, `26–49`): bảng precision `8/8` và bảng trung vị 12 cặp camera × sequence (nguồn Slide 1–3).
- [ket-qua/flags_holdout.csv](../../ket-qua/flags_holdout.csv) (dòng `2–4`): `3/3` cờ đúng trên `sequence_05` sau tag `lock-d27` tại commit `92be533` (nguồn Slide 4).
- [ket-qua/qc6.csv](../../ket-qua/qc6.csv) (dòng `2–16`, `15` đơn vị `camera × sequence`: `6 Rework`, `9 Release`) và [ket-qua/decision.md](../../ket-qua/decision.md) (dòng `5–21`): nguồn Slide 5 và Mục 4 của báo cáo nhóm.
- [report/team/group_report.md](group_report.md) và [ket-qua/present.pdf](../../ket-qua/present.pdf) (5 trang): sản phẩm tổng hợp và trình bày do P5 biên soạn.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nhiều khả năng nằm ở **đồng bộ thời gian (time synchronization)** giữa camera và LiDAR/nhãn 3D, không phải lệch calibration. Xe đỗ có vận tốc gần `0` nên vị trí không đổi giữa hai mốc thời gian và vẫn khớp ảnh; xe chạy đã di chuyển một đoạn trong khoảng trễ thời gian nên hình chiếu cuboid bị trượt `10 px` khỏi thân xe. Mã nguyên nhân là **`SNS`** (lệch timestamp/đồng hồ cảm biến) hoặc **`PRC`** (lỗi quy trình ghép cặp timestamp).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Khóa ngưỡng và mã kiểm tra tại tag `lock-d27` (`92be533`) trước khi mở hoặc chạy `sequence_05` để giữ tính độc lập của tập kiểm tra (`holdout`), tránh rò rỉ dữ liệu (*data leakage*) hay chỉnh ngưỡng cho vừa khít lỗi của `05` (*overfitting*). Nhờ vậy, kết quả `flags_holdout.csv` phản ánh trung thực khả năng tổng quát hóa của bộ kiểm tra trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Với nhịp `0.1 s/frame`, vận tốc giả định `80 m/s` (khác với mức `84 m/s` đo thực tế ở `sequence_03` và `91–95 m/s` ở `sequence_05`) tương ứng bước nhảy tâm cuboid ~`8 m` chỉ trong 1 frame. Hai nguyên nhân có thể là: (1) **Hoán đổi ID (`ID swap`)** giữa hai xe ở gần nhau; hoặc (2) **Đặt sai vị trí cuboid / nhảy tâm đơn lẻ** của một xe tại frame đó (hoặc lỗi timestamp cục bộ). **Một lượt mở ảnh để phân biệt:** mở camera nhìn rõ hiện trường tại frame ngay sau bước nhảy và chọn track bị cờ; nếu thấy hộp mới nằm đè lên một xe khác và ID của xe kia nhảy ngược về vị trí cũ thì là **hoán đổi ID**, còn nếu hộp bật sang vị trí trống hoặc sai thân xe trong khi các track xung quanh giữ nguyên thì là **lỗi đặt hộp đơn lẻ**.
