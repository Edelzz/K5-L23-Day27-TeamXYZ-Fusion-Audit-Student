# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: Team XYZ
- Lớp: L2-L3
- Nhánh thực hiện: B
- Tag khóa ngưỡng: `lock-d27` tại commit `92be533` (`92be533adfaca591e5e58496cd64861f5acc970e`)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng khóa tại `lock-d27`: xem [ket-qua/thresholds.yaml](../../ket-qua/thresholds.yaml) — gồm 6 ngưỡng gốc (`calib_deg: 0.5` giữ nguyên, `calib_min_frames: 3`, `moving_px: 6.0`, `moving_speed_ms: 1.0`, `size_cv: 0.05`, `yaw_jump_deg: 120`, `v_max_car_ms: 50`, `no_support_frames: 3`) và 2 ngưỡng nhánh B (`point_drop_ratio: 0.5`, `height_by_class.Car: [1.35, 1.75]`).
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ trên 41 track (808 cuboid, `sequence_01–04`): xem [ket-qua/check_report.md](../../ket-qua/check_report.md).
  - Kết quả xác nhận trên `sequence_01–04`: máy báo **8 cờ** (`2, 0, 4, 2`), nhóm xác nhận đúng **8/8** (`precision = 8/8`, 0 cờ sai). Hai luật nhánh B (`point_drop`, `class_height`) ghi nhận **0 cờ** trên `01–04` nên chưa đo được precision thực tế.
  - Tách nguyên nhân calibration vs đồng bộ: `sequence_01` `cam03` (`f8–19`) nhảy cả xe đỗ (`1.37 -> 18.71 px`) và xe chạy (`2.89 -> 20.53 px`) → lệch calibration (`SNS`); `sequence_03` `cam05` (`f0–9`) xe đỗ khớp (`1.93 px`) còn xe chạy lệch mạnh (`12.48 px`, chênh `9.7 px`) → lệch đồng bộ thời gian (`SNS`/`PRC`).
- Quỹ lượt mở ảnh:
  - Đã ghi trong [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv): **`21 / 30` lượt** cho `sequence_01–04` (`sequence_01`: 6, `sequence_02`: 2, `sequence_03`: 8, `sequence_04`: 5 — dòng `2–22`), còn dự phòng **9 lượt** cho `sequence_05`.
  - Đối với `sequence_05`, P2 đã xác nhận `3/3` cờ trong [ket-qua/flags_holdout.csv](../../ket-qua/flags_holdout.csv) (báo cáo P2 và [ket-qua/decision.md](../../ket-qua/decision.md) tham chiếu thêm 5 lượt kiểm trên CVAT cho `sequence_05`, nâng tổng thực tế nhóm dự kiến lên `26 / 30` lượt khi P3 hợp nhất vào `audit_log.csv`).

## 3. Kết quả sequence kiểm tra (sequence 05)

Chạy đúng một lần trên `data/sequence_05` sau tag `lock-d27` (`92be533`) với bộ ngưỡng đã khóa; chi tiết trong [ket-qua/flags_holdout.csv](../../ket-qua/flags_holdout.csv) (dòng `2–4`):

- **Tổng cờ phát hiện & xác nhận:** **3 / 3 cờ đúng** (`checked=yes, correct=yes`), 0 cờ sai; hai luật nhánh B (`point_drop`, `class_height`) cho `0` cờ.
  1. `sequence_05`, `cam01`, frame `12–19` — `calib_step = 0.75 deg` (`> 0.5°`): từ `f0–11` trung vị ~`1.5–3 px`; từ `f12–19` cả xe đỗ (`12.4–16.2 px`) lẫn xe chạy (`10.4–13.0 px`) cùng nhảy lệch → lệch calibration (`SNS`).
  2. `sequence_05`, track `3`, frame `14–15` — `implied_speed = 95 m/s` (`> 50 m/s`): hoán đổi ID với track `8` (`LBL`).
  3. `sequence_05`, track `8`, frame `14–15` — `implied_speed = 91 m/s` (`> 50 m/s`): hoán đổi ID với track `3` (`LBL`).
- `cam03` và `cam05` của `sequence_05` không ghi nhận cờ (`0` cờ).

## 4. Quyết định bàn giao và điều kiện

Tổng hợp 15 đơn vị `camera × sequence` trong [ket-qua/qc6.csv](../../ket-qua/qc6.csv) (**6 Rework**, **0 Hold**, **9 Release**; quy ước cờ cấp track được quy về `cam01` đã kiểm chứng trên CVAT) và chi tiết đơn vị nhỏ nhất trong [ket-qua/decision.md](../../ket-qua/decision.md):

| Sequence | Đơn vị xử lý | Quyết định (Mã gốc) | Bằng chứng & điều kiện mở lại |
| --- | --- | --- | --- |
| `sequence_01` | `cam03` (`f8–19`); track `3` (`f10–19`, quy `cam01`) | **Rework** (`SNS`, `LBL`) | `cam03` lệch `~1.10°` (`18.71 / 20.53 px`, `audit_log` dòng `2–4`) → hiệu chỉnh ngoại chuẩn `<= 0.5°`. Track `3` dài `5.440 m` (`+25%`, `size_cv=0.1111`, dòng `5–7`) → sửa về `~4.352 m` (`size_cv <= 0.05`). `cam01` (ngoài track `3`) & `cam05`: **Release**. |
| `sequence_02` | Toàn sequence (`cam01, cam03, cam05`, `f0–19`) | **Release** | `0` cờ; đỗ `1.60–2.07 px`, chạy `2.31–3.06 px`; chênh max `4.48 px < 6.0 px`; đối chứng `audit_log` dòng `8–9`. |
| `sequence_03` | `cam05` (`f0–9`); track `2` (`f6–9`) & track `4–6` (`f11–12`, quy `cam01`) | **Rework** (`SNS`, `LBL`) | `cam05` lệch đồng bộ `9.7 px` (dòng `10–12`) → đồng bộ lại timestamp (`< 6.0 px`). Track `2` lật yaw `180°` (dòng `13–15`) → sửa về `-180°`. Track `4–6` nhảy `84 m/s` (dòng `16–17`) → sửa ID swap (`<= 50 m/s`). `cam01` (ngoài track `2, 4, 6`) & `cam03`: **Release**. |
| `sequence_04` | Track `5` (`f0–19`) & track `90` (`f4–11`, quy `cam01`) | **Rework** (`LBL` / `MDL`) | Track `5` dài `9.50 m > 6.0 m` (dòng `18–19`) → sửa về dải `3.0–6.0 m`. Track `90` `0` điểm LiDAR trong `8` frame (dòng `20–22`) → xóa box ma và kiểm tra tiền gán nhãn. `cam03` & `cam05`: **Release**. |
| `sequence_05` | `cam01` (`f12–19`); track `3↔8` (`f14–15`, quy `cam01`) | **Rework** (`SNS`, `LBL`) | `cam01` nhảy lệch `0.75°` từ `f12` → hiệu chỉnh ngoại chuẩn `<= 0.5°`. Track `3↔8` nhảy `95` và `91 m/s` → sửa ID swap (`<= 50 m/s`). `cam03` & `cam05`: **Release**. |

## 5. Phân công nhánh B

- **P1 (Nguyễn Văn Nhất):** Chốt 8 ngưỡng nhánh B trong `thresholds.yaml`, bảng trung vị 12 cặp camera × sequence trong `check_report.md`, kiểm 6 lượt `sequence_01` trên CVAT.
- **P2 (Lê Minh Thắng):** Sinh `track_health_01..04.csv`, kiểm luật `point_drop`, cập nhật `checked/correct` cho 8/8 cờ `01–04`, khóa tag `lock-d27` (`92be533`), chạy duy nhất 1 lần và xác nhận `3/3` cờ `sequence_05` trong `flags_holdout.csv`.
- **P3 (Nguyễn Hữu Lộc):** Quản lý quỹ `audit_log.csv` (`21/30` lượt cho `01–04`), đối chiếu `sequence_02` (0 cờ) và `sequence_03` (`ID 4–6`).
- **P4 (Nguyễn Tiến Đạt):** Kiểm luật `class_height` (`808` cuboid `Car` cao `1.455–1.595 m`), xác nhận `4/4` cờ `sequence_03` (`7` lượt), lập `qc6.csv` (`15` dòng) và `decision.md`.
- **P5 (Nguyễn Minh Đức):** Điều phối và giữ mốc giờ (`15, 40, 80, 95, 135` phút), cùng P1 đối chiếu `cam03` `sequence_01` (`f7–8`), tổng hợp báo cáo nhóm, kiểm nguồn số liệu trên 5 slide, xuất [ket-qua/present.pdf](../../ket-qua/present.pdf) và kiểm tra đủ 5 báo cáo cá nhân trước khi nộp LMS.
- Hai luật bổ sung nhánh B (`point_drop`, `class_height`) đều cho `0` cờ trên cả `01–04` và `05`, do đó chưa đánh giá được precision thực tế (chỉ xác minh logic bằng bộ kiểm thử `tests/test_branch_b.py`).
- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md` (5 tệp cho 5 MSSV trong `TEAM.md`).
- Nhóm không thực hiện phần cộng điểm tùy chọn Xưởng tính năng CVAT (`ket-qua/cvat_features.md`).
