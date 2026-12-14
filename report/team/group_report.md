# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: Team XYZ
- Lớp: L2-L3
- Nhánh thực hiện: B
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng dự thảo trước khi khóa `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Quỹ lượt mở ảnh đã dùng: `... / 30` lượt (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27`:

...

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

...

## 5. Phân công nhánh B

- P1 kiểm bảng độ lệch trung vị của 12 cặp camera và sequence. P2 kiểm luật point_drop. P3 quản lý nhật ký, kiểm quỹ 30 lượt và đối chiếu các cờ đã xem. P4 kiểm luật class_height và QC.
- Nguyễn Minh Đức (P5) theo dõi các mốc 80 và 135 phút, tổng hợp báo cáo nhóm, đối chiếu nguồn số liệu trên 5 slide và xuất `ket-qua/present.pdf`. P5 phụ trách trình bày quyết định bàn giao ở slide 5 và kiểm tra đủ 5 báo cáo cá nhân.
- Kết quả tự động trên 01–04 lần lượt là 2, 0, 4, 2 cờ. Hai luật bổ sung chưa phát cờ. Chờ đối chiếu CVAT để đánh giá precision.

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
