# Memo Quyết định Nghiệm thu Lô · Phiếu QC 5 (`decision.md`)

- **Quyết định cuối cùng:** **RELEASE (Giao lô)**
- **Mã lô & Đơn vị:** `LOT-DAY24-DHK-v1` · `CaNhan-DoHuyKien-2A202603216` (Lớp `K5-L2`)
- **Task / Nguồn manifest:** Task `DAY24-DHK-L1` · 10 frame Day 13 (`local/frames.txt`, SHA256 `df58224977b61a0e3c8e323ed81caceab58608c413cd9c6101937aef8864bdb7`)
- **Bộ snapshot v1 đã khóa (KHÔNG sửa sau T7):** `ket-qua/snapshots/r2_L1_K2.csv` (`206` cuboid trong `≤ 50 m`: `130` trong `≤ 30 m`, `76` trong `30–50 m`)
  - **SHA256 `r2_L1_K2.csv`:** `6370072531bfaf86d63790b21dc656fcb816df2ef494a3f06452d083d04ed0df`
- **Phiên bản guideline áp dụng:** `ket-qua/guideline_v1.md` (áp dụng `ĐX-01`, `ĐX-02`, `ĐX-04` Đơn A; `ĐX-03` ở trạng thái `cho_duyet` không áp dụng)
- **Seed bốc mẫu phân tầng ngẫu nhiên:** `seed = 202603216`
- **Người ký & Thời điểm:** Đỗ Huy Kiên (`QA lead` · `2A202603216`) · `2026-12-10 17:20 UTC+7`

---

## 1. Bảng tổng hợp kết quả kiểm từ `qc5.csv` & `qc5-frames.csv`

| Hạng mục Phiếu QC 5 | Yêu cầu đạt chuẩn (`docs/qc5.html`) | Kết quả thực tế | Trạng thái |
| --- | --- | ---: | --- |
| Đối chiếu phiên bản & phạm vi (`scope`) | Đã đối chiếu (`yes`) | `yes` (`guideline_v1.md` & `r2_L1_K2.csv`) | ✅ Đạt |
| Tổng số cuboid duy nhất đã kiểm (`boxes`) | `≥ 60` | **`65`** (trải đủ `10/10` frame) | ✅ Đạt |
| Số cuboid ở phần việc ít mẫu nhất (`minPart`) | `≥ 10` | **`65`** (`L1`) | ✅ Đạt |
| Số cuboid trong frame khó / frame bẫy (`traps`) | `≥ 6` | **`38`** (`s02f10`, `s02f38`, `s03f48`) | ✅ Đạt |
| Độ phủ lớp lớn (`Truck`/`Bus`) & dải `30–50 m` (`coverage`) | `yes` (`≥ 1` Bus/Truck & có `30–50 m`) | **`yes`** (`1 Bus` `s02f10 #m1` + `28` hộp dải `30–50 m`) | ✅ Đạt |
| Số lỗi nặng trong mẫu cuboid (`severeBoxes`) | `= 0` | **`0`** | ✅ Đạt |
| Số lỗi chính trong mẫu cuboid (`majorBoxes`) | `≤ 5%` (`20 × major ≤ boxes`) | **`2 / 65 = 3.08%`** (`20 × 2 = 40 ≤ 65`) | ✅ Đạt |
| Khoảng tin cậy Wilson 95% của tỷ lệ lỗi chính | Ghi rõ theo `docs/qc5.html` | **`0.8% – 10.5%`** | ✅ Đã tính |
| Số lỗi nhẹ trong mẫu cuboid (`minorBoxes`) | Ghi nhận (`E8`) | **`1 / 65 = 1.54%`** (`s03f48 #p22`) | ✅ Đạt |
| Số cuboid chờ phân xử (`pendingBoxes`) | `= 0` | **`0`** | ✅ Đạt |
| Số frame quét tìm `E5` (`scanned / planned`) | `planned ≥ 1/phần`, `scanned = planned` | **`4 / 4`** (`s01f01`, `s02f10`, `s02f38`, `s04f50`) | ✅ Đạt |
| Số frame có `E5` đã xác minh (`e5Frames`) | `0` lỗi nặng (`≤ 30 m`) | **`0 / 4`** (`severeE5 = 0`, `majorE5 = 0`, `pendingE5 = 0`) | ✅ Đạt |
| Hai CSV khớp phạm vi, không trùng, đủ bằng chứng (`logs`) | `yes` | **`yes`** (`qc5.csv`: 65 dòng; `qc5-frames.csv`: 4 dòng) | ✅ Đạt |

### Chi tiết các phát hiện trong mẫu 65 cuboid (`qc5.csv`)

1. **`QC-26` (`s02f38 #p19`, `Car`, `dist = 37.40 m`) — `E3` (`chinh`, `R-DHK-05`):** Xe ở cự ly xa có mật độ điểm thưa khiến ước lượng chiều dài lệch `~16%` do khuất đuôi xe; đáy hộp vẫn đạt chuẩn.
2. **`QC-63` (`s05f42 #p21`, `Car`, `dist = 49.54 m`) — `E7` (`chinh`, `R-DHK-06`):** Xe ở sát biên `50 m` chỉ còn `8` điểm LiDAR khiến tâm hộp dịch nhẹ `~0.35 m` về phía sườn có phản xạ.
3. **`QC-39` (`s03f48 #p22`, `Car`, `dist = 37.48 m`) — `E8` (`nhe`, `R-DHK-01`):** Che khuất `~20%` mép thân nhưng thuộc tính `occluded` còn đặt `0`.

---

## 2. Đối chiếu cây luật quyết định 6 bước (`docs/qc5.html`)

1. **Bước 1 (Phiên bản & phạm vi):** Đã xác minh khớp `guideline_v1.md` và `r2_L1_K2.csv` (`scope = yes`) → đi tiếp.
2. **Bước 2 (Lỗi nặng):** `severeBoxes = 0` và `severeE5 = 0` (0 vật thiếu `≤ 30 m`) → không Rework.
3. **Bước 3 (Tính nhất quán dữ liệu):** `0 + 2 + 1 = 3 ≤ 65`, `4 ≤ 4 ≤ 10`, hai CSV không trùng ID và có bằng chứng (`logs = yes`) → không Hold.
4. **Bước 4 (Hạn ngạch mẫu):** `65 ≥ 60`, `minPart = 65 ≥ 10`, `traps = 38 ≥ 6`, `coverage = yes` → đạt đủ hạn ngạch.
5. **Bước 5 (Ngưỡng lỗi chính 5%):** `2 / 65 = 3.08% ≤ 5.0%` (`20 × 2 = 40 ≤ 65`) → đạt ngưỡng (lưu ý thống kê: khoảng tin cậy Wilson 95% là `0.8–10.5%`, cho thấy với cỡ mẫu `65`, sai số thực của lô vẫn có độ bất định nên cần lưu ý dải `35–50 m`).
6. **Bước 6 (Quét frame & ca chờ):** `scanned = 4/4`, `frameCoverage = yes`, `pendingBoxes = 0`, `pendingE5 = 0` → **Đạt toàn bộ → `RELEASE`**.

*(Kết quả chuỗi đối chiếu giống hệt `docs/qc5.html`: `Release · Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%. Lỗi chính trong mẫu: 2/65 (3,08%) (khoảng tin cậy 95%: 0,8–10,5%). Frame có E5 xác minh: 0/4 frame đã quét.`)*

---

## 3. Hành động kế tiếp & Ký xác nhận

- **Khóa cứng `ket-qua/snapshots/r2_L1_K2.csv`** (SHA256 `6370072531bfaf86d63790b21dc656fcb816df2ef494a3f06452d083d04ed0df`) để bàn giao Coach đối chiếu Gold ẩn tại T8; tuyệt đối không chỉnh sửa sau khi ký.
- **Ghi chú theo dõi cho lô sau:** Cả `2` lỗi chính và `1` lỗi nhẹ đều tập trung ở cự ly xa `> 35 m` (`36.1–49.5 m`) nơi mật độ điểm LiDAR thưa; lô tiếp theo cần ưu tiên kiểm camera tele kết hợp kích thước tham chiếu Bảng 4.3 cho dải `35–50 m`, đồng thời gửi Coach xem xét dứt điểm `ĐX-03` (`cho_duyet`).
- **Xác nhận ký tên:** Đỗ Huy Kiên (`QA lead` · MSSV `2A202603216`) · `2026-12-10 17:20 UTC+7` · Kèm bản in `ket-qua/qc5.pdf`.
