# Báo cáo điểm yếu v1 (Đối chiếu Vòng 1 → Vòng 2) · `CaNhan-DoHuyKien-2A202603216`

- **Nguồn dữ liệu Vòng 1:** `ket-qua/audit_log_r1.csv` (`31` dòng; `audit_report_r1.json`), `r1_L1_T.csv` (`213` hộp), `r1_L1_K2.csv` (`210` hộp).
- **Nguồn dữ liệu Vòng 2:** `ket-qua/audit_log_r2.csv` (`7` dòng: `5` dòng ở lượt 2 `Kien_K2`, `2` dòng ở lượt 3 `Kien_K1`; `5/7` dòng có `co_bi_script_co = co`; `0` dòng `nguon_loi = K1`; `audit_report_r2.json`), `r2_L1_T.csv` (`207` hộp), `r2_L1_K2.csv` (`206` hộp — bản nhãn v1 khóa).
- **Thay đổi giữa hai vòng (cần lưu ý khi diễn giải số liệu):**
  1. **Đổi lịch kiểm (`schedule_r2.csv`):** Giữ tác giả `Kien_T` và 10 frame `L1`, đổi vai `Kien_K1 ↔ Kien_K2` (V2: `Kien_K2` làm `K1`, `Kien_K1` làm `K2`).
  2. **Đổi quy tắc (`guideline_v1.md`):** Áp dụng `ĐX-01`, `ĐX-02` và `ĐX-04` (Đơn A siết `±5%/±10%` trong `≤ 30 m`); `ĐX-03` ở trạng thái `cho_duyet` không áp dụng.
  3. **Bật Cổng QC (`checks.py`):** Mọi lượt ở Vòng 2 bắt buộc chạy `checks.py` trước khi khóa snapshot.

## Bảng 1 · Mã lỗi × Tác giả (Vòng 1 vs Vòng 2, nguồn `T`, trích `audit_report_r1/r2.json`)

| Tác giả | Vòng | Số hộp `_T` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`nguon_loi=T`) | Tỷ lệ / 10 hộp |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Kien_T` | Vòng 1 | 213 | 0 | 5 | 0 | 0 | 2 | 0 | 2 | 4 | **13** | `0.610` |
| `Kien_T` | Vòng 2 | 207 | 0 | 1 | 3* | 0 | 0 | 0 | 0 | 2 | **6** | `0.290` (**−52.5%**) |

*\*`3` lỗi `E3` ở Vòng 2 đều phát sinh từ ngưỡng siết mới của Đơn A (`±5%` trong `≤ 30 m`) mà ở Vòng 1 (`±15%`) chưa bị tính là lỗi.*

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm & Lỗi gây thêm (Vòng 1 vs Vòng 2)

| Vai kiểm | Vòng (Vai đảm nhiệm) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt (`luot=3`) | Gây thêm (`nguon_loi=K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Kien_K1` | Vòng 1 (`K1`) | 3 | 2 | 0 | 1 | 1 | 1 | 1 | 2 | **11** (`0.524`/10 hộp) | **2** (`0.095`/10 hộp) |
| `Kien_K2` | Vòng 2 (`K1`) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | **2** (`0.097`/10 hộp) | **0** (`0.000`/10 hộp) |
| `Kien_K1` | Vòng 2 (`K2`) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** (`0` cờ thật còn lại) | **0** (`0.000`/10 hộp) |

## Bảng 3 · Đối chiếu Kết quả Vòng 2 & Mức đạt mục tiêu cải thiện (7 điểm Rubric)

Công thức Rubric: $\text{Tỷ lệ đạt} = \text{clip}\left(\frac{\text{số vòng 2} - \text{số vòng 1}}{\text{mục tiêu} - \text{số vòng 1}}, 0, 1\right)$.

| Vai / Thành viên | Điểm yếu Vòng 1 | Hành động đã thực hiện ở Vòng 2 | Định nghĩa & Đơn vị (giống nhau 2 vòng) | Số Vòng 1 | Mục tiêu Vòng 2 | **Kết quả Vòng 2** | **Tỷ lệ đạt mục tiêu** |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| `Kien_T` (Tác giả) | `E2` nguồn `T` = `5` lỗi (`0.235`/10 hộp) | Kiểm Side view căn đáy `≤ 0.20 m` + chạy cổng `R_DAY` trước khi lưu `r2_L1_T.csv` | Số lỗi `E2` nguồn `T` trên 10 hộp `_T` (`lỗi/10 hộp`) | `0.235` (`5/21.3`) | `0.050` | **`0.048`** (`1/20.7`) | **100.0%** (`clip(1.011, 0, 1)`) |
| `Kien_K1` (K1 ở V1 → K2 ở V2) | Gây thêm `2` lỗi hình học (`0.095`/10 hộp) do kéo chấm góc | Chỉ kéo trong lòng hộp ở Side view + đối chiếu 3 view + qua cổng `checks.py` | Số lỗi hình học gây thêm trên 10 hộp (`lỗi/10 hộp`) | `0.095` (`2/21.0`) | `0.000` | **`0.000`** (`0/20.6`) | **100.0%** (`clip(1.000, 0, 1)`) |
| `Kien_K2` (K2 ở V1 → K1 ở V2) | Bỏ lọt `1` ca `E2` dải `32.7 m` (`0.048`/10 hộp) | Soi cờ `checks.py` song song đối chiếu camera `100%` hộp dải `30–50 m` | Số lỗi `E1/E2` bị bỏ lọt qua lượt kiểm trên 10 hộp (`lỗi/10 hộp`) | `0.048` (`1/21.0`) | `0.000` | **`0.000`** (`0/20.6`) | **100.0%** (`clip(1.000, 0, 1)`) |
| **Trung bình** | — | — | — | — | — | — | **100.0%** (`7.0 / 7.0` điểm) |

## Bảng 4 · Chỉ số hiệu suất & Biến động số hộp trong 30 m (Mục 9.3)

| Chỉ số | Giá trị đo thực tế | Công thức / Ghi chú |
| --- | ---: | --- |
| Tổng số cuboid bản nhãn v1 (`r2_L1_K2.csv`) | **`206` cuboid** | Phân lớp: `165 Car`, `32 Cyclist`, `8 Pedestrian`, `1 Bus`. |
| Tổng thời gian gán & kiểm cả 2 vòng | **`85` phút** | Vòng 1: `45` phút (`3 × 15′`); Vòng 2: `40` phút (`14′ + 13′ + 13′`). |
| **Hiệu suất hoàn thành (`cuboid/giờ`)** | **`145.4` cuboid/giờ** | `(206 × 60) / 85 = 145.41` cuboid/giờ (nhờ tiết kiệm `70.7%` công từ pre-label PointPillars). |
| Số hộp trong bán kính `≤ 30.0 m` **trước Vòng 2 (`v0`)** | **`133` cuboid** | Trong `r1_L1_K2.csv` (`210` tổng: `133` trong `≤ 30 m`, `77` trong `30–50 m`). |
| Số hộp trong bán kính `≤ 30.0 m` **sau Vòng 2 (`v1`)** | **`130` cuboid** | Giảm `3` hộp (`−2.26%`): xóa `3` hộp ma dải phân cách/hàng rào trong `≤ 30 m` (`s02f10 #p11`, `s05f13 #p19`, `s05f42 #p9`) bị `R_GROUND_GHOST` / `R_PTS` bắt, cộng `1` hộp ma ở `31.6 m` (`s01f01 #p17`) → tổng giảm `4` hộp (`210 → 206`). Không xóa nhầm vật thật nào khi siết Đơn A. |
| Sai số đáy trung bình `|z_bottom − z_ground|` (bản v1) | **`0.0512 m`** | Đo trên `191` hộp có mặt đất cục bộ (`max = 0.1990 m ≤ 0.20 m`, đạt chuẩn Gold). |

## 3 kết luận chính có số liệu

1. **Cổng QC `checks.py` và quy tắc `ĐX-02` cắt giảm mạnh lỗi hình học:** Tổng dòng lỗi nhật ký giảm từ **`31`** dòng (Vòng 1) xuống **`7`** dòng (Vòng 2, giảm **`77.4%`**), riêng tỷ lệ lỗi đáy `E2` nguồn `T` giảm từ **`0.235`** xuống **`0.048`** lỗi/10 hộp (**−79.6%**), kéo sai số đáy trung bình toàn bộ bản v1 về **`0.0512 m`** (`max = 0.1990 m`).
2. **Đổi thao tác kiểm Side view triệt tiêu hoàn toàn lỗi gây thêm (`nguon_loi = K1`):** Từ **`2`** lỗi gây thêm ở Vòng 1 (`0.095` lỗi/10 hộp tại `s04f25 #p7` và `s05f13 #p8`) giảm xuống **`0`** lỗi gây thêm ở Vòng 2 (`0.000` lỗi/10 hộp), đồng thời **`5/7` (`71.4%`)** lỗi ở Vòng 2 được phát hiện trực tiếp nhờ cờ của `checks.py` (`co_bi_script_co = co`).
3. **Áp dụng Đơn A (`ĐX-04`) nâng chuẩn kích thước `≤ 30 m` mà không mất vật thật:** `12` hộp `Car ≤ 30 m` vi phạm ngưỡng siết `±5%` đã được chỉnh dứt điểm về `0` cờ `R_SIZE`; số hộp `≤ 30 m` chỉ giảm `3` hộp (`133 → 130`, tức `−2.26%`) và cả `3` ca đều là hộp ma dải phân cách xác minh bằng `R_PTS`/`R_GROUND_GHOST`, đạt năng suất **`145.4` cuboid/giờ**.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình, thao tác và chất lượng nhãn, không sử dụng để xếp hạng cá nhân.
