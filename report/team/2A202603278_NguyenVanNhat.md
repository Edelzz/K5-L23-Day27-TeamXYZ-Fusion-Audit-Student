# Báo cáo cá nhân · Nguyễn Văn Nhất · 2A202603278

**Bản nháp P1** · Chờ quan sát CVAT và bổ sung trải nghiệm cá nhân trước khi nộp.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Văn Nhất
- MSSV: 2A202603278
- Email: nhatnvedelz@gmail.com
- Team XYZ · L2-L3 · Nhánh B
- P1 · Trưởng guideline, phụ trách sequence 01 và bảng độ lệch theo camera.

## 2. Đề xuất ngưỡng và kiểm định

**Kích thước xe.** Trong 41 track của bốn sequence, 40 track có CV kích thước không quá 0,021. Track 3 của sequence 01 có CV 0,1111. Đề xuất giữ `size_cv = 0.05`. Luật so từng chiều với trung vị ba frame đầu, do đó mức biến đổi kích hoạt là trên 10%. Từ frame 10, chiều dài hộp của track 3 tăng 25% từ 4,352 lên 5,440 m.

**Phân biệt calibration và đồng bộ.** So hai nhóm xe trên cùng camera ở hai phía của mốc nghi vấn. Trên cam03 của sequence 01, trung vị nhóm xe đỗ tăng từ 1,37 lên 18,71 px và nhóm xe chạy từ 2,89 lên 20,53 px khi chia đoạn ở frame 8. Dấu hiệu nghiêng về calibration. Trên cam05 của sequence 03 ở frame 0–9, nhóm đỗ chỉ lệch 1,93 px trong khi nhóm chạy lệch 12,48 px. Trường hợp sau cần kiểm đồng bộ thời gian.

- Một cờ đã xem trên CVAT: ... Ghi camera, frame, ID, điều quan sát được, đúng/sai và dòng audit sau khi kiểm trực tiếp.
- Một lần đổi ý khi thấy số liệu mới: ... Ghi lại nhận định ban đầu, bằng chứng mới và điều chỉnh thực tế của cá nhân.

## 3. Bằng chứng

- [Ngưỡng dự thảo](../../ket-qua/thresholds.yaml) và [bảng sức khỏe 01](../../ket-qua/track_health_01.csv), dòng 3, 4 và 8 cho ID 2, 3 và 7.
- [Cờ 01](../../ket-qua/flags_01.csv), dòng 2 là cam03 từ frame 8 đến 19, dòng 3 là ID 3 từ frame 10 đến 19. Cả hai đang chờ xác nhận.
- [Báo cáo kiểm tra](../../ket-qua/check_report.md) có bảng trung vị theo 12 cặp sequence và camera cùng số đo tại các frame cần xem.
- AI hỗ trợ tính số liệu và soạn bản nháp. Đối chiếu lại bằng `python scripts/camera_medians.py`, các bảng CSV và quan sát CVAT trước khi kết luận.

## 4. Exit ticket · Gợi ý để tự trả lời sau khi kiểm

1. **Xe đỗ khớp nhưng xe chạy lệch 10 px.** Ưu tiên kiểm lệch thời gian camera–LiDAR. Dùng SNS nếu lệch đồng hồ cảm biến, PRC nếu quy trình ghép sai timestamp. Cần kiểm nhiều xe cùng camera để loại trừ một nhãn sai.
2. **Vì sao khóa ngưỡng trước sequence 05?** Nếu chỉnh theo kết quả 05, dữ liệu kiểm tra đã tham gia chọn ngưỡng. Khóa cấu hình và mã ở cùng commit giúp đánh giá khả năng áp dụng sang dữ liệu mới và đối chiếu đúng phiên bản.
3. **Xe con báo 80 m/s.** Có thể do đổi ID giữa hai xe hoặc do một cuboid bị đặt sai tâm. Với khoảng cách thời gian 0,1 giây, bước dịch tương ứng 8 m. So quỹ đạo và vị trí hai ID trên dữ liệu số trước, sau đó dùng một lượt mở camera ở frame sau bước nhảy. Nếu hai hộp vẫn bám hai xe nhưng ID đổi chỗ, nghi đổi ID. Nếu hộp rời thân xe và cụm điểm, nghi sai tâm. Khi một ảnh chưa đủ phân biệt, ghi chưa kết luận.
