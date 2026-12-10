# Báo cáo Đối chiếu Gold & Phân tích Chuyển tiếp (`gold_report.md`)

- **Đơn vị:** `CaNhan-DoHuyKien-2A202603216` · Lớp `K5-L2` · Học viên: Đỗ Huy Kiên (`2A202603216`)
- **Bộ snapshot v1 đã khóa nộp Coach chấm Gold:** `ket-qua/snapshots/r2_L1_K2.csv` (`206` cuboid trên 10 frame Day 13: `165 Car`, `32 Cyclist`, `8 Pedestrian`, `1 Bus`).
- **SHA256 bản khóa `r2_L1_K2.csv`:** `6370072531bfaf86d63790b21dc656fcb816df2ef494a3f06452d083d04ed0df`
- **Trạng thái đối chiếu Gold ẩn của Coach (T8):** Bộ snapshot v1 đã khóa và pass QC 5 (`Release`), **chờ Coach chạy chấm trên bảng Gold ẩn của buổi học** (tuân thủ `RULES.md`: tuyệt đối không dùng nguồn Gold ngoài buổi và không tự bịa số liệu của Coach).

---

## 1. Bảng ghi nhận kết quả chính thức từ bảng Coach chiếu ở T8 *(để trống chờ điền đúng số Coach công bố)*

| Chỉ số chấm Gold (Thang 23 điểm Rubric) | Kết quả từ bảng Coach (T8) | Ngưỡng tối đa Rubric |
| --- | --- | --- |
| F1 lớp `Car` (`BEV-IoU ≥ 0.50`) | `[Chờ bảng Coach T8]` | — |
| F1 lớp `Truck` (`BEV-IoU ≥ 0.50`) | `[Chờ bảng Coach T8]` | — |
| F1 lớp `Bus` (`BEV-IoU ≥ 0.50`) | `[Chờ bảng Coach T8]` | — |
| F1 lớp `Cyclist` (`BEV-IoU ≥ 0.50`) | `[Chờ bảng Coach T8]` | — |
| F1 lớp `Pedestrian` (`BEV-IoU ≥ 0.50`) | `[Chờ bảng Coach T8]` | — |
| **F1 trung bình có trọng số theo số hộp Gold (15đ)** | **`[Chờ bảng Coach T8]`** | `≥ 0.85` (15đ); `≤ 0.50` (0đ) |
| **Số ca ngược đầu `> 90°` (4đ)** | **`[Chờ bảng Coach T8]`** | `0` ca = 4đ; `1` ca = 3đ; `2` ca = 1đ; `≥ 3` ca = 0đ |
| **Sai số đáy trung bình `|z_bottom − z_gold|` (2đ)** | **`[Chờ bảng Coach T8]`** | `≤ 0.20 m` |
| **Sai số kích thước trung bình `max(Δl, Δw, Δh)` (2đ)** | **`[Chờ bảng Coach T8]`** | `≤ 15.0%` |
| Số ca lệch tâm `E7` (`0.50 ≤ BEV-IoU < 0.70`) | `[Chờ bảng Coach T8]` | Theo dõi hình học |

| Chuyển tiếp lượt kiểm (Coach chiếu tại T8) | Bắt thật (`sai → đúng`) | Gây thêm (`đúng → sai`) | Bỏ lọt (`sai → sai`) |
| --- | --- | --- | --- |
| Vòng 1: `T → K1` (`r1_L1_T` → `r1_L1_K1`) | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` |
| Vòng 1: `K1 → K2` (`r1_L1_K1` → `r1_L1_K2`) | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` |
| Vòng 2: `T → K1` (`r2_L1_T` → `r2_L1_K1`) | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` |
| Vòng 2: `K1 → K2` (`r2_L1_K1` → `r2_L1_K2`) | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` | `[Chờ bảng Coach T8]` |

---

## 2. Đối chiếu tham chiếu nội bộ (trên 52 hộp tự gán tay Day 13 & Nhật ký chuyển tiếp 2 vòng)

*(Ghi chú: Bảng dưới đây dùng chính tập **52 cuboid `≤ 50 m` học viên tự gán tay ở Lab Day 13** của MSSV `2A202603216` làm mốc tham chiếu nội bộ — **KHÔNG** phải Gold của Coach — kết hợp dữ liệu thực từ `audit_log_r1.csv`, `audit_log_r2.csv` và `qc5.csv` để đánh giá sẵn chất lượng hình học trước khi nộp T8.)*

| Snapshot | Tổng hộp (`≤ 50 m`) | Khớp mốc Day 13 (`IoU ≥ 0.50`) | Ngược đầu `> 90°` | Lệch tâm `E7` (`0.5–0.7`) | Sai số đáy TB vs Day 13 (m) | Sai số kích thước TB vs Day 13 (%) | Sai số đáy TB vs LiDAR `z_ground` (m) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `r0_L1.csv` (Pre-label) | 260 | `50 / 52` | `2` | `3` | `0.095` | `13.4%` | `0.2691` (`80` cờ `R_DAY`) |
| `r1_L1_T.csv` | 213 | `50 / 52` | `2` | `4` | `0.101` | `13.4%` | `0.1194` (`10` cờ `R_DAY`) |
| `r1_L1_K1.csv` | 210 | `50 / 52`* | `2` | `4` | `0.095` | `13.6%`* | `0.0998` (`4` cờ `R_DAY`) |
| `r1_L1_K2.csv` (`v0`) | 210 | `52 / 52` | `0` | `3` | `0.094` | `12.9%` | `0.0902` (`1` cờ `R_DAY`) |
| `r2_L1_T.csv` | 207 | `52 / 52` | `0` | `3` | `0.093` | `12.9%` | `0.0551` (`1` cờ `R_DAY`) |
| `r2_L1_K1.csv` | 206 | `52 / 52` | `0` | `3` | `0.093` | `13.0%` | `0.0512` (`0` cờ `R_DAY`) |
| **`r2_L1_K2.csv` (`v1` khóa)** | **`206`** | **`52 / 52` (`100%`)** | **`0`** | **`3`** | **`0.093`** | **`13.0%`** | **`0.0512` (`max 0.1990`)** |

*\*Tại `r1_L1_K1.csv`, dù K1 đã bổ sung xe buýt `s02f10 #m1` (`+1` bắt thật), thao tác làm trượt tâm `0.95 m` trên `s05f13 #p8` khiến hộp này tụt `BEV-IoU < 0.50` (`−1` gây thêm), đồng thời thao tác thu hẹp nhầm `w = 1.34 m` trên `s04f25 #p7` đẩy sai số kích thước TB từ `13.4%` lên `13.6%`.*

---

## 3. Ba nhận xét bắt buộc có số liệu

1. **Nhận xét 1 · Lỗi hình học và lớp còn rủi ro nhất sau bản v1:**
   - Trên toàn bộ `206` hộp bản v1 đã khóa, lỗi ngược đầu `E1` trên tập đối chiếu Day 13 đã giảm từ **`2` ca (`r0`) về `0` ca (`v1`)**, sai số đáy trung bình so với mặt đất LiDAR đạt **`0.0512 m`** (`max = 0.1990 m ≤ 0.20 m`, `191/191` hộp có nền đều dưới ngưỡng Gold) và sai số kích thước trung bình trên `52` cặp đối chiếu là **`13.0%` (`≤ 15%`)**.
   - Tuy nhiên, điểm yếu còn tồn đọng nằm ở **dải xa `35–50 m` và lớp thưa điểm (`Cyclist` / `Pedestrian`)**: cả `2/65` (`3.08%`) lỗi chính trong mẫu QC 5 (`QC-26`: `s02f38 #p19` ở `37.40 m` bị `E3`; `QC-63`: `s05f42 #p21` ở `49.54 m` chỉ có `8` điểm bị `E7`) cùng `1/65` lỗi nhẹ (`QC-39`: `s03f48 #p22` ở `37.48 m`) đều rơi vào dải `> 35 m`, và còn `3/52` (`5.8%`) ca có `BEV-IoU ∈ [0.50, 0.70)` (`E7`) trên tập đối chiếu Day 13. Đây là nhóm rủi ro làm giảm F1 và điểm hình học khi Coach mở Gold.

2. **Nhận xét 2 · Thao tác kiểm gây thêm lỗi (`đúng → sai`) & Cách phòng tránh:**
   - Dữ liệu thực ở Vòng 1 ghi nhận **`2` ca kiểm quá tay (`nguon_loi = K1`)** tại lượt 2: (a) ở `s04f25 #p7` (`Car`), khi hạ đáy ở góc Side, người kiểm kéo nhầm chấm đỏ ở góc làm chiều rộng `w` tụt xuống **`1.34 m`** (vượt chuẩn `−15%`, đẩy sai số kích thước TB tăng từ `13.4% → 13.6%`); (b) ở `s05f13 #p8` (`Car`), thao tác dịch hộp làm tâm trượt ngang **`0.95 m`**, biến một hộp vốn đúng thành sai `BEV-IoU < 0.50` (`đúng → sai`).
   - **Biện pháp phòng tránh đã kiểm chứng ở Vòng 2:** Cố định quy tắc `ĐX-02` (chỉ giữ chuột **trong lòng hộp** ở góc Side khi chỉnh `z`, không chạm chấm góc) kết hợp bắt buộc chạy cổng QC `checks.py` (`R_SIZE`, `R_CENTER_SHIFT`) ngay sau mỗi lượt kiểm. Kết quả ở Vòng 2 giảm lỗi gây thêm từ **`2` ca (`0.095`/10 hộp) xuống `0` ca (`0.000`/10 hộp)**.

3. **Nhận xét 3 · Bài học "Đồng thuận ≠ Đúng" (lỗi pre-label bị cả 3 lượt giữ nguyên):**
   - Ví dụ điển hình có bằng chứng số liệu trực tiếp trong dữ liệu là hộp **`s02f38 #p12` (`Car`, cự ly `32.74 m`, `107` điểm)**: PointPillars (`r0_L1.csv`) đặt đáy hộp lơ lửng **`+0.46 m`** so với mặt đất cục bộ (`z_bottom = −1.24 m` vs `z_ground = −1.70 m`). Trong toàn bộ Vòng 1, cả `Kien_T`, `Kien_K1` và `Kien_K2` đều **giữ nguyên hộp không sửa** (`r1_L1_T = r1_L1_K1 = r1_L1_K2`, nhật ký `audit_log_r1.csv` có **`0` dòng** cho `s02f38 #p12` — đồng thuận tuyệt đối 3/3 lượt!).
   - Chỉ khi chạy `ket-qua/checks.py` (`R_DAY`) và soi góc Side trên `ket-qua/bev/r1_L1_T/s02f38_p12.png`, lỗi lơ lửng `+0.46 m` mới lộ ra và được sửa ở Vòng 2. Nguyên nhân gốc rễ là **thiên lệch neo (anchoring bias) vào pre-label** ở các xe cự ly `> 30 m` nhìn có vẻ ổn ở góc Top. Điều này chứng minh IAA/đồng thuận cao giữa các lượt chỉ đo độ giống nhau nội bộ, không đảm bảo độ đúng so với thực tế hay Gold.
