# Hồ sơ Phiên làm việc · Day 24 (`session.md`)

- **Mã học viên / Phiên:** `CaNhan-DoHuyKien-2A202603216`
- **Họ và tên / MSSV:** Đỗ Huy Kiên · `2A202603216`
- **Lớp:** `K5-L2`
- **Hình thức thực hiện:** Cá nhân (đã xác nhận trên lớp cho phép làm độc lập trên bộ **10 frame Day 13** của MSSV `2A202603216`).
- **SEED phiên:** `2A202603216` (mã số sinh viên; dùng làm cơ sở định danh phiên và `seed = 202603216` khi bốc mẫu QC 5).
- **Nguồn dữ liệu VF:** `data/Data-VF` (bản cập nhật 22/11/2026: 5 sequence × 60 frame = 300 frame, 0 file `.bin` hỏng, đã pass `check_setup.py --data-vf data/Data-VF`).
- **Nguồn pre-label PointPillars:** `pp_prelabel.py` (repo Day 14) chạy với cấu hình `d14_216/best_config.json` (`score_thr=0.20`, `range_m=50.0`, `min_points=5`, `passes=4`) → sinh **260** cuboid trên 10 frame (`r0_L1.csv`).

## 1. Dấu vết danh sách frame & khóa bản nhãn v1

| Tệp / Mốc | Số lượng | Mã băm SHA256 |
| --- | --- | --- |
| `local/frames.txt` (10 frame Day 13, mỗi sequence 2 frame) | `10` frame | `df58224977b61a0e3c8e323ed81caceab58608c413cd9c6101937aef8864bdb7` |
| `ket-qua/snapshots/r2_L1_K2.csv` (**Bản nhãn v1 đã khóa cho QC 5 & Gold**) | `206` cuboid (`130` trong `≤ 30 m`, `76` trong `30–50 m`) | `6370072531bfaf86d63790b21dc656fcb816df2ef494a3f06452d083d04ed0df` |

- **Danh sách 10 frame (`L1`):** `s01f01`, `s01f31`, `s02f10`, `s02f38`, `s03f07`, `s03f48`, `s04f25`, `s04f50`, `s05f13`, `s05f42`.
- **Frame khó / Frame bẫy (Trap frames, chọn căn cứ mật độ & độ che khuất cho QC 5):**
  1. `s02f10` — có xe buýt dài `12.42 m` bị PointPillars bỏ sót hoàn toàn và tạo bóng che rộng phía sau.
  2. `s02f38` — mật độ cao (`30` hộp `r0`), có `Cyclist` gần (`5.4 m`), `2` ca ngược đầu `180°` và `15` cờ đáy `R_DAY`.
  3. `s03f48` — frame đông nhất toàn bộ lô (`40` hộp `r0`), nhiều `Cyclist` và vật thể cự ly `30–50 m`.
- **Task CVAT 3D:** `DAY24-DHK-L1` (tạo mới trống theo bộ 10 frame Day 13, không ghi đè task Day 13 `D13-2A202603216`).

## 2. Lịch chuyền Vòng 1 (`ket-qua/schedule.csv`)

| Phần việc | Số frame | Danh sách frame | Lượt 1 (`T`) | Lượt 2 (`K1`) | Lượt 3 (`K2`) |
| --- | ---: | --- | --- | --- | --- |
| `L1` | 10 | `s01f01 s01f31 s02f10 s02f38 s03f07 s03f48 s04f25 s04f50 s05f13 s05f42` | `Kien_T` | `Kien_K1` | `Kien_K2` |

## 3. Lịch chuyền Vòng 2 (`ket-qua/schedule_r2.csv` · sau T5 & Đơn A)

Giữ nguyên phần việc `L1`, danh sách 10 frame và tác giả `Kien_T`; **đổi chỗ `K1 ↔ K2`** theo quy định:

| Phần việc | Số frame | Danh sách frame | Lượt 1 (`T`) | Lượt 2 (`K1`) | Lượt 3 (`K2`) | Cổng QC |
| --- | ---: | --- | --- | --- | --- | --- |
| `L1` | 10 | `s01f01 s01f31 s02f10 s02f38 s03f07 s03f48 s04f25 s04f50 s05f13 s05f42` | `Kien_T` | `Kien_K2` | `Kien_K1` | Bắt buộc qua `ket-qua/checks.py` trước khi chốt mỗi lượt |

## 4. Vai phụ trách & Ghi chú thích nghi cá nhân

- **Phụ trách 4 mũ:** Đỗ Huy Kiên đảm nhiệm `Guideline owner`, `Script lead`, `Audit lead`, `QA lead`.
- **Tách 3 lượt độc lập:** Lượt 1 (`Kien_T`: sửa pre-label theo guideline trên LiDAR), Lượt 2 (`Kien_K1` ở V1 / `Kien_K2` ở V2: kiểm độc lập hình học 4-view + cổng QC), Lượt 3 (`Kien_K2` ở V1 / `Kien_K1` ở V2: kiểm camera, rà lỗi do lượt 2 gây thêm và chốt snapshot).
- **Ghi chú kỹ thuật `labkit`:** Công cụ `labkit/__main__.py` (`load_schedule`) cố định cấu trúc nhóm `3–5` thành viên × `6` frame/phần. Khi làm cá nhân `1` phần việc `L1` gồm trọn bộ `10` frame Day 13, các công cụ tính toán chính (`prelabel.py`, `checks.py`, `script_eval.py`, `audit_report.py`, `bev_viz.py`, `docs/qc5.html`) đều chạy **pass 100%** không lỗi; toàn bộ cấu trúc file, cột CSV và 7 snapshot của `L1` đã được kiểm chứng đầy đủ.
