# Day 27 | Team XYZ · L2-L3 | Kế hoạch thực hành Camera–LiDAR cho nhóm 5 người

**Mục tiêu trong 180 phút** — Khóa ngưỡng ở phút 80, chạy holdout một lần, đẩy đủ hồ sơ kể cả PDF trước phút 135. Dành 45 phút cuối để trình bày, trả lời và nộp LMS. Tính phút từ khi coach bắt đầu lab.

Team XYZ chọn nhánh B. Dùng bí danh P1–P5 trong cột reviewer của nhật ký. Nhóm có thể điều chỉnh thời gian dự phòng, cách chia máy và số lượt dự kiến trong giới hạn của bài. Các mốc khóa theo [CHECKPOINTS](CHECKPOINTS.md) và [SUBMISSION](SUBMISSION.md).

## 1. Chia máy và quyền sửa tệp

| Người | Máy CVAT | Việc chính | Tệp chịu trách nhiệm |
|---|---|---|---|
| **P1 · Nguyễn Văn Nhất** · 2A202603278 · Trưởng guideline | 01 | Chọn ngưỡng, lập bảng trung vị xe đỗ/xe chạy theo camera, tính precision từ cờ P2 đã cập nhật | TEAM.md, thresholds.yaml, check_report.md |
| **P2 · Lê Minh Thắng** · 2A202603292 · Kỹ thuật | 04 trước khóa, 05 sau khóa | Kiểm luật point_drop trên 01–04, tổng hợp tệp, kiểm Git, khóa tag, chạy holdout | 4 track_health, 4 flags, flags_holdout.csv |
| **P3 · Nguyễn Hữu Lộc** · 2A202603313 · Trưởng nhật ký | 02 | Kiểm quỹ 30 lượt, ghi lý do và phát hiện, đối chiếu cờ với P2 | audit_log.csv |
| **P4 · Nguyễn Tiến Đạt** · 2A202603289 · QC | 03 | Kiểm luật class_height, camera, yaw và ID, đối chiếu số liệu, đề xuất đơn vị xử lý | qc6.csv, decision.md |
| **P5 · Nguyễn Minh Đức** · 2A202604036 · Điều phối | Xem cùng P1 tại máy 01 | Giữ giờ, kiểm nguồn số liệu, tổng hợp báo cáo nhóm, xuất 5 slide và theo dõi nộp LMS | group_report.md, present.pdf |

**Cách phối hợp đề xuất** — P2 giữ bản tích hợp và là người duy nhất push lên nhánh nộp. Từng người gửi đúng tệp văn bản/PDF mình giữ cho P2 qua kênh nội bộ nhóm. P2 đặt vào đúng đường dẫn, đọc lại số dòng và báo đã nhận. Không gửi dữ liệu thô, ảnh, mật khẩu. Mỗi người tự viết báo cáo cá nhân. Tệp của Đức là report/team/2A202604036_NguyenMinhDuc.md. P5 theo dõi việc nộp LMS, từng người tự nộp bằng tài khoản của mình. Nếu cùng kiểm một sequence thì đến máy phụ trách, tránh tạo task trùng.

## 2. Trước giờ học

- [ ] P2 kiểm tra fork công khai từ repo Student, mời bốn bạn làm collaborator, gửi URL HTTPS. Remote hiện thấy tên `K5-L23-Day27-TeamXYZ-Fusion-Audit-Student`. Đối chiếu tên theo mẫu `K5-<Level>-DAY27-<TenNhom>-FusionAudit`, dùng lớp coach giao và tên nhóm viết liền không dấu. Nếu đổi tên, cập nhật origin trên từng máy rồi kiểm tra bằng `git remote -v`.
- [ ] Cả năm thành viên chuẩn bị Python ≥ 3.10, Git, CVAT local ≥ 2.84 và tài khoản riêng. Mở CVAT ở http://localhost:8080. Chạy PowerShell từ gốc repo trên từng máy. Thay đường dẫn ZIP nếu lưu khác chỗ.

```powershell
python --version
python -m pip install -r requirements.txt
$zip = Join-Path $HOME 'Downloads\day27_practice.zip'
if (!(Test-Path data\sequence_01)) { Expand-Archive -LiteralPath $zip -DestinationPath data }
Get-ChildItem data -Directory
python check_setup.py --data data --cvat-url http://localhost:8080
New-Item -ItemType Directory -Force ../d27-cvat
```

- [ ] Kết quả cần thấy là `data/sequence_01` đến `04` trực tiếp dưới data. Nếu thư mục đã có, kiểm đủ 4 sequence trước khi chạy. Nếu thấy thư mục coach, dừng và báo coach. Xử lý lỗi setup trước T1.
- [ ] P5 mở [đồng hồ](docs/lab/timer-lab-27.html), chuẩn bị 5 trang trống. P4 chép mẫu qc6.csv và decision.md từ templates sang ket-qua một lần. Mỗi bạn sao chép [mẫu cá nhân](report/team/MSSV_HoTen.md) thành `report/team/<MSSV>_<HoTen>.md`, tên không dấu, không khoảng trắng. Giữ nguyên tệp mẫu.
- [ ] Theo [RULES](RULES.md), khi dùng AI trong lab cần coach cho phép, chỉ dùng mã và số liệu, ghi cách kiểm lại. Không đưa ảnh vào AI. Nếu dùng kết quả chạy thử dưới đây, tự chạy lại trên 01–04 và đối chiếu CVAT.

## 3. T1 · Phút 0–15 | Nạp task và ghi nhận đầu tiên

1. **0–5** Nhất (P1) kiểm tra danh sách trong TEAM.md và bổ sung repo cùng email từng người. P5 xác nhận 4 máy phụ trách dữ liệu và nhắc các mốc 15, 40, 80, 95 và 135 phút. P2 kiểm tra mọi máy đã qua setup.
2. **0–10** P1–P4 nhập số sequence theo bảng trên, giữ số 0 đầu. Chỉ chạy tạo task một lần nếu chưa có task. Nhập mật khẩu khi script hỏi.

```powershell
$s = Read-Host 'So sequence cua may (01, 04, 02 hoac 03)'
$nhom = Read-Host 'Ma nhom'
$userCvat = Read-Host 'Tai khoan CVAT local'
python scripts/build_cvat_task.py --seq "data/sequence_$s" --out "../d27-cvat/seq$s.zip"
python scripts/push_cvat_labels.py create --seq "data/sequence_$s" --zip "../d27-cvat/seq$s.zip" --group $nhom --host http://localhost:8080 --user $userCvat
```

3. **10–13** cả nhóm đến máy P1. Mở Tasks → D27-<NHOM>-seq01 → job 3D → frame 0 → hiện ảnh cam01, cam03, cam05. Chọn lần lượt track 2 và 7 trên cam01 để bắt đầu. Tốc độ trung vị từ nhãn là 0,57 và 13,05 m/s. Kiểm xem cụm điểm LiDAR có nằm trong cuboid và hình chiếu có bám xe trên ảnh. Ghi ID thực thấy, camera và bên bất đồng vào TEAM.md. Nếu khớp thì ghi khớp. Chỉ lượt làm quen T1 này được miễn.
4. **13–15** P1 gửi TEAM.md. P2 chạy `python -m labkit --checkpoint team`. Nếu lỗi, kiểm lại 5 MSSV, mục T1, tên repo và chỗ còn dấu ba chấm.

## 4. T2 · Phút 15–40 | Chọn ngưỡng có căn cứ

**15–20 · P2** chạy và gửi 4 bảng cho cả nhóm. P1 kiểm tra ket-qua/thresholds.yaml có 8 luật. Giữ bản nhánh B đã có.

```powershell
foreach ($n in '01','02','03','04') { python -m labkit --health "sequence_$n" }
Import-Csv ket-qua/track_health_*.csv | Group-Object seq | Select-Object Name,Count
# P1
python scripts/camera_medians.py
python tests/test_branch_b.py
```

**20–30 · P1–P4** mở CSV của máy phụ trách. Kiểm 10, 10, 10, 11 dòng tương ứng 01–04. ZIP có 332 tệp, mỗi sequence có 20 frame từ 0 đến 19 cách nhau 0,1 giây, 3 camera × 20 ảnh, 20 PCD và 3 JSON. Track 90 ở 04 có 8 lần xuất hiện. Dùng cặp sequence và ID để phân biệt 41 track. Sắp xếp từng cột theo số, gửi P1 khoảng phổ biến, giá trị tách biệt, ID và số mẫu. Ô residual trống là thiếu cặp ghép. P5 kiểm tổng 41 track, lập danh sách nguồn số liệu cho từng slide.

**30–36 · P1** gộp kết quả cả 4 máy. Ghi `# lý do: ...` cùng dòng từng khóa bên dưới, thay dấu ba chấm bằng số liệu và giải thích lựa chọn. Giữ `calib_deg: 0.5` (xấp xỉ 8,7 px với fx 1000). Ghi thêm lý do cho `moving_speed_ms` vì mẫu để trống. Với dữ liệu thử, track 1–6 có tốc độ trung vị 0,36–0,75 m/s và 7–10 có 6,77–13,36 m/s. Track 90 xét riêng.

| Khóa labkit kiểm | Người cung cấp số | Cách kiểm trước khi P1 chốt |
|---|---|---|
| calib_min_frames | P1 | Đếm chuỗi frame liên tiếp vượt 0,5° trên từng camera. Đổi N frame thành N × 0,1 giây theo nhịp lấy mẫu. Khóa này còn dùng cho moving_only. |
| moving_px | P1 | Cùng camera và frame, lấy trung vị px xe chạy trừ trung vị px xe đỗ. So khoảng bình thường với phần đuôi, bỏ frame thiếu một nhóm. |
| size_cv | P2 | So CV kích thước trên 41 track. Luật drift so từng chiều với trung vị 3 frame đầu và báo khi lệch tương đối vượt 2 × size_cv. |
| yaw_jump_deg | P4 | Xếp max_yaw_jump_deg, đối chiếu cặp frame có bước nhảy lớn với phần còn lại. |
| v_max_car_ms | P4 | Dùng speed_ms làm nền, tính thêm quãng đường XY giữa hai frame liền nhau chia cho chênh timestamp. Trung vị cả track có thể che một lần nhảy ID. |
| no_support_frames | P2 | Đối chiếu số frame track tồn tại với chuỗi liên tiếp có ít hơn min_points điểm trong hộp sau khi lọc mặt đường. Không suy ra số điểm từ cột frames. |

**Cách lấy số px cho P1** — Chạy đoạn PowerShell sau tại gốc repo khi có YAML. Đọc 01–04, dùng hàm có sẵn, in số ra màn hình. Chọn đoạn trước và sau mốc nghi vấn, ghi số mẫu và trung vị từng nhóm. Cột deg là góc từ trung vị tất cả cặp ghép trong frame. Đây là khoảng cách tới detection gần nhất, cần kiểm ghép nhầm trên CVAT.

```powershell
@'
import sys, yaml, math
from statistics import median
sys.path.insert(0, "scripts")
import fusion_checks_l2 as fc
with open("ket-qua/thresholds.yaml", encoding="utf-8-sig") as f:
    th = {**fc.DEFAULTS, **yaml.safe_load(f)}
print("seq cam frame n_do px_do n_chay px_chay gap_px deg")
for n in range(1, 5):
    ctx = fc.load_context(f"data/sequence_{n:02d}", th)
    for cam, k in ctx["calib"]["intrinsic"].items():
        for i in range(20):
            rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == i]
            a = [r["px"] for r in rows if not r["moving"]]
            b = [r["px"] for r in rows if r["moving"]]
            if a and b:
                x, y = median(a), median(b)
                deg = math.degrees(math.atan(median(a+b)/k[0][0]))
                print(n, cam, i, len(a), round(x,2), len(b), round(y,2), round(y-x,2), round(deg,2))
'@ | python -B -
```

**36–40** P1 giao YAML cho P2. P5 nhận số liệu từ P1 để làm slide 1. P2 chạy `python -m labkit --checkpoint thresholds`, sửa lỗi định dạng với P1 trước T3.

## 5. T3 · Phút 40–80 | Xác nhận, ghi nhật ký và khóa

**40–45** P2 chỉ chạy lệnh dưới nếu chưa đánh dấu cờ hoặc đã sao lưu CSV. P3 tạo audit_log.csv từ mẫu nếu chưa có. P1 cập nhật ket-qua/check_report.md đã có bảng trung vị. Không chép đè tệp đang làm.

```powershell
foreach ($n in '01','02','03','04') {
  python scripts/fusion_checks_l2.py --seq "data/sequence_$n" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$n.csv"
}
Import-Csv ket-qua/flags_0*.csv | Format-Table seq,rule,cam,track_id,frame_from,frame_to,value
```

**45–48** P2 đối chiếu danh sách thật với bảng chạy thử bằng [ngưỡng nhánh B](ket-qua/thresholds.yaml). Nếu đổi ngưỡng trước khóa, ghi lý do, lưu bản đã đánh dấu ở local, chạy lại 01–04 và đối chiếu từng cờ trước khi chuyển kết quả kiểm. Script ghi đè CSV. Chốt danh sách trước khi mở ảnh.

### Phiếu xem dự kiến cho 8 cờ thử

Mỗi số frame trong cột thao tác là một lượt dự kiến trên camera ghi cùng dòng. Kiểm lại theo cờ thật. Bảng là giả thuyết từ script, chưa có kết quả đúng/sai.

| Máy | Cờ thử và phạm vi | Thao tác CVAT theo thứ tự | Lượt |
|---|---|---|---:|
| P1 · 01 | calib_step, cam03, 8–19, 1,10° | cam03 tại 7, 8, 19. Chọn track 2 làm mốc và so với 7 nếu cùng thấy. Kiểm cả hai nhóm có cùng lệch từ 8 và duy trì không. | 3 |
| P1 · 01 | size_drift, ID 3, 10–19, 25% | cam01 tại 9, 10, 19. So mép hộp với thân xe và cụm điểm. Kiểm chiều nào thay đổi. | 3 |
| P3 · 02 | 0 cờ | cam01 tại 0 và 10. Chọn ID 4 rồi 7, đối chiếu số px với 01 và 03. Ghi khả năng bỏ sót, giải thích giữ hay sửa ngưỡng. | 2 |
| P4 · 03 | moving_only, cam05, 0–9, chênh 9,7 px | cam05 tại 0, 9, 10. Theo ID 7, so xe đỗ ID 1. Kiểm chênh lệch sau frame 9. | 3 |
| P4 · 03 | yaw_flip, ID 2, 6–9 | cam01 tại 5, 6, 10. So hướng đầu xe và trục cuboid trước, trong, sau đoạn. | 3 |
| P4 · 03 | 2 cờ implied_speed, ID 4 và 6, 11–12, cùng 84 m/s | cam01 tại 11 và 12. Theo cả hai cụm điểm, đối chiếu ID với vị trí trước và sau. Ghi ID chính mỗi lượt, nêu ID còn lại trong finding. Xét riêng từng cờ. | 2 |
| P2 · 04 | size_plausible, ID 5, 0–19, dài 9,50 m | cam01 tại 0 và 19. So lớp, chiều dài, số xe bị hộp bao và phạm vi điểm. | 2 |
| P2 · 04 | no_support, ID 90, 4–11, dưới 10 điểm | Tìm hộp trong 3D trước, xác định camera có hình chiếu. Xem tại 4, 7, 11 nếu thấy. Kiểm che khuất, ngoài vùng nhìn và điểm thật trước khi kết luận box ma. | 3 |

**48–65 · Quy trình mỗi lượt** — Dự trù 6 + 2 + 8 + 5 = **21 lượt**, còn 9 cho phát sinh và 05. Không cần dùng hết. Giới hạn cứng 30 cả nhóm, 10 mỗi sequence, 3 mỗi cặp sequence/track.

1. Người xem báo P3 `seq | frame | cam | track_id | reviewer | reason`. P3 kiểm số đã dùng và đánh dấu lượt đang chờ. Một bộ seq/frame/cam mới tính một lượt. Xem lại bộ cũ dùng cùng dòng. Nếu hiện thêm camera mới, tính thêm theo quy định, tránh phát tự động.
2. Đến máy đúng sequence, chọn frame và camera, nhấp cuboid, so điểm LiDAR, xe trên ảnh và hình chiếu. Không sửa nhãn. Đọc lại ID, số đo và điều thấy cho P3. Nếu không đủ bằng chứng, nói rõ phần thiếu.
3. Chỉ P3 ghi `seq,frame,track_id,cam,reviewer,reason,finding`. Dùng tên sequence nhất quán với CSV, ID thật kể cả cờ camera. Đặt nội dung có dấu phẩy trong ngoặc kép. Báo số dòng cho P2 và người xem.
4. P2 tìm đúng dòng theo sequence, rule, camera/track và khoảng frame. Chỉ ghi `checked=yes` và `correct=yes` hoặc `no` khi đã xác minh. Chưa kiểm để trống. Mỗi người trực tiếp xem ít nhất một cờ để viết báo cáo. P3 cùng P4 xem lại một cờ trên máy 03. P5 cùng P1 xem lại cam03 ở frame 7 và 8 của sequence 01 sau khi đã mở, ghi số dòng bằng chứng cho slide. Xem lại đúng ảnh đã mở không phát sinh lượt mới.

**65–72** P1 ghi check_report.md theo từng luật, từng sequence. Xem ≥ 3 cờ mỗi luật hoặc tất cả nếu ít hơn. Với 8 cờ thử cần xét cả 8. Giữ dòng yaw_flip vì size_drift có thể xuất tên này. Ghi đúng/đã xem, ví dụ 2/3. Nếu không có cờ ghi 0 cờ, precision không áp dụng. Nêu rõ 02, thay đổi ngưỡng nếu có, cam/frame và trung vị px hai nhóm. P4 đối chiếu số đúng + sai = số đã xác minh. P3 chốt nhật ký 01–04. P5 nhận bằng chứng từ P1 và P3 để làm slide 2–3, nhắc P2 kiểm tag trước phút 80.

**72–80** P2 nhận tệp, kiểm đủ TEAM.md và 11 tệp kỹ thuật T2–T3. Chạy từng dòng, chỉ tiếp tục khi bước trước thành công. Kiểm danh sách stage chỉ có tệp dự kiến, không có dữ liệu hoặc bí mật.

```powershell
python -m labkit --checkpoint flags
git add scripts/fusion_checks_l2.py scripts/camera_medians.py tests/test_branch_b.py
git add TEAM.md ket-qua/track_health_*.csv ket-qua/thresholds.yaml ket-qua/flags_0*.csv ket-qua/audit_log.csv ket-qua/check_report.md
git diff --cached --name-only
git commit -m "Khoa nguong va bang chung Day 27"
git tag lock-d27
git push origin HEAD
git push origin lock-d27
git ls-remote --tags origin refs/tags/lock-d27
```

## 6. T4 · Phút 80–95 | Holdout

1. **80–85** P2 xác nhận tag đã có trên origin, báo coach. Đã có gói riêng day27_holdout_seq05.zip, chỉ dùng sau khóa. P1 kiểm slide ngưỡng, P4 lập sẵn 12 dòng QC cho 01–04, P3 báo quỹ còn lại. P5 ghi lại mã commit của tag và chuẩn bị slide 4.
2. P2 giải nén gói mới vào data, kiểm đường dẫn trực tiếp và đối chiếu YAML với tag. Nếu có khác biệt hoặc đã có flags_holdout.csv, dừng để xác minh trước khi chạy. Chỉ P2 chạy dòng tạo cờ **đúng một lần**.

```powershell
Expand-Archive -LiteralPath (Join-Path $HOME 'Downloads\day27_holdout_seq05.zip') -DestinationPath data
Get-ChildItem data/sequence_05
git diff --exit-code lock-d27 -- ket-qua/thresholds.yaml scripts/fusion_checks_l2.py
Test-Path ket-qua/flags_holdout.csv
```

```powershell
python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
python -m labkit --checkpoint holdout
```

3. **85–95** P2 đọc cờ, báo camera/track, khoảng frame và giá trị. Nếu còn quỹ, tạo task 05 như T1 tại máy P2, ưu tiên cờ ảnh hưởng quyết định. P3 nối nhật ký, P4 thêm dòng QC theo camera thực tế. P5 nhận kết quả từ P2 để tổng hợp slide 4. Phân biệt số cờ máy báo và số đã xác nhận. Không tinh chỉnh hay chạy lại 05.

## 7. T5 · Phút 95–135 | Hoàn tất song song

| Phút | P1 | P2 | P3 | P4 | P5 |
|---|---|---|---|---|---|
| 95–105 | Kiểm số px và mẫu số | Gửi kết quả 05 và tag cho P5 | Chốt số lượt theo track và sequence, gửi P5 | Điền qc6.csv theo camera × sequence | Tổng hợp 5 mục báo cáo nhóm, làm slide 4 |
| 105–115 | Đối chiếu cờ với quyết định | Rà tệp thiếu, nhận nhật ký | Đối chiếu checked/correct với nhật ký cùng P2 | Gửi P5 quyết định, số liệu và điều kiện | Làm slide 5, xuất PDF và gửi P2 cùng báo cáo nhóm |
| 115–123 | Hoàn tất báo cáo P1 | Hoàn tất báo cáo P2 và nhận 4 tệp còn lại | Hoàn tất báo cáo P3 | Hoàn tất báo cáo P4 | Hoàn tất báo cáo P5 và gửi P2 |
| 123–130 | Soát bằng chứng T1–T3 | Chạy submit, báo lỗi theo tên tệp | Kiểm đối chiếu số lượt lần cuối | Đối chiếu từng Hold/Rework | Mở PDF kiểm 5 trang và đối chiếu đủ 5 MSSV |
| 130–135 | Xác nhận YAML trùng tag | Commit, push và kiểm tra trên fork | Xác nhận đúng bản audit_log.csv | Xác nhận số liệu QC cuối | Kiểm tra fork ẩn danh và xác nhận P2 đã push đủ tệp |

**P4 điền QC** — Một dòng mỗi camera × sequence, dự kiến 15 nếu 05 cũng có 3 camera. Ghi frame bắt đầu calibration nếu có, sync_signature = co/khong/chua_kiem, số cờ đúng và sai đã xác nhận. Ghi rõ cách quy cờ track cho camera có bằng chứng, tránh nhân ba số cờ.

- Cả xe đỗ và chạy cùng lệch bền từ một mốc → xem xét calibration, mã SNS. Chỉ xe chạy lệch rõ → xem xét đồng bộ, SNS hoặc PRC. Kiểm bằng số px cùng camera và đoạn thời gian.
- Kích thước, yaw, nhầm ID → LBL. Box ma → LBL hoặc MDL tùy căn cứ. Không quy lỗi chỉ vì luật báo.
- Release khi số đo trong ngưỡng và kiểm ảnh phù hợp. Rework khi lỗi đã rõ và cần sửa. Hold khi thiếu bằng chứng hoặc cần xử lý trước khi bàn giao. Chưa kiểm xong ghi chua_kiem, Hold, nguyên nhân trống hoặc chua_kiem.
- Trong decision.md ghi phạm vi nhỏ nhất, số đo và điều kiện cho mỗi Hold/Rework. Ví dụ điều kiện cho lỗi ID là đối chiếu lại hai track qua cặp frame, sửa liên kết và xác nhận vận tốc sau sửa nằm trong ngưỡng đã khóa.

**Mỗi cá nhân** ghi thông tin thật, ngưỡng mình đề xuất và căn cứ, một cờ đã xem, lần đổi ý thực tế, cách phân biệt hai loại lệch, đường dẫn và dòng bằng chứng. Tự trả lời cả ba câu trong mẫu về xe chạy lệch 10 px, lý do khóa trước 05 và hai giả thuyết cho cờ 80 m/s kèm một lượt kiểm. Phân biệt tình huống 80 trong câu hỏi với 84 m/s của lần chạy thử.

**P2 kiểm và nộp trước phút 135** — Chỉ chạy commit khi submit trả mã 0, YAML trùng tag và danh sách stage đúng. Không thêm ZIP, PCD/BIN, ảnh, ảnh chụp màn hình, .env, mật khẩu hay bản nháp.

```powershell
git status --short
git diff --exit-code lock-d27 -- ket-qua/thresholds.yaml scripts/fusion_checks_l2.py
git add ket-qua/flags_holdout.csv ket-qua/audit_log.csv ket-qua/qc6.csv ket-qua/decision.md ket-qua/present.pdf report/team/group_report.md report/team/*_*.md
git diff --cached --name-only
python -m labkit --checkpoint submit
$LASTEXITCODE
git commit -m "Hoan tat QC, holdout va bao cao Day 27"
git push origin HEAD
git status --short
```

## 8. T6 · Phút 135–180 | Trình bày và LMS

**135–145** mỗi người tập nói theo bảng. **145–170** trình bày và chất vấn theo lịch coach. **170–180** P5 mở fork bằng cửa sổ ẩn danh, kiểm tag, PDF và đủ 5 báo cáo. Từng bạn tự đăng nhập LMS, nộp cùng URL fork và kiểm trạng thái đã nộp.

| Trang PDF | Người nói | Nội dung và nơi trỏ tới |
|---|---|---|
| 1 | P1 | Phân bố 41 track, lý do chọn ngưỡng, dòng YAML tại tag |
| 2 | P3 | Cờ đúng và sai, số dòng flags và audit_log. Nếu chưa thấy cờ sai, ghi số mẫu đã xem và giới hạn kết luận. |
| 3 | P4 | Bảng xe đỗ và chạy, camera và mốc frame, số px trong check_report |
| 4 | P2 | 05, số cờ, số đã xác nhận, tag và dòng flags_holdout |
| 5 | P5 | Đơn vị xử lý, quyết định và điều kiện mở lại từ QC và decision |

PDF chỉ dùng bảng, biểu đồ và sơ đồ. Mỗi kết luận kèm số và dòng nguồn. Khi cần minh họa, dùng CVAT local với ảnh đã mở. Hạn mặc định GMT+7 là trước 23h59 cùng ngày cho ca sáng, trước 11h59 hôm sau cho ca chiều/tối. Ưu tiên mốc coach công bố.

**Kiểm tra nhánh B** — P2 kiểm point_drop khi số điểm giảm ít nhất 50% so với trung vị ba frame liền trước. P4 kiểm class_height với Car ngoài 1,35–1,75 m. P1 đối chiếu 12 dòng trung vị theo camera trong check_report.md. P5 ghi rõ hai luật mới có 0 cờ trên 01–04, chưa tính được precision. Dự trù lại quỹ theo số cờ mới. [Xưởng CVAT](ngay-27/nang-cao-cvat.md) là phần cộng điểm tùy chọn.

Tài liệu đối chiếu thêm gồm [hướng dẫn lab](ngay-27/lab-27.md), [rubric](RUBRIC.md), [mẫu đầu ra](templates/), [bộ kiểm tra](scripts/fusion_checks_l2.py) và [điều kiện labkit](labkit/__main__.py). Labkit kiểm cấu trúc, nhóm vẫn phải kiểm nội dung bằng chứng.
