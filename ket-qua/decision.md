# Quyết định bàn giao · Day 27

> Quy ước quy cờ track trong `qc6.csv`: mỗi cờ cấp track (`size_drift`, `yaw_flip`, `implied_speed`, `size_plausible`, `no_support`) được quy về **1 camera** đã trực tiếp kiểm chứng trên CVAT (`cam01`), không nhân ba sang các camera khác.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| `sequence_01` | `cam03`, frame `8–19` | **Rework** (`SNS`) | Trung vị đỗ tăng `1.37 -> 18.71 px`, chạy `2.89 -> 20.53 px` (`~1.10 deg > 0.5 deg`); `audit_log` dòng 2–4 | Hiệu chỉnh lại ngoại tham số `cam03` từ frame `8` và kiểm lại độ lệch trung vị `<= 0.5 deg` (`~8.7 px`). |
| `sequence_01` | Track `3`, frame `10–19` | **Rework** (`LBL`) | Chiều dài nhảy `4.352 -> 5.440 m` (`+25%`, `size_cv = 0.1111 > 0.05`, `352–377` điểm); `audit_log` dòng 5–7 | Sửa chiều dài cuboid track `3` đoạn `f10–19` khớp cụm điểm và thân xe (`~4.35 m`), kiểm `size_cv <= 0.05`. |
| `sequence_01` | `cam01` (ngoài track `3`), `cam05` (`f0–19`) | **Release** | `cam01`: đỗ `2.41 px`, chạy `2.01 px`; `cam05`: đỗ `2.44 px`, chạy `2.15 px` | — |
| `sequence_02` | Toàn sequence (`cam01`, `cam03`, `cam05`, `f0–19`) | **Release** | `0` cờ; đỗ `1.60–2.07 px`, chạy `2.31–3.06 px`; chênh max `4.48 px < 6.0 px`; `audit_log` dòng 8–9 | — |
| `sequence_03` | `cam05`, frame `0–9` | **Rework** (`SNS` / `PRC`) | Nhóm đỗ `1.93 px`, nhóm chạy `12.48 px` (`moving-static = 9.7 px > 6.0 px`); đoạn `f10–19` chạy giảm còn `4.98 px`; `audit_log` dòng 10–12 | Đồng bộ lại timestamp giữa ảnh `cam05` và nhãn LiDAR đoạn `f0–9`, kiểm lại chênh lệch `< 6.0 px`. |
| `sequence_03` | Track `2`, frame `6–9` | **Rework** (`LBL`) | `yaw` lật `-180.0° -> 0.0°` tại `f6–9` rồi về `-180.0°` tại `f10` (`180° > 120°`); `audit_log` dòng 13–15 | Sửa hướng `yaw` track `2` đoạn `f6–9` về đúng hướng đầu xe (`-180°`). |
| `sequence_03` | Track `4` & Track `6`, frame `11–12` | **Rework** (`LBL`) | Bước nhảy XY `8.45 m / 0.10 s = 84.4 m/s > 50 m/s` (hoán đổi vị trí `(23.03, 5.38)` ↔ `(31.48, 5.32)`); `audit_log` dòng 16–17 | Đối chiếu lại hai track qua cặp frame `11–12`, sửa liên kết ID swap và xác nhận vận tốc bước sau sửa `<= 50 m/s`. |
| `sequence_03` | `cam01` (ngoài track `2, 4, 6`), `cam03` (`f0–19`) | **Release** | `cam01`: đỗ `2.19 px`, chạy `1.71 px`; `cam03`: đỗ `2.05 px`, chạy `2.23 px` | — |
| `sequence_04` | Track `5`, frame `0–19` | **Rework** (`LBL`) | Chiều dài `9.50 m` vượt dải `Car` `3.0–6.0 m`, `median_residual = 8.5 px`; `audit_log` dòng 18–19 | Sửa kích thước chiều dài track `5` về đúng phạm vi xe con (`3.0–6.0 m`) khớp cụm điểm LiDAR. |
| `sequence_04` | Track `90`, frame `4–11` | **Rework** (`LBL` / `MDL`) | `8` frame liên tiếp đều `0` điểm LiDAR sau lọc (`< 10`), không có xe thật trên ảnh `cam01`; `audit_log` dòng 20–22 | Xóa box ma track `90` đoạn `f4–11` và kiểm lại nguyên nhân phát sinh ở quy trình/mô hình tiền gán nhãn. |
| `sequence_04` | `cam03`, `cam05` (`f0–19`) | **Release** | `cam03`: đỗ `1.79 px`, chạy `2.92 px`; `cam05`: đỗ `3.08 px`, chạy `2.31 px` | — |
| `sequence_05` | `cam01`, frame `12–19` | **Rework** (`SNS`) | Trung vị `f0–11` ~`1.5–3 px` (f11: đỗ `2.7 px`, chạy `2.8 px`); từ `f12–19` cả xe đỗ (`12.4–16.2 px`) và xe chạy (`10.4–13.0 px`) cùng nhảy lệch `0.75 deg > 0.5 deg`; `audit_log` dòng 23–25 | Hiệu chỉnh lại ngoại tham số `cam01` từ frame `12–19` để độ lệch trung vị về `<= 0.5 deg` (`~8.7 px`). |
| `sequence_05` | Track `3` & Track `8`, frame `14–15` | **Rework** (`LBL`) | Bước nhảy XY `95 m/s` (ID `3`) và `91 m/s` (ID `8`) `> 50 m/s`; ID `3` `(18.9, -6.1) -> (13.6, 1.8)`, ID `8` ngược lại từ `f15` (cùng 1 hộp/cụm điểm); `audit_log` dòng 26–27 | Đối chiếu lại hai track qua cặp frame `14–15`, sửa liên kết ID swap `3↔8` và xác nhận vận tốc bước sau sửa `<= 50 m/s`. |
| `sequence_05` | `cam03`, `cam05` (`f0–19`) | **Release** | Không có cờ calibration hay đồng bộ (`0` cờ trong `flags_holdout.csv`) | — |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.
