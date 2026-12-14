# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): Team XYZ (TeamXYZ)
- Lớp / Level: L2-L3
- Nhánh thực hiện: B
- Repo nhóm: `K5-<Level>-DAY27-TeamXYZ-FusionAudit`

## Thành viên

Dùng cột `Bí danh` (`P1` đến `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Nguyễn Văn Nhất | 2A202603278 | nhatnvedelz@gmail.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Lê Minh Thắng | 2A202603292 | ...   | P2      | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Nguyễn Hữu Lộc | 2A202603313 | ...   | P3      | Trưởng nhật ký (`audit_log.csv`, kiểm soát quỹ 30 lượt và đối chiếu cờ) |
|   4 | Nguyễn Tiến Đạt | 2A202603289 | ...   | P4      | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |
|   5 | Nguyễn Minh Đức | 2A202604036 | ... | P5 | Điều phối, giữ giờ, tổng hợp báo cáo nhóm và 5 slide, kiểm tra nộp LMS |

Phân công CVAT theo kế hoạch. P1 giữ sequence 01, P2 giữ 04 và phụ trách 05 sau khi khóa ngưỡng, P3 giữ 02, P4 giữ 03. P5 cùng P1 xem lại cờ trên máy 01 và đối chiếu bằng chứng cho slide. P5 không tạo task riêng.

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ chọn để kiểm là track 2 (tốc độ trung vị 0,57 m/s).
- Xe chạy chọn để kiểm là track 7 (tốc độ trung vị 13,05 m/s).
- Tại frame 0 trên cam01, độ lệch so với detection 2D lần lượt là 0,87 và 0,78 px. Hai hộp chứa 368 và 380 điểm LiDAR sau lọc mặt đường.
- Nhân chứng đang bất đồng (nếu có): ... (chờ quan sát trực tiếp trên CVAT, số đo tự động chưa thay thế bước này).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
