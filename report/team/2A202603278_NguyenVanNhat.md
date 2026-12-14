# Báo cáo cá nhân · Nguyễn Văn Nhất · 2A202603278

**Kết quả P1** · Tôi đã trực tiếp kiểm tra bằng mắt trên CVAT và xác nhận đúng 2/2 cờ của sequence 01 qua 6 lượt xem. Tôi đề xuất giữ các ngưỡng hiện tại.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Văn Nhất
- MSSV: 2A202603278
- Email: nhatnvedelz@gmail.com
- Team XYZ · L2-L3 · Nhánh B
- P1 · Trưởng guideline, phụ trách sequence 01 và bảng độ lệch theo camera.

## 2. Đề xuất ngưỡng và kiểm định

**Kích thước xe.** Trong 41 track của bốn sequence, 40 track có CV kích thước không quá 0,021. Track 3 của sequence 01 có CV 0,1111. Đề xuất giữ `size_cv = 0.05`. Luật so từng chiều với trung vị ba frame đầu, do đó mức biến đổi kích hoạt là trên 10%. Từ frame 10, chiều dài hộp của track 3 tăng 25% từ 4,352 lên 5,440 m.

**Phân biệt calibration và đồng bộ.** So hai nhóm xe trên cùng camera ở hai phía của mốc nghi vấn. Trên cam03 của sequence 01, trung vị nhóm xe đỗ tăng từ 1,37 lên 18,71 px và nhóm xe chạy từ 2,89 lên 20,53 px khi chia đoạn ở frame 8. Dấu hiệu nghiêng về calibration. Trên cam05 của sequence 03 ở frame 0–9, nhóm đỗ chỉ lệch 1,93 px trong khi nhóm chạy lệch 12,48 px. Trường hợp sau cần kiểm đồng bộ thời gian.

**Đối chiếu CVAT.** [Task 90, job 93](http://localhost:8080/tasks/90/jobs/93) có đủ 200 cuboid. Ở frame 0 trên cam01, hai track 2 và 7 có 368 và 380 điểm trong hộp, độ lệch tâm tương ứng 0,87 và 0,78 px. Các số đo này là mốc tham chiếu trước khi đối chiếu hai cờ. Track 2 trên cam05 bị cắt ở mép nên không dùng làm đối chứng ở camera này.

**Quan sát trực tiếp trên job 93**

- **cam03 · frame 7, 8 và 19.** Ở frame 7, tôi thấy hình chiếu cuboid bám sát cả xe đỗ ID 2 và xe chạy ID 7. Sang frame 8, hình chiếu của cả hai xe cùng lệch và đến frame 19 vẫn còn lệch. Vì xe đỗ cũng bị ảnh hưởng, tôi xác nhận cờ `calib_step` là đúng.
- **cam01 · frame 9, 10 và 19.** Ở frame 9, tôi thấy hộp ID 3 ôm sát thân xe và cụm điểm LiDAR. Sang frame 10, hộp dài ra trong khi chiều rộng và chiều cao vẫn giữ nguyên. Ở frame 19, hộp vẫn dài hơn thân xe. Tôi xác nhận cờ `size_drift` là đúng.

Sáu lượt xem được ghi tại [nhật ký nhóm, dòng 2–7](../../ket-qua/audit_log.csv#L2-L7). Bảng dưới đây dùng số liệu tính bằng script để đối chiếu với quan sát của tôi.

| Cờ | Đối chiếu và kết luận | Đề xuất |
|---|---|---|
| calib_step · cam03 · frame 8–19 | Từ frame 7 sang 8, độ lệch của xe đỗ ID 2 tăng từ 0,79 lên 15,79 px và của xe chạy ID 7 tăng từ 3,03 lên 23,64 px. Cả hai vẫn lệch tại frame 19. Ma trận ngoại chuẩn thay đổi 0,90° đúng tại frame 8. | Tôi thống nhất với [quyết định Rework của nhóm](../../ket-qua/decision.md#L7) cho cam03, frame 8–19 (SNS). Sau khi hiệu chỉnh ngoại chuẩn, độ lệch trung vị từng frame phải ≤ 0,5° (khoảng 8,7 px). |
| size_drift · cam01 · ID 3 · frame 10–19 | Hộp ở frame 9 dài 4,352 m. Từ frame 10, hộp dài thêm 1,088 m nhưng không chứa thêm điểm LiDAR nào trong 10/10 frame khi so với hộp cùng tâm, cùng hướng và chiều dài ban đầu. | Rework ID 3 trong đoạn 10–19 (LBL). Kiểm lại hai đầu hộp và mức thay đổi kích thước tối đa 10%. |

**Thay đổi sau khi thử ngưỡng.** Ban đầu, nếu chỉ đếm số cờ, các mức moving_px 4, 6 và 8 đều cho 8 cờ nên có vẻ tương đương. Khi đối chiếu phạm vi trên cam05 của sequence 03, các mức trên lần lượt cho đoạn 0–11, 0–9 và 0–5. Kết quả này làm thay đổi tiêu chí chọn ngưỡng từ chỉ đếm số cờ sang kiểm cả mốc đầu và cuối. Đề xuất giữ 6 px vì kết quả cũng ổn định khi giảm xuống 5 px, còn tăng lên 7 px làm tách đoạn.

## 3. Bằng chứng

- [Ngưỡng đề xuất](../../ket-qua/thresholds.yaml) và [bảng sức khỏe 01](../../ket-qua/track_health_01.csv), dòng 3, 4 và 8 cho ID 2, 3 và 7.
- [Cờ 01](../../ket-qua/flags_01.csv), dòng 2 là cam03 từ frame 8 đến 19, dòng 3 là ID 3 từ frame 10 đến 19. Kết luận dựa trên nhật ký của P3 và phép kiểm số liệu nêu trên.
- [Báo cáo kiểm tra](../../ket-qua/check_report.md) có bảng trung vị theo 12 cặp sequence và camera cùng số đo tại các frame cần xem.
- AI hỗ trợ viết mã, phân tích số liệu và soạn báo cáo. Các cờ được đối chiếu với nhật ký P3 và dữ liệu gốc. Có thể tái lập bằng `python scripts/camera_medians.py` và `python scripts/p1_review.py --t1`. Ảnh T1 được đo cục bộ bằng phép tính tương phản, chỉ trả về số liệu.

## 4. Exit ticket

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px.** Ưu tiên kiểm lệch thời gian camera–LiDAR. Dùng SNS nếu lệch đồng hồ cảm biến, PRC nếu quy trình ghép sai timestamp. Cần kiểm nhiều xe cùng camera để loại trừ một nhãn sai.
2. **Vì sao khóa ngưỡng trước sequence 05?** Nếu chỉnh theo kết quả 05, dữ liệu kiểm tra đã tham gia chọn ngưỡng. Khóa cấu hình và mã ở cùng commit giúp đánh giá khả năng áp dụng sang dữ liệu mới và đối chiếu đúng phiên bản.
3. **Xe con báo 80 m/s.** Có thể do đổi ID giữa hai xe hoặc do một cuboid bị đặt sai tâm. Với khoảng cách thời gian 0,1 giây, bước dịch tương ứng 8 m. So quỹ đạo và vị trí hai ID trên dữ liệu số trước, sau đó dùng một lượt mở camera ở frame sau bước nhảy. Nếu hai hộp vẫn bám hai xe nhưng ID đổi chỗ, nghi đổi ID. Nếu hộp rời thân xe và cụm điểm, nghi sai tâm. Khi một ảnh chưa đủ phân biệt, ghi chưa kết luận.
