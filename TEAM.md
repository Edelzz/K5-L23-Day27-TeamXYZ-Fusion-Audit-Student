# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): Team XYZ (TeamXYZ)
- Lớp / Level: L2-L3
- Nhánh thực hiện: B
- Repo nhóm hiện tại: [K5-L23-Day27-TeamXYZ-Fusion-Audit-Student](https://github.com/Edelzz/K5-L23-Day27-TeamXYZ-Fusion-Audit-Student)

## Thành viên

Dùng cột `Bí danh` (`P1` đến `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Nguyễn Văn Nhất | 2A202603278 | nhatnvedelz@gmail.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố) |
|   2 | Lê Minh Thắng | 2A202603292 |  | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp) |
|   3 | Nguyễn Hữu Lộc | 2A202603313 | nguyenhuuloc.122004@gmail.com | P3 | Trưởng nhật ký (`audit_log.csv`, kiểm soát quỹ 30 lượt và đối chiếu cờ) |
|   4 | Nguyễn Tiến Đạt | 2A202603289 |  | P4 | Trưởng QC (`qc6.csv`, kiểm mỗi nhận định có một con số) |
|   5 | Nguyễn Minh Đức | 2A202604036 |  | P5 | Điều phối, giữ giờ, tổng hợp báo cáo nhóm và 5 slide, kiểm tra nộp LMS |

Phân công CVAT theo kế hoạch. P1 giữ sequence 01, P2 giữ 04 và phụ trách 05 sau khi khóa ngưỡng, P3 giữ 02, P4 giữ 03. P5 cùng P1 xem lại cờ trên máy 01 và đối chiếu bằng chứng cho slide. P5 không tạo task riêng.

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- [CVAT local · Task 90, job 93](http://localhost:8080/tasks/90/jobs/93) đã nạp đủ 20 frame và 10 track. Đối chiếu 200 cuboid theo track_id và frame với labels.json cho sai số tọa độ lớn nhất bằng 0.
- Xe đỗ chọn để kiểm là track 2 (tốc độ trung vị 0,57 m/s).
- Xe chạy chọn để kiểm là track 7 (tốc độ trung vị 13,05 m/s).
- Tại frame 0 trên cam01, độ lệch so với detection 2D lần lượt là 0,87 và 0,78 px. Hai hộp chứa 368 và 380 điểm LiDAR sau lọc mặt đường.
- Tại frame 0, độ lệch tâm tính từ dữ liệu của cả hai xe trên cam01 và cam03 đều dưới 3 px. Trên cam05, track 7 có độ lệch 2,27 px, còn track 2 chỉ hiện một phần sát mép trái nên chưa đủ căn cứ để đánh giá. Xem phương pháp và giới hạn trong [báo cáo kiểm tra](ket-qua/check_report.md). Sáu lượt kiểm T3 của P1 được ghi riêng tại [nhật ký, dòng 2–7](ket-qua/audit_log.csv#L2-L7).

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
