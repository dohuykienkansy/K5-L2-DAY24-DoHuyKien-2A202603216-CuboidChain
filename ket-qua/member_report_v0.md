# Báo cáo điểm yếu v0 · `CaNhan-DoHuyKien-2A202603216`

- **Nguồn dữ liệu:** `ket-qua/audit_log_r1.csv` (**31 dòng** nhật ký kiểm vòng 1: `18` dòng ở lượt 2 `Kien_K1`, `13` dòng ở lượt 3 `Kien_K2`; phát hiện và sửa **31/31** lỗi ghi nhận; nguồn lỗi gồm `13` dòng `T`, `16` dòng `PL`, `2` dòng `K1`), đối chiếu bằng `scripts/audit_report.py` (`ket-qua/audit_report_r1.json`).
- **Quy mô phần việc `L1` (10 frame Day 13):** `r1_L1_T.csv` có **213** cuboid; `r1_L1_K1.csv` có **210** cuboid; `r1_L1_K2.csv` (bản nhãn v0) có **210** cuboid.
- **Lưu ý chế độ cá nhân:** 3 vai `Kien_T`, `Kien_K1`, `Kien_K2` là 3 lượt làm việc tách biệt độc lập về thời gian và góc kiểm của học viên Đỗ Huy Kiên (`2A202603216`).

## Bảng 1 · Mã lỗi × Tác giả (nguồn `T`, trích từ `audit_report_r1.json`)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`nguon_loi=T`) | Tỷ lệ / 10 hộp (`n = 213`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Kien_T` | 0 | 5 | 0 | 0 | 2 | 0 | 2 | 4 | **13** | **0.610** |

*(Ngoài 13 lỗi phát sinh/bỏ sót từ thao tác tác giả `T`, còn 16 lỗi kế thừa trực tiếp từ pre-label `PL` — gồm `5 E1`, `2 E2`, `2 E3`, `1 E4`, `5 E6`, `1 E7` — chưa được lọc hết ở lượt 1.)*

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm (K1 bỏ, K2 mới bắt) & Lỗi gây thêm

| Vai kiểm (Vòng 1) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt (`luot=3, T/PL`) | Gây thêm (`nguon_loi=K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Kien_K1` (K1 ở V1) | 3 | 2 | 0 | 1 | 1 | 1 | 1 | 2 | **11** (`0.524` / 10 hộp) | **2** (`0.095` / 10 hộp: `1 E3`, `1 E7`) |
| `Kien_K2` (K2 ở V1) | 0 | 1* | 0 | 0 | 0 | 0 | 0 | 0 | **1*** (`0.048` / 10 hộp) | **0** (`0.000` / 10 hộp) |

*\*Ghi chú `Kien_K2`: Ở Vòng 1, `Kien_K2` bắt được toàn bộ `13` lỗi (gồm `11` lỗi K1 bỏ lọt và `2` lỗi K1 gây thêm), tuy nhiên kiểm tra bằng `checks.py` (`R_DAY`) sau T4 phát hiện còn **1 ca `E2` thật** (`s02f38 #p12`, `Car` tại `32.7 m`, đáy lơ lửng `+0.46 m`) bị cả 3 lượt cùng bỏ sót (`0.048` lỗi/10 hộp trên `210` hộp).*

## Bảng 3 · Điểm yếu, Hành động đo được & Mục tiêu chốt TRƯỚC Vòng 2

*(Các chỉ số mục tiêu dưới đây được chốt **trước khi chạy Vòng 2**, có giá trị khác Vòng 1 và đo lại ở Vòng 2 trên **cùng định nghĩa, đơn vị và cơ sở so sánh**: số lỗi trên 10 cuboid).*

| Vai / Thành viên | Điểm yếu cụ thể ở Vòng 1 (có số) | Hành động đo được áp dụng ở Vòng 2 | Định nghĩa chỉ số & Đơn vị | Số Vòng 1 | Mục tiêu Vòng 2 |
| --- | --- | --- | --- | ---: | ---: |
| `Kien_T` (Tác giả · V1 & V2) | Lỗi đáy `E2` chiếm `5/13` (`38.5%`) lỗi nguồn `T` (`0.235` lỗi/10 hộp trên `213` hộp), chủ yếu do chưa hạ đáy ở Side view cho các xe bị PointPillars đẩy cao `+0.33` đến `+0.66 m`. | Trước khi lưu mọi hộp chỉnh sửa, chuyển góc Side căn đáy chạm mặt đường (`≤ 0.20 m`) và bắt buộc chạy cổng QC `checks.py` (`R_DAY`, `R_SIZE`) sửa hết cờ thật trước khi xuất `r2_L1_T.csv`. | Số lỗi `E2` nguồn `T` trên 10 cuboid của `r<round>_L1_T.csv` (`lỗi/10 hộp`) | **0.235** (`5 / 21.3`) | **≤ 0.050** (giảm ≥ 78.7%) |
| `Kien_K1` (K1 ở V1 → đổi sang K2 ở V2) | Gây thêm `2` lỗi hình học (`0.095` lỗi/10 hộp trên `210` hộp): thu hẹp nhầm `w = 1.34 m` ở `s04f25 #p7` (`E3`) và làm trượt tâm `0.95 m` ở `s05f13 #p8` (`E7`) do kéo nhầm chấm đỏ ở góc. | Khi chỉnh đáy chỉ kéo trong lòng hộp ở góc Side (tuyệt đối không chạm chấm góc), luôn soi lại Top/Front và chạy cổng QC `checks.py` (`R_SIZE`, `R_CENTER_SHIFT`) trước khi khóa snapshot. | Số lỗi hình học gây thêm (`nguon_loi=K1` hoặc tạo lỗi mới) trên 10 cuboid (`lỗi/10 hộp`) | **0.095** (`2 / 21.0`) | **0.000** (giảm 100%) |
| `Kien_K2` (K2 ở V1 → đổi sang K1 ở V2) | Bỏ sót `1` lỗi đáy `E2` dải xa `32.7 m` (`s02f38 #p12`, `+0.46 m`, `0.048` lỗi/10 hộp trên `210` hộp) do đồng thuận giữ nguyên pre-label mà chưa có cổng script hỗ trợ. | Khi đảm nhận vai `K1` ở Vòng 2 (`schedule_r2.csv`), đối chiếu bảng cờ `checks.py` song song với kiểm camera 100% các hộp ở dải `30–50 m` và dải siết Đơn A `≤ 30 m`. | Số lỗi hình học `E1/E2` bị bỏ lọt qua lượt kiểm của vai trên 10 cuboid (`lỗi/10 hộp`) | **0.048** (`1 / 21.0`) | **0.000** (giảm 100%) |

## Bảng 4 · Lỗi lặp lại → Đề xuất đổi quy tắc đã gửi (`cr_form.csv`)

| Mã lỗi | Số lần ở Vòng 1 | Quy tắc gây ra / cần siết | Mã đề xuất đổi quy tắc | Trạng thái |
| --- | ---: | --- | --- | --- |
| `E2` (Sai đáy z) | `7` (+ `1` ca đồng thuận `s02f38 #p12`) | `[R-DHK-04]` chưa bắt buộc quy trình Side view + cổng `R_DAY` | `ĐX-02` | `da_duyet` |
| `E6` (Hộp ma) | `5` (cùng `41` hộp ma xóa từ `r0`) | `[R-DHK-02]` chưa nêu ngưỡng định lượng ego `< 2.8 m` và phẳng `z_span < 0.30 m` | `ĐX-01` | `da_duyet` |
| `E3` (Sai kích thước ≤ 30 m) | `3` (v0) + `12` hộp vượt ngưỡng Đơn A | `[R-DHK-05]` cần cập nhật dung sai Đơn A (`±5%` / `±10%` trong `≤ 30 m`) | `ĐX-04` | `da_duyet` |
| `E3` (Car nhỏ hẹp) | `6` xe con biên dưới `w` | `[R-DHK-05]` đề nghị xem xét hạ biên dưới `w` của `Car` về `1.55 m` | `ĐX-03` | `cho_duyet` *(không áp dụng)* |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình và thao tác kỹ thuật giữa các lượt kiểm, không sử dụng ngôn ngữ xếp hạng hay đánh giá cá nhân.
