# Báo cáo cá nhân — LeMinhThang-2A202603292

## 1. Thông tin thành viên

- Họ tên: Lê Minh Thắng
- MSSV: 2A202603292
- Email: leminhthang78962@gmail.com
- Bí danh & vai trò trong nhóm: P2 · Kỹ thuật (chạy lệnh, push, tag lock-d27, holdout 05, luật point_drop)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: size_cv 0.05 (38/41 track CV=0, 03-ID4/6 ≈0,021, 01-ID3 0,111 tách biệt → drift >10% chỉ bắt 01-ID3); min_points 10 + no_support_frames 3 (track thật ≥336 điểm/hộp, 04-ID90 = 0 điểm 8/8 frame); point_drop 50% (tỉ lệ thấp nhất của track thật 0,72 ở seq02 → 0 cờ trên 01–04).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): sequence_04 / f4, f7, f11 / track 90 / cam01 – đúng (no_support). Hộp rỗng 0 điểm LiDAR suốt f4–11, không bị che, hình chiếu trên cam01 không có xe → box ma (LBL/MDL). Thêm sequence_04 ID 5 f0/f19 cam01: hộp dài 9,5 m nhưng cụm điểm chỉ nằm ở nửa giữa → một xe bị kéo dài kích thước (LBL).
- Một lần đổi ý khi thấy số liệu mới: Ban đầu nghĩ ID 5 (seq04) dài 9,5 m là hộp bao 2 xe; mở CVAT thấy chỉ một cụm điểm ở giữa, hai đầu hộp trống → kết luận 1 xe bị kéo dài kích thước, không phải gộp 2 xe.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So px xe đỗ và xe chạy trên cùng camera, cùng đoạn frame. Holdout 05 cam01: f0–11 cả hai nhóm ≈1,5–3 px; từ f12 cả xe đỗ (12,4–16,2 px) lẫn xe chạy (10,4–13,0 px) cùng nhảy và giữ tới f19 → calibration (SNS). Nếu chỉ xe chạy lệch còn xe đỗ khớp (seq03 cam05, chênh 9,7 px) → đồng bộ thời gian.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/` (`thresholds.yaml`, `audit_log.csv`, `flags_0N.csv`, `qc6.csv`, `decision.md`, `present.pdf`): track_health_01..04.csv (commit 1a6e01e); checked/correct 8/8 cờ trong flags_01..04.csv (commit 92be533); tag lock-d27 → 92be533; flags_holdout.csv chạy 1 lần với ngưỡng đã khóa, 3 cờ (commit 7c25e26) và xác nhận 3/3 đúng (commit edddb0f); audit_log.csv 5 dòng reviewer P2 của sequence_04 (ID 5 f0/f19, ID 90 f4/f7/f11) và 5 dòng của sequence_05 (ID 6 f11/f12/f19, ID 3 f14, ID 8 f15).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa camera và LiDAR: xe đỗ không di chuyển nên vẫn khớp, xe chạy đã đi thêm một đoạn trong khoảng lệch thời gian nên hộp trượt khỏi thân xe. Mã SNS (lệch timestamp cảm biến) hoặc PRC (lỗi khâu xử lý ghép thời gian); xác nhận bằng cách so px xe đỗ và xe chạy cùng camera, cùng đoạn frame (như seq03 cam05, chênh 9,7 px).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để holdout đo đúng khả năng tổng quát của ngưỡng. Nếu xem 05 rồi mới chỉnh thì ngưỡng bị "học theo" dữ liệu kiểm tra, kết quả đẹp giả. Tag lock-d27 (92be533) chứng minh ngưỡng không đổi trước khi chạy 05 đúng một lần.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Hoán đổi ID giữa hai xe gần nhau ở cặp frame đó (LBL); (2) hộp của chính xe đó bị đặt sai vị trí ở một frame (LBL, hoặc lỗi timestamp nếu do cảm biến). Mở ảnh tại frame sau bước nhảy, chọn track bị cờ: nếu hộp mới nằm trên một xe khác và ID kia nhảy ngược lại thì là hoán đổi ID (như holdout 05: ID 3↔8 tại f15, 95 và 91 m/s); nếu hộp nằm ở chỗ không có xe và frame kế tiếp quay về đúng vị trí thì là một hộp đặt sai.