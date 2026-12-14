# Báo cáo cá nhân — NguyenTienDat-2A202603289

## 1. Thông tin thành viên

- Họ tên: Nguyễn Tiến Đạt
- MSSV: 2A202603289
- Email: nguyentiendat.qc2004@gmail.com
- Bí danh & vai trò trong nhóm: P4 · Trưởng QC (phụ trách máy CVAT 03, `ket-qua/qc6.csv`, `ket-qua/decision.md`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ:
  - `yaw_jump_deg: 120`: Trên 41 track của `sequence_01–04`, có 40/41 track đạt `max_yaw_jump_deg = 0.0°` và duy nhất `sequence_03` track `2` đạt `180.0°`. Mốc `120°` tách biệt rõ lỗi đảo hướng khỏi góc quay bình thường.
  - `v_max_car_ms: 50`: Trung vị `speed_ms` cả track cao nhất trên 41 track là `13.36 m/s`, nhưng tính vận tốc từng bước XY giữa 2 frame liền nhau phát hiện 2 bước nhảy `84.46 m/s` (track `4`) và `84.44 m/s` (track `6`) tại `sequence_03` frame `11 -> 12` (`dt = 0.10 s`). Đặt `50 m/s` ở giữa hai mức.
  - Nhánh B (`height_by_class.Car: [1.35, 1.75]`): Kiểm tra toàn bộ `808` cuboid `Car` trên `01–04` có chiều cao `1.455–1.595 m` (`0` cờ ngoài dải).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao):
  - `sequence_03`, frame `11` và `12`, track `4` & track `6`, `cam01` — cờ `implied_speed` (`84 m/s`): **Đúng**. Quan sát trực tiếp trên CVAT cho thấy tại frame `11` xe phía trước mang ID `4` `(23.03, 5.38)` và xe phía sau mang ID `6` `(31.54, 5.33)`, sang frame `12` hai ID bị hoán đổi cho nhau (`ID swap`, lỗi `LBL`).
- Một lần đổi ý khi thấy số liệu mới:
  - Ban đầu khi nhìn bảng `track_health_03.csv`, `speed_ms` trung vị cả track của track `4` (`0.55 m/s`) và track `6` (`0.45 m/s`) đều rất thấp như xe đỗ bình thường, dễ bỏ qua lỗi gán nhãn. Khi tính thêm vận tốc từng bước XY giữa hai frame liền nhau (`84.4 m/s`) và đối chiếu trên CVAT frame `11–12`, mới nhận ra trung vị cả track đã che lấp một lần hoán đổi ID tức thời.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:
  - So sánh **xe đỗ** và **xe chạy** trên cùng camera và cùng đoạn frame: lệch **calibration** làm cả xe đỗ lẫn xe chạy lệch cùng hướng/cùng khoảng px (ví dụ `seq01` `cam03` `f8–19`: đỗ `18.71 px`, chạy `20.53 px`); lệch **đồng bộ** khiến xe đỗ vẫn khớp còn xe chạy lệch mạnh theo vận tốc (ví dụ `seq03` `cam05` `f0–9`: đỗ `1.93 px`, chạy `12.48 px`).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`:
  - `ket-qua/flags_03.csv` (dòng `2–5`: xác nhận `checked=yes, correct=yes` cho `moving_only`, `yaw_flip`, và 2 cờ `implied_speed`).
  - `ket-qua/audit_log.csv` (dòng `10–16`: `7` lượt mở ảnh trực tiếp của `P4` trên `sequence_03`).
  - `ket-qua/qc6.csv` (đủ `15` dòng cho `5 sequence × 3` camera, nhất quán với `flags_01..04.csv`, `flags_holdout.csv` và `audit_log.csv`).
  - `ket-qua/decision.md` (bảng quyết định bàn giao theo đơn vị nhỏ nhất kèm điều kiện cho từng `Rework`/`Hold`).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là lỗi **đồng bộ thời gian** giữa ảnh camera và nhãn/LiDAR (do xe đỗ đứng yên nên vẫn khớp, còn xe chạy đã di chuyển một quãng trong khoảng lệch thời gian nên cuboid bị lệch theo phương chuyển động). Mã nguyên nhân: **`SNS`** (hoặc **`PRC`**).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ tính khách quan của kiểm định độc lập trên tập kiểm tra (`holdout`), tránh tinh chỉnh ngưỡng theo lỗi của `sequence_05` (*data leakage* / overfitting vào tập test), đảm bảo đánh giá đúng khả năng tổng quát hóa của bộ ngưỡng đã chọn từ `01–04`.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - Hai nguyên nhân có thể: (1) **Hoán đổi ID (`ID swap`)** tức thời giữa hai xe ở 2 frame liên tiếp khiến tâm cuboid nhảy quãng lớn; hoặc (2) **Lệch/nhảy timestamp (`dt` quá nhỏ)** hoặc **dịch chuyển sai vị trí cuboid** của chính xe đó ở 1 frame (ví dụ lỗi gán nhãn/theo dõi).
     - Một lượt mở ảnh để phân biệt: Mở camera nhìn rõ cả hai xe (ví dụ `cam01`) tại cặp frame xảy ra bước nhảy để kiểm tra xem có 2 cụm điểm/xe gần nhau bị đổi ID giữa frame `t` và `t+1` hay chỉ có 1 xe duy nhất có hộp nhảy khỏi thân xe thật. *(Lưu ý: đây là tình huống giả định `80 m/s` trong câu hỏi, khác với mức `84 m/s` thực tế đo được ở `sequence_03`.)*
