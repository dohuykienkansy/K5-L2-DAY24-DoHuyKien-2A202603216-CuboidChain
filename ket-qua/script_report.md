# Báo cáo Script Kiểm lỗi & Cổng QC (`script_report.md`)

- **Script:** `ket-qua/checks.py` (**8 luật `rule_*`**: 3 luật starter + 5 luật tự viết, vượt yêu cầu `≥ 6` luật).
- **Dữ liệu đo:** 10 frame Day 13 (`L1`), dữ liệu LiDAR gốc `data/Data-VF`.
- **Công cụ đo chính thức:** `scripts/script_eval.py` chạy trên hai snapshot trước lượt sửa (`_T` cho `luot=2` và `_K1` cho `luot=3`, tuyệt đối không đo trên `_K2`).

## 1. Danh sách 8 luật trong `ket-qua/checks.py`

| # | Tên hàm | Mã luật | Mã lỗi | Nguồn | Ngưỡng & Công thức đo | Căn cứ chọn luật từ dữ liệu |
|---|---|---|---|---|---|---|
| 1 | `rule_day` | `R_DAY` | `E2` | Starter | `|z_bottom − z_ground| > 0.30 m` (`z_ground` = phân vị 5% điểm vành ngoài `+4 m`) | `r0_L1.csv` có `80/260` hộp lơ lửng/chìm; `E2` chiếm `7/31` dòng audit vòng 1. |
| 2 | `rule_size` | `R_SIZE` | `E3` | Starter *(cập nhật v1)* | Vòng 1 (v0): Bảng 4.3 `±15%`. Vòng 2 (v1 · `ĐX-04` Đơn A): trong `r ≤ 30 m` siết `±5%` (`Car/Truck/Bus`) và `±10%` (`Pedestrian/Cyclist`); dải `30–50 m` giữ `±15%`. | `r0` có `4` hộp vi phạm `±15%`; sau Đơn A có `12` hộp `Car ≤ 30 m` vi phạm `±5%`. |
| 3 | `rule_pts` | `R_PTS` | `E6` | Starter | Số điểm LiDAR trong cuboid `< 5` | Bắt hộp ma không có điểm hoặc hộp xoay sai bị rỗng điểm (bắt `s05f42 #p9` ở V2). |
| 4 | `rule_ego_ghost` | `R_EGO_GHOST` | `E6` | **Mới #1** | Khoảng cách ngang `hypot(x, y) < 2.8 m` | PointPillars tự phát hiện thân xe ego ở `12/260` hộp `r0` (`r = 0.28–2.44 m`), sót `2` hộp ở `r1_L1_T`. |
| 5 | `rule_ground_ghost` | `R_GROUND_GHOST` | `E6` | **Mới #2** | `n_pts ≥ 5` và (`≥ 85%` điểm nằm `z ≤ z_ground + 0.20 m` HOẶC bề dày đứng `z_span < 0.30 m`) | Bắt hộp ma phẳng trên mặt đường/vỉa hè (`s02f10 #p22`: `100%` điểm đất; `s04f50 #p14`: `z_span = 0.00 m`). |
| 6 | `rule_yaw_pca` | `R_YAW_PCA` | `E1` | **Mới #3** | `Car/Truck/Bus` có `≥ 25` điểm trên mặt đất (`z > z_ground + 0.25 m`), tỷ lệ trị riêng `λ₁/λ₂ ≥ 3.5`, góc lệch `(PCA_major, yaw) mod π > 30°` | Bắt xe xoay chéo/vuông góc thân (`s01f01 #p17`, `s05f13 #p19`, `s05f42 #p9` lệch `76°–86°`). |
| 7 | `rule_center_shift` | `R_CENTER_SHIFT` | `E7` | **Mới #4** | `Car/Truck/Bus` có `≥ 25` điểm thân (`z > z_ground + 0.35 m`): số điểm tràn vào vành ngoài `0.50 × 0.35 m` (loại trừ hộp lân cận) `≥ 45` điểm và tỷ lệ `n_ext / n_in > 0.45` | Hiệu chuẩn đạt `0/52` cờ nhầm trên bộ nhãn tay Day 13; bắt `4/5` lỗi `E7` ở vòng 1. |
| 8 | `rule_overlap` | `R_OVERLAP` | `E6` | **Mới #5** | Cặp hộp lân cận trong `6.0 m` có giao theo trục `z` và `BEV-IoU > 0.30` (Sutherland-Hodgman) | Chặn trùng hộp khi nhiều lượt cùng chỉnh hoặc vẽ thêm hộp ở vòng 2. |

---

## 2. Kết quả đo Vòng 1 (T4 · nguồn `ket-qua/script_eval_r1.json`, v0 `R_SIZE ±15%`)

- **Snapshot đã chạy:** `r1_L1_T.csv` (`213` hộp) và `r1_L1_K1.csv` (`210` hộp).
- **Tổng hợp Vòng 1:**
  - `audit_so_duoc = 29` dòng (ngoài ra `audit_ngoai_mau = {"E5": 2}` vì 2 lỗi thiếu vật `s02f10` Bus và `s01f01` Car có `box_id` trống nên script duyệt trên hộp hiện có không thể đo).
  - Tổng số cờ duy nhất: `co = 39`; số cờ khớp nhật ký: `khop = 20`.
  - **Recall tổng = `20 / 29 = 69.0%` (`0.690`)**.
  - **Precision tối thiểu = `20 / 39 = 51.3%` (`0.513`)**.

### Bảng 2A · Recall & Precision Vòng 1 theo mã lỗi (`theo_ma_loi`)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Ghi chú kỹ thuật |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `E1` | 5 | 4 | 3 | `3 / 5 = 60.0%` | `3 / 4 = 75.0%` | Bắt `3/3` ca lệch trục PCA (`> 30°`); `2` ca ngược đầu `180°` (`s02f38 #p3, #p10`) phải nhìn camera. |
| `E2` | 7 | 14 | 7 | `7 / 7 = 100.0%` | `7 / 14 = 50.0%` | Bắt `100%` ca `E2`; trong `7` cờ `khop=0` có `2` ca K1 bỏ lọt (`s02f10 #p11`, `s05f42 #p7`) và `2` lần bắt ca thật bị cả 3 lượt bỏ sót (`s02f38 #p12`). |
| `E3` | 2 | 4 | 2 | `2 / 2 = 100.0%` | `2 / 4 = 50.0%` | `2` cờ `khop=0` đều nằm trên `s01f31 #p27` (`Pedestrian l=1.74 m`, nhật ký ghi `E4` do sai lớp). |
| `E4` | 1 | 0 | 0 | `0 / 1 = 0.0%` | **`null`** (`0 / 0`) | Mẫu số cờ `= 0`: script LiDAR không có cờ trực tiếp cho `E4` (giữ nguyên `null`). |
| `E6` | 5 | 7 | 4 | `4 / 5 = 80.0%` | `4 / 7 = 57.1%` | Bắt `4/5` hộp ma; chỉ không cờ trực tiếp hộp ma lơ lửng `s03f48 #p39` (nhưng `R_DAY` đã bắt `E2`). |
| `E7` | 5 | 10 | 4 | `4 / 5 = 80.0%` | `4 / 10 = 40.0%` | Bắt `4/5` lỗi lệch tâm; `4` cờ `khop=0` đến từ `2` hộp sát dải phân cách cứng (`s03f07 #p15`, `s04f25 #p13`). |
| `E8` | 4 | 0 | 0 | `0 / 4 = 0.0%` | **`null`** (`0 / 0`) | Mẫu số cờ `= 0`: thuộc tính `occluded` cần đối chiếu camera (giữ nguyên `null`). |
| **Tổng** | **29** | **39** | **20** | **`20 / 29 = 69.0%`** | **`20 / 39 = 51.3%`** | `audit_ngoai_mau`: `E5 = 2` (không có `box_id` trước sửa). |

### Bảng 2B · Hiệu quả từng luật ở Vòng 1 (`theo_luat`)

| Luật | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Nhận xét |
| --- | ---: | ---: | --- | --- |
| `R_EGO_GHOST` *(mới)* | 2 | 2 | **`2 / 2 = 100.0%`** | Bắt tuyệt đối chuẩn mọi hộp ma tự bắt thân xe ego (`r < 2.8 m`), `0` cờ nhầm. |
| `R_GROUND_GHOST` *(mới)* | 4 | 3 | **`3 / 4 = 75.0%`** | Cờ `khop=0` duy nhất là `s02f10 #p22` trên `r1_L1_T` do K1 bỏ lọt (sang `r1_L1_K1` khớp `100%` ở K2). |
| `R_YAW_PCA` *(mới)* | 4 | 3 | **`3 / 4 = 75.0%`** | Cờ `khop=0` duy nhất là `s05f42 #p9` trên `r1_L1_T` do K1 bỏ lọt (sang `r1_L1_K1` khớp ở K2). |
| `R_DAY` *(starter)* | 14 | 7 | `7 / 14 = 50.0%` | Recall `100%`; thực tế `11/14` (`78.6%`) cờ là lỗi thật nếu tính cả ca K1 bỏ lọt và ca `s02f38 #p12`. |
| `R_SIZE` *(starter)* | 4 | 2 | `2 / 4 = 50.0%` | `2` cờ còn lại đều báo đúng bất thường trên `s01f31 #p27` (nhật ký phân mã `E4`). |
| `R_CENTER_SHIFT` *(mới)* | 10 | 4 | `4 / 10 = 40.0%` | Bắt `4/5` `E7`; cờ nhầm xảy ra khi xe đi sát dải phân cách bê tông liên tục. |
| `R_PTS` *(starter)* | 2 | 0 | `0 / 2 = 0.0%` | Phát hiện `s01f01 #p17` và `s05f13 #p19` bị rỗng điểm sau khi xoay trục PCA ở K1 (dẫn tới xóa `E6` ở V2!). |
| `R_OVERLAP` *(mới)* | 0 | 0 | **`null`** (`0 / 0`) | Không có hộp trùng trong dữ liệu vòng 1 (đã kiểm chứng bằng ca tổng hợp ở Mục 4). |

---

## 3. Minh họa cờ đúng, cờ nhầm (đã soi bằng `bev_viz.py`) & Ca kiểm thử tổng hợp

### A. 3 ví dụ cờ đúng tiêu biểu (`khop_audit = 1`)
1. **`r1_L1_T.csv · s04f50 #p13` (`Car`, `E6`)** — Bắt đồng thời bởi `R_EGO_GHOST` và `R_GROUND_GHOST`: tâm hộp tại `r = 2.44 m < 2.8 m`, bề dày đứng `z_span = 0.13 m < 0.30 m` (tự bắt gờ nắp capo xe ego), đã xóa ở lượt K1.
2. **`r1_L1_K1.csv · s04f25 #p7` (`Car`, `E3`)** — Bắt bởi `R_SIZE`: K1 kéo nhầm chấm góc khi chỉnh đáy khiến chiều rộng co xuống `w = 1.34 m < 1.445 m` (Bảng 4.3 `−15%`); K2 khôi phục về `1.98 m` (`nguon_loi=K1`).
3. **`r1_L1_T.csv · s03f48 #p4` (`Car`, `E7`)** — Bắt bởi `R_CENTER_SHIFT`: mật độ điểm thân xe tràn ra vành ngoài vượt ngưỡng `> 45%` (`IoU` với hộp chuẩn Day 13 chỉ đạt `0.66`), K1 dời về đúng tâm cụm điểm.

### B. 2 ví dụ cờ không khớp audit (`khop_audit = 0`) đã mở kiểm bằng `scripts/bev_viz.py`
*(Ảnh BEV lưu cục bộ tại `ket-qua/bev/r1_L1_T/` bị `.gitignore` chặn, không commit lên repo Public.)*
1. **Cờ nhầm thật (False Alarm) · `r1_L1_T.csv · s03f07 #p15` (`Car`, `E7` · `R_CENTER_SHIFT`):** Mở `ket-qua/bev/r1_L1_T/s03f07_p15.png` cho thấy hộp `Car` (`4.48 × 1.75 × 1.48 m`, `589` điểm) ôm chuẩn thân xe, đáy khớp mặt đất `-1.74 m`, nhưng xe chạy sát **dải phân cách bê tông liên tục dọc theo `x ≈ -6.5 m` (`y = -14` đến `+2 m`)**. Các điểm của dải phân cách lọt vào vành ngoài `0.50 m` trước/sau hộp gây cờ nhầm → giữ nguyên hộp và ghi nhận ngoại lệ. *(Tương tự với `s04f25 #p13`.)*
2. **Lỗi thật bị cả 3 lượt người kiểm bỏ sót (Chứng minh Precision là cận dưới!) · `r1_L1_T.csv` & `r1_L1_K1.csv · s02f38 #p12` (`Car`, `E2` · `R_DAY`):** Mở `ket-qua/bev/r1_L1_T/s02f38_p12.png` (góc nhìn ngang Side view) thấy rõ đường mặt đất ở `z ≈ -1.70 m` trong khi đáy hộp nằm lơ lửng ở `-1.24 m` (`gap = +0.46 m > 0.30 m`). Cả `T`, `K1` và `K2` ở Vòng 1 đều bỏ qua ca này → chứng minh `precision_toi_thieu` chỉ là cận dưới; ca này đã được cổng QC chặn và sửa dứt điểm ở Vòng 2.

### C. Ca kiểm thử tổng hợp (ngoài số đo chính thức) cho luật không có ca thật ở Vòng 1
- **`R_OVERLAP` (`E6`, luật mới #5):** Tạo 2 hộp `Car` tổng hợp `syn1` (`x=10.0, y=5.0, l=4.5, w=1.9, h=1.5, yaw=1.57`) và `syn2` (`x=10.0, y=5.8`, cùng kích thước và `z=-0.95`). Kết quả chạy `checks.rule_overlap`: `BEV-IoU = 0.698 > 0.30`, trả về `["E6"]` cho cả 2 hộp (**PASS**).
- **`R_PTS` (`E6`, starter):** Tạo hộp tổng hợp `syn3` chứa đúng `3` điểm LiDAR (`< 5`). Kết quả chạy `checks.rule_pts`: trả về `["E6"]` (**PASS**). Ngoài ra ở Vòng 2, `R_PTS` đã có **1 ca bắt thật (`1/1 = 100%`)** trên dữ liệu thực (`s05f42 #p9`).

---

## 4. Tinh chỉnh cho Vòng 2, Cổng QC & Kết quả đo lại Vòng 2 (`ket-qua/script_eval_r2.json`)

- **Cập nhật luật giữa T5–T6 (theo `ĐX-04` / Đơn A đã duyệt):** Cập nhật `rule_size` (`R_SIZE`) trong `ket-qua/checks.py` siết ngưỡng kích thước trong bán kính `≤ 30.0 m` còn `±5%` (`Car/Truck/Bus`) và `±10%` (`Pedestrian/Cyclist`), giữ `±15%` cho dải `30–50 m`. Khi chạy cổng QC đầu Vòng 2 trên `r1_L1_K2.csv` (`210` hộp), script phát hiện ngay **19 cờ** (`12 R_SIZE` Đơn A, `1 R_DAY`, `3 R_PTS`, `1 R_GROUND_GHOST`, `2 R_CENTER_SHIFT`).
- **Kết quả đo chính thức Vòng 2 (`script_eval_r2.json`, tái lập 100% từ `ket-qua/checks.py` hiện tại):**
  - Snapshot chạy: `r2_L1_T.csv` (`207` hộp) và `r2_L1_K1.csv` (`206` hộp).
  - `audit_so_duoc = 7`, `audit_ngoai_mau = {}`, `co = 10`, `khop = 5`.
  - **Recall Vòng 2 = `5 / 7 = 71.4%` (`0.714`)** (tăng `+2.4` điểm % so với Vòng 1; đạt **`100%` recall** trên mọi lỗi hình học `E2`, `E3`, `E6`; `2` dòng không có cờ đều là `E8` `occluded`).
  - **Precision tối thiểu Vòng 2 = `5 / 10 = 50.0%` (`0.500`)**:

| Mã lỗi / Luật (Vòng 2) | Audit | Số cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| `E2` / `R_DAY` | 1 | 1 | 1 | `1 / 1 = 100.0%` | `1 / 1 = 100.0%` |
| `E3` / `R_SIZE` (Đơn A) | 3 | 4 | 3 | `3 / 3 = 100.0%` | `3 / 4 = 75.0%` |
| `E6` / `R_PTS` | 1 | 1 | 1 | `1 / 1 = 100.0%` | `1 / 1 = 100.0%` |
| `E7` / `R_CENTER_SHIFT` | 0 | 4 | 0 | **`null`** (`0 / 0`) | `0 / 4 = 0.0%` *(2 ca ngoại lệ dải phân cách lặp ở T & K1)* |
| `E8` | 2 | 0 | 0 | `0 / 2 = 0.0%` | **`null`** (`0 / 0`) |
| **Tổng Vòng 2** | **7** | **10** | **5** | **`5 / 7 = 71.4%`** | **`5 / 10 = 50.0%`** |

### Nhật ký vận hành Cổng QC ở Vòng 2

| Mốc kiểm cổng QC | Tổng cờ sinh ra | Cờ thật đã sửa | Cờ giữ lại (ngoại lệ có căn cứ) | Lý do giữ lại |
| --- | ---: | ---: | ---: | --- |
| Đầu vào V2 (`r1_L1_K2.csv` · `210` hộp) | `19` | `12` (sửa ở lượt `T`: `8 R_SIZE`, `3` hộp ma hàng rào `s01f01 #p17`, `s05f13 #p19`, `s02f10 #p11` + `1` cờ `R_GROUND_GHOST`) | `7` chuyển tiếp sang lượt `K1` | — |
| Sau lượt `T` (`r2_L1_T.csv` · `207` hộp) | `7` | `4` (sửa ở lượt `K1`: `s02f38 #p12` `R_DAY`, `s01f01 #p13` & `s02f38 #p5` `R_SIZE`, `s05f42 #p9` `R_PTS`) | `3` chuyển tiếp sang lượt `K2` | — |
| Sau lượt `K1` (`r2_L1_K1.csv` · `206` hộp) | `3` | `1` (sửa ở lượt `K2`: `s05f13 #p4` `R_SIZE`) | `2` | — |
| **Khóa v1 (`r2_L1_K2.csv` · `206` hộp)** | **`2`** | **Đã xử lý `17 / 17` (`100%`) cờ thật** | **`2`** (`s03f07 #p15`, `s04f25 #p13` · `R_CENTER_SHIFT`) | Đã soi `bev_viz.py`: cả 2 là xe thật ôm chuẩn thân, chỉ bị điểm dải phân cách bê tông liền kề tràn vào vành ngoài `0.50 m`. |
